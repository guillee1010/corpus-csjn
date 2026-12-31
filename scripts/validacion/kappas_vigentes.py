"""kappas_vigentes.py — cada κ contra sjconsulta corresponde a los datos publicados (H274, M66)

Un κ se calcula una vez y queda en output/validacion/. Si después cambian los datos, el número publicado mide otra
cosa sin que nada avise. Pasó con el de posiciones, que siguió siendo el del parser v47.14 hasta la v56.0.

Cada script de κ, al escribir su resultado, anota en output/validacion/kappa_huellas.csv la huella sha256 de las
columnas del corpus que usó y la versión del parser. Corrido solo, este script recalcula las huellas y falla si
alguna es distinta. Compara los datos y no la versión, así que un cambio del parser que no toca esas columnas no
obliga a recalcular nada. No recalcula ningún κ y no mira los datos de sjconsulta que no están en el repo. Desde la v0.2 (H269) la huella de
los κ que leen la tabla publicada de sjconsulta incluye las columnas de esa tabla que usan.

Fuera de este control queda el κ contra la codificación manual (kappa_resultados_parte.csv).

Uso, desde la raíz del repo:  python scripts/validacion/kappas_vigentes.py
Sale con 0 si todos corresponden y con 1 si alguno hay que recalcularlo.
"""
__version__ = "0.3"  # H308 (M90): kappa_arbitrariedad.csv // 0.2 H269: los κ que leen la tabla publicada de sjconsulta (kappa_sjconsulta, kappa_sjconsulta_posiciones, kappa_disposicion_via_sj, kappa_inconstitucionalidad) suman a su huella las columnas de esa tabla que usan, y los comandos para recalcularlos ya no piden el cache // 0.1 H274
import csv, hashlib, json, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
HUELLAS = RAIZ / "output" / "validacion" / "kappa_huellas.csv"
CASOS, RECURSOS = "output/parser/csjn_casos.csv", "output/parser/csjn_casos_recursos.csv"
SJ = "output/externos/csjn_sjconsulta_fallos.csv"   # v0.2: la tabla publicada que leen desde H269
_POSICIONES = [(CASOS, ["tipo_entrada", "date", "posiciones"]),
               ("_meta/jueces/correcciones_posiciones.csv", ["juez", "posicion_firma", "posicion_tomo"]),
               (SJ, ["tipo_registro", "fecha", "votos_json"])]
# resultado: (qué columnas del corpus usa, cómo se recalcula)
KAPPAS = {
    "kappa_sjconsulta.csv": (_POSICIONES, "kappa_sjconsulta.py"),
    "kappa_sjconsulta_posiciones.csv": (_POSICIONES, "kappa_sjconsulta_posiciones.py"),
    "kappa_disposicion_via_sj.csv": ([(CASOS, ["tipo_entrada"]), (RECURSOS, ["disposicion", "via_recurso", "es_queja"]),
                                      (SJ, ["tipo_registro", "sentido", "tipo_recurso"])],
                                     "kappa_disposicion_via_sj.py"),
    "kappa_inconstitucionalidad.csv": ([(CASOS, []),
                                        ("output/parser/csjn_casos_inconstitucionalidad.csv", ["inconstitucionalidad"]),
                                        ("_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv", ["valor_regla"]),
                                        (SJ, ["tipo_registro", "inconstitucional"])],
                                       "kappa_inconstitucionalidad.py"),
    "kappa_arbitrariedad.csv": ([(CASOS, ["tipo_entrada", "tipo_cuestion_federal"]),
                                 ("output/parser/csjn_casos_arbitrariedad.csv", ["arbitrariedad", "arb_senal"]),
                                 (SJ, ["tipo_registro", "sentencia_arbitraria"])],
                                "kappa_arbitrariedad.py"),
    "kappa_via_sjconsulta.csv": ([(CASOS, ["tipo_entrada", "is_originaria"]), (RECURSOS, ["via_recurso", "es_queja", "via_fuente"]),
                                  ("output/externos/csjn_casos_sjconsulta.csv", ["competencia_sj", "recurso_tipo_sj"])],
                                 "kappa_via_sjconsulta.py"),
}


def huella(columnas, raiz=RAIZ):
    """sha256 de esas columnas, con la clave del caso, sin depender del orden de las filas."""
    h = hashlib.sha256()
    for archivo, cols in columnas:
        with (raiz / archivo).open(encoding="utf-8", newline="") as f:
            filas = sorted([r["caso_id_canonico"], *(r[c] for c in cols)] for r in csv.DictReader(f))
        h.update(json.dumps([archivo, cols, filas], ensure_ascii=False).encode("utf-8"))
    return h.hexdigest()


def leer(ruta=HUELLAS):
    if not ruta.exists(): return {}
    with ruta.open(encoding="utf-8", newline="") as f:
        return {r["archivo"]: r for r in csv.DictReader(f)}


def anotar(archivo, raiz=RAIZ, ruta=HUELLAS):
    """La llama cada script de κ apenas escribe su resultado."""
    parser = json.loads((raiz / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]
    filas = leer(ruta)
    filas[archivo] = {"archivo": archivo, "parser": parser, "huella": huella(KAPPAS[archivo][0], raiz)}
    with ruta.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["archivo", "parser", "huella"], lineterminator="\n")
        w.writeheader(); w.writerows(filas[k] for k in sorted(filas))


def main():
    anotadas, viejos = leer(), 0
    for archivo, (columnas, comando) in KAPPAS.items():
        a = anotadas.get(archivo)
        if a and a["huella"] == huella(columnas):
            print(f"[OK]   {archivo}: calculado con los datos de hoy (parser v{a['parser']})")
            continue
        viejos += 1
        de = f"es del parser v{a['parser']} y desde entonces cambiaron las columnas que usa" if a else "no tiene huella anotada"
        print(f"[FAIL] {archivo}: {de}. Recalcular con\n         python scripts/validacion/{comando}")
    print("\n[CLEAN] los κ contra sjconsulta corresponden a los datos." if not viejos else f"\n{viejos} κ por recalcular.")
    return 1 if viejos else 0


if __name__ == "__main__":
    sys.exit(main())
