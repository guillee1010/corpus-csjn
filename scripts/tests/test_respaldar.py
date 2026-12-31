#!/usr/bin/env python3
"""test_respaldar.py — H311

scripts/auxiliares/respaldar.py copia el proyecto a otro disco. Con un proyecto de prueba comprueba que el zip y las
descargas se recuperan idénticos, que no entra lo que tiene que quedar afuera, que la ventana recibe el avance de las
cuatro etapas y el registro no, que sin consola corre igual y que una segunda corrida no repite las descargas.

    python -m pytest scripts/tests/test_respaldar.py
"""
import io
import os
import sys
import time
import zipfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "auxiliares"))
import respaldar as rs  # noqa: E402

pide_zstd = pytest.mark.skipif(rs.zstd is None, reason="el respaldo pide Python 3.14")


@pytest.fixture
def proyecto(tmp_path, monkeypatch):
    raiz = tmp_path / "proyecto"
    cruda = raiz / rs.CRUDAS[1] / "1987.jsonl"
    for ruta, contenido in {raiz / "a.md": b"texto\n" * 1000, raiz / "vacio.txt": b"", raiz / ".env": b"clave",
                            raiz / ".git" / "HEAD": b"ref", cruda: b"sumario\n" * 5000}.items():
        ruta.parent.mkdir(parents=True, exist_ok=True)
        ruta.write_bytes(contenido)
    viejo = time.time() - 3600
    os.utime(cruda, (viejo, viejo))
    monkeypatch.setattr(rs, "RAIZ", raiz)
    return raiz, tmp_path / "respaldos", cruda


def correr(destino, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["respaldar.py", "--destino", str(destino)])
    with pytest.raises(SystemExit) as fin:
        rs.main()
    return fin.value.code


@pide_zstd
def test_respaldo_completo_con_avance(proyecto, monkeypatch, capsys):
    raiz, destino, cruda = proyecto
    ventana, original = io.StringIO(), rs.Avance
    monkeypatch.setattr(rs, "Avance", lambda: original(ventana))
    assert correr(destino, monkeypatch) == 0
    with zipfile.ZipFile(next((destino / "trabajo").glob("*.zip"))) as z:
        assert sorted(z.namelist()) == ["a.md", "vacio.txt"]
        assert z.read("a.md") == (raiz / "a.md").read_bytes()
    copia = destino / "descargas" / "sjconsulta_historico" / "1987.jsonl.zst"
    with rs.zstd.open(copia, "rb") as f:
        assert f.read() == cruda.read_bytes()
    registro = capsys.readouterr().out
    assert registro.splitlines()[-1].startswith("[PASS] respaldo en ")
    for etapa in ("[1/4]", "[2/4]", "[3/4]", "[4/4]"):
        assert f"\r{etapa}" in ventana.getvalue()
        assert etapa not in registro

    assert correr(destino, monkeypatch) == 0
    assert "Descargas: 0 nuevas" in capsys.readouterr().out


@pide_zstd
def test_sin_consola_corre_igual(proyecto, monkeypatch):
    def sin_consola(*a, **k):
        if a[0] in ("CONOUT$", "/dev/tty"):
            raise OSError("sin consola")
        return open(*a, **k)
    monkeypatch.setattr(rs, "open", sin_consola, raising=False)
    assert correr(proyecto[1], monkeypatch) == 0


def test_renglon_de_avance(monkeypatch):
    ahora = [100.0]
    monkeypatch.setattr(rs.time, "monotonic", lambda: ahora[0])
    ventana = io.StringIO()
    av = rs.Avance(ventana)
    av.empezar("[1/4] Armar el zip", 400_000_000)
    ahora[0] += 30
    av.sumar(100_000_000)
    assert av.texto() == "[1/4] Armar el zip: 25%, 100 de 400 MB, lleva 30 s, faltan 1 min 30 s"
    assert av.texto() in ventana.getvalue()
    av.sumar(300_000_000)
    assert "99%" in av.texto()   # 100 % recién al terminar
    av.terminar()
    assert ventana.getvalue().rstrip().endswith("[1/4] Armar el zip: listo, 400 MB en 30 s")
