"""Filtrar las dos bases listas para usar, por caso y por juez (sin Streamlit, para poder probarlo).

Los criterios salen de criterios.csv, una fila por criterio. `columna` es el nombre en la base,
`nombre` es el que ve quien consulta y `base` dice dónde vale. "caso" vale en las dos bases,
porque la base por juez trae todas las columnas del fallo, y "juez" solo en la base por juez.
Para sumar un criterio se agrega una fila. Dos criterios no son columnas de la base y se
calculan acá, `anio` (de date_iso) e `integracion` (con analisis.preparar, como en Votos).

El nombre en castellano de cada valor está en _meta/consulta/nombres.csv (columna, como_viene, nombre). Solo cambia
lo que se ve. Un valor sin fila se muestra como viene. `juez`, `anio` e `integracion` no llevan filas.

En memoria queda solo lo que se ve en pantalla. El CSV de un recorte se arma leyendo el
archivo fila por fila, con todas sus columnas y sin cambiar ningún valor, y de a uno por vez.
Con pandas, dos descargas a la vez llevaban la app a 781 MB (H319).
"""
__version__ = "0.2"  # H321: nombre en castellano al lado de cada valor, de _meta/consulta/nombres.csv. // 0.1 H319: primera versión.

import csv
import io
import threading
from pathlib import Path

import pandas as pd

import analisis as an

CRITERIOS = Path(__file__).resolve().parent / "criterios.csv"
NOMBRES = "_meta/consulta/nombres.csv"
BASES = {"caso": "output/parser/csjn_base_por_caso.csv",
         "juez": "output/parser/csjn_base_por_juez.csv"}
CLAVE = {"caso": ["caso_id_canonico"], "juez": ["caso_id_canonico", "juez"]}   # una fila cada una
VISIBLES = ["caso_id_canonico", "date_iso", "case_name_indice"]   # van en la tabla antes de los criterios
PARA_CALCULAR = ["posiciones", "titulares_ausentes", "is_full_bench"]
_UNA_POR_VEZ = threading.Lock()   # dos CSV armándose juntos duplican la memoria de paso
csv.field_size_limit(10_000_000)  # hay frases y listas más largas que el límite que trae Python


def criterios(base):
    """[(columna, nombre)] de los criterios de esa base, en el orden de la tabla."""
    t = pd.read_csv(CRITERIOS, dtype=str)
    return [(c, n) for c, n, b in zip(t["columna"], t["nombre"], t["base"]) if b in ("caso", base)]


def nombres(origen):
    """{(columna, valor como viene): nombre que se muestra}."""
    t = pd.read_csv(origen, dtype=str, keep_default_na=False)
    return {(f.columna, f.como_viene): f.nombre for f in t.itertuples()}


def rotulo(tabla_de_nombres, columna, valor, cantidad=""):
    """El nombre con el valor como viene al lado, o solo el valor si la tabla no lo tiene.

    El nombre y la cantidad van primero porque la lista de la barra lateral es angosta y corta el final.
    """
    nombre = tabla_de_nombres.get((columna, valor))
    crudo = valor or "(vacío)"
    n = f" ({cantidad})" if cantidad else ""
    return f"{nombre}{n} · {crudo}" if nombre else crudo + n


def con_nombres(filas, tabla_de_nombres):
    """Copia de `filas` para la pantalla, con el nombre al lado de cada valor."""
    filas = filas.copy()
    for columna in {c for c, _ in tabla_de_nombres} & set(filas.columns):
        filas[columna] = [v if (columna, v) not in tabla_de_nombres else rotulo(tabla_de_nombres, columna, v)
                          for v in filas[columna]]
    return filas


def leer(base, origen):
    """La base recortada a lo que se ve, con `anio` e `integracion`, lo más reciente primero."""
    calculadas = {"anio", "integracion"}
    columnas = VISIBLES + [c for c, _ in criterios(base) if c not in calculadas]
    d = pd.read_csv(origen, dtype=str, keep_default_na=False, usecols=columnas + PARA_CALCULAR)
    d["anio"] = d["date_iso"].str[:4]
    p = an.preparar(d)
    d["integracion"] = p["integracion_rotulo"]
    d = d.drop(columns=PARA_CALCULAR)
    return d.sort_values("date_iso", ascending=False, kind="stable").reset_index(drop=True)


def filtrar(tabla, elegido):
    """`elegido` es {columna: [valores]}. Dentro de un criterio suma y entre criterios cruza.
    Un criterio sin elegir no filtra."""
    sel = pd.Series(True, index=tabla.index)
    for columna, valores in elegido.items():
        if valores:
            sel &= tabla[columna].isin(valores)
    return tabla[sel]


def valores(tabla, columna):
    """{valor: filas de la base entera}. Año e integración van en orden y el resto, de más a menos."""
    n = tabla[columna].value_counts()
    if columna in ("anio", "integracion"):
        n = n.sort_index()
    return {v: int(k) for v, k in n.items()}


def csv_del_recorte(base, abrir_base, recorte):
    """El CSV de las filas de `recorte`, con todas las columnas de la base y en el orden del archivo.

    `abrir_base()` devuelve el archivo abierto para leer bytes. Conviene que lo lea por partes.
    """
    quedan = set(recorte[CLAVE[base]].itertuples(index=False, name=None))
    salida = io.BytesIO()
    with _UNA_POR_VEZ:
        with io.TextIOWrapper(abrir_base(), encoding="utf-8", newline="") as entrada:
            filas = csv.reader(entrada)
            texto = io.TextIOWrapper(salida, encoding="utf-8", newline="")
            escribir = csv.writer(texto, lineterminator="\n").writerow
            encabezado = next(filas)
            donde = [encabezado.index(c) for c in CLAVE[base]]
            escribir(encabezado)
            for fila in filas:
                if tuple(fila[i] for i in donde) in quedan:
                    escribir(fila)
            texto.detach()   # escribe lo pendiente y deja `salida` abierta
    return salida.getvalue()
