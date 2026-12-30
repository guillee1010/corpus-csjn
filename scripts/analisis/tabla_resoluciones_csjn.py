"""tabla_resoluciones_csjn.py — pasa a CSV la descarga de resoluciones administrativas de la Corte (csjn.gov.ar)

Lee los archivos res_AAAA_crudo.json que baja scripts/validacion/descargar_resoluciones_csjn.py (carpeta local
scripts/diagnostico/csjn_resoluciones/). No hace pedidos al sitio y no modifica los archivos que lee.

Escribe en output/externos/resoluciones/, o en la carpeta que diga --salida:
  csjn_resoluciones.csv         lo que se publica: una fila por resolución, también las que nombran personas.
  csjn_resoluciones_anios.csv   una fila por año: cuántas hay, el último número y cuántos números faltan.
Y en la carpeta local (ignorada por git):
  resoluciones_csjn.csv              la tabla completa, con los diez campos del sitio y los que arma este script.
  tabla_resoluciones_informe.txt     lo mismo que imprime.

Columnas de lo que se publica:
  id               el número de descarga del sitio
  fecha, anio      la que declara el sitio (AAAA-MM-DD) y su año (se controla contra el nombre del archivo)
  numero           el número de la resolución. "1514/04" es 1514 si el año es el de la fecha. Vacío si trae otra cosa
  numero_sitio     el número tal como lo carga el sitio
  resumen          el del sitio, sin las etiquetas HTML de los enlaces ni saltos de línea
  expediente       el del sitio
  tema_1 … tema_4  el tema del sitio, partido en sus niveles ("Asuntos Administrativos", "Personal", "Licencias", …)
  enlace           el PDF en el sitio de la Corte
No se publican los campos que repiten a otro (fechaCompleta, pathTemas y el detalle con etiquetas) ni los que valen lo
mismo en todas (tipoDocId, descripcionTipo y su plural). Medido el 29/12/2026 sobre las 102.722.

El resumen va completo, con los nombres que trae, por decisión del operador (D38): es información pública y publicada
por la Corte.

Números que faltan. La Corte numera las resoluciones de corrido en cada año. Un hueco en la numeración es una
resolución que el sitio no publica (o publica con otro número); la descarga trae todas las que el sitio declara. Se
cuentan los números entre 1 y el último del año que no aparecen. Hay números mal cargados (24360 en 2008, 8278 en
2011): un número que pasa en más de un 10 % al percentil 99 del año se cuenta aparte, en numeros_fuera_de_serie, y no
se toma como el último.

Uso, desde la raíz del repo:
  python scripts/analisis/tabla_resoluciones_csjn.py [--carpeta DIR] [--salida DIR]
"""
__version__ = "0.2"  # H296: escribe lo que se publica en output/externos/resoluciones/; lee los números con el año ("1514/04"), que antes contaba como faltantes. 0.1 H292: primera versión
import argparse, json, re, sys, time
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabla_acordadas_csjn import ENLACE, limpiar  # noqa: E402
from tabla_acuerdos_sjconsulta import Avance, columna, escribir  # noqa: E402

CARPETA = RAIZ / "scripts" / "diagnostico" / "csjn_resoluciones"
SALIDA = RAIZ / "output" / "externos" / "resoluciones"
DEL_SITIO = ["docId", "fecha", "detalle", "tipoDocId", "nroDoc", "nroExpe", "pathTemas", "descripcionTipo",
             "descripcionTipoPlural", "fechaCompleta"]
NIVELES = 4
DERIVADAS = ["fecha_iso", "anio", "numero"] + [f"tema_{i}" for i in range(1, NIVELES + 1)] + ["detalle_texto"]
PUBLICAR = {"id": "doc_id", "fecha": "fecha_iso", "anio": "anio", "numero": "numero", "numero_sitio": "nro_doc",
            "resumen": "detalle_texto", "expediente": "nro_expe", **{f"tema_{i}": f"tema_{i}" for i in range(1, NIVELES + 1)}}
RE_FECHA = re.compile(r"^(\d\d)/(\d\d)/(\d{4})$")
RE_SALTO = re.compile(r"[\r\n]+")
RE_NUMERO = re.compile(r"(\d+)(?:/(\d{4}|\d\d))?")


def numero(nro, anio):
    """El número de la resolución, o "" si no es un número solo ni un número con el año de la fecha."""
    m = RE_NUMERO.fullmatch(nro)
    return str(int(m[1])) if m and (not m[2] or m[2] in (anio, anio[2:])) else ""


def armar(carpeta):
    """Lee los años. Devuelve (columnas, filas, campos que el sitio agregó)."""
    archivos = sorted(Path(carpeta).glob("res_*_crudo.json"))
    if not archivos: sys.exit(f"No hay resoluciones bajadas en {carpeta}.")
    campos, filas, av = list(DEL_SITIO), [], Avance("leyendo años", len(archivos))
    for n, p in enumerate(archivos, 1):
        for r in json.loads(p.read_text(encoding="utf-8")):
            m = RE_FECHA.match(r.get("fecha") or "")
            if not m or m.group(3) != p.name[4:8]: sys.exit(f"\n{p.name}: fecha inesperada, {r.get('fecha')!r}. No sigo.")
            temas = (r.get("pathTemas") or "").split(" - ")
            if len(temas) > NIVELES: sys.exit(f"\n{p.name}: un tema con más de {NIVELES} niveles, {r['pathTemas']!r}. No sigo.")
            for k in r:
                if k not in campos: campos.append(k)
            nro = (r.get("nroDoc") or "").strip()
            fila = {"fecha_iso": f"{m.group(3)}-{m.group(2)}-{m.group(1)}", "anio": m.group(3),
                    "numero": numero(nro, m.group(3)), "detalle_texto": limpiar(r.get("detalle"))}
            fila.update({f"tema_{i}": t.strip() for i, t in enumerate(temas, 1)})
            fila.update({columna(k): "" if v is None else RE_SALTO.sub(" ", str(v)).strip() for k, v in r.items()})
            filas.append(fila)
        av.mostrar(n, f" · {len(filas)} resoluciones", final=n == len(archivos))
    filas.sort(key=lambda f: (f["fecha_iso"], int(f["numero"] or 0), int(f["doc_id"])))
    return DERIVADAS + [columna(k) for k in campos], filas, campos[len(DEL_SITIO):]


def por_anio(filas):
    g = defaultdict(list)
    for f in filas: g[f["anio"]].append(f)
    out = []
    for a, fs in sorted(g.items()):
        nums = sorted(int(f["numero"]) for f in fs if f["numero"]); dist = set(nums)
        limite = 1.1 * nums[int(0.99 * (len(nums) - 1))] if len(nums) >= 100 else float("inf")
        serie = {n for n in dist if 0 < n <= limite}; tope = max(serie, default=0)
        out.append({"anio": a, "n_resoluciones": len(fs), "n_con_numero": len(nums), "numeros_distintos": len(dist),
                    "ultimo_numero": tope, "numeros_fuera_de_serie": len(dist - serie),
                    "numeros_que_faltan": tope - len(serie), "primera_fecha": min(f["fecha_iso"] for f in fs),
                    "ultima_fecha": max(f["fecha_iso"] for f in fs)})
    return out


def informe(columnas, filas, anios, nuevos):
    ids = len({f["doc_id"] for f in filas})
    out = [f"tabla_resoluciones_csjn v{__version__} · {date.today().isoformat()}", "",
           f"Resoluciones: {len(filas)} · doc_id distintos: {ids} · repetidos: {len(filas) - ids}"]
    if nuevos: out += [f"CAMPOS QUE EL SITIO AGREGÓ y este script no conocía: {', '.join(nuevos)}. Revisarlos antes de publicar."]
    out += ["", "Por año (resoluciones · último número · números que faltan · fuera de serie):"]
    out += [f"  {a['anio']}: {a['n_resoluciones']} · {a['ultimo_numero']} · {a['numeros_que_faltan']} · {a['numeros_fuera_de_serie']}"
            for a in reversed(anios)]
    out += ["", "Columnas (cuántas resoluciones traen dato):"]
    for k in columnas:
        v = Counter(f.get(k, "") for f in filas); n = len(filas) - v.get("", 0)
        out += [f"  {k}: {n} ({100 * n / len(filas):.1f} %)" + (f" · siempre {next(iter(v))!r}" if len(v) == 1 else "")]
    out += ["", "Temas (hasta el tercer nivel):"]
    out += [f"  {' - '.join(x for x in t if x)}: {n}" for t, n in Counter(
        tuple(f.get(f"tema_{i}", "") for i in (1, 2, 3)) for f in filas).most_common()]
    return out


def main():
    ap = argparse.ArgumentParser(description="pasa a CSV la descarga de resoluciones de la Corte")
    ap.add_argument("--carpeta", default=str(CARPETA)); ap.add_argument("--salida", default=str(SALIDA))
    a = ap.parse_args()
    local, salida = Path(a.carpeta), Path(a.salida); salida.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    print(f"tabla_resoluciones_csjn v{__version__} · lee {local} · escribe en {salida}\n")
    columnas, filas, nuevos = armar(local)
    anios = por_anio(filas)
    if len({f["doc_id"] for f in filas}) != len(filas): sys.exit("Hay ids repetidos. No sigo.")
    escribir(local / "resoluciones_csjn.csv", columnas, filas, "escribiendo la completa")
    escribir(salida / "csjn_resoluciones.csv", [*PUBLICAR, "enlace"], [
        {**{k: f.get(v, "") for k, v in PUBLICAR.items()}, "enlace": ENLACE + f["doc_id"]} for f in filas], "escribiendo la que se publica")
    escribir(salida / "csjn_resoluciones_anios.csv", list(anios[0]), anios, "escribiendo años")
    txt = informe(columnas, filas, anios, nuevos)
    (local / "tabla_resoluciones_informe.txt").write_text("\n".join(txt) + "\n", encoding="utf-8")
    print("\n" + "\n".join(txt))
    print(f"\nListo en {time.time() - t0:.0f} s. {len(filas)} filas en la completa y en la que se publica, {len(anios)} en la de años.")


if __name__ == "__main__":
    main()
