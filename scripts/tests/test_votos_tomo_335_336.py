#!/usr/bin/env python3
"""test_votos_tomo_335_336.py — M66, B098. Los rastros escritos de los votos y la paginación, sobre el corpus real y textos cortos.

    python -m pytest scripts/tests/test_votos_tomo_335_336.py
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import votos_tomo_335_336 as vt  # noqa: E402


def r(texto):
    L = texto.split("\n")
    return {(t, p, j) for t, p, j, _ in vt.rastros(L, 0, len(L))}


def test_encabezados():
    assert r("-//-DENCIA PARCIAL DE LOS SÉÑORES MINISTROS DOCTORES DON ENRIQUE\nSANTIAGO PETRACCHI Y DON_E. RAÚL ZAFFARONI\nConsiderando:\nFAYT") == {
        ("encabezado", "disid_parcial", "Petracchi"), ("encabezado", "disid_parcial", "Zaffaroni")}
    assert r("-//-TO_DE LA SEÑORA VICEPRESIDENTA DOCTORA DOÑA ELENA 1. HIGH-\nTON de NOLASCO\nConsiderando:") == {("encabezado", "voto", "Highton de Nolasco")}
    assert r("-//-declarar procedente el recurso y, por los\nPETRACCHI") == set()


def test_sumarios_y_notas():
    assert r("doctrina (Voto de la jueza Highton de Nolasco y Disidencia parcial de los jueces Petracchi y Zaffaroni).") == {
        ("sumario", "voto", "Highton de Nolasco"), ("sumario", "disid_parcial", "Petracchi"), ("sumario", "disid_parcial", "Zaffaroni")}
    assert r("–Los jueces Lorenzetti y Argibay, en disidencia, consideraron que") == {("nota", "disidencia", "Lorenzetti"), ("nota", "disidencia", "Argibay")}
    assert r("Vistos los autos: x\n(Voto del juez Fayt)") == set()   # en el cuerpo puede ser una cita de otro fallo


def test_paginacion_de_los_cuatro_volumenes():
    for vol, lo, hi in (("335.1", 6, 1210), ("335.2", 1211, 2718), ("336.1", 3, 867), ("336.2", 868, 2454)):
        pag = vt.paginas((RAIZ / "corpus" / f"LibroVol{vol}.md").read_text(encoding="utf-8").split("\n"), 1, 2800)
        assert abs(min(pag) - lo) < 20 and abs(max(pag) - hi) < 5 and len(pag) > 0.9 * (hi - lo)
        assert list(pag.values()) == sorted(pag.values())


def test_columna_nueva_sin_tocar_el_resto(tmp_path):
    f = tmp_path / "t.csv"
    f.write_text("tomo,pagina,juez,posicion,nota\n335,197,Petracchi,disidencia,x\n335,197,Fayt,mayoria,\n", encoding="utf-8")
    for _ in range(2): vt.agregar_columna(f, {(335, 197, "Petracchi"): "voto"})
    assert f.read_text(encoding="utf-8") == "tomo,pagina,juez,posicion,tomo_dice,nota\n335,197,Petracchi,disidencia,voto,x\n335,197,Fayt,mayoria,,\n"
