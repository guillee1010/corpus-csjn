"""test_tabla_temas_acordadas.py — H304. El tema de cada acordada, desde los patrones hasta la tabla del gráfico.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_tabla_temas_acordadas.py
"""
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ / "scripts" / "analisis"), str(RAIZ / "scripts" / "consulta")]
import tabla_temas_acordadas as tt  # noqa: E402

ACORDADAS = tt.leer_csv(tt.ACORDADAS)
FILAS = tt.leer_csv(tt.TEMAS)


def test_cada_ejemplo_cae_en_su_tema():
    patrones = tt.leer_patrones()
    for f in tt.leer_csv(tt.PATRONES):
        assert tt.tema(f["ejemplo"], patrones) == f["tema"], f["ejemplo"]


def test_lo_que_no_coincide_va_a_otros():
    patrones = tt.leer_patrones()
    assert tt.tema("Aclara alcance Acordada 08-03-54 -", patrones) == tt.OTROS
    assert tt.tema("Postergar hasta el 1° día hábil de Mayo la implementación de la Acordada 3/2015", patrones) == tt.OTROS


def test_la_tabla_publicada_es_la_que_arma_el_script():
    assert FILAS == tt.armar(ACORDADAS, tt.leer_patrones())


def test_una_fila_por_acordada():
    assert [f["id"] for f in FILAS] == [f["id"] for f in ACORDADAS if f["parte"] == "acordada"]
    assert len(FILAS) == 4676


def test_si_el_resumen_es_de_otra_se_usa_la_observacion():
    temas = {(f["anio"], f["numero"]): f["tema"] for f in FILAS}
    assert temas["1965", "23"] == "Conjueces y subrogancias"
    assert temas["1967", "15"] == "Honores y adhesiones"


def test_la_medida_es_la_que_dice_el_readme():
    bien, total, _ = tt.medir(tt.leer_csv(tt.MUESTRA), FILAS)
    assert f"{bien} de {total}" in (tt.MUESTRA.parent / "README.md").read_text(encoding="utf-8")


def test_el_cuadro_no_pierde_ninguna():
    pytest.importorskip("pandas")
    import externos as ex
    import vista_temas as vt
    filas = ex.anios_y_temas("acordadas", None, lambda ruta: RAIZ / ruta)
    t = vt.cuadro(filas)
    assert t["Total"].sum() == vt.barras_por_tema(t).sum() == 4676
    assert t.columns[-1] == tt.OTROS and len(t) == 164   # de 1863 a 2026, también los años sin ninguna


def test_los_temas_chicos_van_juntos_y_los_numeros_que_faltan_no_se_suman():
    pd = pytest.importorskip("pandas")
    import vista_temas as vt
    filas = pd.DataFrame({"Año": [2004] * 12, "Tema": ["Personal"] + [f"t{i}" for i in range(11)]})
    t = vt.cuadro(filas, {2004: 2045})
    assert t["Total"].tolist() == [12] and t[vt.FALTAN].tolist() == [2045]
    n = vt.barras_por_tema(t)
    assert n.sum() == 12 and n.index[-1] == "Los otros 3 temas"
