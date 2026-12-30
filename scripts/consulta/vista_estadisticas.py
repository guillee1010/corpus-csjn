"""La pestaña Estadísticas, con los informes de la Oficina de Estadísticas de la Corte.

Cinco gráficos elegidos y, abajo, el índice para abrir cualquiera de las otras tablas. La usan la
consulta en línea y el explorador. La lectura está en estadisticas.py.
"""
__version__ = "0.1"  # H305: primera versión (M89)

import textwrap

import estadisticas as es
import externos as ex
import pandas as pd
from vista_temas import miles

PERIODOS = {"Años completos, 2024 y 2025": ["2024", "2025"],
            "Primeros semestres, 2025 y 2026": ["1S 2025", "1S 2026"]}
ROTULO = {"1S 2025": "1er semestre de 2025", "1S 2026": "1er semestre de 2026"}
DOS_PERIODOS = {"light": ["#9cc3f0", "#257de0"], "dark": ["#2f5a88", "#5aa5f5"]}
DOS_SERIES = {"light": ["#257de0", "#f47230"], "dark": ["#338ced", "#e76624"]}
# título, medida que va en la barra y desde qué parte del total una categoría tiene barra propia
GRAFICOS = {"secretaria": ("Por secretaría", "casos", 0),
            "via": ("Por vía de acceso", "casos", 0.01),
            "materia": ("Recursos resueltos, por materia", "porcentaje", 0),
            "admisibilidad": ("Recursos resueltos, admisibles e inadmisibles", "casos", 0)}
NOTAS = {
    "secretaria": "La secretaría es la que tiene a su cargo el expediente.",
    "via": "Las vías que no llegan al 1 % van juntas en el gráfico y separadas en la tabla.",
    "materia": "Solo los recursos. Las demandas originarias y las cuestiones de competencia no están.",
    "admisibilidad": "Solo los recursos. La Oficina cambió el nombre de este dato de un informe a otro (requisitos "
                     "cumplidos en 2024, admisibilidad en 2025, inadmisibilidad en los semestres).",
}


def leer(_abrir):
    return es.series(_abrir)


def leer_indice(_abrir):
    return es.indice(_abrir)


def leer_tabla(_abrir, ruta):
    return es.tabla(_abrir, ruta)


def _pct(p):
    return "menos de 0,1 %" if 0 < p < 0.05 else f"{p:.1f} %".replace(".", ",")


def comparar(t, grafico, periodos):
    """Las filas de un gráfico en esos dos períodos, con el porcentaje de cada una en su serie y período."""
    t = t[(t["grafico"] == grafico) & t["periodo"].isin(periodos)].copy()
    t["porcentaje"] = 100 * t["casos"] / t.groupby(["serie", "periodo"])["casos"].transform("sum")
    return t


def juntar(t, minimo):
    """Junta en una sola las categorías que en ningún período llegan a `minimo` del total."""
    mayor = t.groupby("nombre")["porcentaje"].max()
    chicas = mayor[mayor < 100 * minimo].index
    if len(chicas) < 2:
        return t
    t = t.assign(nombre=t["nombre"].where(~t["nombre"].isin(chicas), f"Las otras {len(chicas)} vías"))
    return t.groupby(["serie", "periodo", "nombre"], as_index=False, sort=False)[["casos", "porcentaje"]].sum()


def _barras(st, alt, t, medida, color, periodos, orden):
    t = t.assign(renglones=["|".join(textwrap.wrap(x, 24)) for x in t["nombre"]],
                 Período=t["periodo"].map(lambda x: ROTULO.get(x, x)),
                 rotulo=t["porcentaje"].map(_pct) if medida == "porcentaje" else t["casos"].map(miles),
                 Casos=t["casos"].map(miles), Porcentaje=t["porcentaje"].map(_pct))
    nombres = [ROTULO.get(p, p) for p in periodos]
    base = alt.Chart(t).encode(
        y=alt.Y("renglones:N", sort=["|".join(textwrap.wrap(x, 24)) for x in orden], title=None,
                axis=alt.Axis(labelLimit=300, labelOverlap=False, ticks=False, domain=False, labelExpr="split(datum.label, '|')")),
        yOffset=alt.YOffset("Período:N", sort=nombres),
        x=alt.X(f"{medida}:Q", title=None, axis=None, scale=alt.Scale(domain=[0, float(t[medida].max())], nice=False)),
        tooltip=[alt.Tooltip("nombre:N", title="Categoría"), "Período", "Casos", "Porcentaje"])
    barras = base.mark_bar().encode(color=alt.Color(
        "Período:N", scale=alt.Scale(domain=nombres, range=DOS_PERIODOS[color]), legend=alt.Legend(orient="top", title=None)))
    texto = base.mark_text(align="left", dx=5, color="#fafafa" if color == "dark" else "#31333f").encode(text="rotulo:N")
    st.altair_chart((barras + texto).properties(height=46 * t["nombre"].nunique() + 70, padding={"right": 60}),
                    width="stretch")


def _cuadro(t):
    """La tabla de un gráfico, con los casos y el porcentaje de cada período en columnas."""
    varias = t["serie"].nunique() > 1
    partes = []
    for (serie, periodo), g in t.groupby(["serie", "periodo"], sort=False):
        titulo = f"{serie}, {ROTULO.get(periodo, periodo)}" if varias else ROTULO.get(periodo, periodo)
        g = g.set_index("nombre")
        partes += [g["casos"].rename(titulo), g["porcentaje"].round(2).rename(f"{titulo} (%)")]
    c = pd.concat(partes, axis=1).fillna(0)
    casos = [x for x in c if not x.endswith("(%)")]
    c[casos] = c[casos].astype(int)
    return c.sort_values(casos[-1], ascending=False).rename_axis("Categoría").reset_index()


def _anual(st, alt, t, color):
    t = t[t["grafico"] == "anual"].assign(Casos=lambda x: x["casos"].map(miles))
    st.subheader("Casos ingresados y resueltos por año")
    st.altair_chart(alt.Chart(t).mark_bar().encode(
        x=alt.X("nombre:O", title=None, axis=alt.Axis(labelAngle=0, labelOverlap=True)),
        xOffset=alt.XOffset("serie:N"),
        y=alt.Y("casos:Q", title=None, axis=alt.Axis(labelExpr="replace(format(datum.value, ',d'), ',', '.')")),
        color=alt.Color("serie:N", scale=alt.Scale(domain=["Ingresados", "Resueltos"], range=DOS_SERIES[color]),
                        legend=alt.Legend(orient="top", title=None)),
        tooltip=[alt.Tooltip("nombre:O", title="Año"), alt.Tooltip("serie:N", title="Casos que"), "Casos"]),
        width="stretch")
    st.caption("Es la serie del anuario de casos resueltos de 2025. Para los ingresados de 2014 a 2020, el anuario de "
               "casos ingresados del mismo año publica cifras algo más bajas (16.539 en 2014, contra 16.783). Desde "
               "2021 las dos coinciden.")
    with st.expander("La tabla"):
        c = t.pivot(index="nombre", columns="serie", values="casos").rename_axis(index="Año", columns=None)
        c["Diferencia"] = c["Ingresados"] - c["Resueltos"]
        st.dataframe(c.reset_index(), hide_index=True, width="stretch")
        st.caption("La diferencia es la de ese año. No dice cuántos casos hay pendientes en total.")


def _indice(st, abrir):
    st.subheader("Todas las tablas")
    i = st.cache_resource(ttl=3600, show_spinner="Cargando el índice…")(leer_indice)(abrir)
    con = int((i["ruta"] != "").sum())
    st.markdown(f"Los nueve informes traen {con} tablas, una por gráfico. Están como las carga la Oficina, con sus "
                f"nombres de columnas, y conviene leer antes [la documentación]({ex.GITHUB}/{es.CARPETA}/LEEME.md). "
                f"Otros {len(i) - con} gráficos no tienen tabla, porque el tablero manda solo el dibujo.")
    guardar = {"persist_state": "session"}
    c = st.columns(2)
    todos = "Todos"
    informe = c[0].selectbox("Informe", [todos, *i["Informe"].unique()], key="estadisticas_informe", **guardar)
    palabras = c[1].text_input("Palabras de la pantalla o del gráfico", key="estadisticas_palabras", **guardar)
    if informe != todos:
        i = i[i["Informe"] == informe]
    busca = (i["Pantalla"] + " " + i["Gráfico"]).map(ex.normalizar)
    for p in ex.normalizar(palabras).split():
        i, busca = i[busca.str.contains(p, regex=False)], busca[busca.str.contains(p, regex=False)]
    st.dataframe(i.drop(columns="ruta"), hide_index=True, width="stretch", height=260, column_config={
        "Tablero": st.column_config.LinkColumn(display_text="abrir")})
    st.caption(f"{len(i)} gráficos. Los que no dicen cuántas filas tienen son los que no traen datos.")
    i = i[i["ruta"] != ""]
    if not len(i):
        return
    rutas = dict(zip(i["Informe"] + " · " + i["Pantalla"] + " · " + i["Gráfico"], i["ruta"]))
    cual = st.selectbox("Abrir una tabla", list(rutas), index=None, placeholder="Elegir una", key="estadisticas_abrir")
    if cual:
        ruta = rutas[cual]
        t = st.cache_data(ttl=3600)(leer_tabla)(abrir, ruta)
        st.dataframe(t, hide_index=True, width="stretch")
        st.download_button("Descargar esta tabla (CSV)", t.to_csv(index=False).encode("utf-8"),
                           ruta.rsplit("/", 1)[1], "text/csv", key="estadisticas_descarga", on_click="ignore")
        st.caption("Las filas con Todo o %all% son totales y no hay que sumarlas con las demás.")


def mostrar(st, abrir):
    """Dibuja la pestaña. `abrir(ruta)` da un archivo del repo."""
    import altair as alt
    color = "dark" if getattr(st.context.theme, "type", None) == "dark" else "light"
    st.header("Estadísticas oficiales de la Corte")
    st.caption("Fuente, los [informes](https://www.csjn.gov.ar/transparencia/datos-estadisticos) de la Oficina de "
               "Estadísticas de la Corte, bajados el 29 de diciembre de 2026.")
    st.info("**Estos datos cuentan todo lo que la Corte resuelve y no los fallos publicados.** Tampoco son lo mismo un "
            "caso y un fallo, porque un fallo puede resolver varios casos. En 2024 fueron 12.521 fallos y 19.056 casos.")
    t = st.cache_resource(ttl=3600, show_spinner="Cargando las estadísticas…")(leer)(abrir)
    _anual(st, alt, t, color)
    elegido = st.radio("Qué comparar en los gráficos que siguen", list(PERIODOS), horizontal=True,
                       key="estadisticas_periodo", persist_state="session")
    periodos = PERIODOS[elegido]
    for grafico, (titulo, medida, minimo) in GRAFICOS.items():
        completo = comparar(t, grafico, periodos)
        juntas = juntar(completo, minimo)
        orden = juntas[juntas["periodo"] == periodos[1]].groupby("nombre")["casos"].max().sort_values(ascending=False)
        orden = sorted(orden.index, key=lambda n: (n.startswith("Las otras"), -orden[n]))
        st.subheader(titulo)
        partes = list(juntas["serie"].unique())
        for donde, serie in zip(st.columns(len(partes)) if len(partes) > 1 else [st], partes):
            if len(partes) > 1:
                donde.markdown(f"**{serie}**")
            _barras(donde, alt, juntas[juntas["serie"] == serie], medida, color, periodos, orden)
        st.caption(NOTAS[grafico])
        with st.expander("La tabla"):
            st.dataframe(_cuadro(completo), hide_index=True, width="stretch")
    _indice(st, abrir)
