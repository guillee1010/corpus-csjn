#!/usr/bin/env python3
"""test_descargar_resoluciones_csjn.py — H285

Prueba la descarga de resoluciones (descargar_resoluciones_csjn.py 0.1) contra un servidor local que imita a la página
de resoluciones y a sus fallas: token vencido, totales que no coinciden, respuestas truncadas, rechazos y una página
sin token. No hace pedidos al sitio real.

    python -m pytest scripts/tests/test_descargar_resoluciones_csjn.py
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
import descargar_resoluciones_csjn as dr  # noqa: E402

HOY = date(2026, 12, 28)


@pytest.fixture
def sitio(monkeypatch):
    """e["por_anio"] = {año: cantidad} · e["de_menos"], e["truncar"], e["rechazo"], e["sin_token"], e["vence"]"""
    e = {"por_anio": {}, "de_menos": {}, "truncar": {}, "rechazo": None, "sin_token": False, "vence": 0,
         "sesion": 0, "pedidos": 0, "posts": [], "orden": []}

    def fila(anio, k): return {"docId": anio * 100000 + k, "fecha": f"15/06/{anio}", "detalle": f"resolución {k}", "tipoDocId": "RES",
                                "nroDoc": str(k), "nroExpe": "", "pathTemas": "Asuntos Administrativos - Personal - Promociones",
                                "descripcionTipo": "Resolución", "mail": "x@y.z"}

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass

        def responder(self, cuerpo, cookie=None):
            self.send_response(200)
            if cookie: self.send_header("Set-Cookie", f"S={cookie}; Path=/")
            self.end_headers(); self.wfile.write(cuerpo.encode())

        def do_GET(self):
            e["pedidos"] += 1
            if e["rechazo"]: self.send_error(e["rechazo"]); return
            e["sesion"] += 1
            self.responder("<html>sin nada</html>" if e["sin_token"] else
                           f'<html><script>var token = "tok{e["sesion"]}";\nvar header = "X-CSRF-TOKEN";</script></html>', e["sesion"])

        def do_POST(self):
            e["pedidos"] += 1
            q = json.loads(self.rfile.read(int(self.headers["Content-Length"])).decode())
            e["posts"].append(q)
            if e["rechazo"]: self.send_error(e["rechazo"]); return
            if e["vence"] > 0: e["vence"] -= 1; self.send_error(403); return
            if self.headers.get("X-CSRF-TOKEN") != f"tok{e['sesion']}" or self.headers.get("Cookie") != f"S={e['sesion']}":
                self.send_error(403); return
            f = q["formBusqueda"]; d, h, i = f["fechaDesde_a"], f["fechaHasta_a"], q["start"]
            assert q["length"] == 20 and f["subTema"] == "0" and f["fechaDesde"] == ""
            if not d:
                todas = [fila(a, k) for a in sorted(e["por_anio"], reverse=True) for k in range(e["por_anio"][a])]
                self.responder(json.dumps({"draw": 1, "recordsTotal": len(todas), "recordsFiltered": len(todas), "data": todas[i:i + 20]})); return
            assert d[:6] == "01/01/" and h[:6] == "31/12/" and d[6:] == h[6:]
            anio = int(d[6:]); n = e["por_anio"].get(anio, 0)
            if not i: e["orden"].append(anio)
            txt = json.dumps({"draw": 1, "recordsTotal": n, "recordsFiltered": n + e["de_menos"].get(anio, 0),
                              "data": [fila(anio, k) for k in range(i, min(i + 20, n))]})
            if e["truncar"].get(anio, 0) > 0 and i: e["truncar"][anio] -= 1; txt = txt[:-9]
            self.responder(txt)

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    monkeypatch.setattr(dr, "R", f"http://127.0.0.1:{srv.server_port}"); monkeypatch.setattr(cx, "PAUSA", 0)
    yield e
    srv.shutdown()


def leer(ruta): return json.loads(Path(ruta).read_text(encoding="utf-8"))


def test_baja_hasta_sumar_el_total_y_retoma(sitio, tmp_path, capsys):
    sitio["por_anio"] = {2026: 45, 2025: 20, 2024: 0, 2023: 7, 1996: 3}
    assert dr.descargar(tmp_path, hoy=HOY) == []
    assert sitio["orden"] == list(range(2026, 1995, -1))                      # de lo nuevo a lo viejo y no pide 1995
    assert dr.en_disco(tmp_path) == {**dict.fromkeys(range(1996, 2027), 0), 2026: 45, 2025: 20, 2023: 7, 1996: 3}
    regs = leer(tmp_path / "res_2026_crudo.json")
    assert len({r["docId"] for r in regs}) == 45 and all("mail" not in r for r in regs)
    assert leer(tmp_path / "declarado.json") == {"total": 75, "fecha": "2026-12-28"}
    salida = capsys.readouterr().out
    assert "2026: 45 resoluciones, completo · van 45 de 75 (60 %)" in salida and "45 de 45 resoluciones (100 %)" in salida
    n = sitio["pedidos"]
    assert dr.descargar(tmp_path, hoy=HOY) == [] and sitio["pedidos"] == n + 2   # la página y el total, nada más
    assert not (tmp_path / "faltantes.csv").exists()


def test_rango_de_anios_y_rehacer_el_anio_en_curso(sitio, tmp_path, capsys):
    sitio["por_anio"] = {2026: 5, 2025: 4, 2020: 3}
    dr.descargar(tmp_path, 2025, 2026, hoy=HOY)
    assert dr.en_disco(tmp_path) == {2025: 4, 2026: 5}
    sitio["por_anio"][2026] = 9; sitio["orden"].clear(); capsys.readouterr()
    dr.descargar(tmp_path, 2026, 2026, hoy=HOY)
    assert sitio["orden"] == [] and dr.en_disco(tmp_path)[2026] == 5            # ya estaba: no lo vuelve a pedir
    dr.descargar(tmp_path, 2026, 2026, rehacer=[2026], hoy=HOY)
    assert sitio["orden"] == [2026] and dr.en_disco(tmp_path)[2026] == 9


def test_avisa_si_no_llega_al_total(sitio, tmp_path, capsys):
    sitio["por_anio"] = {2026: 5, 1980: 2}                                      # dos que ningún año del rango entrega
    assert dr.descargar(tmp_path, hoy=HOY) == []
    assert sitio["orden"][-1] == dr.PISO and "faltan 2" in capsys.readouterr().out
    assert "diferencia: 2" in "\n".join(dr.chequear(tmp_path))


def test_un_anio_incompleto_no_se_graba_y_queda_anotado(sitio, tmp_path):
    sitio["por_anio"] = {2026: 25, 2025: 7}; sitio["de_menos"] = {2026: 2}
    assert dr.descargar(tmp_path, 2026, 2025, hoy=HOY) == [2026]
    assert dr.en_disco(tmp_path) == {2025: 7}
    fila = list(csv.DictReader((tmp_path / "faltantes.csv").open(encoding="utf-8")))
    assert [x["anio"] for x in fila] == ["2026"] and "declara 27 y entregó 25" in fila[0]["error"]
    sitio["de_menos"] = {}
    assert dr.descargar(tmp_path, 2026, 2025, hoy=HOY) == [] and dr.en_disco(tmp_path)[2026] == 25


def test_una_respuesta_truncada_se_reintenta(sitio, tmp_path):
    sitio["por_anio"] = {2026: 45}; sitio["truncar"] = {2026: 2}
    assert dr.descargar(tmp_path, 2026, 2026, hoy=HOY) == [] and dr.en_disco(tmp_path) == {2026: 45}


def test_un_token_vencido_abre_una_sesion_nueva_y_dos_seguidos_frenan(sitio, tmp_path, capsys):
    sitio["por_anio"] = {2026: 45, 2025: 3}; sitio["vence"] = 1
    assert dr.descargar(tmp_path, 2026, 2025, hoy=HOY) == [] and sitio["sesion"] == 2
    for p in tmp_path.glob("res_*"): p.unlink()
    sitio["sesion"] = 0; sitio["vence"] = 0
    s = dr.Sitio(); sitio["vence"] = 2
    with pytest.raises(cx.Rechazo): s.hoja("01/01/2026", "31/12/2026", 0)
    assert sitio["sesion"] == 2                                                 # una sola sesión nueva


def test_frena_si_rechaza_si_no_hay_token_o_si_fallan_tres(sitio, tmp_path, capsys):
    sitio["por_anio"] = {a: 25 for a in range(2020, 2027)}
    sitio["sin_token"] = True
    with pytest.raises(cx.Rechazo, match="no trae el token"): dr.descargar(tmp_path, hoy=HOY)
    sitio["sin_token"] = False; sitio["rechazo"] = 429
    with pytest.raises(cx.Rechazo): dr.descargar(tmp_path, hoy=HOY)
    sitio["rechazo"] = None; sitio["truncar"] = {a: 99 for a in sitio["por_anio"]}
    assert dr.descargar(tmp_path, hoy=HOY) == [2026, 2025, 2024] and not list(tmp_path.glob("res_*"))
    assert "FRENO: 3 años seguidos sin bajar" in capsys.readouterr().out


def test_chequeo_cuenta_sin_conectarse(sitio, tmp_path):
    sitio["por_anio"] = {2026: 45, 2025: 20}
    dr.descargar(tmp_path, hoy=HOY)
    n = sitio["pedidos"]; texto = "\n".join(dr.chequear(tmp_path))
    assert sitio["pedidos"] == n
    assert "El sitio declaraba 65 resoluciones el 2026-12-28 · bajadas: 65 · diferencia: 0" in texto
    assert "docId distintos: 65 · repetidos entre años: 0" in texto and "  2026: 45" in texto
    assert "  RES · Resolución: 65" in texto and "  Asuntos Administrativos - Personal: 65" in texto
    assert "Resoluciones con fecha de otro año que el del archivo: 0" in texto
    assert dr.chequear(tmp_path / "vacia")[-1] == "No hay ningún año bajado."
