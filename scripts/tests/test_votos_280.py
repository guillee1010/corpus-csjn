#!/usr/bin/env python3
"""
test_votos_280.py — H307 (B227)

El tipo B de `clasificar_tipo_voto`: el voto rechaza por el art. 280 y no decide nada más.

  1. lee la cita aunque el tomo corte la palabra, con guion o con guion blando, y sin el "del";
  2. no toma el "art. 280, último párrafo" (330_p366, un hecho nuevo);
  3. no toma el voto que rechaza un agravio por el 280 y decide los otros;
  4. un rechazo que además dice "se confirma la sentencia" sigue siendo un rechazo (346_p1);
  5. los votos publicados que quedan afuera por el punto 3 son los de output/validacion/votos_280_un_agravio.csv,
     ni uno más ni uno menos. Si al sumar un tomo aparece otro, hay que leerlo y agregarlo a la tabla.

Uso, desde la raíz del repo:
  python -m pytest scripts/tests/test_votos_280.py -q
"""
import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from parser import MAX_PALABRAS_280, RE_TIPO_B_280, _es_rechazo_280, clasificar_tipo_voto  # noqa: E402
from comunes import unir_cortes  # noqa: E402

# Admiten algo y citan el 280, pero no parten el voto en dos.
OTROS = {
    ("329_p989", "Argibay"): "admite un recurso ordinario y manda los autos a Secretaría a los fines del art. 280",
    ("348_p92", "Lorenzetti"): "admite una reposición y después rechaza todo por el 280; es un rechazo que la regla no lee",
}

CITA = "Considerando: Que el recurso extraordinario es inadmisible (art. 280 {} Civil y Comercial de la Nación). "


def tipo(texto):
    return clasificar_tipo_voto(texto, 60, 0)["tipo_voto_sep"]


def test_lee_la_cita_cortada():
    for forma in ("del Código Procesal", "del Có- digo Procesal", "del Código Proce- sal",
                  "del Código Proce\u00ad sal", "Código Procesal"):
        assert tipo(CITA.format(forma) + "Por ello, se lo desestima.") == "B", forma


def test_ultimo_parrafo_no_es_rechazo():
    assert tipo("Considerando: Que no ha lugar al hecho nuevo (art. 280, último párrafo del Código Procesal Civil "
                "y Comercial de la Nación). Por ello, se desestima.") != "B"


def test_un_solo_agravio_no_es_rechazo():
    for resuelve in ("se declara procedente el recurso extraordinario y se confirma la sentencia apelada.",
                     "se declara parcialmente procedente el recurso y se deja sin efecto la sentencia.",
                     "se hace lugar a la queja y se revoca la sentencia apelada.",
                     "corresponde declarar mal denegado el recurso ordinario.",
                     "se resuelve: declarar bien concedido el recurso y confirmar la sentencia."):
        assert tipo(CITA.format("del Código Procesal") + "Por ello, " + resuelve) != "B", resuelve


def test_el_obiter_de_lorenzetti_no_parte_el_voto():
    obiter = ("Que “…cabe poner de relieve –a fin de evitar interpretaciones erróneas– que la desestimación de un recurso "
              "extraordinario mediante la aplicación de dicha norma no importa confirmar ni afirmar la justicia o el "
              "acierto de la decisión recurrida…” (conf. causa “Vidal”, Fallos: 344:3156). ")
    texto = CITA.format("del Código Procesal") + obiter + "Por ello, se lo desestima."
    assert clasificar_tipo_voto(texto, 262, 0)["tipo_voto_sep"] == "B"
    assert clasificar_tipo_voto(texto, 301, 0)["tipo_voto_sep"] != "B"


def test_rechazo_que_confirma():
    assert tipo(CITA.format("del Código Procesal") + "Por ello, se desestiman los recursos extraordinarios y se "
                "confirma la sentencia apelada.") == "B"


def test_los_publicados_estan_leidos():
    csv.field_size_limit(10**9)
    with open(RAIZ / "output/validacion/votos_280_un_agravio.csv", encoding="utf-8") as f:
        leidos = {(r["caso_id_canonico"], r["juez"]) for r in csv.DictReader(f)}
    with open(RAIZ / "output/parser/csjn_casos_votos.csv", encoding="utf-8-sig") as f:
        votos = [v for v in csv.DictReader(f) if v["texto_voto"].strip() and int(v["wc_voto"]) <= MAX_PALABRAS_280]
    afuera = {(v["caso_id_canonico"], v["juez"]) for v in votos
              if RE_TIPO_B_280.search(unir_cortes(v["texto_voto"])) and not _es_rechazo_280(v["texto_voto"])}
    assert afuera - set(OTROS) == leidos and set(OTROS) <= afuera
