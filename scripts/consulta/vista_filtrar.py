"""La pestaña Filtrar y descargar. Recibe Streamlit y las funciones que abren los archivos del repo.

El recorte y el CSV están en filtrar.py. Los criterios van en la barra lateral.
"""
__version__ = "0.3"  # H321: nombre en castellano al lado de cada valor, en los filtros y en la tabla. // 0.2: H319-03: en la base por juez sus criterios van primero; enlace al CODEBOOK; la nota de los años pasa debajo del gráfico. // 0.1 H319: primera versión.

import externos as ex
import filtrar as fi

MAXIMO = 1000   # filas que se mandan al navegador; la descarga trae todas
NOMBRE_BASE = {"caso": "Por caso, una fila por fallo", "juez": "Por juez, una fila por voto"}
AVISO_VALORES = ("Cada valor va como está en el CSV y, al lado, su nombre en castellano. La descarga trae "
                 "solo el valor.")


def miles(n):
    return f"{n:,}".replace(",", ".")


def _cargar(base, _abrir):
    return fi.leer(base, _abrir(fi.BASES[base]))


def _nombres(_abrir):
    return fi.nombres(_abrir(fi.NOMBRES))


def _grafico(st, filas, tabla, unidad):
    """Una barra por año con las filas del recorte. Los años sin datos quedan vacíos."""
    import altair as alt
    t = filas[filas["anio"] != ""].groupby("anio").size().rename("Filas").reset_index()
    con_anio = tabla.loc[tabla["anio"] != "", "anio"].astype(int)
    anios = [str(a) for a in range(con_anio.min(), con_anio.max() + 1)]
    st.altair_chart(alt.Chart(t).mark_bar().encode(
        x=alt.X("anio:O", scale=alt.Scale(domain=anios), title=None,
                axis=alt.Axis(labelAngle=0, labelOverlap=True)),
        y=alt.Y("Filas:Q", title=unidad, axis=alt.Axis(
            tickMinStep=1, labelExpr="replace(format(datum.value, ',d'), /,/g, '.')")),
        tooltip=[alt.Tooltip("anio:O", title="Año"), alt.Tooltip("Filas:Q", title=unidad)]), width="stretch")
    sin_fecha = int((filas["anio"] == "").sum())
    if sin_fecha:
        st.caption(f"El gráfico no incluye {miles(sin_fecha)} {'fila' if sin_fecha == 1 else 'filas'} sin fecha.")


def mostrar(st, abrir, abrir_por_partes, url_archivo, con_deuda, aviso_version, aviso_anios):
    """`abrir_por_partes(ruta)` sirve para armar la descarga, `url_archivo(ruta)` da la dirección del archivo en GitHub y `con_deuda()`, los fallos con deuda."""
    st.header("Filtrar y descargar los fallos de 2006 a 2026")
    aviso_version(st)
    base = st.radio("Base", list(fi.BASES), format_func=NOMBRE_BASE.get, horizontal=True,
                    key="filtrar_base", persist_state="session")
    st.caption("Los criterios elegidos son de cada base y no pasan de una a otra.")
    unidad = "Filas de voto" if base == "juez" else "Fallos"
    # cache_resource guarda una sola copia para todas las visitas. Nadie la modifica.
    tabla = st.cache_resource(ttl=3600, show_spinner="Cargando la base…")(_cargar)(base, abrir)
    rotulos = st.cache_data(ttl=3600)(_nombres)(abrir)

    sb = st.sidebar
    sb.header("Criterios")
    sb.caption("Un criterio sin elegir no filtra. Al lado de cada valor está la cantidad de "
               f"{unidad.lower()} de la base entera.")
    sb.markdown(AVISO_VALORES)
    sb.markdown(f"Qué significa cada columna y cada valor está en el [CODEBOOK]({ex.GITHUB}/CODEBOOK.md), en inglés.")
    # En la base por juez van primero el juez y su voto, en la barra y en la tabla.
    del_caso = fi.criterios("caso")
    propios = [x for x in fi.criterios(base) if x not in del_caso]
    elegido = {}
    for columna, nombre in propios + del_caso:
        n = fi.valores(tabla, columna)
        elegido[columna] = sb.multiselect(
            nombre, list(n),
            format_func=lambda v, n=n, c=columna: fi.rotulo(rotulos, c, v, miles(n[v])),
            key=f"filtrar_{base}_{columna}", persist_state="session", placeholder="Todos")

    filas = fi.filtrar(tabla, elegido)
    fallos = filas["caso_id_canonico"].nunique()
    if base == "juez":
        st.markdown(f"**{miles(len(filas))} filas de voto**, en **{miles(fallos)} fallos**.")
        st.warning("Cada fila es el voto de un juez en un fallo. El gráfico y las cantidades de cada valor "
                   "cuentan filas de voto. Para contar fallos hay que usar la base por caso.")
    else:
        st.markdown(f"**{miles(len(filas))} fallos**.")
    deuda = filas.loc[filas["caso_id_canonico"].isin(con_deuda()), "caso_id_canonico"].nunique()
    if deuda:
        st.caption(f"El recorte incluye {miles(deuda)} {'fallo' if deuda == 1 else 'fallos'} con deuda abierta "
                   "del parser (errores conocidos en la firma o en los votos). La pestaña Votos los "
                   "excluye por defecto.")
    if len(filas):
        _grafico(st, filas, tabla, unidad)
        st.caption(aviso_anios)
        if len(filas) > MAXIMO:
            st.caption(f"En la tabla se ven las {miles(MAXIMO)} filas más recientes. La descarga las trae todas.")
        columnas = fi.VISIBLES[:1] + [c for c, _ in propios] + fi.VISIBLES[1:] + [c for c, _ in del_caso]
        nombres = {"caso_id_canonico": "Fallo", "date_iso": "Fecha", "case_name_indice": "Carátula",
                   **dict(fi.criterios(base))}
        st.dataframe(fi.con_nombres(filas[columnas].head(MAXIMO), rotulos).rename(columns=nombres),
                     hide_index=True, width="stretch")

    ruta = fi.BASES[base]
    if len(filas) == len(tabla):
        st.markdown(f"Es la base entera. El [CSV completo]({url_archivo(ruta)}) está en GitHub.")
    elif len(filas):
        # El CSV se arma recién al apretar el botón (data es una función) y elegir no vuelve a correr la página.
        st.download_button("Descargar este recorte (CSV)",
                           lambda: fi.csv_del_recorte(base, lambda: abrir_por_partes(ruta), filas),
                           f"recorte_por_{base}.csv", "text/csv", key="filtrar_descarga", on_click="ignore")
        st.caption("Trae todas las columnas de la base. Se arma al apretar el botón y puede tardar unos segundos.")
