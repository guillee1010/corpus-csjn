#!/usr/bin/env python3
"""
test_sjconsulta_sin_funcionarios.py — M84 (D10 b)

scripts/validacion/sjconsulta_sin_funcionarios.py arma la versión del cache de sjconsulta sin la capa funcionarial
y prueba que no se pierde nada más. Con los registros sintéticos de test_descargar_sjconsulta.py (una persona
inventada en todos los niveles) comprueba:

  1. con los registros de siempre el resultado es BIEN: solo salen claves `usuario*` y carátulas internas, y la tabla
     por fallo, la vista aplanar, casos_sjconsulta.csv y el κ dan igual con el original y con la copia;
  2. en lo que escribe no hay ningún dato de la persona inventada ni las carátulas internas;
  3. no modifica los archivos que lee;
  4. el control 1 avisa si la limpieza se lleva algo que no es de funcionarios: un campo cualquiera ("otro") o un
     ministro con forma de persona (persona_fuera_de_usuario);
  5. la cobertura por año cuenta los fallos con fecha de solo el año.

Datos sintéticos, sin red y sin escribir en el repo: orienta, no reemplaza la corrida en el disco del operador.

    python -m pytest scripts/tests/test_sjconsulta_sin_funcionarios.py
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cruce_sjconsulta as cx  # noqa: E402
import descargar_sjconsulta as ds  # noqa: E402
import sjconsulta_sin_funcionarios as sf  # noqa: E402
from test_descargar_sjconsulta import APE, COD, CUIL, MAIL, NOM, crudo, persona  # noqa: E402
from test_tabla_fallos_sjconsulta import sin_analisis  # noqa: E402


def _carpetas(tmp_path):
    """Dos carpetas de crudos (2025 y un fallo de 1950 con fecha de solo el año) y un cache v03."""
    v04, hist, v03 = tmp_path / "v04", tmp_path / "hist", tmp_path / "v03"
    for d in (v04, hist, v03): d.mkdir()
    a, b, c = crudo(1), crudo(2, exp_completo=False), crudo(3)
    c.update(idFallo=901, pagina=250, fechaString="02/04/2025")
    escribe = lambda ruta, regs: ruta.write_text(json.dumps(ds.limpiar_pagina(regs), ensure_ascii=False), encoding="utf-8")
    escribe(v04 / "sj_202503_crudo.json", [a, b]); escribe(v04 / "sj_202504_crudo.json", [c])
    viejo = sin_analisis(11); viejo["fechaString"] = "1950"
    escribe(hist / "sj_195000_crudo.json", [viejo])
    (v03 / "sj_202503_v03.json").write_text(json.dumps([cx.limpiar(crudo(1)), cx.limpiar(crudo(2))], ensure_ascii=False, indent=1),
                                            encoding="utf-8")
    return v04, hist, v03


def _correr(tmp_path, monkeypatch, *extra):
    v04, hist, v03 = _carpetas(tmp_path)
    destino = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino", str(destino),
                                      "--revision", str(tmp_path / "rev"), "--boot", "5", *extra])
    return sf.main(), destino, (v04, hist, v03)


def _huellas(carpetas):
    return {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for d in carpetas for f in sorted(d.iterdir())}


def test_resultado_bien_y_salidas_iguales(tmp_path, monkeypatch, capsys):
    v04, hist, v03 = _carpetas(tmp_path)
    antes = _huellas((v04, hist, v03))
    destino = tmp_path / "out"
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino", str(destino),
                                      "--revision", str(tmp_path / "rev"), "--boot", "5"])
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "para mirar (persona_fuera_de_usuario u otro): 0" in salida
    assert "4. tabla por fallo, filas distintas: 0 de 3" in salida and "diferencias que no son de funcionarios: 0" in salida
    assert "5. casos_sjconsulta.csv con el original y con el limpio: IGUAL" in salida
    assert "kappa_sjconsulta.csv IGUAL" in salida and "Resultado: BIEN" in salida
    assert _huellas((v04, hist, v03)) == antes                                   # no toca lo que lee
    assert not (tmp_path / "rev" / "_comparacion").exists() and not (destino / "v03" / "casos_sjconsulta_funcionarial.csv").exists()
    assert not (destino / "_parcial").exists() and not (destino / "informe_sin_funcionarios.txt").exists()
    informe = (tmp_path / "rev" / "informe_sin_funcionarios.txt").read_text(encoding="utf-8")
    assert "crudo.caratulaLex · caratula_interna: 3" in informe and "crudo.usuarioCreacion · usuario: 4" in informe


def test_sin_datos_de_personas_en_lo_que_escribe(tmp_path, monkeypatch, capsys):
    rc, destino, _ = _correr(tmp_path, monkeypatch, "--copiar-crudos")
    assert rc == 0
    capsys.readouterr()
    archivos = [f for f in destino.rglob("*") if f.is_file()]
    assert {f.name for f in archivos} >= {"fallos_sjconsulta.csv", "cobertura_por_anio.csv", "sj_202503_v03.json",
                                          "sj_202503_crudo.json", "sj_195000_crudo.json", "kappa_sjconsulta.csv"}
    for f in archivos:
        texto = f.read_text(encoding="utf-8")
        for s in (APE, NOM, COD, CUIL, MAIL, "ESCRIBIENTE", "CARATULA INTERNA"):
            assert s not in texto, (f.name, s)
    copia = json.loads((destino / "v04" / "sj_202503_crudo.json").read_text(encoding="utf-8"))
    assert copia[0]["crudo"]["caratulaWeb"] == "A., B. c/ C. s/ despido" and copia[0]["crudo"]["texto"] == "Texto del sumario."


def test_avisa_si_se_pierde_algo_que_no_es_de_funcionarios(tmp_path, monkeypatch, capsys):
    original = sf.limpiar_crudo
    def de_mas(reg):
        r = original(reg); r["crudo"].pop("holding", None); return r
    monkeypatch.setattr(sf, "limpiar_crudo", de_mas)
    rc, _, _ = _correr(tmp_path, monkeypatch, "--sin-kappa")
    salida = capsys.readouterr().out
    assert rc == 1 and "['crudo.holding']" in salida and "Resultado: REVISAR" in salida


def test_avisa_si_sale_un_ministro_con_forma_de_persona(tmp_path, monkeypatch, capsys):
    v04, hist, v03 = _carpetas(tmp_path)
    c = crudo(4)
    c.update(idFallo=902, pagina=300)
    c["analisisDocumental"]["recusExcus"] = [{"ministro": {"descripcion": "MAQUEDA", "apellido": "MAQUEDA"}, "tipo": "EXCUSACION"}]
    (v04 / "sj_202505_crudo.json").write_text(json.dumps(ds.limpiar_pagina([c]), ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), "--v03", str(v03), "--destino", str(tmp_path / "out"),
                                      "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    assert sf.main() == 1
    salida = capsys.readouterr().out
    assert "crudo.analisisDocumental.recusExcus[].ministro" in salida      # se nombra la ruta para mirarla
    assert "4. tabla por fallo, filas distintas: 1 de 3" in salida and "recus_excus (otro): 1" in salida
    with (tmp_path / "rev" / "diferencias_original_limpia.csv").open(encoding="utf-8", newline="") as fh:
        filas = list(csv.DictReader(fh))
    assert {(f["fuente"], f["ruta"], f["clase"], f["original"], f["limpia"]) for f in filas} >= {
        ("tabla", "recus_excus", "otro", "MAQUEDA", "")}


def test_cobertura_por_anio(tmp_path, monkeypatch, capsys):
    """v0.5: desde 2006 en los archivos que se publican; lo anterior, en los históricos."""
    rc, destino, _ = _correr(tmp_path, monkeypatch, "--sin-kappa")
    assert rc == 0
    assert "desde 2006, 2 filas en fallos_sjconsulta.csv; antes de 2006 o sin año, 1 filas" in capsys.readouterr().out
    leer = lambda n: list(csv.DictReader((destino / n).open(encoding="utf-8", newline="")))
    filas = {f["anio"]: f for f in leer("cobertura_por_anio.csv")}
    viejas = {f["anio"]: f for f in leer("cobertura_por_anio_historico.csv")}
    assert set(filas) == {"2025"} and set(viejas) == {"1950"}
    assert (viejas["1950"]["filas"], viejas["1950"]["filas_sin_analisis"], viejas["1950"]["sumarios"], viejas["1950"]["con_votos"]) == ("1", "1", "1", "1")
    assert (filas["2025"]["filas"], filas["2025"]["sumarios"], filas["2025"]["con_sentido"]) == ("2", "3", "2")
    assert {f["fecha"] for f in leer("fallos_sjconsulta.csv")} == {"11/03/2025", "02/04/2025"}
    assert [f["fecha"] for f in leer("fallos_sjconsulta_historico.csv")] == ["1950"]


def test_retoma_desde_lo_grabado(tmp_path, monkeypatch, capsys):
    """v0.3: cada archivo deja su resultado; la segunda corrida los reusa y da el mismo resultado. Si un archivo crudo
    cambia, su resultado se rehace."""
    rc, destino, (v04, _, _) = _correr(tmp_path, monkeypatch, "--sin-kappa")
    primera = (destino / "fallos_sjconsulta.csv").read_bytes()
    assert rc == 0 and len(list((tmp_path / "rev" / "_parcial").rglob("*.json"))) == 3
    capsys.readouterr()
    assert sf.main() == 0
    assert "archivos reusados de una corrida anterior 3" in capsys.readouterr().out
    assert (destino / "fallos_sjconsulta.csv").read_bytes() == primera
    ruta = v04 / "sj_202504_crudo.json"
    ruta.write_text(ruta.read_text(encoding="utf-8") + " ", encoding="utf-8")       # el mes cambió en el disco
    assert sf.main() == 0
    assert "archivos reusados de una corrida anterior 2" in capsys.readouterr().out


def test_tabla_por_archivo_igual_a_la_de_siempre(tmp_path, monkeypatch, capsys):
    """La tabla armada archivo por archivo y unida con unir_filas es la misma que arma tabla_fallos_sjconsulta.py."""
    import tabla_fallos_sjconsulta as tf
    v04, _, _ = _carpetas(tmp_path)
    c = crudo(5)                          # otro sumario del fallo 900 en otro mes: la fila se arma con dos archivos
    c["sentenciaArbitraria"], c["fechaString"] = False, "11/03/2025"
    (v04 / "sj_202506_crudo.json").write_text(json.dumps(ds.limpiar_pagina([c]), ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), "--v03", str(tmp_path / "v03"), "--destino",
                                      str(tmp_path / "out"), "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    assert sf.main() == 0
    capsys.readouterr()
    filas, _ = tf.armar(v04)
    referencia = tmp_path / "referencia.csv"
    tf.cruzar(filas, sf.cx.CASOS); tf.escribir(filas, referencia)
    assert (tmp_path / "out" / tf.SALIDA).read_bytes() == referencia.read_bytes()


def test_pdf_en_base64_se_saltea_al_leer(tmp_path, monkeypatch, capsys):
    v04, hist, v03 = _carpetas(tmp_path)
    viejo = sin_analisis(12); viejo["fechaString"] = "1951"
    viejo["documentoSumario"]["pdf"] = "QUJD" * 40_000                         # 160.000 caracteres de base64
    (hist / "sj_195100_crudo.json").write_text(json.dumps(ds.limpiar_pagina([viejo]), ensure_ascii=False), encoding="utf-8")
    regs, n, peso = sf.leer_crudo(hist / "sj_195100_crudo.json", False)
    assert (n, peso) == (1, 160_000) and regs[0]["crudo"]["documentoSumario"]["pdf"] == "[omitido al leer: 160000 bytes]"
    assert sf.leer_crudo(hist / "sj_195100_crudo.json", True)[0][0]["crudo"]["documentoSumario"]["pdf"] == "QUJD" * 40_000
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino",
                                      str(tmp_path / "out"), "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    assert sf.main() == 0
    assert "PDF en base64 salteados al leer, en el original y en la copia por igual: 1 (0.00 GB)" in capsys.readouterr().out


def test_frena_si_el_destino_esta_dentro_de_lo_que_lee(tmp_path, monkeypatch):
    v04, _, v03 = _carpetas(tmp_path)
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), "--v03", str(v03), "--destino", str(v04 / "salida")])
    try:
        sf.main(); assert False, "tenía que frenar"
    except SystemExit as e:
        assert "carpeta que se lee" in str(e)
    assert not (v04 / "salida").exists()


def test_diferencia_de_funcionario_dentro_de_un_valor(tmp_path, monkeypatch, capsys):
    """Un catálogo con su usuario dentro de una norma (el caso de normas_json en el disco del operador): la tabla
    limpia difiere solo en esa clave, la clase es funcionario, el valor va descripto y el resultado es BIEN."""
    v04, _, v03 = _carpetas(tmp_path)
    c = crudo(6); c.update(idFallo=903, pagina=400)
    c["analisisDocumental"]["referenciasNormativas"][0]["emisor"] = {"valor": "CONGRESO", "usuarioCreacion": COD}
    (v04 / "sj_202507_crudo.json").write_text(json.dumps(ds.limpiar_pagina([c]), ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), "--v03", str(v03), "--destino", str(tmp_path / "out"),
                                      "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "normas_json[].emisor.usuarioCreacion (funcionario): 1" in salida
    texto = (tmp_path / "rev" / "diferencias_original_limpia.csv").read_text(encoding="utf-8")
    assert COD not in texto and "texto de 7 caracteres (letras y cifras)" in texto and "(no está en la versión limpia)" in texto


def test_ubica_los_sumarios_repetidos(tmp_path, monkeypatch, capsys):
    """(v0.6) Un sumario que está en dos archivos se cuenta una vez como repetido, con los dos archivos."""
    v04, hist, v03 = _carpetas(tmp_path)
    regs = json.loads((v04 / "sj_202503_crudo.json").read_text(encoding="utf-8"))
    (hist / "sj_200512_crudo.json").write_text(json.dumps(regs[:1], ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino",
                                      str(tmp_path / "out"), "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    sf.main()
    salida = capsys.readouterr().out
    assert "en más de un archivo 1" in salida and "sumarios repetidos 1 · por carpetas: {'hist y v04': 1}" in salida
    assert "{'2005 a 2025': 1}" in salida
    filas = list(csv.DictReader(open(tmp_path / "rev" / "sumarios_repetidos.csv", encoding="utf-8")))
    assert len(filas) == 1 and filas[0]["veces"] == "2" and filas[0]["archivos"] == "v04/202503 | hist/200512"


def test_mide_las_caratulas_que_se_sacan(tmp_path, monkeypatch, capsys):
    """(v0.7) --medir-caratulas cuenta cómo son las carátulas internas frente a la pública, sin escribir ningún texto."""
    assert sf.clase_caratula(None, "A., B. c/ C.") == "vacía"
    assert sf.clase_caratula("a.,  b. C/ c.", "A., B. c/ C.") == "igual a la pública"
    assert sf.clase_caratula("A B c C", "A., B. c/ C.") == "igual salvo puntuación, espacios o acentos"
    cuenta = sf.Counter()
    sf.caratulas_en({"caratulaWeb": "P., J. c/ C.", "caratulaLex": "P., J. c/ C.",
                     "citasRex": [{"sumario": {"caratulaWeb": "X c/ Y", "caratulaLex": "X c/ Y"}}]}, "", "P., J. c/ C.", cuenta, "v04")
    assert cuenta[("v04", "caratulaLex", "igual a la pública (pública del sumario descargado)")] == 1
    assert cuenta[("v04", "citasRex[].sumario.caratulaLex", "igual a la pública (pública del mismo objeto)")] == 1
    assert sf.clase_caratula("Pérez, Juan c/ C.", "P., J. c/ C.").startswith("distinta, menos iniciales")
    assert sf.clase_caratula("P., J. c/ C.", "Pérez, Juan c/ C.") == "distinta, más iniciales que la pública"
    v04, hist, v03 = _carpetas(tmp_path)
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino",
                                      str(tmp_path / "out"), "--revision", str(tmp_path / "rev"), "--medir-caratulas"])
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "v04 · caratulaLex · distinta, menos iniciales que la pública" in salida and "(pública del sumario descargado)" in salida
    assert "analisisDocumental.caratula" in salida and "caratulaFallo · vacía" in salida
    assert "CARATULA INTERNA" not in salida and not (tmp_path / "out" / "fallos_sjconsulta.csv").exists()
    filas = list(csv.DictReader(open(tmp_path / "rev" / "caratulas_internas.csv", encoding="utf-8")))
    assert filas and all("CARATULA" not in f["clase"] for f in filas)


def test_ejemplos_solo_en_pantalla(tmp_path, monkeypatch, capsys):
    """(v0.9) --ejemplos muestra pares en pantalla y no los escribe en ningún archivo."""
    v04, hist, v03 = _carpetas(tmp_path)
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), "--v03", str(v03), "--destino", str(tmp_path / "out"),
                                      "--revision", str(tmp_path / "rev"), "--medir-caratulas", "--ejemplos", "2"])
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "interna: CARATULA INTERNA" in salida and "caratulaLex · distinta" in salida
    for f in (tmp_path / "rev").rglob("*"):
        if f.is_file(): assert "CARATULA INTERNA" not in f.read_text(encoding="utf-8")


def _con_repetidos(tmp_path, monkeypatch):
    """Dos sumarios viejos de dos fallos, en los archivos de enero y de febrero de 1864. En febrero uno es igual y el
    otro trae otra página."""
    v04, hist, v03 = _carpetas(tmp_path)
    x, y = sin_analisis(21), sin_analisis(22)
    for c, doc in ((x, 7021), (y, 7022)):                          # dos documentos: dos filas
        c["fechaString"] = "1864"; c["documentoSumario"]["id"] = doc
    otra = json.loads(json.dumps(y)); otra["pagina"] = 999
    escribe = lambda mes, regs: (hist / f"sj_{mes}_crudo.json").write_text(json.dumps(ds.limpiar_pagina(regs), ensure_ascii=False), encoding="utf-8")
    escribe("186401", [x, y]); escribe("186402", [x, otra])
    monkeypatch.setattr(sys, "argv", ["x", "--crudos", str(v04), str(hist), "--v03", str(v03), "--destino",
                                      str(tmp_path / "out"), "--revision", str(tmp_path / "rev"), "--sin-kappa"])
    return hist


def _historico(tmp_path):
    return [f for f in csv.DictReader(open(tmp_path / "out" / "fallos_sjconsulta_historico.csv", encoding="utf-8")) if f["fecha"] == "1864"]


def test_un_sumario_repetido_cuenta_una_vez(tmp_path, monkeypatch, capsys):
    """(v0.10, M84) La tabla suma los sumarios distintos, queda la primera aparición y se avisa si otra no es igual."""
    import tabla_fallos_sjconsulta as tf
    hist = _con_repetidos(tmp_path, monkeypatch)
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "sumarios distintos 6 · sumarios contados en la tabla 6: IGUAL" in salida
    assert "no aportan lo mismo en todas sus apariciones (queda la primera): 1" in salida
    filas = _historico(tmp_path)
    assert sum(int(f["n_sumarios"]) for f in filas) == 2 and "999" not in {f["pagina"] for f in filas}
    cob = list(csv.DictReader(open(tmp_path / "out" / "cobertura_por_anio_historico.csv", encoding="utf-8")))
    assert [f["sumarios"] for f in cob if f["anio"] == "1864"] == ["2"]
    rep = {f["id_sumario"]: f for f in csv.DictReader(open(tmp_path / "rev" / "sumarios_repetidos.csv", encoding="utf-8"))}
    assert (rep["21"]["iguales"], rep["22"]["iguales"]) == ("1", "0") and rep["21"]["archivos"] == "hist/186401 | hist/186402"
    assert sum(f["n_sumarios"] for f in tf.armar(hist)[0].values()) == 3        # 1864 y el de 1950: igual en la otra vía


def test_un_parcial_se_rehace_si_cambia_lo_ya_contado(tmp_path, monkeypatch, capsys):
    """(v0.10) Lo que un archivo suma depende de los anteriores: si enero deja de traer un sumario, febrero se rehace."""
    hist = _con_repetidos(tmp_path, monkeypatch)
    assert sf.main() == 0 and sf.main() == 0
    assert "archivos reusados de una corrida anterior 5" in capsys.readouterr().out
    (hist / "sj_186401_crudo.json").unlink()
    assert sf.main() == 0
    salida = capsys.readouterr().out
    assert "archivos reusados de una corrida anterior 3" in salida and "sumarios distintos 6 " in salida
    assert "999" in {f["pagina"] for f in _historico(tmp_path)}


def _sin_borrar_carpetas(monkeypatch):
    """Como Windows con una carpeta bloqueada: los archivos se borran y las carpetas no."""
    def rmtree(ruta, ignore_errors=False, **_):
        if not ignore_errors: raise PermissionError(5, "Access is denied", str(ruta))
        for f in Path(ruta).rglob("*"):
            if f.is_file(): f.unlink()
    monkeypatch.setattr(sf.shutil, "rmtree", rmtree)


def test_una_carpeta_temporal_vacia_y_bloqueada_no_corta(tmp_path, monkeypatch, capsys):
    """(v0.11, H283) Quedan carpetas vacías de otra corrida que no se dejan borrar: los controles 5 y 6 corren igual."""
    for c in ("kappa_original", "v03_original"): (tmp_path / "rev" / "_comparacion" / c).mkdir(parents=True)
    _sin_borrar_carpetas(monkeypatch)
    assert _correr(tmp_path, monkeypatch)[0] == 0
    salida = capsys.readouterr().out
    assert "5. casos_sjconsulta.csv con el original y con el limpio: IGUAL" in salida and "Resultado: BIEN" in salida


def test_un_archivo_temporal_que_no_se_borra_frena(tmp_path, monkeypatch, capsys):
    """(v0.11, H283) Un archivo viejo se mezclaría con los nuevos: no se comparan y el resultado es REVISAR."""
    viejo = tmp_path / "rev" / "_comparacion" / "v03_original" / "sj_200001_v03.json"
    viejo.parent.mkdir(parents=True); viejo.write_text("[]", encoding="utf-8")
    monkeypatch.setattr(sf.shutil, "rmtree", lambda *a, **k: None)
    assert _correr(tmp_path, monkeypatch)[0] == 1
    salida = capsys.readouterr().out
    assert "no se pudieron borrar 1 archivos" in salida and "Resultado: REVISAR" in salida
