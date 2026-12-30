"""Históricos, acordadas y resoluciones: leer cada tabla y buscar en ella (sin Streamlit).

Son tres tablas de output/externos/ y tres universos distintos. Ninguna función las
junta. Cada una se lee entera como texto, solo con las columnas que se usan, y sale con
los nombres que ve quien consulta, lo más reciente primero.

    tabla = leer("acordadas", ruta_o_archivo)
    filas = buscar(tabla, desde=1990, hasta=2006, palabras="feria judicial")
    filas[columnas("acordadas")]
"""
__version__ = "0.3"  # H304: anios_y_temas(), el año y el tema de cada acordada o resolución. // 0.2 H302: leer_votos(), los votos que carga la Secretaría de Jurisprudencia. // 0.1 H300: primera versión (M89, las aplicaciones no leían los datos nuevos).

import json
import re
import unicodedata

import pandas as pd

CARPETA = "output/externos"
GITHUB = "https://github.com/guillee1010/corpus-csjn/blob/main"
SJCONSULTA = "https://sjconsulta.csjn.gov.ar/sjconsulta"
TOMO = "https://sjservicios.csjn.gov.ar/sj/tomosFallos.do?method=verTomoPagina&tomo={0}&pagina={1}#page={1}"

# archivo, {columna del CSV: nombre que se muestra}, columnas donde se buscan las palabras.
TABLAS = {
    "historicos": {
        "archivo": f"{CARPETA}/csjn_sjconsulta_fallos_historico.csv",
        "mostrar": {"fecha": "Fecha", "tomo": "Tomo", "pagina": "Página", "autos": "Carátula",
                    "voces_sumarios": "Voces", "expediente": "Expediente", "link_documento": "Enlace"},
        "auxiliares": ["anio"],
        "palabras_en": ["Carátula", "Voces"],
        "orden": ["_anio", "Tomo", "Página"], "ascendente": [False, False, True],
    },
    "acordadas": {
        "archivo": f"{CARPETA}/acordadas/csjn_acordadas.csv",
        "mostrar": {"fecha": "Fecha", "numero": "Número", "resumen": "Resumen",
                    "expediente": "Expediente", "parte": "Parte", "enlace": "PDF",
                    "id": "Texto", "observacion": "Observación"},
        "auxiliares": ["anio", "tiene_md"],
        "palabras_en": ["Resumen"],
        "orden": ["_anio", "Número"], "ascendente": [False, False],
    },
    "resoluciones": {
        "archivo": f"{CARPETA}/resoluciones/csjn_resoluciones.csv",
        "mostrar": {"fecha": "Fecha", "numero": "Número", "resumen": "Resumen",
                    "expediente": "Expediente", "tema_2": "Tema", "tema_3": "Subtema",
                    "tema_4": "Detalle", "enlace": "PDF"},
        "auxiliares": ["anio"],
        "palabras_en": ["Resumen"],
        "orden": ["_anio", "Número"], "ascendente": [False, False],
    },
}
VOTOS = f"{CARPETA}/csjn_sjconsulta_votos.csv"
ANIOS_VOTOS = f"{CARPETA}/csjn_sjconsulta_votos_anios.csv"
TEMAS_ACORDADAS = f"{CARPETA}/acordadas/csjn_acordadas_temas.csv"
ANIOS_RESOLUCIONES = f"{CARPETA}/resoluciones/csjn_resoluciones_anios.csv"
NUMERICAS = ["Tomo", "Página", "Número"]
RE_DIA = re.compile(r"^(\d\d)/(\d\d)/(\d{4})$")


def normalizar(texto):
    """Minúsculas y sin tildes, para buscar."""
    return "".join(c for c in unicodedata.normalize("NFKD", texto)
                   if not unicodedata.combining(c)).lower()


def columnas(clave):
    """Los nombres de las columnas que se muestran, en orden."""
    return list(TABLAS[clave]["mostrar"].values())


def enlace_historico(link, tomo, pagina):
    """El enlace que se puede abrir.

    El de tipo verDocumentoTomo.html abre una página que solo tiene escrita la dirección del
    PDF, así que se arma esa dirección. Los demás son relativos al sitio de sjconsulta, y al
    del análisis se le saca `cache`, que es la hora de la descarga.
    """
    if not link:
        return None
    if "verDocumentoTomo.html" in link:
        return TOMO.format(tomo, pagina) if tomo and pagina else None
    return SJCONSULTA + re.sub(r"&cache=\d+", "", link)


def leer(clave, origen):
    """La tabla con los nombres que se muestran, más `_anio` y `_busca`."""
    t = TABLAS[clave]
    df = pd.read_csv(origen, dtype=str, keep_default_na=False,
                     usecols=list(t["mostrar"]) + t["auxiliares"])
    if clave == "historicos":
        df["link_documento"] = [enlace_historico(*x) for x in
                                zip(df["link_documento"], df["tomo"], df["pagina"])]
        df["fecha"] = df["fecha"].str.replace(RE_DIA, r"\3-\2-\1", regex=True)
        df["autos"] = df["autos"].str.split().str.join(" ")   # el sitio corta renglones en el medio
    if clave == "acordadas":
        df["id"] = [f"{GITHUB}/{CARPETA}/acordadas/md/{i}.md" if md == "1" else None
                    for i, md in zip(df["id"], df["tiene_md"])]
    df = df.rename(columns=t["mostrar"])
    df["_anio"] = df["anio"].astype(int)
    for c in NUMERICAS:
        if c in df:
            df[c] = pd.to_numeric(df[c]).astype("Int64")
    busca = df[t["palabras_en"][0]]
    for c in t["palabras_en"][1:]:
        busca = busca + " " + df[c]
    df["_busca"] = busca.map(normalizar)
    df = df.sort_values(t["orden"], ascending=t["ascendente"], kind="stable")
    return df[columnas(clave) + ["_anio", "_busca"]].reset_index(drop=True)


def buscar(df, desde=None, hasta=None, palabras="", **iguales):
    """Las filas del período que tienen todas las palabras, en cualquier orden.

    `iguales` compara una columna con un valor exacto, por ejemplo Tomo=254 o Tema="Personal".
    Un valor None no filtra.
    """
    sel = pd.Series(True, index=df.index)
    if desde is not None:
        sel &= df["_anio"] >= int(desde)
    if hasta is not None:
        sel &= df["_anio"] <= int(hasta)
    for columna, valor in iguales.items():
        if valor is not None:
            sel &= (df[columna] == valor).fillna(False).astype(bool)
    for palabra in normalizar(palabras).split():
        sel &= df["_busca"].str.contains(palabra, regex=False)
    return df[sel]


def leer_votos(origen):
    """(casos, firmas) de la tabla de votos de sjconsulta, con las columnas que usa analisis.py.

    casos tiene una fila por fallo y firmas una por fallo y juez, también los que no firman. La
    disidencia parcial va con la total, porque la Secretaría las distingue solo en una parte de los
    años. Los fallos cargados en bloques no dicen quién no firmó, y en ellos n_funciones va vacío.
    """
    d = pd.read_csv(origen, dtype=str, keep_default_na=False,
                    usecols=["anio", "posiciones", "patron", "fuente"])
    casos = pd.DataFrame({"caso_id_canonico": d.index, "anio": d["anio"], "voting_pattern": d["patron"]})
    filas = []
    for caso, anio, patron, pos, fuente in zip(d.index, d["anio"], d["patron"], d["posiciones"], d["fuente"]):
        pos = json.loads(pos)
        titulares = None if fuente == "bloques" else sum("(conjuez" not in j for j in pos)
        filas += [(caso, anio, j, p.replace(" parcial", ""), patron, titulares, "(conjuez" in j) for j, p in pos.items()]
    return casos, pd.DataFrame(filas, columns=["caso_id_canonico", "anio", "juez", "estado",
                                               "voting_pattern", "n_funciones", "conjuez"])


def cobertura_votos(origen):
    """{año: qué parte de los fallos que lista la Secretaría tiene votos cargados}."""
    a = pd.read_csv(origen, dtype={"anio": str})
    return dict(zip(a["anio"], a["n_con_votos"] / a["n_fallos"]))


def anios_y_temas(clave, cargar, abrir):
    """El año y el tema, una fila por acordada o por resolución.

    El tema de las acordadas está en su propia tabla, que ya deja afuera los anexos y las repetidas.
    """
    if clave == "acordadas":
        t = pd.read_csv(abrir(TEMAS_ACORDADAS), usecols=["anio", "tema"])
        return t.rename(columns={"anio": "Año", "tema": "Tema"})
    return cargar()[["_anio", "Tema"]].rename(columns={"_anio": "Año"})


def numeros_que_faltan(origen, desde, hasta):
    """[(año, cuántos)] de los números de resolución que el sitio no tiene, de más a menos."""
    a = pd.read_csv(origen)
    a = a[a["anio"].between(int(desde), int(hasta)) & (a["numeros_que_faltan"] > 0)]
    a = a.sort_values("numeros_que_faltan", ascending=False)
    return [(int(x), int(n)) for x, n in zip(a["anio"], a["numeros_que_faltan"])]
