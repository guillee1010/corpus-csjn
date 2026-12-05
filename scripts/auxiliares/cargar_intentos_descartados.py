#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cargar_intentos_descartados.py — escribe en su lugar los intentos descartados de una tabla aprobada.

Ubicación en el repo: scripts/auxiliares/cargar_intentos_descartados.py
Solo biblioteca estándar. No toca scripts/pipeline/ ni output/.

Sesión H234 (U4.4 de la pasada histórica de intentos descartados).

QUÉ HACE
  Lee la tabla aprobada (CSV con las columnas codigo, deuda, sesion, que_se_probo, por_que_se_descarto,
  relato) y escribe cada fila donde la convención de deuda/README.md la manda.
    - deuda abierta  → tabla de la sección "## Intentos descartados" de deuda/CODIGO.md (si la sección dice
                       "Ninguno registrado.", la reemplaza por la tabla; si ya hay filas, agrega las nuevas).
    - deuda cerrada  → tabla de deuda/INTENTOS_DE_CERRADAS.md (con el código en la primera columna).
  Las filas ya escritas no se tocan. Una fila nueva cuya (deuda, sesión, qué se probó) ya está se saltea,
  así que correrlo dos veces no duplica. Cada sección queda ordenada por sesión (las cerradas, por código).

  Por defecto NO escribe. Muestra el plan. Con --aplicar escribe. Después hay que correr el generador
  (python scripts/auxiliares/generar_tablero_deuda.py) y --check.

CONTROLES ANTES DE ESCRIBIR (si alguno falla no se escribe nada)
  - una deuda abierta tiene que tener su archivo, con la sección y la tabla (o "Ninguno registrado.");
  - una deuda cerrada tiene que ser título de DEUDA_CERRADA.md y no tener archivo abierto;
  - las seis columnas con texto; las barras | se escapan;
  - lo escrito se vuelve a leer con el lector del generador y tiene que dar las filas esperadas.
"""
import argparse
import csv
import importlib.util
import re
import sys
from pathlib import Path

__version__ = "0.1"  # H234: versión inicial (U4.4)

RAIZ = Path(__file__).resolve().parents[2]
TABLA_DEFECTO = "_meta/deuda/intentos_aprobados_h234.csv"
CAB_ABIERTA = ["| Sesión | Qué se probó | Por qué se descartó | Relato |", "|---|---|---|---|"]
CAB_CERRADA = ["| Código | Sesión | Qué se probó | Por qué se descartó | Relato |", "|---|---|---|---|---|"]


def cargar_generador(raiz):
    spec = importlib.util.spec_from_file_location("generar_tablero_deuda", Path(raiz) / "scripts/auxiliares/generar_tablero_deuda.py")
    m = importlib.util.module_from_spec(spec)
    sys.modules["generar_tablero_deuda"] = m
    spec.loader.exec_module(m)
    return m


def celda(s):
    return " ".join(s.split()).replace("|", "\\|")


def clave_sesion(s):
    m = re.search(r"H(\d+)", s)
    return int(m.group(1)) if m else 10 ** 6


def fila_md(cols):
    return "| " + " | ".join(celda(c) for c in cols) + " |"


def reescribir_seccion(lineas, sec, cab, existentes, nuevas, clave):
    """Devuelve las líneas del archivo con la sección `sec` rehecha: filas existentes (verbatim) más nuevas, ordenadas."""
    ini = lineas.index(sec) + 1
    fin = next((i for i in range(ini, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
    todas = [(clave(f), 0, i, l) for i, (f, l) in enumerate(existentes)] + [(clave(f), 1, i, l) for i, (f, l) in enumerate(nuevas)]
    todas.sort(key=lambda x: (x[0], x[1], x[2]))
    cuerpo = [""] + cab + [x[3] for x in todas] + [""]
    return lineas[:ini] + cuerpo + lineas[fin:]


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Escribe en su lugar los intentos descartados de una tabla aprobada.")
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--tabla", default=TABLA_DEFECTO)
    ap.add_argument("--aplicar", action="store_true", help="escribe los archivos (sin esto solo muestra el plan)")
    a = ap.parse_args(argv)
    raiz = Path(a.raiz)
    g = cargar_generador(raiz)
    filas = list(csv.DictReader(open(raiz / a.tabla, encoding="utf-8-sig")))
    errores = []
    for i, f in enumerate(filas, 2):
        for k in ("codigo", "deuda", "sesion", "que_se_probo", "por_que_se_descarto", "relato"):
            if not (f.get(k) or "").strip():
                errores.append("fila %d (%s): falta %s" % (i, f.get("codigo"), k))
        if f["deuda"] not in ("abierta", "cerrada"):
            errores.append("fila %d: deuda debe ser abierta o cerrada" % i)
    cerradas = {c for c, _ in g.titulos_cerradas((raiz / g.CERRADAS).read_text(encoding="utf-8"))}
    nuevos_archivos, plan = {}, []

    # --- abiertas, un archivo por código
    por_cod = {}
    for f in filas:
        if f["deuda"] == "abierta":
            por_cod.setdefault(f["codigo"], []).append(f)
    for cod, fs in sorted(por_cod.items(), key=lambda kv: g.clave_codigo(kv[0])):
        rel = "%s/%s.md" % (g.DIR_DEUDA, cod)
        p = raiz / rel
        if not p.exists():
            errores.append("%s: no existe el archivo de la deuda abierta" % rel)
            continue
        lineas = p.read_text(encoding="utf-8").split("\n")
        try:
            previas = g.leer_archivo_deuda("\n".join(lineas), p.name)[2]
        except ValueError as e:
            errores.append("%s: %s" % (rel, e))
            continue
        ini = lineas.index(g.SEC_INTENTOS) + 1
        fin = next((i for i in range(ini, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
        crudas = [l for l in lineas[ini:fin] if l.strip()]
        existentes = [] if crudas == [g.SIN_INTENTOS] else [(g.celdas(l), l) for l in crudas[2:]]
        ya = {(c[0], c[1]) for c, _ in existentes}
        nuevas = []
        for f in fs:
            cols = [f["sesion"], f["que_se_probo"], f["por_que_se_descarto"], f["relato"]]
            if (f["sesion"], " ".join(f["que_se_probo"].split())) in ya:
                plan.append("saltea (ya está) %s %s" % (cod, f["sesion"]))
                continue
            nuevas.append((cols, fila_md(cols)))
        if not nuevas:
            continue
        nuevas_lineas = reescribir_seccion(lineas, g.SEC_INTENTOS, CAB_ABIERTA, existentes, nuevas, lambda c: clave_sesion(c[0]))
        txt = "\n".join(nuevas_lineas)
        try:
            leidas = g.leer_archivo_deuda(txt, p.name)[2]
        except ValueError as e:
            errores.append("%s: lo escrito no se puede leer (%s)" % (rel, e))
            continue
        if len(leidas) != len(existentes) + len(nuevas):
            errores.append("%s: se esperaban %d filas y el lector devuelve %d" % (rel, len(existentes) + len(nuevas), len(leidas)))
            continue
        nuevos_archivos[rel] = txt
        plan.append("%-26s +%d fila(s) (quedan %d)" % (rel, len(nuevas), len(leidas)))

    # --- cerradas, un solo archivo
    cer = [f for f in filas if f["deuda"] == "cerrada"]
    if cer:
        rel = g.INTENTOS_CERRADAS
        lineas = (raiz / rel).read_text(encoding="utf-8").split("\n")
        ini = lineas.index(g.SEC_INTENTOS) + 1
        fin = next((i for i in range(ini, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
        crudas = [l for l in lineas[ini:fin] if l.strip()]
        existentes = [] if crudas == [g.SIN_INTENTOS] else [(g.celdas(l), l) for l in crudas[2:]]
        ya = {(c[0], c[1], c[2]) for c, _ in existentes}
        nuevas = []
        for f in cer:
            if f["codigo"] not in cerradas:
                errores.append("%s no es título de %s" % (f["codigo"], g.CERRADAS))
                continue
            if (raiz / g.DIR_DEUDA / (f["codigo"] + ".md")).exists():
                errores.append("%s está abierta; su intento va en su archivo" % f["codigo"])
                continue
            if (f["codigo"], f["sesion"], " ".join(f["que_se_probo"].split())) in ya:
                plan.append("saltea (ya está) %s %s" % (f["codigo"], f["sesion"]))
                continue
            cols = [f["codigo"], f["sesion"], f["que_se_probo"], f["por_que_se_descarto"], f["relato"]]
            nuevas.append((cols, fila_md(cols)))
        if nuevas:
            nl = reescribir_seccion(lineas, g.SEC_INTENTOS, CAB_CERRADA, existentes, nuevas,
                                    lambda c: (g.clave_codigo(c[0]), clave_sesion(c[1])))
            txt = "\n".join(nl)
            try:
                leidas = g.leer_intentos(txt.split("\n"), 5)
            except ValueError as e:
                errores.append("%s: lo escrito no se puede leer (%s)" % (rel, e))
                leidas = None
            if leidas is not None and len(leidas) != len(existentes) + len(nuevas):
                errores.append("%s: se esperaban %d filas y el lector devuelve %d" % (rel, len(existentes) + len(nuevas), len(leidas)))
            elif leidas is not None:
                nuevos_archivos[rel] = txt
                plan.append("%-26s +%d fila(s) (quedan %d)" % (rel, len(nuevas), len(leidas)))

    print("\n".join(plan))
    if errores:
        print("\nNO se escribe nada. Errores (%d):" % len(errores))
        print("\n".join("  - " + e for e in errores))
        return 1
    if not a.aplicar:
        print("\nSolo plan (%d archivos). Con --aplicar escribe." % len(nuevos_archivos))
        return 0
    for rel, txt in nuevos_archivos.items():
        (raiz / rel).write_bytes(txt.encode("utf-8"))
    print("\nEscritos %d archivos. Falta correr el generador y --check." % len(nuevos_archivos))
    return 0


if __name__ == "__main__":
    sys.exit(main())
