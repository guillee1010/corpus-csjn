#!/usr/bin/env python3
"""
test_descargar_sjconsulta.py — H241 (M66)

La descarga nueva de sjconsulta (scripts/validacion/descargar_sjconsulta.py v0.2) guarda el registro entero
del sitio, con la capa funcionarial, y deja afuera solo el CUIL, el mail y los datos de la cuenta de cada
empleado. Este test arma registros crudos SINTÉTICOS con la forma que mostró el sondeo del 8/12/2026, con
una persona inventada, y comprueba:

  1. lo que se graba es el registro crudo menos exactamente esas claves: no queda el CUIL ni el mail en
     ningún nivel, y queda todo lo demás (nombre, cargo y código de quien cargó, fechas de carga, las
     carátulas, los expedientes del recibo, el texto libre, las excusaciones);
  2. `aplanar` da los campos de la v0.3 con sus nombres y los nuevos, no lee datos de personas, y `an_votos`
     sigue sirviendo a cruce_sjconsulta.pos_sj;
  3. la cámara de origen se resuelve aunque el expediente venga completo en otro registro de la página;
  4. `sin_personas` deja una copia sin la capa funcionarial;
  5. el candado corta si un registro trae una clave de CUIL, mail o cuenta;
  6. cargar_mes y descargar de cruce_sjconsulta.py conservan sus valores por defecto (cache v03, indent 1);
  7. cargar_mes graba en la carpeta nueva, en JSON compacto, y retoma sin volver a pedir;
  8. el chequeo no imprime valores, detecta un CUIL y un mail plantados y cuenta las diferencias con el v03.
  9. (v0.3) un valor que es una dirección de mail no se guarda en ninguna clave, ni un valor con arroba bajo
     una clave de usuario; un texto que solo menciona un mail se guarda y lo informa el chequeo;
 10. (v0.3) --resanear aplica la regla a los archivos ya grabados, no toca los que no cambian y es idempotente.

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
FUERA = {"nombreUsuario", "nombreUsuarioMigrado", "mail", "intentos", "tieneToken"}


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
        "linkDocumento": "/sjconsulta/documentos/ver.html?id=1", "fechaCreacion": 1741651200000, "fechaModificacion": None,
        "documentosDTO": [{"etiqueta": "x", "fecha": "11/03/2025", "id": 1, "link": "/x", "tipo": "F", "tipoDocumento": "FALLO"}],
        "citasRex": [], "obsMigra": None,
        "notas": [{"texto": "nota", "usuarioCreacion": persona()}], "referencias": [], "suplementos": [],
        "usuarioCreacion": persona(), "usuarioCreacionOld": None, "usuarioModificacion": persona(),
        "usuarioModificacionOld": None,
        "vocesSumario": [{"fechaCreacion": 1, "fechaModificacion": None, "orden": 1, "tipoVoz": tabla("DESPIDO"),
                          "usuarioCreacion": persona(), "usuarioModificacion": None}],
        "analisisDocumental": {
            "id": 77, "expediente": exp_id, "identificacionExpediente": "CNT 123/2020", "caratula": "CARATULA INTERNA",
            "caratulaFallo": None, "observaciones": "OBSERVACION LIBRE", "comentarios": None,
            "fechaCreacion": 1742428800000, "fechaModificacion": 1742515200000,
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
                               "usuarioModificacion": 7, "resumen": {"resumen": "Resumen del destacado"}},
            "recusExcus": [{"ministro": {"descripcion": "MAQUEDA"}, "tipo": "EXCUSACION", "usuarioCreacion": COD}],
            "formulas": [], "enlaces": [], "votosSumario": [],
            "recursoExpediente": {"claveRecurso": "RHE", "expediente": exp_id, "id": 1, "identificacionExpediente": "CNT 123/2020",
                                  "tipoRecurso": {"codigo": "RHE", "descripcion": "RECURSO DE HECHO", "id": 1}},
            "reciboEntrada": {"codigoUsuario": COD, "fecha": 1, "fechaLong": 1, "fechaString": "20/03/2025", "id": 1,
                              "observaciones": None, "reciboEntradaExpedientes": [entrada],
                              "secretaria": {"activo": "S", "codigoRelacion": 1, "descripcion": "SECRETARIA JUDICIAL N 6",
                                             "descripcionVacia": "", "descripcionWeb": "Laboral", "id": 6, "orden": 6, "tipo": "S"}},
            "usuarioControl": None, "usuarioControlOld": None, "usuarioCreacion": persona(), "usuarioCreacionOld": None,
            "usuarioModificacion": persona(), "usuarioModificacionOld": None}}


def sin_claves(o, fuera):
    """Referencia independiente: el mismo objeto sin las claves de `fuera`, en cualquier nivel."""
    if isinstance(o, dict): return {k: sin_claves(v, fuera) for k, v in o.items() if k not in fuera}
    if isinstance(o, list): return [sin_claves(x, fuera) for x in o]
    return o


def test_se_graba_el_registro_entero_menos_cuil_mail_y_cuenta():
    c = crudo(1)
    reg = ds.limpiar_pagina([c])[0]
    assert reg["id_sumario"] == 1 and set(reg) == {"id_sumario", "an_origen", "crudo"}
    assert reg["crudo"] == sin_claves(c, FUERA)          # nada más que esas claves quedó afuera
    texto = json.dumps(reg, ensure_ascii=False)
    assert CUIL not in texto and MAIL not in texto
    assert not list(ds.claves_quitar(reg))
    # queda todo lo demás: capa funcionarial, fechas de carga, carátulas, recibo, texto libre, excusaciones
    a = reg["crudo"]["analisisDocumental"]
    assert a["usuarioCreacion"] == {"apellido": APE, "nombre": NOM, "cargo": "ESCRIBIENTE", "codigo": COD, "estado": "A",
                                    "id": 7, "notificacion": False, "fechaCreacion": 1, "fechaModificacion": None}
    assert a["reciboEntrada"]["codigoUsuario"] == COD and a["fechaCreacion"] == 1742428800000
    assert reg["crudo"]["caratulaLex"] == "CARATULA INTERNA" and a["observaciones"] == "OBSERVACION LIBRE"
    assert a["reciboEntrada"]["reciboEntradaExpedientes"][0]["expediente"]["caratula"] == "CARATULA INTERNA"
    assert a["recusExcus"][0]["tipo"] == "EXCUSACION" and a["falloDestacado"]["resumen"]["resumen"] == "Resumen del destacado"


def test_valor_con_forma_de_cuil_bajo_clave_de_usuario_no_se_guarda():
    c = crudo(1); c["analisisDocumental"]["voces"][0]["usuarioCreacion"] = "27-12345678-9"
    reg = ds.limpiar_pagina([c])[0]
    assert "usuarioCreacion" not in reg["crudo"]["analisisDocumental"]["voces"][0]
    assert reg["crudo"]["analisisDocumental"]["voces"][0]["usuarioModificacion"] == COD


def test_aplanar_da_los_campos_y_sirve_al_cruce():
    f = ds.aplanar(ds.limpiar_pagina([crudo(1)])[0])
    assert (f["id_sumario"], f["id_fallo"], f["tomo"], f["pagina"], f["fecha"]) == (1, 900, 348, 100, "11/03/2025")
    assert f["autos"] == f["caratula_web"] == "A., B. c/ C. s/ despido"
    assert f["an_secretaria"] == "SECRETARIA JUDICIAL N 6" and f["an_fecha_entrada"] == "20/03/2025"
    assert (f["an_sentido"], f["an_tipo_recurso"], f["an_materia"]) == ("DEJA SIN EFECTO", "QUEJA", "LABORAL")
    assert f["an_cuestiones_federales"] == ["ARBITRARIEDAD"] and f["an_competencia"] == "APELADA"
    assert f["an_normas"][0]["norma"] == "LEY" and f["an_normas"][0]["numero"] == 20744 and f["an_normas"][0]["articulo"] == "245"
    assert f["an_marcas"]["art16_ley48"] == "S" and f["an_destacado"] is True
    assert f["an_fecha_carga"] == 1742428800000 and f["fecha_carga"] == 1741651200000
    assert f["an_votos"][0]["pagina"] == 100 and f["an_votos"][0]["ministros_tipo"] == ["TITULAR", "TITULAR"]
    assert cx.pos_sj(f["an_votos"]) == {"ROSATTI": "mayoria", "ROSENKRANTZ": "mayoria", "LORENZETTI": "disidencia"}
    plano = json.dumps(f, ensure_ascii=False)
    for s in (APE, NOM, COD, CUIL, MAIL): assert s not in plano     # la vista no trae a nadie


def test_camara_de_origen_desde_otro_registro_de_la_pagina():
    a, b = ds.limpiar_pagina([crudo(1), crudo(2, exp_completo=False)])
    esperado = {"camara": "CAMARA NACIONAL DEL TRABAJO", "camara_abrev": "CNT", "camara_codigo": "CNT",
                "objeto_juicio": "DESPIDO", "anio": 2020, "numero": 123}
    assert a["an_origen"] == esperado and b["an_origen"] == esperado
    assert ds.aplanar(b)["an_origen"] == esperado
    assert ds.limpiar_pagina([crudo(3, exp_completo=False)])[0]["an_origen"] is None


def test_sin_personas_deja_una_copia_sin_la_capa_funcionarial():
    reg = ds.limpiar_pagina([crudo(1)])[0]
    copia = ds.sin_personas(reg)
    texto = json.dumps(copia, ensure_ascii=False)
    for s in (APE, NOM, COD): assert s not in texto
    assert "usuario" not in texto.lower()
    assert copia["crudo"]["texto"] == "Texto del sumario." and copia["crudo"]["analisisDocumental"]["recusExcus"][0]["tipo"] == "EXCUSACION"
    assert APE in json.dumps(reg, ensure_ascii=False)     # el registro grabado no cambió


def test_el_candado_corta(monkeypatch):
    monkeypatch.setattr(ds, "guardar", lambda o, clave="": {"id": 1, "x": {"nombreUsuario": CUIL}})
    with pytest.raises(RuntimeError, match="candado"):
        ds.limpiar_pagina([crudo(1)])


def test_cruce_sjconsulta_conserva_sus_valores_por_defecto():
    p = inspect.signature(cx.cargar_mes).parameters
    assert (p["limpiar_pagina"].default, p["sufijo"].default, p["carpeta"].default, p["indent"].default) == (None, "v03", None, 1)
    assert inspect.signature(cx.descargar).parameters["limpiar_pagina"].default is None


def test_cargar_mes_graba_compacto_en_la_carpeta_nueva_y_retoma(tmp_path, monkeypatch):
    llamadas = []
    def falsa(anio, mes, d1=1, d2=None, limpiar_pagina=None):
        llamadas.append((anio, mes)); return limpiar_pagina([crudo(1), crudo(2, exp_completo=False)])
    monkeypatch.setattr(cx, "descargar", falsa)
    args = dict(limpiar_pagina=ds.limpiar_pagina, sufijo=ds.SUFIJO, carpeta=tmp_path, indent=None)
    regs = cx.cargar_mes(2025, 3, **args)
    archivo = tmp_path / "sj_202503_crudo.json"
    assert len(regs) == 2 and archivo.exists() and "\n" not in archivo.read_text(encoding="utf-8")
    assert cx.cargar_mes(2025, 3, **args) == regs
    assert llamadas == [(2025, 3)]   # la segunda vez lee el archivo, no vuelve a pedir


def _viejo(tmp_path, cambios=None):
    """Un mes del cache v03, con la capa funcionarial de la persona inventada."""
    v = tmp_path / "viejo"; v.mkdir()
    regs = [cx.limpiar(crudo(1)), cx.limpiar(crudo(2))]
    for i, campo, valor in cambios or []: regs[i][campo] = valor
    (v / "sj_202503_v03.json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")
    return v


def test_chequeo_bien_y_comparacion_sin_diferencias(tmp_path):
    n = tmp_path / "nuevo"; n.mkdir()
    (n / "sj_202503_crudo.json").write_text(json.dumps(ds.limpiar_pagina([crudo(1), crudo(2)]), ensure_ascii=False), encoding="utf-8")
    (n / "sj_202501_v04.json").write_text("[]", encoding="utf-8")   # resto de la v0.1
    lineas, bien = ds.chequear(n, _viejo(tmp_path))
    informe = "\n".join(lineas)
    assert bien and "A1. claves de CUIL, mail o cuenta: 0" in informe and "A2. valores con arroba (campo: cuántos): 0" in informe
    assert "AVISO: hay 1 archivos sj_*_v04.json de la v0.1" in informe
    assert "meses 1 (202503 a 202503) · sumarios 2 · fallos 1" in informe
    assert "'analisis.caratula distinta': 2, 'autos igual': 2, 'caratulaLex distinta': 2" in informe
    assert "con cámara de origen 1" in informe
    assert "an.recusExcus: 2 ['ministro', 'tipo', 'usuarioCreacion']" in informe and "an.observaciones: 2 []" in informe
    assert "campos distintos en los sumarios comunes (campo: sumarios): ninguno" in informe
    assert "meses con alguna diferencia: 0" in informe
    for s in (APE, NOM, COD, "CARATULA INTERNA", "OBSERVACION LIBRE", "Texto del sumario"): assert s not in informe


def test_chequeo_detecta_cuil_y_mail_plantados_y_diferencias(tmp_path):
    n = tmp_path / "nuevo"; n.mkdir()
    regs = ds.limpiar_pagina([crudo(1), crudo(2)])
    regs[0]["crudo"]["texto"] = f"cargado por <{MAIL}> cuil {CUIL}"
    regs[1]["crudo"]["usuarioCreacion"]["mail"] = MAIL
    (n / "sj_202503_crudo.json").write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8")
    lineas, bien = ds.chequear(n, _viejo(tmp_path, cambios=[(1, "an_sentido", "CONFIRMA")]))
    informe = "\n".join(lineas)
    assert not bien
    assert "A1. claves de CUIL, mail o cuenta: 1 {'crudo.usuarioCreacion.mail': 1}" in informe
    assert "A2. valores con arroba (campo: cuántos): 2" in informe and "'texto': 1" in informe
    assert "A3. valores con un número con forma de CUIL (campo: cuántos): 1 {'texto': 1}" in informe
    cola = informe.split("campos distintos")[1]
    assert "'texto': 1" in cola and "'an_sentido': 1" in cola and "meses con alguna diferencia: 1" in cola
    for s in (APE, NOM, MAIL, CUIL): assert s not in informe


def test_main_de_punta_a_punta_sin_red(tmp_path, monkeypatch, capsys):
    def falsa(anio, mes, d1=1, d2=None, limpiar_pagina=None):
        if mes == 5: raise json.JSONDecodeError("truncada", "", 0)
        return limpiar_pagina([crudo(anio * 100 + mes), crudo(anio * 100 + mes + 50, exp_completo=False)])
    monkeypatch.setattr(cx, "descargar", falsa)
    monkeypatch.setattr(sys, "argv", ["x", "2025", "2025", "--cache", str(tmp_path / "n"), "--viejo", str(tmp_path / "no_existe")])
    assert ds.main() == 0
    salida = capsys.readouterr().out
    assert "meses sin grabar: 1 ['05/2025']" in salida and "meses que faltan entre el primero y el último: 1 ['202505']" in salida
    assert "sin cache v03: no se hizo" in salida and (tmp_path / "n" / "chequeo_v04.txt").exists()
    assert "'nombreUsuario'" in salida and "'mail'" in salida        # informa lo que no guardó, por nombre de clave
    for s in (APE, NOM, MAIL, CUIL): assert s not in salida


def test_valor_que_es_un_mail_no_se_guarda():
    c = crudo(1)
    c["citasRex"] = [{"alias": "x", "aliasWeb": "348:1", "fallo": {"analisisDocumental": {
        "materia": {"valor": MAIL, "usuarioMod": "Zz Persona <" + MAIL + ">", "usuarioCreacion": COD, "activo": "S"}}}}]
    c["texto"] = "El recurrente denunció el correo " + MAIL + " como domicilio."
    reg = ds.limpiar_pagina([c])[0]
    materia = reg["crudo"]["citasRex"][0]["fallo"]["analisisDocumental"]["materia"]
    assert materia == {"usuarioCreacion": COD, "activo": "S"}      # ni el valor que es un mail ni el usuario con arroba
    assert MAIL in reg["crudo"]["texto"]                             # un texto que lo menciona no se toca
    assert ds.aplanar(reg)["citado_por"] == ["348:1"]


def test_resanear_aplica_la_regla_a_lo_grabado(tmp_path, capsys):
    limpio = ds.limpiar_pagina([crudo(1)])
    sucio = ds.limpiar_pagina([crudo(2)])
    sucio[0]["crudo"]["analisisDocumental"]["materia"] = {"valor": MAIL, "usuarioMod": MAIL, "activo": "S"}   # como lo dejó la v0.2
    a, b = tmp_path / "sj_202502_crudo.json", tmp_path / "sj_202503_crudo.json"
    a.write_text(json.dumps(limpio, ensure_ascii=False), encoding="utf-8")
    b.write_text(json.dumps(sucio, ensure_ascii=False), encoding="utf-8")
    antes = a.read_bytes()
    assert ds.resanear(tmp_path) == 1
    salida = capsys.readouterr().out
    assert "archivos reescritos 1" in salida and "'valor (valor que es un mail)': 1" in salida and "'usuarioMod (valor que es un mail)': 1" in salida
    assert MAIL not in salida and a.read_bytes() == antes and not list(tmp_path.glob("*.tmp"))
    grabado = json.loads(b.read_text(encoding="utf-8"))
    assert grabado[0]["crudo"]["analisisDocumental"]["materia"] == {"activo": "S"} and MAIL not in b.read_text(encoding="utf-8")
    assert grabado[0]["crudo"]["texto"] == "Texto del sumario." and grabado[0]["an_origen"] == sucio[0]["an_origen"]
    assert ds.resanear(tmp_path) == 0                                # la segunda pasada no cambia nada
    lineas, bien = ds.chequear(tmp_path)
    assert bien and "A2. valores con arroba (campo: cuántos): 0" in "\n".join(lineas)


def test_main_resanear_no_pide_al_sitio(tmp_path, monkeypatch, capsys):
    def no(*a, **k): raise AssertionError("no tiene que pedir nada al sitio")
    monkeypatch.setattr(cx, "descargar", no)
    (tmp_path / "sj_202503_crudo.json").write_text(json.dumps(ds.limpiar_pagina([crudo(1)]), ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--resanear", "--cache", str(tmp_path), "--sin-comparar"])
    assert ds.main() == 0
    assert "archivos reescritos 0" in capsys.readouterr().out
