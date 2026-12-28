#!/usr/bin/env python3
"""
test_comunes.py — H273

Las tres funciones de scripts/pipeline/comunes.py, que usan varios scripts del repo.

unir_cortes
  1. une el corte con guion y con guion blando seguido de espacio y minúscula, también con acento;
  2. no pega un guion sin espacio ("decreto-ley 1285/58", "art. 14-bis", "co-demandada");
  3. no pega lo que sigue en mayúscula o en cifra ("II- La", "ex- Banco", "debe- 13 DE JUSTICIA");
  4. borra el guion blando suelto y no toca la raya ni la semirraya;
  5. aplicada dos veces da lo mismo que una.

kappa
  6. coincide con un cálculo a mano (dos categorías, n = 10);
  7. acepta una lista de pares, un Counter o un dict, y da lo mismo;
  8. se lee por nombre y el orden es (kappa, acuerdo, n);
  9. sin casos, todo vacío;
 10. una sola categoría en las dos codificaciones: el κ no está definido (None) y el acuerdo es 1;
 11. acuerdo perfecto con dos categorías da 1; desacuerdo total, menos que 0.

wilson
 12. coincide con un valor conocido (k = 8, n = 10);
 13. con n = 0 da (nan, nan);
 14. los extremos quedan entre 0 y 1 con k = 0 y con k = n.

Uso, desde la raíz del repo:
  python -m pytest scripts/tests/test_comunes.py -q
"""
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from comunes import kappa, unir_cortes, wilson  # noqa: E402


# ── unir_cortes ──────────────────────────────────────────────────────────────
def test_une_el_corte():
    assert unir_cortes("la cámara confir- mó la sentencia") == "la cámara confirmó la sentencia"
    assert unir_cortes("al de\u00ad sestimar el recurso") == "al desestimar el recurso"
    assert unir_cortes("el Procura-\ndor Fiscal") == "el Procurador Fiscal"
    assert unir_cortes("la ca- ñería y la ac- ción") == "la cañería y la acción"


def test_no_pega_el_guion_sin_espacio():
    for t in ("del decreto-ley 1285/58", "los decretos-leyes 7290/67", "el art. 14-bis", "la co-demandada"):
        assert unir_cortes(t) == t


def test_no_pega_mayuscula_ni_cifra():
    for t in ("II- La sentencia", "con el ex- Banco de la Provincia", "los debe- 13 DE JUSTICIA DE LA NACIÓN"):
        assert unir_cortes(t) == t


def test_blando_suelto_y_rayas():
    assert unir_cortes("re\u00adcurso") == "recurso"
    assert unir_cortes("la ley –en lo que aquí interesa– dice") == "la ley –en lo que aquí interesa– dice"
    assert unir_cortes("I \u2013 Antecedentes") == "I \u2013 Antecedentes"


def test_idempotente():
    t = "confir- mó, de\u00ad sestimó y el decreto-ley 1285/58 dice II- La"
    assert unir_cortes(unir_cortes(t)) == unir_cortes(t)


# ── kappa ────────────────────────────────────────────────────────────────────
PARES = [("si", "si")] * 4 + [("no", "no")] * 4 + [("si", "no")] + [("no", "si")]


def test_kappa_a_mano():
    # acuerdo 8/10; azar 0,5 × 0,5 + 0,5 × 0,5 = 0,5; κ = (0,8 − 0,5) / 0,5 = 0,6
    r = kappa(PARES)
    assert math.isclose(r.kappa, 0.6) and math.isclose(r.acuerdo, 0.8) and r.n == 10


def test_kappa_entradas():
    a, b, c = kappa(PARES), kappa(Counter(PARES)), kappa(dict(Counter(PARES)))
    assert a == b == c
    assert kappa(iter(PARES)) == a


def test_kappa_por_nombre():
    r = kappa(PARES)
    assert r._fields == ("kappa", "acuerdo", "n")
    k, acuerdo, n = r
    assert (k, acuerdo, n) == (r.kappa, r.acuerdo, r.n)


def test_kappa_vacio():
    assert tuple(kappa([])) == (None, None, 0)
    assert tuple(kappa(Counter())) == (None, None, 0)


def test_kappa_una_sola_categoria():
    r = kappa([("si", "si")] * 7)
    assert r.kappa is None and r.acuerdo == 1 and r.n == 7


def test_kappa_extremos():
    assert kappa([("a", "a"), ("b", "b")] * 5).kappa == 1
    assert kappa([("a", "b"), ("b", "a")] * 5).kappa < 0


# ── wilson ───────────────────────────────────────────────────────────────────
def test_wilson_valor_conocido():
    inf, sup = wilson(8, 10)
    # a mano: centro (0,8 + 0,19208) / 1,38416 = 0,71674; medio 1,96 × √0,025604 / 1,38416 = 0,22658
    assert math.isclose(inf, 0.490157, abs_tol=1e-6) and math.isclose(sup, 0.943319, abs_tol=1e-6)


def test_wilson_sin_casos():
    assert all(math.isnan(x) for x in wilson(0, 0))


def test_wilson_entre_cero_y_uno():
    for n in range(1, 400):
        for k in (0, n):
            inf, sup = wilson(k, n)
            assert 0 <= inf <= sup <= 1


# ── repartir ─────────────────────────────────────────────────────────────────
def _dobles(trozo):
    return [2 * x for x in trozo]


def test_repartir_conserva_el_orden():
    from comunes import repartir
    items = list(range(103))
    en_fila = [x for t in repartir(_dobles, items, procesos=1) for x in t]
    en_paralelo = [x for t in repartir(_dobles, items, procesos=2) for x in t]
    assert en_fila == en_paralelo == [2 * x for x in items]


def test_repartir_un_proceso_no_abre_procesos():
    from comunes import repartir
    assert repartir(len, [1, 2, 3], procesos=1) == [3]
    assert repartir(len, [], procesos=4) == [0]


def _sale(trozo):
    import sys
    sys.exit("[FATAL] prueba")


def test_repartir_sys_exit_no_cuelga():
    import pytest
    from comunes import repartir
    with pytest.raises(RuntimeError, match="FATAL"):
        repartir(_sale, list(range(10)), procesos=2)
