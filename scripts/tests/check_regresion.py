#!/usr/bin/env python3
"""
Harness de regresion de la cadena (corpus-csjn).
================================================

Congela como GOLDEN los DIEZ CSV de output/parser/ y verifica que una corrida
nueva de la cadena los reproduzca byte-a-byte:

  - los 5 que escribe scripts/pipeline/parser.py (casos, textos, votos, zonas,
    editorial), y
  - desde la v2.0 (H238, M36) los 5 que escriben los derivers (epilogo, partes,
    normas, materia, recursos).

Pensado para refactor seguro (REE): refactor = misma salida, mejor estructura.
Si una sola celda cambia, el runner falla con codigo 1. Un cambio deliberado
(parser, deriver, clasificador o vocabulario de materia) tambien falla: se
adjudica con el diff a la vista y se congela con correr_pipeline.py --regolden.

Ubicacion esperada: scripts/tests/check_regresion.py
Golden:             scripts/tests/golden/  (commitear al repo)

Uso (desde cualquier carpeta del repo):
    python scripts/tests/check_regresion.py --make-golden   # congela el estado actual
    python scripts/tests/check_regresion.py                 # verifica contra el golden
    python scripts/tests/check_regresion.py --carpeta DIR   # compara los catorce CSV que ya estan en DIR, sin correr la cadena
    python scripts/tests/check_regresion.py --make-golden --carpeta DIR   # congela los catorce CSV de DIR, sin correr la cadena

Carpeta ya producida (v2.4): con --carpeta no corre nada. Compara con el golden
(o congela) los catorce CSV que ya estan en DIR. Lo usa el orquestador, que acaba
de correr la cadena a output/parser/ y no necesita correrla otra vez para
compararla. Quien llama responde de que DIR sea la salida de la cadena que esta
en el disco: el orquestador lo asegura con la frescura de cada etapa y, en
--regolden, con la huella de lo que lee la cadena. Sin --carpeta este script
corre la cadena el mismo, como siempre. Ese es el candado suelto.

Como corre: arma una carpeta temporal y corre ahi el parser y despues los siete
derivers, estos sobre la salida temporal del parser. Los comandos NO estan
escritos aca: los toma de correr_pipeline.etapas_cadena(), que es la unica
lista de comandos de la cadena, asi el control corre exactamente lo mismo que
el orquestador. El runner NUNCA pisa output/parser/ productivo.

Cambio de encabezado (v2.0, M62 punto a): si a un CSV le cambia el encabezado,
las columnas se emparejan por nombre. Las que ya existian se comparan celda por
celda y las nuevas y las quitadas se informan aparte. El CSV queda igual en
[FAIL], porque un cambio de schema tambien se adjudica.

Exit codes: 0 [CLEAN] · 1 algun CSV difiere del golden o falta en el golden ·
2 abort de infraestructura (paths, etapa que falla, no hay golden).
"""

from __future__ import annotations

import sys
import csv
import shutil
import hashlib
import tempfile
import argparse
from pathlib import Path

__version__ = "2.6"  # H308 (M90): los CSV son catorce, con csjn_casos_arbitrariedad.csv. Misma lógica. // 2.5: H276: los derivers corren con correr_derivers() de correr_pipeline 1.10, los que no dependen entre si a la vez; --derivers-de-a-uno los corre como antes. Misma comparacion, mismos codigos de salida. 2.4: H265: --carpeta DIR compara con el golden (o, con --make-golden, congela) los trece CSV que ya estan en DIR, sin correr la cadena; lo usa correr_pipeline 1.9 para no correrla dos veces. Sin --carpeta nada cambia: corre la cadena en una carpeta temporal. Misma comparacion, mismos codigos de salida. 2.3: H258: trece CSV, los que declara correr_pipeline 1.8. 2.2: H250: doce CSV, los que declara correr_pipeline 1.6. 2.1: H250: once CSV, los que declara correr_pipeline 1.5. 2.0: H238 (M36, D19 opcion a; M62 punto a). (1) El golden cubre los diez CSV: corre el parser y los cinco derivers a una carpeta temporal y compara los diez (hasta aca, sin __version__, corria solo el parser y comparaba cinco). (2) Los comandos salen de correr_pipeline.etapas_cadena(); este script ya no repite ninguno. (3) Ante un encabezado distinto compara por nombre las columnas que ya existian, celda por celda, e informa aparte las nuevas y las quitadas (antes cortaba en "HEADER cambiado"). (4) Un CSV que falta en el golden es una falla (exit 1), antes se salteaba con [skip]. (5) --make-golden no copia nada si la corrida no genero los diez.

# ── Rutas (relativas a la raiz del repo) ─────────────────────────────────────
# scripts/tests/check_regresion.py -> parents[2] = raiz del repo
REPO_ROOT   = Path(__file__).resolve().parents[2]
PIPELINE    = REPO_ROOT / "scripts" / "pipeline"
GOLDEN_DIR  = REPO_ROOT / "scripts" / "tests" / "golden"

# La lista de comandos y la de CSV viven en el orquestador (fuente unica).
sys.path.insert(0, str(PIPELINE))
import correr_pipeline as cadena  # noqa: E402

# H126: csjn_casos_textos.csv tiene campos > 131072 (considerando_text full, H113).
# El default de csv.reader hace crashear diff_celdas la primera vez que textos
# difiere del golden. Se sube al máximo seguro (2**31-1: el C long de Windows es
# de 32 bits aunque Python sea 64-bit, sys.maxsize haría OverflowError).
# Va DESPUES del import de correr_pipeline, que fija un limite mas bajo.
csv.field_size_limit(2**31 - 1)

# Los catorce CSV del golden, en el orden de la cadena: 5 del parser + 9 de derivers.
OUTPUTS_PARSER   = [p.name for p in cadena.PARSER_CSVS]
OUTPUTS_DERIVERS = [p.name for p in cadena.DERIVER_CSVS]
OUTPUTS = OUTPUTS_PARSER + OUTPUTS_DERIVERS

# Cuantos diffs de celda mostrar por archivo antes de cortar.
MAX_DIFFS = 25
# Cuantos valores de muestra mostrar de una columna nueva o quitada.
MAX_MUESTRA_COL = 5
# Largo maximo de un valor de muestra de una columna nueva o quitada.
MAX_LARGO_MUESTRA = 200


def _etapas(out_dir: Path):
    etapa_parser, etapas_derivers = cadena.etapas_cadena(out_dir)
    return [etapa_parser] + etapas_derivers


def _check_inputs():
    insumos = [cadena.LOCALIZADOS, cadena.MAPA_PAG, cadena.CORPUS, cadena.VOCAB_DIR]
    scripts = [Path(cmd[1]) for _, cmd, _ in _etapas(GOLDEN_DIR)]
    faltan = [p for p in scripts + insumos if not p.exists()]
    if faltan:
        print("[ABORT] No encuentro estos paths (¿corres desde el repo correcto?):")
        for p in faltan:
            print(f"   {p}")
        sys.exit(2)


def _escribio(nombre, outputs, _t0=None):
    faltan = [p.name for p in outputs if not p.exists()]
    if faltan:
        print(f"[ABORT] la etapa '{nombre}' termino en 0 pero no escribio: {', '.join(faltan)}")
        sys.exit(2)


def correr_cadena(out_dir: Path, derivers_de_a_uno: bool = False):
    """Corre el parser y los derivers a out_dir, con los comandos del
    orquestador (cwd=scripts/pipeline, PYTHONUTF8=1). Los derivers leen la
    salida del parser de out_dir, no la de output/parser/. Desde 2.5 (H276) los
    derivers corren con correr_derivers() del orquestador: los que no dependen
    entre si, a la vez."""
    etapa_parser, etapas_derivers = cadena.etapas_cadena(out_dir)
    nombre, cmd, outputs = etapa_parser
    sys.stdout.flush()
    rc = cadena.correr(cmd, nombre)
    if rc != 0:
        print(f"[ABORT] la etapa '{nombre}' salio con codigo {rc}")
        sys.exit(2)
    _escribio(nombre, outputs)
    falla = cadena.correr_derivers(etapas_derivers, de_a_uno=derivers_de_a_uno, al_terminar=_escribio)
    if falla:
        print(f"[ABORT] la etapa '{falla[0]}' salio con codigo {falla[1]}")
        sys.exit(2)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _leer(path: Path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.reader(f))


def _recortar(valor: str) -> str:
    if len(valor) <= MAX_LARGO_MUESTRA:
        return repr(valor)
    return repr(valor[:MAX_LARGO_MUESTRA]) + f"… ({len(valor)} caracteres)"


def diff_celdas(golden: Path, nuevo: Path):
    """Diff posicional fila a fila. La cadena es determinista (itera ordenado),
    asi que comparar por posicion detecta cambios de celda, filas agregadas/
    quitadas y reordenamientos. Devuelve lista de strings describiendo diffs.
    Si el encabezado cambio, delega en diff_schema (columnas por nombre)."""
    rg = _leer(golden)
    rn = _leer(nuevo)

    if rg[0] != rn[0]:
        return diff_schema(rg, rn)

    diffs = []
    if len(rg) != len(rn):
        diffs.append(f"  N FILAS: golden={len(rg)-1}  nuevo={len(rn)-1}  (dif={len(rn)-len(rg)})")

    header = rg[0]
    n = min(len(rg), len(rn))
    for i in range(1, n):
        if rg[i] == rn[i]:
            continue
        caso = rg[i][0] if rg[i] else "?"
        # columnas que difieren
        for j in range(max(len(rg[i]), len(rn[i]))):
            vg = rg[i][j] if j < len(rg[i]) else "<falta>"
            vn = rn[i][j] if j < len(rn[i]) else "<falta>"
            if vg != vn:
                col = header[j] if j < len(header) else f"col{j}"
                diffs.append(f"  fila {i} [{caso}] col '{col}':\n"
                             f"      golden: {vg!r}\n      nuevo : {vn!r}")
                if len(diffs) >= MAX_DIFFS:
                    diffs.append(f"  ... (cortado en {MAX_DIFFS} diffs)")
                    return diffs
    return diffs


def diff_schema(rg, rn):
    """Diff cuando el encabezado cambio (M62 punto a). Empareja las columnas por
    NOMBRE: las que ya existian se comparan celda por celda (fila contra fila,
    por posicion, igual que diff_celdas) y se informa el total de celdas
    distintas; las columnas nuevas y las quitadas se informan aparte. rg y rn
    son las filas ya leidas (golden y nuevo), con el encabezado en la fila 0."""
    hg, hn = rg[0], rn[0]
    out = []

    if len(set(hg)) != len(hg) or len(set(hn)) != len(hn):
        out.append(f"  HEADER cambiado:\n    golden: {hg}\n    nuevo : {hn}")
        out.append("  Hay nombres de columna repetidos: no se pueden emparejar por nombre "
                   "y las columnas no se comparan.")
        return out

    ig = {c: j for j, c in enumerate(hg)}
    in_ = {c: j for j, c in enumerate(hn)}
    comunes  = [c for c in hg if c in in_]
    nuevas   = [c for c in hn if c not in ig]
    quitadas = [c for c in hg if c not in in_]
    reordenadas = [c for c in hn if c in ig] != comunes

    def _lista(cols):
        return f" ({', '.join(cols)})" if cols else ""

    linea = (f"  ENCABEZADO cambiado: {len(nuevas)} columna(s) nueva(s){_lista(nuevas)}, "
             f"{len(quitadas)} quitada(s){_lista(quitadas)}")
    if reordenadas:
        linea += "; el orden de las que ya existian cambio (se comparan por nombre)"
    out.append(linea)

    if len(rg) != len(rn):
        out.append(f"  N FILAS: golden={len(rg)-1}  nuevo={len(rn)-1}  (dif={len(rn)-len(rg)})")

    # ── columnas que ya existian: celda por celda ──
    n = min(len(rg), len(rn))
    celdas = filas = 0
    muestras = []
    for i in range(1, n):
        fg, fn = rg[i], rn[i]
        caso = fg[0] if fg else "?"
        hubo = False
        for c in comunes:
            vg = fg[ig[c]] if ig[c] < len(fg) else "<falta>"
            vn = fn[in_[c]] if in_[c] < len(fn) else "<falta>"
            if vg != vn:
                celdas += 1
                hubo = True
                if len(muestras) < MAX_DIFFS:
                    muestras.append(f"  fila {i} [{caso}] col '{c}':\n"
                                    f"      golden: {vg!r}\n      nuevo : {vn!r}")
        filas += hubo
    comparadas = n - 1
    if celdas == 0:
        out.append(f"  Columnas que ya existian ({len(comunes)}): 0 celdas distintas "
                   f"en {comparadas} filas comparadas. IDENTICAS.")
    else:
        corte = f" (se muestran las primeras {MAX_DIFFS})" if celdas > MAX_DIFFS else ""
        out.append(f"  Columnas que ya existian ({len(comunes)}): {celdas} celda(s) distinta(s) "
                   f"en {filas} fila(s), sobre {comparadas} filas comparadas{corte}:")
        out.extend(muestras)

    # ── columnas nuevas y quitadas: aparte ──
    def _aparte(titulo, cols, filas_csv, idx, id_col):
        for c in cols:
            j = idx[c]
            con = [(i, f) for i, f in enumerate(filas_csv) if i >= 1 and j < len(f) and f[j] != ""]
            cola = " Primeros valores:" if con else ""
            out.append(f"  {titulo} '{c}': {len(con)} de {len(filas_csv)-1} filas con valor.{cola}")
            for i, f in con[:MAX_MUESTRA_COL]:
                caso = f[id_col] if id_col < len(f) else "?"
                out.append(f"      fila {i} [{caso}]: {_recortar(f[j])}")

    # la columna que identifica el caso es la primera del golden
    _aparte("Columna nueva", nuevas, rn, in_, in_.get(hg[0], 0) if hg else 0)
    _aparte("Columna quitada (valores del golden)", quitadas, rg, ig, 0)
    return out


def _carpeta_producida(carpeta: Path) -> Path:
    """Valida una carpeta ya producida (--carpeta): tiene que existir y no ser el golden."""
    carpeta = carpeta.resolve()
    if not carpeta.is_dir():
        print(f"[ABORT] --carpeta: no existe la carpeta {carpeta}")
        sys.exit(2)
    if carpeta == GOLDEN_DIR.resolve():
        print("[ABORT] --carpeta: es la carpeta del golden; compararlo consigo mismo no controla nada.")
        sys.exit(2)
    return carpeta


def _congelar(origen: Path):
    faltan = [n for n in OUTPUTS if not (origen / n).exists()]
    if faltan:
        print(f"[ABORT] faltan en {origen}: {', '.join(faltan)}. No se copio NADA al golden.")
        sys.exit(2)
    for name in OUTPUTS:
        # copyfile y no copy2: la fecha del golden es la del momento en que se congela,
        # venga de una carpeta temporal o de una ya producida (el orquestador la controla).
        shutil.copyfile(origen / name, GOLDEN_DIR / name)
        print(f"[golden] {name}  sha256={sha256(GOLDEN_DIR / name)[:12]}")


def make_golden(carpeta: Path | None = None, derivers_de_a_uno: bool = False):
    """Congela el golden. Sin `carpeta` corre la cadena a una carpeta temporal y
    congela esa salida. Con `carpeta` (v2.4) congela los catorce CSV que ya estan
    ahi, sin correr nada."""
    _check_inputs()
    GOLDEN_DIR.mkdir(parents=True, exist_ok=True)
    if carpeta is not None:
        carpeta = _carpeta_producida(carpeta)
        print(f"[make-golden] sin correr la cadena: se congela lo que ya esta en {carpeta}\n")
        _congelar(carpeta)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            correr_cadena(tmp, derivers_de_a_uno)
            print()
            _congelar(tmp)
    print(f"\n[OK] Golden congelado en {GOLDEN_DIR} ({len(OUTPUTS)} CSV: "
          f"{len(OUTPUTS_PARSER)} del parser y {len(OUTPUTS_DERIVERS)} de los derivers).")
    print("     Acordate de commitearlo: es el contrato de regresion.")


def comparar(carpeta: Path) -> tuple[list[str], list[str]]:
    """Compara los catorce CSV de `carpeta` con el golden e imprime el resultado de
    cada uno, con el diff de celdas de los que difieren. Devuelve (fallidos,
    sin_golden)."""
    print(f"\n── Comparacion contra golden ({len(OUTPUTS)} CSV: {len(OUTPUTS_PARSER)} del parser "
          f"y {len(OUTPUTS_DERIVERS)} de los derivers) ──")
    fallidos = []
    sin_golden = []
    for name in OUTPUTS:
        g, nuevo = GOLDEN_DIR / name, carpeta / name
        if not g.exists():
            print(f"  [FALTA] {name}: no esta en el golden")
            sin_golden.append(name)
            continue
        if not nuevo.exists():
            print(f"  [FAIL] {name}: la cadena no lo genero esta corrida")
            fallidos.append(name)
            continue
        if sha256(g) == sha256(nuevo):
            print(f"  [OK]   {name}")
        else:
            print(f"  [FAIL] {name}: difiere del golden")
            fallidos.append(name)
            for line in diff_celdas(g, nuevo):
                print(line)
    return fallidos, sin_golden


def check(carpeta: Path | None = None, derivers_de_a_uno: bool = False):
    """Verifica contra el golden. Sin `carpeta` corre la cadena a una carpeta
    temporal y compara esa salida. Con `carpeta` (v2.4) compara los catorce CSV
    que ya estan ahi, sin correr nada."""
    _check_inputs()
    if not GOLDEN_DIR.exists() or not any((GOLDEN_DIR / n).exists() for n in OUTPUTS):
        print(f"[ABORT] no hay golden en {GOLDEN_DIR}. Corre primero --make-golden")
        sys.exit(2)

    if carpeta is not None:
        carpeta = _carpeta_producida(carpeta)
        print(f"[check] sin correr la cadena: se compara lo que ya esta en {carpeta}")
        fallidos, sin_golden = comparar(carpeta)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            correr_cadena(tmp, derivers_de_a_uno)
            fallidos, sin_golden = comparar(tmp)

    print()
    if fallidos or sin_golden:
        if fallidos:
            print(f"[REGRESION] {len(fallidos)}/{len(OUTPUTS)} CSV cambiaron: {', '.join(fallidos)}")
            print("Si esto es un refactor, NO mergear: refactor = misma salida.")
        if sin_golden:
            print(f"[GOLDEN INCOMPLETO] {len(sin_golden)}/{len(OUTPUTS)} CSV no estan en el golden: "
                  f"{', '.join(sin_golden)}")
            print("Para congelarlos:  python scripts/pipeline/correr_pipeline.py --regolden")
        sys.exit(1)
    print(f"[CLEAN] los {len(OUTPUTS)} CSV son identicos al golden. Salida intacta.")
    sys.exit(0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Harness de regresion de la cadena corpus-csjn")
    ap.add_argument("--make-golden", action="store_true",
                    help="Regenera y congela los 14 CSV como golden (commitear)")
    ap.add_argument("--carpeta", metavar="DIR", type=Path,
                    help="No corre la cadena: compara (o, con --make-golden, congela) "
                         "los 14 CSV que ya estan en DIR")
    ap.add_argument("--derivers-de-a-uno", action="store_true",
                    help="corre los derivers uno detras del otro, como antes de la 2.5, para comparar")
    args = ap.parse_args()
    if args.make_golden:
        make_golden(args.carpeta, args.derivers_de_a_uno)
    else:
        check(args.carpeta, args.derivers_de_a_uno)
