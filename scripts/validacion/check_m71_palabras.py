"""check_m71_palabras.py — candado M71: control de palabras de los votos (H244-21)

Sobre los canónicos publicados, solo lectura:
  (1) en cada fallo, word_count = wc_mayoria + wc_votos;
  (2) en cada fallo con votos separados (wc_votos > 0), la suma de wc_voto tomando una fila por
      (fallo, voto_firmantes) de csjn_casos_votos.csv da wc_votos. Un voto duplicado hace que la
      suma dé de más; un voto sin atribuir, que dé de menos.

Escribe los fallos que no cierran (2) en --out. Con --baseline, el candado pasa si (1) se cumple en
todos, ningún fallo suma de más y los que dan de menos son un subconjunto de la línea de base
(clave caso_id_canonico). Las bajas se informan y no frenan.

Uso:
  python scripts/validacion/check_m71_palabras.py --out <csv>
  python scripts/validacion/check_m71_palabras.py --baseline output/validacion/m71_baseline.csv --out <csv>
"""
__version__ = "0.1"  # H244-21: primera versión, pedido del operador; línea de base 14 fallos (los de M71 en H229-H230)
import argparse, csv, sys
from collections import defaultdict
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
CASOS = RAIZ / "output" / "parser" / "csjn_casos.csv"
VOTOS = RAIZ / "output" / "parser" / "csjn_casos_votos.csv"


def medir(casos=CASOS, votos=VOTOS):
    """(fallos con votos separados, fallos donde word_count no cierra, filas de los que no cierran por votos)."""
    C = {r["caso_id_canonico"]: r for r in csv.DictReader(Path(casos).open(encoding="utf-8", newline=""))
         if r.get("tipo_entrada") == "fallo"}
    n = lambda x: int(x or 0)
    suma = defaultdict(dict)
    for v in csv.DictReader(Path(votos).open(encoding="utf-8", newline="")):
        if v["caso_id_canonico"] in C and v["voto_firmantes"]:
            suma[v["caso_id_canonico"]][v["voto_firmantes"]] = n(v["wc_voto"])
    no_wc = sorted(c for c, r in C.items() if n(r["word_count"]) != n(r["wc_mayoria"]) + n(r["wc_votos"]))
    con, filas = 0, []
    for c, r in C.items():
        esperado = n(r["wc_votos"]); s = sum(suma[c].values())
        if esperado > 0:
            con += 1
        if s != esperado:
            filas.append({"caso_id_canonico": c, "wc_votos": esperado, "suma_wc_voto": s,
                          "diferencia": s - esperado, "votos": len(suma[c])})
    return con, no_wc, sorted(filas, key=lambda f: f["caso_id_canonico"])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--baseline")
    a = ap.parse_args(argv)
    con, no_wc, filas = medir()
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["caso_id_canonico", "wc_votos", "suma_wc_voto", "diferencia", "votos"],
                           lineterminator="\n")
        w.writeheader(); w.writerows(filas)
    de_mas = [f for f in filas if f["diferencia"] > 0]
    print(f"check_m71_palabras v{__version__} · fallos con votos separados {con} · cierran {con - len(filas)}"
          f" · no cierran {len(filas)} (de más {len(de_mas)}) · word_count sin cerrar {len(no_wc)}")
    if not a.baseline:
        return 0
    base = {r["caso_id_canonico"] for r in csv.DictReader(Path(a.baseline).open(encoding="utf-8", newline=""))}
    actual = {f["caso_id_canonico"] for f in filas}
    altas, bajas = sorted(actual - base), sorted(base - actual)
    print(f"[candado M71] baseline {len(base)} · actual {len(actual)} · altas {len(altas)} · bajas {len(bajas)}")
    if bajas: print("  bajas:", " ".join(bajas))
    falla = []
    if altas: falla.append("altas: " + " ".join(altas))
    if de_mas: falla.append("suman de más: " + " ".join(f["caso_id_canonico"] for f in de_mas))
    if no_wc: falla.append("word_count distinto de wc_mayoria + wc_votos: " + " ".join(no_wc[:20]))
    if falla:
        print("[candado M71] FAIL · " + " · ".join(falla)); return 1
    print("[candado M71] PASS"); return 0


if __name__ == "__main__":
    sys.exit(main())
