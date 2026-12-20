#!/usr/bin/env python3
"""validar_full_bench_sjconsulta.py — `is_full_bench` y `titulares_ausentes` (parser v46.0) contra sjconsulta.

Pedido del operador (H243, antes del merge de la PR 26): confrontar el resultado de B156 con lo que la
Secretaría de Jurisprudencia codifica en su base, que vive solo en el disco del operador.

Qué lee (solo lectura, nada de datos de personas):
  - `fallos_sjconsulta.csv` de la carpeta local del cache (la tabla por fallo de `tabla_fallos_sjconsulta.py`,
    H241; sin datos de personas ni texto de sumarios). No abre el JSON crudo ni ningún CSV de funcionarios.
  - `output/parser/csjn_casos.csv` (por defecto, el publicado). Si no trae la columna `titulares_ausentes`
    (v45.0), los dos valores de v46.0 se calculan en memoria con `asignar_full_bench` del propio parser.py,
    fuente única: el resultado es el mismo que saldrá en `csjn_casos.csv` después del regolden.

Qué compara, sobre los fallos del corpus con par en SJ y una sola sentencia de SJ en esa página:
  [1] Por ministro (`votos_ministro_json`, una letra por juez). Hipótesis M66: A = el juez que no firma.
      Ausentes de SJ = los ministros con letra A. Se cruza con `titulares_ausentes`.
  [2] Por bloques (`votos_json`). Ausentes de SJ = los ministros de un bloque de abstención.
  [3] Integración: ministros que SJ nombra en un fallo y que, según los períodos de M47, no estaban en
      funciones en la fecha del fallo (prueba de los períodos).
  [4] Recusaciones y excusaciones de SJ (`recus_excus`), con lo que dice el corpus.
Imprime cantidades y hasta 40 casos discrepantes por bloque, y guarda lo mismo en
`validar_full_bench_sjconsulta.txt` en la carpeta del cache.

Uso, desde la raíz del repo, con la rama de la PR (parser v46.0):
  python scripts/validacion/validar_full_bench_sjconsulta.py
  python scripts/validacion/validar_full_bench_sjconsulta.py --cache RUTA --casos RUTA
"""
__version__ = "0.2"  # H243: en [4], is_full_bench 0 se mostraba como "(vacío)"; ahora muestra 0 // 0.1 H243: primera versión (B156, M47, M66)

import argparse, csv, io, json, re, sys, unicodedata
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
import parser as P  # noqa: E402  (fuente única: períodos, fechas y asignar_full_bench)

CACHE = RAIZ / "scripts" / "diagnostico" / "sjconsulta_v04"
TABLA = "fallos_sjconsulta.csv"
INFORME = "validar_full_bench_sjconsulta.txt"
MAX_CASOS = 40
RE_GUION = re.compile(r"[-\u2010-\u2015\u2212]")


def norm(n):
    """Mismo criterio que norm_juez de cruce_sjconsulta.py: mayúsculas ASCII, guiones como espacio."""
    n = unicodedata.normalize("NFKD", RE_GUION.sub(" ", n or "")).encode("ascii", "ignore").decode().upper()
    return re.sub(r"\s+", " ", n).strip()


def canon_de(nombre_sj, titulares):
    """Nombre canónico del corpus para un ministro de SJ, o None. Igual nombre normalizado, o igual apellido."""
    n = norm(nombre_sj)
    for t in titulares:
        if norm(t) == n:
            return t
    for t in titulares:
        nt = norm(t)
        if (n.endswith(" " + nt) or nt.endswith(" " + n) or nt.startswith(n + " ")
                or n.startswith(nt + " ") or n.split(" ")[-1] == nt.split(" ")[-1]):
            return t
    return None


def cargar_casos(ruta):
    with open(ruta, encoding="utf-8", newline="") as fh:
        casos = list(csv.DictReader(fh))
    origen = "columna publicada"
    if casos and "titulares_ausentes" not in casos[0]:
        buf = io.StringIO()
        with redirect_stdout(buf):
            P.asignar_full_bench(casos, [])
        origen = f"calculado en memoria con parser.py {P.__version__} (asignar_full_bench)"
    return {c["caso_id_canonico"]: c for c in casos}, origen


def lista(s):
    return [x for x in (s or "").split(" | ") if x]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", default=str(CACHE))
    ap.add_argument("--casos", default=str(RAIZ / "output" / "parser" / "csjn_casos.csv"))
    a = ap.parse_args()
    tabla = Path(a.cache) / TABLA
    if not tabla.exists():
        sys.exit(f"[FATAL] no está {tabla}. Correr antes scripts/analisis/tabla_fallos_sjconsulta.py (H241).")
    casos, origen = cargar_casos(a.casos)
    titulares = list(P.PERIODOS_TITULARES)
    with open(tabla, encoding="utf-8", newline="") as fh:
        sj = [r for r in csv.DictReader(fh)]

    out = io.StringIO()
    def p(*x): print(*x, file=out)
    p(f"validar_full_bench_sjconsulta v{__version__} · parser {P.__version__} · casos: {origen}")
    p(f"tabla SJ: {tabla.name}, {len(sj)} filas")

    pares, sin_par, multi = {}, 0, 0
    for r in sj:
        cid = r.get("caso_id_canonico") or ""
        if not cid or cid not in casos:
            sin_par += 1; continue
        if (r.get("fallos_sj_misma_pagina") or "1") not in ("", "1"):
            multi += 1; continue
        pares.setdefault(cid, []).append(r)
    fallos = {cid: rs for cid, rs in pares.items() if casos[cid]["tipo_entrada"] == "fallo"}
    p(f"filas SJ sin caso del corpus: {sin_par} · en páginas con más de una sentencia de SJ (afuera): {multi}")
    p(f"fallos del corpus con par en SJ: {len(fallos)}")
    no_mapeados = Counter()

    def ausentes_sj(rs, fuente):
        """(conjunto de ausentes de SJ, conjunto de presentes de SJ) o None si la fila no trae esa fuente."""
        aus, pres, hay = set(), set(), False
        for r in rs:
            if fuente == "ministro":
                vs = json.loads(r["votos_ministro_json"]) if r.get("votos_ministro_json") else []
                for v in vs:
                    hay = True
                    c = canon_de(v.get("ministro"), titulares)
                    if not c:
                        no_mapeados[v.get("ministro")] += 1; continue
                    (aus if (v.get("tipo") or "").strip().upper() == "A" else pres).add(c)
            else:
                bs = json.loads(r["votos_json"]) if r.get("votos_json") else []
                for b in bs:
                    hay = True
                    t = norm(b.get("tipo") or "")
                    for m in b.get("ministros") or []:
                        c = canon_de(m, titulares)
                        if not c:
                            no_mapeados[m] += 1; continue
                        (aus if "ABSTENCION" in t else pres).add(c)
        return (aus, pres) if hay else None

    for fuente, rotulo in (("ministro", "[1] Por ministro (letra A = no firma, hipótesis M66)"),
                           ("bloques", "[2] Por bloques (bloque de abstención)")):
        p(f"\n{rotulo}")
        cuenta, ejemplos, por_juez = Counter(), [], Counter()
        letras = Counter()
        for cid, rs in sorted(fallos.items()):
            if fuente == "ministro":
                for r in rs:
                    for v in (json.loads(r["votos_ministro_json"]) if r.get("votos_ministro_json") else []):
                        letras[(v.get("tipo") or "").strip().upper()] += 1
            x = ausentes_sj(rs, fuente)
            if x is None:
                continue
            aus_sj, pres_sj = x
            c = casos[cid]
            fb = c["is_full_bench"]
            if fb == "":
                cuenta["corpus vacío (no se compara)"] += 1; continue
            aus_c = set(lista(c["titulares_ausentes"]))
            # solo jueces que SJ nombra (presente o ausente): SJ no lista a quien no estaba en la Corte
            nombrados = aus_sj | pres_sj
            ac, asj = aus_c & nombrados, aus_sj
            if ac == asj:
                cuenta["igual"] += 1
            else:
                cuenta["distinto"] += 1
                for j in ac - asj: por_juez[("solo el corpus lo da ausente", j)] += 1
                for j in asj - ac: por_juez[("solo SJ lo da ausente", j)] += 1
                if len(ejemplos) < MAX_CASOS:
                    ejemplos.append(f"  {cid} {c['date'] or '(sin fecha)'} · corpus is_full_bench={fb} "
                                    f"ausentes=[{', '.join(sorted(ac))}] · SJ ausentes=[{', '.join(sorted(asj))}]")
            fb_sj = int(not asj)
            cuenta[f"is_full_bench corpus={fb} · SJ sin ausentes={fb_sj}"] += 1
            sin_nombrar = aus_c - nombrados
            if sin_nombrar:
                cuenta["corpus da ausente a un juez que SJ no nombra"] += 1
        if fuente == "ministro":
            p("  letras de SJ: " + ", ".join(f"{k or '(vacía)'} {v}" for k, v in letras.most_common()))
        for k, v in sorted(cuenta.items()):
            p(f"  {k}: {v}")
        for (lado, j), v in sorted(por_juez.items()):
            p(f"  {lado}: {j} {v}")
        if ejemplos:
            p("  casos distintos (hasta %d):" % MAX_CASOS)
            for e in ejemplos: p(e)

    p("\n[3] Integración: ministros que SJ nombra fuera de su período según M47")
    fuera = []
    for cid, rs in sorted(fallos.items()):
        f = P._fecha_de_caso(casos[cid]["date"])
        if not f:
            continue
        nombrados = set()
        for r in rs:
            for v in (json.loads(r["votos_ministro_json"]) if r.get("votos_ministro_json") else []):
                c = canon_de(v.get("ministro"), titulares)
                if c: nombrados.add(c)
            for b in (json.loads(r["votos_json"]) if r.get("votos_json") else []):
                for m in b.get("ministros") or []:
                    c = canon_de(m, titulares)
                    if c: nombrados.add(c)
        for j in sorted(nombrados):
            d, h = P.PERIODOS_TITULARES[j]
            if (d and f < d) or (h and f > h):
                fuera.append(f"  {cid} {f} · {j} (período {d or '…'} a {h or '…'})")
    p(f"  casos: {len(fuera)}")
    for e in fuera[:MAX_CASOS]: p(e)

    p("\n[4] Recusaciones y excusaciones de SJ")
    n = 0
    for cid, rs in sorted(fallos.items()):
        rx = " | ".join(r["recus_excus"] for r in rs if r.get("recus_excus"))
        if rx:
            n += 1
            c = casos[cid]
            fb = c["is_full_bench"]
            p(f"  {cid} · SJ: {rx} · corpus is_full_bench={'(vacío)' if fb == '' else fb} "
              f"ausentes=[{c['titulares_ausentes']}]")
    p(f"  fallos: {n}")

    if no_mapeados:
        p("\nNombres de SJ sin juez de la tabla: " + ", ".join(f"{k} {v}" for k, v in no_mapeados.most_common(15)))

    texto = out.getvalue()
    print(texto)
    (Path(a.cache) / INFORME).write_text(texto, encoding="utf-8", newline="\n")
    print(f"Informe guardado en {Path(a.cache) / INFORME}")


if __name__ == "__main__":
    main()
