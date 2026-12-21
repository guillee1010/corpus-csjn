#!/usr/bin/env python3
"""medir_b206.py — fallos que leen la firma del fallo anterior (B206). Solo lectura.

Para cada fallo ubica en el tomo la firma que leyó el parser (`firma_raw` de
csjn_casos_textos.csv, comparada solo en letras y dígitos contra las líneas del
rango [linea_inicio, linea_fin_real]) y lo marca si esa firma cae dentro del rango
del caso anterior del mismo archivo (linea_fin_real del anterior >= línea de la
firma). Es la señal de B206: el fallo arrancó en el encabezado de una página donde
todavía termina el anterior y se quedó con su firma.

También informa, para cada par de casos consecutivos del mismo archivo, las líneas
de firma de juez (`linea_es_firma_de_juez` del parser) que no caen en ningún rango.

Uso, desde la raíz del repo:
  python scripts/validacion/medir_b206.py --out salida.csv
  python scripts/validacion/medir_b206.py --outputs carpeta_con_los_csv --out salida.csv
Con --esperar N termina con código 1 si los fallos marcados no son N (candado).

Medido en H244: 16 con parser v46.1 y 0 con parser v47.0.

Desde v0.2 (parser 47.4, B186): un fallo citado en la nota "(*) Dicha sentencia dice
así" de otro, que el índice lista como entrada propia, comparte renglones con el
fallo que lo cita, que se extiende sobre su bloque. Esos pares los saca la misma
función del parser (`_b186_mascaras`) y no cuentan como B206; se informan aparte.
"""
__version__ = "0.2"  # H244-23: exime los pares fallo anfitrión y precedente que detecta la regla de B186 del parser (_b186_mascaras), porque el anfitrión se extiende a propósito sobre el bloque del precedente // 0.1 H244: primera versión (B206).

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
import parser as P  # noqa: E402  (fuente única de linea_es_firma_de_juez)

csv.field_size_limit(2**31 - 1)


def _alfanum(texto):
    return re.sub(r"[^0-9a-záéíóúüñ]", "", texto.lower())


def lineas_de_firma(firma_raw, lines, li, lf):
    """Líneas del rango donde empieza un texto igual a firma_raw (solo letras y dígitos)."""
    fr = _alfanum(firma_raw or "")
    if not fr:
        return []
    res = []
    for k in range(li, min(lf, len(lines) - 1) + 1):
        a = _alfanum(lines[k])
        if not a or not fr.startswith(a[:len(fr)]):
            continue
        if _alfanum(" ".join(lines[k:k + 12])).startswith(fr):
            res.append(k)
    return res


def pares_b186(corpus, localizados, mapa):
    """{precedente: anfitrión} según la regla de B186 del parser, archivo por archivo."""
    filas = list(csv.DictReader(open(localizados, encoding="utf-8")))
    headers = P.cargar_proximos_headers(mapa)
    por_archivo = defaultdict(list)
    for r in filas:
        if r.get("archivo") and r.get("linea_inicio"):
            por_archivo[r["archivo"]].append(r)
    pares = {}
    for archivo, rs in por_archivo.items():
        rs.sort(key=lambda r: int(r["linea_inicio"]))
        ruta = corpus / archivo
        if not ruta.exists():
            continue
        lines = ruta.read_text(encoding="utf-8").split("\n")
        hdr = []
        for t in {int(r["tomo"]) for r in rs}:
            hdr.extend(headers.get((t, archivo), []))
        hdr.sort()
        pares.update(P._b186_mascaras(lines, rs, hdr)[2])
    return pares


def medir(outputs, corpus, pares=None):
    pares = pares or {}
    casos = list(csv.DictReader(open(outputs / "csjn_casos.csv", encoding="utf-8")))
    firma = {r["caso_id_canonico"]: r["firma_raw"]
             for r in csv.DictReader(open(outputs / "csjn_casos_textos.csv", encoding="utf-8"))}
    lineas = {}
    por_archivo = defaultdict(list)
    for c in casos:
        if c["linea_inicio"] and c["linea_fin_real"]:
            por_archivo[c["source_file"]].append(c)
    filas = []
    for archivo, cs in por_archivo.items():
        cs.sort(key=lambda c: (int(c["linea_inicio"]), int(c["linea_fin_real"])))
        if archivo not in lineas:
            lineas[archivo] = (corpus / archivo).read_text(encoding="utf-8").split("\n")
        ls = lineas[archivo]
        for i, c in enumerate(cs):
            li, lf = int(c["linea_inicio"]), int(c["linea_fin_real"])
            anterior = cs[i - 1] if i else None
            siguiente = cs[i + 1] if i + 1 < len(cs) else None
            marcas, fl = [], ""
            if c["tipo_entrada"] == "fallo":
                ubic = lineas_de_firma(firma.get(c["caso_id_canonico"]), ls, li, lf)
                fl = ubic[0] if ubic else ""
                if fl != "" and anterior and fl <= int(anterior["linea_fin_real"]):
                    if pares.get(c["caso_id_canonico"]) == anterior["caso_id_canonico"]:
                        marcas.append("precedente_b186")
                    else:
                        marcas.append("firma_en_rango_del_anterior")
            huerfanas = []
            if siguiente:
                huerfanas = [k for k in range(lf + 1, int(siguiente["linea_inicio"]))
                             if P.linea_es_firma_de_juez(ls[k])]
            if huerfanas:
                marcas.append("firma_huerfana_despues")
            filas.append({
                "caso_id_canonico": c["caso_id_canonico"], "source_file": archivo,
                "tipo_entrada": c["tipo_entrada"], "status_localizacion": c["status_localizacion"],
                "linea_inicio": li, "linea_fin_real": lf, "linea_firma": fl,
                "caso_anterior": anterior["caso_id_canonico"] if anterior else "",
                "linea_fin_real_anterior": anterior["linea_fin_real"] if anterior else "",
                "n_jueces": c["n_jueces"], "jueces": c["jueces"],
                "lineas_firma_huerfana": " ".join(map(str, huerfanas)),
                "marcas": " | ".join(marcas),
            })
    return filas


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--outputs", default=str(RAIZ / "output" / "parser"))
    ap.add_argument("--corpus", default=str(RAIZ / "corpus"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--esperar", type=int, default=None)
    ap.add_argument("--localizados", default=str(RAIZ / "output" / "localizacion" / "fallos_localizados.csv"))
    ap.add_argument("--mapa", default=str(RAIZ / "output" / "mapa" / "mapa_paginas.csv"))
    args = ap.parse_args()
    pares = pares_b186(Path(args.corpus), args.localizados, args.mapa)
    filas = medir(Path(args.outputs), Path(args.corpus), pares)
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    marcados = [f["caso_id_canonico"] for f in filas if "firma_en_rango_del_anterior" in f["marcas"]]
    huerf = sum(1 for f in filas if "firma_huerfana_despues" in f["marcas"])
    print(f"medir_b206 v{__version__} · parser v{P.__version__.split()[0]}")
    print(f"  fallos con la firma en el rango del anterior: {len(marcados)} {marcados}")
    eximidos = [f["caso_id_canonico"] for f in filas if "precedente_b186" in f["marcas"]]
    print(f"  casos con una firma de juez huérfana después: {huerf}")
    print(f"  precedentes de B186 dentro del fallo que los cita (no cuentan): {len(eximidos)} {eximidos}")
    if args.esperar is not None and len(marcados) != args.esperar:
        print(f"[candado B206] FALLA: se esperaban {args.esperar}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
