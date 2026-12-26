"""datos_sjconsulta_por_fallo.py — lo que la Secretaría de Jurisprudencia cargó de cada fallo del corpus (D29, H249)

Lee fallos_sjconsulta.csv (tabla local, la arma tabla_fallos_sjconsulta.py) y output/parser/csjn_casos.csv, los dos
de solo lectura. Escribe output/externos/csjn_casos_sjconsulta.csv, una fila por fallo del corpus:

  secretaria_sj    secretaría que figura en la ficha. Vacía si el sitio dice MIGRACION (fallos cargados en bloque
                   en junio de 2012, casi todos anteriores a octubre de 2010) o si no hay ficha.
  competencia_sj, recurso_tipo_sj, sentido_sj, remision_sj    tal como las codifica la Secretaría.

Vacío quiere decir que sjconsulta no trae el dato, no que la respuesta sea no. Nada se completa por deducción.
Está fuera de output/parser y del sello: no sale del texto de los tomos y la cadena no lo puede regenerar.
No lleva nombres de personas, carátulas ni texto de sumarios.

Par: misma página de Fallos (caso_id_canonico). Si en la página hay más de un fallo de SJ se elige por carátula y,
si la carátula no decide, la fila queda vacía. Imprime esos casos y los pares cuya fecha no coincide.

Uso, desde la raíz del repo:
  python scripts/analisis/datos_sjconsulta_por_fallo.py [--tabla CSV] [--casos CSV] [--out CSV]
"""
__version__ = "0.1"  # H249
import argparse, csv, re, sys, unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
CAMPOS = [("secretaria_sj", "secretaria"), ("competencia_sj", "competencia"), ("recurso_tipo_sj", "recurso_tipo"),
          ("sentido_sj", "sentido"), ("remision_sj", "remision")]
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
SIMILITUD_MIN, VENTAJA_MIN = 0.60, 0.15  # carátula elegida: parecido mínimo y distancia con la segunda


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z]+", " ", s).strip()


def parecido(caso, sj):
    return max(SequenceMatcher(None, norm(caso[a])[:60], norm(sj[b])[:60]).ratio()
               for a in ("case_name_indice", "case_name_cuerpo") for b in ("autos", "caratula_web"))


def elegir(caso, candidatos):
    if len(candidatos) < 2:
        return candidatos[0] if candidatos else None
    orden = sorted(((parecido(caso, c), i) for i, c in enumerate(candidatos)), reverse=True)
    if orden[0][0] >= SIMILITUD_MIN and orden[0][0] - orden[1][0] >= VENTAJA_MIN:
        return candidatos[orden[0][1]]
    return None


def fecha_corpus(s):
    """'7 de febrero de 2006' -> '07/02/2006'; '' si no se lee."""
    m = re.match(r"\s*(\d+)\D*?\s*de\s+(\w+)\s+(?:de|del)\s+(\d{4})", s.lower().replace("setiembre", "septiembre"))
    return f"{int(m[1]):02d}/{MESES.index(m[2]) + 1:02d}/{m[3]}" if m and m[2] in MESES else ""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tabla", default=RAIZ / "scripts/diagnostico/sjconsulta_v04/fallos_sjconsulta.csv")
    ap.add_argument("--casos", default=RAIZ / "output/parser/csjn_casos.csv")
    ap.add_argument("--out", default=RAIZ / "output/externos/csjn_casos_sjconsulta.csv")
    a = ap.parse_args()

    por_pagina = defaultdict(list)
    for r in leer(a.tabla):
        if r["tipo_registro"] == "fallo":
            por_pagina[r["caso_id_canonico"]].append(r)

    filas, sin_decidir, otra_fecha = [], [], []
    for caso in leer(a.casos):
        if caso["tipo_entrada"] != "fallo":
            continue
        cid = caso["caso_id_canonico"]
        sj = elegir(caso, por_pagina.get(cid, []))
        fila = {"caso_id_canonico": cid}
        for col, origen in CAMPOS:
            fila[col] = " ".join(sj[origen].split()) if sj else ""
        if fila["secretaria_sj"] == "MIGRACION":
            fila["secretaria_sj"] = ""
        filas.append(fila)
        if sj is None and cid in por_pagina:
            sin_decidir.append(cid)
        elif sj and fecha_corpus(caso["date"]) not in ("", sj["fecha"][:10]):
            otra_fecha.append((cid, caso["date"], sj["fecha"][:10]))

    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["caso_id_canonico"] + [c for c, _ in CAMPOS], lineterminator="\n")
        w.writeheader()
        w.writerows(filas)

    print(f"{len(filas)} fallos en {a.out}")
    for col, _ in CAMPOS:
        print(f"  {col}: {sum(bool(f[col]) for f in filas)} con dato")
    print(f"Página compartida sin decidir ({len(sin_decidir)}): {', '.join(sin_decidir)}")
    print(f"Fecha distinta ({len(otra_fecha)}):")
    for x in otra_fecha:
        print("  {}: corpus {} · sjconsulta {}".format(*x))
    print("Secretarías:", Counter(f["secretaria_sj"] for f in filas if f["secretaria_sj"]).most_common())


if __name__ == "__main__":
    main()
