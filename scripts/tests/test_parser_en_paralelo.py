#!/usr/bin/env python3
"""
test_parser_en_paralelo.py — mejora 4 de la auditoría del 27/12

El parser procesa los archivos de tomo en varios procesos a la vez. Este test
comprueba, sin escribir nada en el repo:

  1. con tres archivos de tomo chicos del corpus, lo que devuelven los procesos
     es igual a lo que devuelve procesar_archivo corrido uno detrás del otro,
     también las correcciones de posiciones usadas;
  2. un sys.exit dentro de procesar_archivo vuelve como "exit" con su mensaje
     (sin el arreglo, un proceso del pool que sale con sys.exit lo deja colgado);
  3. una excepción vuelve como "error" con el traceback;
  4. la cantidad de procesos por defecto no pasa la cantidad de archivos.

La corrida entera (los 46 archivos y los cinco CSV contra el golden) la controla
check_regresion.py, que corre el parser con la cantidad de procesos por defecto.

Uso, desde la raíz del repo:

    python -m pytest scripts/tests/test_parser_en_paralelo.py
"""
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
PIPELINE = RAIZ / "scripts" / "pipeline"
if str(PIPELINE) not in sys.path:
    sys.path.insert(0, str(PIPELINE))

import parser as P  # noqa: E402

N_ARCHIVOS = 3


@pytest.fixture(scope="module")
def insumos():
    filas, _ = P.cargar_localizados(str(RAIZ / "output" / "localizacion" / "fallos_localizados.csv"))
    headers = P.cargar_proximos_headers(str(RAIZ / "output" / "mapa" / "mapa_paginas.csv"))
    grupos = P.agrupar_por_archivo(filas, RAIZ / "corpus")
    primer_token = {r["caso_id_canonico"]: P.primer_token_de_caratula(r.get("nombres_indice", ""))
                    for r in filas}
    por_tomo = {}
    for r in filas:
        por_tomo.setdefault(int(r["tomo"]), []).append(
            (int(r["pagina_inicio"]) if r["pagina_inicio"] else 0, r["caso_id_canonico"]))
    siguiente = {}
    for lst in por_tomo.values():
        lst.sort(key=lambda x: x[0])
        for (_, a), (_, b) in zip(lst, lst[1:]):
            siguiente[a] = b
    # Los archivos más chicos, para que el test tarde poco.
    archivos = sorted(grupos, key=lambda p: p.stat().st_size)[:N_ARCHIVOS]
    headers_de = {}
    for fp in archivos:
        hs = []
        for t in {int(r["tomo"]) for r in grupos[fp]}:
            hs.extend(headers.get((t, fp.name), []))
        headers_de[fp] = sorted(hs)
    return archivos, grupos, headers_de, primer_token, siguiente


def test_paralelo_igual_a_uno_detras_del_otro(insumos):
    archivos, grupos, headers_de, primer_token, siguiente = insumos
    P._CORRECCIONES_USADAS.clear()
    en_fila = {fp: P.procesar_archivo(fp, grupos[fp], headers_de[fp], primer_token, siguiente)
               for fp in archivos}
    usadas_en_fila = set(P._CORRECCIONES_USADAS)
    P._CORRECCIONES_USADAS.clear()

    en_paralelo, usadas = P._procesar_en_paralelo(
        archivos, grupos, headers_de, primer_token, siguiente, 2)

    assert set(en_paralelo) == set(archivos)
    for fp in archivos:
        assert en_paralelo[fp] == en_fila[fp], fp.name
    assert usadas == usadas_en_fila


def test_sys_exit_vuelve_como_exit(monkeypatch):
    def sale(*a, **k):
        print("antes de salir")
        sys.exit("[FATAL] prueba")
    monkeypatch.setattr(P, "procesar_archivo", sale)
    P._iniciar_proceso({}, {})
    estado, res, usadas, impreso = P._procesar_en_proceso(Path("x.md"), [], [])
    assert (estado, res, usadas) == ("exit", "[FATAL] prueba", set())
    assert "antes de salir" in impreso


def test_excepcion_vuelve_como_error(monkeypatch):
    def falla(*a, **k):
        raise ValueError("roto")
    monkeypatch.setattr(P, "procesar_archivo", falla)
    P._iniciar_proceso({}, {})
    estado, res, _, _ = P._procesar_en_proceso(Path("x.md"), [], [])
    assert estado == "error"
    assert "ValueError: roto" in res


def test_procesos_por_defecto():
    assert P._procesos_por_defecto(1) == 1
    assert 1 <= P._procesos_por_defecto(46) <= 46
