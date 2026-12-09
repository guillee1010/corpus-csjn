"""tabla_fallos_sjconsulta.py — una fila por fallo de sjconsulta, desde la descarga de registro entero (M66, H241)

Lee los archivos sj_AAAAMM_crudo.json que baja scripts/validacion/descargar_sjconsulta.py (carpeta local
scripts/diagnostico/sjconsulta_v04/) y, si está, output/parser/csjn_casos.csv (solo lectura, para marcar qué
fallos tienen par en el corpus). No hace pedidos al sitio y no modifica los archivos que lee.

Escribe en la misma carpeta local (gitignoreada):
  fallos_sjconsulta.csv   una fila por fallo de sjconsulta (id_fallo), con lo que la Secretaría de
                          Jurisprudencia codifica del fallo. SIN datos de las personas que cargan los registros
                          y sin el texto de los sumarios.
Imprime, por columna, cuántos fallos la traen y los valores más frecuentes de las columnas de catálogo.

Unidad: el fallo. Los datos del análisis documental se repiten en cada sumario del mismo fallo; se toman del
primer sumario. Se agregan sobre todos los sumarios: cantidad, las marcas de arbitrariedad y de
inconstitucionalidad (alguna), las voces, y las cantidades de referencias, citas posteriores y notas.

Llave con el corpus: caso_id_canonico = <tomo>_p<pagina>, la de unir_sjconsulta.py. Además se informa la
misma llave armada con paginaFallo (caso_id_pagina_fallo) y cuántos fallos unen solo por esa. Es una MEDICIÓN
para M76 (siete fallos con otra página): este script no decide qué llave se usa.

Columnas en JSON (texto): votos_json (bloques de voto: tipo, ministros, tipo público y página) y normas_json
(normas citadas con su marca de inconstitucionalidad). Las demás listas van unidas con " | ".

Sin verificar: que las fechas de carga del sitio estén en hora universal (se pasan a hora de Argentina; si
el sitio las guarda en hora local, la fecha puede quedar un día antes); la forma interna de recusExcus, formulas, tipoAccion y de la materia del catálogo viejo se lee
con una regla genérica (valor o descripcion del objeto); el inventario de campos de descargar_sjconsulta.py
(--inventario) es la fuente para ajustarla.

Uso, desde la raíz del repo:
  python scripts/analisis/tabla_fallos_sjconsulta.py [--cache DIR] [--casos CSV]
"""
__version__ = "0.1"  # H241: primera versión
import argparse, csv, json, sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "validacion"))
import descargar_sjconsulta as ds  # noqa: E402  (fuente única de la lectura del cache: aplanar)

CASOS = RAIZ / "output" / "parser" / "csjn_casos.csv"
SALIDA = "fallos_sjconsulta.csv"
HORA_AR = timezone(timedelta(hours=-3))

COLUMNAS = [
    "id_fallo_sj", "id_analisis_sj", "caso_id_canonico", "en_corpus", "caso_id_pagina_fallo", "en_corpus_pagina_fallo",
    "fallos_sj_misma_pagina", "tomo", "pagina", "pagina_fallo", "fecha", "anio_fallo", "autos", "caratula_web", "alias",
    "expediente", "expediente_analisis", "n_sumarios", "link_documento",
    "secretaria", "secretaria_web", "fecha_entrada_sj", "analisis_fecha_carga", "analisis_fecha_modificacion",
    "sentido", "tipo_recurso", "recurso_clave", "recurso_tipo", "materia_sj", "materias_sj", "materia_tema",
    "tipo_accion", "competencia", "remision", "cuestiones_federales", "voces_analisis", "voces_sumarios",
    "n_normas", "normas_json",
    "sentencia_arbitraria", "inconstitucional", "inconstitucional_analisis", "destacado", "destacado_relevancia",
    "destacado_novedad", "amicus_curiae", "art11_acordada4", "art16_ley48", "audiencia_publica",
    "cambia_jurisprudencia", "cita_doctrina", "cita_extranjera", "sentencia_modelo", "chequeo_voto",
    "n_bloques_voto", "votos_sj", "votos_json",
    "camara_origen", "camara_origen_abrev", "objeto_juicio",
    "recus_excus", "formulas", "n_enlaces", "n_votos_sumario", "n_referencias", "n_citas_posteriores", "n_notas",
]
# columnas de catálogo: el resumen imprime sus valores más frecuentes
CATALOGO = ["secretaria", "secretaria_web", "sentido", "tipo_recurso", "recurso_tipo", "materia_sj", "tipo_accion",
            "competencia", "remision", "camara_origen_abrev", "formulas", "destacado_relevancia"]
MARCAS = ["amicus_curiae", "art11_acordada4", "art16_ley48", "audiencia_publica", "cambia_jurisprudencia",
          "cita_doctrina", "cita_extranjera", "sentencia_modelo", "chequeo_voto"]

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

def fecha(ms):
    """Milisegundos desde 1970 → AAAA-MM-DD en hora de Argentina; vacío si no es un número."""
    if isinstance(ms, bool) or not isinstance(ms, (int, float)): return ""
    return datetime.fromtimestamp(ms / 1000, HORA_AR).strftime("%Y-%m-%d")

def clave(tomo, pagina):
    return f"{tomo}_p{pagina}" if tomo and pagina else ""

def fila_inicial(reg):
    """La fila de un fallo, armada con su primer sumario."""
    f = ds.aplanar(reg); c = _d(reg.get("crudo")); a = _d(c.get("analisisDocumental"))
    org, rec, marcas = _d(f.get("an_origen")), _d(f.get("an_recurso")), _d(f.get("an_marcas"))
    votos = [{k: v for k, v in b.items() if k in ("tipo", "ministros", "tipo_publico", "pagina")} for b in f["an_votos"]]
    normas = [{k: v for k, v in n.items() if v not in (None, "")} for n in f["an_normas"]]
    fila = {
        "id_fallo_sj": f["id_fallo"], "id_analisis_sj": f["an_id"],
        "caso_id_canonico": clave(f["tomo"], f["pagina"]), "caso_id_pagina_fallo": clave(f["tomo"], f["pagina_fallo"]),
        "tomo": f["tomo"], "pagina": f["pagina"], "pagina_fallo": f["pagina_fallo"], "fecha": f["fecha"],
        "anio_fallo": f["anio_fallo"], "autos": f["autos"], "caratula_web": f["caratula_web"],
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
        "n_bloques_voto": len(votos),
        "votos_sj": " ; ".join(f"{b.get('tipo')}: {', '.join(x or '' for x in b.get('ministros') or [])}" for b in votos),
        "votos_json": json.dumps(votos, ensure_ascii=False) if votos else "",
        "camara_origen": org.get("camara"), "camara_origen_abrev": org.get("camara_abrev"),
        "objeto_juicio": org.get("objeto_juicio"),
        "recus_excus": une(etiqueta(_d(x).get("ministro")) for x in _l(a.get("recusExcus"))),
        "formulas": une(etiqueta(_d(x).get("tipoFormula")) for x in _l(a.get("formulas"))),
        "n_enlaces": len(_l(a.get("enlaces"))), "n_votos_sumario": len(_l(a.get("votosSumario"))),
        "n_referencias": 0, "n_citas_posteriores": 0, "n_notas": 0,
    }
    fila.update({m: marcas.get(m) for m in MARCAS})
    return fila

def armar(cache):
    """{id_fallo: fila} recorriendo la carpeta mes por mes."""
    fallos = {}
    archivos = ds._archivos(cache, ds.SUFIJO)
    for mes, ruta in sorted(archivos.items()):
        for reg in ds._json(ruta):
            c = _d(reg.get("crudo"))
            idf = c.get("idFallo") if c.get("idFallo") is not None else f"sin_id_fallo_{reg.get('id_sumario')}"
            if idf not in fallos: fallos[idf] = fila_inicial(reg)
            f = fallos[idf]
            f["n_sumarios"] += 1
            f["sentencia_arbitraria"] = f["sentencia_arbitraria"] or bool(c.get("sentenciaArbitraria"))
            f["inconstitucional"] = f["inconstitucional"] or bool(c.get("inconstitucional"))
            f["voces_sumarios"] += [etiqueta(_d(x).get("tipoVoz")) for x in _l(c.get("vocesSumario"))]
            f["n_referencias"] += len(_l(c.get("referencias")))
            f["n_citas_posteriores"] += len(_l(c.get("citasRex")))
            f["n_notas"] += len(_l(c.get("notas")))
    por_clave = Counter(f["caso_id_canonico"] for f in fallos.values() if f["caso_id_canonico"])
    for f in fallos.values():
        f["voces_sumarios"] = une(f["voces_sumarios"])
        f["fallos_sj_misma_pagina"] = por_clave.get(f["caso_id_canonico"], "")
    return fallos, len(archivos)

def cruzar(fallos, casos_csv):
    """Marca qué fallos tienen par en el corpus, por las dos llaves. Devuelve los ids del corpus o None."""
    if not casos_csv or not Path(casos_csv).is_file():
        for f in fallos.values(): f["en_corpus"] = f["en_corpus_pagina_fallo"] = ""
        return None
    with Path(casos_csv).open(encoding="utf-8", newline="") as fh:
        corpus = {r["caso_id_canonico"] for r in csv.DictReader(fh)}
    for f in fallos.values():
        f["en_corpus"] = int(f["caso_id_canonico"] in corpus)
        f["en_corpus_pagina_fallo"] = int(f["caso_id_pagina_fallo"] in corpus)
    return corpus

def _celda(v):
    if v is None: return ""
    if isinstance(v, bool): return int(v)
    return v

def escribir(fallos, destino):
    with Path(destino).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNAS, lineterminator="\n")
        w.writeheader()
        for _, f in sorted(fallos.items(), key=lambda kv: (str(kv[1]["fecha"])[6:10], str(kv[1]["fecha"])[3:5],
                                                           str(kv[1]["fecha"])[0:2], str(kv[0]))):
            w.writerow({k: _celda(f.get(k)) for k in COLUMNAS})

def resumen(fallos, corpus, n_meses):
    L = [f"tabla_fallos_sjconsulta v{__version__} · {n_meses} meses · fallos {len(fallos)} · sumarios {sum(f['n_sumarios'] for f in fallos.values())}"]
    filas = list(fallos.values())
    if corpus is None:
        L.append("Cruce con el corpus: no se hizo (no está csjn_casos.csv)")
    else:
        por_pag = {f["caso_id_canonico"] for f in filas if f["en_corpus"]}
        por_pf = {f["caso_id_pagina_fallo"] for f in filas if f["en_corpus_pagina_fallo"]}
        L.append(f"Cruce con el corpus ({len(corpus)} casos): con tomo y página {sum(1 for f in filas if f['caso_id_canonico'])} fallos SJ"
                 f" · casos del corpus con par por pagina {len(por_pag)} · por paginaFallo {len(por_pf)}"
                 f" · solo por paginaFallo {len(por_pf - por_pag)} · solo por pagina {len(por_pag - por_pf)}"
                 f" · páginas con más de un fallo SJ {sum(1 for f in filas if f['en_corpus'] and f['fallos_sj_misma_pagina'] not in ('', 1))}")
    L.append("\nFallos que traen cada columna (de %d):" % len(filas))
    lleno = lambda f, k: f.get(k) not in (None, "", 0, False)
    L.append("  " + " · ".join(f"{k} {sum(1 for f in filas if lleno(f, k))}" for k in COLUMNAS))
    L.append("\nMarcas (valor: fallos):")
    L.append("  " + " · ".join(f"{m} {dict(Counter(str(f.get(m)) for f in filas if f.get(m) not in (None, '')).most_common(4))}" for m in MARCAS))
    L.append("\nColumnas de catálogo (valores distintos; los más frecuentes):")
    for k in CATALOGO:
        cnt = Counter(str(f[k]) for f in filas if f.get(k) not in (None, ""))
        L.append(f"  {k}: {len(cnt)} · " + " · ".join(f"{v[:48]} {n}" for v, n in cnt.most_common(10)))
    temas = Counter(f["materia_tema"] for f in filas if f["materia_tema"])
    L.append(f"  materia_tema: {len(temas)} distintos · con arroba adelante {sum(1 for t in temas if t.startswith('@'))}"
             f" · fallos con arroba {sum(n for t, n in temas.items() if t.startswith('@'))} · sin arroba {sum(n for t, n in temas.items() if not t.startswith('@'))}")
    por_anio = Counter(str(f["anio_fallo"] or "s/d") for f in filas)
    con = lambda k: Counter(str(f["anio_fallo"] or "s/d") for f in filas if f.get(k) not in (None, "", 0))
    L.append("\nPor año (fallos · con votos · con materia_sj · con materia_tema · con tipo_accion · con sentido):")
    cv, cm, ct, ca, cs = con("n_bloques_voto"), con("materia_sj"), con("materia_tema"), con("tipo_accion"), con("sentido")
    L.append("  " + " · ".join(f"{y} {por_anio[y]}/{cv[y]}/{cm[y]}/{ct[y]}/{ca[y]}/{cs[y]}" for y in sorted(por_anio)))
    return L

def main():
    ap = argparse.ArgumentParser(description="una fila por fallo de sjconsulta (M66)")
    ap.add_argument("--cache", default=str(ds.CACHE_V04))
    ap.add_argument("--casos", default=str(CASOS))
    a = ap.parse_args()
    cache = Path(a.cache)
    fallos, n_meses = armar(cache)
    if not fallos: sys.exit(f"ERROR: no hay sj_*_{ds.SUFIJO}.json en {cache}")
    corpus = cruzar(fallos, a.casos)
    escribir(fallos, cache / SALIDA)
    print("\n".join(resumen(fallos, corpus, n_meses)))
    print(f"\nTabla guardada en {cache / SALIDA} (solo local; sin datos de personas ni texto de sumarios)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
