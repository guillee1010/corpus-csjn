#!/usr/bin/env python3
"""
test_candado_fin_de_linea.py — H237 (M70), H310 (B229)

El generador del sello (generar_manifiesto.py) se niega a sellar si alguno de
los archivos que sella trae fin de línea de Windows (CRLF). Este test arma una
copia de esos archivos en una carpeta temporal, con el generador adentro, y
comprueba:

  1. sin ninguna marca de Windows, sella y --verify da [CLEAN];
  2. con una sola marca en un archivo de cada una de las cuatro secciones del
     manifiesto (corpus, vocabularios, inputs y outputs), no sella, sale con
     código 3, nombra el archivo y deja el manifiesto como estaba;
  3. el candado no modifica ningún archivo;
  4. --verify avisa cuando el archivo que no coincide trae fin de línea de Windows;
  5. (H310) --verify falla si el código declara un archivo que no está en el sello, y al revés;
  6. el conteo de CRLF no se pierde el par partido entre dos bloques de lectura.

La copia se normaliza a fin de línea Unix al armarla, así el resultado no
depende de cómo estén los archivos en el disco donde corre el test.

Uso, desde la raíz del repo (copia unos 215 MB a una carpeta temporal; tarda
unos segundos):

    python -m pytest scripts/tests/test_candado_fin_de_linea.py

No escribe nada dentro del repo.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PIPELINE = REPO_ROOT / "scripts" / "pipeline"
sys.path.insert(0, str(PIPELINE))

import generar_manifiesto as gm  # noqa: E402


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _generador(arbol: Path, *args):
    return subprocess.run(
        [sys.executable, str(arbol / "scripts/pipeline/generar_manifiesto.py"), *args],
        cwd=arbol, capture_output=True, text=True, encoding="utf-8", errors="replace")


@pytest.fixture(scope="module")
def arbol(tmp_path_factory):
    """Copia, con fin de línea Unix, de los archivos que se sellan y del generador."""
    d = tmp_path_factory.mktemp("sello")
    (d / "scripts/pipeline").mkdir(parents=True)
    shutil.copyfile(PIPELINE / "generar_manifiesto.py",
                    d / "scripts/pipeline/generar_manifiesto.py")
    for _seccion, origen in gm.archivos_que_se_sellan():
        destino = d / origen.relative_to(REPO_ROOT)
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_bytes(origen.read_bytes().replace(b"\r\n", b"\n"))
    return d


@pytest.fixture(scope="module")
def sellado(arbol):
    """El árbol ya sellado una vez, sin marcas de Windows."""
    r = _generador(arbol)
    assert r.returncode == 0, r.stdout + r.stderr
    return arbol


def _rutas_por_seccion(arbol: Path) -> dict:
    m = json.loads((arbol / "output/parser/_manifest.json").read_text(encoding="utf-8"))
    return {
        "corpus":       [i["path"] for i in m["corpus"]["files"].values()],
        "vocabularios": [i["path"] for i in m["vocabularios"]["files"].values()],
        "inputs":       [i["path"] for i in m["inputs"].values()],
        "outputs":      [i["path"] for i in m["outputs"].values()],
    }


def test_sin_marcas_sella_y_verifica(sellado):
    rutas = _rutas_por_seccion(sellado)
    assert {k: len(v) for k, v in rutas.items()} == {
        "corpus": 46, "vocabularios": 8, "inputs": 4, "outputs": 14}
    v = _generador(sellado, "--verify")
    assert v.returncode == 0 and "[CLEAN] 78 artefactos" in v.stdout, v.stdout


@pytest.mark.parametrize("seccion", ["corpus", "vocabularios", "inputs", "outputs"])
def test_una_marca_de_windows_impide_sellar(sellado, seccion):
    manifest = sellado / "output/parser/_manifest.json"
    ruta = _rutas_por_seccion(sellado)[seccion][0]
    victima = sellado / ruta
    original = victima.read_bytes()
    manifest_antes = manifest.read_bytes()
    con_marca = original.replace(b"\n", b"\r\n", 1)      # una sola línea con CRLF
    assert con_marca.count(b"\r\n") == 1
    victima.write_bytes(con_marca)
    try:
        r = _generador(sellado)
        assert r.returncode == 3, r.stdout + r.stderr
        assert "[CANDADO] NO se sella: 1 archivo(s)" in r.stdout
        assert f"[{seccion}] {ruta}" in r.stdout
        assert manifest.read_bytes() == manifest_antes, "el manifiesto se tocó"
        assert victima.read_bytes() == con_marca, "el candado modificó el archivo"
    finally:
        victima.write_bytes(original)
    assert _generador(sellado, "--verify").returncode == 0


def test_nombra_todos_los_archivos_en_falta(sellado):
    rutas = _rutas_por_seccion(sellado)
    victimas = [sellado / rutas[s][-1] for s in ("corpus", "vocabularios", "inputs", "outputs")]
    originales = [v.read_bytes() for v in victimas]
    for v, o in zip(victimas, originales):
        v.write_bytes(o.replace(b"\n", b"\r\n"))
    try:
        r = _generador(sellado)
        assert r.returncode == 3
        assert "[CANDADO] NO se sella: 4 archivo(s)" in r.stdout
        for s in ("corpus", "vocabularios", "inputs", "outputs"):
            assert f"[{s}] {rutas[s][-1]}" in r.stdout
    finally:
        for v, o in zip(victimas, originales):
            v.write_bytes(o)


def test_verify_avisa_el_fin_de_linea_de_windows(sellado):
    ruta = _rutas_por_seccion(sellado)["inputs"][0]
    victima = sellado / ruta
    original = victima.read_bytes()
    victima.write_bytes(original.replace(b"\n", b"\r\n"))
    try:
        r = _generador(sellado, "--verify")
        assert r.returncode == 1
        linea = [l for l in r.stdout.splitlines() if Path(ruta).name in l]
        assert linea and "fin de línea de Windows" in linea[0], r.stdout
    finally:
        victima.write_bytes(original)


@pytest.mark.parametrize("seccion", ["outputs", "inputs", "corpus", "vocabularios", "tablas_catalogo"])
def test_verify_ve_un_archivo_sin_sellar_o_de_mas(sellado, seccion):
    """B229: con un archivo menos, o uno de más, en el sello, --verify falla y lo nombra."""
    ruta_m = sellado / "output/parser/_manifest.json"
    original = ruta_m.read_bytes()
    try:
        m = json.loads(original)
        archivos = m[seccion] if seccion in ("inputs", "outputs") else m[seccion]["files"]
        nombre, info = archivos.popitem()
        ruta_m.write_text(json.dumps(m), encoding="utf-8")
        v = _generador(sellado, "--verify")
        assert v.returncode == 1 and f"{info['path']}: el código lo declara ({seccion}) y no está en el sello" in v.stdout, v.stdout
        otro = sellado / "corpus" / "de_mas.md"
        otro.write_bytes(b"x\n")
        archivos[nombre] = info
        archivos["de_mas.md"] = {"path": "corpus/de_mas.md", "sha256": _sha(otro)}
        ruta_m.write_text(json.dumps(m), encoding="utf-8")
        v = _generador(sellado, "--verify")
        assert v.returncode == 1 and f"corpus/de_mas.md: está en el sello ({seccion}) y el código no lo declara" in v.stdout, v.stdout
    finally:
        ruta_m.write_bytes(original)
        (sellado / "corpus" / "de_mas.md").unlink(missing_ok=True)


def test_la_huella_es_el_sha256_comun_del_archivo(sellado):
    m = json.loads((sellado / "output/parser/_manifest.json").read_text(encoding="utf-8"))
    assert m["schema_version"] == gm.SCHEMA_VERSION
    for info in list(m["inputs"].values()) + list(m["outputs"].values()):
        p = sellado / info["path"]
        assert info["sha256"] == _sha(p) and info["n_bytes"] == p.stat().st_size


def test_contar_crlf_no_pierde_el_par_partido_entre_bloques(tmp_path):
    bloque = 1 << 20
    p = tmp_path / "x.bin"
    p.write_bytes(b"a" * (bloque - 1) + b"\r\n" + b"b\r\nc\rd\n")   # CR al final del 1er bloque
    assert gm.contar_crlf(p) == 2          # el CR suelto de "c\rd" no cuenta
    p.write_bytes(b"sin marcas\nde windows\n")
    assert gm.contar_crlf(p) == 0
    p.write_bytes(b"")
    assert gm.contar_crlf(p) == 0
