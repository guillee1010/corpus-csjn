"""Cálculos de la consulta del corpus (sin Streamlit, para poder probarlos).

Todo sale de csjn_casos.csv (fallos) y de estadisticas/resultados/m67_mayoria_absoluta.csv.
`firmas()` arma una tabla larga, una fila por fallo y juez que firma o que, siendo
titular en funciones, no firma. Las demás funciones agregan esa tabla.

H244-35 (pedido del operador): herramienta de análisis por juez y año.
"""
__version__ = "0.5"  # H302: division_anual(), cuántos fallos por año son unánimes, tienen voto concurrente o disidencia. // 0.4 H273: wilson sale de scripts/pipeline/comunes.py (mejora 9 de la auditoría del 27/12); los extremos del intervalo quedan entre 0 y 1. // 0.3 H244-35: fallos_con_deuda() junta los fallos con deuda abierta del parser (is_full_bench_vacio, líneas de base de M68 y M71, B204) para la casilla que los excluye; firmas() ya no los saltea por su cuenta. // 0.2: firmas() deja fuera los fallos sin integración (is_full_bench vacío: firma que el parser lee mal, con deuda abierta); 0.1 primera versión.

import json
from itertools import combinations

import pandas as pd

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from comunes import wilson  # noqa: E402

ESTADOS = ["mayoria", "según su voto", "en disidencia", "en disidencia parcial", "no firma"]
ANIOS_SIN_DATOS = ["2012", "2013"]   # tomos 335 y 336, fuera del corpus

# Fallos desde 2006 con is_full_bench vacío: la firma que lee el parser no es la del fallo.
# Quedan fuera de las cuentas por juez. Deudas abiertas en deuda/.
FIRMA_DUDOSA = {
    "329_p1092": "Rosatti firma como conjuez en 2006 y se lo lee como titular (B204)",
    "329_p2063": "se lee la firma del fallo anterior (B206)",
    "329_p3148": "Belluscio y López salen de una disidencia citada (B186)",
    "339_p270": "se lee como firma la prosa que nombra a los jueces recusados (B169)",
    "347_p520": "se lee la firma del resolutorio de la excusación de Rosatti (B205)",
    "348_p1553": "Belluscio es el abogado del epílogo (B204)",
}


def pct(k, n):
    return round(100 * k / n, 2) if n else None


def es_conjuez(juez):
    return "(conjuez" in juez


def fallos_con_deuda(vacio, m68_pool, m68_juez, m71):
    """{caso: [motivos]} de los fallos con un error conocido del parser y deuda abierta.

    Fuentes, todas del repo: _meta/jueces/is_full_bench_vacio.csv (firma que no es la del
    fallo; su columna deuda), las líneas de base de los candados M68 (encabezado del voto y
    posición de la firma no coinciden) y M71 (las palabras de los votos no suman las del
    fallo), y los dos fallos de B204 que no figuran en ninguna lista.
    """
    motivos = {}

    def sumar(ids, texto):
        for i in ids:
            motivos.setdefault(i, [])
            if texto not in motivos[i]:
                motivos[i].append(texto)
    for cid, deuda in zip(vacio["caso_id_canonico"], vacio["deuda"]):
        sumar([cid], f"{deuda}: firma que no es la del fallo")
    sumar(m68_pool["caso_id_canonico"], "M68: posiciones que no cierran con los votos")
    sumar(m68_juez["caso_id_canonico"], "M68: encabezado del voto y firma no coinciden")
    sumar(m71["caso_id_canonico"], "M71: las palabras de los votos no cierran")
    for cid in ("329_p1092", "348_p1553"):
        sumar([cid], "B204: " + FIRMA_DUDOSA[cid].replace(" (B204)", ""))
    return motivos


def preparar(casos):
    """Agrega a cada fallo los titulares en funciones y la integración."""
    casos = casos.copy()
    func, integ = [], []
    for pos, aus, fb in zip(casos["posiciones"], casos["titulares_ausentes"], casos["is_full_bench"]):
        if fb not in ("0", "1"):
            func.append(float("nan"))
            integ.append("sin dato")
            continue
        firm = {j for j in (json.loads(pos) if pos else {}) if not es_conjuez(j)}
        ausentes = {a.strip() for a in aus.split("|") if a.strip()}
        t = firm | ausentes
        func.append(len(t))
        integ.append(" · ".join(sorted(t)))
    casos["n_funciones"] = func
    casos["integracion"] = integ
    rangos = (casos[casos["integracion"] != "sin dato"].groupby("integracion")["anio"]
              .agg(lambda s: f"{s.min()}–{s.max()}" if s.min() != s.max() else s.min()))
    casos["integracion_rotulo"] = casos["integracion"].map(
        lambda i: f"{i} ({rangos[i]})" if i in rangos else i)
    return casos


def firmas(casos):
    """Una fila por fallo y juez: estado de su firma, o 'no firma' si era titular y no firmó."""
    filas = []
    cols = ["caso_id_canonico", "anio", "posiciones", "titulares_ausentes", "is_full_bench",
            "voting_pattern", "integracion_rotulo", "n_funciones"]
    for cid, anio, pos, aus, fb, vp, integ, nf in casos[cols].itertuples(index=False):
        for juez, p in (json.loads(pos) if pos else {}).items():
            filas.append((cid, anio, juez, p, vp, integ, nf, es_conjuez(juez)))
        if fb in ("0", "1"):
            for a in aus.split("|"):
                if a.strip():
                    filas.append((cid, anio, a.strip(), "no firma", vp, integ, nf, False))
    return pd.DataFrame(filas, columns=["caso_id_canonico", "anio", "juez", "estado",
                                        "voting_pattern", "integracion", "n_funciones",
                                        "conjuez"])


def serie_juez(f, jueces=None, por="anio"):
    """Por juez y por año (o integración): conteos y porcentajes con su n."""
    g = f if jueces is None else f[f["juez"].isin(jueces)]
    filas = []
    for (juez, clave), d in g.groupby(["juez", por]):
        e = d["estado"]
        firmados = int((e != "no firma").sum())
        no_firma = int((e == "no firma").sum())
        en_func = int(len(d[d["n_funciones"].notna()])) if not d["conjuez"].any() else None
        divididos = d[(e != "no firma") & (d["voting_pattern"] != "unanime")]
        cabeza_div = int((divididos["estado"] == "mayoria").sum())
        fila = {"Juez": juez, ("Año" if por == "anio" else "Integración"): clave,
                "Firmados": firmados}
        for est, nombre in [("en disidencia", "Disid. total"), ("en disidencia parcial", "Disid. parcial"),
                            ("según su voto", "Según su voto")]:
            k = int((e == est).sum())
            fila[f"{nombre} (n)"] = k
            fila[f"{nombre} (%)"] = pct(k, firmados)
        fila["Fallos divididos firmados"] = len(divididos)
        fila["Firma la cabeza en divididos (n)"] = cabeza_div
        fila["Firma la cabeza en divididos (%)"] = pct(cabeza_div, len(divididos))
        fila["En funciones (n)"] = en_func
        fila["No firma (n)"] = no_firma if en_func is not None else None
        fila["No firma (%)"] = pct(no_firma, en_func) if en_func else None
        filas.append(fila)
    t = pd.DataFrame(filas)
    for col in ("En funciones (n)", "No firma (n)"):
        if col in t:
            t[col] = t[col].astype("Int64")
    return t


DIVISION = {"unanime": "Unánime", "segun_su_voto": "Con voto concurrente",
            "mixed": "Con voto concurrente y disidencia", "disidencia": "Con disidencia"}


def division_anual(casos):
    """Por año, cuántos fallos caen en cada clase de `voting_pattern`. Las cuatro suman 100 %."""
    filas = []
    for anio, g in casos.groupby("anio"):
        vp = g["voting_pattern"]
        fila = {"Año": anio, "Fallos": len(g)}
        for clave, nombre in DIVISION.items():
            k = int((vp == clave).sum())
            fila[f"{nombre} (n)"], fila[f"{nombre} (%)"] = k, pct(k, len(g))
        filas.append(fila)
    return pd.DataFrame(filas)


def margen_regla(casos, regla="absoluta", fijo=3):
    """Jueces en funciones menos votos exigidos, por fallo, y lo que pasa en cada margen."""
    c = casos[casos["n_funciones"].notna()].copy()
    n = c["n_funciones"].astype(int)
    c["votos_exigidos"] = (n // 2 + 1) if regla == "absoluta" else fijo
    c["margen"] = n - c["votos_exigidos"]
    filas = []
    for (nf, ve, m), g in c.groupby(["n_funciones", "votos_exigidos", "margen"]):
        k = len(g)
        vp = g["voting_pattern"]
        lo, hi = wilson(int((vp == "unanime").sum()), k)
        filas.append({
            "Jueces en funciones": int(nf), "Votos exigidos": int(ve),
            "Margen (pueden no acompañar)": int(m), "Fallos": k,
            "Años": f"{g['anio'].min()}–{g['anio'].max()}",
            "% unánimes": pct(int((vp == "unanime").sum()), k),
            "IC 95 % unánimes": f"{100 * lo:.1f}–{100 * hi:.1f}",
            "% con disidencia": pct(int(vp.isin(["disidencia", "mixed"]).sum()), k),
            "% con voto propio": pct(int(vp.isin(["segun_su_voto", "mixed"]).sum()), k),
            "% tribunal completo": pct(int((g["is_full_bench"] == "1").sum()), k),
            "Firmantes (promedio)": round(pd.to_numeric(g["n_jueces"], errors="coerce").mean(), 2),
        })
    return pd.DataFrame(filas).sort_values(["Margen (pueden no acompañar)", "Jueces en funciones"])


def acuerdo_pares(f, minimo=30):
    """Por par de titulares: en cuántos fallos firmaron los dos y en cuántos del mismo lado.

    Lado: con la decisión (mayoría o según su voto) o en disidencia total. Si alguno
    firma en disidencia parcial, el fallo no cuenta para el par. No mide coincidencia
    de fundamentos: dos disidentes pueden disentir por razones distintas.
    """
    t = f[(~f["conjuez"]) & (f["estado"] != "no firma")]
    lado = t["estado"].map({"mayoria": "con", "según su voto": "con", "en disidencia": "contra"})
    t = t.assign(lado=lado)
    cuenta = {}
    for _, g in t.groupby("caso_id_canonico"):
        if g["lado"].isna().any():
            continue
        jl = dict(zip(g["juez"], g["lado"]))
        for a, b in combinations(sorted(jl), 2):
            c = cuenta.setdefault((a, b), [0, 0])
            c[0] += 1
            c[1] += jl[a] == jl[b]
    filas = [{"Juez A": a, "Juez B": b, "Fallos juntos": n, "Mismo lado": k,
              "% mismo lado": pct(k, n)} for (a, b), (n, k) in cuenta.items() if n >= minimo]
    return pd.DataFrame(filas, columns=["Juez A", "Juez B", "Fallos juntos", "Mismo lado", "% mismo lado"])


def matriz(pares, columna="% mismo lado"):
    if not len(pares):
        return pd.DataFrame()
    a = pares.pivot(index="Juez A", columns="Juez B", values=columna)
    b = pares.pivot(index="Juez B", columns="Juez A", values=columna)
    return a.combine_first(b)


def tamanio_mayoria(casos):
    """Cuántos firman el voto que encabeza (M67), por año, en fallos no unánimes."""
    c = casos[(casos["clase"] != "unanime") & casos["n_cabeza"].notna()].copy()
    c["n_cabeza"] = pd.to_numeric(c["n_cabeza"], errors="coerce")
    c["n_tribunal"] = pd.to_numeric(c["n_tribunal"], errors="coerce")
    tabla = pd.crosstab(c["anio"], c["n_cabeza"].astype("Int64"), margins=True, margins_name="Total")
    tabla.columns = [f"cabeza de {x}" if x != "Total" else x for x in tabla.columns]
    prom = c.groupby("anio").apply(lambda g: round((g["n_cabeza"] / g["n_tribunal"]).mean() * 100, 1))
    tabla["Cabeza / firmantes (% promedio)"] = prom
    tabla.loc["Total", "Cabeza / firmantes (% promedio)"] = round(
        (c["n_cabeza"] / c["n_tribunal"]).mean() * 100, 1)
    return tabla.reset_index().rename(columns={"anio": "Año"})


def conjueces(f, casos):
    """Fallos con conjuez por año y por cantidad de titulares en funciones; lista de conjueces."""
    cj = f[f["conjuez"]]
    con = set(cj["caso_id_canonico"])
    c = casos.assign(con_conjuez=casos["caso_id_canonico"].isin(con))
    por_anio = c.groupby("anio").agg(Fallos=("caso_id_canonico", "size"),
                                     **{"Con conjuez": ("con_conjuez", "sum")}).reset_index()
    por_anio["% con conjuez"] = (100 * por_anio["Con conjuez"] / por_anio["Fallos"]).round(2)
    por_func = (c[c["n_funciones"].notna()].groupby("n_funciones")
                .agg(Fallos=("caso_id_canonico", "size"), **{"Con conjuez": ("con_conjuez", "sum")})
                .reset_index())
    por_func["% con conjuez"] = (100 * por_func["Con conjuez"] / por_func["Fallos"]).round(2)
    por_func = por_func.rename(columns={"n_funciones": "Titulares en funciones"})
    lista = (cj.groupby("juez").agg(Fallos=("caso_id_canonico", "nunique"),
                                    Desde=("anio", "min"), Hasta=("anio", "max"))
             .sort_values("Fallos", ascending=False).reset_index().rename(columns={"juez": "Conjuez"}))
    return por_anio.rename(columns={"anio": "Año"}), por_func, lista
