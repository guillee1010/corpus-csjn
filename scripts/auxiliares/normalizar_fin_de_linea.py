#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
normalizar_fin_de_linea.py — pasa a fin de línea Unix los archivos del disco
que el repositorio guarda con fin de línea Unix y en el disco quedaron con fin
de línea de Windows (H237, M70).

Para qué sirve
--------------
El sello (`output/parser/_manifest.json`) guarda el sha256 de los bytes de cada
archivo. El repositorio (`.gitattributes`) y Dataverse guardan los archivos de
texto con fin de línea Unix. Si en un disco un archivo quedó con fin de línea
de Windows, su sha256 es otro y `generar_manifiesto.py` se niega a sellarlo
(candado de fin de línea, v1.10). Este script es el remedio: deja el archivo
del disco byte a byte igual al del repositorio.

Qué hace
--------
Sin `--convertir` SOLO LEE. Lista los archivos versionados cuyo fin de línea en
el disco es de Windows (o mezclado) y que el repositorio guarda con fin de
línea Unix, y para cada uno comprueba si su contenido, quitando la diferencia
de fin de línea, es el mismo que el del repositorio.

Con `--convertir` reescribe SOLO los archivos que pasaron esa comprobación
(mismo contenido, distinto fin de línea), cambiando cada CR LF por LF. Después
vuelve a medir y muestra, archivo por archivo, que el contenido no cambió y
que quedó igual al del repositorio. Un archivo cuyo contenido difiere del
repositorio (una edición sin commitear) NO se toca: se lo lista y el script
sale con código 1.

"Igual al del repositorio" se comprueba con la misma huella que usa git: el
identificador del archivo en el índice (`git ls-files -s`) contra el
identificador calculado sobre el contenido del disco con fin de línea Unix.

Alcance
-------
Por defecto, todo el repositorio. Con rutas como argumento, solo esas rutas
(archivos o carpetas, relativas a la raíz del repo):

    python scripts/auxiliares/normalizar_fin_de_linea.py
    python scripts/auxiliares/normalizar_fin_de_linea.py corpus output
    python scripts/auxiliares/normalizar_fin_de_linea.py --convertir

No toca archivos sin versionar, ni binarios, ni los que el repositorio guarda
con fin de línea de Windows a propósito (`*.ps1`). No hace commits y no deja
nada en espera de commit.

Después de convertir, le avisa a git que vuelva a mirar esos archivos
(`git add` de cada archivo convertido). Hace falta porque git recuerda el
tamaño que tenía cada archivo y, si el tamaño cambió, `git status` lo muestra
como modificado sin comparar el contenido. Como el contenido ya es el del
repositorio, ese `git add` no agrega ningún cambio: solo actualiza el tamaño
anotado, y `git status` deja de mostrarlos.

Exit codes: 0 nada que hacer, o todo convertido y comprobado · 1 quedó algún
archivo sin convertir o una comprobación falló · 2 no se pudo consultar git.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys
from pathlib import Path

__version__ = "0.1"  # H237 (M70): versión inicial

REPO_ROOT = Path(__file__).resolve().parents[2]


def _git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=REPO_ROOT, capture_output=True,
                          check=True).stdout


def id_git(contenido: bytes) -> str:
    """Identificador que git le da a un archivo con ese contenido (sha1 del blob)."""
    return hashlib.sha1(b"blob %d\0" % len(contenido) + contenido).hexdigest()


def sha256(contenido: bytes) -> str:
    return hashlib.sha256(contenido).hexdigest()


def candidatos(rutas: list[str]) -> list[str]:
    """Rutas versionadas con fin de línea de Windows (o mezclado) en el disco
    y fin de línea Unix declarado en .gitattributes. Lo informa git."""
    salida = _git("ls-files", "--eol", "-z", "--", *rutas).decode("utf-8")
    res = []
    for registro in salida.split("\0"):
        if not registro:
            continue
        info, _, ruta = registro.partition("\t")
        campos = info.split()
        en_disco = next((c for c in campos if c.startswith("w/")), "")
        if en_disco in ("w/crlf", "w/mixed") and "eol=lf" in campos:
            res.append(ruta)
    return sorted(res)


def ids_en_el_repo(rutas: list[str]) -> dict[str, str]:
    """ruta -> identificador del archivo en el índice de git."""
    if not rutas:
        return {}
    salida = _git("ls-files", "-s", "-z", "--", *rutas).decode("utf-8")
    ids = {}
    for registro in salida.split("\0"):
        if not registro:
            continue
        info, _, ruta = registro.partition("\t")
        ids[ruta] = info.split()[1]
    return ids


def medir(ruta: str, id_repo: str) -> dict:
    crudo = (REPO_ROOT / ruta).read_bytes()
    unix = crudo.replace(b"\r\n", b"\n")
    return {
        "ruta": ruta,
        "crlf": crudo.count(b"\r\n"),
        "sha_disco": sha256(crudo),
        "sha_unix": sha256(unix),
        "mismo_contenido": id_git(unix) == id_repo,
        "igual_al_repo": id_git(crudo) == id_repo,
    }


def refrescar_git(rutas: list[str]) -> list[str]:
    """Hace que git vuelva a mirar archivos cuyo contenido ya es el del
    repositorio. Devuelve los que `git status` sigue mostrando con cambios."""
    for i in range(0, len(rutas), 50):
        _git("add", "--", *rutas[i:i + 50])
    pendientes = []
    for i in range(0, len(rutas), 50):
        salida = _git("status", "--porcelain", "-z", "--", *rutas[i:i + 50]).decode("utf-8")
        pendientes += [reg[3:] for reg in salida.split("\0") if reg]
    return pendientes


def convertir(ruta: str) -> None:
    """Reescribe el archivo con LF en lugar de CR LF. Escribe a un temporal en
    la misma carpeta y lo cambia de nombre, para no dejar un archivo a medias."""
    destino = REPO_ROOT / ruta
    unix = destino.read_bytes().replace(b"\r\n", b"\n")
    temporal = destino.with_name(destino.name + ".tmp_fin_de_linea")
    try:
        temporal.write_bytes(unix)
        os.replace(temporal, destino)
    finally:
        if temporal.exists():          # quedó a medias: el original no se tocó
            temporal.unlink()


def main() -> int:
    for flujo in (sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(
        description="Pasa a fin de línea Unix los archivos versionados que en el disco "
                    "quedaron con fin de línea de Windows. Sin --convertir solo lee.")
    ap.add_argument("rutas", nargs="*",
                    help="archivos o carpetas, relativos a la raíz (por defecto, todo el repo)")
    ap.add_argument("--convertir", action="store_true",
                    help="reescribe los archivos (sin esta opción solo informa)")
    args = ap.parse_args()

    print(f"normalizar_fin_de_linea v{__version__} — repo: {REPO_ROOT}")
    print(f"modo: {'CONVERTIR' if args.convertir else 'solo lectura (no se modifica nada)'}"
          f" · alcance: {' '.join(args.rutas) if args.rutas else 'todo el repositorio'}")
    try:
        rutas = candidatos(args.rutas)
        ids = ids_en_el_repo(rutas)
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"[ERROR] no se pudo consultar git: {e}")
        return 2

    if not rutas:
        print("\n[OK] ningún archivo versionado tiene fin de línea de Windows en el disco. "
              "No hay nada que convertir.")
        return 0

    antes = [medir(r, ids[r]) for r in rutas]
    seguros = [m for m in antes if m["mismo_contenido"]]
    distintos = [m for m in antes if not m["mismo_contenido"]]

    print(f"\nANTES — {len(antes)} archivo(s) con fin de línea de Windows en el disco:")
    for m in antes:
        estado = ("mismo contenido que el repo" if m["mismo_contenido"]
                  else "CONTENIDO DISTINTO al del repo")
        print(f"  {m['ruta']}  ·  {m['crlf']} líneas con CR LF  ·  "
              f"sha256 sin CR {m['sha_unix'][:12]}  ·  {estado}")
    print(f"\n  {len(seguros)} con el mismo contenido que el repositorio (solo cambia el fin de línea)")
    print(f"  {len(distintos)} con contenido distinto al del repositorio (no se convierten)")

    if distintos:
        print("\n[ATENCIÓN] estos archivos tienen cambios de contenido sin commitear. "
              "No se tocan; revisarlos con `git diff`:")
        for m in distintos:
            print(f"  - {m['ruta']}")

    if not args.convertir:
        print("\nNo se modificó nada. Para convertir los "
              f"{len(seguros)} archivo(s) con el mismo contenido:")
        print("  python scripts/auxiliares/normalizar_fin_de_linea.py --convertir"
              + (" " + " ".join(args.rutas) if args.rutas else ""))
        return 0

    sin_escribir = []
    for m in seguros:
        try:
            convertir(m["ruta"])
        except OSError as e:
            # En Windows pasa cuando otro programa tiene el archivo abierto.
            sin_escribir.append((m["ruta"], str(e)))
    if sin_escribir:
        print(f"\n[ATENCIÓN] {len(sin_escribir)} archivo(s) no se pudieron reescribir y quedaron "
              "como estaban (¿abiertos en otro programa?). Cerrarlo y volver a correr:")
        for ruta, error in sin_escribir:
            print(f"  - {ruta}  ({error})")
    escritos = {r for r, _ in sin_escribir}
    seguros = [m for m in seguros if m["ruta"] not in escritos]

    fallas = []
    print(f"\nDESPUÉS — {len(seguros)} archivo(s) convertidos:")
    for m in seguros:
        d = medir(m["ruta"], ids[m["ruta"]])
        ok = (d["crlf"] == 0 and d["sha_disco"] == m["sha_unix"] and d["igual_al_repo"])
        if not ok:
            fallas.append(m["ruta"])
        print(f"  {m['ruta']}  ·  {d['crlf']} líneas con CR LF  ·  "
              f"sha256 {d['sha_disco'][:12]}  ·  "
              f"{'contenido igual que antes e igual al repo' if ok else 'FALLA LA COMPROBACIÓN'}")

    convertidos_ok = [m["ruta"] for m in seguros if m["ruta"] not in fallas]
    con_cambios = refrescar_git(convertidos_ok) if convertidos_ok else []
    print(f"\ngit: {len(convertidos_ok) - len(con_cambios)} de {len(convertidos_ok)} archivos convertidos "
          "figuran sin cambios en `git status` (su contenido es el del repositorio).")
    if con_cambios:
        print("[ERROR] git sigue viendo cambios en: " + ", ".join(con_cambios))
        fallas += con_cambios

    quedan = candidatos(args.rutas)
    print(f"\nRESUMEN: {len(seguros) - len(fallas)} de {len(seguros)} convertidos con el contenido "
          f"intacto y byte a byte iguales al repositorio.")
    print(f"         Archivos que siguen con fin de línea de Windows: {len(quedan)}"
          + (f" ({len(distintos)} por tener contenido distinto)" if distintos else "")
          + (f" ({len(sin_escribir)} que no se pudieron reescribir)" if sin_escribir else ""))
    if fallas:
        print("[ERROR] la comprobación falló en: " + ", ".join(fallas))
    return 1 if (fallas or quedan) else 0


if __name__ == "__main__":
    raise SystemExit(main())
