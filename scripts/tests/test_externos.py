"""test_externos.py — H300. Leer y buscar en los históricos, las acordadas y las resoluciones.

Usa las tablas publicadas del repo. No necesita Streamlit.

Uso, desde la raíz del repo:  python -m pytest scripts/tests/test_externos.py
"""
import sys
from pathlib import Path

import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "consulta"))
import externos as ex  # noqa: E402


@pytest.fixture(scope="module")
def tablas():
    return {c: ex.leer(c, RAIZ / t["archivo"]) for c, t in ex.TABLAS.items()}


@pytest.mark.parametrize("clave", list(ex.TABLAS))
def test_no_se_pierde_ninguna_fila(tablas, clave):
    crudo = pd.read_csv(RAIZ / ex.TABLAS[clave]["archivo"], dtype=str, keep_default_na=False)
    t = tablas[clave]
    assert len(t) == len(crudo) == len(ex.buscar(t))
    assert list(t.columns) == ex.columnas(clave) + ["_anio", "_busca"]
    assert t["_anio"].is_monotonic_decreasing


def test_buscar_da_lo_mismo_que_contar_en_el_csv(tablas):
    crudo = pd.read_csv(RAIZ / ex.TABLAS["resoluciones"]["archivo"], dtype=str, keep_default_na=False)
    esperado = crudo[(crudo["anio"] == "2018") & (crudo["tema_2"] == "Personal") & (crudo["tema_3"] == "Licencias")]
    filas = ex.buscar(tablas["resoluciones"], 2018, 2018, Tema="Personal", Subtema="Licencias")
    assert len(filas) == len(esperado) > 0
    assert set(filas["PDF"]) == set(esperado["enlace"])


def test_las_palabras_no_distinguen_mayusculas_tildes_ni_orden(tablas):
    t = tablas["resoluciones"]
    n = len(ex.buscar(t, palabras="prórroga contratos"))
    assert n > 0
    assert n == len(ex.buscar(t, palabras="CONTRATOS  prorroga"))


def test_buscar_no_interpreta_signos(tablas):
    assert len(ex.buscar(tablas["historicos"], palabras="(")) < len(tablas["historicos"])


def test_tomo_y_pagina(tablas):
    filas = ex.buscar(tablas["historicos"], Tomo=253, Página=424)
    assert "Vásquez, Eduardo c/ Galerías Witcomb S.R.L." in set(filas["Carátula"])
    assert (filas["Tomo"] == 253).all() and (filas["Página"] == 424).all()


def test_un_numero_vacio_no_es_ningun_numero(tablas):
    t = tablas["resoluciones"]
    assert t["Número"].isna().sum() == 9
    assert ex.buscar(t, Número=1)["Número"].notna().all()


def test_cada_juez_que_se_grafica_tiene_su_color():
    import vista_externos as v
    _, firmas = ex.leer_votos(RAIZ / ex.VOTOS)
    por_anio = firmas[~firmas["conjuez"] & (firmas["estado"] != "no firma")].groupby(["juez", "anio"]).size()
    colores = v.colores_de_jueces(firmas)
    graficados = {j for (j, _), n in por_anio.items() if n >= v.MINIMO}
    assert len(graficados) > 15
    assert len({colores[j] for j in graficados}) == len(graficados)


def test_enlaces_de_los_historicos():
    assert ex.enlace_historico("/documentos/verDocumentoTomo.html?tomo=254&pagina=5", "254", "5") == (
        "https://sjservicios.csjn.gov.ar/sj/tomosFallos.do?method=verTomoPagina&tomo=254&pagina=5#page=5")
    assert ex.enlace_historico("/documentos/verDocumentoSumario.html?idDocumentoSumario=9188", "", "") == (
        "https://sjconsulta.csjn.gov.ar/sjconsulta/documentos/verDocumentoSumario.html?idDocumentoSumario=9188")
    assert ex.enlace_historico("/documentos/verDocumentoByIdLinksJSP.html?idDocumento=1&cache=99", "1", "1") == (
        "https://sjconsulta.csjn.gov.ar/sjconsulta/documentos/verDocumentoByIdLinksJSP.html?idDocumento=1")
    assert ex.enlace_historico("", "1", "1") is None


def test_la_fecha_de_los_historicos_se_ordena(tablas):
    assert tablas["historicos"]["Fecha"].str.fullmatch(r"\d{4}(-\d\d-\d\d)?").all()


def test_el_texto_de_cada_acordada_existe(tablas):
    nombres = tablas["acordadas"]["Texto"].dropna().str.rsplit("/", n=1).str[-1]
    en_disco = {p.name for p in (RAIZ / ex.CARPETA / "acordadas" / "md").glob("*.md")}
    assert set(nombres) == en_disco


def test_numeros_que_faltan():
    f = ex.numeros_que_faltan(RAIZ / ex.ANIOS_RESOLUCIONES, 2004, 2006)
    assert f == [(2004, 2045), (2005, 390), (2006, 181)]
    assert ex.numeros_que_faltan(RAIZ / ex.ANIOS_RESOLUCIONES, 2000, 2001) == []
