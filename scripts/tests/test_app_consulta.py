"""test_app_consulta.py — H268. La app de consulta corre entera con los datos del repo.

La app publicada lee la rama main en vivo, así que un cambio de columna en un CSV la rompe sin aviso. Este test la
corre sin navegador, con los archivos de este clon (CORPUS_CSJN_LOCAL), y falla si alguna pestaña da error.
Necesita streamlit (scripts/consulta/requirements.txt); si no está instalado, se saltea.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_app_consulta.py
"""
from pathlib import Path

import pytest

testing = pytest.importorskip("streamlit.testing.v1")
RAIZ = Path(__file__).resolve().parents[2]


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setenv("CORPUS_CSJN_LOCAL", str(RAIZ))
    return testing.AppTest.from_file(str(RAIZ / "scripts" / "consulta" / "app.py"), default_timeout=180)


def test_todas_las_pestanias_corren(app):
    app.run()
    assert not app.exception, [e.value for e in app.exception]
    assert len(app.tabs) == 7
    for t in app.tabs:
        assert len(t.dataframe), f"la pestaña {t.label} no muestra ninguna tabla"


def test_un_recorte_tambien_corre(app):
    app.run()
    app.sidebar.selectbox[0].select("2016")
    app.sidebar.radio[1].set_value("Solo mérito").run()
    assert not app.exception, [e.value for e in app.exception]
