#!/usr/bin/env python3
"""
generar_manifiesto.py — M14: manifiesto de procedencia del pipeline corpus-csjn.

Escribe `output/parser/_manifest.json` con la procedencia COMPLETA de la cadena:

  A) git: commit HEAD + si el árbol estaba sucio  -> fija TODO el código del repo
     (todos los scripts del pipeline, transitivamente) cuando dirty=false.
  B) pipeline_scripts: __version__ de los scripts de la cadena, en orden
     (detectar_paginas -> construir_catalogo -> cruzar -> parser/_editorial ->
     extraer_normas -> derivar_materia -> derivar_recursos), seguidos de los
     clasificadores fuente-única de la capa-deriver (disposicion/via/admision/causa).
     Capa legible, redundante con el commit.
  C) corpus / vocabularios / inputs / outputs: hash + bytes (+ filas en CSV) de
     los artefactos, de la fuente cruda a los finales. Captura el DATO (cambios de
     corpus / vocabularios / intermedios que el commit no distingue). Cada
     artefacto generado por el pipeline registra qué script lo generó; el corpus
     crudo y los vocabularios no tienen generador de pipeline (no se regeneran al
     correr la cadena: se leen fijos).

     El set del corpus NO se globea ni se hardcodea: se DERIVA de la columna
     `source_file` de csjn_casos.csv (el parser ya anota, por caso, de qué archivo
     salió cada caso). Así el manifiesto sella exactamente lo que produjo este
     dataset —ni los tomos parqueados que están en corpus/ pero no se parsearon,
     ni una lista a mano que haya que sincronizar—. Si el dataset declara una
     fuente que no está en corpus/, falla ruidoso. Cuando se desparqueen tomos
     (335/336), entran solos al re-correr el pipeline: source_file crece y el
     manifiesto los sella, sin tocar código ni conteos.

     Los vocabularios SÍ son allow-list explícita: el directorio _meta/vocab_materia/
     tiene además archivos que el pipeline NO lee (ver VOCABULARIOS), así que un
     glob sellaría procedencia falsa.

     Por archivo: sha256 + n_bytes (+ n_rows en CSV). En corpus y vocabularios,
     arriba, un `digest` único (sha256 de las líneas `nombre:sha256` ordenadas)
     que resume los N hashes: detecta "cambió algo" de un vistazo, mientras el
     detalle por archivo localiza CUÁL.

No toca ningún CSV -> golden intacto -> check_regresion [CLEAN] por construcción.

Modos:
  (sin flag)  genera / sobreescribe el manifiesto. Antes de sellar corre el candado
              de fin de línea (H237, M70): si alguno de los archivos que se sellan
              trae fin de línea de Windows (CRLF), NO sella, nombra cada archivo y
              sale con código 3. El candado solo lee: no convierte nada.
  --verify    re-hashea corpus+vocabularios+inputs+outputs y los compara contra el
              manifiesto; sale con código != 0 si algo no coincide (red de integridad).
              Desde la 1.20 falla también si el código declara un archivo que no está
              en el sello, o si el sello tiene uno que el código ya no declara (B229).
              Si un archivo que no coincide trae fin de línea de Windows, lo dice.

Por qué el candado: el sello es el sha256 de los bytes de cada archivo, y el
repositorio (`.gitattributes`) y Dataverse los guardan con fin de línea Unix. Un
archivo sellado con fin de línea de Windows tiene otro sha256 que el mismo archivo
en un clon, y el sello no cierra fuera del disco donde se hizo. Con el candado,
el sello solo se puede hacer sobre archivos que son iguales en cualquier disco.

Exit codes: 0 OK · 1 --verify con discrepancias · 2 --verify sin manifiesto ·
3 candado de fin de línea (no se selló).

Uso:
    python scripts/pipeline/generar_manifiesto.py
    python scripts/pipeline/generar_manifiesto.py --verify
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

__version__ = "1.21"  # H317: suma construir_bases.py y las dos bases listas para usar, csjn_base_por_caso.csv y csjn_base_por_juez.csv. 1.20: H310 (B229): --verify falla también si la lista de archivos del sello no es la que declara el código; suma catalogo_suplemento_editorial.csv (sección tablas_catalogo) y la versión de comunes.py. 1.19: H308: suma derivar_arbitrariedad.py y csjn_casos_arbitrariedad.csv (M90). 1.18: H259: suma lecturas_tipo_de_norma.csv. 1.17: H258: suma derivar_inconstitucionalidad.py, csjn_casos_inconstitucionalidad.csv y la sección tablas_lecturas (M87). 1.16: H251: suma vocab_originarias.csv (D33). 1.15: H250: suma vocab_terminos.csv (M80). 1.14: H250: suma extraer_voces.py, csjn_casos_voces.csv y vocab_voces.csv (M86). 1.13: H250: suma derivar_dictamen.py y csjn_casos_dictamen.csv (M81). 1.12: H244-22: sección tablas_jueces con las tablas de _meta/jueces/ que lee el parser (jueces_csjn, is_full_bench_vacio y correcciones_posiciones, B198). Cambian lo que sale del parser y hasta ahora solo las cubría el golden. Formato del manifest 4→5. // 1.11 H244-13: _manifest.json se escribe con fin de línea Unix también en Windows (write_text sin newline lo escribía con CRLF). Mismo contenido. // 1.10 H237 (M70): candado de fin de línea. Antes de sellar revisa los archivos que se sellan (corpus, vocabularios, intermedios y los diez CSV); si alguno trae CRLF no sella, lo nombra y sale con código 3. --verify avisa cuando un archivo que no coincide trae CRLF. Solo lee. Formato del manifest sin cambios (4); la huella sigue siendo el sha256 del archivo. // 1.9 H209 (M59 paso 1): +extraer_normas.py a la capa B; +csjn_casos_normas.csv a OUTPUTS (9->10 canonicos). // 1.8 H167 (M35): -csjn_editorial_indice_partes.csv (fósil) de OUTPUTS, 10->9 canónicos

# csjn_casos.csv tiene campos de texto grandes (considerando_text). Subimos el
# límite de campo de csv a un valor amplio pero seguro en Windows (sys.maxsize
# desborda el C long allá; 10**7 no).
csv.field_size_limit(10 ** 7)

# ── Rutas resueltas respecto del propio script (robusto al cwd) ───────────────
SCRIPT_DIR = Path(__file__).resolve().parent          # .../scripts/pipeline
REPO_ROOT  = SCRIPT_DIR.parent.parent                 # raíz del repo
OUTPUT_DIR = REPO_ROOT / "output"
CORPUS_DIR = REPO_ROOT / "corpus"
VOCAB_DIR  = REPO_ROOT / "_meta" / "vocab_materia"
JUECES_DIR = REPO_ROOT / "_meta" / "jueces"
LECTURAS_DIR = REPO_ROOT / "_meta" / "inconstitucionalidad"
CATALOGO_META_DIR = REPO_ROOT / "_meta"
MANIFEST_PATH = OUTPUT_DIR / "parser" / "_manifest.json"

SCHEMA_VERSION = 7  # H310: + tablas_catalogo. 6: H258: + tablas_lecturas. 5: H244-22: + tablas_jueces

# ── Capa B: scripts del pipeline, en orden de la cadena ──────────────────────
PIPELINE_SCRIPTS = [
    "detectar_paginas.py",
    "construir_catalogo.py",
    "cruzar_catalogo_y_mapa.py",
    "parser.py",
    "parser_editorial.py",
    "derivar_materia.py",
    "derivar_recursos.py",
    "derivar_dictamen.py",   # M81 (H250): uso del dictamen (consume recursos)
    "derivar_inconstitucionalidad.py",   # M87 (H258): inconstitucionalidad (consume recursos)
    "derivar_arbitrariedad.py",   # M90 (H308): arbitrariedad (consume recursos, dictamen y voces)
    "construir_bases.py",    # H317: une los CSV en las dos bases listas para usar (última etapa)
    "extraer_epilogos.py",   # M29: extrae la zona epílogo del .md (insumo de partes)
    "derivar_partes.py",     # M29: deriva recurrente/recurrido + rol del epílogo
    "extraer_voces.py",      # M86 (H250): voces de los sumarios (insumo de materia)
    "extraer_normas.py",     # M59 (H209): sidecar caso x norma x ambito (insumo de materia)
    # capa-deriver: módulos fuente-única que importa derivar_recursos. Su lógica no
    # cuelga de la versión del deriver, así que se sellan aparte (gap de provenance
    # de capa B, H146/H148). No cuentan como artefactos (--verify suma solo datos).
    "clasificador_disposicion.py",
    "clasificador_via.py",
    "clasificador_admision.py",
    "clasificador_causa.py",
    "comunes.py",            # H310: unir_cortes, que importan el parser, dos derivers y dos clasificadores
]

# ── Capa C: artefactos del pipeline. (ruta relativa a output/, generador) ────
# inputs = intermedios de la cadena; outputs = los catorce CSV canónicos finales y las dos bases que los unen (H317)
# (9->10 en H209: +csjn_casos_normas.csv, M59; 10->11 en H250: +csjn_casos_dictamen.csv, M81; 11->12 en H250: +csjn_casos_voces.csv, M86; 12->13 en H258: +csjn_casos_inconstitucionalidad.csv, M87; 13->14 en H308: +csjn_casos_arbitrariedad.csv, M90).
# Allow-list explícita a propósito (no glob): excluye BASELINE/_manifest.json,
# y si falta un canónico el script grita en vez de manifestar parcial en silencio.
# El corpus crudo NO va acá: se deriva de source_file (ver fuentes_corpus()).
INPUTS = [
    ("mapa/mapa_paginas.csv",               "detectar_paginas.py"),
    ("catalogo/catalogo.csv",               "construir_catalogo.py"),
    ("catalogo/secciones_indices.csv",      "construir_catalogo.py"),
    ("localizacion/fallos_localizados.csv", "cruzar_catalogo_y_mapa.py"),
]
OUTPUTS = [
    ("parser/csjn_casos.csv",                   "parser.py"),
    ("parser/csjn_casos_textos.csv",            "parser.py"),
    ("parser/csjn_casos_votos.csv",             "parser.py"),
    ("parser/csjn_casos_zonas.csv",             "parser.py"),
    ("parser/csjn_casos_editorial.csv",         "parser.py"),
    ("parser/csjn_casos_voces.csv",             "extraer_voces.py"), # M86 (H250)
    ("parser/csjn_casos_materia.csv",           "derivar_materia.py"),
    ("parser/csjn_casos_recursos.csv",          "derivar_recursos.py"),
    ("parser/csjn_casos_epilogo.csv",           "extraer_epilogos.py"),
    ("parser/csjn_casos_partes.csv",            "derivar_partes.py"),
    ("parser/csjn_casos_normas.csv",            "extraer_normas.py"),   # M59 (H209)
    ("parser/csjn_casos_dictamen.csv",          "derivar_dictamen.py"), # M81 (H250)
    ("parser/csjn_casos_inconstitucionalidad.csv", "derivar_inconstitucionalidad.py"), # M87 (H258)
    ("parser/csjn_casos_arbitrariedad.csv", "derivar_arbitrariedad.py"), # M90 (H308)
    ("parser/csjn_base_por_caso.csv",           "construir_bases.py"), # H317
    ("parser/csjn_base_por_juez.csv",           "construir_bases.py"), # H317
]

# ── Capa C': vocabularios controlados que lee derivar_materia.py ─────────────
# Inputs de la capa materia (los lee cargar_vocabularios()); sin generador de
# pipeline: la cadena los lee fijos, no los reescribe al correr. Allow-list
# explícita: el directorio _meta/vocab_materia/ contiene además archivos que el
# pipeline NO lee (vocab_objeto_seed.csv, residual_diagnostico.csv) -> quedan
# fuera a propósito; un glob sellaría algo que no es input.
VOCABULARIOS = [
    "indice_normas.csv",
    "vocab_keywords.csv",
    "vocab_partes.csv",
    "vocab_objeto.csv",
    "vocab_coocurrencia.csv",
    "vocab_voces.csv",       # M86 (H250)
    "vocab_terminos.csv",    # M80 (H250)
    "vocab_originarias.csv", # D33 (H251)
]

# ── Capa C'': tablas de jueces que lee parser.py (H244-22) ─────────────────
# Sin generador: el parser las lee fijas y cambian lo que publica (quién es juez
# de la Corte y en qué período, is_full_bench vacío de B186, posiciones que el
# tomo corrige contra la firma de B198). Allow-list explícita, como vocabularios.
TABLAS_JUECES = [
    "jueces_csjn.csv",
    "is_full_bench_vacio.csv",
    "correcciones_posiciones.csv",
]

# ── Capa C''': lecturas que aplica derivar_inconstitucionalidad.py (M87, H258) ─
# Sin generador: fallos leídos en el tomo que la regla no lee bien, y qué norma es cuando la frase no lo dice.
TABLAS_LECTURAS = [
    "lecturas_inconstitucionalidad.csv",
    "lecturas_tipo_de_norma.csv",   # H259
]

# ── Capa C'''': suplemento que lee construir_catalogo.py (H310) ─────────────
# Sin generador: fallos que el índice del tomo omite, leídos en el tomo (H189).
TABLAS_CATALOGO = [
    "catalogo_suplemento_editorial.csv",
]

# sección del manifiesto -> (carpeta, archivos), en el orden del manifiesto
AUTORADAS = {
    "vocabularios":    (VOCAB_DIR, VOCABULARIOS),
    "tablas_jueces":   (JUECES_DIR, TABLAS_JUECES),
    "tablas_lecturas": (LECTURAS_DIR, TABLAS_LECTURAS),
    "tablas_catalogo": (CATALOGO_META_DIR, TABLAS_CATALOGO),
}

# CSV del que se derivan los archivos crudos del corpus (columna source_file).
CASOS_CSV = OUTPUT_DIR / "parser" / "csjn_casos.csv"


# ── Helpers ──────────────────────────────────────────────────────────────────
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def contar_crlf(path: Path) -> int:
    """Cantidad de fines de línea de Windows (la secuencia CR LF) en el archivo.
    Lee en binario y por bloques; cuenta también el par que queda partido entre
    dos bloques."""
    n, cr_pendiente = 0, False
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            if cr_pendiente and chunk[:1] == b"\n":
                n += 1
            n += chunk.count(b"\r\n")
            cr_pendiente = chunk.endswith(b"\r")
    return n


def archivos_que_se_sellan() -> list[tuple[str, Path]]:
    """(sección del manifiesto, ruta) de cada archivo que entra al sello, en el
    orden del manifiesto. Misma derivación que construir_manifiesto()."""
    return ([("corpus", CORPUS_DIR / n) for n in fuentes_corpus()]
            + [(clave, carpeta / n) for clave, (carpeta, nombres) in AUTORADAS.items() for n in nombres]
            + [("inputs", OUTPUT_DIR / p) for p, _ in INPUTS]
            + [("outputs", OUTPUT_DIR / p) for p, _ in OUTPUTS])


def candado_fin_de_linea() -> list[tuple[str, str, int]]:
    """H237 (M70). Devuelve (sección, ruta relativa, cantidad de CRLF) de cada
    archivo que se sella y trae fin de línea de Windows. Lista vacía = se puede
    sellar. Solo lee. Un archivo que falta no es asunto del candado: lo informa
    entrada_artefacto() al sellar."""
    hallados = []
    for seccion, path in archivos_que_se_sellan():
        if not path.exists():
            continue
        n = contar_crlf(path)
        if n:
            hallados.append((seccion, path.relative_to(REPO_ROOT).as_posix(), n))
    return hallados


def sellar() -> int:
    """Candado y, si pasa, sello. Con el candado en falta no se escribe nada."""
    hallados = candado_fin_de_linea()
    if hallados:
        print(f"[CANDADO] NO se sella: {len(hallados)} archivo(s) de los que se sellan "
              f"traen fin de línea de Windows (CRLF).")
        for seccion, ruta, n in hallados:
            print(f"  - [{seccion}] {ruta}  ({n} fines de línea de Windows)")
        print("  El sello guarda el sha256 de los bytes de cada archivo, y el repositorio y\n"
              "  Dataverse los guardan con fin de línea Unix: sellado así, no cerraría en\n"
              "  ningún otro disco. El manifiesto NO se tocó. Este candado no convierte nada.\n"
              "  Cómo se arregla (deja cada archivo igual al del repositorio y muestra la\n"
              "  comprobación de antes y de después):\n"
              "      python scripts/auxiliares/normalizar_fin_de_linea.py            (solo lee)\n"
              "      python scripts/auxiliares/normalizar_fin_de_linea.py --convertir\n"
              "  Un archivo generado (intermedio o CSV) también se corrige volviendo a correr\n"
              "  su etapa, que escribe con fin de línea Unix. Detalle en CODEBOOK §12.")
        return 3
    escribir(construir_manifiesto())
    return 0


def contar_filas_csv(path: Path) -> int:
    """Registros de datos (sin header). csv.reader maneja newlines embebidos."""
    with path.open(encoding="utf-8", newline="") as f:
        n = sum(1 for _ in csv.reader(f))
    return max(n - 1, 0)


def leer_version_estatica(py_path: Path) -> str:
    """Lee `__version__` del fuente sin importar el módulo (sin efectos colaterales)."""
    if not py_path.exists():
        return "ausente"
    arbol = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    for nodo in arbol.body:
        if isinstance(nodo, ast.Assign):
            for destino in nodo.targets:
                if (isinstance(destino, ast.Name) and destino.id == "__version__"
                        and isinstance(nodo.value, ast.Constant)
                        and isinstance(nodo.value.value, str)):
                    return nodo.value.value
    return "desconocida"


def versiones_pipeline() -> dict[str, str]:
    return {s: leer_version_estatica(SCRIPT_DIR / s) for s in PIPELINE_SCRIPTS}


def info_git() -> dict:
    """commit HEAD + si el árbol estaba sucio. None si no hay git."""
    def _git(*args):
        return subprocess.run(
            ["git", *args], cwd=REPO_ROOT,
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    try:
        return {"commit": _git("rev-parse", "HEAD"),
                "dirty": bool(_git("status", "--porcelain"))}
    except (subprocess.CalledProcessError, FileNotFoundError):
        return {"commit": None, "dirty": None}


def entrada_artefacto(abs_path: Path, generado_por: str | None) -> tuple[str, dict]:
    """Entrada de manifiesto para un archivo, raíz-agnóstica (sirve a output/,
    corpus/ y _meta/). `generado_por=None` para fuente / vocabulario sin generador
    de pipeline. El path se guarda relativo a la raíz del repo. n_rows solo para CSV."""
    if not abs_path.exists():
        raise FileNotFoundError(
            f"Falta artefacto: {abs_path.relative_to(REPO_ROOT).as_posix()}")
    info: dict = {"path": abs_path.relative_to(REPO_ROOT).as_posix()}
    if generado_por is not None:
        info["generated_by"] = generado_por
        info["generator_version"] = leer_version_estatica(SCRIPT_DIR / generado_por)
    info["sha256"] = sha256_file(abs_path)
    if abs_path.suffix == ".csv":
        info["n_rows"] = contar_filas_csv(abs_path)
    info["n_bytes"] = abs_path.stat().st_size
    return abs_path.name, info


def fuentes_corpus() -> list[str]:
    """Nombres .md del corpus que produjeron este dataset, derivados de la columna
    source_file de csjn_casos.csv (no glob, no lista a mano). Preserva los nombres
    de la CSJN tal cual (separadores `.`, `_`, `-` inconsistentes incluidos)."""
    if not CASOS_CSV.exists():
        raise FileNotFoundError(
            f"No se puede derivar el corpus: falta {CASOS_CSV.relative_to(REPO_ROOT).as_posix()}")
    nombres: set[str] = set()
    with CASOS_CSV.open(encoding="utf-8", newline="") as f:
        for fila in csv.DictReader(f):
            sf = (fila.get("source_file") or "").strip()
            if sf:
                nombres.add(sf)
    if not nombres:
        raise ValueError("csjn_casos.csv no tiene source_file: no se puede sellar el corpus")
    return sorted(nombres)


def digest_conjunto(hashes: dict[str, str]) -> str:
    """Huella única de un conjunto de archivos: sha256 de las líneas
    `nombre:sha256` ordenadas. Resume los N hashes en uno (smoke detector); el
    detalle por archivo localiza CUÁL. Lo usan corpus y vocabularios."""
    h = hashlib.sha256()
    for nombre in sorted(hashes):
        h.update(f"{nombre}:{hashes[nombre]}\n".encode("utf-8"))
    return h.hexdigest()


def _seccion_autorada(files: dict) -> dict:
    """Arma una sección de fuente sin generador (corpus / vocabularios):
    n_files + digest único + detalle por archivo."""
    return {
        "n_files": len(files),
        "digest": digest_conjunto({n: info["sha256"] for n, info in files.items()}),
        "files": files,
    }


def entradas_corpus() -> dict:
    files = dict(entrada_artefacto(CORPUS_DIR / nombre, None)
                 for nombre in fuentes_corpus())
    return _seccion_autorada(files)


def entradas_autoradas(clave: str) -> dict:
    """Sección de una lista fija de archivos sin generador (ver AUTORADAS)."""
    carpeta, nombres = AUTORADAS[clave]
    return _seccion_autorada(dict(entrada_artefacto(carpeta / n, None) for n in nombres))


# ── Construcción / escritura / verificación ──────────────────────────────────
def construir_manifiesto() -> dict:
    corpus       = entradas_corpus()
    inputs       = dict(entrada_artefacto(OUTPUT_DIR / p, g) for p, g in INPUTS)
    outputs      = dict(entrada_artefacto(OUTPUT_DIR / p, g) for p, g in OUTPUTS)
    return {
        "schema_version": SCHEMA_VERSION,
        "manifest_generator_version": __version__,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "git": info_git(),
        "pipeline_scripts": versiones_pipeline(),
        "corpus": corpus,
        **{clave: entradas_autoradas(clave) for clave in AUTORADAS},
        "inputs": inputs,
        "outputs": outputs,
    }


def escribir(m: dict) -> None:
    MANIFEST_PATH.write_text(
        json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] {MANIFEST_PATH}")
    for clave in ("corpus", *AUTORADAS):
        s = m[clave]
        print(f"  -- {clave} --   {s['n_files']} archivos   digest {s['digest'][:12]}…")
    for seccion in ("inputs", "outputs"):
        print(f"  -- {seccion} --")
        for nombre, info in m[seccion].items():
            print(f"     {nombre:<34} {info['n_rows']:>7} filas  "
                  f"{info['sha256'][:12]}…  v{info['generator_version']}")


def _nota_crlf(path: Path) -> str:
    """Aclaración para una discrepancia de --verify: dice si el archivo del disco
    trae fin de línea de Windows (la causa más común de un sha256 distinto)."""
    return " — el archivo del disco trae fin de línea de Windows (CRLF)" if contar_crlf(path) else ""


def _verificar_seccion_digest(seccion: dict, etiqueta: str) -> list[str]:
    """Verifica una sección autorada (corpus / vocabularios): sha256 por archivo
    (localiza CUÁL cambió) + huella única (detecta "cambió algo")."""
    problemas: list[str] = []
    files = seccion.get("files", {})
    disco: dict[str, str] = {}
    for nombre, info in files.items():
        path = REPO_ROOT / info["path"]
        if not path.exists():
            problemas.append(f"{nombre}: falta en disco"); continue
        h = sha256_file(path)
        disco[nombre] = h
        if h != info["sha256"]:
            problemas.append(
                f"{nombre}: sha256 no coincide "
                f"(manifiesto {info['sha256'][:12]}… / disco {h[:12]}…)"
                + _nota_crlf(path))
    if files and len(disco) == len(files):
        recalc = digest_conjunto(disco)
        if recalc != seccion.get("digest"):
            problemas.append(
                f"{etiqueta} digest no coincide con disco "
                f"(manifiesto {str(seccion.get('digest'))[:12]}… / recalculado {recalc[:12]}…)")
    return problemas


def diferencias_de_lista(g: dict) -> list[str]:
    """B229 (H310). Compara qué archivos están en el sello con los que declara el
    código. Sin esto, un archivo nuevo sin sellar daba [CLEAN]."""
    if not CASOS_CSV.exists():
        return []   # sin csjn_casos.csv no se sabe qué tomos son; su falta ya se informa
    declarados = {(s, p.relative_to(REPO_ROOT).as_posix()) for s, p in archivos_que_se_sellan()}
    sellados = {(s, i["path"]) for s in ("corpus", *AUTORADAS) for i in g.get(s, {}).get("files", {}).values()}
    sellados |= {(s, i["path"]) for s in ("inputs", "outputs") for i in g.get(s, {}).values()}
    return ([f"{ruta}: el código lo declara ({s}) y no está en el sello" for s, ruta in sorted(declarados - sellados)]
            + [f"{ruta}: está en el sello ({s}) y el código no lo declara" for s, ruta in sorted(sellados - declarados)])


def verificar() -> int:
    if not MANIFEST_PATH.exists():
        print(f"[ERROR] no existe {MANIFEST_PATH}; corré sin --verify primero.")
        return 2
    g = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    problemas, n = diferencias_de_lista(g), 0

    # secciones autoradas: corpus + vocabularios (hash por archivo + digest único)
    for clave in ("corpus", *AUTORADAS):
        seccion = g.get(clave, {})
        n += len(seccion.get("files", {}))
        problemas += _verificar_seccion_digest(seccion, clave)

    # inputs + outputs (artefactos generados por la cadena)
    for seccion in ("inputs", "outputs"):
        for nombre, info in g.get(seccion, {}).items():
            n += 1
            path = REPO_ROOT / info["path"]
            if not path.exists():
                problemas.append(f"{nombre}: falta en disco"); continue
            h = sha256_file(path)
            if h != info["sha256"]:
                problemas.append(
                    f"{nombre}: sha256 no coincide "
                    f"(manifiesto {info['sha256'][:12]}… / disco {h[:12]}…)"
                    + _nota_crlf(path))

    if problemas:
        print("[INTEGRIDAD] discrepancias:")
        for p in problemas:
            print(f"  - {p}")
        return 1
    print(f"[CLEAN] {n} artefactos coinciden con el manifiesto.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="M14 — manifiesto de procedencia del pipeline.")
    ap.add_argument("--verify", action="store_true",
                    help="comparar artefactos contra el manifiesto existente (read-only)")
    args = ap.parse_args()
    return verificar() if args.verify else sellar()


if __name__ == "__main__":
    raise SystemExit(main())
