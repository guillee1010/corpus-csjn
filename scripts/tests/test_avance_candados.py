#!/usr/bin/env python3
"""
test_avance_candados.py — H314

El renglón de avance de correr_candados.py no se apila, mida lo que mida la ventana y cambie cuando cambie:

  1. ningún renglón pasa del ancho que la ventana tiene al escribirlo;
  2. cada uno tapa lo que quedaba del anterior;
  3. al terminar un candado el renglón de avance queda borrado.

Uso, desde la raíz del repo:
  python -m pytest scripts/tests/test_avance_candados.py -q
"""
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import correr_candados as cc  # noqa: E402

LARGO = "calculando la huella de lo que lee la cadena"
DETALLES = [LARGO, "", "parser 1/46 tomos", "parser 46/46 tomos", "comparando los 14 CSV con el golden", ""]


@pytest.mark.parametrize("anchos", [[200], [120], [40], [200, 120], [120, 200], [200, 90, 150, 30, 120]])
def test_el_avance_no_se_apila(anchos, monkeypatch, capsys):
    monkeypatch.setattr(cc.Pantalla, "_reloj", lambda self: None)
    pantalla = cc.Pantalla(17)
    pantalla.consola, pantalla.falta_pendientes = True, 0
    estado = pantalla.regresion = cc.Estado("regresion", 17, 190.0)
    a_la_vista = ""
    for i in range(30):
        ancho = anchos[i * len(anchos) // 30]
        monkeypatch.setattr(cc.shutil, "get_terminal_size", lambda *_: os.terminal_size((ancho, 24)))
        estado.detalle = DETALLES[i % len(DETALLES)]
        pantalla.mostrar()
        escrito = capsys.readouterr().out
        assert escrito.startswith("\r") and "\n" not in escrito
        renglon = escrito[1:]
        assert len(renglon) < ancho
        assert len(renglon) >= min(len(a_la_vista), ancho - 1)
        a_la_vista = renglon.rstrip()
    pantalla.renglon("  [17/17] PASS")
    borrado, final = capsys.readouterr().out.rsplit("\r", 1)
    assert borrado.strip() == "" and len(borrado) - 1 >= len(a_la_vista)
    assert final == "  [17/17] PASS\n"
