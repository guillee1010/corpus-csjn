#!/usr/bin/env python3
"""Acuerdo entre el corpus y la lectura de los 484 rechazos que no tenían causa (H250, M27).

`lectura_rechazos_484.csv` guarda qué decide cada uno de los 484 fallos que hasta
clasificador_causa 0.5 salían como INADMISIBLE_SIN_CAUSAL_EXPLICITA. Se leyó la parte resolutiva
de todos y el tramo final del razonamiento de los que rechazan un recurso (los 27 dudosos,
enteros; en `duda` quedan los 4 que rechazan en la parte resolutiva y resuelven en los considerandos). La lectura la hizo Claude y el operador fijó el criterio.

Los detectores se escribieron mirando esta misma lectura, así que el acuerdo mide ajuste y NO
generalización. El control independiente es el segundo cuadro: el sentido de la decisión que carga
la Corte en sjconsulta (D29), que no se usó para escribir ninguna regla.

Uso:  python scripts/validacion/acuerdo_rechazos.py
"""
import csv
import sys
from collections import Counter
from pathlib import Path

__version__ = "1.0"
RAIZ = Path(__file__).resolve().parents[2]


def leer(ruta):
    with (RAIZ / ruta).open(encoding="utf-8", newline="") as f:
        return {r["caso_id_canonico"]: r for r in csv.DictReader(f)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    lectura = leer("scripts/validacion/lectura_rechazos_484.csv")
    corpus = leer("output/parser/csjn_casos_recursos.csv")
    sj = leer("output/externos/csjn_casos_sjconsulta.csv")

    igual = sum(corpus[c]["admisibilidad"] == r["admisibilidad_leida"] for c, r in lectura.items())
    print(f"admisibilidad: {igual} de {len(lectura)}")
    rechazos = {c: r for c, r in lectura.items() if r["causa_leida"]}
    igual = sum(corpus[c]["causa_inadmisibilidad"] == r["causa_leida"] for c, r in rechazos.items())
    print(f"causa:         {igual} de {len(rechazos)}")
    for c, r in rechazos.items():
        if corpus[c]["causa_inadmisibilidad"] != r["causa_leida"]:
            print(f"    {c}: leída {r['causa_leida']}, corpus {corpus[c]['causa_inadmisibilidad'] or corpus[c]['admisibilidad']}")

    print("\nsentido cargado por la Corte en sjconsulta, por valor de admisibilidad")
    for valor in ("inadmite", "admite", "sin_marcador"):
        casos = [c for c in corpus if corpus[c]["admisibilidad"] == valor and sj.get(c, {}).get("sentido_sj")]
        print(f"  {valor} ({len(casos)} con dato):", ", ".join(f"{k} {n}" for k, n in Counter(sj[c]["sentido_sj"] for c in casos).most_common(6)))


if __name__ == "__main__":
    main()
