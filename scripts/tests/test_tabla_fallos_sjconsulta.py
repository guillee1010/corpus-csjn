#!/usr/bin/env python3
"""
test_tabla_fallos_sjconsulta.py — H241 (M66)

scripts/analisis/tabla_fallos_sjconsulta.py arma una fila por fallo de sjconsulta desde la descarga de
registro entero. Con los registros sintéticos de test_descargar_sjconsulta.py (una persona inventada en
todos los niveles) comprueba:

  1. una fila por fallo, con la cantidad de sumarios y las marcas agregadas sobre todos sus sumarios;
  2. los campos del análisis salen con su valor (secretaría, sentido, materias, cuestiones federales, normas,
     votos por bloque, prefijo del expediente, excusaciones, materia del catálogo viejo con su arroba);
  3. (v0.2) los sumarios sin análisis se agrupan por documento y expediente en una sola fila, con tomo y
     página del documento y los votos por ministro del expediente;
  4. (v0.2) los votos por ministro de un fallo con análisis salen de votosSumario, sin repetir;
  5. en el CSV y en el resumen no hay ningún dato de la persona inventada ni el texto de los sumarios;
  6. el cruce con el corpus cuenta los casos con par, los que solo lo tienen en sumarios sin análisis y los que
     tienen votos de SJ;
  7. no modifica los archivos que lee y escribe con fin de línea Unix.

Datos sintéticos, sin red y sin escribir en el repo: orienta, no reemplaza la corrida en el disco del operador.

    python -m pytest scripts/tests/test_tabla_fallos_sjconsulta.py
"""
import csv
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import descargar_sjconsulta as ds  # noqa: E402
import tabla_fallos_sjconsulta as tf  # noqa: E402
from test_descargar_sjconsulta import APE, COD, CUIL, MAIL, NOM, crudo, persona, tabla  # noqa: E402


def ministro(nombre):
    return {"activo": "S", "codigoRelacion": None, "descripcion": nombre, "descripcionVacia": "", "id": 1, "orden": 1,
            "tipo": "M", "tipoMinistro": "TITULAR"}


def sin_analisis(id_sumario, doc=70, exp=80):
    """Un sumario viejo: sin idFallo ni análisis, con documento y expediente propios."""
    return {"id": id_sumario, "idFallo": None, "analisisDocumental": None, "anioFallo": None, "tomo": None, "pagina": None,
            "paginaFallo": None, "fechaString": "07/02/2006", "fechaCreacion": 201511111615, "fechaModificacion": None,
            "autos": "X. c/ Y. s/ amparo", "caratulaWeb": "X. c/ Y. s/ amparo", "numeroExpediente": "X. 12. XLI.",
            "sentenciaArbitraria": False, "inconstitucional": False, "voces": "AMPARO", "texto": "Texto del sumario viejo.",
            "linkDocumento": "/sjconsulta/documentos/ver.html?id=70", "documentosDTO": None, "citasRex": [], "notas": [],
            "referencias": [], "vocesSumario": [{"orden": 1, "tipoVoz": tabla("AMPARO"), "usuarioCreacion": persona()}],
            "usuarioCreacion": None, "usuarioCreacionOld": COD,
            "documentoSumario": {"id": doc, "fecha": 1139270400000, "tomo": 329, "pagina": 5, "pdf": "x.pdf", "tipo": "F", "titulo": "t"},
            "expedienteSumario": {"id": exp, "caratula": "X. c/ Y. s/ amparo", "numero": "X. 12. XLI.",
                                  "votos": [{"id": 1, "ministro": ministro("PETRACCHI"), "tipo": "MAYORIA"},
                                            {"id": 2, "ministro": ministro("FAYT"), "tipo": "DISIDENCIA"}]}}


def _carpeta(tmp_path):
    """Febrero de 2006: tres sumarios sin análisis (dos del mismo fallo y uno de otro). Marzo y abril de 2025:
    el fallo 900 con dos sumarios y el fallo 901 con uno."""
    a, b, c = crudo(1), crudo(2, exp_completo=False), crudo(3)
    b["sentenciaArbitraria"], b["inconstitucional"] = False, True
    b["vocesSumario"][0]["tipoVoz"] = tabla("ARBITRARIEDAD")
    b["referencias"] = [{"id": 1, "link": "/x", "observaciones": None, "analisisRefiereASumario": {"id": 5}}]
    b["votos"] = {"idSumario": 2, "mayoria": "ROSATTI", "voto": "", "disidencia": "", "abstencion": ""}
    a["analisisDocumental"]["materia"] = tabla("@REGIMEN IMPOSITIVO")
    a["analisisDocumental"]["tipoAccion"] = tabla("AMPARO")
    a["analisisDocumental"]["formulas"] = [{"tipoFormula": tabla("ART. 280"), "usuarioCreacion": COD}]
    a["analisisDocumental"]["stringMayoria"] = "ROSATTI - ROSENKRANTZ"
    a["alias"] = "CASO CORTO"
    c.update(idFallo=901, pagina=250, paginaFallo=245, fechaString="02/04/2025", sentenciaArbitraria=False)
    c["analisisDocumental"].update(id=78, votosAnalisisDocumental=[], referenciasNormativas=[], recusExcus=[])
    c["analisisDocumental"]["votosSumario"] = [
        {"expediente": 500, "ministro": ministro("HIGHTON"), "tipo": "MAYORIA", "fechaCreacion": 1, "fechaModificacion": None,
         "reciboDeEntrada": {"codigoUsuario": COD, "id": 1}},
        {"expediente": 500, "ministro": ministro("HIGHTON"), "tipo": "MAYORIA", "fechaCreacion": 1, "fechaModificacion": None,
         "reciboDeEntrada": {"codigoUsuario": COD, "id": 1}},
        {"expediente": 500, "ministro": ministro("ARGIBAY"), "tipo": "VOTO", "fechaCreacion": 1, "fechaModificacion": None,
         "reciboDeEntrada": {"codigoUsuario": COD, "id": 1}}]
    viejos = [sin_analisis(11), sin_analisis(12), sin_analisis(13, doc=71, exp=81)]
    viejos[2]["documentoSumario"].update(tomo=329, pagina=40)
    escribe = lambda nombre, regs: (tmp_path / nombre).write_text(json.dumps(ds.limpiar_pagina(regs), ensure_ascii=False), encoding="utf-8")
    escribe("sj_200602_crudo.json", viejos); escribe("sj_202503_crudo.json", [a, b]); escribe("sj_202504_crudo.json", [c])
    casos = tmp_path / "casos.csv"
    casos.write_text("caso_id_canonico,tomo\n329_p5,329\n329_p77,329\n348_p100,348\n348_p250,348\n348_p999,348\n", encoding="utf-8")
    return casos


def _correr(tmp_path, monkeypatch, capsys, casos):
    monkeypatch.setattr(sys, "argv", ["x", "--cache", str(tmp_path), "--casos", str(casos)])
    assert tf.main() == 0
    with (tmp_path / tf.SALIDA).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh)), capsys.readouterr().out


def test_una_fila_por_fallo_con_sus_campos(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    assert [f["tipo_registro"] for f in filas] == ["sumarios_sin_analisis", "sumarios_sin_analisis", "fallo", "fallo"]
    assert list(filas[0]) == tf.COLUMNAS
    f = filas[2]
    assert (f["id_fallo_sj"], f["n_sumarios"], f["sentencia_arbitraria"], f["inconstitucional"]) == ("900", "2", "1", "1")
    assert f["voces_sumarios"] == "DESPIDO | ARBITRARIEDAD" and f["n_referencias"] == "1" and f["n_sumarios_con_votos"] == "1"
    assert (f["caso_id_canonico"], f["tomo"], f["pagina"], f["fecha"], f["anio"]) == ("348_p100", "348", "100", "11/03/2025", "2025")
    assert f["secretaria"] == "SECRETARIA JUDICIAL N 6" and f["secretaria_web"] == "Laboral" and f["fecha_entrada_sj"] == "20/03/2025"
    assert (f["sentido"], f["tipo_recurso"], f["materia_sj"], f["materias_sj"]) == ("DEJA SIN EFECTO", "QUEJA", "LABORAL", "LABORAL")
    assert (f["materia_tema"], f["tipo_accion"], f["formulas"], f["alias"]) == ("@REGIMEN IMPOSITIVO", "AMPARO", "ART. 280", "CASO CORTO")
    assert f["cuestiones_federales"] == "ARBITRARIEDAD" and f["competencia"] == "APELADA" and f["remision"] == "DICTAMEN"
    assert json.loads(f["normas_json"]) == [{"norma": "LEY", "numero": 20744, "articulo": "245", "inconstitucional": "N", "interno": 1}]
    assert f["votos_sj"] == "VOTO CONJUNTO: ROSATTI, ROSENKRANTZ ; DISIDENCIA: LORENZETTI" and f["n_bloques_voto"] == "2"
    assert json.loads(f["votos_json"])[1] == {"tipo": "DISIDENCIA", "ministros": ["LORENZETTI"], "tipo_publico": "Disidencia", "pagina": 110}
    assert (f["votos_fuente"], f["n_votos_ministro"], f["texto_mayoria"]) == ("bloques", "0", "ROSATTI - ROSENKRANTZ")
    assert (f["expediente_fuero"], f["expediente_fuero_abrev"], f["objeto_juicio"]) == ("CAMARA NACIONAL DEL TRABAJO", "CNT", "DESPIDO")
    assert f["recus_excus"] == "MAQUEDA" and f["art16_ley48"] == "S" and f["destacado"] == "1" and f["id_expediente_sj"] == "500"
    assert f["analisis_fecha_carga"] == "2025-03-19" and f["analisis_fecha_modificacion"] == "2025-03-20"
    assert "filas 4 {'sumarios_sin_analisis': 2, 'fallo': 2} · sumarios 6" in salida
    assert "materia_tema: 1 distintos · con arroba adelante 1" in salida
    assert (tmp_path / "resumen_fallos_sjconsulta.txt").read_text(encoding="utf-8").startswith("tabla_fallos_sjconsulta v")


def test_fecha_de_carga_como_la_manda_el_sitio():
    # valores del sitio: fallo de junio de 2010 y fallos de septiembre de 2020 (la forma corta)
    assert tf.fecha(201206030133) == "2012-06-03"
    assert tf.fecha(202503272359) == "2025-03-27"      # hora del sitio, sin correr el día
    assert tf.fecha(20210625) == "2021-06-25"
    assert tf.fecha(None) == ""


@pytest.mark.parametrize("n", [1742428800000, 1, 209913450000, "201206030133", True])
def test_fecha_de_carga_con_otra_forma_frena(n):
    with pytest.raises(ValueError):
        tf.fecha(n)


def test_sumarios_sin_analisis_se_agrupan_por_documento_y_expediente(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    v = filas[0]
    assert (v["n_sumarios"], v["id_fallo_sj"], v["id_documento_sj"], v["id_expediente_sj"]) == ("2", "", "70", "80")
    assert (v["caso_id_canonico"], v["tomo"], v["pagina"], v["anio"]) == ("329_p5", "329", "5", "2006")     # del documento
    assert v["autos"] == "X. c/ Y. s/ amparo" and v["secretaria"] == "" and v["sentido"] == ""
    assert v["votos_ministro_fuente"] == "expedienteSumario" and v["votos_fuente"] == "por_ministro"
    assert json.loads(v["votos_ministro_json"]) == [{"ministro": "PETRACCHI", "tipo": "MAYORIA"}, {"ministro": "FAYT", "tipo": "DISIDENCIA"}]
    assert (filas[1]["n_sumarios"], filas[1]["caso_id_canonico"], filas[1]["id_documento_sj"]) == ("1", "329_p40", "71")
    assert "expedienteSumario: 2 filas · votos por fila {2: 2}" in salida
    assert "tipos (tipo: votos): {'MAYORIA': 2, 'DISIDENCIA': 2}" in salida


def test_votos_por_ministro_de_un_fallo_con_analisis(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    f = filas[3]
    assert (f["id_fallo_sj"], f["votos_ministro_fuente"], f["n_votos_ministro"], f["votos_fuente"]) == ("901", "votosSumario", "2", "por_ministro")
    assert json.loads(f["votos_ministro_json"]) == [{"ministro": "HIGHTON", "tipo": "MAYORIA"}, {"ministro": "ARGIBAY", "tipo": "VOTO"}]
    assert f["votos_sj"] == "" and f["n_normas"] == "0" and f["materia_tema"] == ""
    assert "2006 2/0/2/2/0 · 2025 2/1/1/2/0" in salida          # filas / bloques / por ministro / alguno / sin votos


def test_sin_datos_de_personas_ni_texto_de_sumarios(tmp_path, monkeypatch, capsys):
    _, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    texto = (tmp_path / tf.SALIDA).read_text(encoding="utf-8")
    for s in (APE, NOM, COD, CUIL, MAIL, "ESCRIBIENTE", "Texto del sumario", "CARATULA INTERNA", "OBSERVACION LIBRE"):
        assert s not in texto and s not in salida, s
    assert "usuario" not in texto.lower() and "\r" not in texto


def test_cruce_con_el_corpus(tmp_path, monkeypatch, capsys):
    filas, salida = _correr(tmp_path, monkeypatch, capsys, _carpeta(tmp_path))
    assert [f["en_corpus"] for f in filas] == ["1", "0", "1", "1"]
    assert "Cruce con el corpus (5 casos): con par 3 · con par en un fallo con análisis 2 · solo en sumarios sin análisis 1 · sin par 2" in salida
    assert "casos del corpus con votos de SJ: 3 (por bloques 1 · por ministro 2 · las dos 0)" in salida
    assert "por tomo (casos del corpus / sin par / con votos de SJ): 329 2/1/1 · 348 3/1/2" in salida


def test_sin_corpus_y_sin_tocar_lo_que_lee(tmp_path, monkeypatch, capsys):
    _carpeta(tmp_path)
    antes = {p.name: p.read_bytes() for p in tmp_path.glob("sj_*_crudo.json")}
    filas, salida = _correr(tmp_path, monkeypatch, capsys, tmp_path / "no_existe.csv")
    assert filas[0]["en_corpus"] == "" and "Cruce con el corpus: no se hizo" in salida
    assert {p.name: p.read_bytes() for p in tmp_path.glob("sj_*_crudo.json")} == antes


def test_fecha_de_solo_el_anio(tmp_path, monkeypatch, capsys):
    """(v0.7, H286) El sitio manda solo el año en muchos fallos viejos: `anio` sale igual y la fila va en su año."""
    casos = _carpeta(tmp_path)
    regs = [sin_analisis(31, doc=91, exp=95), sin_analisis(32, doc=92, exp=96), sin_analisis(33, doc=93, exp=97)]
    for r, f in zip(regs, ("1950", "27/09/1864", "1864")): r["fechaString"] = f
    (tmp_path / "sj_186401_crudo.json").write_text(json.dumps(ds.limpiar_pagina(regs), ensure_ascii=False), encoding="utf-8")
    filas, _ = _correr(tmp_path, monkeypatch, capsys, casos)
    assert [(f["fecha"], f["anio"]) for f in filas[:3]] == [("1864", "1864"), ("27/09/1864", "1864"), ("1950", "1950")]
