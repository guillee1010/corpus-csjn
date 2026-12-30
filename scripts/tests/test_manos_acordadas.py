#!/usr/bin/env python3
"""test_manos_acordadas.py — H300

csjn_acordadas_manos.csv, que se hizo leyendo los PDF, contra la tabla de acordadas y contra lo que dice el LEEME.
Están todas las manuscritas de 1940 a 1965 y ninguna más, con el mismo número y la misma fecha, las manos van de la
que más escribió a la que menos y la tabla del LEEME sale de estos datos. Sin red.

    python -m pytest scripts/tests/test_manos_acordadas.py
"""
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
import tabla_acordadas_csjn as ta  # noqa: E402

MANOS = ta.leer_csv(ta.SALIDA / "csjn_acordadas_manos.csv")
LEEME = (ta.SALIDA / "LEEME.md").read_text(encoding="utf-8")


def test_son_las_manuscritas_de_1940_a_1965():
    esperadas = {(x["id"], x["anio"], x["numero"], x["fecha"]) for x in ta.leer_csv(ta.SALIDA / "csjn_acordadas.csv")
                 if x["tiene_md"] == "0" and x["anio"] >= "1940"}
    assert {(x["id"], x["anio"], x["numero"], x["fecha"]) for x in MANOS} == esperadas
    assert len(MANOS) == len(esperadas)
    assert {x["dudosa"] for x in MANOS} == {"0", "1"}


def test_las_manos_van_de_mayor_a_menor():
    c = Counter(int(x["mano"]) for x in MANOS)
    assert sorted(c) == list(range(1, len(c) + 1))
    assert [c[m] for m in sorted(c)] == sorted(c.values(), reverse=True)


def test_la_tabla_del_leeme():
    fechas, cuantas = defaultdict(list), Counter(int(x["mano"]) for x in MANOS)
    for x in MANOS:
        if x["dudosa"] == "0": fechas[int(x["mano"])].append(date.fromisoformat(x["fecha"]))
    esperada = []
    for m in sorted(cuantas):
        if cuantas[m] < 10: continue
        f = sorted(fechas[m]); silencio = max((b - a).days for a, b in zip(f, f[1:])) / 365.25
        esperada.append(f"| {m} | {f[0]:%m/%Y} | {f[-1]:%m/%Y} | {cuantas[m]} | {silencio:.1f} |".replace(".", ","))
    assert re.findall(r"^\| \d+ \| \d\d/\d{4} \|.*$", LEEME, re.M) == esperada
    grandes = [n for n in cuantas.values() if n >= 10]
    for frase in (f"Las {len(MANOS)} acordadas", f"Hay {len(cuantas)} manos", f"Las {len(grandes)} de la tabla",
                  f"suman {sum(grandes)}.", f"Las otras {len(cuantas) - len(grandes)} suman {len(MANOS) - sum(grandes)}",
                  f"las {sum(x['dudosa'] == '1' for x in MANOS)} dudosas"):
        assert frase in LEEME, frase
