#!/usr/bin/env python3
"""medir_b207.py — entradas clasificadas como sumario que traen un fallo impreso (B207). Solo lectura.

Para cada entrada con tipo_entrada distinto de `fallo` busca, desde su linea_inicio,
una línea "FALLO DE LA CORTE SUPREMA" y después una línea de firma de juez
(`linea_es_firma_de_juez` del parser). La búsqueda llega hasta la primera línea
"FALLO DE LA CORTE SUPREMA" del caso siguiente (o hasta su linea_inicio si no tiene),
porque el resto del fallo cortado puede haber quedado dentro del rango del siguiente.
Una entrada con las dos cosas es candidata a fallo impreso que el parser cortó antes
de tiempo y clasificó como sumario. Las que sí son sumarios con un fallo de otra
entrada adentro (B192) también aparecen: la lista se adjudica leyendo el tomo.

Uso, desde la raíz del repo:
  python scripts/validacion/medir_b207.py --out salida.csv
  python scripts/validacion/medir_b207.py --outputs carpeta_con_los_csv --out salida.csv

Medido en H244 con parser v47.0: 17 candidatas (14 sumario_editorial y 3 sumario_con_link de B192).
"""
__version__ = "0.1"  # H244: primera versión (B207).

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
import parser as P  # noqa: E402  (fuente única de linea_es_firma_de_juez)

RE_FALLO = re.compile(r"^\s*FALLO DE LA CORTE SUPREMA\s*$")


def medir(outputs, corpus):
    casos = list(csv.DictReader(open(outputs / "csjn_casos.csv", encoding="utf-8")))
    por_archivo = defaultdict(list)
    for c in casos:
        if c["linea_inicio"]:
            por_archivo[c["source_file"]].append(c)
    filas = []
    for archivo, cs in por_archivo.items():
        cs.sort(key=lambda c: int(c["linea_inicio"]))
        ls = (corpus / archivo).read_text(encoding="utf-8").split("\n")
        for i, c in enumerate(cs):
            if c["tipo_entrada"] == "fallo":
                continue
            a = int(c["linea_inicio"])
            if i + 1 < len(cs):
                s = cs[i + 1]
                si, sf = int(s["linea_inicio"]), int(s["linea_fin_real"])
                propios = [k for k in range(si, sf + 1) if RE_FALLO.match(ls[k])]
                b = (propios[0] - 1) if propios else si - 1
            else:
                b = int(c["linea_fin_real"])
            fallo = next((k for k in range(a, b + 1) if RE_FALLO.match(ls[k])), None)
            if fallo is None:
                continue
            firma = next((k for k in range(fallo, b + 1) if P.linea_es_firma_de_juez(ls[k])), None)
            if firma is None:
                continue
            filas.append({
                "caso_id_canonico": c["caso_id_canonico"], "source_file": archivo,
                "tipo_entrada": c["tipo_entrada"], "status_fin": c["status_fin"],
                "linea_inicio": a, "linea_fin_real": c["linea_fin_real"],
                "linea_fallo_de_la_corte": fallo, "linea_firma": firma,
                "fuera_del_rango": "si" if firma > int(c["linea_fin_real"]) else "no",
            })
    return filas


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--outputs", default=str(RAIZ / "output" / "parser"))
    ap.add_argument("--corpus", default=str(RAIZ / "corpus"))
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    filas = medir(Path(args.outputs), Path(args.corpus))
    campos = ["caso_id_canonico", "source_file", "tipo_entrada", "status_fin", "linea_inicio",
              "linea_fin_real", "linea_fallo_de_la_corte", "linea_firma", "fuera_del_rango"]
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"medir_b207 v{__version__} · parser v{P.__version__.split()[0]}")
    print(f"  candidatas: {len(filas)}")
    for f in filas:
        print(f"  {f['caso_id_canonico']} {f['tipo_entrada']} fallo L{f['linea_fallo_de_la_corte']} "
              f"firma L{f['linea_firma']} fuera del rango: {f['fuera_del_rango']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
