"""test_votos_historicos.py — H302. Los votos de los históricos, desde el texto de la Secretaría hasta el gráfico.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_votos_historicos.py
"""
import csv
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ / "scripts" / "analisis"), str(RAIZ / "scripts" / "consulta")]
import analisis as an  # noqa: E402
import externos as ex  # noqa: E402
import votos_historicos_sjconsulta as vh  # noqa: E402

JUECES = vh.cargar_jueces()


def campos(mayoria="", voto="", disidencia="", abstencion=""):
    return dict(mayoria=mayoria, voto=voto, disidencia=disidencia, abstencion=abstencion)


def test_lee_una_lista_con_el_apellido_cortado():
    c = campos("Mayoría: Nazareno, Moliné  O'Connor,  Belluscio,  Petracchi, Boss-  sert, Vázquez.", "Votos:",
               "", "Fayt, Boggiano, López.")
    pos, conjueces, motivos = vh.posiciones(c, JUECES)
    assert (conjueces, motivos, vh.patron(pos)) == (0, [], "unanime")
    assert {j for j, p in pos.items() if p == "mayoria"} == {
        "Nazareno", "Moliné O'Connor", "Belluscio", "Petracchi", "Bossert", "Vázquez"}
    assert {j for j, p in pos.items() if p == "no firma"} == {"Fayt", "Boggiano", "López"}


def test_voto_concurrente_y_disidencia():
    pos, _, _ = vh.posiciones(campos("Petracchi, Boggiano, Bossert", "Nazareno, Fayt", "Moliné O'Connor"), JUECES)
    assert pos["Fayt"] == "según su voto" and pos["Moliné O'Connor"] == "en disidencia"
    assert vh.patron(pos) == "mixed"


def test_un_rotulo_en_otro_campo_va_a_donde_dice():
    c = campos("Fayt, Belluscio.", "", "Disidenicia: Barra. Abstenicón: Levene, Petracchi.")
    pos, _, motivos = vh.posiciones(c, JUECES)
    assert pos == {"Fayt": "mayoria", "Belluscio": "mayoria", "Barra": "en disidencia",
                   "Levene": "no firma", "Petracchi": "no firma"}
    assert motivos == ["rótulo dentro de otro campo"]


def test_barral_es_conjuez_y_no_barra():
    pos, conjueces, _ = vh.posiciones(campos("Fayt, Barral, Pérez Petit."), JUECES)
    assert conjueces == 2
    assert list(pos) == ["Fayt", "Barral (conjuez)", "Pérez Petit (conjuez)"]


def test_un_fallo_cargado_con_dos_expedientes_es_uno():
    s = dict(tomo="313", pagina="1100", fecha="30/10/1990", autos="Giorgi, Cora", expediente="S. 1", **campos("Fayt"))
    otro = {**s, "autos": "Kolker, Leonor", "id_expediente_sj": 3, "id_sumario": 3}
    filas = vh.armar([{**s, "id_expediente_sj": 1, "id_sumario": 1}, {**s, "id_expediente_sj": 2, "id_sumario": 2}, otro],
                     JUECES)
    assert [(f["autos"], f["n_sumarios"]) for f in filas] == [("Giorgi, Cora", 2), ("Kolker, Leonor", 1)]
    assert filas[0]["fecha"] == "1990-10-30"


@pytest.fixture(scope="module")
def publicada():
    with open(RAIZ / ex.VOTOS_HISTORICOS, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_la_tabla_publicada_sale_de_sus_propias_columnas(publicada):
    """posiciones y patron se vuelven a calcular desde el texto de la Secretaría, que está en la misma fila."""
    for f in publicada:
        pos, conjueces, _ = vh.posiciones({c: f[f"{c}_sj"] for c in vh.ESTADOS}, JUECES)
        assert json.loads(f["posiciones"]) == pos, f"{f['tomo']}:{f['pagina']}"
        assert (f["patron"], int(f["n_conjueces"])) == (vh.patron(pos), conjueces)


def test_las_cuatro_clases_suman_todos_los_fallos(publicada):
    casos, firmas = ex.leer_votos(RAIZ / ex.VOTOS_HISTORICOS)
    assert len(casos) == len(publicada) == firmas["caso_id_canonico"].nunique()
    t = an.division_anual(casos)
    assert (t[[f"{c} (n)" for c in an.DIVISION.values()]].sum(axis=1) == t["Fallos"]).all()
