"""Consulta del corpus para terceros, versión chica: disidencia por juez.

Lee csjn_casos.csv y _manifest.json de la rama main del repo en GitHub (o de un
clon local con CORPUS_CSJN_LOCAL=<raíz del repo>) y muestra, para cada juez con
un mínimo de fallos firmados, qué proporción votó en disidencia, con su
intervalo de confianza del 95 % (Wilson).

Qué cuenta como firmado: un fallo (tipo_entrada = fallo) en cuya firma está el
juez, según la columna `posiciones`. Disidencia total = "en disidencia";
parcial = "en disidencia parcial". Los sumarios, las acordadas y los editoriales
no cuentan. Solo cubre los tomos 329 a 349 de Fallos (2006 a 2026).

Uso local:
    streamlit run scripts/consulta/app.py
Diseño: diseno_consulta_terceros_2026-12-21 (fuera del repo), H244-33.
"""
__version__ = "0.1"  # H244-33: primera versión, una sola tabla.

import json
import math
import os
import re
import urllib.request
from pathlib import Path

import pandas as pd

REPO = "guillee1010/corpus-csjn"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/output/parser/"
LOCAL = os.environ.get("CORPUS_CSJN_LOCAL")
RE_ANIO = re.compile(r"((?:19|20)\d\d)\s*$")


def _leer(nombre):
    if LOCAL:
        return (Path(LOCAL) / "output" / "parser" / nombre).read_bytes()
    with urllib.request.urlopen(RAW + nombre, timeout=60) as r:
        return r.read()


def commit_main():
    """Los 7 primeros caracteres del commit de main, o una marca si no se puede leer."""
    if LOCAL:
        return "clon local"
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/commits/main",
                                     headers={"Accept": "application/vnd.github.sha"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode()[:7]
    except Exception:
        return "sin leer"


def cargar():
    """(casos, manifiesto). casos: solo fallos, con su año."""
    import io
    casos = pd.read_csv(io.BytesIO(_leer("csjn_casos.csv")), dtype=str,
                        keep_default_na=False,
                        usecols=["caso_id_canonico", "date", "tipo_entrada", "posiciones"])
    casos = casos[casos["tipo_entrada"] == "fallo"].copy()
    casos["anio"] = casos["date"].str.extract(RE_ANIO, expand=False)
    manifiesto = json.loads(_leer("_manifest.json"))
    return casos, manifiesto


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def tabla_disidencias(casos, desde=None, hasta=None, minimo=500):
    """Una fila por juez con al menos `minimo` fallos firmados en el período."""
    sel = casos
    if desde is not None:
        sel = sel[sel["anio"].fillna("0") >= str(desde)]
    if hasta is not None:
        sel = sel[sel["anio"].fillna("9999") <= str(hasta)]
    cuenta = {}
    for pos in sel["posiciones"]:
        if not pos:
            continue
        for juez, p in json.loads(pos).items():
            c = cuenta.setdefault(juez, {"n": 0, "total": 0, "parcial": 0})
            c["n"] += 1
            c["total"] += p == "en disidencia"
            c["parcial"] += p == "en disidencia parcial"
    filas = []
    for juez, c in cuenta.items():
        if c["n"] < minimo:
            continue
        lo, hi = wilson(c["total"], c["n"])
        filas.append({
            "Juez": juez,
            "Firmados": c["n"],
            "% disid. total": round(100 * c["total"] / c["n"], 2),
            "IC 95 %": f"{100 * lo:.1f}–{100 * hi:.1f}",
            "% parcial": round(100 * c["parcial"] / c["n"], 2),
            "Total + parcial": round(100 * (c["total"] + c["parcial"]) / c["n"], 2),
        })
    t = pd.DataFrame(filas, columns=["Juez", "Firmados", "% disid. total", "IC 95 %",
                                     "% parcial", "Total + parcial"])
    return t.sort_values("% disid. total", ascending=False).reset_index(drop=True)


def main():
    import streamlit as st
    st.set_page_config(page_title="Corpus CSJN · disidencias por juez", layout="wide")
    casos, man = st.cache_data(ttl=3600)(cargar)()
    commit = st.cache_data(ttl=3600)(commit_main)()
    parser = man.get("pipeline_scripts", {}).get("parser.py", "?")
    st.caption(f"Datos: rama main de github.com/{REPO} (commit {commit}) · parser v{parser} · "
               f"sello generado el {man.get('generated_at', '?')[:10]}. "
               "La versión citable es la V6 de Dataverse (parser 47.0); "
               "estas cifras pueden diferir de las publicadas allí.")
    st.title("Disidencia por juez, Fallos 329 a 349 (2006–2026)")
    anios = sorted(a for a in casos["anio"].dropna().unique())
    c1, c2, c3 = st.columns(3)
    desde = c1.selectbox("Desde", anios, index=0)
    hasta = c2.selectbox("Hasta", anios, index=len(anios) - 1)
    minimo = c3.number_input("Mínimo de fallos firmados", 1, 5000, 500, step=50)
    t = tabla_disidencias(casos, desde, hasta, minimo)
    st.dataframe(t, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", t.to_csv(index=False).encode("utf-8"),
                       "disidencias_por_juez.csv", "text/csv")
    st.markdown(
        "**Qué cuenta.** Un fallo firmado es una entrada de Fallos clasificada como "
        "fallo en cuya firma está el juez. Disidencia total es la firma "
        "*en disidencia*; parcial, *en disidencia parcial*. No cuentan sumarios, "
        "acordadas ni editoriales, ni las sentencias que no se publican en Fallos. "
        "El intervalo es de Wilson al 95 %. Los fallos sin fecha leída no entran. "
        "Método y variables: CODEBOOK.md del repo.")


if __name__ == "__main__":
    main()
