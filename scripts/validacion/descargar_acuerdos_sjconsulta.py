"""descargar_acuerdos_sjconsulta.py — baja el listado de fallos de cada acuerdo de la Corte (sjconsulta)

La consulta de acuerdos de la Secretaría de Jurisprudencia (sjconsulta.csjn.gov.ar/sjconsulta/acuerdos/consulta.html)
es un calendario con los días en que hubo acuerdo. Cada día abre el listado de TODOS los fallos firmados ese día, los
publicados en la colección de Fallos y los que no (remisiones, inadmisibles del art. 280, competencias). Es el universo
de lo que la Corte resuelve y no solo lo que elige publicar. El calendario empieza el 03/02/2015.

Qué pide, que es lo mismo que pide el calendario al navegarlo:
  GET acuerdos/verFechasAcuerdos.html          la lista de fechas con acuerdo (JSON, "dd/mm/aaaa")
  GET fallos/consultaAcuerdo.html?fecha=…      abre el acuerdo de ese día en la sesión
  GET fallos/paginarFallos.html?jtStartIndex=N el listado de a 10 fallos (JSON: Result, Records, TotalRecordCount)

Qué NO pide: la búsqueda libre de Fallos completos y el botón "Descargar Acuerdo" (el PDF del acuerdo). Las dos pasan
por la verificación reCAPTCHA del sitio y este script no la saltea. Tampoco pide el análisis ni el PDF de cada fallo.

Uso, desde la raíz del repo (la carpeta de salida la crea el script):
  python scripts/validacion/descargar_acuerdos_sjconsulta.py              baja lo que falte, del acuerdo más nuevo al más viejo
  python scripts/validacion/descargar_acuerdos_sjconsulta.py 2026 2024    solo esos años
  python scripts/validacion/descargar_acuerdos_sjconsulta.py --chequeo    cuenta lo que hay en la carpeta. NO se conecta al sitio
Opciones: --carpeta DIR (default scripts/diagnostico/sjconsulta_acuerdos/, ignorada por git) · --rehacer dd/mm/aaaa
(vuelve a pedir ese acuerdo aunque ya esté).

Qué se guarda: un archivo por acuerdo, ac_AAAAMMDD_crudo.json, con el registro de cada fallo tal como lo manda el sitio
("que baje todo", decisión del operador del 8/12/2026), con las mismas exclusiones que descargar_sjconsulta.py (ninguna
clave de CUIL, mail o cuenta de un empleado, si alguna vez apareciera). El archivo se graba entero o no se graba. La
lista de fechas queda en fechas_acuerdos.json.

Retoma solo: un acuerdo que ya tiene su archivo no se vuelve a pedir. Un acuerdo se graba únicamente si llegaron todos
los fallos que el sitio declara. El que no se pudo bajar queda anotado en faltantes.csv y se reintenta en la corrida
siguiente.

Avance: mientras baja un acuerdo muestra la página, los fallos y el porcentaje de ese acuerdo. Al terminarlo deja un
renglón con el acuerdo, cuántos van del total y los fallos acumulados de la corrida.

Cuándo frena: si el sitio rechaza (401, 403, 429), si contesta algo que no es el listado (un captcha, por ejemplo) o
si tres acuerdos seguidos no se pudieron bajar. Lo ya bajado queda.

LA CARPETA ES SOLO LOCAL: no se versiona ni se publica. Qué sale de ahí y con qué columnas es una decisión aparte.

Sin verificar (se mide con --chequeo después de la primera corrida): qué significa cada campo, cuántos fallos hay por
año y si la fecha de cada fallo coincide siempre con la del acuerdo. Endpoint no documentado: puede cambiar.
"""
__version__ = "0.1"  # H284: primera versión
import argparse, csv, http.cookiejar, json, sys, time, urllib.parse, urllib.request
from collections import Counter
from datetime import date, datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx       # noqa: E402  dirección del sitio, pausa, lectura, rechazo y grabado
import descargar_sjconsulta as ds   # noqa: E402  exclusiones de datos personales

CARPETA = cx.RAIZ / "scripts" / "diagnostico" / "sjconsulta_acuerdos"
MAX_SEGUIDOS = 3
INTENTOS = 3
# Campos de pocos valores distintos: el chequeo muestra sus valores con cantidades. Del resto, solo cuántos traen dato.
CATEGORIAS = ("materiaSecretaria", "inadmisibleCompetencia", "tipoDictamen", "analisisPublico", "tieneVotos",
              "sentenciaArbitraria", "inconstitucional", "digital", "privado", "novedad", "conReferidos")


def a_fecha(s): return datetime.strptime(s.strip(), "%d/%m/%Y").date()
def ruta_acuerdo(carpeta, f): return Path(carpeta) / f"ac_{f:%Y%m%d}_crudo.json"
def calendario(): return f"{cx.B}/acuerdos/consulta.html"


def sesion():
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    op.addheaders = [("User-Agent", cx.UA)]
    return op


def fechas_del_sitio():
    """Las fechas con acuerdo que marca el calendario, de la más nueva a la más vieja."""
    txt = cx._leer(sesion(), urllib.request.Request(
        f"{cx.B}/acuerdos/verFechasAcuerdos.html?cache={int(time.time() * 1000)}",
        headers={"X-Requested-With": "XMLHttpRequest", "Referer": calendario()}), 60)
    try: lista = json.loads(txt)
    except ValueError: raise cx.Rechazo("el sitio no devolvió la lista de fechas de acuerdo") from None
    if not isinstance(lista, list) or not lista: raise cx.Rechazo("la lista de fechas de acuerdo vino vacía o con otra forma")
    return sorted({a_fecha(x) for x in lista}, reverse=True)


def pagina(op, inicio):
    """Una página del listado del acuerdo abierto en la sesión. Devuelve (registros, total declarado)."""
    for intento in range(INTENTOS):
        time.sleep(cx.PAUSA * (1 + 2 * intento))
        try:
            txt = cx._leer(op, urllib.request.Request(
                f"{cx.B}/fallos/paginarFallos.html?jtStartIndex={inicio}&_={int(time.time() * 1000)}",
                headers={"X-Requested-With": "XMLHttpRequest", "Referer": calendario()}), 60)
            try: d = json.loads(txt)
            except ValueError:
                if "captcha" in txt.lower() or "<html" in txt.lower():
                    raise cx.Rechazo("el sitio contestó una página en lugar del listado") from None
                raise
            if not isinstance(d, dict) or d.get("Result") != "OK":
                raise ValueError(f"respuesta sin Result OK: {str(d.get('Message') if isinstance(d, dict) else d)[:80]}")
            return d.get("Records") or [], int(d.get("TotalRecordCount") or 0)
        except cx.FALLAS:
            if intento == INTENTOS - 1: raise


def bajar_acuerdo(f, avisar=None):
    """Todos los fallos del acuerdo de la fecha f. Devuelve (registros, total declarado). Falla si llegan menos."""
    op = sesion()
    dia = f"{f:%d/%m/%Y}"
    cx._leer(op, urllib.request.Request(f"{cx.B}/fallos/consultaAcuerdo.html?fecha={urllib.parse.quote(dia, safe='')}",
                                        headers={"Referer": calendario()}), 60, "replace")
    regs, vistos, i, total = [], set(), 0, None
    while total is None or i < total:
        p, declarado = pagina(op, i)
        if total is None: total = declarado
        if not p: break
        i += len(p)
        for x in p:
            x = ds.guardar(x)
            clave = x.get("idAnalisis") or json.dumps(x, sort_keys=True, ensure_ascii=False)
            if clave not in vistos: vistos.add(clave); regs.append(x)
        if avisar: avisar(len(regs), total)
    total = total or 0
    if len(regs) < total: raise RuntimeError(f"incompleto, el sitio declara {total} y entregó {len(regs)}")
    if regs and not any((x.get("fecha") or "").strip() == dia for x in regs):
        raise RuntimeError(f"ningún fallo trae la fecha {dia}: la sesión devolvió otra búsqueda")
    return regs, total


def anotar_faltante(carpeta, f, error):
    ruta = Path(carpeta) / "faltantes.csv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as h:
        w = csv.writer(h, lineterminator="\n")
        if nuevo: w.writerow(["acuerdo", "error", "anotado"])
        w.writerow([f.isoformat(), error, date.today().isoformat()])


def en_rango(fechas, desde, hasta):
    if desde is None: return fechas
    a, b = sorted((desde, hasta if hasta is not None else desde))
    return [f for f in fechas if a <= f.year <= b]


def descargar(carpeta, desde=None, hasta=None, rehacer=()):
    """Baja los acuerdos que falten, del más nuevo al más viejo. Devuelve los que no se pudieron bajar."""
    carpeta = Path(carpeta); carpeta.mkdir(parents=True, exist_ok=True)
    todas = fechas_del_sitio()
    cx.grabar(carpeta / "fechas_acuerdos.json", [f.isoformat() for f in todas])
    fechas = en_rango(todas, desde, hasta)
    for f in rehacer:
        if ruta_acuerdo(carpeta, f).exists(): ruta_acuerdo(carpeta, f).unlink()
    pendientes = [f for f in fechas if not ruta_acuerdo(carpeta, f).exists()]
    print(f"El calendario tiene {len(todas)} acuerdos, del {todas[-1]:%d/%m/%Y} al {todas[0]:%d/%m/%Y}.")
    print(f"En el rango pedido hay {len(fechas)}. Ya están {len(fechas) - len(pendientes)} y faltan {len(pendientes)}.\n")
    fallidos, seguidos, fallos, t0 = [], 0, 0, time.time()
    for n, f in enumerate(pendientes, 1):
        rotulo = f"  acuerdo {n} de {len(pendientes)} ({100 * n // len(pendientes)} %) · {f:%d/%m/%Y}"

        def avisar(van, total, rotulo=rotulo):
            print(f"\r{rotulo}: {van} de {total} fallos ({100 * van // max(total, 1)} %)   ", end="", flush=True)
        try:
            regs, total = bajar_acuerdo(f, avisar)
        except cx.Rechazo as e:
            print(f"\n\nFRENO: {e}. No sigo pidiendo. Lo ya bajado queda en {carpeta}.")
            anotar_faltante(carpeta, f, f"rechazo: {e}"); fallidos.append(f); break
        except Exception as e:
            print(f"\r{rotulo}: NO SE PUDO BAJAR ({e!r})".ljust(110))
            anotar_faltante(carpeta, f, repr(e)); fallidos.append(f); seguidos += 1
            if seguidos >= MAX_SEGUIDOS:
                print(f"\nFRENO: {MAX_SEGUIDOS} acuerdos seguidos sin bajar. Lo ya bajado queda en {carpeta}."); break
            continue
        seguidos = 0; fallos += len(regs)
        cx.grabar(ruta_acuerdo(carpeta, f), regs, None)
        minutos = (time.time() - t0) / 60
        resta = minutos / n * (len(pendientes) - n)   # estimación gruesa: supone acuerdos del mismo tamaño
        print(f"\r{rotulo}: {len(regs)} fallos, completo · van {fallos} fallos en {minutos:.0f} min · "
              f"faltan unos {resta:.0f} min".ljust(120))
    if ds.QUITADAS: print(f"\nClaves que no se guardaron (nombre: veces): {dict(ds.QUITADAS)}")
    return fallidos


def chequear(carpeta):
    """Cuenta lo que hay en la carpeta sin conectarse al sitio. Devuelve los renglones del informe."""
    carpeta = Path(carpeta)
    archivos = sorted(carpeta.glob("ac_*_crudo.json"))
    out = [f"descargar_acuerdos_sjconsulta v{__version__} · chequeo de {carpeta} · {date.today().isoformat()}", ""]
    if not archivos: return out + ["No hay ningún acuerdo bajado."]
    por_anio, fallos_anio, con_dato, valores, ids, otra_fecha, total = Counter(), Counter(), Counter(), {}, Counter(), 0, 0
    for p in archivos:
        anio, dia = p.name[3:7], f"{p.name[9:11]}/{p.name[7:9]}/{p.name[3:7]}"
        regs = json.loads(p.read_text(encoding="utf-8"))
        por_anio[anio] += 1; fallos_anio[anio] += len(regs); total += len(regs)
        for r in regs:
            ids[r.get("idAnalisis")] += 1
            if (r.get("fecha") or "").strip() != dia: otra_fecha += 1
            for k, v in r.items():
                if v not in (None, "", [], {}): con_dato[k] += 1
                if k in CATEGORIAS: valores.setdefault(k, Counter())[str(v)] += 1
    esperadas = carpeta / "fechas_acuerdos.json"
    if esperadas.exists():
        todas = json.loads(esperadas.read_text(encoding="utf-8"))
        tengo = {f"{p.name[3:7]}-{p.name[7:9]}-{p.name[9:11]}" for p in archivos}
        faltan = sorted(set(todas) - tengo)
        out += [f"Acuerdos del calendario: {len(todas)} · bajados: {len(tengo & set(todas))} · faltan: {len(faltan)}"]
        if faltan: out += ["  faltan: " + ", ".join(faltan[:40]) + (" …" if len(faltan) > 40 else "")]
    out += [f"Fallos en total: {total} · idAnalisis distintos: {len(ids)} · repetidos entre acuerdos: {total - len(ids)}",
            f"Fallos con fecha distinta de la del acuerdo: {otra_fecha}", "", "Por año (acuerdos · fallos):"]
    out += [f"  {a}: {por_anio[a]} · {fallos_anio[a]}" for a in sorted(por_anio, reverse=True)]
    out += ["", "Campos (cuántos fallos traen dato):"]
    out += [f"  {k}: {n} ({100 * n / total:.1f} %)" for k, n in sorted(con_dato.items(), key=lambda x: -x[1])]
    for k in CATEGORIAS:
        if k in valores:
            out += ["", f"Valores de {k}:"] + [f"  {v or '(vacío)'}: {n}" for v, n in valores[k].most_common(40)]
    return out


def main():
    ap = argparse.ArgumentParser(description="listado de fallos de cada acuerdo de la Corte (sjconsulta)")
    ap.add_argument("desde", nargs="?", type=int); ap.add_argument("hasta", nargs="?", type=int)
    ap.add_argument("--carpeta", default=str(CARPETA))
    ap.add_argument("--chequeo", action="store_true")
    ap.add_argument("--rehacer", action="append", default=[], metavar="dd/mm/aaaa")
    a = ap.parse_args()
    print(f"descargar_acuerdos_sjconsulta v{__version__} · carpeta {a.carpeta}\n")
    fallidos = []
    if not a.chequeo:
        try: fallidos = descargar(a.carpeta, a.desde, a.hasta, [a_fecha(x) for x in a.rehacer])
        except cx.Rechazo as e: sys.exit(f"FRENO: {e}")
        print()
    informe = chequear(a.carpeta)
    print("\n".join(informe))
    if Path(a.carpeta).exists(): (Path(a.carpeta) / "chequeo_acuerdos.txt").write_text("\n".join(informe) + "\n", encoding="utf-8")
    if fallidos:
        print(f"\nQuedaron {len(fallidos)} acuerdos sin bajar (faltantes.csv). Corré el mismo comando para reintentarlos.")
        sys.exit(1)


if __name__ == "__main__":
    main()
