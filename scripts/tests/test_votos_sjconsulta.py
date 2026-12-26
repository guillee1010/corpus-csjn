#!/usr/bin/env python3
"""
test_votos_sjconsulta.py — M66, B098, B099

Prueba scripts/validacion/votos_sjconsulta.py con respuestas SINTÉTICAS y un servidor local que hace de sitio:

  1. el índice impreso se lee del corpus real (335 desde catalogo.csv, 336 desde el índice general del volumen);
  2. la página es la del sitio, el índice controla, y un fallo sin página solo toma una entrada libre;
  3. los nombres se normalizan con jueces_csjn.csv, CONJUECES queda como viene y lo no reconocido no se inventa;
  4. la descarga graba sin CUIL ni mail, retoma sin volver a pedir y abre otra sesión si la anterior venció;
  5. frena ante un rechazo, ante un captcha y ante tres fallos seguidos sin respuesta;
  6. la cadena completa (plan, prueba, bajar, tabla) deja la tabla, la cobertura y la muestra.

No hace pedidos al sitio y no escribe dentro del repo. Orienta, no reemplaza la corrida real en el disco del operador.

    python -m pytest scripts/tests/test_votos_sjconsulta.py
"""
import csv
import json
import sys
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import cruce_sjconsulta as cx  # noqa: E402
import votos_sjconsulta as vs  # noqa: E402

CUIL, MAIL = "27123456789", "zz.persona@ejemplo.invalid"
F2012 = date(2012, 12, 18)


def analisis(ida, **campos):
    base = {k: "" for k in vs.POSICIONES}
    return {"id": ida, **base, **campos, "caratula": "CARATULA INTERNA",
            "usuarioCreacion": {"apellido": "ZZ", "nombre": "YY", "mail": MAIL, "nombreUsuario": CUIL}}


C335 = analisis(1, stringMayoria="CONJUECES y FAYT", stringVoto="PETRACCHI y ARGIBAY",
                stringDisidencia="LORENZETTI, MAQUEDA y ZAFFARONI")
C336 = analisis(2, stringMayoria="LORENZETTI y HIGHTON de NOLASCO", stringVoto="PETRACCHI y ZAFFARONI",
                stringDisidencia="FAYT", stringDisidenciaParcial="MAQUEDA y ARGIBAY")


@pytest.fixture
def sitio(monkeypatch):
    """Servidor local. `estado["respuestas"][id]` es un dict (JSON), un texto o un código HTTP."""
    estado = {"respuestas": {}, "pedidos": [], "sesiones": 0, "vencer": 0}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def do_GET(self):
            r = "<html>inicio</html>"
            if "abrirAnalisis" in self.path:
                ida = int(self.path.split("=")[1]); estado["pedidos"].append(ida)
                assert self.headers["X-Requested-With"] == "XMLHttpRequest" and self.headers["Cookie"]
                r = estado["respuestas"].get(ida, 500)
                if estado["vencer"]: estado["vencer"] -= 1; r = "<html>sesión vencida</html>"
            else: estado["sesiones"] += 1
            if isinstance(r, int): self.send_error(r); return
            cuerpo = (r if isinstance(r, str) else json.dumps(r)).encode()
            self.send_response(200); self.send_header("Set-Cookie", "S=1; Path=/"); self.end_headers(); self.wfile.write(cuerpo)

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(cx, "B", f"http://127.0.0.1:{srv.server_port}")
    monkeypatch.setattr(cx, "PAUSA", 0)
    yield estado
    srv.shutdown()


def fallo(ida, clave=(335, 5)):
    return {"id_analisis": ida, "id_fallo": 1000 + ida, "clave": clave, "estado": "pagina", "fecha": F2012,
            "caratula": "X c/ Y", "autos": "", "tomo": clave[0], "pagina": clave[1]}


def test_indices_reales():
    r335, o335 = vs.indice(335); r336, o336 = vs.indice(336)
    assert len(r335) == 255 and 2644 in r335 and o335 == "catalogo.csv"
    assert len(r336) == 138 and "Clarin" in r336[1774] and o336 != "catalogo.csv"
    assert r336[1624].startswith("YPF SA") and r336[555].startswith("Caamaño")


def f_(i, pag, car, tomo=336): return {"id_fallo": i, "tomo": tomo, "pagina": pag, "caratula": car, "autos": ""}


def test_la_pagina_es_la_del_sitio_y_el_indice_controla():
    ref = vs.indice(336)[0]
    fs = [f_(p, p, n) for p, n in ref.items() if p not in (94, 96, 298)]
    n = len(fs)
    fs += [f_(9001, 694, "CENTRAL TERMICA SORRENTO S.A. c/ MUNICIPALIDAD DE ROSARIO PCIA. DE SANTA FE"),
           f_(9002, 97, "H. C. A. s/ restitución internacional de menor"),
           f_(9003, 261, "Vega, Raul - Intendente de San Francisco del Monte de Oro"),
           f_(9004, None, "MONTOYA, MAURICIO JAVIER c/ TRANSPORTES METROPOLITANOS GENERAL SAN MARTIN SA", None),
           f_(9005, None, "GRUPO CLARIN SA Y OTROS c/ PODER EJECUTIVO NACIONAL", None),
           f_(9006, None, "H. C. A. s/ otra cosa", None)]
    vs.ubicar(fs, {336: ref})
    x = fs[n:]
    assert [f["clave"] for f in x] == [(336, 694), (336, 97), (336, 261), (336, 298), None, None]
    assert [f["estado"] for f in x] == ["fuera_indice"] * 3 + ["caratula", "fuera", "fuera"]
    assert x[0]["candidato"][1] == 94 and x[1]["candidato"][1] == 96 and x[2]["candidato"] is None
    assert vs.sin_fallo(ref, 336, fs) == []


def test_dos_sin_pagina_no_toman_la_misma_entrada():
    fs = [f_(i, None, "Moslares, José Luis c/ Diario La Arena") for i in (1, 2)]
    vs.ubicar(fs, {336: vs.indice(336)[0]})
    assert [x["clave"] for x in fs] == [None, None] and {x["estado"] for x in fs} == {"dudoso"}


@pytest.mark.parametrize("texto", ["LORENZETTI, MAQUEDA y ZAFFARONI", "LORENZETTI - MAQUEDA - ZAFFARONI",
                                   "Lorenzetti<br>Maqueda<br/>Zaffaroni", "LORENZETTI MAQUEDA ZAFFARONI", "Dres. Lorenzetti; Maqueda; Zaffaroni."])
def test_nombres_con_cualquier_separador(texto):
    assert [x[0] for x in vs.resolver(texto, F2012, vs.cargar_jueces())] == ["Lorenzetti", "Maqueda", "Zaffaroni"]


def test_nombres_raros():
    r = lambda t: vs.resolver(t, F2012, vs.cargar_jueces())
    assert r("HIGHTON de NOLASCO") == r("HIGHTON") == [("Highton de Nolasco", "titular", "")]
    assert r("CONJUECES") == [("CONJUECES", "conjueces", "")]
    assert r("ROSATTI") == [("Rosatti", "titular", "fuera_de_periodo")]
    assert r("PEREZ INVENTADO") == [("PEREZ INVENTADO", "sin_normalizar", "no_reconocido")]
    assert r("FAYT PEREZ")[1][1:] == ("sin_normalizar", "texto_de_mas") and r("") == []


def test_controles_y_doble_posicion():
    js = vs.cargar_jueces()
    for crudo, k in ((C335, (335, 2644)), (C336, (336, 1774))):
        # el campo puede venir más adentro de la respuesta
        assert {x["juez"]: x["posicion"] for x in vs.votos({"sumario": {"an": crudo}}, F2012, js)} == vs.CONTROLES[k]
    d = vs.votos(analisis(3, stringMayoria="FAYT", stringDisidenciaParcial="FAYT"), F2012, js)
    assert [x["nota"] for x in d] == ["dos_posiciones"] * 2


def test_bajar_sin_datos_personales_y_retoma(sitio, tmp_path):
    sitio["respuestas"] = {1: C335, 2: C336}
    fs = [fallo(1), fallo(2)]
    sitio["vencer"] = 1
    assert vs.bajar(fs, tmp_path) and sitio["pedidos"] == [1, 1, 2] and sitio["sesiones"] == 2
    texto = "".join(p.read_text(encoding="utf-8") for p in tmp_path.glob("an_*.json"))
    assert CUIL not in texto and MAIL not in texto and '"apellido": "ZZ"' in texto
    assert vs.bajar(fs, tmp_path) and len(sitio["pedidos"]) == 3 and not list(tmp_path.glob("*.tmp"))


@pytest.mark.parametrize("respuesta,pedidos", [(403, 1), (429, 1), ("<html>Captcha</html>", 1), ("<html>otra cosa</html>", 3)])
def test_frena(sitio, tmp_path, respuesta, pedidos):
    sitio["respuestas"] = {1: respuesta, 2: C336}
    assert vs.bajar([fallo(1), fallo(2)], tmp_path) is False
    assert len(sitio["pedidos"]) == pedidos and not list(tmp_path.iterdir())


def test_un_error_suelto_no_frena_y_tres_seguidos_si(sitio, tmp_path):
    sitio["respuestas"] = {1: 500, 2: C336, 3: '{"cortado": ', 4: {"sin": "votos"}, 5: 500, 6: C335}
    assert vs.bajar([fallo(i) for i in (1, 2)], tmp_path) is True
    assert vs.bajar([fallo(i) for i in (3, 4, 5, 6)], tmp_path) is False
    assert 6 not in sitio["pedidos"] and [p.name for p in tmp_path.iterdir()] == ["an_2.json"]


def test_cadena_completa(sitio, tmp_path, capsys):
    v04, sal = tmp_path / "v04", tmp_path / "salida"; v04.mkdir()
    refs = {t: vs.indice(t)[0] for t in (335, 336)}
    regs, ida = [], 0
    for t in refs:
        for p in sorted(refs[t])[-30:]:
            ida += 1
            regs.append({"id_sumario": ida, "crudo": {"id": ida, "idFallo": 1000 + ida, "tomo": t, "pagina": p,
                "fechaString": "18/12/2012" if t == 335 else "29/10/2013", "caratulaWeb": f"PUBLICA {ida}", "caratulaLex": "INTERNA",
                "analisisDocumental": {"id": ida}}})
            sitio["respuestas"][ida] = C335 if (t, p) == (335, 2644) else C336 if (t, p) == (336, 1774) else \
                analisis(ida, stringMayoria="LORENZETTI, FAYT, MAQUEDA y ZAFFARONI",
                         **({"stringDisidencia": "PETRACCHI"} if ida % 3 else {}), **({"stringAbstencion": "ARGIBAY"} if ida % 7 == 0 else {}))
    sitio["respuestas"][ida] = analisis(ida)
    contra = sitio["respuestas"][ida - 1] = analisis(ida - 1, stringMayoria="LORENZETTI, FAYT, MAQUEDA", stringVoto="PETRACCHI")
    contra["votosAnalisisDocumental"] = [{"tipoVoto": {"descripcion": d}, "ministros": [{"descripcion": m} for m in ms]} for d, ms in
                                         (("VOTO CONJUNTO", ["LORENZETTI", "FAYT", "MAQUEDA"]), ("DISIDENCIA PROPIA", ["PETRACCHI"]))]
    regs[0]["crudo"]["analisisDocumental"] = None
    regs.append({"id_sumario": 999, "crudo": {"idFallo": 5, "tomo": 340, "pagina": 7, "fechaString": "01/02/2013"}})
    (v04 / "sj_201212_crudo.json").write_text(json.dumps(regs), encoding="utf-8")
    base = ["--v04", str(v04), "--carpeta", str(sal)]
    assert vs.main(["--plan", *base]) == 0 and not sitio["pedidos"]
    plan = (sal / "plan.txt").read_text(encoding="utf-8")
    assert "Pedidos que hacen falta: 59" in plan and "sin idAnalisis, no se pueden pedir: 1" in plan
    assert vs.main(["--prueba", *base]) == 0 and len(sitio["pedidos"]) == 5
    assert capsys.readouterr().out.count("CONTROL BIEN") == 2
    assert vs.main(["--bajar", *base]) == 0 and len(sitio["pedidos"]) == 59
    assert vs.main(["--tabla", *base]) == 0 and len(sitio["pedidos"]) == 59
    filas = list(csv.DictReader((sal / "votos_335_336.csv").open(encoding="utf-8")))
    assert {f["fuente"] for f in filas} == {"sjconsulta"} and not any("INTERNA" in f["caratula"] for f in filas)
    assert {f["juez"]: f["posicion"] for f in filas if f["caso_id_canonico"] == "336_p1774"} == vs.CONTROLES[(336, 1774)]
    cob = (sal / "cobertura.txt").read_text(encoding="utf-8")
    assert "el sitio no trae votos: 1" in cob and "del índice que no aparecen en el sitio: 225" in cob and "sin idAnalisis: 1" in cob
    from openpyxl import load_workbook
    assert [f["juez"] for f in filas if "contradice_bloques" in f["nota"]] == ["Petracchi"] and "3 de 4 posiciones" in cob
    wb = load_workbook(sal / "muestra_20.xlsx"); ws = wb.active
    assert wb["Para resolver"].max_row == 3
    assert ws.max_row == 21 and ws.cell(2, 9).hyperlink.target.startswith(vs.LINK_PDF)
