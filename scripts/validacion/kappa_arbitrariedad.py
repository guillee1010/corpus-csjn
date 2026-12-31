#!/usr/bin/env python3
"""κ de `arbitrariedad` contra el campo `sentencia_arbitraria` de sjconsulta (H308, M90).

Compara fallo por fallo si la Corte aplicó la doctrina de la arbitrariedad, según derivar_arbitrariedad.py, con la marca
que carga la Secretaría de Jurisprudencia. Entran los fallos con un solo fallo de SJ en su tomo y página. Da cuatro filas:

  regla                   lo que se publica, sobre todos los fallos
  mitad_de_prueba         lo mismo, sobre la mitad de los fallos que no se usó para elegir las fórmulas. Es la que dice
                          cuánto se puede esperar en un tomo nuevo. Se miró más de una vez mientras se ajustaba la regla,
                          así que puede quedar algo alta
  sin_voz                 la regla sin la señal `voz`. La voz del sumario la escribe la misma Secretaría que pone la marca,
                          así que no es independiente de ella
  tipo_cuestion_federal   el campo del parser (`arbitrariedad` o `mixto`), para comparar

La marca se usó para encontrar las fórmulas y para medir. No se usa para llenar ningún valor.

Uso:  python scripts/validacion/kappa_arbitrariedad.py [--boot 2000] [--salida DIR]
"""
import argparse
import csv
import json
import random
from pathlib import Path

import sjconsulta_publicada as sp
from kappa_via_sjconsulta import RAIZ, intervalo, leer
from comunes import kappa

__version__ = "0.1"  # H308 (M90)
SEMILLA = 20261231


def mitad_de_prueba(filas_sj, fallos):
    """Los fallos que quedaron afuera cuando se eligieron las fórmulas. La mitad de ajuste se sorteó con esta semilla
    entre los fallos que son el único registro de sjconsulta en su página, contando los sumarios sin análisis."""
    base = sorted(r["caso_id_canonico"] for r in filas_sj if r["caso_id_canonico"] in fallos and r["fallos_sj_misma_pagina"] == "1")
    random.Random(SEMILLA).shuffle(base)
    return set(fallos) - set(base[:len(base) // 2])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--salida", type=Path, default=RAIZ / "output/validacion")
    a = ap.parse_args()
    parser = json.loads((RAIZ / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]
    fallos = {c: r for c, r in leer("output/parser/csjn_casos.csv").items() if r["tipo_entrada"] == "fallo"}
    arb = leer("output/parser/csjn_casos_arbitrariedad.csv")
    filas_sj = sp.fallos()
    por_pagina = sp.misma_pagina(filas_sj)
    sj = {r["caso_id_canonico"]: r["sentencia_arbitraria"] == "1" for r in filas_sj
          if r["caso_id_canonico"] in fallos and por_pagina[r["caso_id_canonico"]] == 1}
    prueba = mitad_de_prueba(filas_sj, fallos)
    regla = {c: arb[c]["arbitrariedad"] == "1" for c in fallos}
    sin_voz = {c: bool(set(arb[c]["arb_senal"].split("|")) - {"voz", ""}) for c in fallos}
    campo = {c: r["tipo_cuestion_federal"] in ("arbitrariedad", "mixto") for c, r in fallos.items()}
    filas = []
    for eje, valor, universo in (("regla", regla, sj), ("mitad_de_prueba", regla, [c for c in sj if c in prueba]),
                                 ("sin_voz", sin_voz, sj), ("tipo_cuestion_federal", campo, sj)):
        pares = [(valor[c], sj[c]) for c in universo]
        k = kappa(pares)
        lo, hi = intervalo(pares, a.boot)
        ambos, solo_corpus = sum(x and y for x, y in pares), sum(x and not y for x, y in pares)
        solo_sj = sum(y and not x for x, y in pares)
        filas.append({"eje": eje, "n": k.n, "acuerdo": f"{k.acuerdo:.4f}", "kappa": f"{k.kappa:.4f}", "ic95_inf": f"{lo:.4f}",
                      "ic95_sup": f"{hi:.4f}", "ambos": ambos, "solo_corpus": solo_corpus, "solo_sj": solo_sj,
                      "precision": f"{ambos / (ambos + solo_corpus):.4f}", "exhaustividad": f"{ambos / (ambos + solo_sj):.4f}"})
        print(filas[-1])
    a.salida.mkdir(parents=True, exist_ok=True)
    with (a.salida / "kappa_arbitrariedad.csv").open("w", encoding="utf-8", newline="") as f:
        f.write(f"# kappa_arbitrariedad v{__version__} · parser v{parser} · fuente tabla publicada · boot {a.boot}\n")
        w = csv.DictWriter(f, list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    if a.salida.resolve() == (RAIZ / "output/validacion").resolve():
        import kappas_vigentes; kappas_vigentes.anotar("kappa_arbitrariedad.csv")


if __name__ == "__main__":
    main()
