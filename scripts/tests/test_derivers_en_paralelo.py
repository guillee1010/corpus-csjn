#!/usr/bin/env python3
"""
test_derivers_en_paralelo.py — H276

Desde correr_pipeline 1.10 los derivers que no dependen entre sí corren a la vez
(correr_derivers). Este test comprueba, con etapas chicas armadas en una carpeta
temporal y sin correr la cadena:

  1. las dependencias que salen de los comandos de etapas_cadena() son las de la cadena
     (cada deriver espera a los que escriben lo que lee);
  2. con etapas de prueba, ninguna arranca antes de que terminen las que lee y todas
     escriben su archivo;
  3. de a uno corren en el orden de la lista;
  4. una etapa que falla devuelve su nombre y su código, y las que esperaban no corren;
  5. una dependencia que nunca se resuelve frena con un error que la nombra.

Uso, desde la raíz del repo:

    python -m pytest scripts/tests/test_derivers_en_paralelo.py
"""
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
PIPELINE = RAIZ / "scripts" / "pipeline"
if str(PIPELINE) not in sys.path:
    sys.path.insert(0, str(PIPELINE))

import correr_pipeline as C  # noqa: E402


def test_dependencias_de_la_cadena(tmp_path):
    _, derivers = C.etapas_cadena(tmp_path)
    deps = C.dependencias(derivers)
    assert deps == {
        "extraer_epilogos": set(),
        "derivar_partes": {"extraer_epilogos"},
        "extraer_normas": set(),
        "extraer_voces": set(),
        "derivar_materia": {"extraer_normas", "extraer_voces"},
        "derivar_recursos": {"extraer_epilogos"},
        "derivar_dictamen": {"derivar_recursos"},
        "derivar_inconstitucionalidad": {"derivar_recursos"},
        "derivar_arbitrariedad": {"derivar_recursos", "derivar_dictamen", "extraer_voces"},
    }


def _etapa(tmp, nombre, lee=(), espera=0.0, codigo=0):
    """Una etapa de prueba: espera, comprueba que existe lo que lee, anota su fin y escribe su archivo."""
    out = tmp / f"{nombre}.txt"
    script = (
        "import sys, time, pathlib\n"
        f"time.sleep({espera})\n"
        f"for p in {[str(tmp / f'{x}.txt') for x in lee]!r}:\n"
        "    assert pathlib.Path(p).exists(), p\n"
        f"open({str(tmp / 'orden.log')!r}, 'a').write({nombre!r} + '\\n')\n"
        f"pathlib.Path({str(out)!r}).write_text('ok')\n"
        f"print('hecho {nombre}')\n"
        f"sys.exit({codigo})\n")
    cmd = [sys.executable, "-c", script] + [str(tmp / f"{x}.txt") for x in lee]
    return (nombre, cmd, [out])


def _etapas(tmp, codigo_b=0):
    return [
        _etapa(tmp, "a", espera=0.3),
        _etapa(tmp, "b", lee=["a"], codigo=codigo_b),
        _etapa(tmp, "c"),
        _etapa(tmp, "d", lee=["b", "c"]),
    ]


def test_respeta_las_dependencias(tmp_path):
    terminadas = []
    falla = C.correr_derivers(_etapas(tmp_path),
                              al_terminar=lambda n, outs, t0: terminadas.append(n))
    assert falla is None
    orden = (tmp_path / "orden.log").read_text().split()
    assert orden.index("a") < orden.index("b") < orden.index("d")
    assert orden.index("c") < orden.index("d")
    assert orden.index("c") < orden.index("a")   # c no espera a nadie y a tarda: corrieron a la vez
    assert sorted(terminadas) == ["a", "b", "c", "d"]


def test_de_a_uno_en_el_orden_de_la_lista(tmp_path):
    assert C.correr_derivers(_etapas(tmp_path), de_a_uno=True) is None
    assert (tmp_path / "orden.log").read_text().split() == ["a", "b", "c", "d"]


def test_una_etapa_que_falla(tmp_path):
    falla = C.correr_derivers(_etapas(tmp_path, codigo_b=3))
    assert falla == ("b", 3)
    assert not (tmp_path / "d.txt").exists()


def test_dependencia_sin_resolver(tmp_path):
    # x lee lo que escribe y, e y lee lo que escribe x: se esperan una a la otra.
    x, y = tmp_path / "x.txt", tmp_path / "y.txt"
    etapas = [("x", [sys.executable, "-c", "pass", str(y)], [x]),
              ("y", [sys.executable, "-c", "pass", str(x)], [y])]
    with pytest.raises(RuntimeError, match="dependencias sin resolver"):
        C.correr_derivers(etapas)
