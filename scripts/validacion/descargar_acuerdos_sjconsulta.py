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

Registro roto: a veces el sitio tiene un fallo dañado y contesta error 5xx en toda página que lo incluya (medido el
29/12/2026: el fallo 34 de los 171 del 12/07/2016). El script corre el comienzo de la página hacia adelante y hacia
atrás para esquivarlo, baja los demás y graba el acuerdo. El hueco queda a la vista en incompletos.json (fecha, total
declarado, bajados y posiciones que faltan) y en el chequeo. Con --rehacer se vuelve a pedir ese acuerdo. Si al
esquivarlo el sitio no contesta ninguna página, no es un registro roto sino una caída, y el acuerdo no se graba.

Avance: mientras baja un acuerdo muestra la página, los fallos y el porcentaje de ese acuerdo. Al terminarlo deja un
renglón con el acuerdo, cuántos van del total y los fallos acumulados de la corrida. Si el sitio falla y se reintenta,
lo dice en el mismo renglón.

Cuándo frena: si el sitio rechaza (401, 403, 429), si contesta algo que no es el listado (un captcha, por ejemplo) o
si tres acuerdos seguidos no se pudieron bajar. Lo ya bajado queda.

LA CARPETA ES SOLO LOCAL: no se versiona ni se publica. Qué sale de ahí y con qué columnas es una decisión aparte.

Sin verificar (se mide con --chequeo después de la primera corrida): qué significa cada campo, cuántos fallos hay por
año y si la fecha de cada fallo coincide siempre con la del acuerdo. Endpoint no documentado: puede cambiar.
"""
__version__ = "0.2"  # H287: esquiva el registro que el sitio no puede entregar y avisa cuando reintenta
import argparse, csv, http.cookiejar, json, sys, time, urllib.error, urllib.parse, urllib.request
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
HOJA = 10             # fallos por página, lo fija el sitio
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


def pagina(op, inicio, intentos=INTENTOS, avisar_reintento=None):
    """Una página del listado del acuerdo abierto en la sesión. Devuelve (registros, total declarado)."""
    for intento in range(intentos):
        if intento and avisar_reintento: avisar_reintento(intento + 1)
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
            if intento == intentos - 1: raise


def esquivar(op, inicio, total):
    """Rodea un registro que el sitio no puede entregar. Devuelve ({posición: registro}, dónde seguir, total declarado).

    La página que empieza en `inicio` da error 5xx. Prueba desde las posiciones siguientes hasta pasar el registro roto
    y después desde las anteriores, para recuperar los que lo preceden en la página. Si no contesta ninguna de las
    anteriores (o, al comienzo de la lista, ninguna de las siguientes), el sitio está caído: vuelve a lanzar el error.
    """
    def probar(j):
        try: return pagina(op, j, intentos=1)
        except urllib.error.HTTPError as e:
            if e.code < 500: raise
            return None
    hallados, sigue = {}, inicio + 1
    while sigue <= inicio + HOJA and (total is None or sigue < total):
        r = probar(sigue)
        if r:
            hallados.update({sigue + k: x for k, x in enumerate(r[0])}); total = r[1]
            break
        sigue += 1
    atras = None
    for j in range(inicio - 1, max(inicio - HOJA, 0) - 1, -1):
        atras = probar(j)
        if atras: hallados.update({j + k: x for k, x in enumerate(atras[0])}); break
    if (inicio and not atras) or total is None: raise RuntimeError("el sitio no contesta ninguna página: no es un registro roto")
    return hallados, max([sigue, *(k + 1 for k in hallados)]), total


def bajar_acuerdo(f, avisar=None):
    """Los fallos del acuerdo de la fecha f. Devuelve (registros, total declarado, posiciones que el sitio no entrega).

    Las posiciones cuentan desde 1. Falla si llegan menos fallos que los declarados por otro motivo que un registro roto.
    """
    op = sesion()
    dia = f"{f:%d/%m/%Y}"
    cx._leer(op, urllib.request.Request(f"{cx.B}/fallos/consultaAcuerdo.html?fecha={urllib.parse.quote(dia, safe='')}",
                                        headers={"Referer": calendario()}), 60, "replace")
    por_pos, rotas, i, total = {}, set(), 0, None
    while total is None or i < total:
        def reintento(n, i=i):
            if avisar: avisar(len(por_pos), total or 0, f" · el sitio falla, reintentando ({n} de {INTENTOS})")
        try:
            p, declarado = pagina(op, i, avisar_reintento=reintento)
            if total is None: total = declarado
            if not p: break
            nuevos, sigue = {i + k: x for k, x in enumerate(p)}, i + len(p)
        except urllib.error.HTTPError as e:
            if e.code < 500: raise
            if avisar: avisar(len(por_pos), total or 0, " · hay un registro roto, lo esquivo")
            nuevos, sigue, total = esquivar(op, i, total)
            rotas |= {k for k in range(i, min(sigue, total)) if k not in nuevos}
        for k, x in nuevos.items(): por_pos.setdefault(k, ds.guardar(x))
        i = sigue
        if avisar: avisar(len(por_pos), total)
    total = total or 0
    regs, vistos = [], set()
    for k in sorted(por_pos):
        x = por_pos[k]
        clave = x.get("idAnalisis") or json.dumps(x, sort_keys=True, ensure_ascii=False)
        if clave not in vistos: vistos.add(clave); regs.append(x)
    if len(regs) + len(rotas) < total: raise RuntimeError(f"incompleto, el sitio declara {total} y entregó {len(regs)}")
    if regs and not any((x.get("fecha") or "").strip() == dia for x in regs):
        raise RuntimeError(f"ningún fallo trae la fecha {dia}: la sesión devolvió otra búsqueda")
    return regs, total, sorted(k + 1 for k in rotas)


def leer_incompletos(carpeta):
    ruta = Path(carpeta) / "incompletos.json"
    return json.loads(ruta.read_text(encoding="utf-8")) if ruta.exists() else {}


def anotar_incompleto(carpeta, f, declarados, bajados, posiciones):
    """Deja al día incompletos.json: suma el acuerdo con huecos o lo saca si esta vez llegó entero."""
    d = leer_incompletos(carpeta); antes = dict(d); d.pop(f.isoformat(), None)
    if posiciones: d[f.isoformat()] = {"declarados": declarados, "bajados": bajados, "posiciones_que_faltan": posiciones}
    if d != antes: cx.grabar(Path(carpeta) / "incompletos.json", d)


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

        def avisar(van, total, nota="", rotulo=rotulo):
            print(f"\r{rotulo}: {van} de {total} fallos ({100 * van // max(total, 1)} %){nota}".ljust(120), end="", flush=True)
        try:
            regs, total, huecos = bajar_acuerdo(f, avisar)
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
        anotar_incompleto(carpeta, f, total, len(regs), huecos)
        estado = f"INCOMPLETO, el sitio no entrega {len(huecos)} de {total}" if huecos else "completo"
        minutos = (time.time() - t0) / 60
        resta = minutos / n * (len(pendientes) - n)   # estimación gruesa: supone acuerdos del mismo tamaño
        print(f"\r{rotulo}: {len(regs)} fallos, {estado} · van {fallos} fallos en {minutos:.0f} min · "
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
    inc = leer_incompletos(carpeta)
    if inc:
        out += [f"Acuerdos con fallos que el sitio no entrega (error 5xx): {len(inc)}"]
        out += [f"  {f}: {d['bajados']} de {d['declarados']}, faltan las posiciones {', '.join(map(str, d['posiciones_que_faltan']))}"
                for f, d in sorted(inc.items())]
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
