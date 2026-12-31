#!/usr/bin/env python3
"""sellar_externos.py — el sello de los datos externos (H310, D43)

Los CSV de output/externos/ (sjconsulta, Oficina de Estadísticas, acordadas y resoluciones) los bajan y arman los
scripts del proyecto. No salen de los tomos, y por eso no están en output/parser/_manifest.json, que dice si el dataset
es el que sale del corpus con este código. Pero los κ, el cruce con las estadísticas y las aplicaciones de consulta se
apoyan en ellos. Este sello avisa si alguno cambia, falta o aparece sin que nadie lo haya decidido.

Escribe output/externos/_manifest.csv, una fila por CSV: archivo, filas, bytes y sha256. Entran todos los CSV de la
carpeta, sin una lista escrita a mano. Los textos .md de las acordadas no entran.

Lo que el sello no dice: que los datos sean iguales a los del sitio de origen, que sigue cambiando, ni que estén bien.

Uso, desde la raíz del repo:
  python scripts/auxiliares/sellar_externos.py            # sella y muestra qué cambió desde el sello anterior
  python scripts/auxiliares/sellar_externos.py --verify   # solo compara; sale con 1 si algo no coincide

Después de bajar una versión nueva de una tabla hay que volver a sellar. Como el otro sello, no sella un archivo con fin
de línea de Windows (código 3), porque su sha256 sería distinto en otro disco.
"""
__version__ = "0.1"  # H310: primera versión
import argparse, csv, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from generar_manifiesto import contar_crlf, contar_filas_csv, sha256_file  # noqa: E402

EXTERNOS = RAIZ / "output" / "externos"
SELLO = "_manifest.csv"
COLUMNAS = ["archivo", "filas", "bytes", "sha256"]


def en_disco(carpeta):
    return {p.relative_to(carpeta).as_posix(): p for p in carpeta.rglob("*.csv") if p != carpeta / SELLO}


def leer_sello(carpeta):
    if not (carpeta / SELLO).exists(): return None
    with (carpeta / SELLO).open(encoding="utf-8", newline="") as f:
        return {r["archivo"]: r for r in csv.DictReader(f)}


def diferencias(sello, disco):
    difs = [f"{a}: falta en disco" for a in sorted(sello.keys() - disco.keys())]
    difs += [f"{a}: no está en el sello" for a in sorted(disco.keys() - sello.keys())]
    for a in sorted(sello.keys() & disco.keys()):
        if sha256_file(disco[a]) != sello[a]["sha256"]:
            nota = " — trae fin de línea de Windows (CRLF)" if contar_crlf(disco[a]) else ""
            difs.append(f"{a}: cambió (eran {sello[a]['filas']} filas y son {contar_filas_csv(disco[a])}){nota}")
    return difs


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--verify", action="store_true", help="compara con el sello, sin escribir")
    p.add_argument("--carpeta", type=Path, default=EXTERNOS)
    a = p.parse_args(argv)
    sello, disco = leer_sello(a.carpeta), en_disco(a.carpeta)
    if a.verify and sello is None:
        print(f"[ERROR] no existe {a.carpeta / SELLO}; correr sin --verify primero."); return 2
    difs = diferencias(sello or {}, disco) if sello is not None else []
    if difs: print(f"{len(difs)} diferencia(s) con el sello:", *(f"  - {d}" for d in difs), sep="\n")
    if a.verify:
        if difs:
            print("Si el cambio es a propósito, sellar con  python scripts/auxiliares/sellar_externos.py"); return 1
        print(f"[CLEAN] {len(disco)} CSV externos coinciden con el sello."); return 0
    windows = [n for n, r in sorted(disco.items()) if contar_crlf(r)]
    if windows:
        print("NO se sella, traen fin de línea de Windows:", *(f"  - {n}" for n in windows), sep="\n"); return 3
    with (a.carpeta / SELLO).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(COLUMNAS)
        w.writerows([n, contar_filas_csv(r), r.stat().st_size, sha256_file(r)] for n, r in sorted(disco.items()))
    print(f"Sellados {len(disco)} CSV en {a.carpeta / SELLO}"); return 0


if __name__ == "__main__":
    raise SystemExit(main())
