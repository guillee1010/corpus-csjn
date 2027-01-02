#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""construir_bases.py — los dos archivos listos para usar, uno por caso y otro por juez (H317, D46 a D52)

No calcula nada. Une por `caso_id_canonico` archivos que ya escribieron el parser y los derivers y elige columnas y filas.

  csjn_base_por_caso.csv   una fila por fallo (`tipo_entrada = fallo`), con las columnas de los siete archivos de TABLAS
  csjn_base_por_juez.csv   una fila por juez y por fallo, las mismas de csjn_casos_votos.csv. Lleva las columnas del juez
                           (las de csjn_casos_votos.csv que no están en csjn_casos.csv) y después las de la base por caso

Qué no va. `outcome`, que es una señal interna del parser (D47), y `texto_voto`, que queda en csjn_casos_votos.csv (D49).
Una columna que está en dos archivos, como `es_queja`, va una sola vez y tiene que traer el mismo valor en los dos.

Orden de las columnas. Primero las de PRIMERO, que son las que más se consultan. Las demás siguen en el orden de sus
archivos, así que una columna nueva de un archivo de origen entra sola.

Una celda de las columnas de csjn_casos_inconstitucionalidad.csv está vacía cuando el fallo no está en ese archivo. Los
otros seis tienen una fila por cada entrada. Si falta alguna, el script frena y no escribe nada.

scripts/tests/check_bases.py comprueba, con su propia lectura, que los dos archivos son iguales a la unión.

Uso: python scripts/pipeline/construir_bases.py [--carpeta output/parser]
     Lee y escribe en la misma carpeta.
"""
__version__ = "1.0"  # H317
import argparse, csv, sys
from pathlib import Path

try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

PARSER = Path(__file__).resolve().parents[2] / "output" / "parser"
CLAVE = "caso_id_canonico"
CASOS, VOTOS, INCONST = "csjn_casos.csv", "csjn_casos_votos.csv", "csjn_casos_inconstitucionalidad.csv"
TABLAS = [CASOS, "csjn_casos_recursos.csv", "csjn_casos_materia.csv", "csjn_casos_partes.csv",
          "csjn_casos_dictamen.csv", "csjn_casos_arbitrariedad.csv", INCONST]
NO_VAN = ("outcome", "texto_voto")
PRIMERO = [CLAVE, "tomo", "date_iso", "case_name_indice", "tribunal_origen", "via_recurso", "es_queja", "is_originaria",
           "materia", "admisibilidad", "disposicion", "parte_ganadora", "is_merit_decision", "voting_pattern", "n_jueces",
           "jueces"]
BASE_CASO, BASE_JUEZ = "csjn_base_por_caso.csv", "csjn_base_por_juez.csv"


def leer(ruta):
    """(columnas, filas) de un CSV."""
    with open(ruta, encoding="utf-8", newline="") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def frenar(motivo):
    sys.exit(f"[construir_bases] NO se escribió nada. {motivo}")


def unir(carpeta):
    """(columnas, {caso: fila}) de la base por caso, en el orden de csjn_casos.csv."""
    columnas, base = [], {}
    for nombre in TABLAS:
        propias, filas = leer(carpeta / nombre)
        por_caso = {f[CLAVE]: f for f in filas}
        if len(por_caso) != len(filas):
            frenar(f"{nombre} tiene más de una fila para un mismo caso.")
        if nombre == CASOS:
            base = {c: {} for c, f in por_caso.items() if f["tipo_entrada"] == "fallo"}
        faltan = [c for c in base if c not in por_caso]
        if faltan and nombre != INCONST:
            frenar(f"{nombre} no tiene {len(faltan)} fallos de {CASOS}, por ejemplo {faltan[0]}.")
        propias = [c for c in propias if c not in NO_VAN]
        for caso, fila in base.items():
            origen = por_caso.get(caso, {CLAVE: caso})
            for c in propias:
                valor = origen.get(c, "")
                if fila.setdefault(c, valor) != valor:
                    frenar(f"{caso}: `{c}` dice “{fila[c]}” en un archivo y “{valor}” en {nombre}.")
        columnas += [c for c in propias if c not in columnas]
    faltan = [c for c in PRIMERO if c not in columnas]
    if faltan:
        frenar(f"Ningún archivo de origen tiene {', '.join(faltan)}, que va entre las primeras columnas.")
    return PRIMERO + [c for c in columnas if c not in PRIMERO], base


def escribir(ruta, columnas, filas):
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columnas)
        n = 0
        for n, fila in enumerate(filas, 1):
            w.writerow([fila[c] for c in columnas])
    print(f"[construir_bases v{__version__}] {n} filas, {len(columnas)} columnas, "
          f"{ruta.stat().st_size / 1e6:.1f} MB -> {ruta.name}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--carpeta", type=Path, default=PARSER, help="donde están los CSV de origen y donde escribe los dos")
    carpeta = ap.parse_args().carpeta
    columnas, base = unir(carpeta)
    de_votos, votos = leer(carpeta / VOTOS)
    del_caso, _ = leer(carpeta / CASOS)
    del_juez = [c for c in de_votos if c not in del_caso and c not in NO_VAN]
    sueltos = {v[CLAVE] for v in votos} ^ set(base)
    if sueltos:
        frenar(f"{VOTOS} y los fallos de {CASOS} no son los mismos, por ejemplo {sorted(sueltos)[0]}.")
    escribir(carpeta / BASE_CASO, columnas, base.values())
    escribir(carpeta / BASE_JUEZ, [CLAVE, *del_juez, *columnas[1:]],
             ({**base[v[CLAVE]], **{c: v[c] for c in del_juez}} for v in votos))


if __name__ == "__main__":
    main()
