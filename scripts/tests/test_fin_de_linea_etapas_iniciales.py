#!/usr/bin/env python3
"""
test_fin_de_linea_etapas_iniciales.py — H237 (M70)

Las tres etapas iniciales (construir_catalogo.py, detectar_paginas.py y
cruzar_catalogo_y_mapa.py) escriben con fin de línea Unix en cualquier sistema.
Este test las corre sobre el corpus del repo, con la salida en una carpeta
temporal, y comprueba tres cosas:

  1. ningún archivo que escriben (los diez CSV y los dos logs) trae un byte CR,
     que es la marca del fin de línea de Windows;
  2. los ocho CSV que el repo versiona salen byte a byte iguales a los de
     output/ (los cuatro que el manifest sella y sus cuatro archivos de al lado);
  3. las rutas que van al log no dependen del disco.

Uso, desde la raíz del repo (tarda unos diez segundos, porque lee el corpus):

    python -m pytest scripts/tests/test_fin_de_linea_etapas_iniciales.py

No escribe nada dentro del repo.
"""
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PIPELINE = REPO_ROOT / "scripts" / "pipeline"
sys.path.insert(0, str(PIPELINE))

import cruzar_catalogo_y_mapa  # noqa: E402
import detectar_paginas  # noqa: E402

# nombre del archivo regenerado -> archivo versionado con el que se compara
VERSIONADOS = {
    "catalogo.csv":                      "output/catalogo/catalogo.csv",
    "secciones_indices.csv":             "output/catalogo/secciones_indices.csv",
    "mapa_paginas.csv":                  "output/mapa/mapa_paginas.csv",
    "mapa_paginas_filtradas.csv":        "output/mapa/mapa_paginas_filtradas.csv",
    "mapa_paginas_resumen.csv":          "output/mapa/mapa_paginas_resumen.csv",
    "fallos_localizados.csv":            "output/localizacion/fallos_localizados.csv",
    "fallos_localizados_huerfanos.csv":  "output/localizacion/fallos_localizados_huerfanos.csv",
    "fallos_localizados_resumen.csv":    "output/localizacion/fallos_localizados_resumen.csv",
}
# los que las etapas escriben y el repo no versiona con ese contenido
NO_VERSIONADOS = [
    "mapa_paginas_inferidas.csv",
    "mapa_paginas_sin_banner.csv",
    "mapa_paginas_log.txt",
    "fallos_localizados_log.txt",
]


def _correr(*args):
    r = subprocess.run([sys.executable, *map(str, args)], cwd=REPO_ROOT,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    assert r.returncode == 0, f"{args[0]} salió con código {r.returncode}\n{r.stderr[-2000:]}"


@pytest.fixture(scope="module")
def salida(tmp_path_factory):
    """Corre las tres etapas una vez, en el orden del README, y devuelve la carpeta."""
    d = tmp_path_factory.mktemp("etapas_iniciales")
    _correr(PIPELINE / "construir_catalogo.py",
            "--input-dir", "corpus",
            "--output-catalogo", d / "catalogo.csv",
            "--output-secciones", d / "secciones_indices.csv",
            "--suplemento", "_meta/catalogo_suplemento_editorial.csv")
    _correr(PIPELINE / "detectar_paginas.py",
            "corpus", d / "mapa_paginas.csv", d / "catalogo.csv")
    _correr(PIPELINE / "cruzar_catalogo_y_mapa.py",
            d / "catalogo.csv", d / "mapa_paginas.csv", "corpus",
            d / "fallos_localizados.csv", d / "secciones_indices.csv")
    return d


def test_las_etapas_escriben_los_doce_archivos(salida):
    esperados = sorted(list(VERSIONADOS) + NO_VERSIONADOS)
    assert sorted(p.name for p in salida.iterdir()) == esperados


@pytest.mark.parametrize("nombre", sorted(list(VERSIONADOS) + NO_VERSIONADOS))
def test_sin_marca_de_windows(salida, nombre):
    contenido = (salida / nombre).read_bytes()
    assert contenido.count(b"\r") == 0, f"{nombre} trae fin de línea de Windows"


@pytest.mark.parametrize("nombre", sorted(VERSIONADOS))
def test_byte_a_byte_igual_al_versionado(salida, nombre):
    versionado = REPO_ROOT / VERSIONADOS[nombre]
    assert (salida / nombre).read_bytes() == versionado.read_bytes(), (
        f"{nombre} regenerado no es igual a {VERSIONADOS[nombre]}")


@pytest.mark.parametrize("modulo", [detectar_paginas, cruzar_catalogo_y_mapa])
def test_ruta_para_log_no_depende_del_disco(modulo, tmp_path, monkeypatch):
    monkeypatch.chdir(REPO_ROOT)   # las rutas relativas se leen desde la raíz, como en el README
    f = modulo._ruta_para_log
    # dentro del repo: relativa a la raíz y con '/', se pase como se pase
    assert f("output/mapa/mapa_paginas.csv") == "output/mapa/mapa_paginas.csv"
    assert f(REPO_ROOT / "output" / "mapa" / "mapa_paginas.csv") == "output/mapa/mapa_paginas.csv"
    assert f(PIPELINE / ".." / ".." / "corpus") == "corpus"
    # fuera del repo: como se pasó, con '/'
    assert f(tmp_path / "x.csv") == (tmp_path / "x.csv").as_posix()
