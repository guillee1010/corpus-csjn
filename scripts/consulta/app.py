"""Consulta del corpus para terceros, en seis pestañas.

Votos analiza los fallos de los tomos 329 a 349. Filtrar y descargar recorta las bases por caso y
por juez de esos mismos fallos (filtrar.py y vista_filtrar.py). Históricos, Acordadas y Resoluciones
buscan en las tablas de output/externos/ (externos.py y vista_externos.py). Estadísticas
muestra los informes oficiales (estadisticas.py y vista_estadisticas.py). Son universos
distintos y no se suman. Se ejecuta solo la pestaña abierta, así que cada archivo se lee
recién cuando alguien abre la suya.

Lee la rama main del repo en GitHub, o un clon local con CORPUS_CSJN_LOCAL=<raíz del repo>.

En Votos, qué cuenta como firmado: un fallo (tipo_entrada = fallo) en cuya firma está el
juez, según la columna `posiciones`. Disidencia total = "en disidencia";
parcial = "en disidencia parcial". Los sumarios, las acordadas y los editoriales
no cuentan. Solo cubre los tomos 329 a 349 de Fallos (2006 a 2026).

Uso local:
    streamlit run scripts/consulta/app.py
Diseño: diseno_consulta_terceros_2026-12-21 (fuera del repo), H244-33.
"""
__version__ = "0.16"  # H322: al final de cada pantalla la app devuelve al sistema la memoria que le sobró de cargar las tablas. // 0.15 H321: en Filtrar y descargar, nombre en castellano al lado de cada valor. // 0.14: H319-03: retoques de Filtrar y descargar (criterios del juez primero, enlace al CODEBOOK, nota de los años bajo el gráfico). // 0.13 H319: pestaña Filtrar y descargar, sobre las bases por caso y por juez. // 0.12 H306: Acordadas y Resoluciones abren en el gráfico; en Históricos arrancan elegidos los jueces actuales. // 0.11 H305: pestaña con las estadísticas oficiales. // 0.10 H304: vista_temas.py entre los módulos que se vuelven a cargar. // 0.9 H303: los módulos propios se vuelven a cargar cuando cambia su archivo, porque el servidor público los dejaba viejos en memoria hasta reiniciarlo; Históricos abre en el gráfico por juez y año, con un deslizador para elegir el período. // 0.8 H302: gráfico por año de unanimidad, votos concurrentes y disidencias en Votos; en Históricos, el mismo gráfico y el de cada juez por año, de 1990 a 2005. // 0.7 H300: pestañas de históricos, acordadas y resoluciones (M89); lo que había pasa a la pestaña Votos sin cambios en las cuentas; se ejecuta solo la pestaña abierta y cada una tiene su dirección (?ver=). // 0.6 H273: wilson sale de scripts/pipeline/comunes.py (mejora 9 de la auditoría del 27/12); los extremos del intervalo quedan entre 0 y 1. // 0.5 H244-38: fuente con links al repo de GitHub y al dataset de Harvard Dataverse (DOI); la V6 se aclara como en revisión. // 0.4 H244-37: el título muestra la versión de este script antes de (beta). // H244-36: beta; aviso arriba con dos links, sugerencias y reportar un error (plantillas de issue sugerencia_consulta.md y error_consulta.md). // 0.3 H244-35: casilla "Excluir fallos con deuda abierta", marcada por defecto; herramienta de análisis en pestañas (analisis.py): series por juez y año o por integración, comparación de integraciones, margen entre jueces en funciones y votos exigidos, acuerdo entre pares, tamaño de la mayoría y conjueces; filtros por año, integración, materia, vía, queja y mérito. // 0.2 H244-34: suma titulares que no firman por juez (titulares_ausentes), integración por año (firmantes, tribunal completo, conjueces) y regla de mayoría por año (clase de M67, estadisticas/resultados/m67_mayoria_absoluta.csv); suma disidencia parcial y voto propio con su IC por juez, y la unanimidad por año (voting_pattern). // 0.1 H244-33: primera versión, una sola tabla.

import ctypes
import gc
import importlib
import io
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from comunes import wilson  # noqa: E402

REPO = "guillee1010/corpus-csjn"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
LOCAL = os.environ.get("CORPUS_CSJN_LOCAL")
REPORTAR = f"https://github.com/{REPO}/issues/new?template=error_consulta.md"
DOI = "https://doi.org/10.7910/DVN/TJTVKW"
SUGERIR = f"https://github.com/{REPO}/issues/new?template=sugerencia_consulta.md"
RE_ANIO = re.compile(r"((?:19|20)\d\d)\s*$")


def _leer(nombre, carpeta="output/parser"):
    if LOCAL:
        return (Path(LOCAL) / carpeta / nombre).read_bytes()
    with urllib.request.urlopen(RAW + urllib.parse.quote(f"{carpeta}/{nombre}"), timeout=60) as r:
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
    """(casos, manifiesto). casos: solo fallos, con su año, materia, recursos y clase M67."""
    casos = pd.read_csv(io.BytesIO(_leer("csjn_casos.csv")), dtype=str,
                        keep_default_na=False,
                        usecols=["caso_id_canonico", "date", "tipo_entrada", "posiciones",
                                 "voting_pattern", "n_jueces", "is_full_bench", "titulares_ausentes",
                                 "is_originaria", "is_merit_decision", "es_queja"])
    casos = casos[casos["tipo_entrada"] == "fallo"].copy()
    casos["anio"] = casos["date"].str.extract(RE_ANIO, expand=False)
    manifiesto = json.loads(_leer("_manifest.json"))
    m67 = pd.read_csv(io.BytesIO(_leer("m67_mayoria_absoluta.csv", "estadisticas/resultados")),
                      dtype=str, keep_default_na=False,
                      usecols=["caso_id_canonico", "clase", "n_cabeza", "n_tribunal"])
    materia = pd.read_csv(io.BytesIO(_leer("csjn_casos_materia.csv")), dtype=str,
                          keep_default_na=False, usecols=["caso_id_canonico", "materia"])
    recursos = pd.read_csv(io.BytesIO(_leer("csjn_casos_recursos.csv")), dtype=str,
                           keep_default_na=False,
                           usecols=["caso_id_canonico", "via_recurso", "disposicion"])
    for t in (m67, materia, recursos):
        casos = casos.merge(t, on="caso_id_canonico", how="left")
    casos["materia"] = casos["materia"].replace("", "(sin materia)").fillna("(sin materia)")
    casos["via"] = casos.apply(
        lambda r: "originaria" if r["is_originaria"] == "1" else
        {"recurso_extraordinario": "recurso extraordinario", "recurso_ordinario": "recurso ordinario",
         "salto_de_instancia": "salto de instancia"}
        .get(r["via_recurso"], "otra o sin dato"), axis=1)
    manifiesto["_deuda"] = cargar_deuda()
    return casos, manifiesto


def cargar_deuda():
    """Las tablas de las que salen los fallos con deuda abierta (analisis.fallos_con_deuda)."""
    return {n: pd.read_csv(io.BytesIO(_leer(a, c)), dtype=str, keep_default_na=False)
            for n, a, c in [("vacio", "is_full_bench_vacio.csv", "_meta/jueces"),
                            ("m68_pool", "m68_pool_baseline.csv", "output/validacion"),
                            ("m68_juez", "m68_por_juez_baseline.csv", "output/validacion"),
                            ("m71", "m71_baseline.csv", "output/validacion")]}


def url_archivo(ruta):
    return f"https://github.com/{REPO}/blob/main/{ruta}"


def aviso_version(st, man=None):
    """Qué versión del parser se está leyendo y que main va por delante de lo publicado."""
    man = man or json.loads(_leer("_manifest.json"))
    parser = man.get("pipeline_scripts", {}).get("parser.py", "?")
    st.caption(f"Datos del parser v{parser} (sello del {man.get('generated_at', '?')[:10]}). "
               f"Para citar, el dataset [corpus-csjn en Harvard Dataverse]({DOI}) (Rubinetti, 2026). "
               "La app lee el repo, que va por delante del dataset publicado. La V6 del dataset "
               "(parser 47.0) está en revisión en Dataverse, así que estas cifras pueden diferir "
               "de las de la versión que se cita.")
    st.warning("Beta. Las cifras salen de un parser que todavía se corrige y pueden cambiar.")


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


def _descarga(st, df, nombre, clave):
    st.download_button("Descargar este recorte (CSV)", df.to_csv(index=False).encode("utf-8"),
                       nombre, "text/csv", key=clave)


def _que_cuenta(st, para, texto):
    st.caption(f"Para qué sirve: {para}")
    with st.expander("Qué cuenta"):
        st.markdown(texto)


AVISO_FALTAN = ("Faltan 2012 y 2013, porque los tomos 335 y 336 están fuera del corpus (sus "
                "firmas son imagen). Los años anteriores a 2006 son fallos cuya fecha leída es la "
                "de un precedente transcripto.")
AVISO_ANIOS = AVISO_FALTAN + " Por eso el período arranca en 2006."   # solo Votos recorta el período


def abrir(ruta):
    """Un archivo del repo, por su ruta desde la raíz, listo para que lo lea pandas."""
    carpeta, nombre = ruta.rsplit("/", 1)
    return io.BytesIO(_leer(nombre, carpeta))


def abrir_por_partes(ruta):
    """Como abrir(), pero el archivo se lee a medida que se usa y no queda entero en memoria."""
    if LOCAL:
        return open(Path(LOCAL) / ruta, "rb")
    return urllib.request.urlopen(RAW + urllib.parse.quote(ruta), timeout=60)


def cargar_externa(clave):
    import externos as ex
    return ex.leer(clave, abrir(ex.TABLAS[clave]["archivo"]))


PESTANIAS = {"Votos": None, "Filtrar y descargar": "filtrar", "Históricos": "historicos", "Acordadas": "acordadas",
             "Resoluciones": "resoluciones", "Estadísticas": "estadisticas"}


MODULOS = ["comunes", "analisis", "filtrar", "vista_filtrar", "externos", "vista_temas", "vista_externos",
           "estadisticas", "vista_estadisticas"]   # cada uno después de los que usa


def recargar_modulos():
    """Vuelve a cargar los módulos propios si cambió algún archivo. True si lo hizo.

    El servidor público actualiza los archivos y vuelve a correr app.py, pero deja en memoria los
    módulos que ya había importado. Así la app quedó con partes de dos versiones (H302).
    """
    modulos = [importlib.import_module(n) for n in MODULOS]
    huellas = {m.__name__: Path(m.__file__).stat().st_mtime_ns for m in modulos}
    if all(getattr(m, "_huella", None) == huellas[m.__name__] for m in modulos):
        return False
    for m in modulos:
        importlib.reload(m)._huella = huellas[m.__name__]
    return True


def soltar_memoria():
    """Devuelve al sistema la memoria que sobró de cargar las tablas.

    Cargar una tabla pide varias veces lo que pesa. Lo que sobra queda libre adentro del proceso y el
    servidor lo sigue contando como usado. No toca las tablas guardadas. malloc_trim existe en Linux con
    glibc. Donde falta, o si falta pyarrow (viene con Streamlit), ese paso se saltea.
    """
    gc.collect()
    try:
        import pyarrow
        pyarrow.default_memory_pool().release_unused()
    except (ImportError, AttributeError):
        pass
    try:
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):   # no está la librería, o está sin esa función
        pass


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import streamlit as st

    st.set_page_config(page_title=f"La Corte Suprema en datos v{__version__} (beta)", layout="wide")
    if recargar_modulos():          # lo guardado puede tener la forma que le daba la versión anterior
        st.cache_data.clear()
        st.cache_resource.clear()
    import analisis
    import vista_estadisticas
    import vista_externos
    import vista_filtrar

    commit = st.cache_data(ttl=3600)(commit_main)()
    st.title(f"La Corte Suprema en datos · v{__version__} (beta)")
    st.markdown("Fallos, acordadas, resoluciones y estadísticas de la Corte Suprema argentina, de 1863 a 2026.")
    st.caption(f"Fuente: [corpus-csjn en GitHub](https://github.com/{REPO}), rama main (commit {commit}). "
               f"Beta. [Reportar un error]({REPORTAR}) · [Dejar una sugerencia]({SUGERIR}). "
               "Para reportar hace falta una cuenta de GitHub.")
    # bind="query-params" ejecuta solo la pestaña abierta y le da una dirección para compartir.
    for pestania, clave in zip(st.tabs(list(PESTANIAS), key="ver", bind="query-params"),
                               PESTANIAS.values()):
        if not pestania.open:
            continue
        with pestania:
            if clave is None:
                pestania_votos(st)
            elif clave == "filtrar":
                con_deuda = st.cache_data(ttl=3600)(lambda: set(analisis.fallos_con_deuda(**cargar_deuda())))
                vista_filtrar.mostrar(st, abrir, abrir_por_partes, url_archivo, con_deuda, aviso_version, AVISO_FALTAN)
            elif clave == "estadisticas":
                vista_estadisticas.mostrar(st, abrir)
            else:
                # cache_resource guarda una sola copia de la tabla para todas las visitas. Nadie la modifica.
                tabla = st.cache_resource(ttl=3600, show_spinner="Cargando la tabla…")(cargar_externa)
                vista_externos.mostrar(st, clave, lambda: tabla(clave), abrir)
    soltar_memoria()


def pestania_votos(st):
    import analisis as an
    import vista_externos

    casos, man = st.cache_data(ttl=3600)(cargar)()
    casos = st.cache_data(ttl=3600)(an.preparar)(casos)
    st.header("Cómo votan los jueces de la Corte, Fallos 329 a 349 (2006–2026)")
    aviso_version(st, man)

    # ── filtros comunes ──────────────────────────────────────────────────────
    sb = st.sidebar
    guardar = {"persist_state": "session"}   # el recorte se conserva al pasar por otra pestaña
    sb.header("Recorte")
    anios = sorted(a for a in casos["anio"].dropna().unique())
    desde = sb.selectbox("Desde", anios, index=anios.index("2006") if "2006" in anios else 0,
                         key="votos_desde", **guardar)
    hasta = sb.selectbox("Hasta", anios, index=len(anios) - 1, key="votos_hasta", **guardar)
    integ = ["Todas"] + sorted(i for i in casos["integracion_rotulo"].unique() if i != "sin dato")
    integracion = sb.selectbox("Integración (titulares en funciones)", integ,
                               key="votos_integracion", **guardar)
    materias = sorted(casos["materia"].unique())
    materia = sb.multiselect("Materia", materias, default=[], key="votos_materia", **guardar)
    vias = sorted(casos["via"].unique())
    via = sb.multiselect("Vía", vias, default=[], key="votos_via", **guardar)
    queja = sb.radio("Queja", ["Todas", "Solo quejas", "Sin quejas"], horizontal=True,
                     key="votos_queja", **guardar)
    merito = sb.radio("Decisión de mérito", ["Todas", "Solo mérito", "Sin mérito"], horizontal=True,
                      key="votos_merito", **guardar)
    sb.caption(AVISO_ANIOS)
    excluir = sb.checkbox("Excluir fallos con deuda abierta", value=True, key="votos_deuda", **guardar)
    con_deuda = an.fallos_con_deuda(**man["_deuda"])

    sel = casos[casos["anio"].notna() & (casos["anio"] >= desde) & (casos["anio"] <= hasta)]
    if integracion != "Todas":
        sel = sel[sel["integracion_rotulo"] == integracion]
    if materia:
        sel = sel[sel["materia"].isin(materia)]
    if via:
        sel = sel[sel["via"].isin(via)]
    if queja != "Todas":
        sel = sel[sel["es_queja"] == ("1" if queja == "Solo quejas" else "0")]
    if merito != "Todas":
        sel = sel[sel["is_merit_decision"] == ("1" if merito == "Solo mérito" else "0")]
    afectados = sel[sel["caso_id_canonico"].isin(con_deuda)]
    if excluir:
        sel = sel[~sel["caso_id_canonico"].isin(con_deuda)]
    f = an.firmas(sel)
    st.write(f"**{len(sel):,} fallos** en el recorte.".replace(",", "."))
    if len(afectados):
        verbo = "Se excluyen" if excluir else "Están incluidos"
        with st.expander(f"{verbo} {len(afectados)} fallos del recorte con deuda abierta del parser"):
            st.markdown("Fallos en que el parser lee mal la firma o los votos, con la deuda "
                        "que lo registra. Al desmarcar la casilla vuelven a todas las pestañas.")
            st.dataframe(pd.DataFrame(
                [{"Fallo": c, "Deuda": " · ".join(con_deuda[c])}
                 for c in sorted(afectados["caso_id_canonico"])]), hide_index=True, width="stretch")

    titulares = (f[~f["conjuez"]].groupby("juez").size().sort_values(ascending=False))
    pest = st.tabs(["Por juez y año", "Unanimidad y disidencias", "Comparar integraciones", "Regla de mayoría y margen",
                    "Acuerdo entre pares", "Tamaño de la mayoría", "Conjueces", "Resumen"])

    # 1 ── por juez ────────────────────────────────────────────────────────────
    with pest[0]:
        _que_cuenta(st, "seguir a cada juez en el tiempo: cuánto disiente, cuánto vota "
                    "por separado, cuánto firma la cabeza cuando hay división y cuánto deja de firmar.",
                    "- **Firmados:** fallos del recorte en cuya firma está el juez.\n"
                    "- **Disidencia total / parcial / según su voto:** su firma lleva ese calificador; "
                    "porcentaje sobre sus firmados.\n"
                    "- **Firma la cabeza en divididos:** en los fallos no unánimes que firmó, cuántas "
                    "veces firmó sin calificador el voto que encabeza.\n"
                    "- **No firma:** fallos en que era titular en funciones (por la fecha) y no firmó, "
                    "sobre los fallos en que estaba en funciones y la integración se puede saber. "
                    "No distingue abstención, excusación, licencia ni recusación.\n"
                    "- Un juez recién jurado suele no firmar los fallos que ya circulaban antes de su "
                    "llegada (por ejemplo, Rosatti en julio y agosto de 2016); cuenta como no firma.\n"
                    "- La posición sale de la firma y de los encabezados de los votos; lo que un juez "
                    "dice dentro del voto común no se cuenta.\n"
                    "- Los fallos con deuda abierta del parser se excluyen con la casilla de la "
                    "izquierda (marcada por defecto); la lista está arriba de las pestañas.")
        jueces = st.multiselect("Jueces", list(titulares.index),
                                default=[j for j in titulares.index if titulares[j] >= 100][:9])
        por = st.radio("Agrupar por", ["Año", "Integración"], horizontal=True)
        t = an.serie_juez(f, jueces, "anio" if por == "Año" else "integracion")
        metricas = [c for c in t.columns if c.endswith("(%)")]
        if len(t) and por == "Año":
            m = st.selectbox("Gráfico", metricas, index=0)
            ch = t.pivot(index="Año", columns="Juez", values=m)
            st.line_chart(ch)
            st.caption("Los puntos de 2011 y 2014 quedan unidos aunque 2012 y 2013 no tienen datos.")
        st.dataframe(t, hide_index=True, width="stretch")
        _descarga(st, t, "por_juez.csv", "d1")

    # 2 ── unanimidad ──────────────────────────────────────────────────────────
    with pest[1]:
        _que_cuenta(st, "ver cómo cambia en el tiempo la proporción de fallos unánimes y de fallos divididos.",
                    vista_externos.QUE_ES_CADA_CLASE)
        t = an.division_anual(sel)
        vista_externos.grafico_division(st, t)
        st.dataframe(t, hide_index=True, width="stretch")
        _descarga(st, t, "unanimidad_por_anio.csv", "d7")

    # 3 ── integraciones ───────────────────────────────────────────────────────
    with pest[2]:
        _que_cuenta(st, "comparar composiciones de la Corte entre sí (por ejemplo, la de cinco "
                    "con la de tres o cuatro jueces).",
                    "Integración es el conjunto de titulares en funciones a la fecha del fallo; "
                    "solo se arma cuando el dataset lo puede saber. Unánime: todos firman el voto de "
                    "la mayoría sin calificador y el fallo no dice que se decide por mayoría. Sin mayoría absoluta: el voto que encabeza no reúne a "
                    "más de la mitad de los firmantes (tabla M67).")
        filas = []
        for i, g in sel[sel["integracion_rotulo"] != "sin dato"].groupby("integracion_rotulo"):
            n = len(g)
            vp = g["voting_pattern"]
            filas.append({"Integración": i, "Titulares": int(g["n_funciones"].iloc[0]), "Fallos": n,
                          "% unánimes": an.pct(int((vp == "unanime").sum()), n),
                          "% con disidencia": an.pct(int(vp.isin(["disidencia", "mixed"]).sum()), n),
                          "% con voto propio": an.pct(int(vp.isin(["segun_su_voto", "mixed"]).sum()), n),
                          "% sin mayoría absoluta": an.pct(int((g["clase"] == "cabeza_sin_mayoria_abs").sum()), n),
                          "% tribunal completo": an.pct(int((g["is_full_bench"] == "1").sum()), n),
                          "% mérito": an.pct(int((g["is_merit_decision"] == "1").sum()), n)})
        t = pd.DataFrame(filas)
        if len(t):
            t = t.sort_values("Fallos", ascending=False)
        st.dataframe(t, hide_index=True, width="stretch")
        _descarga(st, t, "integraciones.csv", "d2")

    # 4 ── regla de mayoría ────────────────────────────────────────────────────
    with pest[3]:
        _que_cuenta(st, "ver si la unanimidad, el disenso y los votos separados cambian según "
                    "cuántos jueces pueden no acompañar sin que se pierda la mayoría.",
                    "**Jueces en funciones:** titulares en funciones a la fecha del fallo (firmen o no). "
                    "**Votos exigidos:** los elegís vos abajo; la app no decide cuál es la regla legal "
                    "de cada período. **Margen:** jueces en funciones menos votos exigidos, o sea "
                    "cuántos pueden no acompañar. Con margen 0, la decisión necesita a todos "
                    "(unanimidad necesaria).")
        regla = st.radio("Votos exigidos", ["Mayoría absoluta de los jueces en funciones",
                                             "Número fijo"], horizontal=True)
        fijo = st.number_input("Número fijo de votos", 1, 9, 3) if regla == "Número fijo" else 3
        t = an.margen_regla(sel, "absoluta" if regla.startswith("Mayoría") else "fijo", fijo)
        st.dataframe(t, hide_index=True, width="stretch")
        _descarga(st, t, "margen_regla.csv", "d3")
        st.subheader("Clase del voto que encabeza, por año (M67)")
        r = tabla_mayoria(sel)
        st.dataframe(r, hide_index=True, width="stretch")
        _descarga(st, r, "mayoria_por_anio.csv", "d3b")

    # 5 ── acuerdo entre pares ─────────────────────────────────────────────────
    with pest[4]:
        _que_cuenta(st, "ver qué jueces quedan del mismo lado de la decisión y cómo cambia "
                    "entre integraciones o períodos (usá los filtros de la izquierda).",
                    "Para cada par de titulares, los fallos del recorte que firmaron los dos. "
                    "Mismo lado: los dos con la decisión (mayoría o según su voto) o los dos en "
                    "disidencia total. Si uno firma en disidencia parcial, el fallo no cuenta para ese "
                    "par. **No mide coincidencia de fundamentos:** dos jueces que votan por separado "
                    "quedan del mismo lado aunque razonen distinto. Dos disidentes también pueden disentir "
                    "por razones distintas.")
        minimo = st.number_input("Mínimo de fallos juntos", 1, 5000, 30, step=10)
        pares = an.acuerdo_pares(f, minimo)
        st.dataframe(an.matriz(pares), width="stretch")
        st.dataframe(pares.sort_values("% mismo lado") if len(pares) else pares,
                     hide_index=True, width="stretch")
        _descarga(st, pares, "acuerdo_pares.csv", "d4")

    # 6 ── tamaño de la mayoría ────────────────────────────────────────────────
    with pest[5]:
        _que_cuenta(st, "ver con cuántas firmas se arma el voto que encabeza cuando la Corte "
                    "no es unánime.",
                    "Fallos no unánimes del recorte. Cabeza de N: N jueces firman sin calificador el "
                    "voto que encabeza. Cabeza / firmantes: esa cantidad sobre todos los que firman "
                    "el fallo, en promedio. Tabla M67 del repo.")
        t = an.tamanio_mayoria(sel)
        st.dataframe(t, hide_index=True, width="stretch")
        _descarga(st, t, "tamanio_mayoria.csv", "d5")

    # 7 ── conjueces ───────────────────────────────────────────────────────────
    with pest[6]:
        _que_cuenta(st, "ver cuándo y con cuántos titulares en funciones la Corte se integra "
                    "con conjueces.",
                    "Con conjuez: firma al menos un conjuez. Titulares en funciones: los de la fecha "
                    "del fallo, cuando se puede saber.")
        a, b, c = an.conjueces(f, sel)
        st.dataframe(a, hide_index=True, width="stretch")
        st.dataframe(b, hide_index=True, width="stretch")
        st.dataframe(c, hide_index=True, width="stretch")
        _descarga(st, c, "conjueces.csv", "d6")

    # 8 ── resumen ─────────────────────────────────────────────────────────────
    with pest[7]:
        _que_cuenta(st, "las cifras agregadas del recorte, para comparar con otras tablas "
                    "publicadas (por ejemplo, disidencia por juez con mínimo de firmados).",
                    "Las mismas definiciones de las otras pestañas, sumadas en todo el recorte. "
                    "Intervalos de Wilson al 95 %.")
        minimo_r = st.number_input("Mínimo de fallos firmados", 1, 5000, 100, step=50)
        for titulo, t, clave in [
                ("Posición de cada juez", tabla_disidencias(sel, None, None, minimo_r), "r1"),
                ("Titulares que no firman", tabla_ausencias(sel, None, None, minimo_r), "r2"),
                ("Unanimidad por año", tabla_unanimidad(sel), "r3"),
                ("Cuántos jueces firman, por año", tabla_integracion(sel), "r4")]:
            st.subheader(titulo)
            st.dataframe(t, hide_index=True, width="stretch")
            _descarga(st, t, f"{clave}.csv", clave)


if __name__ == "__main__":
    main()
