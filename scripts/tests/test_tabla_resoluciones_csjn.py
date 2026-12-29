#!/usr/bin/env python3
"""test_tabla_resoluciones_csjn.py — H292

tabla_resoluciones_csjn.py con datos sintéticos: una fila por resolución sin perder campos, la publicable sin el
detalle, los números que faltan por año y los frenos ante una fecha o un tema inesperados. Sin red.

    python -m pytest scripts/tests/test_tabla_resoluciones_csjn.py
"""
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "analisis"))
import tabla_resoluciones_csjn as tr  # noqa: E402


def res(i, fecha, nro, **mas):
    r = {"docId": i, "fecha": fecha, "detalle": "Licencia a Juana PÉREZ", "tipoDocId": "RES", "nroDoc": nro, "nroExpe": "1/2004",
         "pathTemas": "Asuntos Administrativos - Personal - Licencias - Con goce de haberes", "descripcionTipo": "Resolución",
         "descripcionTipoPlural": "Resoluciones", "fechaCompleta": "x"}
    r.update(mas); return r


def correr(monkeypatch, d):
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(d)]); tr.main()
    leer = lambda n: list(csv.DictReader((d / n).open(encoding="utf-8", newline="")))  # noqa: E731
    return leer("resoluciones_csjn.csv"), leer("resoluciones_csjn_publicable.csv"), leer("resoluciones_csjn_anios.csv")


def test_tablas(tmp_path, monkeypatch, capsys):
    a = [res(2, "05/03/2004", "4", detalle="<p>Pago a\r\nGÓMEZ &amp; Cía</p>", pathTemas="Asuntos Administrativos - Varios"),
         res(1, "05/03/2004", "2"), res(3, "06/03/2004", "12/03", detalle=None, nroExpe=None)]
    crudo = tmp_path / "res_2004_crudo.json"; crudo.write_text(json.dumps(a), encoding="utf-8"); antes = crudo.read_bytes()
    (tmp_path / "res_2005_crudo.json").write_text(json.dumps([res(9, "01/02/2005", "1")]), encoding="utf-8")
    filas, pub, anios = correr(monkeypatch, tmp_path)
    assert [f["doc_id"] for f in filas] == ["1", "2", "3", "9"]
    assert list(filas[0]) == tr.DERIVADAS + [tr.columna(k) for k in tr.DEL_SITIO]
    f = filas[1]
    assert (f["fecha_iso"], f["numero"], f["tema_2"], f["tema_3"], f["detalle_texto"]) == ("2004-03-05", "4", "Varios", "", "Pago a GÓMEZ & Cía")
    assert filas[0]["tema_4"] == "Con goce de haberes" and filas[2]["numero"] == "" and filas[2]["nro_doc"] == "12/03"
    assert not set(pub[0]) & {"detalle", "detalle_texto"} and len(pub) == 4 and len(pub[0]) == len(filas[0]) - 2
    assert "PÉREZ" not in (tmp_path / "resoluciones_csjn_publicable.csv").read_text(encoding="utf-8")
    assert (anios[0]["n_resoluciones"], anios[0]["ultimo_numero"], anios[0]["numeros_que_faltan"]) == ("3", "4", "2")
    assert anios[1]["numeros_que_faltan"] == "0" and crudo.read_bytes() == antes
    assert "leyendo años: 2 de 2 (100 %)" in capsys.readouterr().out


@pytest.mark.parametrize("cambio,msj", [({"fecha": "05/03/2005"}, "fecha inesperada"), ({"pathTemas": "a - b - c - d - e"}, "más de 4")])
def test_frena(tmp_path, monkeypatch, cambio, msj):
    (tmp_path / "res_2004_crudo.json").write_text(json.dumps([{**res(1, "05/03/2004", "1"), **cambio}]), encoding="utf-8")
    with pytest.raises(SystemExit, match=msj): correr(monkeypatch, tmp_path)


def test_un_numero_mal_cargado_no_infla_los_que_faltan():
    filas = [{"anio": "2008", "fecha_iso": "2008-01-02", "numero": str(n)} for n in [*range(1, 151), *range(153, 201), 24360]]
    a = tr.por_anio(filas)[0]
    assert (a["ultimo_numero"], a["numeros_que_faltan"], a["numeros_fuera_de_serie"]) == (200, 2, 1)
