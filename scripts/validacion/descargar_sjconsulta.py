"""descargar_sjconsulta.py — baja los sumarios de sjconsulta con el registro ENTERO (M66, H241)

Descarga nueva de la base de sumarios de la Secretaría de Jurisprudencia (sjconsulta.csjn.gov.ar) a una
carpeta propia, sin tocar la anterior. Reusa la descarga de cruce_sjconsulta.py (sesión, búsqueda por mes,
paginado, pausa de 1,5 s y reintentos mes → quincenas → semanas); lo que cambia es QUÉ se guarda.

Uso, desde la raíz del repo (la carpeta de salida la crea el script):
  python scripts/validacion/descargar_sjconsulta.py 2006 2026      baja lo que falte y después chequea
  python scripts/validacion/descargar_sjconsulta.py 2005 1863      lo mismo, de lo más nuevo a lo más viejo
  python scripts/validacion/descargar_sjconsulta.py --solo-chequeo  no hace pedidos al sitio
  python scripts/validacion/descargar_sjconsulta.py --inventario    lista los campos que hay en la carpeta
                                                                    (solo nombres, tipos y cantidades)
Opciones: --cache DIR (default scripts/diagnostico/sjconsulta_v04/, gitignoreado) · --viejo DIR (cache v03
con el que se compara; default scripts/diagnostico/sjconsulta/) · --sin-comparar.
Retoma solo: un mes que ya tiene su archivo sj_AAAAMM_crudo.json no se vuelve a pedir.

Meses que el sitio no entrega (v0.4): si falla el mes entero, por quincenas y por semanas, se pide día por día y dentro
del día se saltea el registro roto. Lo que se perdió queda en faltantes.csv, con el día y la cantidad. Para volver a
intentarlo se borra el archivo de ese mes y se corre de nuevo. Mientras rescata muestra un renglón por día (v0.5), con
lo declarado, lo descargado y lo que falta.
Años sin día ni mes (v0.4): muchos fallos viejos tienen por fecha solo el año y el sitio los devuelve en cualquier mes
que se pida. Antes de un año nuevo se comparan el total del año y el de junio; si junio trae el 30 % o más, el año se
pide una sola vez y queda en sj_AAAA00_crudo.json. Un fallo puede aparecer en más de un archivo: al leer se unen por
id_sumario.
Cuándo frena: si el sitio rechaza o pide un captcha, o si tres períodos seguidos no se pudieron bajar.

Qué se guarda (decisión del operador, 8/12/2026: "que baje todo"; el sitio puede cambiar o cerrarse y un
dato que no se tomó ya no se recupera): el registro tal como lo manda el sitio, completo, incluida la capa
funcionarial (quién cargó y modificó cada elemento: código, apellido, nombre, cargo, estado y fechas), como
en la v0.3 de cruce_sjconsulta.py. Cada registro del archivo es
  {"id_sumario": …, "an_origen": …, "crudo": {registro del sitio}}
`an_origen` (cámara de origen y objeto del juicio del expediente del fallo) se resuelve al bajar, porque el
sitio manda el expediente completo una sola vez por respuesta y después solo su id.

Qué NO se guarda (la misma minimización de la v0.3, H221): el CUIL (`nombreUsuario`), el mail y los datos
de la cuenta de cada empleado (`intentos`, `tieneToken`). No sirven a ningún análisis: a la persona ya la
identifican el código y el nombre. Un valor con forma de CUIL bajo una clave de usuario tampoco se guarda.

LA CARPETA ES SOLO LOCAL, como la del cache v03: tiene nombres de empleados y no se versiona, no se publica
y no sale de la máquina del operador. Lo que se publique sale de tablas con columnas elegidas; para eso
están `aplanar` (la vista ordenada de un registro, sin ningún dato de personas) y `sin_personas` (copia de
un registro sin la capa funcionarial).

Candado: antes de devolver una página se revisa que ningún registro traiga una clave de CUIL, mail o
cuenta; si la trae, la descarga de ese mes se corta y no se graba nada.

Chequeo (al terminar, o con --solo-chequeo): recorre la carpeta mes por mes, imprime y guarda en
`chequeo_v04.txt` SOLO cantidades y nombres de campos, nunca valores. (A) lo que no tiene que estar: claves
de CUIL, mail o cuenta, valores con arroba, valores con forma de CUIL. (B) cobertura: meses, sumarios,
fallos, las carátulas contra `caratulaWeb`, cámara de origen, y qué traen los campos que el sondeo del
8/12/2026 vio vacíos. (C) comparación con el cache v03 mes por mes: sumarios de cada lado y campos iguales
en los comunes (responde si el contenido del sitio cambió desde la descarga de H221).

Sin verificar (hipótesis, se miden con el chequeo): que `analisisDocumental.expediente` sea el `id` del
expediente que trae el recibo; que las carátulas coincidan entre sí. Endpoint no documentado.
"""
__version__ = "0.5"  # el rescate día por día muestra un renglón por día (día k de n, declarados, descargados y lo que falta); antes no imprimía nada hasta terminar el mes. No cambia qué se pide, qué se guarda ni qué se anota // 0.4 H245: sentido inverso (2005 1863); rescate por día del mes que el sitio no entrega entero, con lo perdido anotado en faltantes.csv; los años con fechas sin día ni mes se piden una sola vez (sj_AAAA00); frena ante un rechazo o tres períodos seguidos sin bajar (pide cruce_sjconsulta 0.9). La regla de qué se guarda no cambia // 0.3 H241: el chequeo A2 cuenta solo los valores con forma de dirección de mail (la descarga completa dio 5.138 valores con arroba y ninguno era un mail: el catálogo viejo de materias escribe sus temas con arroba adelante, p. ej. "@REGIMEN IMPOSITIVO"); --inventario lista los campos de la carpeta sin valores. La regla de qué se guarda no cambia // 0.2 H241: guarda el registro entero del sitio, con la capa funcionarial y sin CUIL, mail ni datos de cuenta (decisión del operador); archivos sj_AAAAMM_crudo.json en JSON compacto; la lista de campos pasa a ser una vista al leer (aplanar); chequeo mes por mes // 0.1 H241: lista cerrada de campos, sin datos de personas (no llegó a correrse la descarga completa)
import argparse, csv, glob, json, re, sys, time
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx  # noqa: E402  (fuente única de la descarga)

CACHE_V04 = cx.RAIZ / "scripts" / "diagnostico" / "sjconsulta_v04"
SUFIJO = "crudo"

# Lo único que no se guarda: CUIL, mail y datos de la cuenta de cada empleado.
RE_QUITAR = re.compile(r"^(nombreUsuario\w*|e?mail|intentos|tieneToken)$|cuil|password|contrase", re.I)
# La capa funcionarial entera (para armar copias publicables con sin_personas).
RE_USUARIO = re.compile(r"usuario", re.I)
RE_CUIL = re.compile(r"(?<!\d)(?:20|23|24|27)-?\d{8}-?\d(?!\d)")
RE_MAIL = re.compile(r"[^@\s<>\"',;()]+@[^@\s<>\"',;()]+\.[A-Za-z]{2,}")
FORMA_PERSONA = {"apellido", "nombreusuario", "cuil"}

# Campos que el sondeo del 8/12/2026 vio vacíos o nulos: el chequeo informa qué traen.
VACIOS_SUM = ("notas", "referencias", "suplementos", "citasRex", "paginaAlternativa", "alias", "terminos", "votos", "obsMigra")
VACIOS_AN = ("formulas", "recusExcus", "enlaces", "votosSumario", "dictamenesProcuracion", "resolucionOriginarios",
             "tipoAccion", "materia", "dependencia", "dependenciaHija", "formulaDesarrollo", "conOpinion", "alias",
             "observaciones", "comentarios")
MARCAS_AN = {"amicus_curiae": "amicue_curie", "art11_acordada4": "art11Acordada4", "art16_ley48": "articulo16Ley48",
             "audiencia_publica": "audPublica", "cambia_jurisprudencia": "cambiaJurisp",
             "cita_doctrina": "citaDoctrina", "cita_extranjera": "citaExtranjera",
             "sentencia_modelo": "sentenciaModelo", "inconstitucional": "inconstitucional",
             "chequeo_voto": "chequeoVoto"}
NORMA = {"numero": "numeroNorma", "anio": "anioNorma", "articulo": "articulo", "inciso": "inciso",
         "apartado": "apartado", "parrafo": "parrafo", "denominacion": "denominacion", "emisor": "emisor",
         "jurisdiccion": "jurisdiccion", "inconstitucional": "inconstitucional",
         "control_constitucional": "controlConstitucional", "interno": "interno"}

QUITADAS = Counter()   # claves que no se guardaron (se informan al final de la descarga)

def _d(o): return o if isinstance(o, dict) else {}
def _l(o): return o if isinstance(o, list) else []
def _v(o): return o.get("valor") if isinstance(o, dict) else None

def guardar(o, clave=""):
    """Copia del registro del sitio sin CUIL, mail ni datos de cuenta. Todo lo demás queda como viene."""
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            if RE_QUITAR.search(str(k)): QUITADAS[str(k)] += 1
            elif isinstance(v, str) and RE_USUARIO.search(str(k)) and RE_CUIL.fullmatch(v.strip()):
                QUITADAS[f"{k} (valor con forma de CUIL)"] += 1
            else: out[k] = guardar(v, str(k))
        return out
    if isinstance(o, list): return [guardar(x, clave) for x in o]
    return o

def _es_persona(o): return isinstance(o, dict) and any(str(k).lower() in FORMA_PERSONA for k in o)

def sin_personas(o):
    """Copia de un registro SIN la capa funcionarial (ninguna clave `usuario*` ni objeto con forma de persona).
    Para armar lo que sale de la carpeta. No se usa al bajar."""
    if isinstance(o, dict):
        return {k: sin_personas(v) for k, v in o.items()
                if not RE_USUARIO.search(str(k)) and not RE_QUITAR.search(str(k)) and not _es_persona(v)}
    if isinstance(o, list): return [sin_personas(x) for x in o if not _es_persona(x)]
    return o

def claves_quitar(o, ruta=""):
    """Rutas de las claves de CUIL, mail o cuenta que haya en un objeto (para el candado y el chequeo)."""
    if isinstance(o, dict):
        for k, v in o.items():
            r = f"{ruta}.{k}" if ruta else str(k)
            if RE_QUITAR.search(str(k)): yield r
            yield from claves_quitar(v, r)
    elif isinstance(o, list):
        for x in o: yield from claves_quitar(x, ruta + "[]")

def origen(a, expedientes):
    """Cámara de origen y objeto del juicio del expediente del propio fallo.
    El sitio manda el expediente completo la primera vez que aparece en la respuesta y después solo su id,
    así que se busca en el índice de expedientes de toda la página. Hipótesis sin verificar: que
    analisisDocumental.expediente sea ese id; el chequeo informa la cobertura."""
    e = a.get("expediente")
    if not isinstance(e, dict): e = expedientes.get(e)
    if not isinstance(e, dict): return None
    cam, obj = _d(e.get("camara")), _d(e.get("objetoJuicio"))
    return {"camara": cam.get("descripcion"), "camara_abrev": cam.get("abreviatura"), "camara_codigo": cam.get("codigo"),
            "objeto_juicio": obj.get("descripcion"), "anio": e.get("anioExpediente"), "numero": e.get("numeroExpediente")}

def limpiar_pagina(p):
    """Una página cruda → registros para grabar. Arma el índice de expedientes de la página y pasa el candado."""
    expedientes = {}
    def recorrer(o):
        if isinstance(o, dict):
            e = o.get("expediente")
            if isinstance(e, dict) and e.get("id") is not None: expedientes.setdefault(e["id"], e)
            for v in o.values(): recorrer(v)
        elif isinstance(o, list):
            for x in o: recorrer(x)
    recorrer(p)
    regs = [{"id_sumario": _d(x).get("id"), "an_origen": origen(_d(_d(x).get("analisisDocumental")), expedientes),
             "crudo": guardar(x)} for x in p]
    mal = sorted({c for r in regs for c in claves_quitar(r)})
    if mal: raise RuntimeError(f"candado: claves de CUIL, mail o cuenta en el registro {mal}; no se graba")
    return regs

def aplanar(reg):
    """Vista ordenada de un registro grabado: los campos de la v0.3 con sus nombres, más los que la v0.3
    descartaba. No lee ningún dato de personas. Lo que no está acá sigue en reg["crudo"]."""
    r = _d(reg.get("crudo")); a = _d(r.get("analisisDocumental"))
    rec, fd, rx = _d(a.get("reciboEntrada")), _d(a.get("falloDestacado")), _d(a.get("recursoExpediente"))
    sec = _d(rec.get("secretaria"))
    return {
        # --- sumario
        "id_sumario": r.get("id"), "id_fallo": r.get("idFallo"), "tomo": r.get("tomo"), "pagina": r.get("pagina"),
        "pagina_fallo": r.get("paginaFallo"), "anio_fallo": r.get("anioFallo"), "fecha": r.get("fechaString"),
        "orden": r.get("orden"), "autos": r.get("autos"), "caratula_web": r.get("caratulaWeb"),
        "expediente": r.get("numeroExpediente"), "sentencia_arbitraria": r.get("sentenciaArbitraria"),
        "inconstitucional": r.get("inconstitucional"), "holding": r.get("holding"),
        "voces": r.get("voces"), "voces_lista": [_v(_d(x).get("tipoVoz")) for x in _l(r.get("vocesSumario"))],
        "texto": r.get("texto"), "link_documento": r.get("linkDocumento"),
        "documentos": [{"tipo": _d(x).get("tipoDocumento"), "fecha": _d(x).get("fecha"), "link": _d(x).get("link")}
                       for x in _l(r.get("documentosDTO"))],
        "citado_por": [_d(c).get("aliasWeb") for c in _l(r.get("citasRex"))],
        "fecha_carga": r.get("fechaCreacion"), "fecha_modificacion": r.get("fechaModificacion"),
        # --- análisis documental del fallo (se repite en cada sumario del mismo fallo)
        "an_presente": bool(a), "an_id": a.get("id"), "an_destacado": bool(fd),
        "an_destacado_titulo": fd.get("titulo"), "an_destacado_relevancia": fd.get("relevancia"),
        "an_destacado_novedad": fd.get("esNovedad"),
        "an_secretaria": sec.get("descripcion"), "an_secretaria_web": sec.get("descripcionWeb"),
        "an_secretaria_tipo": sec.get("tipo"), "an_fecha_entrada": rec.get("fechaString"),
        "an_fecha_carga": a.get("fechaCreacion"), "an_fecha_modificacion": a.get("fechaModificacion"),
        "an_sentido": _v(a.get("sentidoPronunciamiento")), "an_tipo_recurso": _v(a.get("tipoRecurso")),
        "an_materia": _v(a.get("materiaSecretaria")), "an_materias": [_v(x) for x in _l(a.get("materias"))],
        "an_competencia": _v(a.get("competencia")), "an_remision": _v(a.get("remision")),
        "an_cuestiones_federales": [_v(_d(x).get("tipoCuestionFederal")) for x in _l(a.get("cuestionesFederales"))],
        "an_normas": [{"norma": _v(_d(x).get("norma")), **{k: _d(x).get(src) for k, src in NORMA.items()}}
                      for x in _l(a.get("referenciasNormativas"))],
        "an_voces": [_v(_d(x).get("tipoVoz")) for x in _l(a.get("voces"))],
        "an_votos": [{"tipo": _d(_d(v).get("tipoVoto")).get("descripcion"),
                      "ministros": [_d(x).get("descripcion") for x in _l(_d(v).get("ministros"))],
                      "tipo_publico": _d(_d(v).get("tipoVoto")).get("descripcionPublica"),
                      "pagina": _d(v).get("nroPagina"),
                      "ministros_tipo": [_d(x).get("tipoMinistro") for x in _l(_d(v).get("ministros"))]}
                     for v in _l(a.get("votosAnalisisDocumental"))],
        "an_marcas": {k: a.get(src) for k, src in MARCAS_AN.items()},
        "an_expediente": a.get("identificacionExpediente"),
        "an_recurso": {"clave": rx.get("claveRecurso"), "expediente": rx.get("identificacionExpediente"),
                       "tipo": _d(rx.get("tipoRecurso")).get("descripcion"),
                       "tipo_codigo": _d(rx.get("tipoRecurso")).get("codigo")},
        "an_origen": reg.get("an_origen")}

MAX_SEGUIDOS = 3
PARTE_SIN_MES = 0.30   # parte del año que tiene que traer junio para pedir el año de una vez

def anotar_faltante(cache, periodo, dia, declarados, guardados, error):
    ruta = Path(cache) / "faltantes.csv"
    nuevo = not ruta.exists()
    with ruta.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        if nuevo: w.writerow(["periodo", "dia", "declarados", "guardados", "error", "anotado"])
        w.writerow([periodo, dia, declarados, guardados, error, date.today().isoformat()])

def rescatar_mes(anio, mes, cache):
    """Un mes que el sitio no entrega entero: lo pide día por día, salteando el registro roto, y anota lo perdido."""
    regs, vistos, sin = [], set(), []
    dias = monthrange(anio, mes)[1]
    for dia in range(1, dias + 1):
        f = f"{dia:02d}/{mes:02d}/{anio}"
        paso = f"  {mes:02d}/{anio} día {dia} de {dias}:"
        try: del_dia, total = cx.bajar(f, f, limpiar_pagina, tolerante=True)
        except cx.FALLAS as e:
            if not cx.falla_del_sitio(e): raise          # se cayó la conexión: no se graba un mes a medias
            sin.append((dia, "sin dato", 0, repr(e)))
            print(f"{paso} el sitio no lo entregó ({e!r})", flush=True); continue
        falta = total - len(del_dia)
        print(f"{paso} total declarado {total} · descargados {len(del_dia)}" + (f" · faltan {falta}" if falta > 0 else ""), flush=True)
        if len(del_dia) < total: sin.append((dia, total, len(del_dia), "registros que el sitio no entrega"))
        for x in del_dia:
            if x["id_sumario"] not in vistos: vistos.add(x["id_sumario"]); regs.append(x)
    if sum(s[1] == "sin dato" for s in sin) == dias: raise RuntimeError("el sitio no entregó ningún día del mes")
    cx.grabar(Path(cache) / f"sj_{anio}{mes:02d}_{SUFIJO}.json", regs, None)
    for s in sin: anotar_faltante(cache, f"{anio}{mes:02d}", *s)
    print(f"  {mes:02d}/{anio}: rescatado por día · {len(regs)} sumarios · días con pérdida: {[s[0] for s in sin]}")
    return regs

def sin_mes(anio):
    """True si el sitio devuelve buena parte del año en cualquier mes, porque esos fallos no tienen día ni mes."""
    _, del_anio = cx.buscar(f"01/01/{anio}", f"31/12/{anio}"); time.sleep(cx.PAUSA)
    if not del_anio: return True                         # año sin sumarios: alcanza con un pedido
    _, junio = cx.buscar(f"01/06/{anio}", f"30/06/{anio}"); time.sleep(cx.PAUSA)
    return junio >= PARTE_SIN_MES * del_anio

def bajar_anio(anio, cache):
    """El año entero en un solo archivo, sj_AAAA00."""
    ruta = Path(cache) / f"sj_{anio}00_{SUFIJO}.json"
    try: regs, total = cx.bajar(f"01/01/{anio}", f"31/12/{anio}", limpiar_pagina)
    except cx.Rechazo: raise
    except (*cx.FALLAS, RuntimeError) as e:
        print(f"  {anio}: falló entero ({e!r}); se saltea lo que el sitio no entregue")
        regs, total = cx.bajar(f"01/01/{anio}", f"31/12/{anio}", limpiar_pagina, tolerante=True)
        if total and not regs: raise RuntimeError("el sitio no entregó ningún sumario del año") from e
        if len(regs) < total: anotar_faltante(cache, f"{anio}00", "", total, len(regs), "registros que el sitio no entrega")
    cx.grabar(ruta, regs, None)
    print(f"  {anio} [año entero, fechas sin día ni mes]: total declarado {total} · descargados {len(regs)}")
    return regs

def periodos(desde, hasta):
    """(año, mes) del primero al último año, hacia adelante o hacia atrás, sin los meses que todavía no llegaron."""
    hoy, paso = date.today(), 1 if desde <= hasta else -1
    return [(a, m) for a in range(desde, hasta + paso, paso) for m in range(1, 13)[::paso] if (a, m) <= (hoy.year, hoy.month)]

def descargar_rango(desde, hasta, cache):
    cache = Path(cache)
    fallidos, n, seguidos, enteros, mirados = [], 0, 0, set(), set()
    for anio, mes in periodos(desde, hasta):
        if anio in enteros: continue
        etiqueta = f"{mes:02d}/{anio}"
        try:
            anual = cache / f"sj_{anio}00_{SUFIJO}.json"
            if anual.exists():
                enteros.add(anio); n += len(_json(anual)); print(f"  {anio}: cache {anual.name}"); continue
            if anio not in mirados:
                if not list(cache.glob(f"sj_{anio}??_{SUFIJO}.json")) and sin_mes(anio):
                    etiqueta = str(anio); enteros.add(anio); n += len(bajar_anio(anio, cache)); seguidos = 0; continue
                mirados.add(anio)
            try: regs = cx.cargar_mes(anio, mes, limpiar_pagina=limpiar_pagina, sufijo=SUFIJO, carpeta=cache, indent=None)
            except cx.Rechazo: raise
            except Exception as e:
                if not cx.falla_del_sitio(e) and "incompleto" not in str(e): raise
                regs = rescatar_mes(anio, mes, cache)
            n += len(regs); seguidos = 0
        except cx.Rechazo as e:
            fallidos.append(etiqueta)
            print(f"\nFRENO en {etiqueta}: {e}. Lo bajado queda. No sigas y avisá."); break
        except Exception as e:
            fallidos.append(etiqueta); seguidos += 1
            print(f"  {etiqueta}: NO SE GRABÓ ({e!r})")
            if seguidos >= MAX_SEGUIDOS:
                print(f"\nFRENO: {seguidos} períodos seguidos sin bajar. Lo bajado queda. No sigas y avisá."); break
    print(f"\nDescarga {desde}-{hasta}: {n} sumarios en la carpeta · meses sin grabar: {len(fallidos)} {fallidos}")
    if QUITADAS: print(f"Claves que no se guardaron (nombre: veces): {dict(QUITADAS)}")
    return fallidos

def inventario(cache):
    """Lista cada campo que hay en los registros grabados: ruta, en cuántos registros aparece, tipos y largo
    máximo de las listas. Ningún valor. Lo guarda en inventario_v04.txt."""
    S = defaultdict(lambda: [0, Counter(), 0])
    def recorrer(o, ruta):
        s = S[ruta]; s[0] += 1; s[1][type(o).__name__] += 1
        if isinstance(o, dict):
            for k, v in o.items(): recorrer(v, f"{ruta}.{k}")
        elif isinstance(o, list):
            s[2] = max(s[2], len(o))
            for x in o: recorrer(x, ruta + "[]")
    n = 0
    for mes, ruta in sorted(_archivos(cache, SUFIJO).items()):
        for reg in _json(ruta): recorrer(reg.get("crudo"), "sumario"); n += 1
    lineas = [f"descargar_sjconsulta v{__version__} · inventario de {cache} · {n} sumarios · {len(S)} campos",
              "campo · registros en que aparece · tipos · largo máximo si es lista"]
    lineas += [f"{r} n={s[0]} {dict(s[1])}" + (f" largo max {s[2]}" if "list" in s[1] else "") for r, s in sorted(S.items())]
    destino = Path(cache) / "inventario_v04.txt"
    destino.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"{lineas[0]}\nInventario guardado en {destino}")
    return len(S)

# ---------------------------------------------------------------------------------------------- chequeo

def _textos(o, ruta=""):
    """(ruta, texto) de cada valor de texto de un registro."""
    if isinstance(o, dict):
        for k, v in o.items(): yield from _textos(v, f"{ruta}.{k}" if ruta else str(k))
    elif isinstance(o, list):
        for x in o: yield from _textos(x, ruta + "[]")
    elif isinstance(o, str):
        yield ruta, o

def _archivos(carpeta, sufijo):
    """{AAAAMM: ruta} de una carpeta de cache."""
    out = {}
    for p in sorted(glob.glob(str(Path(carpeta) / f"sj_*_{sufijo}.json"))):
        m = re.search(r"sj_(\d{6})_", Path(p).name)
        if m: out[m.group(1)] = Path(p)
    return out

def _json(p): return json.loads(Path(p).read_text(encoding="utf-8"))

IGUALES = ("tomo", "pagina", "fecha", "expediente", "texto", "voces", "an_secretaria", "an_fecha_entrada",
           "an_sentido", "an_tipo_recurso", "an_materia", "sentencia_arbitraria", "inconstitucional")

def _votos(r): return [(v.get("tipo"), tuple(v.get("ministros") or [])) for v in r.get("an_votos") or []]

def en_tramos(meses):
    """["186712", "186801", …] como tramos seguidos: ["186712 a 199412", "200503"]."""
    n = lambda m: int(m[:4]) * 12 + int(m[4:])
    tramos = []
    for m in meses:
        if tramos and n(m) == n(tramos[-1][1]) + 1: tramos[-1][1] = m
        else: tramos.append([m, m])
    return [a if a == b else f"{a} a {b}" for a, b in tramos]

def chequear(cache, viejo_dir=None):
    """Arma el informe recorriendo la carpeta mes por mes. Solo cantidades y nombres de campos; ningún valor."""
    L = []
    def p(s=""): L.append(s)
    nuevo = _archivos(cache, SUFIJO)
    p(f"descargar_sjconsulta v{__version__} · chequeo de {cache}")
    restos = len(glob.glob(str(Path(cache) / "sj_*_v04.json")))
    if restos: p(f"AVISO: hay {restos} archivos sj_*_v04.json de la v0.1; ya no se usan y se pueden borrar.")
    if not nuevo:
        p(f"No hay archivos sj_*_{SUFIJO}.json en la carpeta."); return L, False
    viejo = _archivos(viejo_dir, "v03") if viejo_dir and Path(viejo_dir).is_dir() else {}

    claves, mail, arroba, cuil, car = Counter(), Counter(), Counter(), Counter(), Counter()
    n_sum, fallos, ids = 0, {}, set()
    vacios = defaultdict(lambda: [0, set()])
    tot, dif_campo, meses_dif = Counter(), Counter(), []
    for mes in sorted(nuevo):
        regs = _json(nuevo[mes]); n_sum += len(regs)
        planos = {}
        ids.update(reg.get("id_sumario") for reg in regs)
        for reg in regs:
            claves.update(claves_quitar(reg))
            for ruta, t in _textos(reg.get("crudo")):
                if "@" in t: (mail if RE_MAIL.search(t) else arroba)[ruta] += 1
                if RE_CUIL.search(t): cuil[ruta] += 1
            c = _d(reg.get("crudo")); a = _d(c.get("analisisDocumental")); f = aplanar(reg)
            planos[f["id_sumario"]] = f
            web = (c.get("caratulaWeb") or "").strip()
            for nombre, otra in (("autos", c.get("autos")), ("caratulaLex", c.get("caratulaLex")),
                                 ("analisis.caratula", a.get("caratula"))):
                otra = (otra or "").strip()
                car[f"{nombre} {'igual' if otra == web else 'vacía' if not otra else 'distinta'}"] += 1
            for k, v in [(k, c.get(k)) for k in VACIOS_SUM] + [("an." + k, a.get(k)) for k in VACIOS_AN]:
                if v in (None, "", [], {}): continue
                vacios[k][0] += 1
                for x in (v if isinstance(v, list) else [v]):
                    if isinstance(x, dict): vacios[k][1].update(map(str, x))
            if f["id_fallo"] not in fallos:
                fallos[f["id_fallo"]] = (str(f["anio_fallo"] or "s/d"), f["an_presente"], bool(f["an_origen"]),
                                         bool(f["an_votos"]), bool(f["an_cuestiones_federales"]), bool(f["an_normas"]))
        if mes in viejo:
            vv = {r["id_sumario"]: r for r in _json(viejo[mes])}
            ambos = set(planos) & set(vv)
            tot["v03"] += len(vv); tot["nueva"] += len(planos); tot["comunes"] += len(ambos)
            tot["solo v03"] += len(set(vv) - set(planos)); tot["solo nueva"] += len(set(planos) - set(vv))
            d = Counter()
            for i in ambos:
                x, y = planos[i], vv[i]
                for campo in IGUALES:
                    if x.get(campo) != y.get(campo): d[campo] += 1
                if _votos(x) != _votos(y): d["an_votos"] += 1
                if (y.get("autos") or "") not in ((x.get("autos") or ""), (x.get("caratula_web") or "")): d["autos"] += 1
            dif_campo.update(d)
            if d or len(planos) != len(vv): meses_dif.append(f"{mes} (v03 {len(vv)}, nueva {len(planos)}, campos {dict(d)})")

    # --- A. lo que no tiene que estar
    p("\nA. Lo que no tiene que estar en la carpeta nueva")
    p(f"  A1. claves de CUIL, mail o cuenta: {sum(claves.values())} {dict(claves) if claves else ''}")
    p(f"  A2. valores con forma de dirección de mail (campo: cuántos): {sum(mail.values())} {dict(mail) if mail else ''}")
    p(f"      valores con arroba que no tienen forma de mail: {sum(arroba.values())} en {len(arroba)} campos"
      " (el catálogo viejo de materias escribe sus temas con una arroba adelante)")
    p(f"  A3. valores con un número con forma de CUIL (campo: cuántos): {sum(cuil.values())} {dict(cuil) if cuil else ''}")
    p("      (A3 puede contar el CUIT de una parte en un texto; se mira en el disco según el campo)")
    limpio = not claves and not mail

    # --- B. cobertura
    p("\nB. Cobertura de la carpeta nueva")
    p(f"  meses {len(nuevo)} ({min(nuevo)} a {max(nuevo)}) · sumarios {n_sum} · fallos {len(fallos)}")
    if len(ids) < n_sum: p(f"  sumarios distintos: {len(ids)} (el resto está en más de un archivo; se unen por id_sumario)")
    y0, m0, y1, m1 = int(min(nuevo)[:4]), int(min(nuevo)[4:]), int(max(nuevo)[:4]), int(max(nuevo)[4:])
    faltan = [f"{y}{m:02d}" for y in range(y0, y1 + 1) for m in range(1, 13)
              if (y0, m0) <= (y, m) <= (y1, m1) and f"{y}{m:02d}" not in nuevo and f"{y}00" not in nuevo]
    ruta_f = Path(cache) / "faltantes.csv"
    if ruta_f.exists():
        with ruta_f.open(encoding="utf-8", newline="") as fh: perdidos = list(csv.DictReader(fh))
        p(f"  días o años con sumarios que el sitio no entregó (faltantes.csv): {len(perdidos)} {sorted({x['periodo'] for x in perdidos})}")
    p(f"  meses que faltan entre el primero y el último: {len(faltan)} {en_tramos(faltan)}")
    p(f"  carátulas contra caratulaWeb, por sumario: {dict(sorted(car.items()))}")
    con_an = [f for f in fallos.values() if f[1]]
    p(f"  fallos con análisis {len(con_an)} · con cámara de origen {sum(f[2] for f in con_an)} · con votos {sum(f[3] for f in con_an)}"
      f" · con cuestiones federales {sum(f[4] for f in con_an)} · con normas {sum(f[5] for f in con_an)}")
    por_anio = defaultdict(lambda: [0, 0])
    for f in con_an: por_anio[f[0]][0] += 1; por_anio[f[0]][1] += f[2]
    p("  cámara de origen por año (con origen/fallos con análisis): " + " · ".join(f"{y} {b}/{a}" for y, (a, b) in sorted(por_anio.items())))
    p("  campos que el sondeo vio vacíos (campo: sumarios que lo traen, claves que trae): "
      + (" · ".join(f"{k}: {n} {sorted(c)}" for k, (n, c) in sorted(vacios.items())) or "ninguno trae nada"))

    # --- C. comparación con el cache v03
    p("\nC. Comparación con el cache v03 (mismo mes en las dos carpetas)")
    if not viejo:
        p("  sin cache v03: no se hizo")
    else:
        solo_v = sorted(set(viejo) - set(nuevo))
        p(f"  meses en las dos {len(set(nuevo) & set(viejo))} · solo en la nueva {len(set(nuevo) - set(viejo))} · solo en la v03 {len(solo_v)} {solo_v[:12]}")
        p(f"  sumarios: {dict(tot)}")
        p(f"  campos distintos en los sumarios comunes (campo: sumarios): {dict(dif_campo) if dif_campo else 'ninguno'}")
        p(f"  meses con alguna diferencia: {len(meses_dif)}")
        for x in meses_dif[:60]: p(f"    {x}")
        if len(meses_dif) > 60: p(f"    … y {len(meses_dif) - 60} más")
    p(f"\nResultado de A: {'BIEN (A1 y A2 en 0)' if limpio else 'REVISAR (A1 o A2 no dan 0)'}"
      + (f" · A3 = {sum(cuil.values())}, se mira aparte" if cuil else ""))
    p("La carpeta tiene nombres de empleados de la Corte: es solo local, como la del cache v03.")
    return L, limpio

def main():
    ap = argparse.ArgumentParser(description="descarga de sjconsulta con el registro entero (M66)")
    ap.add_argument("desde", nargs="?", type=int); ap.add_argument("hasta", nargs="?", type=int)
    ap.add_argument("--cache", default=str(CACHE_V04))
    ap.add_argument("--viejo", default=str(cx.CACHE_DEFAULT))
    ap.add_argument("--solo-chequeo", action="store_true")
    ap.add_argument("--inventario", action="store_true")
    ap.add_argument("--sin-comparar", action="store_true")
    a = ap.parse_args()
    cache = Path(a.cache)
    if a.inventario:
        inventario(cache); return 0
    if not a.solo_chequeo:
        if a.desde is None: ap.error("falta el año inicial (o usar --solo-chequeo)")
        cache.mkdir(parents=True, exist_ok=True)
        print(f"descargar_sjconsulta v{__version__} · {a.desde}-{a.hasta or a.desde} · carpeta {cache}\n")
        descargar_rango(a.desde, a.hasta or a.desde, cache)
    lineas, limpio = chequear(cache, None if a.sin_comparar else a.viejo)
    print("\n" + "\n".join(lineas))
    if cache.is_dir():
        (cache / "chequeo_v04.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
        print(f"\nInforme guardado en {cache / 'chequeo_v04.txt'}")
    return 0 if limpio else 1

if __name__ == "__main__":
    sys.exit(main())
