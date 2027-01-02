#!/usr/bin/env python3
"""
test_parte_resolutiva_larga.py — H313 (B105)

`_barrer` acepta una fórmula si encuentra una firma en los 40 renglones siguientes. Cuando la parte resolutiva es más
larga, ninguna la tiene:

  1. se queda con la última que decide, no con la primera, que puede ser un "En consecuencia" de los considerandos;
  2. si ninguna decide, sigue valiendo la primera;
  3. con la firma cerca no cambia nada, gana la primera que decide;
  4. los cinco fallos que se corrigieron empiezan en la fórmula que decide.

Uso, desde la raíz del repo:
  python -m pytest scripts/tests/test_parte_resolutiva_larga.py -q
"""
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from parser import _barrer, _cand_estructural  # noqa: E402

FIRMA = "Ricardo Luis Lorenzetti — Elena I. Highton de Nolasco."
ARGUMENTO = "En consecuencia, la disposición examinada no respeta la Constitución."
DECIDE = "Por ello, se resuelve: 1. Revocar la sentencia apelada."
CORREGIDOS = {"329_p4789": "Por ello, y oído el señor Procurador Fiscal subrogante, se resuelve:",
              "331_p1622": "Por ello se resuelve:",
              "338_p1216": "Por ello, oída la señora Procuradora General de la Nación, se resuelve:",
              "343_p1457": "Por ello, oído el señor Procurador General de la Nación interino, se resuelve:",
              "344_p3636": "Por ello, oído el señor Procurador General de la Nación interino, se declaran"}


def barrer(bloque):
    return _barrer(bloque, (0, len(bloque)), set(), excluye_dictamen=True,
                   es_candidato=_cand_estructural, permite_fallback=True)


def test_sin_firma_cerca_gana_la_ultima_que_decide():
    idx, texto = barrer([ARGUMENTO] + ["relleno"] * 5 + [DECIDE] + ["punto"] * 60 + [FIRMA])
    assert idx == 6 and texto.startswith("Por ello")


def test_si_ninguna_decide_sigue_la_primera():
    assert barrer([ARGUMENTO, "relleno", "En consecuencia, así corresponde."] + ["punto"] * 60 + [FIRMA])[0] == 0


def test_con_firma_cerca_gana_la_primera_que_decide():
    assert barrer([ARGUMENTO, DECIDE, "relleno", "Por ello, se confirma lo demás.", FIRMA])[0] == 1


def test_los_cinco_corregidos():
    csv.field_size_limit(2**31 - 1)
    with open(RAIZ / "output" / "parser" / "csjn_casos_textos.csv", encoding="utf-8", newline="") as f:
        textos = {r["caso_id_canonico"]: " ".join(r["por_ello_text"].split())
                  for r in csv.DictReader(f) if r["caso_id_canonico"] in CORREGIDOS}
    for caso, comienzo in CORREGIDOS.items():
        assert textos[caso].startswith(comienzo), (caso, textos[caso][:90])
