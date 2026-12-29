#!/usr/bin/env python3
"""test_descargar_oficina_estadisticas.py — H294

descargar_oficina_estadisticas.py contra un Tableau de mentira: baja, arma, retoma sin volver a pedir, guarda
aparte una publicación nueva y frena ante un captcha. Sin red.

    python -m pytest scripts/tests/test_descargar_oficina_estadisticas.py
"""
import csv
import json
import sys
import types
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "auxiliares"))
import descargar_oficina_estadisticas as de  # noqa: E402

INFORME = ("prueba", "Informe de prueba", "Libro", "Vista")


def columna(caption, fn, tipo, *lugares):
    return {"fieldCaption": caption, "fn": fn, "dataType": tipo,
            "paneIndices": [p for p, _ in lugares], "columnIndices": [c for _, c in lugares]}


def lista(valores=(), alias=()):
    return {"valueIndices": list(valores), "aliasIndices": list(alias), "tupleIds": []}


# Materia y cantidad, con un total ("Todo" sale de los textos, posición -1) y un porcentaje que repite el nombre.
SIMPLE = {"vizDataColumns": [{"fn": "[tuple_id]", "paneIndices": [0], "columnIndices": [0]},
                             columna("MATERIA", "m", "cstring", (0, 1)), columna("REC(casos)", "n", "integer", (0, 2)),
                             columna("REC(casos)", "pct", "real", (0, 3))],
          "paneColumnsList": [{"vizPaneColumns": [lista([1, 2]), lista([1, 2], [-1, 2]), lista(alias=[0, 1]), lista(alias=[0, 1])]}]}
# Dos paneles: el segundo tiene el total y no trae la materia.
DOBLE = {"vizDataColumns": [columna("MATERIA", "m", "cstring", (0, 0)), columna("REC(casos)", "n", "integer", (0, 1), (1, 0))],
         "paneColumnsList": [{"vizPaneColumns": [lista(alias=[1, 2]), lista(alias=[1, 0])]}, {"vizPaneColumns": [lista(alias=[0])]}]}
PANTALLAS = {7: ("Presentación", {}, "client"), 3: ("Casos  por materia", {"Hoja 1": SIMPLE, "Hoja (2)": DOBLE}, "client"),
             5: ("Duración", {"Tiempo": None}, "server")}


def respuesta(sp, con_datos=True):
    _, hojas, modo = PANTALLAS[sp]
    zonas = {str(i): {"worksheet": h, "presModelHolder": {"visual": {"vizData": {"paneColumnsData": d}} if d and con_datos else {"vizData": {}}}}
             for i, (h, d) in enumerate(hojas.items())}
    zonas["99"] = {"presModelHolder": None}
    flip = {"activeStoryPointId": sp, "storyPoints": {str(sp): {"dashboardPresModel": {"zones": zonas}}}}
    segmentos = {"0": {"dataColumns": [{"dataType": "integer", "dataValues": [30, 10]}, {"dataType": "cstring", "dataValues": ["Todo", "%all%", "Penal"]}]},
                 "1": {"dataColumns": [{"dataType": "real", "dataValues": [1, 0.25]}]}}
    apm = {"renderMode": f"render-mode-{modo}", "dataDictionary": {"dataSegments": segmentos},
           "workbookPresModel": {"zones": {"1": {"presModelHolder": {"flipboard": flip}}}}}
    return {"vqlCmdResponse": {"layoutStatus": {"applicationPresModel": apm}}}


class Sitio:
    """Contesta como Tableau: exige el encabezado de sesión y, si se pide la pantalla abierta, no manda los datos."""
    def __init__(self, abre_en=3):
        self.publicado, self.revision, self.captcha, self.abre_en = 1797986898993, "5.7", False, abre_en
        self.pedidos, self.actual = [], abre_en

    def Session(self):
        sitio = self

        class S:
            headers = {}
            get = lambda s, url, **k: sitio.contestar(s, url, k)  # noqa: E731
            post = lambda s, url, **k: sitio.contestar(s, url, k)  # noqa: E731
        S.headers = {}
        return S()

    def contestar(self, s, url, k):
        self.pedidos.append(url)
        def r(cuerpo, estado=200, **h):
            b = (cuerpo if isinstance(cuerpo, str) else json.dumps(cuerpo, ensure_ascii=False)).encode("utf-8")
            return types.SimpleNamespace(content=b, text=b.decode("utf-8"), status_code=estado, json=lambda: json.loads(b), headers=h)
        if "single_workbook" in url:
            return r({"lastPublishDate": self.publicado, "revision": self.revision})
        if "startSession" in url:
            if self.captcha:
                return r("<html>", 405, **{"x-amzn-waf-action": "captcha"})
            self.actual = self.abre_en
            return r({"vizql_root": "/vizql", "sessionid": "S", "sheetId": "Una%20Vista"}, **{de.ENCABEZADO: "T"})
        if s.headers.get(de.ENCABEZADO) != "T":
            return r("", 410)
        if "bootstrapSession" in url:
            a = json.dumps({"sheetsInfo": [{"sheet": "Vista", "isPublished": True}, {"sheet": "Otra vista", "isPublished": True},
                                           {"sheet": "Interna", "isPublished": False}], "flipboard": {"activeStoryPointId": self.abre_en}, "nav": {"storypointNavItems": [
                {"storyPointId": i, "storyPointCaption": t} for i, (t, _, _) in PANTALLAS.items()]}}, ensure_ascii=False)
            return r(f"{len(a)};{a}2;{{}}")
        assert k["files"]["storyboard"] == (None, "Una Vista")
        sp = int(k["files"]["storyPointId"][1])
        misma, self.actual = sp == self.actual, sp
        return r(respuesta(sp, con_datos=not misma))


@pytest.fixture
def sitio(monkeypatch, tmp_path):
    s = Sitio()
    monkeypatch.setitem(sys.modules, "requests", s)
    monkeypatch.setattr(de, "INFORMES", [INFORME])
    monkeypatch.setattr(de, "CRUDO", tmp_path / "crudo"); monkeypatch.setattr(de, "SALIDA", tmp_path / "salida")
    s.carpeta = tmp_path
    return s


def correr(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["x", "--pausa", "0", *args]); de.main()


def leer(ruta):
    return list(csv.DictReader(ruta.open(encoding="utf-8", newline="")))


def test_baja_y_arma(sitio, monkeypatch, capsys):
    correr(monkeypatch)
    d = sitio.carpeta / "salida"
    assert leer(d / "prueba" / "Casos_por_materia__Hoja_1.csv") == [
        {"MATERIA-value": "%all%", "MATERIA-alias": "Todo", "REC(casos)-alias": "30", "REC(casos)-pct-alias": "1"},
        {"MATERIA-value": "Penal", "MATERIA-alias": "Penal", "REC(casos)-alias": "10", "REC(casos)-pct-alias": "0.25"}]
    assert leer(d / "prueba" / "Casos_por_materia__Hoja_2.csv") == [
        {"panel": "1", "MATERIA-alias": "%all%", "REC(casos)-alias": "10"},
        {"panel": "1", "MATERIA-alias": "Penal", "REC(casos)-alias": "30"},
        {"panel": "2", "MATERIA-alias": "", "REC(casos)-alias": "30"}]
    assert [(f["pantalla"], f["hoja"], f["estado"], f["paneles"]) for f in leer(d / "prueba" / "_indice.csv")] == [
        ("Presentación", "", "sin_graficos", ""), ("Casos por materia", "Hoja 1", "datos", "1"),
        ("Casos por materia", "Hoja (2)", "datos", "2"), ("Duración", "Tiempo", "imagen", "")]
    [f] = leer(d / "informes.csv")
    assert (f["fecha_publicacion"], f["revision"], f["pantallas"], f["tablas"], f["graficos_sin_datos"]) == ("2026-12-22", "5.7", "3", "2", "1")
    s = capsys.readouterr().out
    assert "100 %  pantalla 3 de 3" in s and "también la pestaña 'Otra vista'" in s and "'Vista'" not in s and "Interna" not in s


def test_no_vuelve_a_pedir_y_guarda_aparte_lo_nuevo(sitio, monkeypatch):
    correr(monkeypatch, "--solo-bajar"); hechos = len(sitio.pedidos)
    correr(monkeypatch, "--solo-bajar")
    assert len(sitio.pedidos) == hechos + 1       # solo la ficha, para ver si se volvió a publicar
    sitio.publicado += 86_400_000 * 10; sitio.revision = "5.8"
    correr(monkeypatch)
    assert sorted(p.name for p in (sitio.carpeta / "crudo" / "prueba").iterdir()) == ["2026-12-22_r5.7", "2027-01-01_r5.8"]
    assert leer(sitio.carpeta / "salida" / "informes.csv")[0]["revision"] == "5.8"


def test_frena_ante_un_captcha(sitio, monkeypatch):
    sitio.captcha = True
    with pytest.raises(SystemExit, match="captcha"): correr(monkeypatch)
    assert not (sitio.carpeta / "salida").exists()
    assert not any("bootstrap" in p for p in sitio.pedidos)


def test_un_comando_rechazado_no_pasa_por_pantalla_vacia():
    r = {"vqlCmdResponse": {"layoutStatus": {"applicationPresModel": {}}, "cmdResultList": [{"errorMessage": "bad value: storyboard\n"}]}}
    with pytest.raises(de.Frenado, match="bad value: storyboard"): de.leer_pantalla(r)


def test_un_grafico_sin_datos_que_no_es_imagen_frena():
    with pytest.raises(de.Frenado, match="vino sin datos"): de.leer_pantalla(respuesta(3, con_datos=False))


def test_comparar(tmp_path, capsys):
    for d, filas in (("a", "x,y\n1,2\n3,4\n"), ("b", "x\n3\n9\n")):
        (tmp_path / d).mkdir(); (tmp_path / d / "t.csv").write_text(filas, encoding="utf-8")
    de.comparar(tmp_path / "a", tmp_path / "b")
    s = capsys.readouterr().out
    assert "columna nueva: y" in s and "1 iguales, 1 solo en la nueva, 1 solo en la vieja" in s
