"""descargar_acordadas.py — baja todas las acordadas de la página de acordadas del sitio de la CSJN

Fuente: https://www.csjn.gov.ar/decisiones/acordadas (sin captcha). La página arma el listado con un
pedido interno: POST a /acordadas/data, en JSON, con el token de seguridad que el script de la página
trae en una variable (lo vio el operador en su disco el 27/12/2026). El 27/12/2026 el listado decía
4.694 acordadas en 235 páginas de 20. Cada fila trae fecha, número, resumen y un link
/documentos/descargar?ID=nnnnnn.

Es lo mismo que apretar Buscar con el formulario vacío y recorrer las páginas: el script manda los
campos del formulario tal como vienen en la página (vacíos) y pide de a 20, como la página.

Uso, desde la raíz del repo:
  python scripts/auxiliares/descargar_acordadas.py --sondear       una página y un archivo; muestra qué trae
  python scripts/auxiliares/descargar_acordadas.py                 listado completo y después los archivos
  python scripts/auxiliares/descargar_acordadas.py --solo-listado  solo las páginas del listado
  python scripts/auxiliares/descargar_acordadas.py --solo-archivos solo los archivos de lo ya listado
Opciones: --salida DIR (default scripts/diagnostico/acordadas/, que el .gitignore ya ignora) ·
--pausa SEG (default 1,5, entre pedido y pedido) · --por-pagina N (default 20, como la página).

Qué se guarda (en la carpeta de salida; no va al repo):
  listado/pagina_00001.json   la respuesta del sitio tal cual llega, sin tocar ningún campo
  archivos/<ID>.<ext>         cada archivo tal cual llega (la extensión sale de lo que dice el sitio)
  descargas.csv               ID, archivo, bytes, sha256, tipo y nombre que manda el sitio, cuándo
  errores.csv                 lo que no se pudo bajar, con el motivo (se reintenta al volver a correr)
  indice.jsonl                al terminar: una línea por acordada con el ID, el archivo y la fila
                              completa del listado tal cual vino
No se saca ni se agrega ningún campo del sitio: las filas quedan enteras. Lo único que se suma es lo
que mide la descarga (bytes, sha256, cuándo).

Retoma solo: una página que ya tiene su archivo y un ID que ya tiene su archivo no se vuelven a pedir.
Un corte pierde a lo sumo la página o el archivo que estaba en curso (se graba primero a .part).
Si entre una corrida y otra el sitio suma acordadas, el listado se corre un lugar; por eso al final
se unen por ID y se informa cuántos IDs únicos hay contra el total que declara el sitio.

Muestra el avance desde el principio: página o archivo, porcentaje, año de la acordada, MB y tiempo
que falta (estimado con lo que lleva).

Cuándo frena: si el sitio rechaza (403 o 429) dos veces seguidas aun con sesión nueva, o si diez
pedidos seguidos fallan. Lo que ya bajó queda.

Sin verificar (lo mide --sondear): el formato de la respuesta del listado. Según el script de la página,
cada fila trae fechaCompleta, descripcionTipo, nroDoc, detalle y docId (el ID de descarga). Endpoint no
documentado.
"""
__version__ = "0.2"  # 27/12/2026: el token y el nombre del header salen de las variables del script de la página (var token, var header), no de las meta; el campo del ID se encuentra también cuando el link se arma con una variable (linkDetalle + oObj.docId); un POST redirigido se trata como rechazo y renueva la sesión en vez de seguir la redirección hasta un 404 (la 0.1 falló así en el disco del operador). // 0.1 27/12/2026: primera versión, pedido del operador (bajar todas las acordadas; avance a la vista; grabar por partes y retomar)

import argparse, csv, hashlib, html, http.cookiejar, json, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
BASE = "https://www.csjn.gov.ar"
PAGINA = "/decisiones/acordadas"
DATOS = "/acordadas/data"
DESCARGA = "/documentos/descargar?ID="
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) corpus-csjn/acordadas (investigacion academica)"
SALIDA = RAIZ / "scripts" / "diagnostico" / "acordadas"
RE_ID = re.compile(r"descargar\?ID=(\d+)")
RE_ANIO = re.compile(r"\b(1[89]\d\d|20\d\d)\b")
EXT = {"application/pdf": ".pdf", "application/msword": ".doc", "text/html": ".html", "text/plain": ".txt",
       "application/vnd.openxmlformats-officedocument.wordprocessingml.document": ".docx",
       "application/rtf": ".rtf", "image/tiff": ".tif", "image/jpeg": ".jpg", "image/png": ".png"}


class Rechazo(Exception):
    pass


class SinRedireccionPost(urllib.request.HTTPRedirectHandler):
    """Un POST redirigido es un rechazo (sin token o con la sesión vencida): se corta con el 302."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if req.get_method() == "POST":
            return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


# ── sesión ───────────────────────────────────────────────────────────────────

class Sitio:
    def __init__(self, base, pausa):
        self.base, self.pausa = base.rstrip("/"), pausa
        self.html = ""
        self.nueva()

    def nueva(self):
        """Abre la página como un navegador: cookies, token y campos del formulario."""
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()),
                                              SinRedireccionPost())
        self.op.addheaders = [("User-Agent", UA), ("Accept-Language", "es-AR,es;q=0.9")]
        with self.op.open(self.base + PAGINA, timeout=60) as r:
            self.html = r.read().decode("utf-8", errors="replace")
        self.metas = metas(self.html)
        self.header, self.token = csrf(self.metas, self.html)
        self.form = formulario(self.html)
        self.campo_id = campo_id_en_pagina(self.html)
        time.sleep(self.pausa)

    def listado(self, start, largo, draw):
        cuerpo = {"draw": draw, "start": start, "length": largo,
                  "columns": [{"data": 0, "name": "", "searchable": True, "orderable": False,
                               "search": {"value": "", "regex": False}}],
                  "order": [], "search": {"value": "", "regex": False},
                  "formBusqueda": self.form}
        h = {"Content-Type": "application/json; charset=utf-8", "Accept": "application/json, text/javascript, */*; q=0.01",
             "X-Requested-With": "XMLHttpRequest", "Referer": self.base + PAGINA, "Origin": self.base}
        if self.header and self.token:
            h[self.header] = self.token
        req = urllib.request.Request(self.base + DATOS, data=json.dumps(cuerpo).encode("utf-8"), headers=h, method="POST")
        with self.op.open(req, timeout=120) as r:
            return r.read().decode("utf-8", errors="replace")

    def archivo(self, id_):
        req = urllib.request.Request(self.base + DESCARGA + str(id_), headers={"Referer": self.base + PAGINA})
        with self.op.open(req, timeout=300) as r:
            return r.read(), r.headers.get("Content-Type", ""), r.headers.get("Content-Disposition", "")


def attrs(tag):
    return {k.lower(): html.unescape(v if v is not None else w)
            for k, v, w in re.findall(r'([\w:-]+)\s*=\s*(?:"([^"]*)"|\'([^\']*)\')', tag)}


def metas(pagina):
    res = {}
    for tag in re.findall(r"<meta\b[^>]*>", pagina, re.I):
        a = attrs(tag)
        if "name" in a and "content" in a:
            res[a["name"]] = a["content"]
    return res


def csrf(m, pagina=""):
    """(nombre del header, token). La página de acordadas los trae como variables del script
    (var token = "…"; var header = "X-CSRF-TOKEN";, visto el 27/12/2026); si no, se buscan en las meta
    (_csrf_header y _csrf, lo usual en Spring)."""
    jt = re.search(r"\bvar\s+token\s*=\s*[\"']([^\"']+)[\"']", pagina)
    jh = re.search(r"\bvar\s+header\s*=\s*[\"']([^\"']+)[\"']", pagina)
    if jt and jh:
        return jh.group(1), jt.group(1)
    claves = {k: v for k, v in m.items() if "csrf" in k.lower()}
    header = next((v for k, v in claves.items() if "header" in k.lower()), None)
    token = next((v for k, v in claves.items() if "header" not in k.lower()), None)
    return header, token


def formulario(pagina):
    """Los campos de #principalForm con el valor que trae la página (vacíos si están vacíos)."""
    m = re.search(r"<form\b[^>]*id\s*=\s*[\"']principalForm[\"'][^>]*>(.*?)</form>", pagina, re.I | re.S)
    if not m:
        return {"q": "", "nroDoc": "", "anioDoc": ""}
    campos = {}
    for tag in re.findall(r"<(?:input|select|textarea)\b[^>]*>", m.group(1), re.I):
        a = attrs(tag)
        if a.get("name") and a.get("type", "").lower() not in ("submit", "button", "reset", "image"):
            if a.get("type", "").lower() in ("checkbox", "radio") and "checked" not in tag.lower():
                continue
            campos[a["name"]] = a.get("value", "")
    return campos or {"q": "", "nroDoc": "", "anioDoc": ""}


def campo_id_en_pagina(pagina):
    """Si la página arma el link con algo como 'descargar?ID=' + row.campo, devuelve 'campo'."""
    m = re.search(r"descargar\?ID=['\"]?\s*\+\s*(?:\w+)((?:\.\w+|\[['\"]\w+['\"]\])+)", pagina)
    if not m:
        # la página guarda el comienzo del link en una variable (var linkDetalle = "/documentos/descargar?ID=")
        v = re.search(r"\bvar\s+(\w+)\s*=\s*[\"'][^\"']*descargar\?ID=[\"']", pagina)
        if v:
            m = re.search(r"\b" + v.group(1) + r"\s*\+\s*(?:\w+)((?:\.\w+|\[['\"]\w+['\"]\])+)", pagina)
    if not m:
        return None
    return [p for p in re.split(r"[.\[\]'\"]+", m.group(1)) if p]


def contexto_id(pagina, ancho=250):
    i = pagina.find("descargar?ID=")
    v = re.search(r"\bvar\s+(\w+)\s*=\s*[\"'][^\"']*descargar\?ID=", pagina)
    if v:
        j = pagina.find(v.group(1) + "+", i + 1)
        j = j if j >= 0 else pagina.find(v.group(1) + " +", i + 1)
        i = j if j >= 0 else i
    return pagina[max(0, i - ancho): i + ancho] if i >= 0 else None


# ── respuesta del listado ────────────────────────────────────────────────────

def filas_y_total(texto):
    d = json.loads(texto)
    if isinstance(d, list):
        return d, None, d
    filas = d.get("data", d.get("aaData"))
    if filas is None:
        filas = next((v for v in d.values() if isinstance(v, list)), [])
    total = d.get("recordsFiltered", d.get("recordsTotal", d.get("iTotalDisplayRecords", d.get("iTotalRecords"))))
    return filas, total, d


def id_de_fila(fila, ruta):
    if ruta:
        v = fila
        for p in ruta:
            v = v.get(p) if isinstance(v, dict) else None
        if v is not None and str(v).strip().isdigit():
            return str(v).strip()
    ids = set(RE_ID.findall(json.dumps(fila, ensure_ascii=False)))
    if len(ids) == 1:
        return ids.pop()
    return None


def anio_de_fila(fila):
    t = json.dumps(fila, ensure_ascii=False)
    m = re.search(r"Acordada\s+\d+\s*/\s*(\d{4})", t, re.I)
    if m:
        return m.group(1)
    if isinstance(fila, dict) and fila.get("nroDoc"):
        m = re.search(r"/\s*(\d{4})\b", str(fila["nroDoc"]))
        if m:
            return m.group(1)
    if isinstance(fila, dict):
        for k, v in fila.items():
            if re.search(r"anio|año|fecha", k, re.I):
                m = RE_ANIO.search(str(v))
                if m:
                    return m.group(1)
    return "?"


# ── avance ───────────────────────────────────────────────────────────────────

def num(x, dec=0):
    """Número con punto de miles y coma decimal (5.894 y 50,6)."""
    t = f"{x:,.{dec}f}"
    return t.replace(",", "_").replace(".", ",").replace("_", ".")


def hms(s):
    s = int(max(0, s))
    return f"{s // 3600} h {s % 3600 // 60:02d} min" if s >= 3600 else f"{s // 60} min {s % 60:02d} s"


class Avance:
    def __init__(self, etiqueta, total):
        self.etiqueta, self.total, self.t0, self.hechos = etiqueta, max(total, 1), time.time(), 0
        self.tty = sys.stdout.isatty()
        self.ultimo = 0

    def mostrar(self, k, extra, nuevo=True):
        if nuevo:
            self.hechos += 1
        pasado = time.time() - self.t0
        falta = pasado / self.hechos * (self.total - k) if self.hechos else 0
        linea = (f"[{self.etiqueta}] {num(k)}/{num(self.total)} ({num(100 * k / self.total, 1)} %) · {extra}"
                 f" · lleva {hms(pasado)} · faltan ~{hms(falta)}")
        if self.tty:
            print("\r" + linea.ljust(130), end="", flush=True)
        elif time.time() - self.ultimo > 30 or k == self.total:
            print(linea, flush=True)
            self.ultimo = time.time()

    def fin(self):
        if self.tty:
            print(flush=True)


# ── pedidos con reintentos ───────────────────────────────────────────────────

def pedir(sitio, f, *args):
    """Tres intentos; ante 403/429 renueva la sesión una vez; si sigue rechazando, Rechazo."""
    rechazos = 0
    for intento in range(3):
        try:
            return f(*args)
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308, 401, 403, 419, 429):
                rechazos += 1
                if rechazos >= 2:
                    raise Rechazo(f"el sitio rechaza ({e.code})")
                time.sleep(30 if e.code == 429 else 5)
                sitio.nueva()
                continue
            if e.code >= 500 and intento < 2:
                time.sleep(10 * (intento + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError):
            if intento < 2:
                time.sleep(10 * (intento + 1))
                continue
            raise


# ── etapas ───────────────────────────────────────────────────────────────────

def archivo_pagina(sal, n):
    return sal / "listado" / f"pagina_{n:05d}.json"


def pagina_valida(p):
    try:
        filas, _, _ = filas_y_total(p.read_text(encoding="utf-8"))
        return isinstance(filas, list)
    except Exception:
        return False


def grabar(p, datos):
    tmp = p.with_name(p.name + ".part")
    if isinstance(datos, bytes):
        tmp.write_bytes(datos)
    else:
        tmp.write_text(datos, encoding="utf-8")
    tmp.replace(p)


def etapa_listado(sitio, sal, por_pagina):
    (sal / "listado").mkdir(parents=True, exist_ok=True)
    print("Listado: pido la primera página para saber el total…", flush=True)
    p1 = archivo_pagina(sal, 1)
    texto = pedir(sitio, sitio.listado, 0, por_pagina, 1)
    filas, total, _ = filas_y_total(texto)
    grabar(p1, texto)
    if total is None:
        sys.exit("[FATAL] la respuesta no dice cuántas acordadas hay; corré --sondear y mandá la salida")
    paginas = -(-int(total) // por_pagina)
    print(f"El sitio declara {num(int(total))} acordadas: {num(paginas)} páginas de {por_pagina}.", flush=True)
    av, fallas = Avance("listado", paginas), 0
    av.mostrar(1, f"{len(filas)} filas")
    for n in range(2, paginas + 1):
        p = archivo_pagina(sal, n)
        if p.exists() and pagina_valida(p):
            av.mostrar(n, "ya estaba", nuevo=False)
            continue
        time.sleep(sitio.pausa)
        try:
            texto = pedir(sitio, sitio.listado, (n - 1) * por_pagina, por_pagina, n)
            filas, _, _ = filas_y_total(texto)
            grabar(p, texto)
            fallas = 0
            av.mostrar(n, f"año {anio_de_fila(filas[0]) if filas else '?'}")
        except Rechazo:
            av.fin(); raise
        except Exception as e:
            fallas += 1
            anotar_error(sal, "pagina", n, e)
            if fallas >= 10:
                av.fin(); sys.exit("[FATAL] diez pedidos seguidos fallaron; lo bajado queda. Volvé a correrlo más tarde.")
    av.fin()
    return int(total), paginas


def leer_listado(sal):
    """[(pagina, fila)] de todas las páginas grabadas, en orden."""
    res = []
    for p in sorted((sal / "listado").glob("pagina_*.json")):
        n = int(p.stem.split("_")[1])
        try:
            filas, _, _ = filas_y_total(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        res.extend((n, f) for f in filas)
    return res


def ya_bajado(sal, id_):
    return next((p for p in (sal / "archivos").glob(f"{id_}.*") if not p.name.endswith(".part")), None)


def extension(ctype, disp):
    m = re.search(r"filename\*?=(?:UTF-8'')?\"?([^\";]+)", disp or "", re.I)
    if m and "." in m.group(1):
        return "." + m.group(1).rsplit(".", 1)[1].strip().lower()
    return EXT.get((ctype or "").split(";")[0].strip().lower(), ".bin")


def anotar_error(sal, que, clave, e):
    p = sal / "errores.csv"
    nuevo = not p.exists()
    with p.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["cuando", "que", "clave", "error"])
        w.writerow([datetime.now().isoformat(timespec="seconds"), que, clave, f"{type(e).__name__}: {e}"])


def anotar_descarga(sal, fila):
    p = sal / "descargas.csv"
    nuevo = not p.exists()
    with p.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if nuevo:
            w.writerow(["id", "archivo", "bytes", "sha256", "content_type", "content_disposition", "cuando"])
        w.writerow(fila)


def etapa_archivos(sitio, sal, campo):
    (sal / "archivos").mkdir(parents=True, exist_ok=True)
    filas = leer_listado(sal)
    vistos, cola, sin_id = set(), [], 0
    for n, f in filas:
        id_ = id_de_fila(f, campo)
        if id_ is None:
            sin_id += 1
            continue
        if id_ not in vistos:
            vistos.add(id_)
            cola.append((id_, anio_de_fila(f)))
    print(f"Archivos: {num(len(cola))} IDs únicos en el listado ({num(sin_id)} filas sin ID de descarga).", flush=True)
    av, fallas, mb = Avance("archivos", len(cola)), 0, 0.0
    for k, (id_, anio) in enumerate(cola, 1):
        if ya_bajado(sal, id_):
            av.mostrar(k, f"año {anio} · ya estaba", nuevo=False)
            continue
        time.sleep(sitio.pausa)
        try:
            datos, ctype, disp = pedir(sitio, sitio.archivo, id_)
            if not datos:
                raise ValueError("archivo vacío")
            p = sal / "archivos" / f"{id_}{extension(ctype, disp)}"
            grabar(p, datos)
            anotar_descarga(sal, [id_, p.name, len(datos), hashlib.sha256(datos).hexdigest(), ctype, disp,
                                  datetime.now().isoformat(timespec="seconds")])
            mb += len(datos) / 1e6
            fallas = 0
            av.mostrar(k, f"año {anio} · {num(mb, 1)} MB en esta corrida")
        except Rechazo:
            av.fin(); raise
        except Exception as e:
            fallas += 1
            anotar_error(sal, "archivo", id_, e)
            if fallas >= 10:
                av.fin(); sys.exit("[FATAL] diez pedidos seguidos fallaron; lo bajado queda. Volvé a correrlo más tarde.")
    av.fin()
    return sin_id


def indice(sal, campo, total):
    filas = leer_listado(sal)
    bajados = {}
    if (sal / "descargas.csv").exists():
        for r in csv.DictReader((sal / "descargas.csv").open(encoding="utf-8", newline="")):
            bajados[r["id"]] = r
    vistos, sin_id, faltan = set(), 0, 0
    with (sal / "indice.jsonl.part").open("w", encoding="utf-8") as f:
        for n, fila in filas:
            id_ = id_de_fila(fila, campo)
            if id_ is None:
                sin_id += 1
            elif id_ in vistos:
                continue
            else:
                vistos.add(id_)
            p = ya_bajado(sal, id_) if id_ else None
            if id_ and not p:
                faltan += 1
            d = bajados.get(id_ or "", {})
            f.write(json.dumps({"id": id_, "archivo": p.name if p else None, "bytes": d.get("bytes"),
                                "sha256": d.get("sha256"), "pagina": n, "fila": fila}, ensure_ascii=False) + "\n")
    (sal / "indice.jsonl.part").replace(sal / "indice.jsonl")
    print("\nResumen", flush=True)
    print(f"  el sitio declara:      {total if total is not None else '?'}")
    print(f"  filas en el listado:   {len(filas)}")
    print(f"  IDs únicos:            {len(vistos)}")
    print(f"  filas sin ID:          {sin_id}")
    print(f"  archivos que faltan:   {faltan}" + ("  (volvé a correrlo para reintentar; el motivo está en errores.csv)" if faltan else ""))
    print(f"  carpeta:               {sal}")


def sondear(sitio, sal, por_pagina):
    print("SONDEO (una página del listado y un archivo; no muestra el token)\n")
    print(f"token de seguridad: {'sí' if sitio.token else 'NO'} · header: {sitio.header}")
    print(f"campos del formulario que se mandan: {sitio.form}")
    print(f"campo del ID según la página: {sitio.campo_id}")
    print(f"cómo arma la página el link:\n{contexto_id(sitio.html)}\n")
    try:
        texto = sitio.listado(0, por_pagina, 1)
    except urllib.error.HTTPError as e:
        cuerpo = e.read().decode("utf-8", errors="replace")[:1500]
        sys.exit(f"[listado] HTTP {e.code}\n{cuerpo}")
    print(f"respuesta del listado: {num(len(texto))} caracteres")
    try:
        filas, total, d = filas_y_total(texto)
    except json.JSONDecodeError:
        sys.exit(f"[listado] no es JSON:\n{texto[:1500]}")
    print(f"claves de la respuesta: {list(d.keys()) if isinstance(d, dict) else 'lista'} · total declarado: {total} · filas: {len(filas)}")
    if not filas:
        return
    f0 = filas[0]
    print(f"claves de una fila: {list(f0.keys()) if isinstance(f0, dict) else type(f0).__name__}")
    print(f"primera fila (hasta 1500 caracteres):\n{json.dumps(f0, ensure_ascii=False)[:1500]}\n")
    ids = [id_de_fila(f, sitio.campo_id) for f in filas]
    print(f"ID de descarga detectado en {sum(1 for i in ids if i)} de {len(filas)} filas · primero: {ids[0]} · año: {anio_de_fila(f0)}")
    if ids[0]:
        time.sleep(sitio.pausa)
        datos, ctype, disp = sitio.archivo(ids[0])
        (sal / "sondeo").mkdir(parents=True, exist_ok=True)
        p = sal / "sondeo" / f"{ids[0]}{extension(ctype, disp)}"
        p.write_bytes(datos)
        print(f"archivo de prueba: {num(len(datos))} bytes · tipo {ctype} · nombre del sitio: {disp or '(no dice)'} · empieza con {datos[:8]!r}")
        print(f"grabado en {p}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sondear", action="store_true")
    ap.add_argument("--solo-listado", action="store_true")
    ap.add_argument("--solo-archivos", action="store_true")
    ap.add_argument("--salida", type=Path, default=SALIDA)
    ap.add_argument("--pausa", type=float, default=1.5)
    ap.add_argument("--por-pagina", type=int, default=20)
    ap.add_argument("--base", default=BASE, help=argparse.SUPPRESS)  # para probar contra un sitio falso
    a = ap.parse_args()
    sal = a.salida.resolve()
    sal.mkdir(parents=True, exist_ok=True)
    print(f"descargar_acordadas.py {__version__} · salida: {sal} · pausa {a.pausa} s", flush=True)
    print("Abro la página de acordadas…", flush=True)
    sitio = Sitio(a.base, a.pausa)
    if a.sondear:
        return sondear(sitio, sal, a.por_pagina)
    total = None
    try:
        if not a.solo_archivos:
            total, _ = etapa_listado(sitio, sal, a.por_pagina)
        if not a.solo_listado:
            etapa_archivos(sitio, sal, sitio.campo_id)
    except Rechazo as e:
        print(f"\n[FRENA] {e}. Lo bajado queda; al volver a correrlo retoma.", flush=True)
    except KeyboardInterrupt:
        print("\n[CORTADO] Lo bajado queda; al volver a correrlo retoma.", flush=True)
    if total is None:
        p1 = archivo_pagina(sal, 1)
        if p1.exists():
            try: total = filas_y_total(p1.read_text(encoding="utf-8"))[1]
            except Exception: pass
    indice(sal, sitio.campo_id, total)


if __name__ == "__main__":
    main()
