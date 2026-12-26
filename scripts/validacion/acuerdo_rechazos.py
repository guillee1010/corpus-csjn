#!/usr/bin/env python3
"""Acuerdo entre el corpus y la lectura de los 484 rechazos que no tenían causa (H250, M27).

`lectura_rechazos_484.csv` guarda qué decide cada uno de los 484 fallos que hasta
clasificador_causa 0.5 salían como INADMISIBLE_SIN_CAUSAL_EXPLICITA. Se leyó la parte resolutiva
de todos y el tramo final del razonamiento de los que rechazan un recurso (los 27 dudosos,
enteros; en `duda` quedan los 4 que rechazan en la parte resolutiva y resuelven en los considerandos). La lectura la hizo Claude y el operador fijó el criterio.

Los detectores se escribieron mirando esta misma lectura, así que el acuerdo mide ajuste y NO
generalización. El control independiente es el segundo cuadro: el sentido de la decisión que carga
la Corte en sjconsulta (D29), que no se usó para escribir ninguna regla.

El tercer cuadro mide la causa leída en el dictamen contra `lectura_dictamenes_rechazo.csv`.
`remite` son los 152 rechazos que remitían al dictamen, y la regla se escribió con ellos a la vista.
`a_ciegas_1`, `2` y `3` son 86 dictámenes de otros fallos, leídos y anotados antes de ver qué decía
el programa. Después de cada muestra la regla se corrigió, así que lo que imprime este control ya no
es a ciegas. El resultado a ciegas, con la regla de cada momento, fue 24 de 32, 22 de 37 y 10 de 17
en el motivo principal, y 30, 27 y 13 en alguno de los motivos (BITACORA H250-14). Un dictamen puede
sumar motivos, por eso hay dos cuentas.

Uso:  python scripts/validacion/acuerdo_rechazos.py
"""
import csv
import sys
from collections import Counter
from pathlib import Path

__version__ = "1.2"  # H250 (M27): los que contestan la cuestión ya no son inadmite. 1.1: H250 (M27): la causa leída en el dictamen
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from clasificador_causa import causa_del_dictamen  # noqa: E402

csv.field_size_limit(10**9)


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

    lectura = leer("scripts/validacion/lectura_dictamenes_rechazo.csv")
    textos = leer("output/parser/csjn_casos_textos.csv")
    print("\ncausa leída en el dictamen")
    for muestra in ("remite", "a_ciegas_1", "a_ciegas_2", "a_ciegas_3"):
        casos = {c: r for c, r in lectura.items() if r["muestra"] == muestra}
        principal = alguno = 0
        for c, r in casos.items():
            if muestra == "remite":
                programa = corpus[c]["causa_inadmisibilidad"].replace("INADMISIBLE_REMITE_DICTAMEN", "") or "ABRE_EL_RECURSO"
            else:
                programa = causa_del_dictamen(textos[c]["dictamen_text"]) or "ABRE_EL_RECURSO"
            principal += programa == r["causa_leida"]
            alguno += programa in (r["causa_leida"], r["otro_motivo"])
        print(f"  {muestra}: motivo principal {principal} de {len(casos)}, alguno de los motivos {alguno}")


if __name__ == "__main__":
    main()
