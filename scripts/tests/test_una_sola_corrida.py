#!/usr/bin/env python3
"""
test_una_sola_corrida.py — H265

La cadena corre una sola vez por corrida del orquestador (correr_pipeline 1.9,
check_regresion 2.4). Este test comprueba, con carpetas chicas armadas en una
carpeta temporal, las dos piezas que lo permiten:

check_regresion --carpeta (compara o congela una carpeta ya producida)
  1. una carpeta igual al golden da [CLEAN] y código 0, sin correr la cadena;
  2. una celda distinta da código 1 y el diff nombra el caso y la columna;
  3. un CSV que falta en la carpeta da código 1;
  4. la carpeta del golden no se acepta (código 2);
  5. una carpeta que no existe da código 2;
  6. --make-golden --carpeta copia los CSV de la carpeta al golden;
  7. --make-golden --carpeta no copia nada si falta alguno.

Registro de la corrida completa (por_que_correr_cadena, que decide en --regolden)
  8. sin registro, hay que correr la cadena;
  9. con registro y nada cambiado, no hay que correrla;
 10. si cambió un archivo que la cadena lee, hay que correrla y lo nombra;
 11. si un CSV de output/parser/ no es el que dejó la corrida, hay que correrla;
 12. --forzar-cadena la corre siempre;
 13. borrar_corrida deja al orquestador sin registro;
 14. un registro ilegible vale como si no hubiera registro.

El orden de la corrida (qué comando usa el gate en cada modo)
 15. la corrida completa compara lo producido y --solo-derivers corre la cadena aparte.

Uso, desde la raíz del repo:

    python -m pytest scripts/tests/test_una_sola_corrida.py

No corre la cadena ni escribe nada dentro del repo.
"""
import csv
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "scripts" / "tests"))
sys.path.insert(0, str(REPO_ROOT / "scripts" / "pipeline"))

import check_regresion as cr  # noqa: E402
import correr_pipeline as cp  # noqa: E402

NOMBRES = ["csjn_casos.csv", "csjn_casos_votos.csv"]
FILAS = [["caso_id_canonico", "materia"], ["329_p5", "tributario"], ["329_p9", "penal"]]


def _escribir(path: Path, filas):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(filas)
    return path


@pytest.fixture
def regresion(tmp_path, monkeypatch):
    """check_regresion con un golden y una carpeta producida de dos CSV chicos."""
    golden, producido = tmp_path / "golden", tmp_path / "producido"
    for n in NOMBRES:
        _escribir(golden / n, FILAS)
        _escribir(producido / n, FILAS)
    monkeypatch.setattr(cr, "GOLDEN_DIR", golden)
    monkeypatch.setattr(cr, "OUTPUTS", NOMBRES)
    monkeypatch.setattr(cr, "OUTPUTS_PARSER", NOMBRES[:1])
    monkeypatch.setattr(cr, "OUTPUTS_DERIVERS", NOMBRES[1:])
    monkeypatch.setattr(cr, "_check_inputs", lambda: None)
    # si algo llegara a correr la cadena, el test falla en vez de tardar minutos
    monkeypatch.setattr(cr, "correr_cadena", lambda out: pytest.fail("corrió la cadena"))
    return golden, producido


def _codigo(fn, *args):
    with pytest.raises(SystemExit) as e:
        fn(*args)
    return e.value.code


def test_carpeta_igual_al_golden_da_clean(regresion, capsys):
    _, producido = regresion
    assert _codigo(cr.check, producido) == 0
    salida = capsys.readouterr().out
    assert "[CLEAN]" in salida and "sin correr la cadena" in salida


def test_celda_distinta_da_regresion_con_el_diff(regresion, capsys):
    _, producido = regresion
    _escribir(producido / NOMBRES[0], [FILAS[0], ["329_p5", "aduanero"], FILAS[2]])
    assert _codigo(cr.check, producido) == 1
    salida = capsys.readouterr().out
    assert "[REGRESION] 1/2" in salida and "329_p5" in salida and "'materia'" in salida
    assert "'tributario'" in salida and "'aduanero'" in salida


def test_csv_que_falta_en_la_carpeta_da_regresion(regresion, capsys):
    _, producido = regresion
    (producido / NOMBRES[1]).unlink()
    assert _codigo(cr.check, producido) == 1
    assert "no lo genero" in capsys.readouterr().out


def test_la_carpeta_del_golden_no_se_acepta(regresion, capsys):
    golden, _ = regresion
    assert _codigo(cr.check, golden) == 2
    assert "golden" in capsys.readouterr().out


def test_carpeta_que_no_existe(regresion, tmp_path):
    assert _codigo(cr.check, tmp_path / "no_esta") == 2


def test_make_golden_congela_la_carpeta(regresion):
    golden, producido = regresion
    nuevas = [FILAS[0], ["329_p5", "aduanero"], FILAS[2]]
    for n in NOMBRES:
        _escribir(producido / n, nuevas)
    cr.make_golden(producido)
    for n in NOMBRES:
        assert (golden / n).read_bytes() == (producido / n).read_bytes()


def test_make_golden_no_copia_nada_si_falta_un_csv(regresion):
    golden, producido = regresion
    _escribir(producido / NOMBRES[0], [FILAS[0], ["329_p5", "aduanero"]])
    (producido / NOMBRES[1]).unlink()
    antes = {n: (golden / n).read_bytes() for n in NOMBRES}
    assert _codigo(cr.make_golden, producido) == 2
    assert {n: (golden / n).read_bytes() for n in NOMBRES} == antes


@pytest.fixture
def orquestador(tmp_path, monkeypatch):
    """correr_pipeline con un repo chico: una carpeta que la cadena lee y dos CSV producidos."""
    insumos, salida = tmp_path / "insumos", tmp_path / "output" / "parser"
    (insumos / "sub").mkdir(parents=True)
    (insumos / "a.csv").write_text("uno\n", encoding="utf-8")
    (insumos / "sub" / "b.py").write_text("x = 1\n", encoding="utf-8")
    csvs = [_escribir(salida / n, FILAS) for n in NOMBRES]
    monkeypatch.setattr(cp, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(cp, "HUELLA_CARPETAS", [insumos])
    monkeypatch.setattr(cp, "GOLDEN_CSVS", csvs)
    monkeypatch.setattr(cp, "CORRIDA_DIR", tmp_path / "output" / "_tmp_corrida_cadena")
    monkeypatch.setattr(cp, "CORRIDA_ARCHIVO", tmp_path / "output" / "_tmp_corrida_cadena" / "corrida.json")
    return insumos, csvs


def test_sin_registro_hay_que_correr(orquestador):
    razones = cp.por_que_correr_cadena()
    assert len(razones) == 1 and "no hay una corrida completa registrada" in razones[0]


def test_con_registro_y_nada_cambiado_no_hay_que_correr(orquestador):
    cp.guardar_corrida(*cp.huella())
    assert cp.por_que_correr_cadena() == []


def test_cambio_en_lo_que_lee_la_cadena(orquestador):
    insumos, _ = orquestador
    cp.guardar_corrida(*cp.huella())
    (insumos / "sub" / "b.py").write_text("x = 2\n", encoding="utf-8")
    (insumos / "nuevo.csv").write_text("dos\n", encoding="utf-8")
    razones = cp.por_que_correr_cadena()
    assert "cambió insumos/sub/b.py" in razones and "nuevo insumos/nuevo.csv" in razones


def test_csv_producido_que_no_es_el_de_la_corrida(orquestador):
    _, csvs = orquestador
    cp.guardar_corrida(*cp.huella())
    _escribir(csvs[0], [FILAS[0], ["329_p5", "aduanero"]])
    csvs[1].unlink()
    razones = cp.por_que_correr_cadena()
    assert razones == [f"output/parser/{NOMBRES[0]} no es el que dejó esa corrida",
                       f"falta output/parser/{NOMBRES[1]}"]


def test_forzar_cadena(orquestador):
    cp.guardar_corrida(*cp.huella())
    assert cp.por_que_correr_cadena(forzar=True) == ["--forzar-cadena"]


def test_borrar_corrida(orquestador):
    cp.guardar_corrida(*cp.huella())
    cp.borrar_corrida()
    cp.borrar_corrida()   # sin registro no falla
    assert cp.leer_corrida() is None and cp.por_que_correr_cadena() != []


def test_registro_ilegible_vale_como_sin_registro(orquestador):
    cp.CORRIDA_DIR.mkdir(parents=True)
    cp.CORRIDA_ARCHIVO.write_text("{ esto no es json", encoding="utf-8")
    assert cp.leer_corrida() is None
    cp.CORRIDA_ARCHIVO.write_text('{"huella": "x"}', encoding="utf-8")
    assert cp.leer_corrida() is None


def _corrida(monkeypatch, argv):
    """Corre main() del orquestador con las etapas y los comandos reemplazados por un registro."""
    llamados = []
    monkeypatch.setattr(cp, "preflight", lambda args: {})
    monkeypatch.setattr(cp, "etapa", lambda nombre, cmd, outputs: llamados.append(nombre))
    monkeypatch.setattr(cp, "correr", lambda cmd, nombre: llamados.append(tuple(cmd)) or 0)
    monkeypatch.setattr(cp, "assert_golden_eq_prod", lambda: None)
    monkeypatch.setattr(cp, "gate_manifest", lambda sellar: None)
    monkeypatch.setattr(sys, "argv", ["correr_pipeline.py", *argv])
    assert cp.main() == 0
    return llamados


def test_el_gate_de_cada_modo(orquestador, monkeypatch):
    completa = _corrida(monkeypatch, [])
    assert completa[0] == "parser" and tuple(cp.CMD_CHECK_PRODUCIDO) in completa
    assert tuple(cp.CMD_CHECK) not in completa
    assert cp.por_que_correr_cadena() == []          # la corrida completa deja su registro

    solo = _corrida(monkeypatch, ["--solo-derivers"])
    assert "parser" not in solo and tuple(cp.CMD_CHECK) in solo
    assert tuple(cp.CMD_CHECK_PRODUCIDO) not in solo
    assert cp.leer_corrida() is None                 # y --solo-derivers lo borra
