"""descargar_sjconsulta.py — baja los sumarios de sjconsulta SIN datos de personas (M66, H241)

Descarga nueva de la base de sumarios de la Secretaría de Jurisprudencia (sjconsulta.csjn.gov.ar) a una
carpeta propia, sin tocar la anterior. Reusa la descarga de cruce_sjconsulta.py (sesión, búsqueda por mes,
paginado, pausa de 1,5 s y reintentos mes → quincenas → semanas); lo que cambia es QUÉ se guarda.

Uso, desde la raíz del repo (la carpeta de salida la crea el script):
  python scripts/validacion/descargar_sjconsulta.py 2006 2026      baja lo que falte y después chequea
  python scripts/validacion/descargar_sjconsulta.py --solo-chequeo  no hace pedidos al sitio
Opciones: --cache DIR (default scripts/diagnostico/sjconsulta_v04/, gitignoreado) · --viejo DIR (cache v03
con el que se compara; default scripts/diagnostico/sjconsulta/) · --sin-comparar.
Retoma solo: un mes que ya tiene su archivo sj_AAAAMM_v04.json no se vuelve a pedir.

Qué se guarda (decisión del operador, 8/12/2026): una LISTA CERRADA de campos, la de la v0.3 más los que
la v0.3 descartaba (cuestiones federales, referencias normativas, materias, competencia, remisión, voces del
análisis, marcas del análisis, página y tipo público de cada voto, cámara de origen y objeto del juicio del
expediente del fallo). Dos carátulas, `autos` y `caratula_web`, para medir si difieren.

Qué NO se guarda, en ningún nivel: los datos de las personas que cargan y modifican los registros (claves
`usuario*`, `codigoUsuario`; el sitio manda apellido, nombre, cargo, mail y CUIL), las demás carátulas, la
lista de expedientes del recibo de entrada (salvo cámara y objeto del expediente del propio fallo, sin
carátula) y los campos de texto libre de observaciones y comentarios.

Excepción a la lista cerrada, declarada: los campos que en el sondeo del 8/12/2026 (40 registros de 03/2025)
vinieron vacíos y cuya forma no se conoce (SIN_MAPEAR_*) se guardan bajo `sin_mapear` con una copia saneada,
que descarta cualquier clave de persona, de carátula o de texto libre. El chequeo informa qué claves trae
cada uno (solo nombres) para pasarlos a la lista cerrada en la versión siguiente.

Candado: antes de devolver una página se revisa que ningún registro limpio tenga una clave de persona; si
la tiene, la descarga de ese mes se corta y no se graba nada.

Chequeo (al terminar, o con --solo-chequeo): imprime y guarda en `chequeo_v04.txt` SOLO cantidades y nombres
de campos, nunca valores. (A) datos de personas en la carpeta nueva: claves prohibidas, valores con arroba,
números con forma de CUIL y, si está el cache v03, códigos de usuario y pares apellido + nombre tomados de
ahí. (B) cobertura: meses, sumarios, fallos, `autos` contra `caratula_web`, cámara de origen, `sin_mapear`.
(C) comparación con el cache v03 mes por mes: sumarios de cada lado y campos iguales en los comunes.

Sin verificar (hipótesis, se miden con el chequeo): que `analisisDocumental.expediente` sea el `id` del
expediente que trae el recibo; que `autos` y `caratula_web` coincidan. Endpoint no documentado.
"""
__version__ = "0.1"  # H241: primera versión
import argparse, glob, json, re, sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx  # noqa: E402  (fuente única de la descarga)

CACHE_V04 = cx.RAIZ / "scripts" / "diagnostico" / "sjconsulta_v04"
SUFIJO = "v04"

# Claves que identifican personas. Se usa para el candado, para sanear `sin_mapear` y para el chequeo.
RE_PERSONA = re.compile(r"usuario|mail|apellido|^nombre|cuil|token|intentos", re.I)
# Además, en la copia saneada de `sin_mapear` no entran carátulas ni texto libre.
RE_FUERA = re.compile(RE_PERSONA.pattern + r"|caratula|^autos$|observac|comentari|^obs", re.I)
RE_CUIL = re.compile(r"(?<!\d)(?:20|23|24|27)-?\d{8}-?\d(?!\d)")

# Campos que el sondeo vio vacíos o nulos: forma desconocida, van a `sin_mapear` saneados.
SIN_MAPEAR_SUM = ("notas", "referencias", "suplementos", "paginaAlternativa", "alias", "terminos", "votos")
SIN_MAPEAR_AN = ("formulas", "recusExcus", "enlaces", "votosSumario", "dictamenesProcuracion",
                 "resolucionOriginarios", "tipoAccion", "materia", "dependencia", "dependenciaHija",
                 "formulaDesarrollo", "conOpinion", "alias")
MARCAS_AN = {"amicus_curiae": "amicue_curie", "art11_acordada4": "art11Acordada4", "art16_ley48": "articulo16Ley48",
             "audiencia_publica": "audPublica", "cambia_jurisprudencia": "cambiaJurisp",
             "cita_doctrina": "citaDoctrina", "cita_extranjera": "citaExtranjera",
             "sentencia_modelo": "sentenciaModelo", "inconstitucional": "inconstitucional",
             "chequeo_voto": "chequeoVoto"}
NORMA = {"numero": "numeroNorma", "anio": "anioNorma", "articulo": "articulo", "inciso": "inciso",
         "apartado": "apartado", "parrafo": "parrafo", "denominacion": "denominacion", "emisor": "emisor",
         "jurisdiccion": "jurisdiccion", "inconstitucional": "inconstitucional",
         "control_constitucional": "controlConstitucional", "interno": "interno"}

DESCARTADAS = Counter()   # claves que la copia saneada dejó afuera (se informan al final de la descarga)

def _d(o): return o if isinstance(o, dict) else {}
def _l(o): return o if isinstance(o, list) else []
def _v(o): return o.get("valor") if isinstance(o, dict) else None

def sanear(o):
    """Copia de un campo de forma desconocida, sin claves de persona, de carátula ni de texto libre."""
    if isinstance(o, dict):
        out = {}
        for k, v in o.items():
            if RE_FUERA.search(str(k)): DESCARTADAS[str(k)] += 1
            else: out[k] = sanear(v)
        return out
    if isinstance(o, list): return [sanear(x) for x in o]
    return o

def claves_persona(o, ruta=""):
    """Rutas de las claves de persona que haya en un objeto (para el candado y el chequeo)."""
    if isinstance(o, dict):
        for k, v in o.items():
            r = f"{ruta}.{k}" if ruta else str(k)
            if RE_PERSONA.search(str(k)): yield r
            yield from claves_persona(v, r)
    elif isinstance(o, list):
        for x in o: yield from claves_persona(x, ruta + "[]")

def origen(a, expedientes):
    """Cámara de origen y objeto del juicio del expediente del propio fallo, sin carátula.
    El sitio manda el expediente completo la primera vez que aparece en la respuesta y después solo su id,
    así que se busca en el índice de expedientes de toda la página. Hipótesis sin verificar: que
    analisisDocumental.expediente sea ese id; el chequeo informa la cobertura."""
    e = a.get("expediente")
    if not isinstance(e, dict): e = expedientes.get(e)
    if not isinstance(e, dict): return None
    cam, obj = _d(e.get("camara")), _d(e.get("objetoJuicio"))
    return {"camara": cam.get("descripcion"), "camara_abrev": cam.get("abreviatura"), "camara_codigo": cam.get("codigo"),
            "objeto_juicio": obj.get("descripcion"), "anio": e.get("anioExpediente"), "numero": e.get("numeroExpediente")}

def limpiar_v04(r, expedientes=None):
    """Un registro crudo del sitio → lista cerrada de campos. Ningún dato de personas."""
    a = _d(r.get("analisisDocumental"))
    rec, fd, rx = _d(a.get("reciboEntrada")), _d(a.get("falloDestacado")), _d(a.get("recursoExpediente"))
    sec = _d(rec.get("secretaria"))
    sin = {k: sanear(r[k]) for k in SIN_MAPEAR_SUM if r.get(k) not in (None, "", [], {})}
    sin.update({f"an.{k}": sanear(a[k]) for k in SIN_MAPEAR_AN if a.get(k) not in (None, "", [], {})})
    return {
        # --- sumario (los nombres de la v0.3 se conservan)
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
        # --- análisis documental del fallo (se repite en cada sumario del mismo fallo)
        "an_presente": bool(a), "an_id": a.get("id"), "an_destacado": bool(fd),
        "an_destacado_titulo": fd.get("titulo"), "an_destacado_relevancia": fd.get("relevancia"),
        "an_destacado_novedad": fd.get("esNovedad"),
        "an_secretaria": sec.get("descripcion"), "an_secretaria_web": sec.get("descripcionWeb"),
        "an_secretaria_tipo": sec.get("tipo"), "an_fecha_entrada": rec.get("fechaString"),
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
        "an_origen": origen(a, expedientes or {}),
        "sin_mapear": sin}

def limpiar_pagina(p):
    """Limpia una página cruda. Arma antes el índice de expedientes de la página y, al final, pasa el candado."""
    expedientes = {}
    def recorrer(o):
        if isinstance(o, dict):
            e = o.get("expediente")
            if isinstance(e, dict) and e.get("id") is not None: expedientes.setdefault(e["id"], e)
            for v in o.values(): recorrer(v)
        elif isinstance(o, list):
            for x in o: recorrer(x)
    recorrer(p)
    limpios = [limpiar_v04(x, expedientes) for x in p]
    mal = sorted({c for x in limpios for c in claves_persona(x)})
    if mal: raise RuntimeError(f"candado: claves de persona en el registro limpio {mal}; no se graba")
    return limpios

def descargar_rango(desde, hasta, cache):
    hoy, fallidos, n = date.today(), [], 0
    for anio in range(desde, hasta + 1):
        for mes in range(1, 13):
            if (anio, mes) > (hoy.year, hoy.month): break
            try:
                n += len(cx.cargar_mes(anio, mes, limpiar_pagina=limpiar_pagina, sufijo=SUFIJO, carpeta=cache))
            except Exception as e:
                fallidos.append(f"{mes:02d}/{anio}")
                print(f"  {mes:02d}/{anio}: NO SE GRABÓ ({e!r})")
    print(f"\nDescarga {desde}-{hasta}: {n} sumarios en la carpeta · meses sin grabar: {len(fallidos)} {fallidos}")
    if DESCARTADAS:
        print(f"Claves que la copia saneada de sin_mapear dejó afuera (nombre: veces): {dict(DESCARTADAS)}")
    return fallidos

# ---------------------------------------------------------------------------------------------- chequeo

def _textos(o, ruta=""):
    """(ruta, texto) de cada valor de texto de un registro."""
    if isinstance(o, dict):
        for k, v in o.items(): yield from _textos(v, f"{ruta}.{k}" if ruta else str(k))
    elif isinstance(o, list):
        for x in o: yield from _textos(x, ruta + "[]")
    elif isinstance(o, str):
        yield ruta, o

def _leer(carpeta, sufijo):
    """{AAAAMM: registros} de una carpeta de cache."""
    out = {}
    for p in sorted(glob.glob(str(Path(carpeta) / f"sj_*_{sufijo}.json"))):
        m = re.search(r"sj_(\d{6})_", Path(p).name)
        if m: out[m.group(1)] = json.loads(Path(p).read_text(encoding="utf-8"))
    return out

def personas_del_viejo(viejo):
    """Códigos de usuario y pares (apellido, nombre) de la capa funcionarial del cache v03. Solo en memoria."""
    codigos, pares = set(), set()
    def recorrer(o, clave=""):
        if isinstance(o, dict):
            if o.get("apellido") and o.get("nombre"):
                pares.add((str(o["apellido"]).strip().upper(), str(o["nombre"]).strip().upper()))
            if isinstance(o.get("codigo"), str) and "apellido" in o: codigos.add(o["codigo"].strip())
            for k, v in o.items(): recorrer(v, k)
        elif isinstance(o, list):
            for x in o: recorrer(x, clave)
        elif isinstance(o, str) and re.search("usuario", clave, re.I):
            codigos.add(o.strip())
    for regs in viejo.values():
        for r in regs: recorrer(r.get("funcionarial"))
    # los muy cortos y los que son solo dígitos darían coincidencias casuales (un número de ley, por ejemplo)
    codigos = {c for c in codigos if len(c) >= 4 and not c.isdigit()}
    pares = {(a, n) for a, n in pares if len(a) >= 3 and len(n) >= 3}
    return codigos, pares

IGUALES = ("tomo", "pagina", "fecha", "expediente", "texto", "voces", "an_secretaria", "an_fecha_entrada",
           "an_sentido", "an_tipo_recurso", "an_materia", "sentencia_arbitraria", "inconstitucional")

def _votos(r): return [(v.get("tipo"), tuple(v.get("ministros") or [])) for v in r.get("an_votos") or []]

def chequear(cache, viejo_dir=None):
    """Arma el informe. Solo cantidades y nombres de campos; ningún valor."""
    L = []
    def p(s=""): L.append(s)
    nuevo = _leer(cache, SUFIJO)
    p(f"descargar_sjconsulta v{__version__} · chequeo de {cache}")
    if not nuevo:
        p("No hay archivos sj_*_v04.json en la carpeta."); return L, False
    viejo = _leer(viejo_dir, "v03") if viejo_dir and Path(viejo_dir).is_dir() else {}
    regs = [r for m in sorted(nuevo) for r in nuevo[m]]

    # --- A. datos de personas
    p("\nA. Datos de personas en la carpeta nueva (todo tiene que dar 0, salvo que se explique)")
    claves = Counter(c for r in regs for c in claves_persona(r))
    p(f"  A1. claves de persona: {sum(claves.values())} {dict(claves) if claves else ''}")
    arroba, cuil, cod, par = Counter(), Counter(), Counter(), Counter()
    codigos, pares = personas_del_viejo(viejo) if viejo else (set(), set())
    re_cod = re.compile(r"(?<![0-9A-Za-z])(?:" + "|".join(sorted(map(re.escape, codigos), key=len, reverse=True))
                        + r")(?![0-9A-Za-z])") if codigos else None
    re_ape = re.compile("|".join(sorted({re.escape(a) for a, _ in pares}, key=len, reverse=True))) if pares else None
    for r in regs:
        for ruta, t in _textos(r):
            if "@" in t: arroba[ruta] += 1
            if RE_CUIL.search(t): cuil[ruta] += 1
            if re_cod and re_cod.search(t): cod[ruta] += 1
            if re_ape:
                T = t.upper()
                if re_ape.search(T) and any(a in T and n in T for a, n in pares): par[ruta] += 1
    p(f"  A2. valores con arroba: {sum(arroba.values())} {dict(arroba) if arroba else ''}")
    p(f"  A3. valores con un número con forma de CUIL: {sum(cuil.values())} {dict(cuil) if cuil else ''}")
    if viejo:
        p(f"  A4. valores con un código de usuario del cache v03 ({len(codigos)} códigos): {sum(cod.values())} {dict(cod) if cod else ''}")
        p(f"  A5. valores con apellido y nombre de una misma persona del cache v03 ({len(pares)} personas): {sum(par.values())} {dict(par) if par else ''}")
        p("      (A5 puede dar coincidencias casuales en `texto`, `autos` o `caratula_web` si un empleado comparte apellido y nombre con una parte o un juez; se miran en el disco)")
    else:
        p("  A4-A5. sin cache v03 para comparar: no se hicieron")
    limpio = not claves and not arroba and not cod

    # --- B. cobertura
    p("\nB. Cobertura de la carpeta nueva")
    fallos = {}
    for r in regs: fallos.setdefault(r.get("id_fallo"), r)
    p(f"  meses {len(nuevo)} ({min(nuevo)} a {max(nuevo)}) · sumarios {len(regs)} · fallos {len(fallos)}")
    y0, m0, y1, m1 = int(min(nuevo)[:4]), int(min(nuevo)[4:]), int(max(nuevo)[:4]), int(max(nuevo)[4:])
    faltan = [f"{y}{m:02d}" for y in range(y0, y1 + 1) for m in range(1, 13)
              if (y0, m0) <= (y, m) <= (y1, m1) and f"{y}{m:02d}" not in nuevo]
    p(f"  meses que faltan entre el primero y el último: {len(faltan)} {faltan}")
    car = Counter()
    for r in regs:
        a, w = (r.get("autos") or "").strip(), (r.get("caratula_web") or "").strip()
        car["iguales" if a and a == w else "distintas" if a and w else "solo autos" if a else "solo caratula_web" if w else "las dos vacías"] += 1
    p(f"  autos contra caratula_web, por sumario: {dict(car)}")
    con_an = [f for f in fallos.values() if f.get("an_presente")]
    p(f"  fallos con análisis {len(con_an)} · con cámara de origen {sum(1 for f in con_an if f.get('an_origen'))}"
      f" · con votos {sum(1 for f in con_an if f.get('an_votos'))}"
      f" · con cuestiones federales {sum(1 for f in con_an if f.get('an_cuestiones_federales'))}"
      f" · con normas {sum(1 for f in con_an if f.get('an_normas'))}")
    por_anio = defaultdict(lambda: [0, 0])
    for f in con_an:
        y = str(f.get("anio_fallo") or "s/d"); por_anio[y][0] += 1; por_anio[y][1] += bool(f.get("an_origen"))
    p("  cámara de origen por año (con origen/fallos con análisis): " + " · ".join(f"{y} {b}/{a}" for y, (a, b) in sorted(por_anio.items())))
    sm = defaultdict(lambda: [0, set()])
    for r in regs:
        for k, v in (r.get("sin_mapear") or {}).items():
            sm[k][0] += 1
            for x in (v if isinstance(v, list) else [v]):
                if isinstance(x, dict): sm[k][1].update(map(str, x))
    p("  sin_mapear (campo: registros que lo traen, claves que trae): "
      + (" · ".join(f"{k}: {n} {sorted(c)}" for k, (n, c) in sorted(sm.items())) or "ninguno"))

    # --- C. comparación con el cache v03
    p("\nC. Comparación con el cache v03 (mismo mes en las dos carpetas)")
    if not viejo:
        p("  sin cache v03: no se hizo")
    else:
        comunes = sorted(set(nuevo) & set(viejo))
        p(f"  meses en las dos {len(comunes)} · solo en la nueva {len(set(nuevo) - set(viejo))} · solo en la v03 {len(set(viejo) - set(nuevo))} {sorted(set(viejo) - set(nuevo))[:12]}")
        tot, dif_campo, meses_dif = Counter(), Counter(), []
        for m in comunes:
            vn = {r["id_sumario"]: r for r in nuevo[m]}; vv = {r["id_sumario"]: r for r in viejo[m]}
            ambos = set(vn) & set(vv)
            tot["v03"] += len(vv); tot["nueva"] += len(vn); tot["comunes"] += len(ambos)
            tot["solo v03"] += len(set(vv) - set(vn)); tot["solo nueva"] += len(set(vn) - set(vv))
            d = Counter()
            for i in ambos:
                a, b = vn[i], vv[i]
                for c in IGUALES:
                    if a.get(c) != b.get(c): d[c] += 1
                if _votos(a) != _votos(b): d["an_votos"] += 1
                if (b.get("autos") or "") not in ((a.get("autos") or ""), (a.get("caratula_web") or "")): d["autos"] += 1
            dif_campo.update(d)
            if d or len(vn) != len(vv): meses_dif.append(f"{m} (v03 {len(vv)}, nueva {len(vn)}, campos {dict(d)})")
        p(f"  sumarios: {dict(tot)}")
        p(f"  campos distintos en los sumarios comunes (campo: sumarios): {dict(dif_campo) if dif_campo else 'ninguno'}")
        p(f"  meses con alguna diferencia: {len(meses_dif)}")
        for x in meses_dif[:60]: p(f"    {x}")
        if len(meses_dif) > 60: p(f"    … y {len(meses_dif) - 60} más")
    p(f"\nResultado de A: {('LIMPIO (A1, A2 y A4 en 0)' if viejo else 'A1 y A2 en 0; A4 y A5 SIN HACER (falta el cache v03)') if limpio else 'REVISAR antes de sacar nada de la carpeta'}"
      + (f" · A3 = {sum(cuil.values())} y A5 = {sum(par.values())} se miran aparte" if (cuil or par) else ""))
    return L, limpio

def main():
    ap = argparse.ArgumentParser(description="descarga de sjconsulta sin datos de personas (M66)")
    ap.add_argument("desde", nargs="?", type=int); ap.add_argument("hasta", nargs="?", type=int)
    ap.add_argument("--cache", default=str(CACHE_V04))
    ap.add_argument("--viejo", default=str(cx.CACHE_DEFAULT))
    ap.add_argument("--solo-chequeo", action="store_true")
    ap.add_argument("--sin-comparar", action="store_true")
    a = ap.parse_args()
    cache = Path(a.cache)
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
