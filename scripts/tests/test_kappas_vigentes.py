"""test_kappas_vigentes.py — H274. Un κ publicado deja de valer cuando cambian los datos que usó, y solo entonces.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_kappas_vigentes.py
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validacion"))
import kappas_vigentes as kv  # noqa: E402


@pytest.fixture
def repo(tmp_path, monkeypatch):
    (tmp_path / "output/parser").mkdir(parents=True)
    (tmp_path / "output/parser/_manifest.json").write_text('{"pipeline_scripts": {"parser.py": "56.0"}}', encoding="utf-8")
    datos = tmp_path / "d.csv"
    datos.write_text("caso_id_canonico,posiciones,otra\n1_p1,a,x\n1_p2,b,y\n", encoding="utf-8")
    monkeypatch.setattr(kv, "KAPPAS", {"k.csv": ([("d.csv", ["posiciones"])], "k.py")})
    monkeypatch.setattr(kv, "leer", lambda ruta=tmp_path / "h.csv", _l=kv.leer: _l(ruta))
    monkeypatch.setattr(kv, "huella", lambda c, raiz=tmp_path, _h=kv.huella: _h(c, raiz))
    return tmp_path, datos


def test_sin_huella_y_recien_calculado(repo, capsys):
    raiz, _ = repo
    assert kv.main() == 1 and "no tiene huella" in capsys.readouterr().out
    kv.anotar("k.csv", raiz, raiz / "h.csv")
    assert kv.main() == 0


def test_cambia_una_columna_que_usa(repo, capsys):
    raiz, datos = repo
    kv.anotar("k.csv", raiz, raiz / "h.csv")
    datos.write_text("caso_id_canonico,posiciones,otra\n1_p1,a,x\n1_p2,c,y\n", encoding="utf-8")
    assert kv.main() == 1
    assert "es del parser v56.0" in capsys.readouterr().out


def test_otra_columna_o_el_orden_no_importan(repo):
    raiz, datos = repo
    kv.anotar("k.csv", raiz, raiz / "h.csv")
    datos.write_text("caso_id_canonico,posiciones,otra\n1_p2,b,CAMBIO\n1_p1,a,x\n", encoding="utf-8")
    assert kv.main() == 0
