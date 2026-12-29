"""descargar_resoluciones_csjn.py — baja el listado de resoluciones de la Corte (csjn.gov.ar)

La página de resoluciones de la Corte (www.csjn.gov.ar/decisiones/resoluciones) lista las resoluciones administrativas
(contrataciones, pagos, personal, convenios y otras), de la más nueva a la más vieja, de a 20. La página dice que van
desde mayo de 2003, pero la lista llega al 01/10/1996 (medido el 28/12/2026: 102.722 resoluciones, de 1996 a 2026).

Qué pide, que es lo mismo que pide la página al pasar de hoja:
  GET  decisiones/resoluciones   abre la sesión; la página trae el token que acompaña cada pedido (X-CSRF-TOKEN)
  POST resoluciones/data         una hoja de 20 (JSON: recordsTotal, recordsFiltered, data), con el filtro de fechas
                                 de la búsqueda avanzada (fechaDesde_a y fechaHasta_a, dd/mm/aaaa)
La página no tiene captcha (revisado el 28/12/2026). No se piden los PDF: cada resolución tiene el suyo en
documentos/descargar?ID=<docId> y bajarlos es una decisión aparte (son más de cien mil archivos).

Uso, desde la raíz del repo (la carpeta de salida la crea el script):
  python scripts/validacion/descargar_resoluciones_csjn.py              baja lo que falte, del año más nuevo al más viejo
  python scripts/validacion/descargar_resoluciones_csjn.py 2026 2020    solo esos años
  python scripts/validacion/descargar_resoluciones_csjn.py --chequeo    cuenta lo que hay en la carpeta. NO se conecta al sitio
Opciones: --carpeta DIR (default scripts/diagnostico/csjn_resoluciones/, ignorada por git) · --rehacer AAAA (vuelve a
pedir ese año aunque ya esté; sirve para el año en curso, que sigue sumando resoluciones).

Qué se guarda: un archivo por año, res_AAAA_crudo.json, con el registro de cada resolución tal como lo manda el sitio
(docId, fecha, detalle, tipoDocId, nroDoc, nroExpe, pathTemas, descripcionTipo, descripcionTipoPlural, fechaCompleta).
El archivo se graba entero o no se graba. El total que declara el sitio al empezar queda en declarado.json.

Retoma solo: un año que ya tiene su archivo no se vuelve a pedir. Un año se graba únicamente si llegaron todas las
resoluciones que el sitio declara para ese año. El que no se pudo bajar queda anotado en faltantes.csv y se reintenta
en la corrida siguiente. Sin años en el comando, baja hacia atrás hasta que lo bajado suma el total que declara el
sitio; si no llega a sumarlo, sigue hasta 1990 y avisa cuánto falta.

Avance: mientras baja un año muestra las resoluciones y el porcentaje de ese año. Al terminarlo deja un renglón con el
año, el porcentaje del total del sitio y una estimación de lo que falta.

Cuándo frena: si el sitio rechaza (401, 403 o 429, también después de abrir una sesión nueva), si la página ya no trae
el token o si tres años seguidos no se pudieron bajar. Lo ya bajado queda.

LA CARPETA ES SOLO LOCAL: no se versiona ni se publica. Las resoluciones de personal nombran agentes y funcionarios;
qué sale de ahí y con qué columnas es una decisión aparte.

Sin verificar (se mide con --chequeo después de la primera corrida): qué significa cada campo y por qué 2004 trae
muchas menos resoluciones que los años vecinos (606 el 28/12/2026). Endpoint no documentado: puede cambiar.
"""
__version__ = "0.1"  # H285: primera versión
import argparse, csv, http.cookiejar, json, re, sys, time, urllib.request
from collections import Counter
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx       # noqa: E402  pausa, lectura, rechazo y grabado
import descargar_sjconsulta as ds   # noqa: E402  exclusiones de datos personales

R = "https://www.csjn.gov.ar"
CARPETA = cx.RAIZ / "scripts" / "diagnostico" / "csjn_resoluciones"
PISO = 1990          # año más viejo que se pide cuando lo bajado no llega a sumar el total del sitio
HOJA = 20            # lo que pide la página
MAX_SEGUIDOS = 3
INTENTOS = 3
RE_TOKEN = re.compile(r'var\s+token\s*=\s*"([^"]+)"')
RE_HEADER = re.compile(r'var\s+header\s*=\s*"([^"]+)"')
BUSQUEDA = ("qa", "nroDoca", "anioDoca", "tipoDoc_a", "temaPrincipal_a", "subTema_a", "fechaDesde_a", "fechaHasta_a",
            "nroDoc", "anioDoc", "q", "fechaDesde", "fechaHasta", "temaPrincipal", "subTema")


def ruta_anio(carpeta, anio): return Path(carpeta) / f"res_{anio}_crudo.json"
def pagina_web(): return f"{R}/decisiones/resoluciones"


def cuerpo(desde, hasta, inicio):
    """El pedido que arma la tabla de la página, con el filtro de fechas de la búsqueda avanzada."""
    sin_filtro = {"value": "", "regex": False, "fixed": []}
    form = dict.fromkeys(BUSQUEDA, ""); form.update(subTema="0", fechaDesde_a=desde, fechaHasta_a=hasta)
    return {"draw": 1, "columns": [{"data": "function", "name": "", "searchable": True, "orderable": False,
                                    "search": dict(sin_filtro)}],
            "order": [], "start": inicio, "length": HOJA, "search": dict(sin_filtro), "formBusqueda": form}


class Sitio:
    def __init__(self): self.abrir()

    def abrir(self):
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.op.addheaders = [("User-Agent", cx.UA)]
        html = cx._leer(self.op, pagina_web(), 60, "replace")
        t, h = RE_TOKEN.search(html), RE_HEADER.search(html)
        if not t or not h: raise cx.Rechazo("la página de resoluciones no trae el token: cambió o pide otra cosa")
        self.token, self.header = t.group(1), h.group(1)

    def _pedir(self, desde, hasta, inicio):
        txt = cx._leer(self.op, urllib.request.Request(
            f"{R}/resoluciones/data", data=json.dumps(cuerpo(desde, hasta, inicio)).encode("utf-8"),
            headers={"Content-Type": "application/json", self.header: self.token,
                     "X-Requested-With": "XMLHttpRequest", "Referer": pagina_web()}), 60)
        try: d = json.loads(txt)
        except ValueError:
            if "<html" in txt.lower(): raise cx.Rechazo("el sitio contestó una página en lugar del listado") from None
            raise
        if not isinstance(d, dict) or "recordsFiltered" not in d or not isinstance(d.get("data"), list):
            raise ValueError("respuesta sin recordsFiltered o sin data")
        return d["data"], int(d["recordsFiltered"])

    def hoja(self, desde, hasta, inicio):
        """Una hoja del listado entre dos fechas (dd/mm/aaaa, o vacías para todo). Devuelve (registros, total declarado)."""
        renovada, fallas = False, 0
        while True:
            time.sleep(cx.PAUSA * (1 + 2 * fallas))
            try: return self._pedir(desde, hasta, inicio)
            except cx.Rechazo:
                if renovada: raise
                renovada = True; time.sleep(cx.PAUSA); self.abrir()   # el token pudo vencer: una sola sesión nueva
            except cx.FALLAS:
                fallas += 1
                if fallas >= INTENTOS: raise


def bajar_anio(sitio, anio, avisar=None):
    """Todas las resoluciones de un año. Devuelve (registros, total declarado). Falla si llegan menos."""
    desde, hasta = f"01/01/{anio}", f"31/12/{anio}"
    regs, vistos, i, total = [], set(), 0, None
    while total is None or i < total:
        p, declarado = sitio.hoja(desde, hasta, i)
        if total is None: total = declarado
        if not p: break
        i += len(p)
        for x in p:
            x = ds.guardar(x)
            clave = x.get("docId") or json.dumps(x, sort_keys=True, ensure_ascii=False)
            if clave not in vistos: vistos.add(clave); regs.append(x)
        if avisar: avisar(len(regs), total)
    total = total or 0
    if len(regs) < total: raise RuntimeError(f"incompleto, el sitio declara {total} y entregó {len(regs)}")
    return regs, total


def anotar_faltante(carpeta, anio, error):
    ruta = Path(carpeta) / "faltantes.csv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        if nuevo: w.writerow(["anio", "error", "anotado"])
        w.writerow([anio, error, date.today().isoformat()])


def en_disco(carpeta):
    """{año: cantidad de resoluciones} de los archivos que ya están."""
    return {int(p.name[4:8]): len(json.loads(p.read_text(encoding="utf-8"))) for p in sorted(Path(carpeta).glob("res_*_crudo.json"))}


def descargar(carpeta, desde=None, hasta=None, rehacer=(), hoy=None):
    """Baja los años que falten, del más nuevo al más viejo. Devuelve los que no se pudieron bajar."""
    carpeta = Path(carpeta); carpeta.mkdir(parents=True, exist_ok=True)
    hoy = hoy or date.today()
    sitio = Sitio()
    _, declarado = sitio.hoja("", "", 0)
    cx.grabar(carpeta / "declarado.json", {"total": declarado, "fecha": hoy.isoformat()})
    for a in rehacer:
        if ruta_anio(carpeta, a).exists(): ruta_anio(carpeta, a).unlink()
    acotado = desde is not None
    if acotado:
        a, b = sorted((desde, hasta if hasta is not None else desde)); anios = list(range(b, a - 1, -1))
    else: anios = list(range(hoy.year, PISO - 1, -1))
    tengo = en_disco(carpeta)
    print(f"El sitio declara {declarado} resoluciones. En la carpeta hay {sum(tengo.values())}, de {len(tengo)} años.\n")
    fallidos, seguidos, bajadas, t0 = [], 0, 0, time.time()
    for anio in anios:
        tengo = en_disco(carpeta)
        if not acotado and sum(tengo.values()) >= declarado: break    # ya está todo lo que el sitio declara
        if anio in tengo: continue
        rotulo = f"  {anio}"

        def avisar(van, total, rotulo=rotulo):
            print(f"\r{rotulo}: {van} de {total} resoluciones ({100 * van // max(total, 1)} %)   ", end="", flush=True)
        try:
            regs, total = bajar_anio(sitio, anio, avisar)
        except cx.Rechazo as e:
            print(f"\n\nFRENO: {e}. No sigo pidiendo. Lo ya bajado queda en {carpeta}.")
            anotar_faltante(carpeta, anio, f"rechazo: {e}"); fallidos.append(anio); break
        except Exception as e:
            print(f"\r{rotulo}: NO SE PUDO BAJAR ({e!r})".ljust(110))
            anotar_faltante(carpeta, anio, repr(e)); fallidos.append(anio); seguidos += 1
            if seguidos >= MAX_SEGUIDOS:
                print(f"\nFRENO: {MAX_SEGUIDOS} años seguidos sin bajar. Lo ya bajado queda en {carpeta}."); break
            continue
        seguidos = 0; bajadas += len(regs)
        cx.grabar(ruta_anio(carpeta, anio), regs, None)
        van = sum(tengo.values()) + len(regs)
        minutos = (time.time() - t0) / 60
        resta = minutos / bajadas * max(declarado - van, 0) if bajadas else 0
        print(f"\r{rotulo}: {len(regs)} resoluciones, completo · van {van} de {declarado} ({100 * van // max(declarado, 1)} %) "
              f"en {minutos:.0f} min · faltan unos {resta:.0f} min".ljust(120))
    falta = declarado - sum(en_disco(carpeta).values())
    if not acotado and not fallidos and falta > 0:
        print(f"\nLo bajado no llega al total del sitio: faltan {falta}. Si son resoluciones nuevas del año en curso, "
              f"corré de nuevo con --rehacer {hoy.year}.")
    if ds.QUITADAS: print(f"\nClaves que no se guardaron (nombre: veces): {dict(ds.QUITADAS)}")
    return fallidos


def chequear(carpeta):
    """Cuenta lo que hay en la carpeta sin conectarse al sitio. Devuelve los renglones del informe."""
    carpeta = Path(carpeta)
    archivos = sorted(carpeta.glob("res_*_crudo.json"))
    out = [f"descargar_resoluciones_csjn v{__version__} · chequeo de {carpeta} · {date.today().isoformat()}", ""]
    if not archivos: return out + ["No hay ningún año bajado."]
    por_anio, con_dato, tipos, temas, ids, otro_anio, total = {}, Counter(), Counter(), Counter(), Counter(), 0, 0
    for p in archivos:
        anio = p.name[4:8]
        regs = json.loads(p.read_text(encoding="utf-8"))
        por_anio[anio] = len(regs); total += len(regs)
        for r in regs:
            ids[r.get("docId")] += 1
            if not (r.get("fecha") or "").strip().endswith(anio): otro_anio += 1
            tipos[f"{r.get('tipoDocId')} · {r.get('descripcionTipo')}"] += 1
            temas[" - ".join((r.get("pathTemas") or "(sin tema)").split(" - ")[:2])] += 1
            for k, v in r.items():
                if v not in (None, "", [], {}): con_dato[k] += 1
    dec = carpeta / "declarado.json"
    if dec.exists():
        d = json.loads(dec.read_text(encoding="utf-8"))
        out += [f"El sitio declaraba {d['total']} resoluciones el {d['fecha']} · bajadas: {total} · diferencia: {d['total'] - total}"]
    out += [f"docId distintos: {len(ids)} · repetidos entre años: {total - len(ids)}",
            f"Resoluciones con fecha de otro año que el del archivo: {otro_anio}", "", "Por año:"]
    out += [f"  {a}: {por_anio[a]}" for a in sorted(por_anio, reverse=True)]
    out += ["", "Campos (cuántas resoluciones traen dato):"]
    out += [f"  {k}: {n} ({100 * n / max(total, 1):.1f} %)" for k, n in sorted(con_dato.items(), key=lambda x: -x[1])]
    out += ["", "Tipo de documento:"] + [f"  {v}: {n}" for v, n in tipos.most_common(20)]
    out += ["", "Temas (los dos primeros niveles, hasta 60):"] + [f"  {v}: {n}" for v, n in temas.most_common(60)]
    return out


def main():
    ap = argparse.ArgumentParser(description="listado de resoluciones de la Corte (csjn.gov.ar)")
    ap.add_argument("desde", nargs="?", type=int); ap.add_argument("hasta", nargs="?", type=int)
    ap.add_argument("--carpeta", default=str(CARPETA))
    ap.add_argument("--chequeo", action="store_true")
    ap.add_argument("--rehacer", action="append", default=[], type=int, metavar="AAAA")
    a = ap.parse_args()
    print(f"descargar_resoluciones_csjn v{__version__} · carpeta {a.carpeta}\n")
    fallidos = []
    if not a.chequeo:
        try: fallidos = descargar(a.carpeta, a.desde, a.hasta, a.rehacer)
        except cx.Rechazo as e: sys.exit(f"FRENO: {e}")
        print()
    informe = chequear(a.carpeta)
    print("\n".join(informe))
    if Path(a.carpeta).exists(): (Path(a.carpeta) / "chequeo_resoluciones.txt").write_text("\n".join(informe) + "\n", encoding="utf-8")
    if fallidos:
        print(f"\nQuedaron {len(fallidos)} años sin bajar (faltantes.csv). Corré el mismo comando para reintentarlos.")
        sys.exit(1)


if __name__ == "__main__":
    main()
