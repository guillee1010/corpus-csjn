#!/usr/bin/env python3
"""test_tabla_acordadas_csjn.py — H295

tabla_acordadas_csjn.py con datos sintéticos: una fila por documento, el resumen sin etiquetas y con las mismas
palabras, los .md con el mismo texto y los frenos. Y lo publicado: la tabla y la carpeta md/ dicen lo mismo. Sin red.

    python -m pytest scripts/tests/test_tabla_acordadas_csjn.py
"""
import csv
import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
import tabla_acordadas_csjn as ta  # noqa: E402


def fila(i, nro, fecha, detalle="Feriado", expte=None):
    return {"id": i, "fila": {"docId": int(i), "fecha": fecha, "detalle": detalle, "nroDoc": nro, "nroExpe": expte}}


def preparar(d, obs="7,anexo,Anexo de la 25/2006\n"):
    (d / "md").mkdir()
    filas = [fila("9", " 9/2016", "02/03/2016", "Modifica la <a class='x' href=\"y\">1/04</a>\n&amp; otra", "1/2016"),
             fila("7", "25/06", "15/08/2006"), fila("8", "3/1900", "01/02/1900")]
    (d / "indice.jsonl").write_text("\n".join(json.dumps(f) for f in filas), encoding="utf-8")
    (d / "md" / "conversion.csv").write_text(
        "id,metodo,confianza_media,estado\n9,ocr,91.0,md\n7,texto_pdf,,md\n8,ocr,30.1,sin_md_ocr_ilegible\n", encoding="utf-8")
    for i in "79": (d / "md" / f"{i}.md").write_bytes("---\r\nid\r\n---\r\nTexto con ñ\r\n".encode())
    (d / "obs.csv").write_text("id,parte,observacion\n" + obs, encoding="utf-8")


def correr(monkeypatch, d):
    monkeypatch.setattr(sys, "argv", ["x", "--carpeta", str(d), "--salida", str(d / "sal"), "--observaciones", str(d / "obs.csv")])
    ta.main()
    return list(csv.DictReader((d / "sal" / "csjn_acordadas.csv").open(encoding="utf-8", newline="")))


def test_tabla_y_md(tmp_path, monkeypatch):
    preparar(tmp_path)
    f = correr(monkeypatch, tmp_path)
    assert [x["id"] for x in f] == ["8", "7", "9"] and list(f[0]) == ta.COLUMNAS
    assert (f[1]["anio"], f[1]["numero"], f[1]["fecha"], f[1]["parte"]) == ("2006", "25", "2006-08-15", "anexo")
    assert f[2]["resumen"] == "Modifica la 1/04 & otra" and f[2]["enlace"].endswith("ID=9")
    assert [x["tiene_md"] for x in f] == ["0", "1", "1"]
    assert (tmp_path / "sal" / "md" / "9.md").read_bytes() == "---\nid\n---\nTexto con ñ\n".encode()
    assert not (tmp_path / "sal" / "md" / "8.md").exists()


@pytest.mark.parametrize("obs", ["99,anexo,no está\n", "7,cualquiera,x\n"])
def test_frena_por_observaciones(tmp_path, monkeypatch, obs):
    preparar(tmp_path, obs)
    with pytest.raises(SystemExit): correr(monkeypatch, tmp_path)
    assert not (tmp_path / "sal").exists()


def test_frena_si_falta_un_md(tmp_path, monkeypatch):
    preparar(tmp_path); (tmp_path / "md" / "7.md").unlink()
    with pytest.raises(SystemExit): correr(monkeypatch, tmp_path)


def test_lo_publicado():
    f = ta.leer_csv(ta.SALIDA / "csjn_acordadas.csv")
    assert len({x["id"] for x in f}) == len(f)
    assert {x["id"] for x in f if x["tiene_md"] == "1"} == {p.stem for p in (ta.SALIDA / "md").glob("*.md")}
    principales = [(x["anio"], x["numero"]) for x in f if x["parte"] == "acordada"]
    assert len(set(principales)) == len(principales) == len({(x["anio"], x["numero"]) for x in f})
