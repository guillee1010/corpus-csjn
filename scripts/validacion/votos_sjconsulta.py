"""votos_sjconsulta.py — votos por juez de los tomos 335 y 336, tomados del análisis de cada fallo en sjconsulta (M66)

Las firmas de esos dos tomos son imágenes (B098, B099) y el parser no puede leerlas. El listado de sumarios que
baja descargar_sjconsulta.py trae los votos vacíos en casi todos sus fallos, pero el sitio los entrega si se le
pide el análisis de cada uno:
  GET fallos/abrirAnalisis.html?idAnalisis=N   (N = analisisDocumental.id del listado; devuelve JSON)

Uso, desde la raíz del repo, en este orden:
  python scripts/validacion/votos_sjconsulta.py --plan     qué se va a pedir y qué no. NO se conecta al sitio
  python scripts/validacion/votos_sjconsulta.py --prueba   pide 5 fallos y controla los dos casos conocidos
  python scripts/validacion/votos_sjconsulta.py --bajar    pide todos los que falten (retoma si se cortó)
  python scripts/validacion/votos_sjconsulta.py --tabla    tabla, cobertura y muestra. NO se conecta al sitio
Opciones: --tomos 335 336 (default) · --v04 DIR (descarga de H241) · --carpeta DIR (salida).

Página de cada fallo: la que da el sitio. El índice impreso de cada tomo es el control. Si el tomo está en
output/catalogo/catalogo.csv sale de ahí (335); si no, se lee el índice general del final de cada volumen en corpus/
(336, formato descrito en B099). El índice del 336 no sirve como referencia: medido el 25/12/2026 contra el cuerpo del
tomo, trae dos páginas mal impresas (dice 94 por 694 y 96 por 97) y no ubica cuatro fallos que sí están (244, 261, 539
y 2148). En las seis el sitio tiene razón. Un fallo sin página en el sitio se pide solo si su carátula coincide con una
entrada del índice que quedó sin fallo; los demás se listan y no se piden.

Qué se guarda: la respuesta del sitio con las mismas exclusiones que la descarga de H241 (sin CUIL, mail ni datos
de la cuenta de los empleados, con el mismo candado). LA CARPETA DE SALIDA ES SOLO LOCAL, está ignorada por git y
la respuesta cruda puede traer nombres de empleados y carátulas internas. La tabla usa solo la carátula pública.
Tampoco la tabla se publica ni se versiona mientras no se decida D29.

Cuándo frena: si el sitio rechaza (401, 403, 429), si contesta algo que no es JSON aun con una sesión nueva (un
captcha, por ejemplo) o si fallan 3 fallos seguidos. Lo ya bajado queda.

Cautelas: estos votos los codificó la Secretaría de Jurisprudencia y no el parser, así que no entran en el κ contra
sjconsulta. "mayoria" es la categoría del sitio y no la del corpus, que llama así al voto que encabeza (M67).
CONJUECES es un bloque genérico del sitio, sin nombres ni cantidad. Endpoint no documentado: puede cambiar.
"""
__version__ = "0.3"  # nota contradice_bloques en la tabla y hoja "Para resolver" en la muestra // 0.2: la página de referencia es la del sitio y el índice impreso pasa a ser el control // 0.1: el índice como referencia (solo se corrió --plan)
import argparse, csv, http.cookiejar, json, math, random, re, sys, time, urllib.error, urllib.request
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx       # noqa: E402  dirección del sitio, pausa, nombres y categorías
import descargar_sjconsulta as ds   # noqa: E402  exclusiones de datos personales y candado

RAIZ = cx.RAIZ
CARPETA = RAIZ / "scripts" / "diagnostico" / "sjconsulta_335_336"
CATALOGO = RAIZ / "output" / "catalogo" / "catalogo.csv"
JUECES = RAIZ / "_meta" / "jueces" / "jueces_csjn.csv"
CORPUS = RAIZ / "corpus"
LINK_PDF = cx.B + "/documentos/verDocumentoById.html?idDocumento="

POSICIONES = {"stringMayoria": "mayoria", "stringVoto": "voto", "stringDisidencia": "disidencia",
              "stringDisidenciaParcial": "disid_parcial", "stringAbstencion": "abstencion"}
# Leídos en el sitio por el operador el 25/12/2026.
CONTROLES = {
    (335, 2644): {"CONJUECES": "mayoria", "Fayt": "mayoria", "Petracchi": "voto", "Argibay": "voto",
                  "Lorenzetti": "disidencia", "Maqueda": "disidencia", "Zaffaroni": "disidencia"},
    (336, 1774): {"Lorenzetti": "mayoria", "Highton de Nolasco": "mayoria", "Petracchi": "voto", "Zaffaroni": "voto",
                  "Fayt": "disidencia", "Maqueda": "disid_parcial", "Argibay": "disid_parcial"}}
SIN_VOTOS_CONOCIDO = (335, 942)
MAX_SEGUIDOS = 3
UMBRAL, UMBRAL_DUDA, MARGEN = 0.60, 0.40, 0.15   # parecido de carátulas: acepta, lista como dudoso, distancia al segundo

class Freno(Exception):
    """El sitio dejó de contestar como se espera: no se piden más fallos."""

def entero(v):
    try: return int(str(v).strip())
    except (TypeError, ValueError): return None

def fecha(s):
    """Fecha del sitio (dd/mm/aaaa o '12 de marzo de 2013') como date, o None."""
    m = re.match(r"\s*(\d{1,2})/(\d{1,2})/(\d{4})", s or "")
    try:
        if m: return date(int(m[3]), int(m[2]), int(m[1]))
    except ValueError: return None
    d = cx.fecha(s)
    return d.date() if d else None

# ------------------------------------------------------------------------------- índice impreso

RE_TITULO_INDICE = re.compile(r"\W*[IÍ]ndice\W*", re.I)
RE_CABEZAL = re.compile(r"FALLOS DE LA CORTE SUPREMA|DE JUSTICIA DE LA NACI[OÓ]N")
RE_ENTRADA = re.compile(r"^(.*?)[\s.…]*[\s.…](\d{1,4})$")

def leer_indice_general(texto, tomo):
    """[(página, carátula)] del índice general por carátula que cierra el volumen. Una entrada puede ocupar varias
    líneas y termina en la que cierra con el número de página."""
    lineas = texto.split("\n")
    inicio = [i for i, l in enumerate(lineas) if RE_TITULO_INDICE.fullmatch(l.strip())]
    if not inicio: return []
    out, previo = [], ""
    for l in lineas[inicio[-1] + 1:]:
        s = l.strip()
        if not s or RE_CABEZAL.search(s) or s == str(tomo) or re.fullmatch(r"[A-ZÑ]", s): continue
        if s.isdigit() and not previo: continue           # número de página del propio índice
        m = RE_ENTRADA.match(s)
        if m and not re.search(r"(\bley|\bart\.?|N[°º])$", m[1].strip(), re.I):
            nombre = re.sub(r"\s+", " ", f"{previo} {m[1]}").strip(" .…")
            if nombre: out.append((int(m[2]), nombre))
            previo = ""
        else: previo = f"{previo} {s}".strip()
    return out

def indice(tomo):
    """({página: carátula}, de dónde salió) del índice impreso del tomo."""
    with CATALOGO.open(encoding="utf-8-sig", newline="") as f:
        cat = {int(r["pagina_inicio"]): r["nombres_indice"] for r in csv.DictReader(f) if r["tomo"] == str(tomo)}
    if cat: return cat, "catalogo.csv"
    ref = {}
    for p in sorted(CORPUS.glob(f"LibroVol{tomo}[._-]*.md")):
        ref.update(leer_indice_general(p.read_text(encoding="utf-8"), tomo))
    return ref, "índice general del volumen"

def iniciales(s): return re.findall(r"[A-Z0-9]+", cx.norm_juez(s))

def palabras(s): return {w for w in re.findall(r"[A-Z0-9]+", cx.norm_juez(s)) if len(w) > 2}

def parecido(nombre, ref):
    """[(puntaje, página)] de mayor a menor. Cada palabra pesa más cuanto más rara es en el índice, así "Estado
    Nacional" no alcanza para unir dos carátulas. Puntaje = peso común / peso de la carátula más corta."""
    doc = {p: palabras(n) for p, n in ref.items()}
    df = Counter(w for ws in doc.values() for w in ws)
    peso = lambda ws: sum(math.log((len(doc) + 1) / (df[w] + 0.5)) for w in ws)
    a, out = palabras(nombre), []
    for p, b in doc.items():
        if not b:                                        # carátula de iniciales ("H. C. A")
            ini = iniciales(ref[p])
            out.append((float(len(ini) > 1 and iniciales(nombre)[:len(ini)] == ini), p)); continue
        comun = a & b
        menor = min(peso(a), peso(b))
        out.append((peso(comun) / menor if len(comun) >= 2 and menor > 0 else 0.0, p))
    return sorted(out, key=lambda x: (-x[0], x[1]))

# ------------------------------------------------------------------------------- listado de H241

def leer_listado(v04, tomos):
    """Fallos de esos tomos en la descarga local, uno por id_fallo, más los que no tienen tomo o página y son de los
    mismos años. Devuelve (fallos, cantidad de sumarios sin idFallo de esos tomos)."""
    por_fallo, sin_id = defaultdict(list), 0
    archivos = ds._archivos(v04, ds.SUFIJO)
    if not archivos: sys.exit(f"ERROR: no hay archivos sj_*_{ds.SUFIJO}.json en {v04}")
    for _, ruta in sorted(archivos.items()):
        for reg in ds._json(ruta):
            c = ds._d(reg.get("crudo")); a = ds._d(c.get("analisisDocumental"))
            t, p, f = entero(c.get("tomo")), entero(c.get("pagina")), fecha(c.get("fechaString"))
            if t and p and t not in tomos: continue
            if c.get("idFallo") is None:
                sin_id += t in tomos
                continue
            por_fallo[c["idFallo"]].append({"tomo": t, "pagina": p, "fecha": f, "id_analisis": a.get("id"),
                "caratula": (c.get("caratulaWeb") or "").strip(), "autos": (c.get("autos") or "").strip()})
    fallos = []
    for idf, ss in por_fallo.items():
        unico = lambda k: next(iter(Counter(s[k] for s in ss if s[k]).most_common(1)), (None,))[0]
        fallos.append({"id_fallo": idf, "sumarios": len(ss), **{k: unico(k) for k in ss[0]},
                       "paginas_distintas": len({s["pagina"] for s in ss if s["pagina"]})})
    anios = {f["fecha"].year for f in fallos if f["tomo"] in tomos and f["pagina"] and f["fecha"]}
    return [f for f in fallos if f["tomo"] in tomos or (not f["tomo"] and f["fecha"] and f["fecha"].year in anios)], sin_id

def ubicar(fallos, refs):
    """Le pone a cada fallo `clave` (tomo, página), `candidato` (entrada parecida del índice) y `estado`: pagina (la
    del sitio está en el índice), fuera_indice (el sitio le da una que el índice no trae), caratula, dudoso o fuera
    (sin página en el sitio)."""
    puntajes = lambda f, t: [(s, t, p) for s, p in parecido(f["caratula"] or f["autos"] or "", refs[t])]
    for f in fallos:
        con = f["tomo"] in refs and f["pagina"]
        f["clave"], f["candidato"] = ((f["tomo"], f["pagina"]) if con else None), None
        f["estado"] = "fuera" if not con else "pagina" if f["pagina"] in refs[f["tomo"]] else "fuera_indice"
    libres = {(t, p) for t in refs for p in refs[t]} - {f["clave"] for f in fallos}
    for f in fallos:                                     # entrada del índice que le corresponde, con otra página
        if f["estado"] == "fuera_indice":
            s, t, p = puntajes(f, f["tomo"])[0]
            if s >= UMBRAL: f["candidato"] = (t, p, round(s, 2)); libres.discard((t, p))
    propuestas = []
    for f in fallos:
        if f["clave"]: continue
        cands = sorted((x for t in refs if f["tomo"] in (t, None) for x in puntajes(f, t) if x[1:] in libres),
                       key=lambda x: (-x[0], x[1], x[2]))
        if not cands or cands[0][0] < UMBRAL_DUDA: continue
        s, t, p = cands[0]
        f["candidato"], f["estado"] = (t, p, round(s, 2)), "dudoso"
        if s >= UMBRAL and s - (cands[1][0] if len(cands) > 1 else 0) >= MARGEN: propuestas.append(f)
    veces = Counter(f["candidato"][:2] for f in propuestas)
    for f in propuestas:
        if veces[f["candidato"][:2]] == 1: f["clave"], f["estado"] = f["candidato"][:2], "caratula"
    return fallos

def sin_fallo(ref, t, fallos):
    """Páginas del índice sin fallo del sitio, descontadas las que son otra página de un fallo ya ubicado."""
    vistas = {f["clave"][1] for f in fallos if f["clave"] and f["clave"][0] == t}
    vistas |= {f["candidato"][1] for f in fallos if f["estado"] == "fuera_indice" and f["candidato"] and f["candidato"][0] == t}
    return sorted(set(ref) - vistas)

def preparar(args):
    refs, origen = {}, {}
    for t in args.tomos:
        refs[t], origen[t] = indice(t)
        if not refs[t]: sys.exit(f"ERROR: no se pudo leer el índice del tomo {t}")
    fallos, sin_id = leer_listado(args.v04, set(args.tomos))
    return refs, origen, ubicar(fallos, refs), sin_id

def pedibles(fallos): return sorted((f for f in fallos if f["clave"] and f["id_analisis"]), key=lambda f: (f["clave"], f["id_fallo"]))

def linea(f):
    d = f["fecha"].isoformat() if f["fecha"] else "sin fecha"
    return f"{f['tomo'] or '?'}:{f['pagina'] or 'sin página'} · {d} · {(f['caratula'] or f['autos'] or '')[:80]}"

def informe_plan(refs, origen, fallos, sin_id):
    L = [f"votos_sjconsulta v{__version__} · plan (sin conexión al sitio)"]
    for t, ref in refs.items():
        mios = [f for f in fallos if f["clave"] and f["clave"][0] == t]
        faltan = sin_fallo(ref, t, fallos)
        L += [f"\nTomo {t}: {len(ref)} fallos en el índice ({origen[t]})",
              f"  en el sitio: {len(mios)} · con página del índice {sum(f['estado'] == 'pagina' for f in mios)}"
              f" · con una página que el índice no trae {sum(f['estado'] == 'fuera_indice' for f in mios)}"
              f" · sin página, ubicados por carátula {sum(f['estado'] == 'caratula' for f in mios)}",
              f"  sin idAnalisis, no se pueden pedir: {sum(not f['id_analisis'] for f in mios)}",
              f"  del índice que no aparecen en el sitio: {len(faltan)}"]
        L += [f"    {t}:{p} · {ref[p][:80]}" for p in faltan]
        rep = Counter(f["clave"][1] for f in mios)
        L += [f"  páginas con más de un fallo del sitio: {[p for p, n in sorted(rep.items()) if n > 1]}"]
    def bloque(titulo, fs, extra=lambda f: ""):
        L.append(f"\n{titulo}: {len(fs)}")
        L.extend(f"  {linea(f)}{extra(f)}" for f in fs)
    orden = lambda f: (f["tomo"] or 0, f["pagina"] or 0, str(f["fecha"]))
    def cand(f):
        if not f["candidato"]: return "\n      sin entrada parecida en el índice"
        t, p, s = f["candidato"]
        return f"\n      índice {t}:{p} · {refs[t][p][:80]} (parecido {s})"
    for titulo, estado in (("El sitio les da una página que el índice no trae (se piden)", "fuera_indice"),
                           ("Sin página en el sitio, ubicados por carátula (se piden)", "caratula"),
                           ("Sin página en el sitio, dudosos (no se piden)", "dudoso")):
        bloque(titulo, sorted((f for f in fallos if f["estado"] == estado), key=orden), cand)
    bloque("Sin página en el sitio y sin par en el índice (no se piden)",
           sorted((f for f in fallos if f["estado"] == "fuera"), key=orden))
    L += [f"\nFallos con más de una página entre sus sumarios: {sum(f['paginas_distintas'] > 1 for f in fallos)}",
          f"Sumarios de estos tomos sin idFallo: {sin_id}",
          f"\nPedidos que hacen falta: {len(pedibles(fallos))}"]
    return L

# ------------------------------------------------------------------------------- descarga

def ruta_an(carpeta, ida): return carpeta / f"an_{ida}.json"

class Sitio:
    def __init__(self): self.op = None

    def abrir(self):
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        self.op.addheaders = [("User-Agent", cx.UA)]
        self.op.open(f"{cx.B}/consultaSumarios/consulta.html", timeout=20).read()

    def pedir(self, ida):
        """JSON del análisis. Lanza Freno si el sitio rechaza, u otra excepción si ese fallo no se pudo bajar."""
        ultimo = None
        for intento in range(3):
            time.sleep(cx.PAUSA * (1 + 2 * intento))
            try:
                if self.op is None:
                    self.abrir(); time.sleep(cx.PAUSA)
                req = urllib.request.Request(f"{cx.B}/fallos/abrirAnalisis.html?idAnalisis={ida}", headers={
                    "X-Requested-With": "XMLHttpRequest", "Referer": f"{cx.B}/consultaSumarios/consulta.html"})
                txt = self.op.open(req, timeout=60).read().decode("utf-8")
                if txt.lstrip()[:1] == "<":
                    if "captcha" in txt.lower(): raise Freno("el sitio pide un captcha")
                    self.op = None                       # puede ser una sesión vencida: se abre otra
                    ultimo = Freno("el sitio contesta una página en vez de datos, aun con una sesión nueva")
                    continue
                return json.loads(txt)
            except urllib.error.HTTPError as e:
                if e.code in (401, 403, 429): raise Freno(f"el sitio rechazó el pedido (HTTP {e.code})")
                ultimo = e
            except (ValueError, OSError) as e:           # JSON truncado, corte de conexión, demora
                ultimo = e
        raise ultimo

def nodos(o, clave):
    """Los diccionarios de la respuesta que tienen esa clave, a cualquier profundidad."""
    if isinstance(o, dict):
        if clave in o: yield o
        for v in o.values(): yield from nodos(v, clave)
    elif isinstance(o, list):
        for x in o: yield from nodos(x, clave)

def bajar(fallos, carpeta, sitio=None):
    """Baja los que falten. Devuelve True si terminó y False si frenó."""
    carpeta.mkdir(parents=True, exist_ok=True)
    pend = [f for f in fallos if not ruta_an(carpeta, f["id_analisis"]).exists()]
    print(f"En la carpeta {len(fallos) - len(pend)} · por pedir {len(pend)}")
    sitio, seguidos, mal = sitio or Sitio(), 0, []
    for i, f in enumerate(pend, 1):
        ida, nombre = f["id_analisis"], f"{f['clave'][0]}:{f['clave'][1]}"
        try:
            crudo = sitio.pedir(ida)
            if not any(True for k in POSICIONES for _ in nodos(crudo, k)):
                raise ValueError("la respuesta no tiene ningún campo de votos")
            limpio = ds.guardar(crudo)
            malas = sorted(set(ds.claves_quitar(limpio)))
            if malas: raise Freno(f"candado: quedaron claves de CUIL, mail o cuenta {malas}; no se graba")
            tmp = ruta_an(carpeta, ida).with_suffix(".tmp")
            tmp.write_text(json.dumps({"id_analisis": ida, "id_fallo": f["id_fallo"], "bajado": date.today().isoformat(),
                                       "crudo": limpio}, ensure_ascii=False), encoding="utf-8")
            tmp.replace(ruta_an(carpeta, ida)); seguidos = 0
        except Freno as e:
            print(f"\nFRENO en {nombre}: {e}. Bajados en esta corrida: {i - 1 - len(mal)}. No sigas y avisá.")
            return False
        except Exception as e:
            seguidos += 1; mal.append(nombre)
            print(f"  {nombre}: no se bajó ({e!r})")
            if seguidos >= MAX_SEGUIDOS:
                print(f"\nFRENO: {seguidos} fallos seguidos sin respuesta. Lo bajado queda. No sigas y avisá.")
                return False
        if i % 25 == 0 or i == len(pend): print(f"  {i} de {len(pend)}")
    print(f"Terminado. Sin bajar: {len(mal)} {mal}")
    if ds.QUITADAS: print(f"Claves que no se guardaron (nombre: veces): {dict(ds.QUITADAS)}")
    return True

def leer_an(carpeta, f):
    p = ruta_an(carpeta, f["id_analisis"])
    return ds._json(p) if p.exists() else None

def informe_campos(fallos, carpeta, v04):
    """Nombres de campos de lo bajado, nunca valores: los que el listado no trae, los de personas y los valores con
    forma de mail o de CUIL."""
    claves, persona, sospecha, conocidas = Counter(), Counter(), Counter(), set()
    def recorrer(o, destino):
        if isinstance(o, dict):
            for k, v in o.items(): destino(str(k), v); recorrer(v, destino)
        elif isinstance(o, list):
            for x in o: recorrer(x, destino)
    def anotar(k, v):
        claves[k] += 1
        if ds.RE_USUARIO.search(k) or ds._es_persona(v) or k.lower() in ds.FORMA_PERSONA: persona[k] += 1
    n = 0
    for f in fallos:
        an = leer_an(carpeta, f)
        if not an: continue
        n += 1; recorrer(an["crudo"], anotar)
        for ruta, t in ds._textos(an["crudo"]):
            if ds.RE_MAIL.search(t): sospecha[f"{ruta} (forma de mail)"] += 1
            if ds.RE_CUIL.search(t): sospecha[f"{ruta} (forma de CUIL)"] += 1
    fechas = {f"{f['fecha']:%Y%m}" for f in fallos if f["fecha"]}
    for mes, ruta in ds._archivos(v04, ds.SUFIJO).items():
        if mes in fechas:
            for reg in ds._json(ruta): recorrer(reg.get("crudo"), lambda k, v: conocidas.add(k))
    return [f"\nCampos de lo bajado ({n} respuestas, {len(claves)} nombres distintos)",
            f"  que el listado de H241 no trae: {sorted(set(claves) - conocidas)}",
            f"  de funcionarios (nombre: veces): {dict(sorted(persona.items()))}",
            f"  valores a mirar (campo: veces): {dict(sospecha) or 'ninguno'}"]

# ------------------------------------------------------------------------------- votos

def cargar_jueces():
    with JUECES.open(encoding="utf-8", newline="") as f:
        return [{"nombre": r["nombre_canonico"], "tipo": r["tipo"], "norm": cx.norm_juez(r["nombre_canonico"]),
                 "desde": r["periodo_desde"], "hasta": r["periodo_hasta"]} for r in csv.DictReader(f)]

def en_funciones(j, f):
    d = f.isoformat() if f else None
    return j["tipo"] != "conjuez" and (d is None or ((not j["desde"] or j["desde"] <= d) and (not j["hasta"] or d <= j["hasta"])))

SEPARADOR = re.compile(r"<[^>]+>|[,;/\n·|]|\s[-–—]\s|\s+[yYeE]\s+")
RELLENO = {"DE", "LA", "LAS", "LOS", "EL", "Y", "E", "DR", "DRA", "DRES", "DOCTOR", "DOCTORA", "DOCTORES", "JUEZ",
           "JUEZA", "JUECES", "MINISTRO", "MINISTRA", "MINISTROS", "SENOR", "SENORA", "SENORES"}

def resolver(texto, f, jueces):
    """[(juez, tipo, nota)] de un campo de votos. Busca primero a los titulares en funciones a la fecha del fallo;
    lo que no reconoce queda como viene."""
    out = []
    titulares = [j for j in jueces if j["tipo"] != "conjuez"]
    activos = [j for j in titulares if en_funciones(j, f)]
    primeros = Counter(j["norm"].split()[0] for j in activos)
    for pieza in SEPARADOR.split(texto or ""):
        pieza = re.sub(r"\s+", " ", pieza or "").strip(" .:()")
        if not pieza: continue
        resto, hallados = f" {re.sub(r'[^A-Z ]', ' ', cx.norm_juez(pieza))} ", []
        if "CONJUE" in resto:
            out.append((pieza, "conjueces", "")); continue
        # apellido completo; si no, la primera palabra cuando es de un solo titular en funciones (HIGHTON)
        formas = [(j["norm"], j, "") for j in activos]
        formas += [(j["norm"].split()[0], j, "") for j in activos if primeros[j["norm"].split()[0]] == 1]
        formas += [(j["norm"], j, "fuera_de_periodo") for j in titulares if j not in activos]
        for forma, j, nota in sorted(formas, key=lambda x: (x[2] != "", -len(x[0]))):
            m = re.search(rf"(?<= ){re.escape(forma)}(?= )", resto)
            if m:
                hallados.append((m.start(), j["nombre"], "titular", nota))
                resto = resto[:m.start()] + " " * len(forma) + resto[m.end():]
        sobra = [w for w in resto.split() if w not in RELLENO]
        if not hallados:
            cj = [j for j in jueces if j["tipo"] == "conjuez" and j["norm"] == cx.norm_juez(pieza)]
            out.append((cj[0]["nombre"], "conjuez", "") if len(cj) == 1 else (pieza, "sin_normalizar", "no_reconocido"))
            continue
        out += [(n, t, nota) for _, n, t, nota in sorted(hallados)]
        if sobra: out.append((pieza, "sin_normalizar", "texto_de_mas"))
    return out

def votos(crudo, f, jueces):
    """[{juez, tipo, posicion, nota}] de la respuesta de un fallo. Una fila por juez y posición."""
    filas, vistos = [], set()
    for campo, pos in POSICIONES.items():
        valores = []
        for n in nodos(crudo, campo):
            v = n[campo]
            v = ", ".join(map(str, v)) if isinstance(v, list) else v
            if isinstance(v, str) and v.strip() and v.strip() not in valores: valores.append(v.strip())
        for v in valores:
            for juez, tipo, nota in resolver(v, f, jueces):
                if (juez, pos) in vistos: continue
                vistos.add((juez, pos))
                filas.append({"juez": juez, "tipo": tipo, "posicion": pos, "nota": nota})
    veces = Counter(x["juez"] for x in filas)
    for x in filas:
        if veces[x["juez"]] > 1: x["nota"] = " ".join(filter(None, [x["nota"], "dos_posiciones"]))
    return filas

def votos_bloques(crudo):
    """{juez normalizado: posición} de los votos por bloques, si la respuesta los trae."""
    for n in nodos(crudo, "votosAnalisisDocumental"):
        vs = [{"tipo": ds._d(ds._d(v).get("tipoVoto")).get("descripcion"),
               "ministros": [ds._d(x).get("descripcion") for x in ds._l(ds._d(v).get("ministros"))]}
              for v in ds._l(n["votosAnalisisDocumental"])]
        if any(v["ministros"] for v in vs): return cx.pos_sj(vs)
    return {}

def resumen(filas):
    g = defaultdict(list)
    for x in filas: g[x["posicion"]].append(x["juez"])
    return " · ".join(f"{p}: {', '.join(g[p])}" for p in POSICIONES.values() if g[p]) or "SIN VOTOS"

def probar(fallos, carpeta, v04):
    lista = pedibles(fallos)
    por = defaultdict(list)
    for f in lista: por[f["clave"]].append(f)
    faltan = [k for k in CONTROLES if k not in por]
    if faltan: sys.exit(f"ERROR: los casos de control {faltan} no están entre los que se pueden pedir")
    elegidos = [f for k in [*CONTROLES, SIN_VOTOS_CONOCIDO] for f in por.get(k, [])]
    otros = [f for f in lista if f not in elegidos]
    raros, resto = [f for f in otros if f["estado"] != "pagina"], [f for f in otros if f["estado"] == "pagina"]
    random.Random(42).shuffle(resto)
    elegidos = (elegidos + raros[:1] + resto)[:5]        # uno con página que el índice no trae, si hay
    if not bajar(elegidos, carpeta): return False
    jueces, bien = cargar_jueces(), True
    print()
    for f in elegidos:
        an = leer_an(carpeta, f)
        if not an:
            bien = False; print(f"{f['clave'][0]}:{f['clave'][1]} · NO SE BAJÓ"); continue
        filas = votos(an["crudo"], f["fecha"], jueces)
        esperado, marca = CONTROLES.get(f["clave"]), ""
        if esperado:
            ok = {x["juez"].upper() if x["tipo"] == "conjueces" else x["juez"]: x["posicion"] for x in filas} == esperado
            bien &= ok; marca = "CONTROL BIEN · " if ok else "CONTROL MAL · "
        if any(x["tipo"] == "sin_normalizar" for x in filas): bien = False
        print(f"{f['clave'][0]}:{f['clave'][1]} · {marca}{resumen(filas)}")
        for campo in POSICIONES:
            for v in {str(n[campo]) for n in nodos(an["crudo"], campo) if n[campo]}: print(f"      {campo} = {v}")
    print("\n".join(informe_campos(elegidos, carpeta, v04)))
    print(f"\nPrueba: {'BIEN' if bien else 'REVISAR, no sigas con --bajar'}")
    return bien

# ------------------------------------------------------------------------------- tabla, cobertura y muestra

COLUMNAS = ["tomo", "pagina", "caso_id_canonico", "caratula", "fecha", "juez", "juez_tipo", "posicion", "fuente",
            "pagina_fuente", "id_fallo", "nota"]

def armar(fallos, carpeta):
    """(filas de la tabla, {id_fallo: votos}, control contra los votos por bloques, fallos sin bajar)

    Cuando los campos de votos y los bloques de la misma respuesta no dicen lo mismo, la tabla deja lo que dicen los
    campos y lo marca con la nota contradice_bloques. No se corrige: se resuelve leyendo la firma."""
    jueces, tabla, por_fallo, sin_bajar = cargar_jueces(), [], {}, []
    celdas, distintos = Counter(), {}
    comparten = Counter(f["clave"] for f in pedibles(fallos))
    for f in pedibles(fallos):
        an = leer_an(carpeta, f)
        if not an: sin_bajar.append(f); continue
        filas = por_fallo[f["id_fallo"]] = votos(an["crudo"], f["fecha"], jueces)
        t, p = f["clave"]
        bl, mios = votos_bloques(an["crudo"]), {cx.norm_juez(x["juez"]): x["posicion"] for x in filas if x["tipo"] == "titular"}
        dif = {j for j in set(bl) & set(mios) if mios[j] != bl[j]}
        celdas.update((mios[j], bl[j]) for j in set(bl) & set(mios))
        if dif: distintos[f["id_fallo"]] = " | ".join(f"{j} campo={mios[j]} bloque={bl[j]}" for j in sorted(dif))
        for x in filas:
            nota = " ".join(filter(None, [x["nota"], "pagina_compartida" if comparten[f["clave"]] > 1 else "",
                                         "fuera_del_indice" if f["estado"] == "fuera_indice" else "",
                                         "contradice_bloques" if cx.norm_juez(x["juez"]) in dif else ""]))
            tabla.append({"tomo": t, "pagina": p, "caso_id_canonico": f"{t}_p{p}", "caratula": f["caratula"] or "",
                          "fecha": f["fecha"].isoformat() if f["fecha"] else "", "juez": x["juez"], "juez_tipo": x["tipo"],
                          "posicion": x["posicion"], "fuente": "sjconsulta",
                          "pagina_fuente": "indice_por_caratula" if f["estado"] == "caratula" else "sitio",
                          "id_fallo": f["id_fallo"], "nota": nota})
    return tabla, por_fallo, (celdas, distintos), sin_bajar

def elegir_muestra(fallos, por_fallo, n=20):
    """n fallos para leer contra la firma, siempre los mismos: los controles, los de categorías poco frecuentes,
    otros divididos y cuatro sin votos separados. Reparte entre los tomos."""
    cands = [f for f in pedibles(fallos) if por_fallo.get(f["id_fallo"])]
    random.Random(42).shuffle(cands)
    tiene = lambda f, *ps: any(x["posicion"] in ps for x in por_fallo[f["id_fallo"]])
    elegidos = [f for f in cands if f["clave"] in CONTROLES]
    def sumar(cuantos, cond):
        grupos = defaultdict(list)
        for f in cands:
            if f not in elegidos and cond(f): grupos[f["clave"][0]].append(f)
        while cuantos > 0 and any(grupos.values()):
            for t in sorted(grupos):
                if grupos[t] and cuantos > 0: elegidos.append(grupos[t].pop()); cuantos -= 1
    sumar(4, lambda f: tiene(f, "disid_parcial"))
    sumar(3, lambda f: tiene(f, "abstencion"))
    sumar(4, lambda f: not tiene(f, "voto", "disidencia", "disid_parcial"))
    sumar(n - len(elegidos), lambda f: tiene(f, "disidencia"))
    sumar(n - len(elegidos), lambda f: True)
    return sorted(elegidos[:n], key=lambda f: f["clave"])

def guardar_muestra(elegidos, por_fallo, resolver_, destino):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font
    wb = Workbook()
    def hoja(ws, fs, motivo=None):
        ws.append(["Fallo", "Fecha", "Carátula", *POSICIONES.values(), "PDF", "¿Coincide con la firma?", "Qué dice la firma",
                   *(["Motivo"] if motivo else [])])
        for f in fs:
            g = defaultdict(list)
            for x in por_fallo[f["id_fallo"]]: g[x["posicion"]].append(x["juez"])
            ws.append([f"{f['clave'][0]}:{f['clave'][1]}", f["fecha"].strftime("%d/%m/%Y") if f["fecha"] else "", f["caratula"] or "",
                       *[", ".join(g[p]) for p in POSICIONES.values()], "abrir el fallo", "", "", *([motivo[f["id_fallo"]]] if motivo else [])])
            c = ws.cell(ws.max_row, 4 + len(POSICIONES)); c.hyperlink = f"{LINK_PDF}{f['id_fallo']}"; c.style = "Hyperlink"
        for c in ws[1]: c.font = Font(bold=True)
        for letra, ancho in zip("ABCDEFGHIJKL", (11, 12, 45, 28, 24, 28, 24, 24, 15, 24, 40, 55)): ws.column_dimensions[letra].width = ancho
        for fila in ws.iter_rows():
            for c in fila: c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes = "B2"
    ws = wb.active; ws.title = "Lectura"; hoja(ws, elegidos)
    fs, motivo = resolver_
    if fs: hoja(wb.create_sheet("Para resolver"), fs, motivo)
    wb.save(destino)

def informe_cobertura(refs, fallos, tabla, por_fallo, control, sin_bajar, jueces):
    L = [f"votos_sjconsulta v{__version__} · cobertura"]
    clave = {f["id_fallo"]: f for f in fallos}
    for t, ref in refs.items():
        mios = {f["clave"][1]: f for f in fallos if f["clave"] and f["clave"][0] == t}
        con = {clave[i]["clave"][1] for i, v in por_fallo.items() if v and clave[i]["clave"][0] == t}
        vacios = {clave[i]["clave"][1] for i, v in por_fallo.items() if not v and clave[i]["clave"][0] == t} - con
        L.append(f"\nTomo {t}: fallos en el sitio {len(mios)} · en el índice {len(ref)} · con votos {len(con)} ({len(con) / max(len(mios), 1):.1%})")
        for titulo, ps in (("del índice que no aparecen en el sitio", sin_fallo(ref, t, fallos)),
                           ("del sitio con una página que el índice no trae", [p for p, f in mios.items() if f["estado"] == "fuera_indice"]),
                           ("sin idAnalisis", [p for p, f in mios.items() if not f["id_analisis"]]),
                           ("sin bajar todavía", {f["clave"][1] for f in sin_bajar if f["clave"][0] == t}),
                           ("el sitio no trae votos", vacios)):
            L.append(f"  {titulo}: {len(ps)}")
            L.extend(f"    {t}:{p} · {(mios[p]['caratula'] if p in mios else ref[p])[:80]}" for p in sorted(ps))
    L.append(f"\nFilas de la tabla: {len(tabla)} · posiciones {dict(Counter(x['posicion'] for x in tabla))}")
    L.append(f"  por tipo de juez: {dict(Counter(x['juez_tipo'] for x in tabla))}")
    notas = [x for x in tabla if x["nota"] not in ("", "fuera_del_indice")]
    L.append(f"  filas con nota: {len(notas)}")
    L.extend(f"    {x['tomo']}:{x['pagina']} · {x['juez']} · {x['posicion']} · {x['nota']}" for x in notas)
    cortos = []
    for i, v in por_fallo.items():
        firman = {x["juez"] for x in v if x["posicion"] != "abstencion"}
        tribunal = sum(j["tipo"] == "titular" and en_funciones(j, clave[i]["fecha"]) for j in jueces)
        if v and not any(x["tipo"] == "conjueces" for x in v) and len(firman) < tribunal // 2 + 1:
            cortos.append((clave[i]["clave"], f"{clave[i]['clave'][0]}:{clave[i]['clave'][1]} · {resumen(v)}"))
    L.append(f"\nCon menos jueces que la mayoría del tribunal y sin CONJUECES, posible carga incompleta: {len(cortos)}")
    L.extend(f"  {s}" for _, s in sorted(cortos))
    celdas, distintos = control
    n, ok = sum(celdas.values()), sum(v for (a, b), v in celdas.items() if a == b)
    L.append(f"\nControl interno contra los votos por bloques de la misma respuesta: {ok} de {n} posiciones iguales")
    L.extend(f"  {clave[i]['clave'][0]}:{clave[i]['clave'][1]} · {d}" for i, d in sorted(distintos.items(), key=lambda x: clave[x[0]]["clave"]))
    return L

def escribir(ruta, lineas):
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print("\n".join(lineas)); print(f"\nGuardado en {ruta}")

def main(argv=None):
    ap = argparse.ArgumentParser(description="votos por juez de los tomos 335 y 336 desde sjconsulta (M66)")
    paso = ap.add_mutually_exclusive_group(required=True)
    for p in ("plan", "prueba", "bajar", "tabla"): paso.add_argument(f"--{p}", action="store_true")
    ap.add_argument("--tomos", nargs="+", type=int, default=[335, 336])
    ap.add_argument("--v04", type=Path, default=ds.CACHE_V04)
    ap.add_argument("--carpeta", type=Path, default=CARPETA)
    a = ap.parse_args(argv)
    refs, origen, fallos, sin_id = preparar(a)
    a.carpeta.mkdir(parents=True, exist_ok=True)
    if a.plan:
        escribir(a.carpeta / "plan.txt", informe_plan(refs, origen, fallos, sin_id)); return 0
    if a.prueba: return 0 if probar(fallos, a.carpeta, a.v04) else 1
    if a.bajar: return 0 if bajar(pedibles(fallos), a.carpeta) else 1
    tabla, por_fallo, control, sin_bajar = armar(fallos, a.carpeta)
    if not por_fallo: sys.exit("ERROR: todavía no hay nada bajado")
    with (a.carpeta / "votos_335_336.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS, lineterminator="\n"); w.writeheader(); w.writerows(tabla)
    L = informe_cobertura(refs, fallos, tabla, por_fallo, control, sin_bajar, cargar_jueces())
    escribir(a.carpeta / "cobertura.txt", L + informe_campos(pedibles(fallos), a.carpeta, a.v04))
    muestra = elegir_muestra(fallos, por_fallo)
    motivo = {f["id_fallo"]: "el sitio no trae votos" for f in pedibles(fallos) if por_fallo.get(f["id_fallo"]) == []}
    motivo.update({i: f"el sitio se contradice: {d}" for i, d in control[1].items()})
    pend = [f for f in pedibles(fallos) if f["id_fallo"] in motivo]
    guardar_muestra(muestra, por_fallo, (pend, motivo), a.carpeta / "muestra_20.xlsx")
    print(f"Tabla: votos_335_336.csv · muestra de {len(muestra)} fallos: muestra_20.xlsx")
    return 0

if __name__ == "__main__":
    sys.exit(main())
