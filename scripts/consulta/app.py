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
__version__ = "0.2"  # H244-34: suma titulares que no firman por juez (titulares_ausentes), integración por año (firmantes, tribunal completo, conjueces) y regla de mayoría por año (clase de M67, estadisticas/resultados/m67_mayoria_absoluta.csv); suma disidencia parcial y voto propio con su IC por juez, y la unanimidad por año (voting_pattern). // 0.1 H244-33: primera versión, una sola tabla.

import json
import math
import os
import re
import urllib.request
from pathlib import Path

import pandas as pd

REPO = "guillee1010/corpus-csjn"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
LOCAL = os.environ.get("CORPUS_CSJN_LOCAL")
RE_ANIO = re.compile(r"((?:19|20)\d\d)\s*$")


def _leer(nombre, carpeta="output/parser"):
    if LOCAL:
        return (Path(LOCAL) / carpeta / nombre).read_bytes()
    with urllib.request.urlopen(f"{RAW}{carpeta}/{nombre}", timeout=60) as r:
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
                        usecols=["caso_id_canonico", "date", "tipo_entrada", "posiciones",
                                 "voting_pattern", "n_jueces", "is_full_bench", "titulares_ausentes"])
    casos = casos[casos["tipo_entrada"] == "fallo"].copy()
    casos["anio"] = casos["date"].str.extract(RE_ANIO, expand=False)
    manifiesto = json.loads(_leer("_manifest.json"))
    m67 = pd.read_csv(io.BytesIO(_leer("m67_mayoria_absoluta.csv", "estadisticas/resultados")),
                      dtype=str, keep_default_na=False, usecols=["caso_id_canonico", "clase"])
    casos = casos.merge(m67, on="caso_id_canonico", how="left")
    return casos, manifiesto


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def _pct_ic(k, n):
    lo, hi = wilson(k, n)
    return round(100 * k / n, 2), f"{100 * lo:.1f}–{100 * hi:.1f}"


def _periodo(casos, desde=None, hasta=None):
    sel = casos
    if desde is not None:
        sel = sel[sel["anio"].fillna("0") >= str(desde)]
    if hasta is not None:
        sel = sel[sel["anio"].fillna("9999") <= str(hasta)]
    return sel


def tabla_disidencias(casos, desde=None, hasta=None, minimo=500):
    """Una fila por juez con al menos `minimo` fallos firmados en el período."""
    cuenta = {}
    for pos in _periodo(casos, desde, hasta)["posiciones"]:
        if not pos:
            continue
        for juez, p in json.loads(pos).items():
            c = cuenta.setdefault(juez, {"n": 0, "total": 0, "parcial": 0, "voto": 0})
            c["n"] += 1
            c["total"] += p == "en disidencia"
            c["parcial"] += p == "en disidencia parcial"
            c["voto"] += p == "según su voto"
    filas = []
    for juez, c in cuenta.items():
        if c["n"] < minimo:
            continue
        n = c["n"]
        t, t_ic = _pct_ic(c["total"], n)
        pa, pa_ic = _pct_ic(c["parcial"], n)
        v, v_ic = _pct_ic(c["voto"], n)
        filas.append({
            "Juez": juez, "Firmados": n,
            "% disid. total": t, "IC 95 % total": t_ic,
            "% disid. parcial": pa, "IC 95 % parcial": pa_ic,
            "Total + parcial": round(100 * (c["total"] + c["parcial"]) / n, 2),
            "% según su voto": v, "IC 95 % voto": v_ic,
            "% solo mayoría": round(100 * (n - c["total"] - c["parcial"] - c["voto"]) / n, 2),
        })
    columnas = ["Juez", "Firmados", "% disid. total", "IC 95 % total", "% disid. parcial",
                "IC 95 % parcial", "Total + parcial", "% según su voto", "IC 95 % voto",
                "% solo mayoría"]
    t = pd.DataFrame(filas, columns=columnas)
    return t.sort_values("% disid. total", ascending=False).reset_index(drop=True)


def tabla_unanimidad(casos, desde=None, hasta=None):
    """Una fila por año y una del período, según voting_pattern."""
    sel = _periodo(casos, desde, hasta)
    sel = sel[sel["anio"].notna()]

    def fila(nombre, g):
        n = len(g)
        vp = g["voting_pattern"]
        u, u_ic = _pct_ic(int((vp == "unanime").sum()), n)
        return {"Año": nombre, "Fallos": n, "% unánimes": u, "IC 95 % unánimes": u_ic,
                "% con disidencia": round(100 * vp.isin(["disidencia", "mixed"]).sum() / n, 2),
                "% con voto propio": round(100 * vp.isin(["segun_su_voto", "mixed"]).sum() / n, 2),
                "% con las dos": round(100 * (vp == "mixed").sum() / n, 2)}
    filas = [fila(a, g) for a, g in sel.groupby("anio") if len(g)]
    if len(sel):
        filas.append(fila("Período", sel))
    return pd.DataFrame(filas)


def _por_anio(casos, desde, hasta, fila):
    sel = _periodo(casos, desde, hasta)
    sel = sel[sel["anio"].notna()]
    filas = [fila(a, g) for a, g in sel.groupby("anio") if len(g)]
    if len(sel):
        filas.append(fila("Período", sel))
    return pd.DataFrame(filas)


def _p(k, n):
    return round(100 * k / n, 2) if n else None


def tabla_ausencias(casos, desde=None, hasta=None, minimo=500):
    """Por juez: en cuántos fallos era titular en funciones y no firmó."""
    sel = _periodo(casos, desde, hasta)
    sel = sel[sel["is_full_bench"].isin(["0", "1"])]
    cuenta = {}
    for pos, aus in zip(sel["posiciones"], sel["titulares_ausentes"]):
        firmantes = {j for j in (json.loads(pos) if pos else {}) if "(conjuez" not in j}
        ausentes = {a.strip() for a in aus.split("|") if a.strip()}
        for j in firmantes | ausentes:
            c = cuenta.setdefault(j, [0, 0])
            c[0] += 1
            c[1] += j in ausentes
    filas = []
    for juez, (n, k) in cuenta.items():
        if n < minimo:
            continue
        pct, ic = _pct_ic(k, n)
        filas.append({"Juez": juez, "Fallos en funciones": n, "No firma": k,
                      "% no firma": pct, "IC 95 %": ic})
    t = pd.DataFrame(filas, columns=["Juez", "Fallos en funciones", "No firma", "% no firma", "IC 95 %"])
    return t.sort_values("% no firma", ascending=False).reset_index(drop=True)


def tabla_integracion(casos, desde=None, hasta=None):
    """Cuántos jueces firman, tribunal completo y conjueces, por año."""
    def fila(nombre, g):
        n = len(g)
        nj = pd.to_numeric(g["n_jueces"], errors="coerce")
        fb = g["is_full_bench"]
        con_dato = int(fb.isin(["0", "1"]).sum())
        return {"Año": nombre, "Fallos": n,
                "% 3 o menos": _p(int((nj <= 3).sum()), n), "% 4": _p(int((nj == 4).sum()), n),
                "% 5": _p(int((nj == 5).sum()), n), "% 6": _p(int((nj == 6).sum()), n),
                "% 7 o más": _p(int((nj >= 7).sum()), n),
                "% tribunal completo": _p(int((fb == "1").sum()), con_dato),
                "% con conjuez": _p(int(g["posiciones"].str.contains("(conjuez", regex=False).sum()), n)}
    return _por_anio(casos, desde, hasta, fila)


def tabla_mayoria(casos, desde=None, hasta=None):
    """Clase de M67 por año: si el voto que encabeza reúne la mayoría absoluta."""
    def fila(nombre, g):
        n = len(g)
        c = g["clase"]
        return {"Año": nombre, "Fallos": n,
                "% unánime": _p(int((c == "unanime").sum()), n),
                "% cabeza con mayoría absoluta": _p(int((c == "cabeza_con_mayoria_abs").sum()), n),
                "% cabeza sin mayoría absoluta": _p(int((c == "cabeza_sin_mayoria_abs").sum()), n),
                "Cabeza sin mayoría (n)": int((c == "cabeza_sin_mayoria_abs").sum()),
                "% por cuestiones": _p(int((c == "por_cuestiones").sum()), n),
                "% sin cabeza": _p(int((c == "sin_cabeza").sum()), n)}
    return _por_anio(casos, desde, hasta, fila)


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
    st.title("Cómo votan los jueces, Fallos 329 a 349 (2006–2026)")
    anios = sorted(a for a in casos["anio"].dropna().unique())
    c1, c2, c3 = st.columns(3)
    desde = c1.selectbox("Desde", anios, index=anios.index("2006") if "2006" in anios else 0)
    hasta = c2.selectbox("Hasta", anios, index=len(anios) - 1)
    minimo = c3.number_input("Mínimo de fallos firmados", 1, 5000, 500, step=50)
    st.subheader("Posición de cada juez")
    t = tabla_disidencias(casos, desde, hasta, minimo)
    st.dataframe(t, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", t.to_csv(index=False).encode("utf-8"),
                       "posiciones_por_juez.csv", "text/csv", key="d1")
    st.subheader("Unanimidad por año")
    u = tabla_unanimidad(casos, desde, hasta)
    st.dataframe(u, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", u.to_csv(index=False).encode("utf-8"),
                       "unanimidad_por_anio.csv", "text/csv", key="d2")
    st.subheader("Cuántos jueces firman y tribunal completo, por año")
    i = tabla_integracion(casos, desde, hasta)
    st.dataframe(i, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", i.to_csv(index=False).encode("utf-8"),
                       "integracion_por_anio.csv", "text/csv", key="d3")
    st.subheader("Titulares que no firman, por juez")
    a = tabla_ausencias(casos, desde, hasta, minimo)
    st.dataframe(a, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", a.to_csv(index=False).encode("utf-8"),
                       "titulares_que_no_firman.csv", "text/csv", key="d5")
    st.markdown(
        "**Titulares que no firman.** Para cada juez, los fallos en que era titular en "
        "funciones (por su fecha) y cuántos de ellos no firmó. El dataset no distingue "
        "abstención, excusación, licencia ni recusación: solo sabe que no firma. Se cuentan "
        "los fallos en que la integración se puede saber (tribunal completo con dato).")
    st.subheader("Regla de mayoría, por año")
    r = tabla_mayoria(casos, desde, hasta)
    st.dataframe(r, hide_index=True, width="stretch")
    st.download_button("Descargar CSV", r.to_csv(index=False).encode("utf-8"),
                       "mayoria_por_anio.csv", "text/csv", key="d4")
    st.markdown(
        "**Integración.** Se cuentan los jueces que firman el fallo, conjueces incluidos. "
        "Tribunal completo es que firman todos los titulares en funciones a la fecha del "
        "fallo (los conjueces no cuentan y una vacante achica el total); se calcula sobre "
        "los fallos en que se puede saber. Con conjuez: firma al menos un conjuez.\n\n"
        "**Regla de mayoría.** El voto que encabeza es el que firman los jueces sin "
        "calificador, aunque lo firme uno solo. Con mayoría absoluta: lo firman más de la "
        "mitad de los que firman el fallo. Sin mayoría absoluta: la decisión se forma "
        "sumando votos propios. Por cuestiones: el fallo decide por mayorías distintas en "
        "cada cuestión (lectura en el tomo). Sin cabeza: ningún juez firma sin "
        "calificador. Tabla M67 del repo (estadisticas/resultados/m67_mayoria_absoluta.csv).")
    st.markdown(
        "**Qué cuenta.** El universo son las entradas de Fallos clasificadas como fallo "
        "(no cuentan sumarios, acordadas ni editoriales, ni las sentencias que no se "
        "publican en Fallos). Un fallo firmado por un juez es uno en cuya firma está.\n\n"
        "- **Disidencia total:** firma *en disidencia*. **Parcial:** *en disidencia parcial*.\n"
        "- **Según su voto:** el juez acompaña la decisión con un voto propio (voto "
        "concurrente). **Solo mayoría:** firma la mayoría sin calificador.\n"
        "- **Unánime:** todos los firmantes suscriben el voto de la mayoría, sin disidencia "
        "ni voto propio. **Con las dos:** el fallo tiene a la vez disidencia y voto propio.\n\n"
        "**Lo que el dataset no distingue.** Abstención, excusación, licencia y vacancia: "
        "solo se sabe que un titular en funciones no firma, así que no hay tabla de "
        "abstenciones. Tampoco se cuentan las posiciones que un juez anuncia dentro del "
        "voto común (por ejemplo, que se remite a una disidencia anterior), porque la "
        "posición sale de la firma y de los encabezados de los votos.\n\n"
        "**Años.** Faltan 2012 y 2013: los tomos 335 y 336 están fuera del corpus porque "
        "sus firmas son imagen. Los años anteriores a 2006 son unos pocos fallos cuya fecha "
        "leída es la de un precedente transcripto; por eso el período arranca en 2006.\n\n"
        "El intervalo es de Wilson al 95 %. Los fallos sin fecha leída no entran. "
        "Método y variables: CODEBOOK.md del repo.")


if __name__ == "__main__":
    main()
