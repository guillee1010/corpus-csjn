"""test_app_consulta.py — H268, ampliado en H300. La app de consulta corre entera con los datos del repo.

La app publicada lee la rama main en vivo, así que un cambio de columna en un CSV la rompe sin aviso. Este test la
corre sin navegador, con los archivos de este clon (CORPUS_CSJN_LOCAL), y falla si alguna pestaña da error.
Necesita streamlit (scripts/consulta/requirements.txt); si no está instalado, se saltea.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_app_consulta.py
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

testing = pytest.importorskip("streamlit.testing.v1")
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "consulta"))
EXTERNAS = {"Históricos": 85903, "Acordadas": 4694, "Resoluciones": 102722}
ARRIBA = ["Votos", "Filtrar y descargar", *EXTERNAS, "Estadísticas"]


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setenv("CORPUS_CSJN_LOCAL", str(RAIZ))
    return testing.AppTest.from_file(str(RAIZ / "scripts" / "consulta" / "app.py"), default_timeout=180)


def abrir(app, pestania, historicos="Buscar"):
    app.session_state["historicos_ver"] = historicos
    for clave in ("acordadas_ver", "resoluciones_ver"):
        if clave not in app.session_state:
            app.session_state[clave] = "Buscar"
    app.query_params["ver"] = pestania
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    return app


def test_todas_las_pestanias_de_votos_corren(app):
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    de_votos = [t for t in app.tabs if t.label not in ARRIBA]
    assert len(de_votos) == 8
    for t in de_votos:
        assert len(t.dataframe), f"la pestaña {t.label} no muestra ninguna tabla"


def test_un_recorte_tambien_corre(app):
    app.run()
    app.sidebar.selectbox[0].select("2016")
    app.sidebar.radio[1].set_value("Solo mérito").run()
    assert not app.exception, [e.value for e in app.exception]


@pytest.mark.parametrize("pestania", list(EXTERNAS))
def test_cada_pestania_externa_corre_sola(app, pestania):
    """Muestra una sola tabla, sin los filtros de los fallos, y no manda más de mil filas."""
    abrir(app, pestania)
    assert len(app.dataframe) == 1
    assert len(app.dataframe[0].value) == 1000
    assert not app.sidebar.selectbox
    assert [t.label for t in app.tabs if t.label in ARRIBA] == ARRIBA
    assert not any(t.label == "Resumen" for t in app.tabs)   # Votos no se ejecuta


@pytest.mark.parametrize("cual", ["Por juez y año", "Unanimidad y disidencias"])
def test_los_votos_de_los_historicos_corren(app, cual):
    abrir(app, "Históricos", cual)
    assert app.slider(key="votos_h_anios").value == (1990, 2026)
    if cual == "Por juez y año":
        elegidos = app.multiselect(key="votos_h_jueces_1990_2026").value
        assert len(elegidos) == 10 and {"Rosatti", "Rosenkrantz", "Lorenzetti"} < set(elegidos)
    app.slider(key="votos_h_anios").set_range(1995, 2020).run()
    assert not app.exception, [e.value for e in app.exception]
    assert app.dataframe[0].value["Año"].min() == "1995"
    assert app.dataframe[0].value["Año"].max() == "2020"
    app.slider(key="votos_h_anios").set_range(2012, 2016).run()      # solo años incompletos
    assert not app.exception, [e.value for e in app.exception]


@pytest.mark.parametrize("pestania, total, tema", [("Acordadas", 4676, "Feria y días inhábiles"),
                                                   ("Resoluciones", 102722, "Personal")])
def test_por_anio_y_tema_corre(app, pestania, total, tema):
    clave = pestania.lower()
    app.session_state[f"{clave}_ver"] = "Por año y tema"
    abrir(app, pestania)
    assert app.dataframe[0].value["Total"].sum() == total
    app.slider(key=f"{clave}_t_anios").set_range(2004, 2004)
    app.selectbox(key=f"{clave}_t_tema").select(tema).run()
    assert not app.exception, [e.value for e in app.exception]
    assert list(app.dataframe[0].value["Año"]) == [2004]


@pytest.mark.parametrize("periodo, previsional", [("Años completos, 2024 y 2025", 14338),
                                                  ("Primeros semestres, 2025 y 2026", 9098)])
def test_las_estadisticas_corren(app, periodo, previsional):
    abrir(app, "Estadísticas")
    app.radio(key="estadisticas_periodo").set_value(periodo).run()
    assert not app.exception, [e.value for e in app.exception]
    secretarias = app.dataframe[1].value
    assert secretarias.iloc[0]["Categoría"] == "N° 2, Previsional" and previsional in secretarias.iloc[0].tolist()
    app.text_input(key="estadisticas_palabras").input("firmantes").run()
    app.selectbox(key="estadisticas_abrir").select_index(0).run()
    assert not app.exception, [e.value for e in app.exception]
    assert len(app.dataframe) == 7   # cinco gráficos, el índice y la tabla abierta


@pytest.mark.parametrize("pestania", ["Acordadas", "Resoluciones"])
def test_abren_en_el_grafico(app, pestania):
    app.query_params["ver"] = pestania
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    assert "Total" in app.dataframe[0].value
    assert [t.label for t in app.tabs if t.label in ("Buscar", "Por año y tema")] == ["Por año y tema", "Buscar"]


def test_buscar_una_resolucion(app):
    abrir(app, "Resoluciones")
    app.selectbox(key="resoluciones_desde").select(2018)
    app.selectbox(key="resoluciones_hasta").select(2018).run()
    app.text_input(key="resoluciones_Número").input("207").run()
    assert not app.exception, [e.value for e in app.exception]
    assert list(app.dataframe[0].value["Número"]) == [207]
    app.text_input(key="resoluciones_Número").input("207/18").run()
    assert not app.exception, [e.value for e in app.exception]


def test_un_recorte_sin_filas_no_da_error(app):
    abrir(app, "Históricos")
    app.text_input(key="historicos_palabras").input("zzzzzz").run()
    assert not app.exception, [e.value for e in app.exception]
    assert len(app.dataframe[0].value) == 0


def test_el_recorte_de_votos_se_conserva(app):
    app.run()
    app.sidebar.selectbox[0].select("2016").run()
    app.session_state["ver"] = "Acordadas"
    app.run()
    app.session_state["ver"] = "Votos"
    app.run()
    assert app.sidebar.selectbox[0].value == "2016"


def test_un_modulo_que_quedo_viejo_se_vuelve_a_cargar(app):
    """Como en el servidor público, con el módulo de la versión anterior en memoria y el archivo nuevo en el disco."""
    import vista_externos
    del vista_externos.QUE_ES_CADA_CLASE, vista_externos.grafico_division
    vista_externos._huella = 0
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    assert hasattr(vista_externos, "grafico_division")


def test_historicos_abre_en_el_grafico_sin_cargar_la_tabla(app):
    app.query_params["ver"] = "Históricos"
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    assert app.slider(key="votos_h_anios").value == (1990, 2026)
    assert [t.label for t in app.tabs][-6:-3] == ["Por juez y año", "Unanimidad y disidencias", "Buscar"]
    assert not [t for t in app.text_input if t.label.startswith("Palabras")]


def filtrar_(app, base="caso", **elegido):
    """Abre Filtrar y descargar en esa base y elige los valores dados."""
    app.session_state["filtrar_base"] = base
    for columna, valores in elegido.items():
        app.session_state[f"filtrar_{base}_{columna}"] = valores
    return abrir(app, "Filtrar y descargar")


def botones(app):
    return [b.proto.label for b in app.get("download_button")]


@pytest.mark.parametrize("base, elegido, esperado", [
    ("caso", {"disposicion": ["revoca"], "es_queja": ["1"]},
     lambda d: (d.disposicion == "revoca") & (d.es_queja == "1")),
    ("juez", {"juez": ["Fayt"], "posicion": ["en disidencia"]},
     lambda d: (d.juez == "Fayt") & (d.posicion == "en disidencia"))])
def test_un_filtro_da_las_filas_de_pandas(app, base, elegido, esperado):
    d = pd.read_csv(RAIZ / f"output/parser/csjn_base_por_{base}.csv", dtype=str, keep_default_na=False)
    d = d[esperado(d)]
    filtrar_(app, base, **elegido)
    assert len(d) and len(app.dataframe[0].value) == min(len(d), 1000)
    n = f"{len(d):,}".replace(",", ".")
    assert any(m.value.startswith(f"**{n} ") for m in app.markdown)
    assert botones(app) == ["Descargar este recorte (CSV)"]


@pytest.mark.parametrize("base", ["caso", "juez"])
def test_la_base_entera_no_arma_csv(app, base):
    filtrar_(app, base)
    assert not botones(app)
    assert any("no pasan de una a otra" in c.value for c in app.caption)
    assert any(f"blob/main/output/parser/csjn_base_por_{base}.csv" in m.value for m in app.markdown)


@pytest.mark.parametrize("base, primeros", [("caso", ["Año", "Integración (titulares en funciones)"]),
                                            ("juez", ["Juez", "Posición del juez", "Tipo de voto separado", "Año"])])
def test_el_orden_de_los_criterios_y_donde_van_las_notas(app, base, primeros):
    filtrar_(app, base)
    assert [m.label for m in app.sidebar.multiselect][:len(primeros)] == primeros
    assert any("blob/main/CODEBOOK.md" in m.value for m in app.sidebar.markdown)
    assert not any("Faltan 2012" in c.value for c in app.sidebar.caption)
    assert sum("Faltan 2012" in c.value for c in app.caption) == 1
    assert not any("arranca en 2006" in c.value for c in app.caption)   # eso vale solo en Votos


def test_los_valores_van_con_su_nombre_en_los_filtros_y_en_la_tabla(app):
    filtrar_(app, "caso", disposicion=["revoca"])
    m = next(m for m in app.sidebar.multiselect if m.label == "Disposición")
    assert any(o.startswith("Revoca (") and o.endswith(") · revoca") for o in m.options)
    assert set(app.dataframe[0].value["Disposición"]) == {"Revoca · revoca"}
    assert botones(app) == ["Descargar este recorte (CSV)"]


def test_votos_sigue_diciendo_donde_arranca_el_periodo(app):
    app.run()
    assert any("Por eso el período arranca en 2006." in c.value for c in app.sidebar.caption)


def test_un_filtro_sin_filas_no_da_error(app):
    filtrar_(app, "juez", juez=["Fayt"], anio=["2026"])
    assert not botones(app)


class SinFuncion:
    """Una librería del sistema que se abre pero no tiene malloc_trim."""


def no_esta(nombre):
    raise OSError(f"no existe {nombre}")


@pytest.mark.parametrize("cdll", [no_esta, lambda nombre: SinFuncion()], ids=["sin_libreria", "sin_funcion"])
def test_sin_malloc_trim_la_app_sigue_igual(app, monkeypatch, cdll):
    """Como en Windows o en Mac. Se prueba la app entera, y el contador dice que la llamada se intentó."""
    intentos = []
    monkeypatch.setattr("ctypes.CDLL", lambda nombre, *a, **k: intentos.append(nombre) or cdll(nombre))
    abrir(app, "Acordadas")
    assert intentos == ["libc.so.6"]
    assert len(app.dataframe[0].value) == 1000


def test_sin_pyarrow_tampoco_falla(monkeypatch):
    import app as consulta
    monkeypatch.setitem(sys.modules, "pyarrow", None)   # importarla da ImportError
    consulta.soltar_memoria()
