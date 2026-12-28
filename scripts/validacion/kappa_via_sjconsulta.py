#!/usr/bin/env python3
"""κ de la vía, la queja y la competencia originaria contra lo que carga sjconsulta (H250, M23; H251, M82).

Lee solo archivos versionados, así que se puede repetir sobre un clon:
    output/parser/csjn_casos_recursos.csv             via_recurso, es_queja
    output/parser/csjn_casos.csv                      is_originaria
    output/externos/csjn_casos_sjconsulta.csv         recurso_tipo_sj, competencia_sj (D29)
Escribe output/validacion/kappa_via_sjconsulta.csv.

`recurso_tipo_sj` describe el EXPEDIENTE; el corpus describe la DECISIÓN. Una reposición dentro
de una queja es queja para sjconsulta y no para el corpus, así que el κ de es_queja es un piso.
Competencia y originaria no son un recurso: su vía esperada es vacía. Los tipos que no están en
VIA (CIRCULACION DEL EXPEDIENTE, PRESENTACIONES VARIAS y otros) quedan fuera y se informan.

Un fallo es originario para sjconsulta si lo dice la competencia (originaria o dirimente) o el tipo de
recurso. Queda fuera si no trae ninguno de los dos, o si solo trae CIRCULACION DEL EXPEDIENTE o ACLARATORIA.

Uso:  python scripts/validacion/kappa_via_sjconsulta.py [--boot 2000]
"""
import argparse
import csv
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from comunes import kappa  # noqa: E402  (v0.5: el κ de scripts/pipeline/comunes.py)

__version__ = "0.5"  # H269: kappa sale de scripts/pipeline/comunes.py (mejora 9); mismo cálculo // 0.4 H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // H251 (M82): eje is_originaria. 0.2: H250: eje via_sin_supuestas, que deja afuera las vías supuestas por ser queja (via_fuente)

csv.field_size_limit(10**9)
RAIZ = Path(__file__).resolve().parents[2]
VIA = {
    "RECURSO EXTRAORDINARIO": "recurso_extraordinario",
    "QUEJA RECURSO EXTRAORDINARIO DENEGADO": "recurso_extraordinario",
    "RECURSO ORDINARIO": "recurso_ordinario",
    "QUEJA RECURSO ORDINARIO DENEGADO": "recurso_ordinario",
    "RECURSO DE SALTO DE INSTANCIA": "salto_de_instancia",
    "COMPETENCIA": "", "DECLINACIÓN DE COMPETENCIA": "", "ORIGINARIO": "",
}
# RECURSO DE HECHO es queja, pero no dice de qué recurso: entra en es_queja y no en via_recurso.
QUEJA = {"QUEJA RECURSO EXTRAORDINARIO DENEGADO", "QUEJA RECURSO ORDINARIO DENEGADO", "RECURSO DE HECHO"}


def leer(ruta):
    with (RAIZ / ruta).open(encoding="utf-8", newline="") as f:
        return {r["caso_id_canonico"]: r for r in csv.DictReader(f)}


def originaria_sj(fila):
    competencia, tipo = fila["competencia_sj"].upper(), fila["recurso_tipo_sj"].upper()
    if "ORIGINARI" in competencia or "DIRIMENTE" in competencia or tipo == "ORIGINARIO":
        return True
    if competencia or tipo not in ("", "CIRCULACION DEL EXPEDIENTE", "ACLARATORIA"):
        return False
    return None


def intervalo(pares, boot):
    rnd = random.Random(250)
    ks = sorted(kappa(rnd.choices(pares, k=len(pares))).kappa for _ in range(boot))
    return ks[int(.025 * boot)], ks[int(.975 * boot) - 1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--boot", type=int, default=2000)
    a = ap.parse_args()
    rec, sj = leer("output/parser/csjn_casos_recursos.csv"), leer("output/externos/csjn_casos_sjconsulta.csv")
    tipo = {c: r["recurso_tipo_sj"] for c, r in sj.items() if r["recurso_tipo_sj"]}
    casos = {c: r for c, r in leer("output/parser/csjn_casos.csv").items() if r["tipo_entrada"] == "fallo"}
    orig = {c: originaria_sj(r) for c, r in sj.items() if c in casos}
    ejes = {
        "via_recurso": [(rec[c]["via_recurso"], VIA[t]) for c, t in tipo.items() if t in VIA],
        "via_sin_supuestas": [(rec[c]["via_recurso"], VIA[t]) for c, t in tipo.items()
                              if t in VIA and rec[c]["via_fuente"] != "queja"],
        "es_queja": [(rec[c]["es_queja"] == "1", t in QUEJA) for c, t in tipo.items() if t in VIA or t in QUEJA],
        "is_originaria": [(casos[c]["is_originaria"] == "1", v) for c, v in orig.items() if v is not None],
    }
    filas = []
    for eje, pares in ejes.items():
        kk = kappa(pares); po, k = kk.acuerdo, kk.kappa
        lo, hi = intervalo(pares, a.boot)
        filas.append({"eje": eje, "n": len(pares), "acuerdo": f"{po:.4f}", "kappa": f"{k:.4f}",
                      "ic95_inf": f"{lo:.4f}", "ic95_sup": f"{hi:.4f}"})
        print(filas[-1])
    print("fuera de la tabla:", dict(Counter(t for t in tipo.values() if t not in VIA and t not in QUEJA)))
    with (RAIZ / "output/validacion/kappa_via_sjconsulta.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    import kappas_vigentes; kappas_vigentes.anotar("kappa_via_sjconsulta.csv")


if __name__ == "__main__":
    main()
