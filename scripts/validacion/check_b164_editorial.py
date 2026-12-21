"""check_b164_editorial.py — candado B164: lo que la regla C del parser pasa a editorial (H244-24)

Desde parser 47.6 una entrada cuyo bloque no tiene zona de firma ni de apertura
de la Corte es `sumario_editorial` aunque tenga cuerpo o dispositivo (regla C,
`clasificar_tipo_entrada`). Lo pidió el operador para sacar de los fallos el
artículo editorial de 347_p109, con una condición: que un fallo real que
pierda la firma por otro error no desaparezca en silencio.

Este candado reconstruye el bloque de cada `sumario_editorial` de
csjn_casos.csv (linea_inicio a linea_fin_real, con las funciones del parser),
lo zonifica igual que el parser y lista las que tienen cuerpo o dispositivo:
esas son las que entraron por la regla C. Cada una tiene que estar leída en el
tomo y anotada en output/validacion/b164_editoriales_leidas.csv.

FAIL si aparece una que no está en la tabla (sale en pantalla y en --out,
para leer en el tomo).
AVISO, sin frenar: una fila de la tabla que ya no entra por la regla C.

Solo lectura. Uso:
  python scripts/validacion/check_b164_editorial.py --out output/_tmp_candados/b164.csv
"""
__version__ = "0.1"  # H244-24: primera versión (regla C de parser 47.6, pedido del operador)
import argparse, csv, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
import parser as P


def reclasificadas(casos, corpus):
    """[(caso_id_canonico, source_file, linea_inicio, linea_fin_real, zonas)] que entran por la regla C."""
    lineas, out = {}, []
    for r in casos:
        if r["tipo_entrada"] != "sumario_editorial":
            continue
        sf = r["source_file"]
        if sf not in lineas:
            lineas[sf] = (corpus / sf).read_text(encoding="utf-8").split("\n")
        bloque = P.construir_bloque_desde_localizacion(lineas[sf], r["linea_inicio"], r["linea_fin_real"])
        zonas = set(P.zonificar_bloque(bloque)[0]) if bloque else set()
        if zonas & {"cuerpo", "dispositivo"}:
            out.append((r["caso_id_canonico"], sf, r["linea_inicio"], r["linea_fin_real"], " | ".join(sorted(zonas))))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--casos", default=str(RAIZ / "output" / "parser" / "csjn_casos.csv"))
    ap.add_argument("--corpus", default=str(RAIZ / "corpus"))
    ap.add_argument("--leidas", default=str(RAIZ / "output" / "validacion" / "b164_editoriales_leidas.csv"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    casos = list(csv.DictReader(open(a.casos, encoding="utf-8")))
    leidas = {}
    with open(a.leidas, encoding="utf-8") as fh:
        for r in csv.DictReader(l for l in fh if not l.startswith("#")):
            leidas[r["caso_id_canonico"]] = r["lectura"]
    filas = reclasificadas(casos, Path(a.corpus))
    nuevas = [f for f in filas if f[0] not in leidas]
    vistas = {f[0] for f in filas}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["caso_id_canonico", "source_file", "linea_inicio", "linea_fin_real", "zonas", "leida"])
        for f in filas:
            w.writerow(list(f) + ["si" if f[0] in leidas else "no"])
    print(f"[candado B164] editoriales por la regla C {len(filas)} · leídas {len(filas) - len(nuevas)} · sin leer {len(nuevas)}")
    for c in sorted(set(leidas) - vistas):
        print(f"  AVISO leída que ya no entra por la regla C: {c}")
    for f in nuevas:
        print(f"  SIN LEER: {f[0]} ({f[1]} L{f[2]}-{f[3]}, zonas {f[4]}): leer en el tomo antes de dejarla como editorial")
    if nuevas:
        print("[candado B164] FAIL")
        return 1
    print("[candado B164] PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
