#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
correr_pipeline.py — orquestador de la cadena canónica (corpus-csjn, M42).
==========================================================================

Corre la cadena parser → derivers → gate de regresión → manifest en el ORDEN
del DAG de MAPA.md (la spec; este script es su implementación), con las
invocaciones cableadas VERBATIM desde la CLI real de cada etapa (leídas H179,
no reconstruidas). Mata la clase de errores de H174/H178: invocación de
memoria, secuencia que sigue tras un fallo, golden congelado sin refrescar
producción, manifest fuera de orden.

Alcance v1.4 (H179 + M59/H209 + H231 + H237 + H238): parser → extraer_epilogos →
derivar_partes → extraer_normas → extraer_voces → derivar_materia → derivar_recursos → derivar_dictamen →
derivar_inconstitucionalidad → derivar_arbitrariedad →
construir_bases → check_regresion → manifest → check_documentacion. Las etapas UPSTREAM
(construir_catalogo / detectar_paginas / cruzar_catalogo_y_mapa) quedan FUERA
del ejecutable v1 (sus CLIs no se leyeron; zonas ⚠ en MAPA.md): se corren a
mano según MAPA.md §orden 1-3, en sesión propia. El pre-flight detecta
corpus-drift (.md en corpus/ ausentes del universo source_file de
csjn_casos.csv — misma derivación que fuentes_corpus() de generar_manifiesto)
y lo informa con una ALERTA, al inicio y al final de la corrida. Desde v1.2
(H231, decisión del operador) el drift NO frena la cadena: los .md que faltan
quedan a la vista en cada corrida y la cadena corre sobre el catálogo vigente.

Invariantes cableados (lecciones H178):
  (a) FAIL-FAST total: returncode != 0 en cualquier etapa → abort inmediato
      con el estado documentado. Nada sigue tras un fallo.
  (b) Versiones: pre-flight lee __version__ de los módulos de la cadena
      (el Select-String que salvó H178, cableado) + pin opcional --esperar.
      Post-etapa: frescura de outputs (existe + mtime >= arranque de etapa).
  (c) golden == producción: assert final por sha256 de los DIEZ CSV, los 5
      del parser y los 5 de los derivers (scripts/tests/golden/ vs
      output/parser/), en TODA corrida. El freno del PoC POST de H178,
      permanente; desde v1.4 (H238, M36) alcanza a los derivers.
  (d) Cero paths adivinados: constantes desde REPO_ROOT (patrón __file__ de
      generar_manifiesto), existencia verificada en pre-flight.

Modos:
  --plan            imprime la secuencia exacta (comandos verbatim, paths
                    verificados, tabla de versiones) SIN ejecutar nada.
  (default)         reproducción/verificación: cadena completa a producción;
                    check_regresion debe dar [CLEAN] o aborta ANTES del
                    manifest; assert (c); manifest --verify. Desde v1.9
                    (H265) la cadena corre UNA sola vez: el gate compara con
                    el golden lo que la corrida acaba de escribir en
                    output/parser/ (check_regresion --carpeta), ya no la
                    vuelve a correr en una carpeta temporal. Desde v1.3
                    (H237, decisión D2 del operador) esta corrida NUNCA
                    sella: si el disco no coincide con el sello, muestra
                    las diferencias y FRENA (exit 4) con el manifest
                    intacto. Sellar es un acto deliberado: --regolden, o
                    generar_manifiesto.py a mano.
  --solo-derivers   saltea el parser (epilogos → partes → normas → materia →
                    recursos → gate → manifest). Acá el gate SÍ corre la
                    cadena entera en una carpeta temporal, como siempre: el
                    parser no se corrió y ese control es lo único que
                    comprueba que sus cinco CSV salen del parser del disco.
  --consciente      post-fix deliberado: tolera [FAIL] del check, imprime
                    el diff y FRENA (exit 3) SIN tocar golden ni manifest.
                    La adjudicación es humana y previa a congelar nada.
  --regolden        tras adjudicar: check_regresion --make-golden (congela
                    los catorce CSV) + assert (c) (si producción quedó stale vs
                    el golden recién congelado, los hashes difieren → aborta:
                    el incidente H178-2 es imposible por construcción) +
                    re-sello + --verify. Es el único modo que sella.
                    Desde v1.9 (H265) no vuelve a correr la cadena si
                    output/parser/ es la salida de la última corrida completa
                    y nada de lo que lee la cadena cambió desde entonces
                    (ver «Huella de la última corrida completa»): congela lo
                    producido. Si algo cambió, o no hay corrida registrada,
                    la corre como siempre y dice por qué.
  --forzar-cadena   en --regolden, corre la cadena aunque nada haya cambiado.
  --esperar         pin de versiones "parser=24.0,clasificador_disposicion=1.15"
                    → mismatch aborta (hojas de ruta sin placeholders).
  --ignorar-corpus-drift  sin efecto desde v1.2 (el drift ya no frena); se
                    acepta para no romper comandos anteriores.

Candado de documentación (H231): scripts/tests/check_documentacion.py corre
después del manifest. En --regolden un FALLO aborta (exit 1) con el golden y
el sello ya hechos (la documentación no está sellada); en la corrida normal
solo se informa.

Huella de la última corrida completa (v1.9, H265): antes de la primera etapa
de una corrida completa (parser y derivers) se calcula la huella sha256 de todo
lo que la cadena puede leer (los tomos de corpus/, todo _meta/,
output/localizacion/, output/mapa/ y los scripts de scripts/pipeline/, más las
versiones de Python, pandas y numpy; la misma lista que usa correr_candados.py,
que la toma de acá). Al terminar el gate, si la huella no cambió mientras
corría, se guarda junto con el sha256 de los catorce CSV producidos en
output/_tmp_corrida_cadena/corrida.json (local, ignorada por git: regla
output/_tmp_*/). --regolden congela output/parser/ sin correr la cadena solo
si la huella de ahora es igual a la guardada y los catorce CSV tienen los mismos
sha256: entonces output/parser/ ES lo que produce el código del disco, que es
lo que antes se aseguraba corriendo la cadena otra vez. Toda corrida que
escribe en output/parser/ borra el registro al empezar, así una corrida cortada
o un --solo-derivers no dejan un registro viejo.

Una sola lista de comandos (v1.4, H238): etapas_cadena(out_dir) arma los
comandos del parser y de los siete derivers para una carpeta de salida. El
orquestador la usa con output/parser/; check_regresion.py la importa y la usa
con una carpeta temporal, así el control corre exactamente la misma cadena.

Bases listas para usar (v1.12, H317): construir_bases une los CSV de la cadena en
csjn_base_por_caso.csv y csjn_base_por_juez.csv. Corre después de los derivers y,
en --regolden, otra vez justo antes de sellar, así el sello nunca guarda unas bases
viejas. No está en etapas_cadena() porque las bases no van al golden (D51): de esa
lista salen los catorce CSV que se congelan. Que sean iguales a la unión lo
comprueba scripts/tests/check_bases.py.

Contrato con las herramientas existentes (Gate 3 — invoca, no duplica):
check_regresion.py corre el parser y los derivers a TEMP y adjudica los catorce
CSV vs golden (exit 0/1/2);
generar_manifiesto.py sella (sin flag) y verifica (--verify); desde su v1.10
se niega a sellar (exit 3) si un archivo trae fin de línea de Windows. El
orquestador solo ordena, frena y verifica.

Infra de salida: PYTHONUTF8=1 en el env de cada subprocess (mata la clase
charmap de H174 para TODA la cadena sin tocar los hijos) + errors="replace"
en el stdout propio (patrón parser v23.2).

Exit codes: 0 OK · 1 etapa/gate falló · 2 abort de pre-flight ·
3 frenado para adjudicación (--consciente con [FAIL] esperado) ·
4 el disco no coincide con el sello y la corrida no sella (v1.3).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from datetime import datetime
from importlib import metadata
from pathlib import Path

__version__ = "1.12"  # H317: etapa construir_bases después de los derivers y, en --regolden, antes de sellar; las dos bases entran al sello y no al golden. Los comandos de las otras etapas no cambian. // 1.11: H308 (M90): novena etapa de derivación, derivar_arbitrariedad, que lee recursos, dictamen y voces; el golden cubre catorce CSV. // 1.10: H276: los derivers que no dependen entre sí corren a la vez (correr_derivers). Cada etapa arranca apenas terminaron las que lee; las dependencias salen de los comandos de etapas_cadena() (dependencias()), sin una lista aparte. Cada etapa escribe solo su CSV, así los trece CSV son los mismos. La salida de cada etapa se imprime entera cuando termina. --derivers-de-a-uno los corre como antes. check_regresion 2.5 usa la misma función. // 1.9 H265: la cadena corre una sola vez. (1) En la corrida completa y en --consciente el gate compara con el golden lo que la corrida acaba de escribir en output/parser/ (check_regresion 2.4, --carpeta) y ya no vuelve a correr la cadena en una carpeta temporal; en --solo-derivers el gate sigue corriéndola entera, porque el parser no se corrió. (2) Al terminar el gate de una corrida completa se guarda la huella sha256 de lo que lee la cadena y el sha256 de los trece CSV (output/_tmp_corrida_cadena/, ignorada por git); --regolden congela output/parser/ sin correr la cadena si esa huella y esos sha256 siguen iguales, y si no la corre como antes y dice por qué; --forzar-cadena la corre igual. (3) huella() y diferencias_huella() viven acá y correr_candados 0.10 las toma de acá. Los comandos de las etapas no cambian. 1.8: H258 (M87): octava etapa de derivación, derivar_inconstitucionalidad; el golden cubre trece CSV. 1.7: H250 (M23): derivar_recursos recibe el epílogo. 1.6: H250 (M86): séptima etapa de derivación, extraer_voces, antes de derivar_materia; el golden cubre doce CSV. 1.5: H250 (M81): sexto deriver, derivar_dictamen, después de derivar_recursos; el golden cubre once CSV. 1.4: H238 (M36, D19 opción a; M62 punto a): el golden cubre los diez CSV. (1) etapas_cadena(out_dir) es la única lista de comandos del parser y de los cinco derivers; check_regresion.py 2.0 la importa y corre la cadena entera a una carpeta temporal (antes repetía solo el comando del parser y no corría los derivers). (2) El invariante (c), golden == producción, se afirma sobre los diez CSV; --regolden exige los diez en producción y comprueba que --make-golden refrescó los diez. (3) El aviso del código 4 deja de mandar a sellar a mano un cambio de deriver: ese cambio ahora lo frena check_regresion con el diff y se congela con --regolden. La lógica del sello (D2, H237) no cambia. Los comandos de las etapas no cambian (--plan imprime los mismos). // 1.3 H237 (M70, D2 opción b): la corrida normal y --solo-derivers ya NO sellan. Si manifest --verify falla, se muestran las diferencias y la corrida frena con exit 4 y el manifest intacto (antes volvía a sellar y terminaba en 0, con lo que un clon pisaba el sello publicado). --regolden sigue sellando; si el candado de fin de línea de generar_manifiesto 1.10 impide el sello, aborta y lo dice. // 1.2 H231: (1) candado de cifras documentadas (check_documentacion.py) después del manifest: bloquea en --regolden si hay FALLO, en corrida normal solo informa; (2) corpus-drift pasa de abort a ALERTA (al inicio y al final), --ignorar-corpus-drift queda sin efecto. // 1.1 H209 (M59 paso 1): etapa extraer_normas cableada entre derivar_partes y derivar_materia (que gana --normas); NORMAS constante; VERSION_FILES 10->11 modulos. // 1.0 H179 (M42): orquestador inicial. Alcance parser→derivers→gate→manifest; upstream fuera (v2 cuando haya tomos nuevos reales). Invariantes (a)-(d) del docstring. Validado reproduciendo el sello H178 en 0 cambios.

# El orquestador imprime → sujeto a la misma clase charmap que el parser
# (H174): degradar a '?' antes que morir por un print, en cualquier entorno.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(errors="replace")
    except Exception:
        pass

csv.field_size_limit(10 ** 7)  # source_file se lee de casos.csv (campos grandes)

# ── Rutas: constantes desde REPO_ROOT (patrón generar_manifiesto, robusto al
#    cwd). Espejan MAPA.md; NINGUNA se adivina en runtime. ──────────────────
SCRIPT_DIR = Path(__file__).resolve().parent          # scripts/pipeline/
REPO_ROOT  = SCRIPT_DIR.parent.parent                 # raíz del repo
PIPELINE   = SCRIPT_DIR
TESTS      = REPO_ROOT / "scripts" / "tests"
GOLDEN_DIR = TESTS / "golden"
OUT_DIR    = REPO_ROOT / "output" / "parser"
CORPUS     = REPO_ROOT / "corpus"
LOCALIZADOS = REPO_ROOT / "output" / "localizacion" / "fallos_localizados.csv"
MAPA_PAG    = REPO_ROOT / "output" / "mapa" / "mapa_paginas.csv"
VOCAB_DIR   = REPO_ROOT / "_meta" / "vocab_materia"

CHECK_REGRESION   = TESTS / "check_regresion.py"
GENERAR_MANIFIESTO = PIPELINE / "generar_manifiesto.py"

CASOS    = OUT_DIR / "csjn_casos.csv"
TEXTOS   = OUT_DIR / "csjn_casos_textos.csv"
VOTOS    = OUT_DIR / "csjn_casos_votos.csv"
ZONAS    = OUT_DIR / "csjn_casos_zonas.csv"
EDITORIAL = OUT_DIR / "csjn_casos_editorial.csv"
EPILOGO  = OUT_DIR / "csjn_casos_epilogo.csv"
PARTES   = OUT_DIR / "csjn_casos_partes.csv"
NORMAS   = OUT_DIR / "csjn_casos_normas.csv"   # M59 (H209)
MATERIA  = OUT_DIR / "csjn_casos_materia.csv"
RECURSOS = OUT_DIR / "csjn_casos_recursos.csv"
DICTAMEN = OUT_DIR / "csjn_casos_dictamen.csv"   # M81 (H250)
INCONST  = OUT_DIR / "csjn_casos_inconstitucionalidad.csv"   # M87 (H258)
ARBITR   = OUT_DIR / "csjn_casos_arbitrariedad.csv"   # M90 (H308)
VOCES    = OUT_DIR / "csjn_casos_voces.csv"      # M86 (H250)

# Los 14 CSV del harness: 5 del parser y 9 de los derivers (desde v1.4, H238,
# M36; dictamen desde v1.5, voces desde v1.6, inconstitucionalidad desde v1.8 y arbitrariedad desde v1.11). check_regresion.py toma estas listas de acá (no las repite). El
# invariante (c) se afirma sobre GOLDEN_CSVS, golden vs producción.
PARSER_CSVS  = [CASOS, TEXTOS, VOTOS, ZONAS, EDITORIAL]
DERIVER_CSVS = [EPILOGO, PARTES, NORMAS, VOCES, MATERIA, RECURSOS, DICTAMEN, INCONST, ARBITR]
GOLDEN_CSVS  = PARSER_CSVS + DERIVER_CSVS
# Los dos archivos listos para usar (H317). Van al sello y no al golden (D51).
BASES_CSVS   = [OUT_DIR / "csjn_base_por_caso.csv", OUT_DIR / "csjn_base_por_juez.csv"]

PY = sys.executable

# ── Etapas: (nombre, comando verbatim, outputs esperados) ────────────────────
# Comandos cableados desde la CLI REAL de cada script (leída H179; etapa
# extraer_normas leída H209). Nota: las flags NO son uniformes (--out en
# recursos, --input en materia) a propósito: verbatim, no normalizado.
# cwd=PIPELINE en todas (el parser lo requiere para
# `from parser_editorial import ...`; extraer_normas importa derivar_materia
# con sys.path propio; a los derivers, que resuelven por __file__, no los
# afecta).
def etapas_cadena(out_dir: Path = OUT_DIR):
    """Comandos del parser y de los siete derivers para la carpeta `out_dir`.
    Devuelve (etapa_parser, etapas_derivers); cada etapa es (nombre, comando,
    outputs esperados). ÚNICA lista de comandos de la cadena (v1.4, H238): el
    orquestador la usa con output/parser/ y check_regresion.py con una carpeta
    temporal. Los insumos que no produce la cadena (corpus, mapa, localizados,
    vocabularios) son siempre los del repo."""
    def c(csv_prod: Path) -> Path:
        return out_dir / csv_prod.name

    etapa_parser = ("parser", [
        PY, str(PIPELINE / "parser.py"),
        "--localizados", str(LOCALIZADOS),
        "--mapa", str(MAPA_PAG),
        "--corpus", str(CORPUS),
        "--output", str(c(CASOS)),
    ], [c(p) for p in PARSER_CSVS])

    etapas_derivers = [
        ("extraer_epilogos", [
            PY, str(PIPELINE / "extraer_epilogos.py"),
            "--zonas", str(c(ZONAS)),
            "--casos", str(c(CASOS)),
            "--corpus-dir", str(CORPUS),
            "--output", str(c(EPILOGO)),
        ], [c(EPILOGO)]),
        ("derivar_partes", [
            PY, str(PIPELINE / "derivar_partes.py"),
            "--casos", str(c(CASOS)),
            "--epilogo", str(c(EPILOGO)),
            "--output", str(c(PARTES)),
        ], [c(PARTES)]),
        # M59 (H209): extractor canónico de normas citadas — ANTES de materia,
        # que consume su sidecar (ambito=considerando).
        ("extraer_normas", [
            PY, str(PIPELINE / "extraer_normas.py"),
            "--casos", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--votos", str(c(VOTOS)),
            "--output", str(c(NORMAS)),
        ], [c(NORMAS)]),
        # M86 (H250): voces de los sumarios — ANTES de materia, que las usa.
        ("extraer_voces", [
            PY, str(PIPELINE / "extraer_voces.py"),
            "--casos", str(c(CASOS)),
            "--output", str(c(VOCES)),
        ], [c(VOCES)]),
        ("derivar_materia", [
            PY, str(PIPELINE / "derivar_materia.py"),
            "--input", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--normas", str(c(NORMAS)),
            "--voces", str(c(VOCES)),
            "--output", str(c(MATERIA)),
            "--vocab-dir", str(VOCAB_DIR),
        ], [c(MATERIA)]),
        ("derivar_recursos", [
            PY, str(PIPELINE / "derivar_recursos.py"),
            "--casos", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--epilogo", str(c(EPILOGO)),
            "--out", str(c(RECURSOS)),          # sic: --out, no --output
        ], [c(RECURSOS)]),
        # M81 (H250): uso del dictamen — DESPUÉS de recursos, que le da la disposición.
        ("derivar_dictamen", [
            PY, str(PIPELINE / "derivar_dictamen.py"),
            "--casos", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--recursos", str(c(RECURSOS)),
            "--output", str(c(DICTAMEN)),
        ], [c(DICTAMEN)]),
        # M87 (H258): inconstitucionalidad — DESPUÉS de recursos, que le da la disposición.
        ("derivar_inconstitucionalidad", [
            PY, str(PIPELINE / "derivar_inconstitucionalidad.py"),
            "--casos", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--recursos", str(c(RECURSOS)),
            "--output", str(c(INCONST)),
        ], [c(INCONST)]),
        # M90 (H308): arbitrariedad — DESPUÉS de recursos (vía y disposición), dictamen (si remite) y voces.
        ("derivar_arbitrariedad", [
            PY, str(PIPELINE / "derivar_arbitrariedad.py"),
            "--casos", str(c(CASOS)),
            "--textos", str(c(TEXTOS)),
            "--recursos", str(c(RECURSOS)),
            "--dictamen", str(c(DICTAMEN)),
            "--voces", str(c(VOCES)),
            "--output", str(c(ARBITR)),
        ], [c(ARBITR)]),
    ]
    return etapa_parser, etapas_derivers


ETAPA_PARSER, ETAPAS_DERIVERS = etapas_cadena(OUT_DIR)
# Fuera de etapas_cadena() a propósito: de esa lista sale el golden (ver el docstring).
ETAPA_BASES = ("construir_bases", [PY, str(PIPELINE / "construir_bases.py"), "--carpeta", str(OUT_DIR)], BASES_CSVS)

CMD_CHECK       = [PY, str(CHECK_REGRESION)]
CMD_MAKE_GOLDEN = [PY, str(CHECK_REGRESION), "--make-golden"]
# v1.9 (H265): las mismas dos órdenes sobre lo ya producido en output/parser/, sin correr la cadena.
CMD_CHECK_PRODUCIDO       = CMD_CHECK + ["--carpeta", str(OUT_DIR)]
CMD_MAKE_GOLDEN_PRODUCIDO = CMD_MAKE_GOLDEN + ["--carpeta", str(OUT_DIR)]
CMD_SELLO       = [PY, str(GENERAR_MANIFIESTO)]
CMD_VERIFY      = [PY, str(GENERAR_MANIFIESTO), "--verify"]
CMD_DOC         = [PY, str(TESTS / "check_documentacion.py")]   # H231: candado de cifras documentadas (solo lectura)

# ── Versiones: los módulos cuyo __version__ describe el estado de la cadena.
#    check_regresion.py declara __version__ desde su v2.0 (H238); se informa
#    en el pre-flight pero no entra a esta tabla (no moldea datos). ──────────
VERSION_FILES = {
    "parser":                   PIPELINE / "parser.py",
    "extraer_epilogos":         PIPELINE / "extraer_epilogos.py",
    "derivar_partes":           PIPELINE / "derivar_partes.py",
    "extraer_normas":           PIPELINE / "extraer_normas.py",   # M59 (H209)
    "extraer_voces":            PIPELINE / "extraer_voces.py",   # M86 (H250)
    "derivar_materia":          PIPELINE / "derivar_materia.py",
    "derivar_recursos":         PIPELINE / "derivar_recursos.py",
    "derivar_dictamen":         PIPELINE / "derivar_dictamen.py",   # M81 (H250)
    "derivar_inconstitucionalidad": PIPELINE / "derivar_inconstitucionalidad.py",   # M87 (H258)
    "derivar_arbitrariedad":    PIPELINE / "derivar_arbitrariedad.py",   # M90 (H308)
    "construir_bases":          PIPELINE / "construir_bases.py",   # H317
    "clasificador_disposicion": PIPELINE / "clasificador_disposicion.py",
    "clasificador_via":         PIPELINE / "clasificador_via.py",
    "clasificador_admision":    PIPELINE / "clasificador_admision.py",
    "clasificador_causa":       PIPELINE / "clasificador_causa.py",
    "generar_manifiesto":       GENERAR_MANIFIESTO,
}

RE_VERSION = re.compile(r'^__version__\s*=\s*["\']([^"\']+)["\']', re.M)


def leer_version(path: Path) -> str | None:
    try:
        m = RE_VERSION.search(path.read_text(encoding="utf-8"))
        return m.group(1) if m else None
    except OSError:
        return None


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def abort(msg: str, code: int = 2):
    print(f"\n[ABORT] {msg}")
    sys.exit(code)


# ── Huella de lo que lee la cadena (v1.9, H265) ──────────────────────────────
# Carpetas que la cadena puede leer. La lista salió de medir qué archivos abre una
# corrida completa (traza del 28/12/2026, correr_candados 0.9) y cubre de más a
# propósito (carpetas enteras): sobrar solo hace que algo corra cuando no hacía falta.
HUELLA_CARPETAS = [CORPUS, REPO_ROOT / "_meta", LOCALIZADOS.parent, MAPA_PAG.parent, PIPELINE]
HUELLA_PAQUETES = ["pandas", "numpy"]
CORRIDA_DIR     = REPO_ROOT / "output" / "_tmp_corrida_cadena"   # ignorada por la regla output/_tmp_*/
CORRIDA_ARCHIVO = CORRIDA_DIR / "corrida.json"


def huella(carpetas=None, archivos=()):
    """Huella sha256 de un conjunto de carpetas (recursivas) y archivos, más el
    entorno (Python, plataforma y HUELLA_PAQUETES). Devuelve (datos, total) con
    datos = {"entorno": {...}, "archivos": {ruta relativa al repo: sha256}}.
    Sin argumentos es la huella de lo que lee la cadena (HUELLA_CARPETAS)."""
    rutas = set(archivos)
    for carpeta in (HUELLA_CARPETAS if carpetas is None else carpetas):
        if carpeta.exists():
            rutas.update(r for r in carpeta.rglob("*")
                         if r.is_file() and "__pycache__" not in r.parts and r.suffix != ".pyc")
    sha = {r.relative_to(REPO_ROOT).as_posix(): sha256(r) for r in sorted(rutas) if r.exists()}
    entorno = {"python": platform.python_version(), "plataforma": sys.platform}
    for paquete in HUELLA_PAQUETES:
        try:
            entorno[paquete] = metadata.version(paquete)
        except metadata.PackageNotFoundError:
            entorno[paquete] = "ausente"
    datos = {"entorno": entorno, "archivos": sha}
    total = hashlib.sha256(json.dumps(datos, sort_keys=True).encode("utf-8")).hexdigest()
    return datos, total


def diferencias_huella(datos, guardada):
    """Lista corta de lo que cambió entre una huella y otra guardada (con las
    claves "entorno" y "archivos")."""
    cambios = [f"{k}: {guardada.get('entorno', {}).get(k, '?')} → {v}"
               for k, v in datos["entorno"].items() if guardada.get("entorno", {}).get(k) != v]
    viejos, nuevos = guardada["archivos"], datos["archivos"]
    cambios += [f"cambió {r}" for r in sorted(nuevos) if r in viejos and viejos[r] != nuevos[r]]
    cambios += [f"nuevo {r}" for r in sorted(nuevos) if r not in viejos]
    cambios += [f"ya no está {r}" for r in sorted(viejos) if r not in nuevos]
    return cambios


def borrar_corrida():
    """Toda corrida que escribe en output/parser/ empieza sin registro."""
    try:
        CORRIDA_ARCHIVO.unlink()
    except FileNotFoundError:
        pass


def guardar_corrida(datos, total):
    """Registro de una corrida completa: la huella de lo que leyó y el sha256 de
    los catorce CSV que dejó en output/parser/."""
    CORRIDA_DIR.mkdir(parents=True, exist_ok=True)
    registro = {"huella": total, "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "correr_pipeline": __version__,
                "csv": {p.name: sha256(p) for p in GOLDEN_CSVS}, **datos}
    tmp = CORRIDA_ARCHIVO.with_suffix(".tmp")
    tmp.write_text(json.dumps(registro, ensure_ascii=False, indent=1, sort_keys=True),
                   encoding="utf-8", newline="\n")
    os.replace(tmp, CORRIDA_ARCHIVO)


def leer_corrida():
    try:
        g = json.loads(CORRIDA_ARCHIVO.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    ok = (isinstance(g, dict) and g.get("huella") and isinstance(g.get("archivos"), dict)
          and isinstance(g.get("csv"), dict))
    return g if ok else None


def por_que_correr_cadena(forzar: bool = False) -> list[str]:
    """Para --regolden: razones por las que output/parser/ NO se puede congelar
    tal cual y hay que correr la cadena. Lista vacía = output/parser/ es la
    salida de la última corrida completa y nada de lo que lee la cadena cambió."""
    if forzar:
        return ["--forzar-cadena"]
    guardada = leer_corrida()
    if guardada is None:
        return ["no hay una corrida completa registrada en este disco "
                "(la deja la corrida normal o --consciente, no --solo-derivers)"]
    datos, total = huella()
    razones = diferencias_huella(datos, guardada) if total != guardada["huella"] else []
    for p in GOLDEN_CSVS:
        if not p.exists():
            razones.append(f"falta output/parser/{p.name}")
        elif guardada["csv"].get(p.name) != sha256(p):
            razones.append(f"output/parser/{p.name} no es el que dejó esa corrida")
    return razones


# ── Pre-flight ───────────────────────────────────────────────────────────────

DRIFT: list[str] = []          # .md de corpus/ fuera del dataset vigente (lo llena el pre-flight)
DRIFT_SIN_BASE = False         # True si no hay csjn_casos.csv contra el cual medir el drift


def alerta_drift():
    """ALERTA de corpus-drift. No frena: deja a la vista qué .md no están en el dataset."""
    if not DRIFT and not DRIFT_SIN_BASE:
        return
    print("\n" + "!" * 78)
    if DRIFT_SIN_BASE:
        print("[ALERTA corpus-drift] no hay csjn_casos.csv previo: no se puede saber si falta algún .md.")
    else:
        print(f"[ALERTA corpus-drift] {len(DRIFT)} .md de corpus/ NO están en el dataset vigente:")
        for n in DRIFT[:20]:
            print(f"   {n}")
        if len(DRIFT) > 20:
            print(f"   ... (+{len(DRIFT) - 20})")
        print("   La cadena NO los procesa: para incorporarlos hay que correr upstream a mano")
        print("   (catálogo, páginas y cruce; MAPA.md §orden 1-3). La corrida sigue.")
    print("!" * 78)


def preflight(args) -> dict[str, str | None]:
    """Verifica paths, lee versiones, aplica pins y detecta corpus-drift.
    Devuelve la tabla de versiones. Aborta (exit 2) ante cualquier desvío,
    salvo el corpus-drift, que solo alerta (v1.2)."""
    global DRIFT_SIN_BASE
    print(f"correr_pipeline v{__version__} — repo: {REPO_ROOT}")

    # (d) existencia de TODO lo que la corrida toca, antes de invocar nada.
    requeridos = [CHECK_REGRESION, GENERAR_MANIFIESTO, CORPUS, VOCAB_DIR,
                  LOCALIZADOS, MAPA_PAG] + list(VERSION_FILES.values())
    if args.solo_derivers:
        # los derivers consumen la salida del parser.
        requeridos += [CASOS, TEXTOS, VOTOS, ZONAS]
    if args.regolden:
        # --regolden asume producción ya refrescada por la corrida
        # --consciente previa: los catorce CSV que el golden va a congelar.
        requeridos += GOLDEN_CSVS
    faltan = [p for p in requeridos if not p.exists()]
    if faltan:
        print("[pre-flight] paths faltantes:")
        for p in faltan:
            print(f"   {p}")
        abort("no se invoca nada con paths faltantes (invariante d).")

    # (b) tabla de versiones en disco.
    versiones: dict[str, str | None] = {n: leer_version(p)
                                        for n, p in VERSION_FILES.items()}
    print("\n[pre-flight] versiones en disco:")
    for n, v in versiones.items():
        print(f"   {n:26s} {v or '—'}")
    print(f"   {'check_regresion':26s} {leer_version(CHECK_REGRESION) or '—'}  (control; no admite --esperar)")

    # pin opcional --esperar.
    if args.esperar:
        pines = {}
        for par in args.esperar.split(","):
            if "=" not in par:
                abort(f"--esperar malformado: {par!r} (formato nombre=version)")
            k, v = (t.strip() for t in par.split("=", 1))
            if k not in VERSION_FILES:
                abort(f"--esperar: {k!r} no es un módulo de la cadena "
                      f"(válidos: {', '.join(VERSION_FILES)})")
            pines[k] = v
        malos = [(k, v, versiones.get(k)) for k, v in pines.items()
                 if versiones.get(k) != v]
        if malos:
            for k, esp, real in malos:
                print(f"[pin] {k}: esperado {esp}, en disco {real}")
            abort("pin de versión no coincide (invariante b).")
        print(f"[pre-flight] pins OK: {pines}")

    # corpus-drift: .md en disco no presentes en el universo source_file del
    # casos.csv vigente (misma derivación que fuentes_corpus() del manifiesto).
    en_disco = {p.name for p in CORPUS.glob("*.md")}
    if not CASOS.exists():
        DRIFT_SIN_BASE = True
    else:
        sellados: set[str] = set()
        with CASOS.open(encoding="utf-8", newline="") as f:
            for fila in csv.DictReader(f):
                sf = (fila.get("source_file") or "").strip()
                if sf:
                    sellados.add(sf)
        DRIFT[:] = sorted(en_disco - sellados)
    alerta_drift()
    return versiones


# ── Ejecución de etapas ──────────────────────────────────────────────────────

def correr(cmd: list[str], nombre: str) -> int:
    """Corre un comando con cwd=PIPELINE y PYTHONUTF8=1, streaming directo."""
    print(f"\n[run:{nombre}] {' '.join(cmd)}")
    env = dict(os.environ, PYTHONUTF8="1")
    r = subprocess.run(cmd, cwd=str(PIPELINE), env=env)
    return r.returncode


def dependencias(etapas) -> dict[str, set[str]]:
    """{etapa: etapas cuya salida lee}. Sale de los comandos de etapas_cadena(): una etapa
    depende de otra si su comando nombra un archivo que la otra escribe. No hay una lista aparte
    que pueda quedar vieja (v1.10, H276)."""
    produce = {str(p): n for n, _, outs in etapas for p in outs}
    return {n: {produce[a] for a in cmd if a in produce and produce[a] != n}
            for n, cmd, _ in etapas}


def correr_derivers(etapas, de_a_uno: bool = False, al_terminar=None):
    """Corre las etapas de derivación. Cada una arranca apenas terminaron las que lee
    (dependencias()), así las que no dependen entre sí corren a la vez. Cada etapa escribe
    solo su CSV, así la salida es la misma que de a una (v1.10, H276).

    La salida de cada etapa se guarda y se imprime entera cuando termina, con su renglón
    [run:<etapa>], para que no se mezclen. al_terminar(nombre, outputs, t0) se llama al
    terminar cada una con código 0 (el orquestador controla la frescura; check_regresion,
    que existan). Devuelve None si todas dieron 0, o (nombre, código) de la primera que
    falló; en ese caso corta las que estaban corriendo. de_a_uno=True las corre una detrás de
    la otra, en el orden de la lista, como antes de la v1.10."""
    if de_a_uno:
        for nombre, cmd, outputs in etapas:
            t0 = time.time()
            sys.stdout.flush()
            rc = correr(cmd, nombre)
            if rc != 0:
                return nombre, rc
            if al_terminar:
                al_terminar(nombre, outputs, t0)
        return None

    import tempfile
    deps = dependencias(etapas)
    pendientes = list(etapas)
    hechas: set[str] = set()
    corriendo = {}     # nombre: (Popen, archivo de salida, t0, comando, outputs)
    env = dict(os.environ, PYTHONUTF8="1")
    sys.stdout.flush()
    try:
        while pendientes or corriendo:
            for e in [e for e in pendientes if deps[e[0]] <= hechas]:
                nombre, cmd, outputs = e
                pendientes.remove(e)
                salida = tempfile.TemporaryFile(mode="w+", encoding="utf-8", errors="replace")
                pr = subprocess.Popen(cmd, cwd=str(PIPELINE), env=env, stdout=salida,
                                      stderr=subprocess.STDOUT)
                corriendo[nombre] = (pr, salida, time.time(), cmd, outputs)
            if not corriendo:   # quedan etapas que esperan algo que nunca corre
                faltan = {n: sorted(deps[n] - hechas) for n, _, _ in pendientes}
                raise RuntimeError(f"dependencias sin resolver: {faltan}")
            time.sleep(0.1)
            for nombre in [n for n, (pr, *_) in corriendo.items() if pr.poll() is not None]:
                pr, salida, t0, cmd, outputs = corriendo.pop(nombre)
                salida.seek(0)
                print(f"\n[run:{nombre}] {' '.join(cmd)}")
                print(salida.read(), end="", flush=True)
                salida.close()
                if pr.returncode != 0:
                    return nombre, pr.returncode
                hechas.add(nombre)
                if al_terminar:
                    al_terminar(nombre, outputs, t0)
        return None
    finally:
        for pr, salida, *_ in corriendo.values():
            pr.kill()
            pr.wait()
            salida.close()


def _frescura(nombre: str, outputs: list[Path], t0: float):
    """(b) frescura post-etapa: cada output existe y es posterior al comienzo de la etapa."""
    frios = [p for p in outputs
             if not p.exists() or p.stat().st_mtime < t0 - 1]
    if frios:
        for p in frios:
            print(f"   [frescura] {p.name}: "
                  f"{'NO existe' if not p.exists() else 'mtime anterior a la etapa'}")
        abort(f"etapa '{nombre}' terminó 0 pero no refrescó su output "
              f"(clase H178-1: 'corrió pero no era / no escribió').", 1)
    print(f"[ok:{nombre}] {len(outputs)} output(s) frescos "
          f"({time.time() - t0:.1f}s)")


def etapa(nombre: str, cmd: list[str], outputs: list[Path]):
    """(a) fail-fast + (b) frescura post-etapa. Aborta con estado documentado."""
    t0 = time.time()
    rc = correr(cmd, nombre)
    if rc != 0:
        abort(f"etapa '{nombre}' salió con código {rc}. La secuencia NO "
              f"continúa. Estado: etapas previas ya escribieron a producción; "
              f"golden y manifest NO tocados.", 1)
    _frescura(nombre, outputs, t0)


def assert_golden_eq_prod():
    """(c) golden == producción, sha256 sobre los catorce CSV (5 del parser y,
    desde v1.4, 5 de los derivers)."""
    print("\n[invariante c] golden == producción (sha256, 14 CSV: 5 del parser y 9 de los derivers):")
    malos = []
    for p in GOLDEN_CSVS:
        g = GOLDEN_DIR / p.name
        if not g.exists() or not p.exists():
            malos.append((p.name, "falta " + ("golden" if not g.exists() else "producción")))
            continue
        hg, hp = sha256(g), sha256(p)
        estado = "OK" if hg == hp else "DIFIERE"
        print(f"   {p.name:28s} golden {hg[:12]}  prod {hp[:12]}  [{estado}]")
        if hg != hp:
            malos.append((p.name, "hash distinto"))
    if malos:
        abort("golden != producción — ciclo incompleto (clase H178-2). "
              "NO se sella. Adjudicar: ¿--make-golden corrido fuera del "
              "orquestador, o producción stale?", 1)
    print("   [CLEAN] invariante golden==producción sostenido.")


def gate_manifest(sellar: bool):
    """--verify primero (read-only). Si coincide, no hay nada que hacer.
    Si no coincide: con sellar=True (solo --regolden) re-sella y re-verifica;
    con sellar=False (corrida normal y --solo-derivers, v1.3) NO sella y frena
    con exit 4, porque esa corrida es de reproducción y un sello solo se hace
    a propósito (H237, D2 opción b)."""
    rc = correr(CMD_VERIFY, "manifest --verify")
    if rc == 0:
        print("[manifest] [CLEAN] sin cambios → no se re-sella.")
        return
    if not sellar:
        alerta_drift()
        abort("el disco NO coincide con el sello (diferencias arriba) y esta "
              "corrida NO sella. El manifest quedó intacto.\n"
              "   · Si estás reproduciendo el dataset: la corrida no reprodujo "
              "lo sellado; las líneas de arriba dicen qué archivo difiere.\n"
              "   · Si el cambio es tuyo y deliberado y NO movió ninguno de los "
              "catorce CSV (las etapas iniciales, un vocabulario, construir_bases): revisá las "
              "diferencias y sellá con\n"
              "       python scripts/pipeline/generar_manifiesto.py\n"
              "     y después  python scripts/pipeline/generar_manifiesto.py --verify\n"
              "   · Un cambio en alguno de los catorce CSV no llega hasta acá: lo "
              "frena antes check_regresion, con el diff, y se congela con --regolden.", 4)
    print("[manifest] verify falló (esperado: --regolden congela un cambio "
          "adjudicado) → re-sellando…")
    rc_sello = correr(CMD_SELLO, "manifest sello")
    if rc_sello == 3:
        abort("generar_manifiesto NO selló: candado de fin de línea (los "
              "archivos están nombrados arriba). El golden ya quedó congelado; "
              "el manifest NO se tocó. Corregir el fin de línea con "
              "scripts/auxiliares/normalizar_fin_de_linea.py y sellar con: "
              "python scripts/pipeline/generar_manifiesto.py", 1)
    if rc_sello != 0:
        abort("generar_manifiesto (sello) falló.", 1)
    if correr(CMD_VERIFY, "manifest --verify (post-sello)") != 0:
        abort("manifest --verify falló INMEDIATAMENTE después del sello: "
              "algo mutó los canónicos entre sello y verify.", 1)
    print("[manifest] re-sellado y verificado [CLEAN].")


# ── Plan (dry-run) ───────────────────────────────────────────────────────────

def plan(args):
    secuencia = []
    if args.regolden:
        razones = por_que_correr_cadena(args.forzar_cadena)
        if razones:
            paso = ("check_regresion --make-golden (corre la cadena: " + "; ".join(razones[:3])
                    + (f" y {len(razones) - 3} más" if len(razones) > 3 else "") + ")", CMD_MAKE_GOLDEN)
        else:
            paso = ("check_regresion --make-golden (congela output/parser/ sin correr la cadena: "
                    "nada cambió desde la última corrida completa)", CMD_MAKE_GOLDEN_PRODUCIDO)
        secuencia = [paso,
                     ("assert golden==producción", None),
                     (ETAPA_BASES[0], ETAPA_BASES[1]),
                     ("manifest (verify → sella si difiere)", CMD_VERIFY),
                     ("check_documentacion (frena si hay FALLOS)", CMD_DOC)]
    else:
        if not args.solo_derivers:
            secuencia.append((ETAPA_PARSER[0], ETAPA_PARSER[1]))
        secuencia += [(n, c) for n, c, _ in [*ETAPAS_DERIVERS, ETAPA_BASES]]
        if args.solo_derivers:
            secuencia.append(("check_regresion (gate; corre la cadena entera en una carpeta temporal, "
                              "porque el parser no se corrió)", CMD_CHECK))
        else:
            secuencia.append(("check_regresion (gate; compara output/parser/ con el golden, "
                              "no vuelve a correr la cadena)", CMD_CHECK_PRODUCIDO))
        secuencia += [("assert golden==producción", None),
                      ("manifest --verify (no sella; si difiere, frena con exit 4)", CMD_VERIFY),
                      ("check_documentacion (informe; no bloquea)", CMD_DOC)]
    print("\n[PLAN] secuencia exacta (nada se ejecuta):")
    for i, (n, c) in enumerate(secuencia, 1):
        print(f"\n  {i}. {n}")
        if c:
            print(f"     {' '.join(c)}")
    print("\n[PLAN] upstream FUERA del alcance v1 (correr a mano, MAPA.md "
          "§orden 1-3): construir_catalogo → detectar_paginas → "
          "cruzar_catalogo_y_mapa.")
    print("[PLAN] fin del dry-run: 0 comandos ejecutados.")


# ── Main ─────────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(
        description="M42 — orquestador de la cadena canónica (MAPA.md como spec).")
    ap.add_argument("--plan", action="store_true",
                    help="imprime la secuencia exacta sin ejecutar nada")
    ap.add_argument("--solo-derivers", action="store_true",
                    help="saltea el parser (epilogos→partes→normas→voces→materia→recursos→dictamen)")
    ap.add_argument("--consciente", action="store_true",
                    help="tolera [FAIL] del check: imprime el diff y frena "
                         "(exit 3) sin tocar golden ni manifest")
    ap.add_argument("--regolden", action="store_true",
                    help="tras adjudicar un --consciente: make-golden + "
                         "assert hashes + re-sello")
    ap.add_argument("--forzar-cadena", action="store_true",
                    help="en --regolden, corre la cadena aunque nada de lo que lee haya "
                         "cambiado desde la última corrida completa")
    ap.add_argument("--derivers-de-a-uno", action="store_true",
                    help="corre los derivers uno detrás del otro, como antes de la v1.10, para "
                         "comparar; por defecto los que no dependen entre sí corren a la vez")
    ap.add_argument("--esperar", metavar="PINS",
                    help='pin de versiones, ej. "parser=24.0,clasificador_disposicion=1.15"')
    ap.add_argument("--ignorar-corpus-drift", action="store_true",
                    help="sin efecto desde v1.2: el corpus-drift alerta y no frena")
    args = ap.parse_args()

    if args.regolden and (args.solo_derivers or args.consciente):
        abort("--regolden es un modo propio: no se combina con "
              "--solo-derivers ni --consciente.")
    if args.forzar_cadena and not args.regolden:
        abort("--forzar-cadena solo va con --regolden.")

    preflight(args)

    if args.plan:
        plan(args)
        alerta_drift()
        return 0

    if args.regolden:
        t0 = time.time()
        razones = por_que_correr_cadena(args.forzar_cadena)
        if razones:
            print("\n[regolden] se corre la cadena antes de congelar, porque:")
            for r in razones[:10]:
                print(f"   · {r}")
            if len(razones) > 10:
                print(f"   · (y {len(razones) - 10} más)")
            cmd_golden = CMD_MAKE_GOLDEN
        else:
            g = leer_corrida()
            print(f"\n[regolden] output/parser/ es la salida de la corrida completa del {g.get('fecha', '?')} "
                  f"y nada de lo que lee la cadena cambió desde entonces ({len(g['archivos'])} archivos, "
                  f"huella {g['huella'][:12]}). Se congela lo producido, sin correr la cadena. "
                  f"Para correrla igual: --forzar-cadena")
            cmd_golden = CMD_MAKE_GOLDEN_PRODUCIDO
        rc = correr(cmd_golden, "check_regresion --make-golden")
        if rc != 0:
            abort(f"--make-golden salió con código {rc}.", 1)
        frios = [p.name for p in GOLDEN_CSVS
                 if not (GOLDEN_DIR / p.name).exists()
                 or (GOLDEN_DIR / p.name).stat().st_mtime < t0 - 1]
        if frios:
            abort(f"--make-golden no refrescó: {', '.join(frios)}", 1)
        assert_golden_eq_prod()          # el candado anti-H178-2
        etapa(*ETAPA_BASES)              # las bases que se sellan salen de los CSV que se sellan
        gate_manifest(sellar=True)
        alerta_drift()
        if correr(CMD_DOC, "check_documentacion (candado de cifras documentadas)") != 0:
            # El sello ya quedó hecho: la documentación no está sellada, así que no lo invalida.
            abort("check_documentacion FALLA: la documentación no coincide con los datos (detalle arriba). "
                  "El golden y el sello YA quedaron hechos y son válidos. Corregir README/CODEBOOK/MAPA o "
                  "las tablas de _meta/documentacion/ y volver a correr: "
                  "python scripts/tests/check_documentacion.py", 1)
        print("\n[FIN] ciclo re-golden completo: golden congelado, "
              "invariante (c) sostenido, manifest verificado, documentación verificada.")
        return 0

    # ── corrida normal / --solo-derivers ──
    borrar_corrida()                 # v1.9: el registro vale solo para la corrida completa que lo dejó
    completa = not args.solo_derivers
    if completa:
        huella_antes = huella()      # lo que la cadena va a leer, antes de la primera etapa
        etapa(*ETAPA_PARSER)
    falla = correr_derivers(ETAPAS_DERIVERS, de_a_uno=args.derivers_de_a_uno,
                            al_terminar=_frescura)
    if falla:
        abort(f"etapa '{falla[0]}' salió con código {falla[1]}. La secuencia NO "
              f"continúa. Estado: etapas previas ya escribieron a producción; "
              f"golden y manifest NO tocados.", 1)
    etapa(*ETAPA_BASES)

    if completa:
        # v1.9 (H265): la cadena acaba de correr entera a output/parser/ y cada etapa pasó el
        # control de frescura, así que el gate compara eso con el golden. No la corre otra vez.
        rc = correr(CMD_CHECK_PRODUCIDO, "check_regresion (gate, sobre lo producido)")
    else:
        # --solo-derivers: el parser no se corrió; el gate corre la cadena entera aparte.
        rc = correr(CMD_CHECK, "check_regresion (gate)")
    if rc == 2:
        abort("check_regresion abortó por infra (código 2): revisar paths/golden.", 1)
    if completa:
        if huella()[1] == huella_antes[1]:
            guardar_corrida(*huella_antes)
        else:
            print("[corrida] algo de lo que lee la cadena cambió mientras corría: no se registra "
                  "la corrida y un --regolden va a correr la cadena.")
    if rc == 1:
        if not args.consciente:
            abort("check_regresion [REGRESION] y la corrida NO es --consciente. "
                  "Estado: producción refrescada, golden viejo, manifest NO "
                  "resellado. Si el cambio es deliberado (parser, deriver, "
                  "clasificador o vocabulario): adjudicar el diff de arriba y "
                  "correr --consciente / --regolden; si no, revertir el cambio "
                  "y re-correr.", 1)
        print("\n[CONSCIENTE] check [FAIL] tolerado como esperado. El diff quedó "
              "impreso arriba. FRENO acá: golden y manifest NO tocados.")
        print("  Siguiente paso tras adjudicar el diff:  correr_pipeline.py --regolden")
        alerta_drift()
        return 3
    print("[gate] check_regresion [CLEAN].")

    assert_golden_eq_prod()
    gate_manifest(sellar=False)      # v1.3: la corrida normal no sella (exit 4 si difiere)
    if correr(CMD_DOC, "check_documentacion (informe; no bloquea)") != 0:
        print("[AVISO] check_documentacion: la documentación no coincide con los datos (detalle arriba). "
              "La corrida no se detiene; corregirla antes del próximo --regolden, que sí frena.")
    alerta_drift()
    print("\n[FIN] cadena completa: etapas OK, gate [CLEAN], invariante (c) "
          "sostenido, manifest verificado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
