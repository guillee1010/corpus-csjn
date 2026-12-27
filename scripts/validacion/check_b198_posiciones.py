"""check_b198_posiciones.py — candado B198: header de voto contra firma, cada caso con su lectura (H244)

Cada fila de csjn_casos_votos.csv donde el rótulo con que empieza `texto_voto`
y la `posicion` no coinciden en "parcial" (header "Disidencia parcial" contra
firma "en disidencia", o al revés) o en voto contra disidencia (header "Voto"
contra firma "en disidencia", header "Disidencia" contra firma "según su
voto") tiene que estar leída en el tomo y anotada en una de dos tablas:

  _meta/jueces/correcciones_posiciones.csv   el tomo corrige la firma; el
                                             parser aplica la corrección
  output/validacion/b198_conocidas.csv       se deja como sale, con motivo
                                             (manda la firma, ambiguo, B186)

La comparación es la de validar_m68.py --por-juez (misma función, mismas regex
del parser), clases `parcial` y `cruzada`.

FAIL si:
  - hay una fila en desacuerdo que no está en ninguna de las dos tablas (la
    lista sale en pantalla y en --out, para leer en el tomo);
  - un par (caso, juez) está en las dos tablas.
AVISO, sin frenar: una fila de b198_conocidas.csv que ya no está en desacuerdo
(se arregló sola; se puede sacar de la tabla). Que cada fila de la tabla de
correcciones se aplique lo garantiza el parser, que frena si una no encuentra
su caso o la firma no dice lo que la tabla espera; acá una corrección cubre su
fila esté aplicada o no, así el candado corre igual sobre una salida anterior.

Solo lectura. Uso:
  python scripts/validacion/check_b198_posiciones.py --out output/_tmp_candados/b198.csv
"""
__version__ = "0.1"  # H244: primera versión (D14, tabla de correcciones de posición)
import argparse, csv, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import validar_m68 as _m68

VOTOS = RAIZ / "output" / "parser" / "csjn_casos_votos.csv"
CORRECCIONES = RAIZ / "_meta" / "jueces" / "correcciones_posiciones.csv"
CONOCIDAS = RAIZ / "output" / "validacion" / "b198_conocidas.csv"
CLASES = {"parcial", "cruzada"}


def _leer(path, obligatoria):
    if not path.exists():
        if obligatoria:
            sys.exit(f"[FATAL] no existe {path}")
        return {}
    with path.open(encoding="utf-8", newline="") as fh:
        lineas = [l for l in fh if not l.startswith("#")]
    return {(r["caso_id_canonico"], r["juez"]): r for r in csv.DictReader(lineas)}


def desacuerdos(votos_path):
    re_voto, re_disid, re_doctores = _m68._regex_del_parser()
    out = {}
    with Path(votos_path).open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            if not r["texto_voto"]:
                continue
            v = _m68.evaluar_fila_voto(r, re_voto, re_disid, re_doctores)
            if v and v[1] in CLASES:
                out[(r["caso_id_canonico"], r["juez"])] = {"rotulo_header": v[0], "posicion": r["posicion"], "clase": v[1]}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--votos", default=str(VOTOS))
    ap.add_argument("--correcciones", default=str(CORRECCIONES))
    ap.add_argument("--conocidas", default=str(CONOCIDAS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    corr = _leer(Path(a.correcciones), obligatoria=False)
    con = _leer(Path(a.conocidas), obligatoria=True)
    actual = desacuerdos(a.votos)

    dobles = sorted(set(corr) & set(con))
    sin_leer = sorted(k for k in actual if k not in corr and k not in con)
    resueltas = sorted(k for k in con if k not in actual)

    filas = [{"caso_id_canonico": c, "juez": j, "estado": est, **actual.get((c, j), {"rotulo_header": "", "posicion": "", "clase": ""})}
             for est, ks in (("sin_leer", sin_leer), ("en_las_dos_tablas", dobles), ("conocida_ya_resuelta", resueltas))
             for c, j in ks]
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["caso_id_canonico", "juez", "estado", "rotulo_header", "posicion", "clase"])
        w.writeheader(); w.writerows(filas)

    pend = sum(1 for k in corr if k in actual)
    cub_con = sum(1 for k in actual if k in con)
    print(f"[candado B198] desacuerdos header/firma {len(actual)} · cubiertos por correcciones {pend} "
          f"(de {len(corr)}; las otras {len(corr) - pend} ya aplicadas) · por conocidas {cub_con} · sin leer {len(sin_leer)}")
    for c, j in resueltas:
        print(f"  AVISO conocida que ya no está en desacuerdo: {c} | {j}")
    for est, ks in (("sin leer en el tomo", sin_leer), ("en las dos tablas", dobles)):
        for c, j in ks:
            d = actual.get((c, j), {})
            print(f"  {est}: {c} | {j} · header '{d.get('rotulo_header','')}' · firma '{d.get('posicion','')}'")
    if sin_leer or dobles:
        print("[candado B198] FAIL"); return 1
    print("[candado B198] PASS"); return 0


if __name__ == "__main__":
    sys.exit(main())
