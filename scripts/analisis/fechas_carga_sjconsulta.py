"""fechas_carga_sjconsulta.py — corrige las fechas de carga del análisis en las tablas publicadas de sjconsulta (H266, M84)

Hasta tabla_fallos_sjconsulta.py 0.4 las columnas analisis_fecha_carga y analisis_fecha_modificacion se armaban
leyendo como milisegundos un número que el sitio manda como AAAAMMDDHHMM, y daban todas 1976 o 1970. La fecha
buena no se puede recuperar desde la tabla publicada; hay que volver al dato crudo. Este script lo hace sin rehacer
la tabla entera, en dos pasos.

  1. --extraer, en el disco que tiene la descarga (scripts/diagnostico/sjconsulta_v04/ y sjconsulta_historico/).
     Saca de cada análisis su id y los dos números, nada más: ningún dato de personas. Escribe
     output/_tmp_fechas_sjconsulta/fechas_crudas.csv (ignorada por git). Muestra el avance y graba archivo por
     archivo; si se corta, retoma. No modifica lo que lee.
  2. --aplicar CSV, en el repositorio. Reescribe solo esas dos columnas en las dos tablas de output/externos/, con
     la función `fecha` de tabla_fallos_sjconsulta.py. Antes comprueba, fila por fila, que el número crudo leído
     con la regla vieja da exactamente lo que estaba publicado, así que es el mismo dato. Si una sola fila no
     cumple, no escribe nada.

Uso, desde la raíz del repo:
  python scripts/analisis/fechas_carga_sjconsulta.py --extraer
  python scripts/analisis/fechas_carga_sjconsulta.py --aplicar output/_tmp_fechas_sjconsulta/fechas_crudas.csv
"""
__version__ = "0.1"  # H266 (M84)
import argparse, csv, io, json, os, re, sys, time
from datetime import datetime, timedelta, timezone
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = next(p for p in Path(__file__).resolve().parents if (p / "BITACORA.md").exists())
DIAG = RAIZ / "scripts" / "diagnostico"
SALIDA = RAIZ / "output" / "_tmp_fechas_sjconsulta"
TABLAS = [RAIZ / "output" / "externos" / n for n in ("csjn_sjconsulta_fallos.csv", "csjn_sjconsulta_fallos_historico.csv")]
COLS = {"analisis_fecha_carga": "carga", "analisis_fecha_modificacion": "modificacion"}
DESDE = 1971                                              # primer año del histórico publicado
BASE64 = re.compile(rb"[A-Za-z0-9+/=]{2000,}")            # los PDF que traen dentro los sumarios viejos


def leer(ruta, avance):
    """Los registros de un archivo crudo, sin los PDF, leído por tramos."""
    partes = []
    with ruta.open("rb") as h:
        while tramo := h.read(1 << 24):
            partes.append(BASE64.sub(b"", tramo))
            avance(len(tramo))
    return json.loads(b"".join(partes))


def de_registros(regs):
    """[id del análisis, fechaCreacion, fechaModificacion] sin repetir, en el orden del archivo."""
    filas = []
    for r in regs:
        a = (r.get("crudo") or {}).get("analisisDocumental") or {}
        if a.get("id") is None: continue
        f = [a["id"], a.get("fechaCreacion"), a.get("fechaModificacion")]
        if f not in filas: filas.append(f)
    return filas


def extraer(diag=DIAG, salida=SALIDA):
    archivos = sorted((diag / "sjconsulta_v04").glob("sj_*_crudo.json"))
    archivos += [p for p in sorted((diag / "sjconsulta_historico").glob("sj_*_crudo.json")) if int(p.name[3:7]) >= DESDE]
    if not archivos: sys.exit(f"ERROR: no hay archivos sj_*_crudo.json en {diag}")
    parcial = salida / "parcial"; parcial.mkdir(parents=True, exist_ok=True)
    total, hecho, leido, t0 = sum(p.stat().st_size for p in archivos), 0, 0, time.time()
    print(f"fechas_carga_sjconsulta v{__version__} · {len(archivos)} archivos · {total / 1e9:.1f} GB")
    for i, p in enumerate(archivos, 1):
        destino = parcial / f"{p.parent.name}__{p.name}"

        def avance(n):
            nonlocal hecho, leido
            hecho += n; leido += n
            falta = (total - hecho) / leido * (time.time() - t0) / 60
            print(f"\r  {100 * hecho / total:5.1f} %  {i}/{len(archivos)}  {p.name}  faltan {falta:.0f} min   ", end="", flush=True)
        if destino.exists():
            hecho += p.stat().st_size; continue
        filas = de_registros(leer(p, avance))
        tmp = destino.with_suffix(".tmp"); tmp.write_text(json.dumps(filas), encoding="utf-8"); os.replace(tmp, destino)
    vistas = []
    for p in archivos:
        vistas += [tuple(f) for f in json.loads((parcial / f"{p.parent.name}__{p.name}").read_text(encoding="utf-8"))]
    vistas = list(dict.fromkeys(vistas))
    ruta = salida / "fechas_crudas.csv"
    with ruta.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n"); w.writerow(["id_analisis_sj", "carga", "modificacion"]); w.writerows(vistas)
    print(f"\nListo. {len(vistas)} filas en {ruta.relative_to(RAIZ) if ruta.is_relative_to(RAIZ) else ruta}")
    return ruta


def regla_vieja(n):
    """Lo que publicaba tabla_fallos_sjconsulta.py 0.4: el número leído como milisegundos."""
    return "" if n is None else datetime.fromtimestamp(n / 1000, timezone(timedelta(hours=-3))).strftime("%Y-%m-%d")


def corregir(filas, crudas, fecha):
    """Cambia las dos columnas en `filas`. Devuelve los ids cuyo dato crudo no explica lo publicado."""
    malas = []
    for f in filas:
        publicado = tuple(f[c] for c in COLS)
        if not any(publicado): continue
        cand = [c for c in crudas.get(f["id_analisis_sj"], []) if tuple(map(regla_vieja, c)) == publicado]
        nuevas = {tuple(map(fecha, c)) for c in cand}
        if len(nuevas) != 1: malas.append(f["id_analisis_sj"]); continue
        f.update(zip(COLS, nuevas.pop()))
    return malas


def aplicar(ruta, tablas=None):
    sys.path.insert(0, str(RAIZ / "scripts" / "analisis"))
    from tabla_fallos_sjconsulta import fecha
    crudas = {}
    with Path(ruta).open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            crudas.setdefault(r["id_analisis_sj"], []).append(tuple(int(r[c]) if r[c] else None for c in COLS.values()))
    listas = []
    for t in tablas or TABLAS:
        original = t.read_bytes().decode("utf-8")
        lector = csv.DictReader(io.StringIO(original, newline=""))
        filas = list(lector); campos = lector.fieldnames

        def texto():
            b = io.StringIO(newline="")
            w = csv.DictWriter(b, campos, lineterminator="\n"); w.writeheader(); w.writerows(filas)
            return b.getvalue()
        if texto() != original: sys.exit(f"ERROR: {t.name} no se reescribe igual; no se tocó nada")
        malas = corregir(filas, crudas, fecha)
        if malas: sys.exit(f"ERROR: {t.name}: en {len(malas)} filas el dato crudo no explica lo publicado "
                           f"(ids {', '.join(malas[:10])}); no se tocó nada")
        listas.append((t, texto(), filas))
    for t, nuevo, filas in listas:
        t.write_text(nuevo, encoding="utf-8", newline="")
        for c in COLS:
            v = sorted(f[c] for f in filas if f[c])
            print(f"{t.name} · {c}: {len(v)} filas, de {v[0]} a {v[-1]}" if v else f"{t.name} · {c}: 0 filas")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--extraer", action="store_true")
    g.add_argument("--aplicar", metavar="CSV")
    a = ap.parse_args()
    extraer() if a.extraer else aplicar(a.aplicar)
