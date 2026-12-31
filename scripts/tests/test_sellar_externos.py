#!/usr/bin/env python3
"""test_sellar_externos.py — H310 (D43)

scripts/auxiliares/sellar_externos.py sella los CSV de output/externos/. Con una carpeta de prueba comprueba que
--verify da bien recién sellado, que falla y nombra el archivo si uno cambia, falta o aparece, que volver a sellar lo
arregla, y que no sella un archivo con fin de línea de Windows.

    python -m pytest scripts/tests/test_sellar_externos.py
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "auxiliares"))
import sellar_externos as se  # noqa: E402


@pytest.fixture
def carpeta(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "a.csv").write_bytes(b"x\n1\n2\n")
    (tmp_path / "sub" / "b.csv").write_bytes(b"x\n1\n")
    (tmp_path / "LEEME.md").write_bytes(b"texto\n")
    assert se.main(["--carpeta", str(tmp_path), "--verify"]) == 2   # todavía sin sello
    assert se.main(["--carpeta", str(tmp_path)]) == 0
    return tmp_path


def test_recien_sellado_verifica(carpeta):
    assert se.main(["--carpeta", str(carpeta), "--verify"]) == 0
    assert {a: r["filas"] for a, r in se.leer_sello(carpeta).items()} == {"a.csv": "2", "sub/b.csv": "1"}


@pytest.mark.parametrize("cambio, dice", [
    (lambda c: (c / "a.csv").write_bytes(b"x\n1\n"), "a.csv: cambió (eran 2 filas y son 1)"),
    (lambda c: (c / "sub/b.csv").unlink(), "sub/b.csv: falta en disco"),
    (lambda c: (c / "sub/nuevo.csv").write_bytes(b"x\n"), "sub/nuevo.csv: no está en el sello"),
])
def test_una_diferencia_falla_y_volver_a_sellar_la_arregla(carpeta, capsys, cambio, dice):
    cambio(carpeta); capsys.readouterr()
    antes = (carpeta / se.SELLO).read_bytes()
    assert se.main(["--carpeta", str(carpeta), "--verify"]) == 1
    assert dice in capsys.readouterr().out and (carpeta / se.SELLO).read_bytes() == antes
    assert se.main(["--carpeta", str(carpeta)]) == 0 and dice in capsys.readouterr().out
    assert se.main(["--carpeta", str(carpeta), "--verify"]) == 0


def test_no_sella_con_fin_de_linea_de_windows(carpeta):
    antes = (carpeta / se.SELLO).read_bytes()
    (carpeta / "a.csv").write_bytes(b"x\r\n1\r\n2\r\n")
    assert se.main(["--carpeta", str(carpeta)]) == 3 and (carpeta / se.SELLO).read_bytes() == antes
