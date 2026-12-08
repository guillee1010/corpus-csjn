#!/usr/bin/env python3
"""
test_descargar_sjconsulta.py — H241 (M66)

La descarga nueva de sjconsulta (scripts/validacion/descargar_sjconsulta.py) no guarda datos de las personas
que cargan los registros. Este test arma registros crudos SINTÉTICOS con la forma que mostró el sondeo del
8/12/2026 (datos de persona en el sumario, en el análisis, en cada expediente del recibo, en cada voz y en
las tablas de valores), con una persona inventada, y comprueba:

  1. en el registro limpio no queda ninguna clave de persona ni ningún valor de la persona inventada
     (apellido, nombre, mail, CUIL, código de usuario), tampoco dentro de `sin_mapear`;
  2. no quedan las carátulas de más ni el texto libre de observaciones;
  3. los campos de la lista cerrada salen con su valor, y `an_votos` sigue sirviendo a cruce_sjconsulta.pos_sj;
  4. la cámara de origen se resuelve aunque el expediente venga completo en otro registro de la página;
  5. el candado corta si un registro limpio trae una clave de persona;
  6. cargar_mes y descargar de cruce_sjconsulta.py conservan sus valores por defecto (cache v03);
  7. el chequeo detecta un dato de persona plantado en la carpeta y la comparación con el cache v03 cuenta
     las diferencias.

No hace pedidos al sitio y no escribe dentro del repo. Es una prueba sobre datos sintéticos: orienta, no
reemplaza la corrida real en el disco del operador.

    python -m pytest scripts/tests/test_descargar_sjconsulta.py
"""
import inspect
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import cruce_sjconsulta as cx  # noqa: E402
import descargar_sjconsulta as ds  # noqa: E402

APE, NOM, MAIL, CUIL, COD = "ZZAPELLIDO", "ZZNOMBRE", "zz.persona@ejemplo.invalid", "27123456789", "SJC9999"
SECRETOS = (APE, NOM, MAIL, CUIL, COD, "CARATULA INTERNA", "OBSERVACION LIBRE")


def persona():
    return {"apellido": APE, "nombre": NOM, "cargo": "ESCRIBIENTE", "codigo": COD, "estado": "A", "id": 7,
            "intentos": 0, "mail": MAIL, "nombreUsuario": CUIL, "nombreUsuarioMigrado": None,
            "notificacion": False, "tieneToken": "N", "fechaCreacion": 1, "fechaModificacion": None}


def tabla(valor):
    return {"activo": "S", "codigoRelacion": 1, "codigoTabla": None, "codigoValor": 2, "fechaCreacionLong": 1,
            "fechaModLong": 2, "orden": None, "usuarioCreacion": COD, "usuarioMod": COD, "valor": valor,
            "visible": None}


def expediente(i):
    return {"id": i, "anioExpediente": 2020, "numeroExpediente": 123, "caratula": "CARATULA INTERNA",
            "camara": {"abreviatura": "CNT", "codigo": "CNT", "descripcion": "CAMARA NACIONAL DEL TRABAJO",
                       "descripcionLarga": "x", "estado": 1, "id": 3},
            "objetoJuicio": {"descripcion": "DESPIDO", "id": 9, "idMateria": 1, "tema": None},
            "oldIdentificadorExpediente": "X. 1. L.", "verificacionMesa": "S", "etiqueta": None,
            "letraExpediente": None, "tipoExpediente": None, "tomoExpediente": None}


def crudo(id_sumario, exp_completo=True, exp_id=500):
    entrada = {"etiqueta": None, "expediente": expediente(exp_id) if exp_completo else exp_id,
               "fechaCreacion": 1, "fechaModificacion": 2, "observaciones": "OBSERVACION LIBRE", "piezas": None,
               "recurso": {"claveRecurso": "RHE", "expediente": exp_id, "id": 1, "identificacionExpediente": "CNT 123/2020",
                           "tipoRecurso": {"codigo": "RHE", "descripcion": "RECURSO DE HECHO", "id": 1}},
               "urgente": None, "usuarioCreacion": persona(), "usuarioCreacionOld": COD,
               "usuarioModificacion": persona(), "usuarioModificacionOld": COD}
    return {
        "id": id_sumario, "idFallo": 900, "tomo": 348, "pagina": 100, "paginaFallo": 100, "anioFallo": 2025,
        "fechaString": "11/03/2025", "orden": 1, "autos": "A., B. c/ C. s/ despido", "caratulaWeb": "A., B. c/ C. s/ despido",
        "caratulaLex": "CARATULA INTERNA", "numeroExpediente": "CNT 123/2020", "sentenciaArbitraria": True,
        "inconstitucional": False, "holding": 1, "voces": "DESPIDO - ARBITRARIEDAD", "texto": "Texto del sumario.",
        "linkDocumento": "/sjconsulta/documentos/ver.html?id=1",
        "documentosDTO": [{"etiqueta": "x", "fecha": "11/03/2025", "id": 1, "link": "/x", "tipo": "F", "tipoDocumento": "FALLO"}],
        "citasRex": [], "obsMigra": "OBSERVACION LIBRE",
        "notas": [{"texto": "nota", "usuarioCreacion": persona(), "caratula": "CARATULA INTERNA"}],
        "referencias": [], "suplementos": [],
        "usuarioCreacion": persona(), "usuarioCreacionOld": None, "usuarioModificacion": persona(),
        "usuarioModificacionOld": None,
        "vocesSumario": [{"fechaCreacion": 1, "fechaModificacion": None, "orden": 1, "tipoVoz": tabla("DESPIDO"),
                          "usuarioCreacion": persona(), "usuarioModificacion": None}],
        "analisisDocumental": {
            "id": 77, "expediente": exp_id, "identificacionExpediente": "CNT 123/2020", "caratula": "CARATULA INTERNA",
            "caratulaFallo": "CARATULA INTERNA", "observaciones": "OBSERVACION LIBRE", "comentarios": "OBSERVACION LIBRE",
            "amicue_curie": "N", "art11Acordada4": "N", "articulo16Ley48": "S", "audPublica": "N", "cambiaJurisp": "N",
            "citaDoctrina": "N", "citaExtranjera": "N", "sentenciaModelo": "N", "inconstitucional": False, "chequeoVoto": "S",
            "competencia": tabla("APELADA"), "materiaSecretaria": tabla("LABORAL"), "materias": [tabla("LABORAL")],
            "sentidoPronunciamiento": tabla("DEJA SIN EFECTO"), "tipoRecurso": tabla("QUEJA"), "remision": tabla("DICTAMEN"),
            "cuestionesFederales": [{"fechaCreacion": 1, "fechaModificacion": 2, "tipoCuestionFederal": tabla("ARBITRARIEDAD"),
                                     "usuarioCreacion": COD, "usuarioModificacion": COD}],
            "referenciasNormativas": [{"norma": tabla("LEY"), "numeroNorma": 20744, "articulo": "245", "inciso": None,
                                       "apartado": None, "parrafo": None, "anioNorma": None, "denominacion": None,
                                       "emisor": None, "jurisdiccion": None, "inconstitucional": "N",
                                       "controlConstitucional": None, "interno": 1, "fechaCreacion": 1,
                                       "fechaModificacion": 2, "usuarioCreacion": COD, "usuarioModificacion": COD}],
            "voces": [{"fechaCreacion": 1, "fechaModificacion": 2, "orden": 1, "tipoVoz": tabla("DESPIDO"),
                       "usuarioCreacion": COD, "usuarioModificacion": COD}],
            "votosAnalisisDocumental": [
                {"id": 1, "nroPagina": 100, "tipoVoto": {"descripcion": "VOTO CONJUNTO", "descripcionPublica": "Mayoría", "id": 1},
                 "ministros": [{"activo": "S", "codigoRelacion": None, "descripcion": "ROSATTI", "descripcionVacia": "", "id": 1,
                                "orden": 1, "tipo": "M", "tipoMinistro": "TITULAR"},
                               {"activo": "S", "codigoRelacion": None, "descripcion": "ROSENKRANTZ", "descripcionVacia": "",
                                "id": 2, "orden": 2, "tipo": "M", "tipoMinistro": "TITULAR"}]},
                {"id": 2, "nroPagina": 110, "tipoVoto": {"descripcion": "DISIDENCIA", "descripcionPublica": "Disidencia", "id": 2},
                 "ministros": [{"activo": "S", "codigoRelacion": None, "descripcion": "LORENZETTI", "descripcionVacia": "",
                                "id": 3, "orden": 3, "tipo": "M", "tipoMinistro": "TITULAR"}]}],
            "falloDestacado": {"titulo": "Título", "relevancia": 2, "esNovedad": True, "usuarioCreacion": 7,
                               "usuarioModificacion": 7, "resumen": {"resumen": "x"}},
            "recusExcus": [{"ministro": {"descripcion": "MAQUEDA"}, "tipo": "EXCUSACION", "usuarioCreacion": persona()}],
            "formulas": [], "enlaces": [], "votosSumario": [],
            "recursoExpediente": {"claveRecurso": "RHE", "expediente": exp_id, "id": 1, "identificacionExpediente": "CNT 123/2020",
                                  "tipoRecurso": {"codigo": "RHE", "descripcion": "RECURSO DE HECHO", "id": 1}},
            "reciboEntrada": {"codigoUsuario": COD, "fecha": 1, "fechaLong": 1, "fechaString": "20/03/2025", "id": 1,
                              "observaciones": "OBSERVACION LIBRE", "reciboEntradaExpedientes": [entrada],
                              "secretaria": {"activo": "S", "codigoRelacion": 1, "descripcion": "SECRETARIA JUDICIAL N 6",
                                             "descripcionVacia": "", "descripcionWeb": "Laboral", "id": 6, "orden": 6, "tipo": "S"}},
            "usuarioControl": None, "usuarioControlOld": None, "usuarioCreacion": persona(), "usuarioCreacionOld": None,
            "usuarioModificacion": persona(), "usuarioModificacionOld": None}}


def test_no_queda_ningun_dato_de_persona():
    limpios = ds.limpiar_pagina([crudo(1), crudo(2, exp_completo=False)])
    assert len(limpios) == 2
    texto = json.dumps(limpios, ensure_ascii=False)
    for s in SECRETOS:
        assert s not in texto, s
    assert not [c for r in limpios for c in ds.claves_persona(r)]


def test_lista_cerrada_y_compatibilidad_con_el_cruce():
    r = ds.limpiar_pagina([crudo(1)])[0]
    assert (r["id_sumario"], r["id_fallo"], r["tomo"], r["pagina"], r["fecha"]) == (1, 900, 348, 100, "11/03/2025")
    assert r["autos"] == r["caratula_web"] == "A., B. c/ C. s/ despido"
    assert r["an_secretaria"] == "SECRETARIA JUDICIAL N 6" and r["an_fecha_entrada"] == "20/03/2025"
    assert (r["an_sentido"], r["an_tipo_recurso"], r["an_materia"]) == ("DEJA SIN EFECTO", "QUEJA", "LABORAL")
    assert r["an_cuestiones_federales"] == ["ARBITRARIEDAD"] and r["an_competencia"] == "APELADA"
    assert r["an_normas"][0]["norma"] == "LEY" and r["an_normas"][0]["numero"] == 20744 and r["an_normas"][0]["articulo"] == "245"
    assert r["an_marcas"]["art16_ley48"] == "S" and r["an_destacado"] is True
    assert r["an_votos"][0]["pagina"] == 100 and r["an_votos"][0]["ministros_tipo"] == ["TITULAR", "TITULAR"]
    assert cx.pos_sj(r["an_votos"]) == {"ROSATTI": "mayoria", "ROSENKRANTZ": "mayoria", "LORENZETTI": "disidencia"}
    # sin_mapear: entra saneado (sin persona, sin carátula) y conserva lo demás
    assert r["sin_mapear"]["notas"] == [{"texto": "nota"}]
    assert r["sin_mapear"]["an.recusExcus"] == [{"ministro": {"descripcion": "MAQUEDA"}, "tipo": "EXCUSACION"}]
    assert "an.formulas" not in r["sin_mapear"]


def test_camara_de_origen_desde_otro_registro_de_la_pagina():
    a, b = ds.limpiar_pagina([crudo(1), crudo(2, exp_completo=False)])
    esperado = {"camara": "CAMARA NACIONAL DEL TRABAJO", "camara_abrev": "CNT", "camara_codigo": "CNT",
                "objeto_juicio": "DESPIDO", "anio": 2020, "numero": 123}
    assert a["an_origen"] == esperado and b["an_origen"] == esperado
    assert ds.limpiar_pagina([crudo(3, exp_completo=False)])[0]["an_origen"] is None


def test_el_candado_corta(monkeypatch):
    monkeypatch.setattr(ds, "limpiar_v04", lambda r, e=None: {"id_sumario": 1, "x": {"usuarioCreacion": "SJC1"}})
    with pytest.raises(RuntimeError, match="candado"):
        ds.limpiar_pagina([crudo(1)])


def test_cruce_sjconsulta_conserva_sus_valores_por_defecto():
    p = inspect.signature(cx.cargar_mes).parameters
    assert (p["limpiar_pagina"].default, p["sufijo"].default, p["carpeta"].default) == (None, "v03", None)
    assert inspect.signature(cx.descargar).parameters["limpiar_pagina"].default is None


def test_cargar_mes_graba_en_la_carpeta_nueva_y_retoma(tmp_path, monkeypatch):
    llamadas = []
    def falsa(anio, mes, d1=1, d2=None, limpiar_pagina=None):
        llamadas.append((anio, mes)); return limpiar_pagina([crudo(1), crudo(2, exp_completo=False)])
    monkeypatch.setattr(cx, "descargar", falsa)
    regs = cx.cargar_mes(2025, 3, limpiar_pagina=ds.limpiar_pagina, sufijo=ds.SUFIJO, carpeta=tmp_path)
    assert len(regs) == 2 and (tmp_path / "sj_202503_v04.json").exists()
    cx.cargar_mes(2025, 3, limpiar_pagina=ds.limpiar_pagina, sufijo=ds.SUFIJO, carpeta=tmp_path)
    assert llamadas == [(2025, 3)]   # la segunda vez lee el archivo, no vuelve a pedir


def _viejo(tmp_path, cambios=None):
    """Un mes del cache v03, con la capa funcionarial de la persona inventada."""
    v = tmp_path / "viejo"; v.mkdir()
    regs = [cx.limpiar(crudo(1)), cx.limpiar(crudo(2))]
    for i, campo, valor in cambios or []: regs[i][campo] = valor
    (v / "sj_202503_v03.json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")
    return v


def test_chequeo_limpio_y_comparacion_sin_diferencias(tmp_path):
    n = tmp_path / "nuevo"; n.mkdir()
    (n / "sj_202503_v04.json").write_text(json.dumps(ds.limpiar_pagina([crudo(1), crudo(2)]), ensure_ascii=False), encoding="utf-8")
    lineas, limpio = ds.chequear(n, _viejo(tmp_path))
    informe = "\n".join(lineas)
    assert limpio and "A1. claves de persona: 0" in informe and "(1 códigos): 0" in informe
    assert "campos distintos en los sumarios comunes (campo: sumarios): ninguno" in informe
    assert "meses con alguna diferencia: 0" in informe
    for s in SECRETOS: assert s not in informe   # el informe no imprime valores


def test_chequeo_detecta_dato_plantado_y_diferencias(tmp_path):
    n = tmp_path / "nuevo"; n.mkdir()
    regs = ds.limpiar_pagina([crudo(1), crudo(2)])
    regs[0]["texto"] = f"cargado por {COD}, {APE} {NOM} <{MAIL}> cuil {CUIL}"
    (n / "sj_202503_v04.json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")
    lineas, limpio = ds.chequear(n, _viejo(tmp_path, cambios=[(1, "an_sentido", "CONFIRMA")]))
    informe = "\n".join(lineas)
    assert not limpio
    assert "A2. valores con arroba: 1 {'texto': 1}" in informe
    assert "A3. valores con un número con forma de CUIL: 1 {'texto': 1}" in informe
    assert "(1 códigos): 1 {'texto': 1}" in informe and "(1 personas): 1 {'texto': 1}" in informe
    assert "'texto': 1" in informe.split("campos distintos")[1] and "'an_sentido': 1" in informe.split("campos distintos")[1]
    for s in (APE, NOM, MAIL, CUIL, COD): assert s not in informe
