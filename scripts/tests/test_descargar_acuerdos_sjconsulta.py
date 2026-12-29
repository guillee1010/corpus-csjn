#!/usr/bin/env python3
"""test_descargar_acuerdos_sjconsulta.py — H284

Prueba la descarga de acuerdos (descargar_acuerdos_sjconsulta.py 0.2) contra un servidor local que imita al calendario
de acuerdos y a sus fallas: totales que no coinciden, respuestas truncadas, una sesión que devuelve otra búsqueda,
rechazos y una página en lugar del listado. No hace pedidos al sitio real.

    python -m pytest scripts/tests/test_descargar_acuerdos_sjconsulta.py
"""
import csv
import json
import sys
import threading
import urllib.parse
from datetime import date
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import cruce_sjconsulta as cx  # noqa: E402
import descargar_acuerdos_sjconsulta as da  # noqa: E402

TAM = 10


@pytest.fixture
def sitio(monkeypatch):
    """e["acuerdos"] = {"dd/mm/aaaa": cantidad de fallos} · e["de_menos"], e["truncar"], e["rechazo"], e["pagina_html"], e["cruzada"]"""
    e = {"acuerdos": {}, "de_menos": {}, "truncar": {}, "rechazo": None, "pagina_html": False, "cruzada": False,
         "rotos": {}, "caido_desde": None,
         "sesion": 0, "abiertos": {}, "pedidos": 0, "orden": []}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def responder(self, cuerpo, cookie=None):
            self.send_response(200)
            if cookie: self.send_header("Set-Cookie", f"S={cookie}; Path=/")
            self.end_headers(); self.wfile.write(cuerpo.encode())

        def do_GET(self):
            e["pedidos"] += 1
            if e["rechazo"]: self.send_error(e["rechazo"]); return
            u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
            if u.path.endswith("verFechasAcuerdos.html"): self.responder(json.dumps(sorted(e["acuerdos"]))); return
            if u.path.endswith("consultaAcuerdo.html"):
                e["sesion"] += 1; e["abiertos"][f"S={e['sesion']}"] = q["fecha"][0]; e["orden"].append(q["fecha"][0])
                self.responder("<html>grecaptcha</html>", e["sesion"]); return
            if e["pagina_html"]: self.responder("<html>Verifique el Captcha</html>"); return
            dia = e["abiertos"][self.headers["Cookie"]]
            n, i = e["acuerdos"][dia], int(q["jtStartIndex"][0])
            if any(i <= k < i + TAM for k in e["rotos"].get(dia, ())): self.send_error(500); return
            if e["caido_desde"] is not None and i >= e["caido_desde"]: e["caido_desde"] = 0; self.send_error(500); return
            en_el_dia = "01/01/1999" if e["cruzada"] else dia
            recs = [{"idAnalisis": f"{dia}-{k}", "fecha": en_el_dia, "caratula": f"caso {k}", "materiaSecretaria": "Civil",
                     "nombreUsuario": "20-12345678-9"} for k in range(i, min(i + TAM, n))]
            txt = json.dumps({"Result": "OK", "Records": recs, "TotalRecordCount": n + e["de_menos"].get(dia, 0), "Message": None})
            if e["truncar"].get(dia, 0) > 0 and i: e["truncar"][dia] -= 1; txt = txt[:-9]
            self.responder(txt)

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(cx, "B", f"http://127.0.0.1:{srv.server_port}"); monkeypatch.setattr(cx, "PAUSA", 0)
    yield e
    srv.shutdown()


def leer(ruta): return json.loads(Path(ruta).read_text(encoding="utf-8"))


def test_baja_todo_de_lo_nuevo_a_lo_viejo_y_retoma(sitio, tmp_path, capsys):
    sitio["acuerdos"] = {"03/02/2015": 23, "22/12/2026": 31, "10/12/2026": 0, "05/03/2020": 10}
    assert da.descargar(tmp_path) == []
    assert sitio["orden"] == ["22/12/2026", "10/12/2026", "05/03/2020", "03/02/2015"]
    assert sorted(p.name for p in tmp_path.glob("ac_*")) == ["ac_20150203_crudo.json", "ac_20200305_crudo.json",
                                                             "ac_20261210_crudo.json", "ac_20261222_crudo.json"]
    regs = leer(tmp_path / "ac_20261222_crudo.json")
    assert len(regs) == 31 and len({r["idAnalisis"] for r in regs}) == 31 and leer(tmp_path / "ac_20261210_crudo.json") == []
    assert all("nombreUsuario" not in r for r in regs)                      # la misma exclusión que la descarga de sumarios
    assert leer(tmp_path / "fechas_acuerdos.json") == ["2026-12-22", "2026-12-10", "2020-03-05", "2015-02-03"]
    salida = capsys.readouterr().out
    assert "acuerdo 1 de 4 (25 %) · 22/12/2026: 31 fallos, completo" in salida and "31 de 31 fallos (100 %)" in salida
    n = sitio["pedidos"]
    assert da.descargar(tmp_path) == [] and sitio["pedidos"] == n + 1       # solo vuelve a pedir la lista de fechas
    assert not (tmp_path / "faltantes.csv").exists()


def test_rango_de_anios_y_rehacer(sitio, tmp_path):
    sitio["acuerdos"] = {"03/02/2015": 3, "22/12/2026": 4, "05/03/2020": 5}
    da.descargar(tmp_path, 2020, 2026)
    assert sorted(p.name for p in tmp_path.glob("ac_*")) == ["ac_20200305_crudo.json", "ac_20261222_crudo.json"]
    sitio["acuerdos"]["22/12/2026"] = 6; sitio["orden"].clear()
    da.descargar(tmp_path, 2026, 2020, rehacer=[date(2026, 12, 22)])
    assert sitio["orden"] == ["22/12/2026"] and len(leer(tmp_path / "ac_20261222_crudo.json")) == 6


def test_un_acuerdo_incompleto_no_se_graba_y_queda_anotado(sitio, tmp_path):
    sitio["acuerdos"] = {"22/12/2026": 12, "10/12/2026": 7}; sitio["de_menos"] = {"22/12/2026": 2}
    assert da.descargar(tmp_path) == [date(2026, 12, 22)]
    assert [p.name for p in tmp_path.glob("ac_*")] == ["ac_20261210_crudo.json"]
    fila = list(csv.DictReader((tmp_path / "faltantes.csv").open(encoding="utf-8")))
    assert [x["acuerdo"] for x in fila] == ["2026-12-22"] and "declara 14 y entregó 12" in fila[0]["error"]
    sitio["de_menos"] = {}
    assert da.descargar(tmp_path) == [] and len(leer(tmp_path / "ac_20261222_crudo.json")) == 12   # se reintenta solo


def test_una_respuesta_truncada_se_reintenta(sitio, tmp_path):
    sitio["acuerdos"] = {"22/12/2026": 25}; sitio["truncar"] = {"22/12/2026": 2}
    assert da.descargar(tmp_path) == [] and len(leer(tmp_path / "ac_20261222_crudo.json")) == 25


def test_frena_a_los_tres_acuerdos_seguidos_sin_bajar(sitio, tmp_path, capsys):
    sitio["acuerdos"] = {f"{d:02d}/12/2026": 12 for d in (1, 2, 3, 4, 5)}; sitio["truncar"] = {k: 99 for k in sitio["acuerdos"]}
    assert len(da.descargar(tmp_path)) == 3 and not list(tmp_path.glob("ac_*"))
    assert "FRENO: 3 acuerdos seguidos sin bajar" in capsys.readouterr().out and len(sitio["orden"]) == 3


def test_frena_si_el_sitio_rechaza_o_contesta_una_pagina(sitio, tmp_path, capsys):
    sitio["acuerdos"] = {"22/12/2026": 12, "10/12/2026": 7}; sitio["pagina_html"] = True
    assert da.descargar(tmp_path) == [date(2026, 12, 22)] and sitio["orden"] == ["22/12/2026"]
    assert "FRENO: el sitio contestó una página en lugar del listado" in capsys.readouterr().out
    sitio["pagina_html"] = False; sitio["rechazo"] = 403
    with pytest.raises(cx.Rechazo): da.descargar(tmp_path)
    assert not list(tmp_path.glob("ac_*"))


def test_la_sesion_que_devuelve_otra_busqueda_no_se_graba(sitio, tmp_path):
    sitio["acuerdos"] = {"22/12/2026": 5}; sitio["cruzada"] = True
    assert da.descargar(tmp_path) == [date(2026, 12, 22)] and not list(tmp_path.glob("ac_*"))
    assert "la sesión devolvió otra búsqueda" in (tmp_path / "faltantes.csv").read_text(encoding="utf-8")


def test_chequeo_cuenta_sin_conectarse(sitio, tmp_path):
    sitio["acuerdos"] = {"03/02/2015": 23, "22/12/2026": 31, "05/03/2020": 10}
    da.descargar(tmp_path); (tmp_path / "ac_20200305_crudo.json").unlink()
    n = sitio["pedidos"]; texto = "\n".join(da.chequear(tmp_path))
    assert sitio["pedidos"] == n
    assert "Acuerdos del calendario: 3 · bajados: 2 · faltan: 1" in texto and "faltan: 2020-03-05" in texto
    assert "Fallos en total: 54 · idAnalisis distintos: 54 · repetidos entre acuerdos: 0" in texto
    assert "  2026: 1 · 31" in texto and "  2015: 1 · 23" in texto and "  Civil: 54" in texto
    assert "Fallos con fecha distinta de la del acuerdo: 0" in texto
    assert da.chequear(tmp_path / "vacia")[-1] == "No hay ningún acuerdo bajado."


@pytest.mark.parametrize("n,rotos", [(171, [33]), (171, [30]), (171, [39]), (25, [24]), (12, [11]), (25, [0]), (60, [13, 45]), (60, [19, 20])])
def test_esquiva_el_registro_roto_y_baja_los_demas(sitio, tmp_path, n, rotos):
    sitio["acuerdos"] = {"12/07/2016": n}; sitio["rotos"] = {"12/07/2016": rotos}
    assert da.descargar(tmp_path) == []
    ids = [r["idAnalisis"] for r in leer(tmp_path / "ac_20160712_crudo.json")]
    assert ids == [f"12/07/2016-{k}" for k in range(n) if k not in rotos]           # todos los demás, en orden
    assert leer(tmp_path / "incompletos.json") == {"2016-07-12": {
        "declarados": n, "bajados": n - len(rotos), "posiciones_que_faltan": [k + 1 for k in rotos]}}
    assert not (tmp_path / "faltantes.csv").exists()


def test_el_hueco_se_ve_y_se_borra_si_despues_llega_entero(sitio, tmp_path, capsys):
    sitio["acuerdos"] = {"12/07/2016": 171}; sitio["rotos"] = {"12/07/2016": [33]}
    da.descargar(tmp_path); salida = capsys.readouterr().out
    assert "170 fallos, INCOMPLETO, el sitio no entrega 1 de 171" in salida and "reintentando (2 de 3)" in salida
    assert "2016-07-12: 170 de 171, faltan las posiciones 34" in "\n".join(da.chequear(tmp_path))
    sitio["rotos"] = {}; da.descargar(tmp_path, rehacer=[date(2016, 7, 12)])
    assert len(leer(tmp_path / "ac_20160712_crudo.json")) == 171 and leer(tmp_path / "incompletos.json") == {}


@pytest.mark.parametrize("desde", [0, 10, 20])
def test_una_caida_del_sitio_no_se_toma_por_registro_roto(sitio, tmp_path, desde):
    sitio["acuerdos"] = {"12/07/2016": 25}; sitio["caido_desde"] = desde
    assert da.descargar(tmp_path) == [date(2016, 7, 12)]
    assert not list(tmp_path.glob("ac_*")) and not (tmp_path / "incompletos.json").exists()
