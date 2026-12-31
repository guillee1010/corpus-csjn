"""test_derivar_arbitrariedad.py — H308 (M90). La regla de la arbitrariedad, con frases de fallos del corpus.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_derivar_arbitrariedad.py
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import derivar_arbitrariedad as A  # noqa: E402

REX = {"via_recurso": "recurso_extraordinario", "disposicion": "deja_sin_efecto"}


def valor(considerando, recursos=REX, uso="", dictamen="", voces=()):
    return A.regla(recursos, uso, considerando, dictamen, list(voces))


@pytest.mark.parametrize("texto, senal", [
    ("8°) Que corresponde descalificar el decisorio apelado.", "descalifica"),                                   # 347_p785
    ("Que la sentencia debe ser dejada sin efecto con arreglo a la doctrina de la arbitrariedad.", "doctrina"),   # 329_p4755
    ("Que la decisión apelada no constituye una derivación razonada del derecho vigente.", "derivacion"),         # 344_p1481
    ("Que las garantías constitucionales que se invocan como vulneradas guardan relación con lo resuelto.", "garantias"),
    ("3°) Que aun cuando los agravios remiten a cuestiones de hecho y prueba, ajenas a la instancia, ello no resulta "
     "óbice para su consideración cuando lo decidido prescinde de la norma aplicable.", "excepcion"),              # 347_p943
])
def test_cada_formula(texto, senal):
    assert valor(texto)[0] == "1" and senal in valor(texto)[2].split("|")


@pytest.mark.parametrize("texto", [
    "2°) Que la recurrente atribuye arbitrariedad a la sentencia porque omitió valorar la prueba.",                 # 347_p1001
    "Que el recurso fue concedido por la cuestión federal y denegado en cuanto a la arbitrariedad de la sentencia.",   # 348_p389
    "Que los agravios sobre la arbitrariedad de la sentencia son inescindibles de los temas federales.",             # 348_p1045
])
def test_nombrarla_no_alcanza(texto):
    assert valor(texto) == ("0", "", "", "")


def test_la_via_y_el_dispositivo_son_condiciones():
    t = "Que corresponde descalificar el fallo."
    assert valor(t)[0] == "1"
    assert valor(t, {**REX, "disposicion": "confirma"})[0] == "0"
    assert valor(t, {**REX, "via_recurso": "recurso_ordinario"})[0] == "0"


def test_el_dictamen_cuenta_solo_si_la_corte_remite():
    d = "Opino que la sentencia no es derivación razonada del derecho vigente."
    assert valor("Que se remite al dictamen.", uso="remite", dictamen=d)[:3] == ("1", "dictamen", "derivacion")
    assert valor("Que esta Corte no comparte el dictamen.", uso="oido", dictamen=d)[0] == "0"


def test_las_voces():
    arb = ("RECURSO EXTRAORDINARIO", "Requisitos propios. Cuestiones no federales. Sentencias arbitrarias. Procedencia del recurso.")
    impr = ("RECURSO EXTRAORDINARIO", "Requisitos propios. Cuestiones no federales. Sentencias arbitrarias. Improcedencia del recurso.")
    fed = ("RECURSO EXTRAORDINARIO", "Requisitos propios. Cuestión federal. Cuestiones federales simples. Interpretación de las leyes federales.")
    assert valor("Que así se resuelve.", voces=[arb]) == ("1", "sumario", "voz", "")
    assert valor("Que así se resuelve.", voces=[impr])[0] == "0"
    assert valor("Que corresponde descalificar el fallo.", voces=[fed])[0] == "0"
    assert valor("Que corresponde descalificar el fallo.", voces=[fed, arb])[2] == "descalifica|voz"


def test_la_frase_sale_del_original():
    f = valor("1°) Que el actor demandó. 2°) Que CORRESPONDE descalificar el fallo por dogmático. Así se decide.")[3]
    assert f.startswith("2°) Que CORRESPONDE descalificar el fallo") and "Así" not in f


def test_plano_no_cambia_el_largo():
    t = "Óbice — ÑANDÚ İ “dogmática” §"
    assert len(A.plano(t)) == len(t)
