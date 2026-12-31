#!/usr/bin/env python3
"""
test_check_regresion_columnas.py — H238 (M62 punto a, M36)

check_regresion.py, cuando a un CSV le cambia el encabezado, empareja las
columnas por nombre: las que ya existían se comparan celda por celda y las
nuevas y las quitadas se informan aparte. Este test lo comprueba con CSV
chicos armados en una carpeta temporal:

  1. encabezado igual: el diff es el de siempre (una celda, fila y columna);
  2. una columna nueva al final y nada más: las columnas viejas salen
     IDENTICAS y la nueva se informa aparte, con cuántas filas tienen valor;
  3. una columna nueva y, además, una celda vieja cambiada: la celda aparece;
  4. una columna nueva en el medio (corre de lugar a las siguientes): las
     viejas se comparan por nombre y salen IDENTICAS;
  5. una columna quitada: se informa aparte y las demás se comparan;
  6. las mismas columnas en otro orden: se comparan por nombre;
  7. columna nueva y una fila de menos: avisa la diferencia de filas;
  8. nombres de columna repetidos: no empareja y lo dice;
  9. la lista de CSV del control son los diez de la cadena, en su orden, y
     sale de correr_pipeline (no está repetida en el control).

Uso, desde la raíz del repo:

    python -m pytest scripts/tests/test_check_regresion_columnas.py

No corre la cadena ni escribe nada dentro del repo.
"""
import csv
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "tests"))

import check_regresion as cr  # noqa: E402

BASE = [
    ["caso_id_canonico", "materia", "fuente"],
    ["329_p5", "tributario", "norma"],
    ["329_p9", "penal", "kw"],
    ["329_p40", "laboral", ""],
]


def _escribir(path: Path, filas):
    with path.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(filas)
    return path


def _diff(tmp_path, golden, nuevo):
    g = _escribir(tmp_path / "golden.csv", golden)
    n = _escribir(tmp_path / "nuevo.csv", nuevo)
    return "\n".join(cr.diff_celdas(g, n))


def test_encabezado_igual_diff_de_siempre(tmp_path):
    nuevo = [f[:] for f in BASE]
    nuevo[2][1] = "penal_tributario"
    d = _diff(tmp_path, BASE, nuevo)
    assert "fila 2 [329_p9] col 'materia'" in d
    assert "golden: 'penal'" in d and "nuevo : 'penal_tributario'" in d
    assert "ENCABEZADO" not in d


def test_columna_nueva_al_final_viejas_identicas(tmp_path):
    nuevo = [BASE[0] + ["extra"], BASE[1] + ["x"], BASE[2] + [""], BASE[3] + ["y"]]
    d = _diff(tmp_path, BASE, nuevo)
    assert "ENCABEZADO cambiado: 1 columna(s) nueva(s) (extra), 0 quitada(s)" in d
    assert "Columnas que ya existian (3): 0 celdas distintas en 3 filas comparadas. IDENTICAS." in d
    assert "Columna nueva 'extra': 2 de 3 filas con valor." in d
    assert "fila 1 [329_p5]: 'x'" in d and "fila 3 [329_p40]: 'y'" in d
    assert "golden:" not in d


def test_columna_nueva_y_celda_vieja_cambiada(tmp_path):
    nuevo = [BASE[0] + ["extra"], BASE[1] + ["x"], ["329_p9", "civil", "kw", ""], BASE[3] + [""]]
    d = _diff(tmp_path, BASE, nuevo)
    assert "Columnas que ya existian (3): 1 celda(s) distinta(s) en 1 fila(s), sobre 3 filas comparadas:" in d
    assert "fila 2 [329_p9] col 'materia'" in d
    assert "golden: 'penal'" in d and "nuevo : 'civil'" in d
    assert "IDENTICAS" not in d


def test_columna_nueva_en_el_medio(tmp_path):
    nuevo = [[f[0], "nuevo" if i else "extra", f[1], f[2]] for i, f in enumerate(BASE)]
    d = _diff(tmp_path, BASE, nuevo)
    assert "1 columna(s) nueva(s) (extra)" in d
    assert "0 celdas distintas" in d and "IDENTICAS" in d
    assert "Columna nueva 'extra': 3 de 3 filas con valor." in d
    assert "orden de las que ya existian cambio" not in d


def test_columna_quitada(tmp_path):
    nuevo = [[f[0], f[1]] for f in BASE]
    d = _diff(tmp_path, BASE, nuevo)
    assert "0 columna(s) nueva(s), 1 quitada(s) (fuente)" in d
    assert "Columnas que ya existian (2): 0 celdas distintas" in d
    assert "Columna quitada (valores del golden) 'fuente': 2 de 3 filas con valor." in d


def test_mismas_columnas_en_otro_orden(tmp_path):
    nuevo = [[f[0], f[2], f[1]] for f in BASE]
    d = _diff(tmp_path, BASE, nuevo)
    assert "0 columna(s) nueva(s), 0 quitada(s); el orden de las que ya existian cambio" in d
    assert "0 celdas distintas" in d


def test_columna_nueva_y_una_fila_menos(tmp_path):
    nuevo = [BASE[0] + ["extra"], BASE[1] + ["x"], BASE[2] + ["z"]]
    d = _diff(tmp_path, BASE, nuevo)
    assert "N FILAS: golden=3  nuevo=2  (dif=-1)" in d
    assert "0 celdas distintas en 2 filas comparadas" in d


def test_nombres_repetidos_no_empareja(tmp_path):
    nuevo = [["caso_id_canonico", "materia", "materia"]] + BASE[1:]
    d = _diff(tmp_path, BASE, nuevo)
    assert "HEADER cambiado" in d and "repetidos" in d


def test_el_control_cubre_los_catorce_de_la_cadena():
    assert cr.OUTPUTS == [p.name for p in cr.cadena.GOLDEN_CSVS]
    assert len(cr.OUTPUTS) == 14 and len(set(cr.OUTPUTS)) == 14
    assert cr.OUTPUTS[:5] == [
        "csjn_casos.csv", "csjn_casos_textos.csv", "csjn_casos_votos.csv",
        "csjn_casos_zonas.csv", "csjn_casos_editorial.csv"]
    assert sorted(cr.OUTPUTS[5:]) == [
        "csjn_casos_arbitrariedad.csv", "csjn_casos_dictamen.csv", "csjn_casos_epilogo.csv", "csjn_casos_inconstitucionalidad.csv",
        "csjn_casos_materia.csv", "csjn_casos_normas.csv",
        "csjn_casos_partes.csv", "csjn_casos_recursos.csv", "csjn_casos_voces.csv"]
    # los comandos del control son los del orquestador, con otra carpeta de salida
    tmp = Path("/carpeta/temporal")
    etapas = cr._etapas(tmp)
    assert [n for n, _, _ in etapas] == [
        "parser", "extraer_epilogos", "derivar_partes", "extraer_normas", "extraer_voces",
        "derivar_materia", "derivar_recursos", "derivar_dictamen", "derivar_inconstitucionalidad",
        "derivar_arbitrariedad"]
    salidas = [p for _, _, outs in etapas for p in outs]
    assert sorted(p.name for p in salidas) == sorted(cr.OUTPUTS)
    assert all(p.parent == tmp for p in salidas)
    prod = str(cr.cadena.OUT_DIR)
    assert not any(prod in arg for _, cmd, _ in etapas for arg in cmd)
