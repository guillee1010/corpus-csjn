"""La pestaña de los históricos, la de las acordadas y la de las resoluciones.

Recibe Streamlit y una función que abre un archivo del repo, así que sirve igual para la
consulta en línea (lee GitHub) y para el explorador (lee el disco). La lectura y la
búsqueda están en externos.py.
"""
__version__ = "0.1"  # H298: primera versión (M89, las aplicaciones no leían los datos nuevos).

import externos as ex

MAXIMO = 1000   # filas que se mandan al navegador; la descarga trae todas

TEXTOS = {
    "historicos": {
        "titulo": "Sumarios y fallos de 1863 a 2005",
        "origen": "Fuente, la [consulta de sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/"
                  "consultaSumarios/consulta.html) de la Secretaría de Jurisprudencia de la Corte.",
        "aviso": "**Una fila no es un fallo.** Un fallo puede tener varias filas, porque la Secretaría "
                 "carga sumarios. Casi todas las fechas anteriores a 1987 son solo el año. La "
                 "clasificación de la Secretaría (sentido, tipo de recurso, votos) está solo en 2.735 "
                 "filas y no se muestra acá.",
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


def mostrar(st, clave, tabla, abrir):
    """Dibuja la pestaña. `tabla` sale de externos.leer y `abrir(ruta)` da un archivo del repo."""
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
