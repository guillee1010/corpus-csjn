#!/usr/bin/env python3
"""
test_originarias_demanda.py — H312 (B221, D44 y D45)

Qué hizo la Corte con la demanda, `leer_demanda` de clasificador_disposicion.py, y cómo queda publicado:

  1. lee si se hizo lugar a la demanda o se la rechazó, también con la palabra cortada por el tomo;
  2. hacer lugar en parte, o contra un demandado y no contra otro, es hacer lugar;
  3. lo que se decide sobre una excepción o sobre una ejecución no dice nada de la demanda ni es fondo;
  4. toda originaria que decide el fondo dice si se hizo lugar o se rechazó, y si ganó el actor;
  5. ningún fallo de fondo lleva una disposición que diga que no lo es, y el recurso inadmisible no llega a la demanda.

Uso, desde la raíz del repo:
  python -m pytest scripts/tests/test_originarias_demanda.py -q
"""
import csv
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from clasificador_disposicion import DEMANDA, disposicion, es_de_fondo, leer_demanda  # noqa: E402

HACE, RECHAZA = DEMANDA


@pytest.mark.parametrize("texto, leido, fondo", [
    ("Por ello, se decide: Hacer lugar a la demanda seguida por A contra la Provincia de Salta.", HACE, True),
    ("Por ello, se decide: Hacer lugar parcialmente a la demanda.", HACE, True),
    ("Por ello, se decide: Hacer lugar a la de\u00ad manda.", HACE, True),
    ("Por ello, se resuelve: I. Rechazar la demanda contra X. II. Hacer lugar a la demanda contra Y.", HACE, True),
    ("Por ello, se decide: Declarar la inconstitucionalidad del artículo 62 de la ley 2453.", HACE, True),
    ("Por ello, se resuelve: Condenar al Estado Nacional a ejecutar el plan.", HACE, True),
    ("Por ello, se resuelve: Rechazar la acción de amparo. Con costas.", RECHAZA, True),
    ("Por ello, se resuelve: No hacer lugar a la demanda.", RECHAZA, True),
    ("Por ello, se decide: Rechazar la demanda y hacer lugar a la reconvención y, en consecuencia, "
     "declarar la inconstitucionalidad de la cláusula novena.", RECHAZA, True),                     # 337_p712
    ("Por ello, se rechaza in limine la demanda.", RECHAZA, False),                                 # 337_p1540
    ("Por ello, se resuelve: Rechazar la excepción de falta de acción.", "", False),
    ("Por ello, se resuelve: Rechazar las excepciones y mandar llevar adelante la ejecución.", "", False),
])
def test_lee_la_demanda(texto, leido, fondo):
    assert leer_demanda(texto) == leido
    assert es_de_fondo("", texto) is fondo


def test_la_excepcion_sigue_siendo_de_tramite():
    assert disposicion("Por ello, se resuelve: Rechazar la excepción de falta de acción.")[0] == "no_revision_procesal"


def leer(nombre):
    with open(RAIZ / "output" / "parser" / nombre, encoding="utf-8", newline="") as f:
        return {fila["caso_id_canonico"]: fila for fila in csv.DictReader(f)}


@pytest.fixture(scope="module")
def filas():
    casos, recursos = leer("csjn_casos.csv"), leer("csjn_casos_recursos.csv")
    return [(caso, casos[caso]["is_originaria"] == "1", fila) for caso, fila in recursos.items()]


def test_la_originaria_de_fondo_dice_quien_gano(filas):
    gana = {HACE: "actor_gana", RECHAZA: "actor_pierde"}
    mal = [caso for caso, originaria, f in filas if originaria and f["parte_ganadora"] !=
           (gana.get(f["disposicion"]) if f["es_revision_fondo"] == "si" else "no_aplica")]
    assert mal == []


def test_el_actor_gana_solo_en_las_originarias(filas):
    assert [caso for caso, originaria, f in filas if not originaria and f["parte_ganadora"].startswith("actor")] == []


def test_sin_contradicciones(filas):
    no_es_fondo = {"no_fondo", "no_revision_procesal", "no_revision_competencia"}
    assert [caso for caso, _, f in filas if f["es_revision_fondo"] == "si" and f["disposicion"] in no_es_fondo] == []
    assert [caso for caso, _, f in filas if f["admisibilidad"] == "inadmite" and f["disposicion"] in DEMANDA] == []
