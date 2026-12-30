"""La pestaña de los históricos, la de las acordadas y la de las resoluciones.

Recibe Streamlit y una función que abre un archivo del repo, así que sirve igual para la
consulta en línea (lee GitHub) y para el explorador (lee el disco). La lectura y la
búsqueda están en externos.py.
"""
__version__ = "0.5"  # H306: en Históricos arrancan elegidos los jueces que firman en el último año del período; Acordadas y Resoluciones abren en el gráfico. // 0.4 H304: Acordadas y Resoluciones, con la pestaña Por año y tema (vista_temas.py). // 0.3 H303: Históricos abre en el gráfico por juez y año, con un deslizador para elegir el período, y la tabla se carga recién al abrir el buscador. // 0.2 H302: en Históricos, los votos que carga la Secretaría, por juez y año y por clase de fallo. // 0.1 H300: primera versión (M89, las aplicaciones no leían los datos nuevos).

import analisis as an
import externos as ex
import vista_temas

MINIMO = 20     # fallos en el año (o firmados por el juez) para que el porcentaje vaya al gráfico
COMPLETO = 0.8  # con menos votos cargados que esto, el año se dibuja más apagado
ELEGIDOS = 10   # jueces que arrancan elegidos en el gráfico; con más, las líneas no se siguen
MAXIMO = 1000   # filas que se mandan al navegador; la descarga trae todas

TEXTOS = {
    "historicos": {
        "titulo": "Sumarios y fallos de 1863 a 2005",
        "origen": "Fuente, la [consulta de sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/"
                  "consultaSumarios/consulta.html) de la Secretaría de Jurisprudencia de la Corte.",
        "aviso": "**Una fila no es un fallo.** Un fallo puede tener varias filas, porque la Secretaría "
                 "carga sumarios. Casi todas las fechas anteriores a 1987 son solo el año. La "
                 "clasificación de la Secretaría (sentido, tipo de recurso) está solo en 2.735 "
                 "filas y no se muestra acá. Los votos están en las otras dos pestañas.",
        "palabras": "Palabras de la carátula o de las voces",
    },
    "acordadas": {
        "titulo": "Acordadas de la Corte, 1863 a 2026",
        "origen": "Fuente, la página de [acordadas](https://www.csjn.gov.ar/decisiones/acordadas) del "
                  "sitio de la Corte, bajada el 27 de diciembre de 2026.",
        "aviso": "Las que no tienen texto son manuscritas, de 1863 a 1965, y hay que verlas en el PDF. "
                 "El texto lo leyó un programa y tiene errores, sobre todo en el número, el día y las "
                 "firmas.",
        "palabras": "Palabras del resumen",
    },
    "resoluciones": {
        "titulo": "Resoluciones administrativas de la Corte, 1996 a 2026",
        "origen": "Fuente, la página de [resoluciones](https://www.csjn.gov.ar/decisiones/resoluciones) "
                  "del sitio de la Corte, bajada el 29 de diciembre de 2026.",
        "aviso": "El sitio empieza el 1 de octubre de 1996. El tema es el que carga el sitio y no "
                 "siempre corresponde. A 4.789 resoluciones, casi todas de 2005 a 2008, les falta el "
                 "resumen, así que no salen al buscar por palabras.",
        "palabras": "Palabras del resumen",
    },
}
LEEME = {"historicos": "CODEBOOK.md", "acordadas": f"{ex.CARPETA}/acordadas/LEEME.md",
         "resoluciones": f"{ex.CARPETA}/resoluciones/LEEME.md"}


def miles(n):
    return f"{n:,}".replace(",", ".")


def _n(n, uno, varios):
    """El número con su sustantivo, por ejemplo 1 acordada o 4.676 acordadas."""
    return f"{miles(n)} {uno if n == 1 else varios}"


def _cuantas(clave, filas):
    """El renglón que dice cuántas filas hay con esos filtros."""
    if clave == "historicos":
        paginas = filas[["Tomo", "Página"]].dropna().drop_duplicates()
        return (f"**{_n(len(filas), 'fila', 'filas')}**, en "
                f"{_n(len(paginas), 'página', 'páginas distintas')} de Fallos.")
    if clave == "acordadas":
        n = int((filas["Parte"] == "acordada").sum())
        texto = (f"**{_n(n, 'acordada', 'acordadas')}**. Con texto, "
                 f"{_n(int(filas['Texto'].notna().sum()), 'documento', 'documentos')}.")
        otros = len(filas) - n
        return texto + (f" Filas que son un anexo, otra versión o un duplicado, {miles(otros)}." if otros else "")
    return f"**{_n(len(filas), 'resolución', 'resoluciones')}**"


def _numero(donde, nombre, clave):
    """Una casilla para un número exacto. Vacía no filtra; None, None si no es un número."""
    escrito = donde.text_input(nombre, key=f"{clave}_{nombre}", persist_state="session").strip()
    if escrito and not escrito.isdigit():
        donde.caption("Tiene que ser un número.")
        return None
    return int(escrito) if escrito else None


QUE_ES_CADA_CLASE = (
    "- **Unánime:** todos los que firman forman la mayoría.\n"
    "- **Con voto concurrente:** al menos un juez llega a la misma decisión con sus propios fundamentos "
    "(según su voto).\n"
    "- **Con disidencia:** al menos un juez disiente, en todo o en parte.\n"
    "- **Con voto concurrente y disidencia:** las dos cosas en el mismo fallo.\n"
    "- Cada fallo está en una sola clase y las cuatro suman 100 %.")
COLORES = {"light": ["#257de0", "#f47230", "#00b894", "#f2a600"],
           "dark": ["#338ced", "#e76624", "#00a888", "#d28e05"]}


# Un color por juez. Los diez primeros, los más distintos entre sí, van a los jueces que arrancan elegidos.
COLORES_JUECES = ["#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#9467bd", "#17becf", "#e377c2", "#8c564b", "#a8a91c",
                  "#7f7f7f", "#5b5bff", "#c2185b", "#0a9b88", "#b35c00", "#6d8b00", "#c49c00", "#4fa3e0", "#b052d8",
                  "#ff6f61", "#5f8f6f"]


def _con_asterisco(incompletos):
    """Para el eje de los años, la expresión de Vega que les pone un asterisco a los incompletos."""
    return f"indexof({list(incompletos)}, datum.value) >= 0 ? datum.value + '*' : datum.value"


def grafico_division(st, t, incompletos=()):
    """Una columna por año con el porcentaje de cada clase. `t` sale de analisis.division_anual.
    Los años de `incompletos` van más apagados."""
    import altair as alt
    t = t[t["Fallos"] >= MINIMO]
    if not len(t):
        st.caption(f"No hay ningún año con {MINIMO} fallos o más para graficar.")
        return
    clases = list(an.DIVISION.values())
    largo = t.melt(["Año", "Fallos"], [f"{c} (%)" for c in clases], "Clase", "Porcentaje")
    largo["Clase"] = largo["Clase"].str.removesuffix(" (%)")
    largo["orden"] = largo["Clase"].map(clases.index)
    largo["Completo"] = ~largo["Año"].isin(list(incompletos))
    anios = [str(a) for a in range(int(t["Año"].min()), int(t["Año"].max()) + 1)]   # el año sin datos queda vacío
    tema = "dark" if getattr(st.context.theme, "type", None) == "dark" else "light"
    st.altair_chart(alt.Chart(largo).mark_bar(stroke="#191919" if tema == "dark" else "#ffffff", strokeWidth=1).encode(
        x=alt.X("Año:O", scale=alt.Scale(domain=anios), title=None, axis=alt.Axis(
            labelAngle=0, labelOverlap=True, labelExpr=_con_asterisco(incompletos))),
        y=alt.Y("Porcentaje:Q", title="% de los fallos del año", scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("Clase:N", scale=alt.Scale(domain=clases, range=COLORES[tema]),
                        legend=alt.Legend(orient="top", title=None, labelLimit=300)),
        order=alt.Order("orden:Q"),
        opacity=alt.condition("datum.Completo", alt.value(1), alt.value(0.45)),
        tooltip=["Año", "Clase", alt.Tooltip("Porcentaje:Q", format=".1f"), "Fallos"]), width="stretch")


def grafico_jueces(st, t, medida, anios, incompletos, colores):
    """Una línea por juez, con su color de `colores`. El año sin datos corta la línea."""
    import altair as alt
    serie = t.pivot(index="Año", columns="Juez", values=medida).reindex(anios)
    largo = serie.reset_index().melt("Año", var_name="Juez", value_name="valor")
    grafico = alt.Chart(largo).mark_line(point=True).encode(
        x=alt.X("Año:O", scale=alt.Scale(domain=anios), title=None,
                axis=alt.Axis(labelOverlap=True, labelExpr=_con_asterisco(incompletos))),
        y=alt.Y("valor:Q", title=medida),
        color=alt.Color("Juez:N", scale=alt.Scale(domain=list(serie.columns),
                                                  range=[colores[j] for j in serie.columns]), legend=alt.Legend(orient="bottom", title=None, columns=6)),
        tooltip=["Juez", "Año", alt.Tooltip("valor:Q", title=medida, format=".1f")])
    # Con otra clave se dibuja de nuevo. Si se actualiza en el lugar, los nombres de la leyenda quedan encimados.
    st.altair_chart(grafico, width="stretch", height=440,
                    key="votos_h_grafico_" + "_".join([medida, anios[0], anios[-1], *serie.columns]))


def cargar_votos(_abrir):
    return *ex.leer_votos(_abrir(ex.VOTOS)), ex.cobertura_votos(_abrir(ex.ANIOS_VOTOS))


def _descarga(st, tabla, nombre):
    st.download_button("Descargar esta tabla (CSV)", tabla.to_csv(index=False).encode("utf-8"),
                       f"{nombre}.csv", "text/csv", key=f"{nombre}_descarga", on_click="ignore")


QUE_CUENTA_CADA_JUEZ = (
    "- **Firmados:** fallos en que el juez está en la mayoría, vota por separado o disiente.\n"
    "- **Disidencia y según su voto:** porcentaje sobre sus firmados. La disidencia parcial cuenta como "
    "disidencia.\n"
    "- **Firma la cabeza en divididos:** en los fallos no unánimes que firmó, cuántas veces formó la mayoría.\n"
    "- **No firma:** los fallos en que la Secretaría lo anota entre los que no participan (ella los llama "
    "abstenciones). No dice el motivo. Desde 2012 no carga ese dato.")


def jueces_elegidos(firmas):
    """Los jueces que arrancan en el gráfico: los que firman en el último año del período y después los que más
    firmaron, hasta ELEGIDOS. Si fuera solo por cantidad, quienes entraron hace poco no estarían nunca."""
    firmas = firmas[~firmas["conjuez"] & (firmas["estado"] != "no firma")]
    todos = firmas.groupby("juez").size().sort_values(ascending=False)
    ultimo = firmas[firmas["anio"] == firmas["anio"].max()].groupby("juez").size()
    actuales = [j for j in todos.index if ultimo.get(j, 0) >= MINIMO]
    return list(todos.index), (actuales + [j for j in todos.index if j not in actuales])[:ELEGIDOS]


def colores_de_jueces(firmas):
    """{juez: color}, el mismo en cualquier período. Hay veinte y alcanzan para todos los que se grafican."""
    todos, elegidos = jueces_elegidos(firmas)
    orden = elegidos + [j for j in todos if j not in elegidos]
    return {j: COLORES_JUECES[i % len(COLORES_JUECES)] for i, j in enumerate(orden)}


def votos_historicos(st, abrir, que):
    """Los votos que carga la Secretaría, con el gráfico arriba. `que` es "juez" o "division"."""
    casos, firmas, cobertura = st.cache_resource(ttl=3600, show_spinner="Cargando los votos…")(cargar_votos)(abrir)
    guardar = {"persist_state": "session"}
    por_anio = casos.groupby("anio").size()
    primero, ultimo = int(por_anio[por_anio >= MINIMO].index.min()), int(por_anio.index.max())
    st.header(f"Votos según la Secretaría de Jurisprudencia, {primero} a {ultimo}")
    desde, hasta = map(str, st.slider("Años", primero, ultimo, (primero, ultimo), key="votos_h_anios", **guardar))
    colores = colores_de_jueces(firmas)
    casos, firmas = (x[(x["anio"] >= desde) & (x["anio"] <= hasta)] for x in (casos, firmas))
    incompletos = [a for a in sorted(casos["anio"].unique()) if cobertura.get(a, 0) < COMPLETO]
    if que == "division":
        t = an.division_anual(casos)
        grafico_division(st, t, incompletos)
    else:
        titulares, elegidos = jueces_elegidos(firmas)
        c = st.columns([3, 1])
        jueces = c[0].multiselect("Jueces", titulares, default=elegidos,
                                  key=f"votos_h_jueces_{desde}_{hasta}", **guardar)
        t = an.serie_juez(firmas[~firmas["conjuez"]], jueces)
        t = t[[x for x in t.columns if not x.startswith("Disid. parcial")]].rename(
            columns=lambda x: x.replace("Disid. total", "Disidencia"))
        if len(t):
            medida = c[1].selectbox("Gráfico", [x for x in t.columns if x.endswith("(%)")],
                                    key="votos_h_medida", **guardar)
            serie = t[(t["Firmados"] >= MINIMO) & ~t["Año"].isin(incompletos)]
            grafico_jueces(st, serie, medida, [str(a) for a in range(int(desde), int(hasta) + 1)], incompletos, colores)
    if incompletos:
        st.markdown(
            "\\* Años incompletos. El listado del sitio de la Corte informa los votos de solo una parte de los "
            "fallos, " + ", ".join(f"{a} ({100 * cobertura.get(a, 0):.0f} %)" for a in incompletos) + ". "
            + ("Van más apagados" if que == "division" else "Están en la tabla y no en el gráfico")
            + ", porque no se sabe si los fallos que faltan se parecen a los cargados.")
    pie = f"{_n(len(casos), 'fallo', 'fallos')} con votos cargados."
    if que == "juez":
        pie += f" Tampoco se grafican los años en que un juez firma menos de {MINIMO} fallos."
    st.caption(pie)
    with st.expander("Qué cuenta"):
        st.markdown(QUE_ES_CADA_CLASE if que == "division" else QUE_CUENTA_CADA_JUEZ)
    st.dataframe(t, hide_index=True, width="stretch")
    _descarga(st, t, f"historicos_{que}")
    st.info("Los votos son los que carga la Secretaría de Jurisprudencia en sjconsulta, y no los que lee este proyecto "
            "en los tomos, que están en la pestaña de los fallos de 2006 en adelante. En los 5.240 fallos que están en "
            "las dos fuentes coincide la posición del 99 % de los jueces. **Antes de 1990 la Secretaría cargó los votos "
            "de muy pocos fallos, que no están en esta pantalla y sí en el CSV.**")


def mostrar(st, clave, cargar, abrir):
    """Dibuja la pestaña. `cargar()` da la tabla de externos.leer y `abrir(ruta)`, un archivo del repo."""
    nombres = {"Por año y tema": "temas", "Buscar": "buscar"}
    if clave == "historicos":
        nombres = {"Por juez y año": "juez", "Unanimidad y disidencias": "division", "Buscar": "buscar"}
    pestanias = st.tabs(list(nombres), key=f"{clave}_ver", on_change="rerun")
    for p, que in zip(pestanias, nombres.values()):
        if p.open:
            with p:
                if que == "buscar":
                    buscador(st, clave, cargar(), abrir)
                elif que == "temas":
                    vista_temas.por_anio_y_tema(st, clave, cargar, abrir)
                else:
                    votos_historicos(st, abrir, que)


def buscador(st, clave, tabla, abrir):
    """El título, los filtros, la tabla y la descarga."""
    t = TEXTOS[clave]
    st.header(t["titulo"])
    st.caption(f"{t['origen']} Qué trae cada columna, en [la documentación]({ex.GITHUB}/{LEEME[clave]}). "
               f"El [CSV completo]({ex.GITHUB}/{ex.TABLAS[clave]['archivo']}) está en GitHub.")

    anios = sorted(tabla["_anio"].unique().tolist())
    guardar = {"persist_state": "session"}
    c = st.columns(4 if clave != "acordadas" else 3)
    desde = c[0].selectbox("Desde", anios, key=f"{clave}_desde", **guardar)
    hasta = c[1].selectbox("Hasta", anios, index=len(anios) - 1, key=f"{clave}_hasta", **guardar)
    iguales = {}
    if clave == "historicos":
        iguales = {n: _numero(c[i], n, clave) for i, n in [(2, "Tomo"), (3, "Página")]}
    else:
        iguales["Número"] = _numero(c[2], "Número", clave)
    if clave == "resoluciones":
        todos = "Todos"
        temas = [todos] + sorted(x for x in tabla["Tema"].unique() if x)
        tema = c[3].selectbox("Tema", temas, key=f"{clave}_tema", **guardar)
        if tema != todos:
            iguales["Tema"] = tema
            sub = [todos] + sorted(x for x in tabla.loc[tabla["Tema"] == tema, "Subtema"].unique() if x)
            subtema = st.selectbox("Subtema", sub, key=f"{clave}_subtema_{tema}", **guardar)
            iguales["Subtema"] = None if subtema == todos else subtema
    palabras = st.text_input(t["palabras"], key=f"{clave}_palabras", **guardar,
                             help="Busca las filas que tienen todas las palabras, en cualquier orden. "
                                  "No distingue mayúsculas ni tildes. Encuentra también partes de palabras.")

    filas = ex.buscar(tabla, desde, hasta, palabras, **iguales)
    st.markdown(_cuantas(clave, filas))
    if len(filas) > MAXIMO:
        st.caption(f"Se ven las {miles(MAXIMO)} más recientes. La descarga las trae todas.")
    vista = filas[ex.columnas(clave)]
    enlace = st.column_config.LinkColumn
    st.dataframe(vista.head(MAXIMO), hide_index=True, width="stretch", column_config={
        "Enlace": enlace(display_text="abrir"), "PDF": enlace(display_text="abrir"),
        "Texto": enlace(display_text="leer"),
        **{n: st.column_config.NumberColumn(format="%d", width="small") for n in ex.NUMERICAS},
        **{n: st.column_config.TextColumn(width="large") for n in ("Carátula", "Resumen")},
        "Voces": st.column_config.TextColumn(width="medium")})
    st.download_button("Descargar este recorte (CSV)",
                       lambda: vista.to_csv(index=False).encode("utf-8"),
                       f"{clave}.csv", "text/csv", key=f"{clave}_descarga", on_click="ignore")
    st.info(t["aviso"])
    if clave == "resoluciones":
        faltan = ex.numeros_que_faltan(abrir(ex.ANIOS_RESOLUCIONES), desde, hasta)
        if faltan:
            detalle = ", ".join(f"{miles(n)} en {a}" for a, n in faltan[:5])
            st.caption(f"En los años elegidos faltan {miles(sum(n for _, n in faltan))} números de "
                       f"resolución que el sitio no tiene en su listado ({detalle}"
                       f"{' y el resto en otros años' if len(faltan) > 5 else ''}).")
