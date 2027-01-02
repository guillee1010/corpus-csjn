"""test_filtrar.py — H319. Los criterios de la app existen en sus bases y la descarga trae el recorte entero.

H321. Cada valor de cada criterio tiene su nombre en _meta/consulta/nombres.csv."""
import io
import sys
from pathlib import Path

import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ / "scripts" / "consulta"), str(RAIZ / "scripts" / "pipeline")]
import analisis as an  # noqa: E402
import filtrar as fi  # noqa: E402

CALCULADOS = {"anio", "integracion"}
SIN_NOMBRES = CALCULADOS | {"juez"}   # sus valores ya se leen solos


def leer(base):
    return pd.read_csv(RAIZ / fi.BASES[base], dtype=str, keep_default_na=False)


@pytest.mark.parametrize("base", list(fi.BASES))
def test_cada_criterio_es_una_columna_de_su_base(base):
    columnas = set(pd.read_csv(RAIZ / fi.BASES[base], nrows=0).columns)
    propios = [c for c, _ in fi.criterios(base)]
    assert propios and len(propios) == len(set(propios))
    assert set(propios) - CALCULADOS <= columnas


def test_la_tabla_solo_dice_caso_o_juez():
    assert set(pd.read_csv(fi.CRITERIOS)["base"]) == {"caso", "juez"}


@pytest.mark.parametrize("base", list(fi.BASES))
def test_la_clave_no_se_repite(base):
    assert not leer(base).duplicated(fi.CLAVE[base]).any()


@pytest.mark.parametrize("base, elegido", [("caso", {"materia": ["penal", ""], "anio": ["2016"]}),
                                           ("juez", {"juez": ["Rosatti"], "posicion": ["según su voto"]})])
def test_el_csv_trae_el_recorte_entero_sin_cambiar_valores(base, elegido):
    tabla = fi.leer(base, RAIZ / fi.BASES[base])
    recorte = fi.filtrar(tabla, elegido)
    bajado = pd.read_csv(io.BytesIO(fi.csv_del_recorte(base, lambda: open(RAIZ / fi.BASES[base], "rb"), recorte)),
                         dtype=str, keep_default_na=False)
    d = leer(base)
    assert list(bajado.columns) == list(d.columns)   # todas y en el orden del archivo, no el de la pantalla
    d = d.assign(anio=d["date_iso"].str[:4])
    for columna, valores in elegido.items():
        d = d[d[columna].isin(valores)]
    assert len(d) == len(recorte) > 0
    pd.testing.assert_frame_equal(bajado, d.drop(columns="anio").reset_index(drop=True))


@pytest.mark.parametrize("base", list(fi.BASES))
def test_la_integracion_es_la_misma_que_en_votos(base):
    c = leer("caso")
    votos = set(an.preparar(c.assign(anio=c["date_iso"].str[:4]))["integracion_rotulo"])
    assert set(fi.leer(base, RAIZ / fi.BASES[base])["integracion"]) == votos


@pytest.mark.parametrize("base", list(fi.BASES))
def test_cada_valor_de_cada_criterio_tiene_nombre(base):
    nombres = fi.nombres(RAIZ / fi.NOMBRES)
    tabla = fi.leer(base, RAIZ / fi.BASES[base])
    faltan = [(c, v) for c, _ in fi.criterios(base) if c not in SIN_NOMBRES
              for v in fi.valores(tabla, c) if not nombres.get((c, v))]
    assert not faltan, f"agregar a {fi.NOMBRES}: {faltan}"


def test_la_tabla_de_nombres_no_repite_ni_sobra():
    t = pd.read_csv(RAIZ / fi.NOMBRES, dtype=str, keep_default_na=False)
    assert not t.duplicated(["columna", "como_viene"]).any()
    assert set(t["columna"]) <= {c for c, _ in fi.criterios("juez")} - SIN_NOMBRES


def test_un_valor_sin_fila_se_muestra_como_viene():
    nombres = {("es_queja", "1"): "Sí"}
    assert fi.rotulo(nombres, "es_queja", "1") == "Sí · 1"
    assert fi.rotulo(nombres, "es_queja", "1", "3") == "Sí (3) · 1"
    assert fi.rotulo(nombres, "es_queja", "7") == "7"
    assert fi.rotulo(nombres, "materia", "") == "(vacío)"
    filas = pd.DataFrame({"es_queja": ["1", "7"]})
    assert list(fi.con_nombres(filas, nombres)["es_queja"]) == ["Sí · 1", "7"]
    assert list(filas["es_queja"]) == ["1", "7"]   # no toca las filas con las que se arma la descarga
