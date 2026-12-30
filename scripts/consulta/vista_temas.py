"""La pestaña Por año y tema, de las acordadas y de las resoluciones.

Dos gráficos, cuántas hay por año y cuántas por tema, y la tabla de donde salen. Cada pestaña
cuenta lo suyo y nunca las dos juntas. El tema de las acordadas lo pone el programa
tabla_temas_acordadas.py y el de las resoluciones es el que carga el sitio.
"""
__version__ = "0.1"  # H304: primera versión (M89)

import textwrap

import externos as ex
import pandas as pd

TODOS = "Todos"
BARRAS = 9      # temas con barra propia; si hay más, los que siguen van juntos en una y la tabla los trae todos
FALTAN = "Números que faltan en el sitio"
AZUL = {"light": "#257de0", "dark": "#338ced"}
GRIS = {"light": "#c4c7cc", "dark": "#6b6f76"}
TEXTOS = {
    "acordadas": {
        "titulo": "Acordadas de la Corte por año y por tema",
        "nombre": ("acordada", "acordadas"),
        "aviso": "**El tema no es un dato de la Corte.** Lo pone un programa que busca palabras en el resumen, y cada "
                 "acordada va en uno solo. En una muestra de 200 al azar coincidió con la lectura en 171 (85,5 %, con "
                 "un margen de 80 a 90 %). La lectura la hizo un modelo, Claude, y no una persona. Después se "
                 "corrigieron siete reglas. **Otros** junta las de asunto suelto y las que el resumen no permite "
                 "ubicar, como las que solo dicen que modifican otra acordada. Los "
                 f"[patrones]({ex.GITHUB}/_meta/acordadas/temas.csv) y la [tabla]({ex.GITHUB}/{ex.TEMAS_ACORDADAS}) "
                 "están en GitHub.",
    },
    "resoluciones": {
        "titulo": "Resoluciones administrativas de la Corte por año y por tema",
        "nombre": ("resolución", "resoluciones"),
        "aviso": "**El tema es el que carga el sitio y no siempre corresponde.** Por ejemplo, entre las licencias "
                 "anteriores a 2005 hay contratos. El sitio empieza el 1 de octubre de 1996, así que los números que "
                 "faltan ese año son los anteriores. En los demás años son números que el sitio no tiene en su "
                 "listado, y no se sabe de qué tema son.",
    },
}


def miles(n):
    return f"{n:,}".replace(",", ".")


def leer(clave, _cargar, _abrir):
    return ex.anios_y_temas(clave, _cargar, _abrir)


def cuadro(filas, faltan=None):
    """Una fila por año, todos los del período, con el total y una columna por tema, del más al menos frecuente.
    Otros va al final. `faltan`, {año: cuántos}, suma esa columna."""
    t = pd.crosstab(filas["Año"], filas["Tema"])
    orden = list(filas["Tema"].value_counts().index)
    if "Otros" in orden and faltan is None:   # en las resoluciones Otros es un tema más del sitio
        orden.append(orden.pop(orden.index("Otros")))
    t = t.reindex(range(filas["Año"].min(), filas["Año"].max() + 1), fill_value=0)[orden]
    t.insert(0, "Total", t.sum(axis=1))
    if faltan is not None:
        t.insert(1, FALTAN, [faltan.get(a, 0) for a in t.index])
    return t.rename_axis(index="Año", columns=None).reset_index()


def barras_por_tema(t):
    """(tema, cuántas) de la tabla de cuadro(), con los más chicos juntos si no entran."""
    n = t.drop(columns=["Año", "Total", FALTAN], errors="ignore").sum()
    if len(n) > BARRAS + 1:
        n = pd.concat([n.iloc[:BARRAS], pd.Series({f"Los otros {len(n) - BARRAS} temas": n.iloc[BARRAS:].sum()})])
    return n


def _por_anio(st, alt, t, tema, cosas, color):
    serie = t[["Año"]].assign(Clase=cosas, n=t["Total" if tema == TODOS else tema])
    if tema == TODOS and FALTAN in t:
        serie = pd.concat([serie, t[["Año"]].assign(Clase=FALTAN, n=t[FALTAN])])
    clases = list(serie["Clase"].unique())
    serie["orden"] = serie["Clase"].map(clases.index)
    serie["Año"] = serie["Año"].astype(str)
    serie["Cuántas"] = serie["n"].map(miles)
    st.altair_chart(alt.Chart(serie).mark_bar().encode(
        x=alt.X("Año:O", title=None, axis=alt.Axis(labelAngle=0, labelOverlap=True)),
        y=alt.Y("n:Q", title=None, axis=alt.Axis(tickMinStep=1, labelExpr="replace(format(datum.value, ',d'), ',', '.')")),
        color=alt.Color("Clase:N", scale=alt.Scale(domain=clases, range=[AZUL[color], GRIS[color]]),
                        legend=alt.Legend(orient="top", title=None, labelLimit=400) if len(clases) > 1 else None),
        order="orden:Q", tooltip=["Año", "Clase", "Cuántas"]), width="stretch")


def _por_tema(st, alt, t, color):
    n = barras_por_tema(t)
    b = pd.DataFrame({"Tema": n.index, "n": n.to_numpy()})
    b["Porcentaje"] = 100 * b["n"] / b["n"].sum()
    b["rotulo"] = [f"{miles(x)} ({p:.1f} %)".replace(f"({p:.1f}", f"({p:.1f}".replace(".", ","))
                   for x, p in zip(b["n"], b["Porcentaje"])]
    b["renglones"] = ["|".join(textwrap.wrap(x, 22)) for x in b["Tema"]]   # partido, para que en el celular entren las barras
    base = alt.Chart(b).encode(
        y=alt.Y("renglones:N", sort=None, title=None,
                axis=alt.Axis(labelLimit=300, ticks=False, domain=False, labelExpr="split(datum.label, '|')")),
        x=alt.X("n:Q", title=None, axis=None, scale=alt.Scale(domain=[0, float(b["n"].max())], nice=False)),
        tooltip=["Tema", alt.Tooltip("rotulo:N", title="Cuántas")])
    texto = base.mark_text(align="left", dx=5, color="#fafafa" if color == "dark" else "#31333f").encode(text="rotulo:N")
    st.altair_chart((base.mark_bar(color=AZUL[color]) + texto).properties(height=38 * len(b), padding={"right": 95}), width="stretch")


def por_anio_y_tema(st, clave, cargar, abrir):
    """Dibuja la pestaña. Recibe lo mismo que vista_externos.mostrar."""
    import altair as alt
    x = TEXTOS[clave]
    filas = st.cache_resource(ttl=3600, show_spinner=False)(leer)(clave, cargar, abrir)
    guardar = {"persist_state": "session"}
    primero, ultimo = int(filas["Año"].min()), int(filas["Año"].max())
    st.header(x["titulo"])
    c = st.columns([2, 1])
    desde, hasta = c[0].slider("Años", primero, ultimo, (primero, ultimo), key=f"{clave}_t_anios", **guardar)
    temas = [TODOS] + sorted(filas["Tema"].unique())
    tema = c[1].selectbox("Tema del gráfico por año", temas, key=f"{clave}_t_tema", **guardar)
    filas = filas[filas["Año"].between(desde, hasta)]
    if not len(filas):
        st.caption("No hay ninguna en esos años.")
        return
    faltan = dict(ex.numeros_que_faltan(abrir(ex.ANIOS_RESOLUCIONES), desde, hasta)) if clave == "resoluciones" else None
    t = cuadro(filas, faltan)
    if tema != TODOS and tema not in t:
        t[tema] = 0
    color = "dark" if getattr(st.context.theme, "type", None) == "dark" else "light"
    n = int(t["Total" if tema == TODOS else tema].sum())
    st.subheader(f"Por año{'' if tema == TODOS else ', ' + tema}")
    st.markdown(f"**{miles(n)}** {x['nombre'][n != 1]}")
    _por_anio(st, alt, t, tema, x["nombre"][1].capitalize(), color)
    if faltan and tema != TODOS:
        st.caption(f"En estos años faltan {miles(sum(faltan.values()))} números que el sitio no tiene. "
                   "No se ven en este gráfico porque no se sabe de qué tema son.")
    st.subheader("Por tema, en el período elegido")
    _por_tema(st, alt, t, color)
    st.info(x["aviso"])
    st.dataframe(t, hide_index=True, width="stretch", column_config={"Año": st.column_config.NumberColumn(format="%d")})
    st.download_button("Descargar esta tabla (CSV)", t.to_csv(index=False).encode("utf-8"),
                       f"{clave}_por_anio_y_tema.csv", "text/csv", key=f"{clave}_t_descarga", on_click="ignore")
