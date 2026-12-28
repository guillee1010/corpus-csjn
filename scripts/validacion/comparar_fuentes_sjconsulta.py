"""comparar_fuentes_sjconsulta.py — los κ contra sjconsulta con el cache y con la tabla publicada, lado a lado (H269)

Desde H269 los κ contra sjconsulta leen la tabla publicada (output/externos/csjn_sjconsulta_fallos.csv). Este script
corre cada uno dos veces, una con el cache v03 del disco del operador y otra con la tabla publicada, en carpetas
temporales, y compara los números. No toca output/validacion/ ni hace pedidos al sitio.

  kappa_sjconsulta.py              --cache DIR       contra la tabla
  kappa_disposicion_via_sj.py      --sj casos_sjconsulta.csv contra la tabla
  kappa_inconstitucionalidad.py    --sj casos_sjconsulta.csv contra la tabla
  kappa_sjconsulta_posiciones.py   lee solo la tabla; su brazo B se compara con kappa_sjconsulta.csv del cache

Se comparan todas las columnas menos los intervalos (ic95_*): el bootstrap remuestrea los fallos en el orden en que
vienen y el orden de la tabla no es el del cache, así que los intervalos cambian en el cuarto decimal. Diferencias
esperadas, medidas en H269 con los parser 47.15, 49.0 y 55.1: en kappa_sjconsulta_cobertura.csv un fallo de 2006-2014
pasa de sj_sin_votos a sin_par_en_sj, y en kappa_inconstitucionalidad.csv n es 5.244 en la tabla y 5.245 en el cache.
Las dos vienen de una página que en el cache tomaba los datos del grupo de sumarios sin análisis.

Uso:  python scripts/validacion/comparar_fuentes_sjconsulta.py [--cache DIR] [--boot 2000]
"""
__version__ = "0.1"  # H269

import argparse
import csv
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]


def leer(ruta):
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def clave(fila):
    return next(iter(fila.values()))   # anio, periodo o eje: la primera columna


def comparar(nombre, a, b, columnas=None, ignorar=("ic95_",)):
    """Lista de diferencias entre dos tablas con la misma primera columna. a = cache, b = tabla publicada."""
    da, db = {clave(f): f for f in a}, {clave(f): f for f in b}
    difs = []
    for k in sorted(set(da) | set(db), key=str):
        fa, fb = da.get(k), db.get(k)
        if fa is None or fb is None:
            difs.append((nombre, k, "fila", "falta" if fa is None else "está", "está" if fb is not None else "falta"))
            continue
        for c in columnas or fa:
            if c.startswith(ignorar) or c not in fb: continue
            if fa[c] != fb[c]: difs.append((nombre, k, c, fa[c], fb[c]))
    return difs


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", default=str(RAIZ / "scripts/diagnostico/sjconsulta"))
    ap.add_argument("--boot", type=int, default=2000)
    a = ap.parse_args()
    cache = Path(a.cache)
    casos_sj = cache / "casos_sjconsulta.csv"
    if not list(cache.glob("sj_*_v03.json")): sys.exit(f"ERROR: no hay sj_*_v03.json en {cache}")
    if not casos_sj.exists(): sys.exit(f"ERROR: falta {casos_sj} (salida de scripts/analisis/unir_sjconsulta.py)")
    tmp = Path(tempfile.mkdtemp(prefix="comparar_sj_"))
    dc, dt = tmp / "cache", tmp / "tabla"
    py = sys.executable
    pasos = [
        ("kappa_sjconsulta, cache", [py, str(AQUI / "kappa_sjconsulta.py"), "--cache", str(cache), "--salida", str(dc), "--boot", str(a.boot)]),
        ("kappa_sjconsulta, tabla", [py, str(AQUI / "kappa_sjconsulta.py"), "--salida", str(dt), "--boot", str(a.boot)]),
        ("kappa_sjconsulta_posiciones, tabla", [py, str(AQUI / "kappa_sjconsulta_posiciones.py"), "--salida", str(dt)]),
        ("kappa_disposicion_via_sj, cache", [py, str(AQUI / "kappa_disposicion_via_sj.py"), "--sj", str(casos_sj), "--salida", str(dc), "--boot", str(a.boot)]),
        ("kappa_disposicion_via_sj, tabla", [py, str(AQUI / "kappa_disposicion_via_sj.py"), "--salida", str(dt), "--boot", str(a.boot)]),
        ("kappa_inconstitucionalidad, cache", [py, str(AQUI / "kappa_inconstitucionalidad.py"), "--sj", str(casos_sj), "--salida", str(dc), "--boot", str(a.boot)]),
        ("kappa_inconstitucionalidad, tabla", [py, str(AQUI / "kappa_inconstitucionalidad.py"), "--salida", str(dt), "--boot", str(a.boot)]),
    ]
    t0 = time.time()
    for i, (nombre, cmd) in enumerate(pasos, 1):
        print(f"[{i}/{len(pasos)}] {100 * (i - 1) // len(pasos):3d}% · {nombre} · {time.time() - t0:5.0f} s", flush=True)
        r = subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            sys.exit(f"ERROR en {nombre}:\n{r.stdout[-2000:]}\n{r.stderr[-2000:]}")
    print(f"[{len(pasos)}/{len(pasos)}] 100% · comparando · {time.time() - t0:5.0f} s\n", flush=True)

    difs = []
    for f in ("kappa_sjconsulta.csv", "kappa_sjconsulta_cobertura.csv", "kappa_disposicion_via_sj.csv", "kappa_inconstitucionalidad.csv"):
        difs += comparar(f, leer(dc / f), leer(dt / f))
    for f in ("kappa_sjconsulta_matriz.csv", "kappa_disposicion_via_sj_matriz.csv"):
        ca, cb = Counter(tuple(r.values()) for r in leer(dc / f)), Counter(tuple(r.values()) for r in leer(dt / f))
        if ca != cb: difs.append((f, "matriz", "celdas", f"{sum((ca - cb).values())} solo en el cache", f"{sum((cb - ca).values())} solo en la tabla"))
    pos = leer(dt / "kappa_sjconsulta_posiciones.csv")
    difs += comparar("kappa_sjconsulta_posiciones.csv (brazo B) contra kappa_sjconsulta.csv del cache",
                     leer(dc / "kappa_sjconsulta.csv"), pos, columnas=list(pos[0]))

    print("Archivo · fila · columna · cache · tabla publicada")
    for d in difs: print("  " + " · ".join(map(str, d)))
    total = next(f for f in leer(dt / "kappa_sjconsulta.csv") if f["anio"] == "total")
    print(f"\nκ de posiciones con la tabla publicada: {total['kappa']} ({total['posiciones']} posiciones en {total['fallos']} fallos)")
    print(f"Diferencias fuera de los intervalos: {len(difs)}" + (" (ver arriba; las de sj_sin_votos y sin_par_en_sj en la cobertura y la de n en inconstitucionalidad son esperadas, ver la ayuda del script)" if difs else ""))
    print(f"Salidas en {tmp}")


if __name__ == "__main__":
    main()
