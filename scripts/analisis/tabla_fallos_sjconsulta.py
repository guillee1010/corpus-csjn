"""tabla_fallos_sjconsulta.py — una fila por fallo de sjconsulta, desde la descarga de registro entero (M66, H241)

Lee los archivos sj_AAAAMM_crudo.json que baja scripts/validacion/descargar_sjconsulta.py (carpeta local
scripts/diagnostico/sjconsulta_v04/) y, si está, output/parser/csjn_casos.csv (solo lectura, para marcar qué
fallos tienen par en el corpus). No hace pedidos al sitio y no modifica los archivos que lee.

Escribe en la misma carpeta local (gitignoreada):
  fallos_sjconsulta.csv   una fila por fallo de sjconsulta, con lo que la Secretaría de Jurisprudencia
                          codifica del fallo. SIN datos de las personas que cargan los registros y sin el
                          texto de los sumarios.
Imprime, por columna, cuántas filas la traen, los valores más frecuentes de las columnas de catálogo y la
cobertura de votos por año.

Unidad: el fallo. Hay dos clases de fila (columna tipo_registro):
  fallo                   sumarios con idFallo y análisis documental. Los datos del análisis se repiten en cada
                          sumario del mismo fallo; se toman del primero.
  sumarios_sin_analisis   sumarios sin idFallo ni análisis (1.958 en la descarga del 8/12/2026, casi todos de
                          2006). Traen un documento y un expediente propios (documentoSumario,
                          expedienteSumario) y se agrupan por ese par. No tienen secretaría, sentido ni materia;
                          sí tomo, página, carátula y votos por ministro. La v0.1 hacía una fila con cada uno.
Se agregan sobre todos los sumarios de la fila: cantidad, las marcas de arbitrariedad y de inconstitucionalidad
(alguna), las voces, y las cantidades de referencias, citas posteriores y notas.

Votos. El sitio los codifica de dos maneras y la tabla trae las dos:
  votos_json / votos_sj      BLOQUES de voto (votosAnalisisDocumental: tipo, ministros, tipo público y página).
                             Completos desde 2017; es lo que valida cruce_sjconsulta.py.
  votos_ministro_json        un voto POR MINISTRO (ministro y tipo), de votosSumario en los fallos con análisis
                             y de expedienteSumario.votos en los sumarios sin análisis. Cubre 2006 a 2011.
                             votos_ministro_fuente dice de dónde salió.
  texto_mayoria, texto_voto, texto_disidencia, texto_disidencia_parcial, texto_abstencion: las cadenas de votos
                             del análisis, tal como vienen.
La equivalencia entre los tipos por ministro y las categorías del corpus NO está medida; esta tabla no la aplica.

Llave con el corpus: caso_id_canonico = <tomo>_p<pagina>, la de unir_sjconsulta.py. La v0.1 midió la llave
armada con paginaFallo: no une ningún caso que la página común no una (M76 sigue igual), y se quitó.

expediente_fuero NO es el tribunal de origen: es el prefijo del número de expediente (CSJ, CAF, CNT…). Hasta
2014 es siempre CSJ. secretaria dice MIGRACION en los registros migrados (2006 a 2010); secretaria_web queda
vacía en esos.

Columnas en JSON (texto): votos_json, votos_ministro_json y normas_json. Las demás listas van unidas con " | ".

Fechas de carga (v0.5): analisis_fecha_carga y analisis_fecha_modificacion salen de un número AAAAMMDDHHMM (o
AAAAMMDD), que se publica como día, sin convertir la hora.

Uso, desde la raíz del repo:
  python scripts/analisis/tabla_fallos_sjconsulta.py [--cache DIR] [--casos CSV]
"""
__version__ = "0.7"  # H286 (M84): el año sale de los cuatro últimos dígitos de la fecha; antes quedaba vacío cuando el sitio manda solo el año, y esas filas iban todas al principio del archivo // 0.6 H282 (M84): un sumario que está en más de un archivo cuenta una sola vez, la primera // 0.5 H266 (M84): las fechas de carga del análisis se leen como AAAAMMDDHHMM o AAAAMMDD, que es como las manda el sitio (antes, como milisegundos: daban todas 1976 o 1970); un número con otra forma frena // 0.4 M84: unir_filas, para sumar filas armadas por separado (un archivo por vez); misma tabla // 0.3 M84: armar se parte en sumar y terminar, para armar la tabla con registros que no vienen de una carpeta; misma tabla, mismas salidas // 0.2 H241: los sumarios sin análisis se agrupan por documento y expediente (la v0.1 hacía 1.958 filas de más); votos por ministro (votosSumario y expedienteSumario.votos) y cadenas de votos del análisis; camara_origen pasa a llamarse expediente_fuero (es el prefijo del expediente); se quitan las columnas de paginaFallo (medido: no agrega ningún par); cobertura de votos por año y cruce con el corpus por tomo // 0.1 H241: primera versión
import argparse, csv, json, sys
from collections import Counter
from datetime import datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import descargar_sjconsulta as ds  # noqa: E402  (fuente única de la lectura del cache: aplanar)

CASOS = RAIZ / "output" / "parser" / "csjn_casos.csv"
SALIDA = "fallos_sjconsulta.csv"

COLUMNAS = [
    "tipo_registro", "id_fallo_sj", "id_analisis_sj", "id_documento_sj", "id_expediente_sj",
    "caso_id_canonico", "en_corpus", "fallos_sj_misma_pagina", "tomo", "pagina", "pagina_fallo", "fecha", "anio",
    "autos", "caratula_web", "alias", "expediente", "expediente_analisis", "n_sumarios", "link_documento",
    "secretaria", "secretaria_web", "fecha_entrada_sj", "analisis_fecha_carga", "analisis_fecha_modificacion",
    "sentido", "tipo_recurso", "recurso_clave", "recurso_tipo", "materia_sj", "materias_sj", "materia_tema",
    "tipo_accion", "competencia", "remision", "cuestiones_federales", "voces_analisis", "voces_sumarios",
    "n_normas", "normas_json",
    "sentencia_arbitraria", "inconstitucional", "inconstitucional_analisis", "destacado", "destacado_relevancia",
    "destacado_novedad", "amicus_curiae", "art11_acordada4", "art16_ley48", "audiencia_publica",
    "cambia_jurisprudencia", "cita_doctrina", "cita_extranjera", "sentencia_modelo", "chequeo_voto",
    "votos_fuente", "n_bloques_voto", "votos_sj", "votos_json",
    "n_votos_ministro", "votos_ministro_fuente", "votos_ministro_json",
    "texto_mayoria", "texto_voto", "texto_disidencia", "texto_disidencia_parcial", "texto_abstencion",
    "n_sumarios_con_votos",
    "expediente_fuero", "expediente_fuero_abrev", "objeto_juicio",
    "recus_excus", "formulas", "n_enlaces", "n_referencias", "n_citas_posteriores", "n_notas",
]
# columnas de catálogo: el resumen imprime sus valores más frecuentes
CATALOGO = ["secretaria", "secretaria_web", "sentido", "tipo_recurso", "recurso_tipo", "materia_sj", "tipo_accion",
            "competencia", "remision", "expediente_fuero_abrev", "formulas", "destacado_relevancia"]
MARCAS = ["amicus_curiae", "art11_acordada4", "art16_ley48", "audiencia_publica", "cambia_jurisprudencia",
          "cita_doctrina", "cita_extranjera", "sentencia_modelo", "chequeo_voto"]
TEXTOS = {"texto_mayoria": "stringMayoria", "texto_voto": "stringVoto", "texto_disidencia": "stringDisidencia",
          "texto_disidencia_parcial": "stringDisidenciaParcial", "texto_abstencion": "stringAbstencion"}

def _d(o): return o if isinstance(o, dict) else {}
def _l(o): return o if isinstance(o, list) else []

def etiqueta(o):
    """Texto de un objeto de catálogo (valor o descripcion), o el propio texto. Nunca un dato de persona."""
    if isinstance(o, dict):
        for k in ("valor", "descripcion"):
            if isinstance(o.get(k), str) and o[k].strip(): return o[k].strip()
        return ""
    return o.strip() if isinstance(o, str) else ""

def une(xs):
    """Textos no vacíos, sin repetir y en su orden, unidos con ' | '."""
    vistos = []
    for x in xs:
        x = x.strip() if isinstance(x, str) else ""
        if x and x not in vistos: vistos.append(x)
    return " | ".join(vistos)

def fecha(n):
    """Fecha de carga del sitio → AAAA-MM-DD. El sitio la manda como un número que se lee AAAAMMDDHHMM
    (201206030133 es el 3/6/2012 a la 01:33) y, en unos pocos registros, AAAAMMDD. Vacío si no hay dato.
    Un número que no es una fecha en ninguna de las dos formas frena: publicarlo mal leído es lo que pasó
    hasta la v0.4, que lo tomaba por milisegundos y daba 1976."""
    if n is None: return ""
    formato = {12: "%Y%m%d%H%M", 8: "%Y%m%d"}.get(len(str(n)))
    if isinstance(n, bool) or not isinstance(n, int) or formato is None:
        raise ValueError(f"fecha de carga con una forma que no se conoce: {n!r}")
    return datetime.strptime(str(n), formato).strftime("%Y-%m-%d")

def clave(tomo, pagina):
    return f"{tomo}_p{pagina}" if tomo and pagina else ""

def clave_fila(reg):
    """A qué fila va un sumario: su fallo, o su documento y expediente si no tiene análisis."""
    c = _d(reg.get("crudo"))
    if c.get("idFallo") is not None: return ("fallo", c["idFallo"])
    doc, exp = _d(c.get("documentoSumario")).get("id"), _d(c.get("expedienteSumario")).get("id")
    if doc is not None or exp is not None: return ("sin_analisis", doc, exp)
    return ("sumario_suelto", reg.get("id_sumario"))

def votos_por_ministro(lista):
    """[{ministro, tipo}] sin repetir y en su orden, de votosSumario o de expedienteSumario.votos."""
    out = []
    for v in _l(lista):
        par = {"ministro": etiqueta(_d(v).get("ministro")), "tipo": etiqueta(_d(v).get("tipo"))}
        if (par["ministro"] or par["tipo"]) and par not in out: out.append(par)
    return out

def fila_inicial(reg):
    """La fila de un fallo, armada con su primer sumario."""
    f = ds.aplanar(reg); c = _d(reg.get("crudo")); a = _d(c.get("analisisDocumental"))
    doc, exs = _d(c.get("documentoSumario")), _d(c.get("expedienteSumario"))
    org, rec, marcas = _d(f.get("an_origen")), _d(f.get("an_recurso")), _d(f.get("an_marcas"))
    votos = [{k: v for k, v in b.items() if k in ("tipo", "ministros", "tipo_publico", "pagina")} for b in f["an_votos"]]
    normas = [{k: v for k, v in n.items() if v not in (None, "")} for n in f["an_normas"]]
    vm, fuente = votos_por_ministro(a.get("votosSumario")), "votosSumario"
    if not vm: vm, fuente = votos_por_ministro(exs.get("votos")), "expedienteSumario"
    tomo, pagina = f["tomo"] or doc.get("tomo"), f["pagina"] or doc.get("pagina")
    exp_an = a.get("expediente")
    fila = {
        "tipo_registro": "fallo" if c.get("idFallo") is not None else "sumarios_sin_analisis",
        "id_fallo_sj": f["id_fallo"], "id_analisis_sj": f["an_id"], "id_documento_sj": doc.get("id"),
        "id_expediente_sj": exp_an if isinstance(exp_an, int) else _d(exp_an).get("id") or exs.get("id"),
        "caso_id_canonico": clave(tomo, pagina), "tomo": tomo, "pagina": pagina, "pagina_fallo": f["pagina_fallo"],
        "fecha": f["fecha"], "anio": (f["fecha"] or "")[-4:], "autos": f["autos"], "caratula_web": f["caratula_web"],
        "alias": etiqueta(c.get("alias")) or etiqueta(a.get("alias")),
        "expediente": f["expediente"], "expediente_analisis": f["an_expediente"], "n_sumarios": 0,
        "link_documento": f["link_documento"],
        "secretaria": f["an_secretaria"], "secretaria_web": f["an_secretaria_web"],
        "fecha_entrada_sj": f["an_fecha_entrada"], "analisis_fecha_carga": fecha(f["an_fecha_carga"]),
        "analisis_fecha_modificacion": fecha(f["an_fecha_modificacion"]),
        "sentido": f["an_sentido"], "tipo_recurso": f["an_tipo_recurso"], "recurso_clave": rec.get("clave"),
        "recurso_tipo": rec.get("tipo"), "materia_sj": f["an_materia"], "materias_sj": une(f["an_materias"]),
        "materia_tema": etiqueta(a.get("materia")), "tipo_accion": etiqueta(a.get("tipoAccion")),
        "competencia": f["an_competencia"], "remision": f["an_remision"],
        "cuestiones_federales": une(f["an_cuestiones_federales"]), "voces_analisis": une(f["an_voces"]),
        "voces_sumarios": [], "n_normas": len(normas),
        "normas_json": json.dumps(normas, ensure_ascii=False) if normas else "",
        "sentencia_arbitraria": False, "inconstitucional": False,
        "inconstitucional_analisis": marcas.get("inconstitucional"),
        "destacado": f["an_destacado"], "destacado_relevancia": f["an_destacado_relevancia"],
        "destacado_novedad": f["an_destacado_novedad"],
        "votos_fuente": " + ".join(x for x in ("bloques" if votos else "", "por_ministro" if vm else "") if x),
        "n_bloques_voto": len(votos),
        "votos_sj": " ; ".join(f"{b.get('tipo')}: {', '.join(x or '' for x in b.get('ministros') or [])}" for b in votos),
        "votos_json": json.dumps(votos, ensure_ascii=False) if votos else "",
        "n_votos_ministro": len(vm), "votos_ministro_fuente": fuente if vm else "",
        "votos_ministro_json": json.dumps(vm, ensure_ascii=False) if vm else "",
        "n_sumarios_con_votos": 0,
        "expediente_fuero": org.get("camara"), "expediente_fuero_abrev": org.get("camara_abrev"),
        "objeto_juicio": org.get("objeto_juicio"),
        "recus_excus": une(etiqueta(_d(x).get("ministro")) for x in _l(a.get("recusExcus"))),
        "formulas": une(etiqueta(_d(x).get("tipoFormula")) for x in _l(a.get("formulas"))),
        "n_enlaces": len(_l(a.get("enlaces"))),
        "n_referencias": 0, "n_citas_posteriores": 0, "n_notas": 0,
    }
    fila.update({m: marcas.get(m) for m in MARCAS})
    fila.update({col: etiqueta(a.get(src)) for col, src in TEXTOS.items()})
    return fila

def sumar(filas, reg):
    """Suma un sumario grabado a su fila de `filas` ({clave de fila: fila}); la crea si es el primero.
    (v0.3) Separado de armar para que otro script pueda armar la tabla con registros que no están en una
    carpeta (sjconsulta_sin_funcionarios.py arma dos a la vez, con el registro original y con la copia limpia)."""
    c = _d(reg.get("crudo")); k = clave_fila(reg)
    if k not in filas: filas[k] = fila_inicial(reg)
    f = filas[k]
    f["n_sumarios"] += 1
    f["sentencia_arbitraria"] = f["sentencia_arbitraria"] or bool(c.get("sentenciaArbitraria"))
    f["inconstitucional"] = f["inconstitucional"] or bool(c.get("inconstitucional"))
    f["voces_sumarios"] += [etiqueta(_d(x).get("tipoVoz")) for x in _l(c.get("vocesSumario"))]
    f["n_referencias"] += len(_l(c.get("referencias")))
    f["n_citas_posteriores"] += len(_l(c.get("citasRex")))
    f["n_notas"] += len(_l(c.get("notas")))
    f["n_sumarios_con_votos"] += isinstance(c.get("votos"), dict)

SUMAS = ("n_sumarios", "n_referencias", "n_citas_posteriores", "n_notas", "n_sumarios_con_votos")
MARCAS_SUMARIO = ("sentencia_arbitraria", "inconstitucional")

def unir_filas(a, b):
    """(v0.4) Suma a la fila `a` la fila `b` del mismo fallo, armada con sumarios que vienen después (otro archivo).
    Lo mismo que habría hecho sumar con esos sumarios: los datos del fallo quedan los del primero, se suman las
    cantidades, se acumulan las marcas y se agregan las voces. Las dos filas todavía sin terminar."""
    for k in SUMAS: a[k] += b[k]
    for k in MARCAS_SUMARIO: a[k] = a[k] or b[k]
    a["voces_sumarios"] += b["voces_sumarios"]
    return a

def terminar(filas):
    """Cierra las filas después del último sumario: une las voces y cuenta los fallos de SJ por página."""
    por_clave = Counter(f["caso_id_canonico"] for f in filas.values() if f["caso_id_canonico"])
    for f in filas.values():
        f["voces_sumarios"] = une(f["voces_sumarios"])
        f["fallos_sj_misma_pagina"] = por_clave.get(f["caso_id_canonico"], "")
    return filas

def armar(cache):
    """{clave de fila: fila} recorriendo la carpeta mes por mes. (v0.6) Un sumario que está en más de un archivo (los
    que no tienen mes en la fecha salen en cualquier mes que se pida) se suma una sola vez."""
    filas, vistos = {}, set()
    archivos = ds._archivos(cache, ds.SUFIJO)
    for mes, ruta in sorted(archivos.items()):
        for reg in ds._json(ruta):
            i = reg.get("id_sumario")
            if i is not None and i in vistos: continue
            vistos.add(i); sumar(filas, reg)
    return terminar(filas), len(archivos)

def cruzar(filas, casos_csv):
    """Marca qué filas tienen par en el corpus. Devuelve {caso_id_canonico: tomo} del corpus, o None."""
    if not casos_csv or not Path(casos_csv).is_file():
        for f in filas.values(): f["en_corpus"] = ""
        return None
    with Path(casos_csv).open(encoding="utf-8", newline="") as fh:
        corpus = {r["caso_id_canonico"]: r.get("tomo") or r["caso_id_canonico"].split("_")[0] for r in csv.DictReader(fh)}
    for f in filas.values(): f["en_corpus"] = int(f["caso_id_canonico"] in corpus)
    return corpus

def _celda(v):
    if v is None: return ""
    if isinstance(v, bool): return int(v)
    return v

def _orden(kv):
    k, f = kv; d = str(f["fecha"] or "")
    return (d[-4:], d[3:5], d[0:2], str(k)) if len(d) == 10 else (d[-4:], "", "", str(k))   # solo el año: al principio de su año

def escribir(filas, destino):
    with Path(destino).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNAS, lineterminator="\n")
        w.writeheader()
        for _, f in sorted(filas.items(), key=_orden):
            w.writerow({k: _celda(f.get(k)) for k in COLUMNAS})

def resumen(filas, corpus, n_meses):
    F = list(filas.values())
    tipos = Counter(f["tipo_registro"] for f in F)
    L = [f"tabla_fallos_sjconsulta v{__version__} · {n_meses} meses · filas {len(F)} {dict(tipos)} · sumarios {sum(f['n_sumarios'] for f in F)}"]
    lleno = lambda f, k: f.get(k) not in (None, "", 0, False)
    if corpus is None:
        L.append("Cruce con el corpus: no se hizo (no está csjn_casos.csv)")
    else:
        par = {f["caso_id_canonico"] for f in F if f["en_corpus"]}
        par_an = {f["caso_id_canonico"] for f in F if f["en_corpus"] and f["tipo_registro"] == "fallo"}
        con_b = {f["caso_id_canonico"] for f in F if f["en_corpus"] and f["n_bloques_voto"]}
        con_m = {f["caso_id_canonico"] for f in F if f["en_corpus"] and f["n_votos_ministro"]}
        L.append(f"Cruce con el corpus ({len(corpus)} casos): con par {len(par)} · con par en un fallo con análisis {len(par_an)}"
                 f" · solo en sumarios sin análisis {len(par - par_an)} · sin par {len(set(corpus) - par)}")
        L.append(f"  casos del corpus con votos de SJ: {len(con_b | con_m)} (por bloques {len(con_b)} · por ministro {len(con_m)} · las dos {len(con_b & con_m)})")
        L.append(f"  filas con tomo y página {sum(1 for f in F if f['caso_id_canonico'])} · páginas del corpus con más de una fila {len({f['caso_id_canonico'] for f in F if f['en_corpus'] and f['fallos_sj_misma_pagina'] not in ('', 1)})}")
        tomos, sin, con_v = Counter(corpus.values()), Counter(corpus[k] for k in set(corpus) - par), Counter(corpus[k] for k in con_b | con_m)
        L.append("  por tomo (casos del corpus / sin par / con votos de SJ): " + " · ".join(f"{t} {tomos[t]}/{sin[t]}/{con_v[t]}" for t in sorted(tomos, key=str)))
    L.append(f"\nFilas que traen cada columna (de {len(F)}):")
    L.append("  " + " · ".join(f"{k} {sum(1 for f in F if lleno(f, k))}" for k in COLUMNAS))
    L.append("\nMarcas (valor: filas):")
    L.append("  " + " · ".join(f"{m} {dict(Counter(str(f.get(m)) for f in F if f.get(m) not in (None, '')).most_common(4))}" for m in MARCAS))
    L.append("\nColumnas de catálogo (valores distintos; los más frecuentes):")
    for k in CATALOGO:
        cnt = Counter(str(f[k]) for f in F if f.get(k) not in (None, ""))
        L.append(f"  {k}: {len(cnt)} · " + " · ".join(f"{v[:48]} {n}" for v, n in cnt.most_common(10)))
    temas = Counter(f["materia_tema"] for f in F if f["materia_tema"])
    L.append(f"  materia_tema: {len(temas)} distintos · con arroba adelante {sum(1 for t in temas if t.startswith('@'))}"
             f" · filas con arroba {sum(n for t, n in temas.items() if t.startswith('@'))} · sin arroba {sum(n for t, n in temas.items() if not t.startswith('@'))}")
    L.append("\nVotos por ministro:")
    for fuente in ("votosSumario", "expedienteSumario"):
        G = [f for f in F if f["votos_ministro_fuente"] == fuente]
        tip, mins = Counter(), Counter()
        for f in G:
            for v in json.loads(f["votos_ministro_json"]): tip[v["tipo"]] += 1; mins[v["ministro"]] += 1
        L.append(f"  {fuente}: {len(G)} filas · votos por fila {dict(sorted(Counter(f['n_votos_ministro'] for f in G).items()))}")
        L.append(f"    tipos (tipo: votos): {dict(tip.most_common(20))}")
        L.append(f"    ministros (nombre: votos): {dict(mins.most_common(25))}")
    L.append("  cadenas de votos del análisis (filas con texto): " + " · ".join(f"{c} {sum(1 for f in F if f[c])}" for c in TEXTOS))
    L.append(f"  sumarios con votos propios (campo votos del sumario): {sum(f['n_sumarios_con_votos'] for f in F)} en {sum(1 for f in F if f['n_sumarios_con_votos'])} filas")
    anios = sorted({f["anio"] or "s/d" for f in F})
    cuenta = lambda cond: Counter(f["anio"] or "s/d" for f in F if cond(f))
    tot, b, m, alg = cuenta(lambda f: True), cuenta(lambda f: f["n_bloques_voto"]), cuenta(lambda f: f["n_votos_ministro"]), cuenta(lambda f: f["n_bloques_voto"] or f["n_votos_ministro"])
    L.append("\nVotos por año (filas / con bloques / con votos por ministro / con alguno / sin votos):")
    L.append("  " + " · ".join(f"{y} {tot[y]}/{b[y]}/{m[y]}/{alg[y]}/{tot[y] - alg[y]}" for y in anios))
    sa, cm, ct, ca, cs, cr = (cuenta(lambda f: f["tipo_registro"] != "fallo"), cuenta(lambda f: f["materia_sj"]), cuenta(lambda f: f["materia_tema"]),
                              cuenta(lambda f: f["tipo_accion"]), cuenta(lambda f: f["sentido"]), cuenta(lambda f: f["remision"]))
    L.append("\nPor año (filas / sin análisis / con materia_sj / con materia_tema / con tipo_accion / con sentido / con remisión):")
    L.append("  " + " · ".join(f"{y} {tot[y]}/{sa[y]}/{cm[y]}/{ct[y]}/{ca[y]}/{cs[y]}/{cr[y]}" for y in anios))
    return L

def main():
    ap = argparse.ArgumentParser(description="una fila por fallo de sjconsulta (M66)")
    ap.add_argument("--cache", default=str(ds.CACHE_V04))
    ap.add_argument("--casos", default=str(CASOS))
    a = ap.parse_args()
    cache = Path(a.cache)
    filas, n_meses = armar(cache)
    if not filas: sys.exit(f"ERROR: no hay sj_*_{ds.SUFIJO}.json en {cache}")
    corpus = cruzar(filas, a.casos)
    escribir(filas, cache / SALIDA)
    lineas = resumen(filas, corpus, n_meses)
    print("\n".join(lineas))
    (cache / "resumen_fallos_sjconsulta.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"\nTabla guardada en {cache / SALIDA} (solo local; sin datos de personas ni texto de sumarios)")
    print(f"Resumen guardado en {cache / 'resumen_fallos_sjconsulta.txt'}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
