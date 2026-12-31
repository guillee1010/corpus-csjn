#!/usr/bin/env python3
"""test_cruce_anuario_acuerdos.py — H309

scripts/validacion/cruce_anuario_acuerdos.py compara los totales de los acuerdos con los de la Oficina de Estadísticas.
Comprueba:

  1. la cuenta de cada unidad (fechas, fallos y expedientes con `hijos`) y el corte del semestre, con datos sintéticos;
  2. la lectura de la Oficina: miles con punto, proporción sobre un total, y freno si la fila falta o está repetida;
  3. todas las medidas tienen fuente en los cuatro períodos;
  4. output/validacion/cruce_anuario_acuerdos.csv es lo que el script da hoy, y la tabla del CODEBOOK §9.4 lo copia bien.

    python -m pytest scripts/tests/test_cruce_anuario_acuerdos.py
"""
import re
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import cruce_anuario_acuerdos as ca  # noqa: E402


def fallo(fecha, hijos="0", **mas):
    return {"fecha_iso": fecha, "hijos": hijos, "inadmisible_competencia": "", "materia_secretaria": "Penal",
            "inconstitucional": "0", **mas}


ACUERDOS = [fallo("2025-06-30", "2", inadmisible_competencia="Inadmisible", materia_secretaria="Previsional"),
            fallo("2025-06-30"), fallo("2025-07-01", "5", inconstitucional="1"), fallo("2024-12-31")]


def test_unidades_y_corte_del_semestre(tmp_path):
    (tmp_path / "t.csv").write_text("REC(x)\n10\n", encoding="utf-8")
    fuentes = {(p, m): ("t.csv", "REC(", {}) for p in ("2025", "2025-S1") for m in ca.MEDIDAS}
    d = {(r["periodo"], r["medida"]): r for r in ca.cruzar(ACUERDOS, tmp_path, fuentes)}
    n = {k: r["acuerdos"] for k, r in d.items()}
    assert [n["2025-S1", m] for m in ca.MEDIDAS] == [1, 2, 4, 4, 3, 3, 0]
    assert [n["2025", m] for m in ca.MEDIDAS] == [2, 3, 10, 10, 3, 3, 6]
    assert (d["2025-S1", "fallos"]["diferencia"], d["2025-S1", "fallos"]["diferencia_pct"]) == (-8, "-80.00")


def test_lectura_de_la_oficina(tmp_path):
    (tmp_path / "a.csv").write_text('REC(x)-alias,Sec-value\n1.234,A\n5,B\n6,B\n', encoding="utf-8")
    (tmp_path / "p.csv").write_text("REC(x),Sec-value\n0.25,A\n", encoding="utf-8")
    (tmp_path / "total.csv").write_text("REC(x)\n1.000\n", encoding="utf-8")
    assert ca.de_la_oficina(tmp_path, "a.csv", "REC(", {"Sec": "A"}) == 1234
    assert ca.de_la_oficina(tmp_path, "p.csv", "REC(", {"Sec": "A"}, "total.csv") == 250
    for fila in ({"Sec": "B"}, {"Sec": "Z"}, {}, {"Otra": "A"}):
        with pytest.raises(SystemExit):
            ca.de_la_oficina(tmp_path, "a.csv", "REC(", fila)


def test_todas_las_medidas_tienen_fuente():
    assert set(ca.FUENTES) == {(p, m) for p in ca.PERIODOS for m in ca.MEDIDAS}


def test_el_resultado_guardado_y_el_codebook_estan_al_dia(tmp_path):
    ca.main(["--salida", str(tmp_path / "x.csv")])
    assert (tmp_path / "x.csv").read_bytes() == ca.SALIDA.read_bytes()
    d = {(r["medida"], r["periodo"]): r for r in ca.leer(ca.SALIDA)}
    texto = (RAIZ / "CODEBOOK.md").read_text(encoding="utf-8")
    for m in ca.MEDIDAS:
        renglon = re.search(rf"^\|[^|\n]*\(`{m}`\) \|(.+)\|$", texto, re.M)
        assert renglon, f"el CODEBOOK no tiene el renglón de {m}"
        esperado = [f"{int(d[m, p]['acuerdos']):,} / {int(d[m, p]['estadistica']):,}" for p in ca.PERIODOS]
        assert [c.strip() for c in renglon.group(1).split("|")] == esperado
