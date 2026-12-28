#!/usr/bin/env python3
"""κ de `inconstitucionalidad` contra el campo `inconstitucional` de sjconsulta (H258, M87).

Compara si en el fallo queda declarada inconstitucional una norma (`declara` o `confirma`) con la marca que carga la
Secretaría de Jurisprudencia. Da dos filas: `con_lecturas`, lo que se publica, y `solo_regla`, lo que daba la regla antes
de aplicar la tabla de lecturas. La segunda es la que dice cuánto se puede esperar en un tomo que nadie leyó.

La marca se usó además para encontrar fallos que había que leer, así que `con_lecturas` no es una medida
independiente. Cada diferencia se resolvió leyendo el tomo, a favor de una u otra fuente.

Lee `casos_sjconsulta.csv` del cache local, que no se versiona. Escribe solo el resultado agregado, en
output/validacion/kappa_inconstitucionalidad.csv.

Uso:  python scripts/validacion/kappa_inconstitucionalidad.py [--sj CSV] [--boot 2000]
"""
import argparse
import csv
from pathlib import Path

from kappa_via_sjconsulta import RAIZ, intervalo, kappa, leer

__version__ = "0.3"  # H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // H260: el archivo trae solo los fallos con valor; el universo sale de csjn_casos.csv. 0.1: H258 (M87)
DECLARADA = ("declara", "confirma")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sj", type=Path, default=Path("scripts/diagnostico/sjconsulta/casos_sjconsulta.csv"))
    ap.add_argument("--boot", type=int, default=2000)
    a = ap.parse_args()
    con_valor = leer("output/parser/csjn_casos_inconstitucionalidad.csv")
    corpus = {c: con_valor[c]["inconstitucionalidad"] if c in con_valor else "" for c in leer("output/parser/csjn_casos.csv")}
    regla = {c: r["valor_regla"] for c, r in leer("_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv").items()}
    sj = {c: r["inconstitucional"] == "True" for c, r in leer(a.sj).items() if c in corpus}
    filas = []
    for eje, valor in (("con_lecturas", corpus), ("solo_regla", {**corpus, **regla})):
        pares = [(valor[c] in DECLARADA, v) for c, v in sj.items()]
        po, k = kappa(pares)
        lo, hi = intervalo(pares, a.boot)
        filas.append({"eje": eje, "n": len(pares), "acuerdo": f"{po:.4f}", "kappa": f"{k:.4f}", "ic95_inf": f"{lo:.4f}",
                      "ic95_sup": f"{hi:.4f}", "ambos": sum(x and y for x, y in pares),
                      "solo_corpus": sum(x and not y for x, y in pares), "solo_sj": sum(y and not x for x, y in pares)})
        print(filas[-1])
    with (RAIZ / "output/validacion/kappa_inconstitucionalidad.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    import kappas_vigentes; kappas_vigentes.anotar("kappa_inconstitucionalidad.csv")


if __name__ == "__main__":
    main()
