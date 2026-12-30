"""test_explorador.py — H300. El explorador corre con los datos del repo, en cada una de sus pestañas de arriba.

Necesita streamlit (scripts/consulta/requirements.txt); si no está instalado, se saltea.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_explorador.py
"""
from pathlib import Path

import pytest

testing = pytest.importorskip("streamlit.testing.v1")
RAIZ = Path(__file__).resolve().parents[2]


@pytest.fixture
def app(monkeypatch):
    monkeypatch.chdir(RAIZ)   # el explorador lee la carpeta desde donde se lo corre
    return testing.AppTest.from_file(str(RAIZ / "scripts" / "explorador" / "exploradorv8.py"), default_timeout=300)


def correr(app, pestania=None):
    if pestania:
        app.session_state["ver"] = pestania
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    return app


def test_los_fallos_corren(app):
    correr(app)
    assert [t.label for t in app.tabs][0] == "Fallos"
    assert len(app.dataframe)
    assert app.sidebar.checkbox(key="f_solo_fallos").value


@pytest.mark.parametrize("pestania", ["Históricos", "Acordadas", "Resoluciones"])
def test_cada_pestania_externa_corre_sola(app, pestania):
    for clave in ("historicos_ver", "acordadas_ver", "resoluciones_ver"):
        app.session_state[clave] = "Buscar"
    correr(app, pestania)
    assert len(app.dataframe) == 1
    assert len(app.dataframe[0].value) == 1000
    assert not app.sidebar.checkbox


@pytest.mark.parametrize("pestania", ["Acordadas", "Resoluciones"])
def test_por_anio_y_tema_corre(app, pestania):
    app.session_state[f"{pestania.lower()}_ver"] = "Por año y tema"
    correr(app, pestania)
    assert "Total" in app.dataframe[0].value


def test_las_estadisticas_corren(app):
    correr(app, "Estadísticas")
    assert len(app.dataframe)


def test_el_recorte_de_los_fallos_se_conserva(app):
    correr(app)
    app.sidebar.checkbox(key="f_solo_fallos").uncheck().run()
    correr(app, "Acordadas")
    correr(app, "Fallos")
    assert app.sidebar.checkbox(key="f_solo_fallos").value is False


def test_el_link_a_un_caso_lo_abre(app):
    app.query_params["caso"] = "343_p536"
    correr(app)
    assert app.session_state["selected_idx"] is not None
