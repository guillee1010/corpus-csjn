"""sjconsulta_publicada.py — lectura de la tabla publicada de sjconsulta para los κ (H269, mejora 10 de la auditoría del 27/12)

Los κ contra sjconsulta leían el cache de la descarga v03, que está solo en el disco del operador. Este módulo les da
lo mismo desde output/externos/csjn_sjconsulta_fallos.csv, la tabla versionada y sin datos de funcionarios (H262), así
cualquiera puede repetirlos desde un clon.

Equivalencias con el cache (medidas en H269 con el parser vigente en cada publicación):
  - Un fallo de SJ es una fila con tipo_registro "fallo". Las filas "sumarios_sin_analisis" no tienen análisis ni
    bloques de voto; en el cache esos sumarios no tienen id_fallo y quedaban todos en un solo grupo.
  - Página con más de un fallo de SJ: se cuentan las filas "fallo" con el mismo caso_id_canonico, como
    cruce_sjconsulta.colisiones_pagina y unir_sjconsulta.py. La columna fallos_sj_misma_pagina de la tabla cuenta
    también los sumarios sin análisis y da más páginas (41 filas contra 21 páginas en el κ de posiciones); no se usa.
  - El primer fallo de SJ de cada página hace las veces de la fila de casos_sjconsulta.csv.

No hace pedidos al sitio y no escribe nada.
"""
__version__ = "0.1"  # H269

import csv
import json
from collections import Counter
from pathlib import Path

csv.field_size_limit(2**31 - 1)
RAIZ = Path(__file__).resolve().parents[2]
TABLA = RAIZ / "output" / "externos" / "csjn_sjconsulta_fallos.csv"


def fallos(ruta=TABLA):
    """Filas de fallos de SJ (tipo_registro "fallo"), en el orden de la tabla."""
    with Path(ruta).open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r["tipo_registro"] == "fallo"]


def misma_pagina(filas):
    """Counter caso_id_canonico -> cantidad de fallos de SJ con ese tomo y página."""
    return Counter(r["caso_id_canonico"] for r in filas if r["caso_id_canonico"])


def votos(fila):
    """Bloques de voto de SJ (lista de {"tipo", "ministros", ...}), o lista vacía."""
    return json.loads(fila["votos_json"]) if fila["votos_json"] else []


def por_caso(ruta=TABLA):
    """{caso_id_canonico: fila con las columnas de casos_sjconsulta.csv que usan los κ}: fallos_sj_misma_pagina,
    sentido, tipo_recurso e inconstitucional ("True" o "False", como en el cache)."""
    filas = fallos(ruta)
    col, out = misma_pagina(filas), {}
    for r in filas:
        k = r["caso_id_canonico"]
        if not k or k in out:
            continue
        out[k] = {"caso_id_canonico": k, "fallos_sj_misma_pagina": str(col[k]), "sentido": r["sentido"],
                  "tipo_recurso": r["tipo_recurso"], "inconstitucional": str(r["inconstitucional"] == "1")}
    return out
