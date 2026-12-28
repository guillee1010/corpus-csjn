#!/usr/bin/env python3
"""κ de `inconstitucionalidad` contra el campo `inconstitucional` de sjconsulta (H258, M87).

Compara si en el fallo queda declarada inconstitucional una norma (`declara` o `confirma`) con la marca que carga la
Secretaría de Jurisprudencia. Da dos filas: `con_lecturas`, lo que se publica, y `solo_regla`, lo que daba la regla antes
de aplicar la tabla de lecturas. La segunda es la que dice cuánto se puede esperar en un tomo que nadie leyó.

La marca se usó además para encontrar fallos que había que leer, así que `con_lecturas` no es una medida
independiente. Cada diferencia se resolvió leyendo el tomo, a favor de una u otra fuente.

Desde la v0.4 (H269) lee la tabla publicada (output/externos/csjn_sjconsulta_fallos.csv, por medio de
sjconsulta_publicada.por_caso), así se repite desde un clon; --sj sigue leyendo el `casos_sjconsulta.csv` del cache.
Medido en H269: con las dos fuentes da el mismo κ y las mismas cuentas, con un fallo menos en la tabla publicada (5.244
contra 5.245), una página que en el cache tomaba la marca del grupo de sumarios sin análisis. Escribe solo el resultado
agregado, en output/validacion/kappa_inconstitucionalidad.csv o en --salida; la primera línea dice la versión del
parser y la fuente.

Uso:  python scripts/validacion/kappa_inconstitucionalidad.py [--sj CSV] [--boot 2000] [--salida DIR]
"""
import argparse
import csv
import json
from pathlib import Path

import sjconsulta_publicada as sp
from kappa_via_sjconsulta import RAIZ, intervalo, leer
from comunes import kappa   # v0.5: kappa_via_sjconsulta suma scripts/pipeline a sys.path

__version__ = "0.5"  # H269: kappa sale de scripts/pipeline/comunes.py (mejora 9); mismo cálculo // 0.4 H269: lee la tabla publicada por defecto (--sj para el cache); --salida; versión del parser y fuente en la primera línea // 0.3 H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // 0.2: H260: el archivo trae solo los fallos con valor; el universo sale de csjn_casos.csv. 0.1: H258 (M87)
DECLARADA = ("declara", "confirma")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sj", type=Path, help="casos_sjconsulta.csv del cache; sin esta opción se lee la tabla publicada")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--salida", type=Path, default=RAIZ / "output/validacion")
    a = ap.parse_args()
    parser = json.loads((RAIZ / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]
    con_valor = leer("output/parser/csjn_casos_inconstitucionalidad.csv")
    corpus = {c: con_valor[c]["inconstitucionalidad"] if c in con_valor else "" for c in leer("output/parser/csjn_casos.csv")}
    regla = {c: r["valor_regla"] for c, r in leer("_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv").items()}
    sj = {c: r["inconstitucional"] == "True" for c, r in (leer(a.sj) if a.sj else sp.por_caso()).items() if c in corpus}
    filas = []
    for eje, valor in (("con_lecturas", corpus), ("solo_regla", {**corpus, **regla})):
        pares = [(valor[c] in DECLARADA, v) for c, v in sj.items()]
        kk = kappa(pares); po, k = kk.acuerdo, kk.kappa
        lo, hi = intervalo(pares, a.boot)
        filas.append({"eje": eje, "n": len(pares), "acuerdo": f"{po:.4f}", "kappa": f"{k:.4f}", "ic95_inf": f"{lo:.4f}",
                      "ic95_sup": f"{hi:.4f}", "ambos": sum(x and y for x, y in pares),
                      "solo_corpus": sum(x and not y for x, y in pares), "solo_sj": sum(y and not x for x, y in pares)})
        print(filas[-1])
    a.salida.mkdir(parents=True, exist_ok=True)
    with (a.salida / "kappa_inconstitucionalidad.csv").open("w", encoding="utf-8", newline="") as f:
        f.write(f"# kappa_inconstitucionalidad v{__version__} · parser v{parser} · fuente {'casos_sjconsulta.csv del cache' if a.sj else 'tabla publicada'} · boot {a.boot}\n")
        w = csv.DictWriter(f, list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    if a.salida.resolve() == (RAIZ / "output/validacion").resolve():   # v0.3 (H274)
        import kappas_vigentes; kappas_vigentes.anotar("kappa_inconstitucionalidad.csv")


if __name__ == "__main__":
    main()
