#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_documentacion.py — candado de cifras documentadas (H231).

Compara lo que el README y el CODEBOOK afirman con los CSV canónicos y falla si no coincide.
Es de SOLO LECTURA: no escribe nada (actualizar_codebook.py es el que repara el CODEBOOK).

Qué chequea (v0.1)
  [1] CODEBOOK: tablas de archivos (§2), cifras en línea (§3 a §7), tablas de valores (§8) y
      versión del parser. Reutiliza actualizar_codebook.actualizar() en memoria, sin copiar su lógica.
  [2] Tipos: cada variable de §3 a §7 con el tipo que declara (integer, integer (0/1), string,
      string (si/no), boolean) contra los valores de todos los CSV que la tienen.
  [3] Versiones: la cadena de versiones del README contra el __version__ de cada script.
  [4] Copias denormalizadas: cada copia que documenta el CODEBOOK igual a su valor en csjn_casos.csv.
  [5] Cifras declaradas: _meta/documentacion/cifras_documentadas.csv (cifra, ancla, universo, denominador).
      La cifra tiene que aparecer a menos de 60 caracteres de su ancla, para no confundirla con otra igual de la misma línea.
  [6] Cifras sin declarar: porcentajes y números con separador de miles en el README y en la prosa
      del CODEBOOK que no están en la tabla. Es solo INFORMACIÓN en v0.1 (no bloquea).

Estados de la tabla y de las excepciones de tipo
  vigente    debe coincidir con los datos; si no coincide, FAIL.
  conocida   discrepancia ya registrada en DEUDA_TECNICA (M78); si no coincide, WARN (no bloquea).
             Si ya coincide, WARN para pasarla a vigente.

Uso (desde la raíz del repo)
  python scripts/tests/check_documentacion.py

Exit 0 = sin FAIL (puede haber WARN)   |   Exit 1 = hay al menos un FAIL
"""
__version__ = "0.1"  # H231: primera versión, candado de cifras documentadas de solo lectura

import collections
import csv
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "auxiliares"))
import actualizar_codebook as AC  # noqa: E402  (reutiliza cargar() y actualizar(); no duplica la lógica)

OUT = RAIZ / "output" / "parser"
PIPE = RAIZ / "scripts" / "pipeline"
DECL = RAIZ / "_meta" / "documentacion" / "cifras_documentadas.csv"
DOCS = {"README.md": RAIZ / "README.md", "CODEBOOK.md": RAIZ / "CODEBOOK.md"}

# Validadores de los tipos que usa el CODEBOOK. Un valor vacío (null) siempre se acepta.
TIPOS = {
    "integer": lambda v: re.fullmatch(r"-?\d+", v) is not None,
    "integer (0/1)": lambda v: v in ("0", "1"),
    "string": lambda v: True,
    "string (si/no)": lambda v: v in ("si", "no"),
    "boolean": lambda v: v in ("True", "False"),
}

# Copias denormalizadas que documenta el CODEBOOK (§4 línea 150; §6 líneas 179 y 198).
COPIAS = {
    "csjn_casos_votos.csv": ["tomo", "outcome", "voting_pattern", "is_originaria", "is_full_bench",
                             "is_merit_decision", "wc_mayoria", "wc_votos", "dictamen_presente"],
    "csjn_casos_recursos.csv": ["es_queja"],
}

VENTANA = 60  # la cifra debe estar a menos de 60 caracteres de su ancla

RE_VERSION = re.compile(r"""^__version__\s*=\s*["']([^"']+)["']""", re.M)
RE_PAR_VERSION = re.compile(r"(\w+) `([\d.]+)`")
RE_PCT = re.compile(r"\d+,\d+ ?%")
RE_MIL = re.compile(r"\d{1,3}(?:[.,]\d{3})+")


def valor_cifra(s):
    """'50,6 %' -> (50.6, 1 decimal); '5.894' -> (5894.0, 0 decimales)."""
    t = s.replace("%", "").strip()
    if "," in t:
        ent, dec = t.split(",", 1)
        dec = dec.strip()
        return float(ent.replace(".", "") + "." + dec), len(dec)
    return float(t.replace(".", "")), 0


def leer_decl():
    with DECL.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def universos(T):
    casos = T["csjn_casos.csv"][1]
    return {"casos": len(casos),
            "fallos": sum(1 for r in casos if r["tipo_entrada"] == "fallo")}


def contar(T, archivo, filtro):
    filas = T[archivo][1]
    conds = [c.split("=", 1) for c in filtro.split(";") if c.strip()]
    return sum(1 for r in filas if all(r.get(k) == v for k, v in conds))


def check_codebook(T, cb_lineas, version_parser):
    """[1] Reutiliza actualizar_codebook.actualizar() sobre una copia en memoria."""
    return AC.actualizar(list(cb_lineas), T, version_parser)


def leer_tipos(cb_lineas):
    """Tipo declarado por variable, en las tablas de §3 a §7 (la primera aparición gana)."""
    ini = next(i for i, l in enumerate(cb_lineas) if l.startswith("## 3."))
    fin = next(i for i, l in enumerate(cb_lineas) if l.startswith("## 8."))
    tipos = {}
    for l in cb_lineas[ini:fin]:
        m = re.match(r"\|\s*`(\w+)`\s*\|\s*([^|]+?)\s*\|", l)
        if m and m.group(1) not in tipos:
            tipos[m.group(1)] = m.group(2)
    return tipos


def check_tipos(T, tipos, excepciones):
    """[2] Devuelve (fallos, avisos, n_chequeos). excepciones: {columna: id} conocidas."""
    fallos, avisos, n = [], [], 0
    usada = set()
    for var, tipo in tipos.items():
        if tipo not in TIPOS:
            avisos.append(f"tipo no reconocido por el candado: {var} declara '{tipo}'")
            continue
        for archivo, (h, filas) in T.items():
            if var not in h:
                continue
            n += 1
            malos = collections.Counter(r[var] for r in filas
                                        if r[var] != "" and not TIPOS[tipo](r[var]))
            if not malos:
                continue
            msg = f"{archivo} · {var} declara '{tipo}' pero trae {dict(malos.most_common(4))}"
            if var in excepciones:
                usada.add(var)
                avisos.append(f"[{excepciones[var]}] conocida: {msg}")
            else:
                fallos.append(msg)
    for var, id_ in excepciones.items():
        if var not in usada and any(var in h for h, _ in T.values()):
            avisos.append(f"[{id_}] conocida ya no falla: {var} cumple su tipo declarado; pasar a vigente")
    return fallos, avisos, n


def check_versiones(readme_lineas):
    """[3] Versiones de la cadena que lista el README contra el __version__ de cada script."""
    fallos, n = [], 0
    linea = next((l for l in readme_lineas if l.startswith("Versiones de la cadena:")), None)
    if linea is None:
        return ["README: no se encuentra la línea «Versiones de la cadena»"], 0
    for nombre, declarada in RE_PAR_VERSION.findall(linea):
        n += 1
        f = PIPE / f"{nombre}.py"
        if not f.exists():
            fallos.append(f"README lista '{nombre}' pero no existe scripts/pipeline/{nombre}.py")
            continue
        m = RE_VERSION.search(f.read_text(encoding="utf-8"))
        real = m.group(1) if m else None
        if real != declarada:
            fallos.append(f"README dice {nombre} {declarada}; el script tiene __version__ = {real}")
    return fallos, n


def check_copias(T):
    """[4] Cada copia denormalizada igual a su valor en csjn_casos.csv, fila por fila."""
    fallos, n = [], 0
    casos = {r["caso_id_canonico"]: r for r in T["csjn_casos.csv"][1]}
    for archivo, cols in COPIAS.items():
        h, filas = T[archivo]
        for col in cols:
            if col not in h:
                fallos.append(f"{archivo} no tiene la columna {col} que documenta el CODEBOOK")
                continue
            n += 1
            malas = sum(1 for r in filas
                        if (casos.get(r["caso_id_canonico"]) or {}).get(col) != r[col])
            if malas:
                fallos.append(f"{archivo} · {col}: {malas} filas distintas de csjn_casos.csv")
    return fallos, n


def check_declaradas(T, U, decl, docs):
    """[5] Cifras de la tabla. Devuelve (fallos, avisos, n_ok)."""
    fallos, avisos, n_ok = [], [], 0
    for r in decl:
        if r["tipo"] not in ("conteo", "porcentaje"):
            continue
        id_, estado = r["id"], r["estado"]
        hits = [l for l in docs[r["documento"]] if r["ancla"] in l]
        if len(hits) != 1:
            msg = f"[{id_}] ancla «{r['ancla']}» aparece {len(hits)} veces en {r['documento']} (debe ser 1)"
            (fallos if estado == "vigente" else avisos).append(msg)
            continue
        linea = hits[0]
        pos = linea.index(r["ancla"])
        ventana = linea[pos: pos + len(r["ancla"]) + VENTANA]
        if r["cifra"] not in ventana:
            msg = (f"[{id_}] la cifra «{r['cifra']}» no aparece junto a su ancla «{r['ancla']}» "
                   f"en {r['documento']} (ventana de {VENTANA} caracteres)")
            (fallos if estado == "vigente" else avisos).append(msg)
            continue
        valor_doc, dec = valor_cifra(r["cifra"])
        num = contar(T, r["archivo"], r["filtro"])
        if r["tipo"] == "conteo":
            calc = float(num)
        else:
            calc = round(num / U[r["denominador"]] * 100, dec)
        coincide = abs(calc - valor_doc) < 1e-9
        if coincide:
            n_ok += 1
            if estado == "conocida":
                avisos.append(f"[{id_}] conocida ya coincide con los datos: pasar a vigente")
        else:
            msg = f"[{id_}] {r['documento']} dice «{r['cifra']}» y los datos dan {calc:g} · {r['nota']}"
            (fallos if estado == "vigente" else avisos).append(
                msg if estado == "vigente" else f"conocida, sigue distinta: {msg}")
    return fallos, avisos, n_ok


def check_sin_declarar(docs, decl):
    """[6] Solo información. CODEBOOK: se excluyen las filas de tabla (las cubre actualizar_codebook)."""
    res = {}
    for doc, lineas in docs.items():
        decl_doc = {r["cifra"] for r in decl if r["documento"] == doc and r["cifra"]}
        fuente = [l for l in lineas if not (doc == "CODEBOOK.md" and l.startswith("|"))]
        tokens = []
        for l in fuente:
            tokens += RE_PCT.findall(l) + RE_MIL.findall(l)
        sin = [t for t in tokens if t not in decl_doc]
        res[doc] = (len(sin), sorted(set(sin))[:8])
    return res


def main():
    docs = {n: p.read_text(encoding="utf-8").split("\n") for n, p in DOCS.items()}
    T = AC.cargar(OUT)
    U = universos(T)
    version_parser = AC.RE_VERSION_PARSER.search(
        (PIPE / "parser.py").read_text(encoding="utf-8")).group(1)
    decl = leer_decl()
    excepciones = {r["ancla"].strip("`"): r["id"] for r in decl
                   if r["tipo"] == "excepcion_tipo" and r["estado"] == "conocida"}
    tipos = leer_tipos(docs["CODEBOOK.md"])

    f_all, a_all = [], []

    # [1]
    cambios = check_codebook(T, docs["CODEBOOK.md"], version_parser)
    f1 = [f"CODEBOOK L{n}: antes «{v[:90]}» · ahora «{nv[:90]}»" for n, v, nv in cambios]
    print(f"[1] CODEBOOK (§2, §3 en línea, §8 y versión del parser): "
          f"{'CLEAN' if not f1 else f'FAIL ({len(f1)})'}")
    f_all += [("1", m) for m in f1]

    # [2]
    f2, a2, n2 = check_tipos(T, tipos, excepciones)
    print(f"[2] Tipos declarados contra los valores ({len(tipos)} variables, {n2} columnas chequeadas): "
          f"{'CLEAN' if not f2 else f'FAIL ({len(f2)})'}")
    f_all += [("2", m) for m in f2]
    a_all += [("2", m) for m in a2]

    # [3]
    f3, n3 = check_versiones(docs["README.md"])
    print(f"[3] Versiones de la cadena del README ({n3} scripts): "
          f"{'CLEAN' if not f3 else f'FAIL ({len(f3)})'}")
    f_all += [("3", m) for m in f3]

    # [4]
    f4, n4 = check_copias(T)
    print(f"[4] Copias denormalizadas contra csjn_casos.csv ({n4} columnas): "
          f"{'CLEAN' if not f4 else f'FAIL ({len(f4)})'}")
    f_all += [("4", m) for m in f4]

    # [5]
    f5, a5, n5 = check_declaradas(T, U, decl, docs)
    n_tot = sum(1 for r in decl if r["tipo"] in ("conteo", "porcentaje"))
    print(f"[5] Cifras declaradas ({n_tot} filas; {n5} coinciden): "
          f"{'CLEAN' if not f5 else f'FAIL ({len(f5)})'}")
    f_all += [("5", m) for m in f5]
    a_all += [("5", m) for m in a5]

    # [6]
    sd = check_sin_declarar(docs, decl)
    print("[6] Cifras sin declarar (INFO, no bloquea en v0.1):")
    for doc, (n, ej) in sd.items():
        print(f"    {doc}: {n} ocurrencias sin declarar · ejemplos: {', '.join(ej)}")

    print("\nAVISOS (no bloquean)")
    for sec, m in a_all:
        print(f"  [{sec}] {m}")
    if not a_all:
        print("  (ninguno)")
    print("\nFALLOS (bloquean)")
    for sec, m in f_all:
        print(f"  [{sec}] {m}")
    if not f_all:
        print("  (ninguno)")

    print(f"\ncheck_documentacion v{__version__} · parser v{version_parser} · "
          f"{n_tot} cifras declaradas · {len(tipos)} tipos · sin declarar: "
          f"{sum(v[0] for v in sd.values())}")
    if f_all:
        print(f"[CHECK] FAIL: {len(f_all)} discrepancia(s) nueva(s).")
        return 1
    if a_all:
        print(f"[CHECK] CLEAN con {len(a_all)} aviso(s) de discrepancias conocidas (M78).")
    else:
        print("[CHECK] CLEAN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
