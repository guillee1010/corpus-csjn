#!/usr/bin/env python3
"""
test_tabla_fallos_sjconsulta.py — H241 (M66)

scripts/analisis/tabla_fallos_sjconsulta.py arma una fila por fallo de sjconsulta desde la descarga de
registro entero. Con los registros sintéticos de test_descargar_sjconsulta.py (una persona inventada en
todos los niveles) comprueba:

  1. una fila por fallo, con la cantidad de sumarios y las marcas agregadas sobre todos sus sumarios;
  2. los campos del análisis salen con su valor (secretaría, sentido, materias, cuestiones federales, normas,
     votos, cámara de origen, excusaciones, materia del catálogo viejo con su arroba);
  3. en el CSV no hay ningún dato de la persona inventada ni el texto de los sumarios;
  4. el cruce con el corpus marca las dos llaves (pagina y paginaFallo) sin decidir entre ellas;
  5. no modifica los archivos que lee y escribe con fin de línea Unix.

Datos sintéticos, sin red y sin escribir en el repo: orienta, no reemplaza la corrida en el disco del operador.

    python -m pytest scripts/tests/test_tabla_fallos_sjconsulta.py
"""
import csv
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import descargar_sjconsulta as ds  # noqa: E402
import tabla_fallos_sjconsulta as tf  # noqa: E402
from test_descargar_sjconsulta import APE, COD, CUIL, MAIL, NOM, crudo, tabla  # noqa: E402


def _carpeta(tmp_path):
    """Dos meses: el fallo 900 con dos sumarios (marzo) y el fallo 901 con uno (abril)."""
    a, b, c = crudo(1), crudo(2, exp_completo=False), crudo(3)
    b["sentenciaArbitraria"], b["inconstitucional"] = False, True
    b["vocesSumario"][0]["tipoVoz"] = tabla("ARBITRARIEDAD")
    b["referencias"] = [{"id": 1, "link": "/x", "observaciones": None, "analisisRefiereASumario": {"id": 5}}]
    a["analisisDocumental"]["materia"] = tabla("@REGIMEN IMPOSITIVO")
    a["analisisDocumental"]["tipoAccion"] = tabla("AMPARO")
    a["analisisDocumental"]["formulas"] = [{"tipoFormula": tabla("ART. 280"), "usuarioCreacion": COD}]
    a["alias"] = "CASO CORTO"
    c.update(idFallo=901, pagina=250, paginaFallo=245, fechaString="02/04/2025", sentenciaArbitraria=False)
    c["analisisDocumental"].update(id=78, votosAnalisisDocumental=[], referenciasNormativas=[], recusExcus=[])
    (tmp_path / "sj_202503_crudo.json").write_text(json.dumps(ds.limpiar_pagina([a, b]), ensure_ascii=False), encoding="utf-8")
    (tmp_path / "sj_202504_crudo.json").write_text(json.dumps(ds.limpiar_pagina([c]), ensure_ascii=False), encoding="utf-8")
    casos = tmp_path / "casos.csv"
    casos.write_text("caso_id_canonico,tomo\n348_p100,348\n348_p245,348\n348_p999,348\n", encoding="utf-8")
    return casos


def _correr(tmp_path, monkeypatch, capsys, casos):
    monkeypatch.setattr(sys, "argv", ["x", "--cache", str(tmp_path), "--casos", str(casos)])
    assert tf.main() == 0
    with (tmp_path / tf.SALIDA).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh)), capsys.readouterr().out


def test_una_fila_por_fallo_con_sus_campos(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    assert [f["id_fallo_sj"] for f in filas] == ["900", "901"] and list(filas[0]) == tf.COLUMNAS
    f = filas[0]
    assert (f["n_sumarios"], f["sentencia_arbitraria"], f["inconstitucional"]) == ("2", "1", "1")   # alguna de sus sumarios
    assert f["voces_sumarios"] == "DESPIDO | ARBITRARIEDAD" and f["n_referencias"] == "1"
    assert (f["caso_id_canonico"], f["tomo"], f["pagina"], f["fecha"]) == ("348_p100", "348", "100", "11/03/2025")
    assert f["secretaria"] == "SECRETARIA JUDICIAL N 6" and f["secretaria_web"] == "Laboral" and f["fecha_entrada_sj"] == "20/03/2025"
    assert (f["sentido"], f["tipo_recurso"], f["materia_sj"], f["materias_sj"]) == ("DEJA SIN EFECTO", "QUEJA", "LABORAL", "LABORAL")
    assert (f["materia_tema"], f["tipo_accion"], f["formulas"], f["alias"]) == ("@REGIMEN IMPOSITIVO", "AMPARO", "ART. 280", "CASO CORTO")
    assert f["cuestiones_federales"] == "ARBITRARIEDAD" and f["competencia"] == "APELADA" and f["remision"] == "DICTAMEN"
    assert json.loads(f["normas_json"]) == [{"norma": "LEY", "numero": 20744, "articulo": "245", "inconstitucional": "N", "interno": 1}]
    assert f["votos_sj"] == "VOTO CONJUNTO: ROSATTI, ROSENKRANTZ ; DISIDENCIA: LORENZETTI" and f["n_bloques_voto"] == "2"
    assert json.loads(f["votos_json"])[1] == {"tipo": "DISIDENCIA", "ministros": ["LORENZETTI"], "tipo_publico": "Disidencia", "pagina": 110}
    assert (f["camara_origen"], f["camara_origen_abrev"], f["objeto_juicio"]) == ("CAMARA NACIONAL DEL TRABAJO", "CNT", "DESPIDO")
    assert f["recus_excus"] == "MAQUEDA" and f["art16_ley48"] == "S" and f["destacado"] == "1"
    assert f["analisis_fecha_carga"] == "2025-03-19" and f["analisis_fecha_modificacion"] == "2025-03-20"
    assert filas[1]["votos_sj"] == "" and filas[1]["n_normas"] == "0" and filas[1]["materia_tema"] == ""
    assert "fallos 2 · sumarios 3" in salida and "materia_tema: 1 distintos · con arroba adelante 1" in salida


def test_sin_datos_de_personas_ni_texto_de_sumarios(tmp_path, monkeypatch, capsys):
    _, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    texto = (tmp_path / tf.SALIDA).read_text(encoding="utf-8")
    for s in (APE, NOM, COD, CUIL, MAIL, "ESCRIBIENTE", "Texto del sumario", "CARATULA INTERNA", "OBSERVACION LIBRE"):
        assert s not in texto and s not in salida, s
    assert "usuario" not in texto.lower() and "\r" not in texto


def test_cruce_con_el_corpus_mide_las_dos_llaves(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    assert (filas[0]["en_corpus"], filas[0]["en_corpus_pagina_fallo"], filas[0]["fallos_sj_misma_pagina"]) == ("1", "1", "1")
    assert (filas[1]["caso_id_canonico"], filas[1]["caso_id_pagina_fallo"]) == ("348_p250", "348_p245")
    assert (filas[1]["en_corpus"], filas[1]["en_corpus_pagina_fallo"]) == ("0", "1")           # une solo por paginaFallo
    assert "casos del corpus con par por pagina 1 · por paginaFallo 2 · solo por paginaFallo 1 · solo por pagina 0" in salida


def test_sin_corpus_y_sin_tocar_lo_que_lee(tmp_path, monkeypatch, capsys):
    _carpeta(tmp_path)
    antes = {p.name: p.read_bytes() for p in tmp_path.glob("sj_*_crudo.json")}
    filas, salida = _correr(tmp_path, monkeypatch, capsys, tmp_path / "no_existe.csv")
    assert filas[0]["en_corpus"] == "" and "Cruce con el corpus: no se hizo" in salida
    assert {p.name: p.read_bytes() for p in tmp_path.glob("sj_*_crudo.json")} == antes
