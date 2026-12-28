"""test_fechas_carga_sjconsulta.py — H266 (M84). La corrección de las fechas de carga cambia solo esas dos columnas,
y no escribe nada si el dato crudo no explica lo publicado. Carpetas chicas en un temporal; no toca el repo.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_fechas_carga_sjconsulta.py
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analisis"))
import fechas_carga_sjconsulta as fc  # noqa: E402


def _reg(ident, carga, modif, pdf=""):
    return {"crudo": {"documentoSumario": {"pdf": pdf},
                      "analisisDocumental": {"id": ident, "fechaCreacion": carga, "fechaModificacion": modif,
                                             "usuarioCreacion": "XX99"}}}


def _tabla(ruta, modif="1976-05-29"):
    ruta.write_text("id_analisis_sj,autos,analisis_fecha_carga,analisis_fecha_modificacion\n"
                    f'7,"A, B c/ C",{fc.regla_vieja(201206022148)},{modif}\n8,sin analisis,,\n', encoding="utf-8", newline="")
    return ruta


@pytest.fixture
def crudas(tmp_path, capsys):
    for carpeta, nombre, regs in (
            ("sjconsulta_v04", "sj_200602", [_reg(7, 201206022148, 202304271232, "A" * 5000)] * 2),
            ("sjconsulta_historico", "sj_199501", [_reg(9, 201206030133, 20210625)]),
            ("sjconsulta_historico", "sj_186301", [_reg(10, 1, 1)])):
        d = tmp_path / "diag" / carpeta; d.mkdir(parents=True, exist_ok=True)
        (d / f"{nombre}_crudo.json").write_text(json.dumps(regs), encoding="utf-8")
    return fc.extraer(tmp_path / "diag", tmp_path / "sal")


def test_extraer_solo_id_y_fechas(crudas, tmp_path):
    esperado = "id_analisis_sj,carga,modificacion\n7,201206022148,202304271232\n9,201206030133,20210625\n"
    assert crudas.read_text(encoding="utf-8") == esperado
    fc.extraer(tmp_path / "diag", tmp_path / "sal")          # retoma: da lo mismo
    assert crudas.read_text(encoding="utf-8") == esperado


def test_aplicar_cambia_solo_las_dos_columnas(crudas, tmp_path):
    t = _tabla(tmp_path / "t.csv", fc.regla_vieja(202304271232))
    fc.aplicar(crudas, [t])
    assert t.read_text(encoding="utf-8").splitlines()[1:] == ['7,"A, B c/ C",2012-06-02,2023-04-27', "8,sin analisis,,"]


def test_aplicar_no_escribe_si_el_crudo_no_explica_lo_publicado(crudas, tmp_path):
    t = _tabla(tmp_path / "t.csv", "1976-01-01"); antes = t.read_bytes()
    with pytest.raises(SystemExit):
        fc.aplicar(crudas, [t])
    assert t.read_bytes() == antes
