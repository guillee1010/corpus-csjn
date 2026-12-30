"""Las estadísticas oficiales de la Corte: los gráficos elegidos y el índice de las tablas (sin Streamlit).

Los informes están en output/externos/oficina_estadisticas/, con los nombres de columnas y de categorías que
les pone la Oficina, que cambian de un informe a otro. Dos tablas de _meta/oficina_estadisticas/ los traducen.

    graficos.csv  de qué archivo, columna y fila sale cada gráfico, y el total oficial con el que tiene que cerrar
    nombres.csv   el nombre claro de cada secretaría, vía de acceso y materia

    t = series(abrir)       # grafico, serie, periodo, nombre, casos
    i = indice(abrir)       # una fila por gráfico de los tableros, también los que no traen datos
"""
__version__ = "0.1"  # H305: primera versión (M89)

import pandas as pd

META = "_meta/oficina_estadisticas"
CARPETA = "output/externos/oficina_estadisticas"
TOTALES = {"Todo", "%all%"}
EN_PARTES = "parte"   # unidad de las tablas que traen la proporción y no la cantidad


def _leer(abrir, ruta):
    return pd.read_csv(abrir(ruta), dtype=str, keep_default_na=False, encoding="utf-8-sig")


def _limpio(texto):
    return " ".join(texto.split())


def _casos(texto, unidad, total):
    """La cantidad de casos. La Oficina escribe los miles con punto y, en algunas tablas, solo la proporción."""
    return round(float(texto) * int(total)) if unidad == EN_PARTES else int(texto.replace(".", ""))


def series(abrir):
    """Una fila por categoría, período y gráfico, con los nombres claros. Las filas de totales no están."""
    nombres = {(f.grafico, f.como_viene): f.nombre for f in _leer(abrir, f"{META}/nombres.csv").itertuples()}
    filas = []
    for g in _leer(abrir, f"{META}/graficos.csv").itertuples():
        t = _leer(abrir, f"{CARPETA}/{g.informe}/{g.archivo}")
        if g.filtro:
            columna, valor = g.filtro.rsplit("=", 1)
            t = t[t[columna] == valor]
        for como_viene, valor in zip(t[g.categoria].map(_limpio), t[g.valor]):
            if como_viene not in TOTALES:
                filas.append((g.grafico, g.serie, g.periodo, nombres.get((g.grafico, como_viene), como_viene),
                              _casos(valor, g.unidad, g.total)))
    t = pd.DataFrame(filas, columns=["grafico", "serie", "periodo", "nombre", "casos"])
    return t.groupby(["grafico", "serie", "periodo", "nombre"], as_index=False, sort=False)["casos"].sum()


def indice(abrir):
    """Los gráficos de todos los informes. `ruta` está vacía en los que el tablero manda solo como dibujo."""
    partes = []
    for i in _leer(abrir, f"{CARPETA}/informes.csv").itertuples():
        t = _leer(abrir, f"{CARPETA}/{i.informe}/_indice.csv")
        t = t[t["hoja"] != ""]
        partes.append(pd.DataFrame({
            "Informe": i.titulo, "Pantalla": t["pantalla"], "Gráfico": t["hoja"],
            "Filas": pd.to_numeric(t["filas"]).astype("Int64"), "Tablero": i.url,
            "ruta": [f"{CARPETA}/{i.informe}/{a}" if a else "" for a in t["archivo"]]}))
    return pd.concat(partes, ignore_index=True)


def tabla(abrir, ruta):
    """Una tabla como la carga la Oficina."""
    return _leer(abrir, ruta)
