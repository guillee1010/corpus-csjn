#!/usr/bin/env python3
"""test_descarga_sitio_falso.py — M66

Prueba la descarga de sumarios (cruce_sjconsulta.py 0.9 y descargar_sjconsulta.py 0.5) contra un servidor local que imita
al sitio y a sus fallas: registros que no puede entregar, respuestas truncadas, totales que no coinciden con lo que
entrega, fechas sin día ni mes, sesiones, rechazos y cortes de conexión. No hace pedidos al sitio real.

    python -m pytest scripts/tests/test_descarga_sitio_falso.py
"""
import csv
import json
import re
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
import descargar_sjconsulta as ds  # noqa: E402

TAM = 5


@pytest.fixture
def sitio(monkeypatch):
    """e["datos"] = {id: (desde, hasta)} · e["rotos"] = {id: "500" | "truncado"} · e["rechazo"], e["de_menos"], e["redondea"]"""
    e = {"datos": {}, "rotos": {}, "rechazo": None, "de_menos": 0, "redondea": False, "sesion": 0, "res": {}, "busquedas": [], "pedidos": 0}
    f = lambda s: date(*map(int, reversed(s.split("/"))))

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def responder(self, cuerpo, cookie=None):
            self.send_response(200)
            if cookie: self.send_header("Set-Cookie", f"S={cookie}; Path=/")
            self.end_headers(); self.wfile.write(cuerpo.encode())

        def do_GET(self):
            e["pedidos"] += 1
            if e["rechazo"]: self.send_error(e["rechazo"]); return
            if "consulta.html" in self.path: e["sesion"] += 1; self.responder("ok", e["sesion"]); return
            lista = e["res"][self.headers["Cookie"]]
            i = int(self.path.split("=")[1])
            if e["redondea"]: i -= i % TAM
            pag = lista[i:i + TAM]
            malo = next((e["rotos"][x] for x in pag if x in e["rotos"]), None)
            if malo == "500": self.send_error(500); return
            txt = json.dumps([{"id": x, "tomo": 328, "fechaString": "x"} for x in pag])
            self.responder(txt[:-9] if malo else txt)

        def do_POST(self):
            e["pedidos"] += 1
            if e["rechazo"]: self.send_error(e["rechazo"]); return
            q = urllib.parse.parse_qs(self.rfile.read(int(self.headers["Content-Length"])).decode())
            a, b = q["filter.fechaDesde"][0], q["filter.fechaHasta"][0]
            e["busquedas"].append((a, b))
            lista = [k for k, (x, y) in e["datos"].items() if x <= f(b) and y >= f(a)]
            e["res"][self.headers["Cookie"]] = lista
            self.responder(f'totalResultados = "{len(lista) + e["de_menos"]}"')

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(cx, "B", f"http://127.0.0.1:{srv.server_port}"); monkeypatch.setattr(cx, "PAUSA", 0)
    e["srv"] = srv
    yield e
    srv.shutdown()


def ids(ruta): return {r["id_sumario"] for r in json.loads(Path(ruta).read_text(encoding="utf-8"))}


def dia(a, m, d): return date(a, m, d), date(a, m, d)


def anio_con_dias(a, por_mes=12):
    return {a * 10000 + m * 100 + k: dia(a, m, 1 + k * 2) for m in range(1, 13) for k in range(por_mes)}


def test_de_lo_nuevo_a_lo_viejo_y_retoma(sitio, tmp_path):
    sitio["datos"] = {**anio_con_dias(2005), **anio_con_dias(2004)}
    assert ds.descargar_rango(2005, 2004, tmp_path) == []
    meses = [b[0][3:] for b in sitio["busquedas"] if b[1][:2] != b[0][:2] and not (b[0][:5] == "01/01" and b[1][:5] == "31/12")]
    assert [m for i, m in enumerate(meses) if m != "06/2005" or i][:3] == ["12/2005", "11/2005", "10/2005"]
    assert {x for p in tmp_path.glob("sj_*") for x in ids(p)} == set(sitio["datos"]) and len(list(tmp_path.glob("sj_*"))) == 24
    n = sitio["pedidos"]
    assert ds.descargar_rango(2005, 2004, tmp_path) == [] and sitio["pedidos"] == n      # no vuelve a pedir nada
    assert ds.periodos(2004, 2005)[0] == (2004, 1) and ds.periodos(2005, 2004)[-1] == (2004, 1)


@pytest.mark.parametrize("tipo", ["500", "truncado"])
@pytest.mark.parametrize("redondea", [False, True])
def test_un_registro_roto_no_arrastra_al_mes(sitio, tmp_path, tipo, redondea):
    sitio["datos"] = {**anio_con_dias(2005), **{900 + k: dia(2005, 3, 25) for k in range(23)}}
    sitio["rotos"] = {911: tipo}; sitio["redondea"] = redondea
    assert ds.descargar_rango(2005, 2005, tmp_path) == []
    marzo = ids(tmp_path / "sj_200503_crudo.json")
    esperado = {k for k, (d, _) in sitio["datos"].items() if d.month == 3}
    assert 911 not in marzo and marzo < esperado and len(esperado - marzo) <= TAM
    fila = list(csv.DictReader((tmp_path / "faltantes.csv").open(encoding="utf-8")))
    assert [(x["periodo"], x["dia"]) for x in fila] == [("200503", "25")]
    assert int(fila[0]["declarados"]) - int(fila[0]["guardados"]) == len(esperado - marzo)
    assert "(faltantes.csv): 1 ['200503']" in "\n".join(ds.chequear(tmp_path)[0])


def test_un_total_que_no_coincide_no_pasa_por_completo(sitio, tmp_path):
    sitio["datos"] = anio_con_dias(2005); sitio["de_menos"] = 1
    with pytest.raises(RuntimeError, match="incompleto"): cx.bajar("01/03/2005", "31/03/2005")
    ds.rescatar_mes(2005, 3, tmp_path)
    assert len(ids(tmp_path / "sj_200503_crudo.json")) == 12 and (tmp_path / "faltantes.csv").exists()


def test_el_rescate_muestra_un_renglon_por_dia(sitio, tmp_path, capsys):
    sitio["datos"] = {**anio_con_dias(2005), **{900 + k: dia(2005, 3, 25) for k in range(23)}}
    sitio["rotos"] = {911: "500"}
    ds.rescatar_mes(2005, 3, tmp_path)
    renglones = [x for x in capsys.readouterr().out.splitlines() if " día " in x and " de 31:" in x]
    assert [int(re.search(r"día (\d+) de 31:", x)[1]) for x in renglones] == list(range(1, 32))   # uno por día, en orden
    assert renglones[0] == "  03/2005 día 1 de 31: total declarado 1 · descargados 1"
    assert renglones[1] == "  03/2005 día 2 de 31: total declarado 0 · descargados 0"
    m = re.fullmatch(r"  03/2005 día 25 de 31: total declarado (\d+) · descargados (\d+) · faltan (\d+)", renglones[24])
    assert m and int(m[1]) == 23 and int(m[1]) - int(m[2]) == int(m[3]) > 0
    assert [i + 1 for i, x in enumerate(renglones) if "faltan" in x] == [25]                       # solo el día con pérdida
    fila = list(csv.DictReader((tmp_path / "faltantes.csv").open(encoding="utf-8")))
    assert [(x["dia"], x["declarados"], x["guardados"]) for x in fila] == [("25", m[1], m[2])]     # lo mismo que se anota


def test_anio_sin_dia_ni_mes_se_pide_una_vez(sitio, tmp_path):
    todo = date(1866, 1, 1), date(1866, 12, 31)
    sitio["datos"] = {**{k: todo for k in range(1, 41)}, 50: dia(1866, 11, 3)}
    assert ds.descargar_rango(1866, 1865, tmp_path) == []
    assert sorted(p.name for p in tmp_path.glob("sj_*")) == ["sj_186500_crudo.json", "sj_186600_crudo.json"]
    assert ids(tmp_path / "sj_186600_crudo.json") == set(sitio["datos"]) and ids(tmp_path / "sj_186500_crudo.json") == set()
    n = sitio["pedidos"]; ds.descargar_rango(1866, 1865, tmp_path); assert sitio["pedidos"] == n
    assert "meses que faltan entre el primero y el último: 0" in "\n".join(ds.chequear(tmp_path)[0])


def test_anio_entero_con_un_registro_roto(sitio, tmp_path):
    sitio["datos"] = {k: (date(1866, 1, 1), date(1866, 12, 31)) for k in range(1, 41)}; sitio["rotos"] = {17: "500"}
    assert ds.descargar_rango(1866, 1866, tmp_path) == []
    assert len(ids(tmp_path / "sj_186600_crudo.json")) >= 40 - TAM and "186600" in (tmp_path / "faltantes.csv").read_text()


def test_termina_un_anio_empezado_por_mes(sitio, tmp_path):
    sitio["datos"] = {k: (date(1867, 1, 1), date(1867, 12, 31)) for k in range(1, 8)}
    for m in range(1, 12): cx.grabar(tmp_path / f"sj_1867{m:02d}_crudo.json", [], None)
    assert ds.descargar_rango(1867, 1867, tmp_path) == [] and ids(tmp_path / "sj_186712_crudo.json") == set(range(1, 8))
    assert not (tmp_path / "sj_186700_crudo.json").exists()


@pytest.mark.parametrize("codigo", [403, 429])
def test_frena_ante_un_rechazo_sin_insistir(sitio, tmp_path, codigo, capsys):
    sitio["rechazo"] = codigo
    try: fallidos = ds.descargar_rango(2005, 1990, tmp_path)
    finally: salida = capsys.readouterr().out
    assert len(fallidos) == 1 and "FRENO" in salida and sitio["pedidos"] == 1 and not list(tmp_path.glob("sj_*"))


def test_frena_si_se_cae_la_conexion(sitio, tmp_path, capsys):
    sitio["srv"].shutdown(); sitio["srv"].server_close()
    assert len(ds.descargar_rango(2005, 1990, tmp_path)) == 3
    assert "FRENO: 3 períodos seguidos" in capsys.readouterr().out and not list(tmp_path.iterdir())


def test_un_corte_al_grabar_no_deja_un_archivo_a_medias(tmp_path, monkeypatch):
    original = Path.write_text
    def corta(self, texto, **k): original(self, texto[:5], **k); raise KeyboardInterrupt
    monkeypatch.setattr(Path, "write_text", corta)
    with pytest.raises(KeyboardInterrupt): cx.grabar(tmp_path / "sj_200501_crudo.json", [{"id_sumario": 1}])
    assert not (tmp_path / "sj_200501_crudo.json").exists()
