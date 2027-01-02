#!/usr/bin/env python3
"""
test_construir_bases.py — H317

construir_bases.py une los CSV en las dos bases listas para usar y check_bases.py comprueba que son iguales a la unión.
Este test arma en una carpeta temporal una copia chica de los archivos de origen, con filas reales de output/parser, y
comprueba:

  1. recién construidas, el candado da [CLEAN]; las bases no traen outcome ni texto_voto, llevan solo fallos y las
     columnas del juez son las que csjn_casos_votos.csv no comparte con csjn_casos.csv;
  2. una sola celda cambiada en cualquiera de las dos lo hace fallar y la nombra;
  3. una columna agregada a cualquiera de los archivos de origen lo hace fallar y la nombra, y al volver a construir las
     bases la columna entra sola y el candado da [CLEAN];
  4. una columna agregada a una base, una fila menos y un archivo de origen que cambió también lo hacen fallar;
  5. el CODEBOOK con otra cantidad de filas o columnas, también;
  6. construir_bases.py frena y no escribe si un caso tiene dos filas o si una columna compartida trae dos valores;
  7. las bases no están entre los CSV que van al golden.

Uso, desde la raíz del repo:

    python -m pytest scripts/tests/test_construir_bases.py
"""
import csv
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
PIPELINE = RAIZ / "scripts" / "pipeline"
sys.path.insert(0, str(PIPELINE))
import construir_bases as cb  # noqa: E402
import correr_pipeline as cp  # noqa: E402

csv.field_size_limit(2**31 - 1)
CANDADO = RAIZ / "scripts" / "tests" / "check_bases.py"
ORIGENES = [*cb.TABLAS, cb.VOTOS]
BASES = [cb.BASE_CASO, cb.BASE_JUEZ]


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.reader(f))


def escribir(ruta, filas):
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(filas)


def construir(d):
    return subprocess.run([sys.executable, str(PIPELINE / "construir_bases.py"), "--carpeta", str(d)],
                          capture_output=True, text=True, encoding="utf-8")


def codebook(d):
    renglones = [f"| `{n}` | x | {len(f) - 1:,} | {len(f[0])} | x |" for n in BASES for f in [leer(d / n)]]
    (d / "CODEBOOK.md").write_text("\n".join(renglones) + "\n", encoding="utf-8")


def candado(d):
    r = subprocess.run([sys.executable, str(CANDADO), "--carpeta", str(d), "--codebook", str(d / "CODEBOOK.md")],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


@pytest.fixture(scope="module")
def muestra(tmp_path_factory):
    """Los 400 primeros casos, los que tienen inconstitucionalidad y 20 sumarios, con sus filas en cada archivo."""
    d = tmp_path_factory.mktemp("bases")
    casos = leer(cp.OUT_DIR / cb.CASOS)
    tipo = casos[0].index("tipo_entrada")
    sumarios = [f[0] for f in casos[1:] if f[tipo] != "fallo"]
    ids = {f[0] for f in casos[1:401]} | set(sumarios[:20])
    ids |= {f[0] for f in leer(cp.OUT_DIR / cb.INCONST)[1:]}
    for n in ORIGENES:
        filas = leer(cp.OUT_DIR / n)
        escribir(d / n, [filas[0]] + [f for f in filas[1:] if f[0] in ids])
    r = construir(d)
    assert r.returncode == 0, r.stdout + r.stderr
    codebook(d)
    return d


@pytest.fixture
def d(muestra, tmp_path):
    shutil.copytree(muestra, tmp_path / "c")
    return tmp_path / "c"


def test_recien_construidas_son_iguales(d):
    rc, salida = candado(d)
    assert rc == 0 and "[CLEAN]" in salida, salida
    por_caso, por_juez = (leer(d / n) for n in BASES)
    votos, casos = leer(d / cb.VOTOS), leer(d / cb.CASOS)
    for base in (por_caso, por_juez):
        assert not {"outcome", "texto_voto"} & set(base[0])
        assert {f[base[0].index("tipo_entrada")] for f in base[1:]} == {"fallo"}
    assert len(por_caso) < len(casos) and len(por_juez) == len(votos)
    del_juez = [c for c in votos[0] if c not in casos[0] and c != "texto_voto"]
    assert por_caso[0][:16] == cb.PRIMERO
    assert por_juez[0] == [cb.CLAVE, *del_juez, *por_caso[0][1:]]


@pytest.mark.parametrize("base", BASES)
def test_una_celda_rota(d, base):
    filas = leer(d / base)
    j = filas[0].index("disposicion")
    filas[7][j] += "_x"
    escribir(d / base, filas)
    rc, salida = candado(d)
    assert rc == 1 and f"{base}: 1 celda(s) distintas de csjn_casos_recursos.csv" in salida, salida
    assert filas[7][0] in salida and "`disposicion`" in salida


@pytest.mark.parametrize("origen", ORIGENES)
def test_una_columna_nueva_en_un_origen(d, origen):
    filas = leer(d / origen)
    escribir(d / origen, [filas[0] + ["columna_nueva"]] + [f + ["1"] for f in filas[1:]])
    rc, salida = candado(d)
    assert rc == 1 and f"{cb.BASE_JUEZ}: falta la columna `columna_nueva` (está en {origen})" in salida, salida
    assert (f"{cb.BASE_CASO}: falta la columna `columna_nueva`" in salida) == (origen != cb.VOTOS)
    assert construir(d).returncode == 0
    codebook(d)
    rc, salida = candado(d)
    assert rc == 0, salida
    assert "columna_nueva" in leer(d / cb.BASE_JUEZ)[0]


def test_columna_de_mas_fila_de_menos_y_origen_cambiado(d):
    buena = leer(d / cb.BASE_CASO)
    escribir(d / cb.BASE_CASO, [f + ["outcome" if i == 0 else "x"] for i, f in enumerate(buena)])
    rc, salida = candado(d)
    assert rc == 1 and "sobra la columna `outcome`" in salida, salida
    escribir(d / cb.BASE_CASO, buena[:-1])
    rc, salida = candado(d)
    assert rc == 1 and f"tiene {len(buena) - 2} filas y tendría que tener {len(buena) - 1}" in salida, salida
    escribir(d / cb.BASE_CASO, buena)
    materia = leer(d / "csjn_casos_materia.csv")
    materia[1][1] = "otra"
    escribir(d / "csjn_casos_materia.csv", materia)
    rc, salida = candado(d)
    assert rc == 1 and "distintas de csjn_casos_materia.csv" in salida, salida


def test_codebook_con_otra_cantidad(d):
    n = len(leer(d / cb.BASE_CASO)[0])
    t = (d / "CODEBOOK.md").read_text(encoding="utf-8")
    (d / "CODEBOOK.md").write_text(t.replace(f"| {n} |", f"| {n - 1} |", 1), encoding="utf-8")
    rc, salida = candado(d)
    assert rc == 1 and f"{n} columnas, y el CODEBOOK (capítulo 2) dice" in salida, salida


def test_frena_y_no_escribe(d):
    antes = [(d / n).read_bytes() for n in BASES]
    partes = leer(d / "csjn_casos_partes.csv")
    escribir(d / "csjn_casos_partes.csv", partes + [partes[1]])
    r = construir(d)
    assert r.returncode == 1 and "más de una fila" in r.stderr, r.stderr
    escribir(d / "csjn_casos_partes.csv", partes)
    recursos = leer(d / "csjn_casos_recursos.csv")
    recursos[1][recursos[0].index("es_queja")] = "9"
    escribir(d / "csjn_casos_recursos.csv", recursos)
    r = construir(d)
    assert r.returncode == 1 and "`es_queja`" in r.stderr, r.stderr
    assert [(d / n).read_bytes() for n in BASES] == antes


def test_van_al_sello_y_no_al_golden():
    import generar_manifiesto as gm
    golden = {p.name for p in cp.GOLDEN_CSVS}
    assert len(golden) == 14 and not golden & set(BASES)
    assert set(BASES) <= {Path(p).name for p, _ in gm.OUTPUTS}
    assert [p.name for p in cp.BASES_CSVS] == BASES
