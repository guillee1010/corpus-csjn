#!/usr/bin/env python3
"""
test_validar_full_bench_sjconsulta.py — H243 (B156, M47, M66)

scripts/validacion/validar_full_bench_sjconsulta.py cruza `is_full_bench` y `titulares_ausentes` (parser v46.0)
con los votos que codifica sjconsulta. Con una tabla `fallos_sjconsulta.csv` sintética y un `csjn_casos.csv`
de tres fallos con el schema de la v45.0 (sin `titulares_ausentes`), comprueba:

  1. los valores de v46.0 se calculan en memoria con `asignar_full_bench` del parser;
  2. por ministro: la letra A se lee como ausente y se cuenta igual o distinto contra el corpus;
  3. por bloques: un bloque de abstención se lee como ausente;
  4. un ministro nombrado fuera de su período (M47) aparece en el bloque [3];
  5. el informe se guarda en la carpeta del cache y la tabla que lee no cambia.

Datos sintéticos, sin red: orienta, no reemplaza la corrida en el disco del operador.

    python -m pytest scripts/tests/test_validar_full_bench_sjconsulta.py
"""
import csv
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import validar_full_bench_sjconsulta as V  # noqa: E402

SIETE = ["Petracchi", "Highton de Nolasco", "Fayt", "Maqueda", "Zaffaroni", "Lorenzetti", "Argibay"]


def _casos(tmp_path):
    cols = ["caso_id_canonico", "tomo", "date", "jueces_conocidos", "n_jueces", "is_full_bench", "tipo_entrada"]
    filas = [
        {"caso_id_canonico": "329_p12", "tomo": "329", "date": "7 de febrero de 2006",
         "jueces_conocidos": " | ".join(SIETE), "n_jueces": "7", "is_full_bench": "0", "tipo_entrada": "fallo"},
        {"caso_id_canonico": "329_p19", "tomo": "329", "date": "7 de febrero de 2006",
         "jueces_conocidos": " | ".join(j for j in SIETE if j not in ("Fayt", "Argibay")),
         "n_jueces": "5", "is_full_bench": "1", "tipo_entrada": "fallo"},
        {"caso_id_canonico": "329_p30", "tomo": "329", "date": "14 de febrero de 2006",
         "jueces_conocidos": " | ".join(j for j in SIETE if j != "Fayt"), "n_jueces": "6", "is_full_bench": "0",
         "tipo_entrada": "fallo"},
    ]
    p = tmp_path / "csjn_casos.csv"
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(filas)
    return p


def _tabla(tmp_path):
    def vm(aus):
        return json.dumps([{"ministro": j.upper(), "tipo": "A" if j in aus else "M"} for j in SIETE])
    filas = [
        # 329_p12: SJ sin ausentes, igual que el corpus (7 de 7)
        {"caso_id_canonico": "329_p12", "fallos_sj_misma_pagina": "1", "votos_ministro_json": vm(()),
         "votos_json": "", "recus_excus": ""},
        # 329_p19: SJ da ausentes a Fayt y Argibay, igual que el corpus; además nombra a Rosatti (fuera de período)
        {"caso_id_canonico": "329_p19", "fallos_sj_misma_pagina": "1", "votos_ministro_json": vm(("Fayt", "Argibay")),
         "votos_json": json.dumps([{"tipo": "MAYORIA", "ministros": ["ROSATTI"]}]), "recus_excus": "MAQUEDA"},
        # 329_p30: SJ por bloques, Fayt en un bloque de abstención (igual) y Argibay también (distinto)
        {"caso_id_canonico": "329_p30", "fallos_sj_misma_pagina": "1", "votos_ministro_json": "",
         "votos_json": json.dumps([{"tipo": "UNANIMIDAD", "ministros": ["PETRACCHI", "MAQUEDA"]},
                                   {"tipo": "ABSTENCION", "ministros": ["FAYT", "ARGIBAY"]}]), "recus_excus": ""},
    ]
    cols = ["caso_id_canonico", "fallos_sj_misma_pagina", "votos_ministro_json", "votos_json", "recus_excus"]
    p = tmp_path / V.TABLA
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(filas)
    return p


def test_cruce(tmp_path, monkeypatch, capsys):
    casos, tabla = _casos(tmp_path), _tabla(tmp_path)
    antes = tabla.read_bytes()
    c, origen = V.cargar_casos(casos)
    assert "asignar_full_bench" in origen
    assert c["329_p12"]["is_full_bench"] == 1 and c["329_p12"]["titulares_ausentes"] == ""
    assert c["329_p19"]["is_full_bench"] == 0
    assert set(c["329_p19"]["titulares_ausentes"].split(" | ")) == {"Fayt", "Argibay"}
    monkeypatch.setattr(sys, "argv", ["x", "--cache", str(tmp_path), "--casos", str(casos)])
    V.main()
    salida = capsys.readouterr().out
    bloque1 = salida.split("[1]")[1].split("[2]")[0]
    assert "igual: 2" in bloque1 and "letras de SJ: M 12, A 2" in bloque1
    bloque2 = salida.split("[2]")[1].split("[3]")[0]
    assert "distinto: 1" in bloque2 and "solo SJ lo da ausente: Argibay 1" in bloque2
    bloque3 = salida.split("[3]")[1].split("[4]")[0]
    assert "329_p19" in bloque3 and "Rosatti" in bloque3
    assert "329_p19 · SJ: MAQUEDA" in salida.split("[4]")[1]
    assert (tmp_path / V.INFORME).exists() and tabla.read_bytes() == antes
