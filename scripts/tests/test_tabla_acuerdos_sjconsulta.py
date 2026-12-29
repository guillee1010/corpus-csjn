#!/usr/bin/env python3
"""test_tabla_acuerdos_sjconsulta.py — H288, H289

scripts/analisis/tabla_acuerdos_sjconsulta.py pasa a CSV la descarga de acuerdos, un fallo por fila. Con acuerdos
sintéticos comprueba:

  1. una fila por fallo y una por fecha, con las columnas armadas (fecha, tomo, página, llave del corpus, en_corpus);
  2. no se saca ningún campo del sitio, y uno que el script no conocía va al final y sale avisado en el informe;
  3. los valores cambian solo en lo que dice el encabezado del script (entidades, saltos de línea, 1 y 0, vacío);
  4. el cruce con el corpus cuenta los pares, lista los que no lo tienen y aparta el tomo sin terminar de convertir;
  5. frena ante una fecha cruzada o un tomoPagina con otra forma;
  6. (v0.2) la versión publicable no trae la carátula del expediente ni un título con pedazo de carátula, y sí la de
     publicación;
  7. no modifica los archivos que lee, escribe con fin de línea Unix y funciona sin el corpus.

Datos sintéticos y sin red: orienta, no reemplaza la corrida en el disco del operador.

    python -m pytest scripts/tests/test_tabla_acuerdos_sjconsulta.py
"""
import csv
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
import tabla_acuerdos_sjconsulta as ta  # noqa: E402


def fallo(i, fecha, **mas):
    r = dict.fromkeys(ta.DEL_SITIO)
    r.update(idAnalisis=str(i), identificadorExpediente=f"CSJ {i}/2020", fecha=fecha, caratula=f"Caso {i} c/ Otro s/ queja",
             materia="", hijos="0", analisisPublico="S", inadmisibleCompetencia="Inadmisible", materiaSecretaria="Civil",
             tomoPagina="", conReferidos="N", numeroID=i, codigo=i * 10, anioFallo=int(fecha[-4:]),
             sentenciaArbitraria=False, inconstitucional=False, digital=False, novedad=False, privado=False,
             tieneVotos=True, tieneChequeoVoto=False, tieneControl=False)
    r.update(mas)
    return r


@pytest.fixture
def carpeta(tmp_path):
    d = tmp_path / "acuerdos"; d.mkdir()
    a = [fallo(1, "07/04/2020", tomoPagina="Fallos: 343:10", inadmisibleCompetencia="", sentenciaArbitraria=True,
               cabecilla='<p style="x">Procedente - Remisi&oacute;n<a href="http://interno/x?a=1&amp;b=2">ver</a></p>',
               caratula="Pérez\r\nc/ Gómez &amp; Cía", campoNuevo="algo", caratulaFallo="P., J. c/ G.", alias="Apodo",
               titulo="Multa desproporcionada", htmlRelevancia="<i class='fa fa-asterisk fa-sm'></i><i class='fa fa-asterisk fa-sm'></i><i class='fa fa-asterisk o fa-sm'></i>"),
         fallo(2, "07/04/2020", inadmisibleCompetencia="Remisi&oacute;n"),
         fallo(3, "07/04/2020", tomoPagina="Fallos: 343:55", titulo="YMAD) c/ Pérez, Juan s/ ordinario", htmlRelevancia="")]
    b = [fallo(4, "22/12/2026", tomoPagina="Fallos: 343:900"), fallo(5, "22/12/2026", tomoPagina="Fallos: 349:700")]
    (d / "ac_20200407_crudo.json").write_text(json.dumps(a, ensure_ascii=False), encoding="utf-8")
    (d / "ac_20261222_crudo.json").write_text(json.dumps(b, ensure_ascii=False), encoding="utf-8")
    (d / "incompletos.json").write_text(json.dumps({"2020-04-07": {"declarados": 4, "bajados": 3, "posiciones_que_faltan": [2]}}), encoding="utf-8")
    casos = tmp_path / "csjn_casos.csv"
    casos.write_text("caso_id_canonico,tipo_entrada,case_name_indice\n343_p10,fallo,Pérez c/ Gómez\n343_p77,fallo,Solo en el corpus\n"
                     "343_p950,fallo,Otro\n349_p46,fallo,El último del 349\n329_p1,fallo,Otro tomo\n", encoding="utf-8")
    return d, casos


def correr(monkeypatch, d, casos, salida):
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(d), "--casos", str(casos), "--salida", str(salida)])
    ta.main()
    with (salida / "acuerdos_sjconsulta_fallos.csv").open(encoding="utf-8", newline="") as h: filas = list(csv.DictReader(h))
    with (salida / "acuerdos_sjconsulta_fechas.csv").open(encoding="utf-8", newline="") as h: fechas = list(csv.DictReader(h))
    return filas, fechas, (salida / "tabla_acuerdos_informe.txt").read_text(encoding="utf-8")


def test_una_fila_por_fallo_con_todos_los_campos(carpeta, tmp_path, monkeypatch, capsys):
    d, casos = carpeta
    antes = {p.name: p.read_bytes() for p in d.iterdir()} | {"casos": casos.read_bytes()}
    filas, fechas, informe = correr(monkeypatch, d, casos, tmp_path / "out")
    assert [f["id_analisis"] for f in filas] == ["1", "2", "3", "4", "5"]
    assert list(filas[0]) == ta.DERIVADAS + [ta.columna(k) for k in ta.DEL_SITIO] + ["campo_nuevo"]   # no se saca ninguno
    f = filas[0]
    assert (f["fecha_iso"], f["anio"], f["tomo"], f["pagina"], f["caso_id_canonico"], f["en_corpus"]) == ("2020-04-07", "2020", "343", "10", "343_p10", "1")
    assert f["caratula"] == "Pérez c/ Gómez & Cía" and f["fecha"] == "07/04/2020" and f["tomo_pagina"] == "Fallos: 343:10"
    assert f["cabecilla"].startswith('<p style="x">Procedente - Remisi&oacute;n') and f["cabecilla_texto"] == "Procedente - Remisión ver"
    assert (f["sentencia_arbitraria"], f["inconstitucional"], f["tipo_dictamen"], f["numero_id"], f["campo_nuevo"]) == ("1", "0", "", "1", "algo")
    assert filas[1]["inadmisible_competencia"] == "Remisión" and filas[1]["en_corpus"] == "" and filas[1]["tomo"] == ""
    assert filas[2]["en_corpus"] == "0" and filas[1]["campo_nuevo"] == ""
    assert [x["relevancia_asteriscos"] for x in filas[:3]] == ["2", "", ""]
    with (tmp_path / "out" / "acuerdos_sjconsulta_fallos_publicable.csv").open(encoding="utf-8", newline="") as h: pub = list(csv.DictReader(h))
    texto = (tmp_path / "out" / "acuerdos_sjconsulta_fallos_publicable.csv").read_text(encoding="utf-8")
    assert list(pub[0]) == [c for c in filas[0] if c not in ta.NO_PUBLICAR] and len(pub) == 5
    assert not set(pub[0]) & {"caratula", "cabecilla", "cabecilla_texto", "html_relevancia"}
    assert (pub[0]["caratula_fallo"], pub[0]["alias"]) == ("P., J. c/ G.", "Apodo")
    assert "Pérez" not in texto and "Gómez" not in texto and "Caso 2" not in texto and "<" not in texto
    assert [x["titulo"] for x in pub[:3]] == ["Multa desproporcionada", "", ""] and filas[2]["titulo"].startswith("YMAD")
    assert pub[0]["identificador_expediente"] == "CSJ 1/2020" and pub[0]["relevancia_asteriscos"] == "2" and pub[0]["en_corpus"] == "1"
    assert "Títulos con un pedazo de carátula que quedan vacíos: 1." in informe and "OJO: los campos nuevos" in informe
    assert fechas == [
        {"fecha_iso": "2020-04-07", "anio": "2020", "dia_semana": "martes", "n_fallos": "3", "n_con_tomo_pagina": "2", "n_en_corpus": "1", "n_que_el_sitio_no_entrega": "1"},
        {"fecha_iso": "2026-12-22", "anio": "2026", "dia_semana": "martes", "n_fallos": "2", "n_con_tomo_pagina": "2", "n_en_corpus": "0", "n_que_el_sitio_no_entrega": "0"}]
    assert "CAMPOS QUE EL SITIO AGREGÓ" in informe and "campoNuevo" in informe
    assert "Fallos que el sitio no entrega: 1 (2020-04-07: 1)" in informe
    assert "  analisis_publico (siempre S)" in informe and "  resumen (siempre vacía)" in informe
    assert "  343: 3 · 3 · 1 · 2 · 2" in informe and "  349: 1 · 1 · 0 · 1 · 1" in informe
    assert "tomo 349: 1" in informe and "sin par en el corpus: 2\n  343_p55" in informe and "349_p700 ·" not in informe
    assert "sin par en acuerdos: 3\n  343_p77 · fallo · Solo en el corpus" in informe and "329_p1" not in informe
    salida = capsys.readouterr().out
    assert "leyendo acuerdos: 2 de 2 (100 %) · 5 fallos · lleva" in salida and "escribiendo fallos: 5 de 5 (100 %)" in salida
    assert b"\r" not in (tmp_path / "out" / "acuerdos_sjconsulta_fallos.csv").read_bytes()
    assert antes == {p.name: p.read_bytes() for p in d.iterdir()} | {"casos": casos.read_bytes()}   # no toca lo que lee


def test_sin_corpus_y_en_la_misma_carpeta(carpeta, tmp_path, monkeypatch):
    d, _ = carpeta
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(d), "--casos", str(tmp_path / "no_esta.csv")])
    ta.main()
    with (d / "acuerdos_sjconsulta_fallos.csv").open(encoding="utf-8", newline="") as h: filas = list(csv.DictReader(h))
    assert len(filas) == 5 and {f["en_corpus"] for f in filas} == {""} and filas[0]["caso_id_canonico"] == "343_p10"
    assert "No se leyó csjn_casos.csv" in (d / "tabla_acuerdos_informe.txt").read_text(encoding="utf-8")
    ta.main()                                                                  # los CSV propios no se leen como acuerdos
    assert sum(1 for _ in (d / "acuerdos_sjconsulta_fallos.csv").open(encoding="utf-8")) == 6


@pytest.mark.parametrize("cambio,mensaje", [({"fecha": "08/04/2020"}, "trae la fecha"), ({"tomoPagina": "343:10"}, "otra forma")])
def test_frena_ante_un_dato_que_no_espera(tmp_path, monkeypatch, cambio, mensaje):
    d = tmp_path / "a"; d.mkdir()
    (d / "ac_20200407_crudo.json").write_text(json.dumps([fallo(1, **{"fecha": "07/04/2020", **cambio})]), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(d), "--casos", str(tmp_path / "no.csv")])
    with pytest.raises(SystemExit, match=mensaje): ta.main()
    assert not (d / "acuerdos_sjconsulta_fallos.csv").exists()


def test_sin_acuerdos_avisa(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(tmp_path), "--casos", str(tmp_path / "no.csv")])
    with pytest.raises(SystemExit, match="No hay acuerdos"): ta.main()
