"""tabla_acuerdos_sjconsulta.py — pasa a CSV la descarga de acuerdos de la Corte (sjconsulta), un fallo por fila

Lee los archivos ac_AAAAMMDD_crudo.json que baja scripts/validacion/descargar_acuerdos_sjconsulta.py (carpeta local
scripts/diagnostico/sjconsulta_acuerdos/) y, si está, output/parser/csjn_casos.csv (solo lectura, para marcar qué
fallos están en el corpus). No hace pedidos al sitio y no modifica los archivos que lee.

Escribe en la misma carpeta local (ignorada por git), o en la que diga --salida:
  acuerdos_sjconsulta_fallos.csv   una fila por fallo: todos los fallos firmados en cada fecha del calendario de
                                   acuerdos, los publicados en la colección de Fallos y los que no.
  acuerdos_sjconsulta_fallos_publicable.csv
                                   la misma tabla sin la carátula del expediente (ver "Versión publicable").
  acuerdos_sjconsulta_fechas.csv   una fila por fecha del calendario: día de la semana, cantidad de fallos, cuántos
                                   tienen tomo y página, cuántos están en el corpus y cuántos no entrega el sitio.
  tabla_acuerdos_informe.txt       lo mismo que imprime: columnas con dato, columnas que no varían y el cruce con el
                                   corpus tomo por tomo, con la lista de los que no tienen par.

Columnas de la tabla por fallo. Primero las que arma este script:
  fecha_iso          la fecha del acuerdo, AAAA-MM-DD (sale del nombre del archivo; se controla contra `fecha`)
  anio               el año de esa fecha
  tomo, pagina       de tomo_pagina ("Fallos: 338:29"); vacías si el fallo no tiene tomo y página
  caso_id_canonico   <tomo>_p<pagina>, la llave del corpus; vacía si no tiene tomo y página
  en_corpus          1 si esa llave está en csjn_casos.csv, 0 si no; vacía si no hay tomo y página o no se leyó el corpus
  cabecilla_texto    cabecilla sin las etiquetas HTML
  relevancia_asteriscos  cuántos asteriscos llenos trae html_relevancia (1, 2 o 3); vacía si no trae ninguno
Después, los 30 campos del sitio con su nombre pasado a minúsculas con guion bajo (idAnalisis es id_analisis,
materiaSecretaria es materia_secretaria, inadmisibleCompetencia es inadmisible_competencia, y así). NO SE SACA
NINGUNO, tampoco los que vienen vacíos o iguales en todos los fallos: el informe dice cuáles son, y quitarlos es una
decisión del operador.

Qué se cambia de los valores, y nada más:
  - las entidades HTML se convierten ("Remisi&oacute;n" queda "Remisión"), salvo en cabecilla y html_relevancia, que
    van como vienen;
  - los saltos de línea dentro de un valor se cambian por un espacio, para que cada fallo ocupe un renglón;
  - verdadero y falso van como 1 y 0; lo que no viene, vacío.

Versión publicable (v0.2). El listado trae dos carátulas, medidas el 29/12/2026 sobre los 115.290 fallos:
  caratula        la del expediente, en el formato del sistema de gestión ("Recurso Queja Nº 1 - …", "Incidente Nº 1 -
                  ACTOR: …"). Está en todos los fallos. De los 246 fallos del corpus que el tomo publica con iniciales
                  (sin contar los N.N.), unos 47 la traen con nombre y apellido, casi todos de 2022 en adelante:
                  amparos de salud, capacidad, guarda, restitución de menores, abuso sexual.
  caratula_fallo  la de publicación. Está en 4.292 fallos. Coincide con `autos` de csjn_sjconsulta_fallos.csv en 1.511
                  de los 1.519 fallos que están en las dos tablas, y trae iniciales donde el tomo las trae.
La versión publicable es la tabla por fallo sin caratula (decisión D28: las carátulas internas no entran en ninguna
tabla que se publique), sin cabecilla ni cabecilla_texto y sin html_relevancia (queda relevancia_asteriscos, que dice
lo mismo sin HTML). Quedan caratula_fallo, alias y el número de expediente. Además deja vacío titulo cuando trae un
pedazo de carátula ("c/" o "s/"; 6 de 2.277). Es la única que puede salir de la carpeta local, y publicarla es una
decisión del operador.

Llave con las otras tablas: id_analisis es el mismo identificador que id_analisis_sj de csjn_sjconsulta_fallos.csv
(la tabla de sumarios). Medido el 29/12/2026: 3.749 fallos están en las dos tablas y los 3.749 coinciden en tomo y
página; de los 3.762 fallos con análisis de 2015 en adelante de la tabla de sumarios, 13 no están en los acuerdos.

Avance: muestra los acuerdos leídos, el porcentaje, los fallos, el tiempo que lleva y el que falta. No reparte el
trabajo entre núcleos: medido el 29/12/2026 sobre los 570 acuerdos (115.290 fallos), lee y escribe todo en segundos, y
repartirlo lo haría más complicado sin ganar nada.

LA CARPETA ES SOLO LOCAL: este script no versiona ni publica nada.

Uso, desde la raíz del repo:
  python scripts/analisis/tabla_acuerdos_sjconsulta.py [--carpeta DIR] [--casos CSV] [--salida DIR]
"""
__version__ = "0.2"  # H289: versión publicable sin la carátula del expediente; relevancia_asteriscos
import argparse, csv, html, json, re, sys, time
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
CARPETA = RAIZ / "scripts" / "diagnostico" / "sjconsulta_acuerdos"
CASOS = RAIZ / "output" / "parser" / "csjn_casos.csv"
DERIVADAS = ["fecha_iso", "anio", "tomo", "pagina", "caso_id_canonico", "en_corpus", "cabecilla_texto",
             "relevancia_asteriscos"]
# Los campos del sitio, en el orden en que los manda (medido sobre la descarga del 29/12/2026). Uno nuevo se agrega al final.
DEL_SITIO = ["idAnalisis", "identificadorExpediente", "fecha", "caratula", "materia", "hijos", "analisisPublico",
             "inadmisibleCompetencia", "materiaSecretaria", "tomoPagina", "tipoDictamen", "conReferidos", "numeroID",
             "codigo", "anioFallo", "caratulaFallo", "alias", "cabecilla", "htmlRelevancia", "titulo",
             "fechaModificacion", "sentenciaArbitraria", "inconstitucional", "digital", "novedad", "privado",
             "tieneVotos", "tieneChequeoVoto", "tieneControl", "resumen"]
SIN_CONVERTIR = {"cabecilla", "htmlRelevancia"}     # van como vienen, con su HTML
NO_PUBLICAR = ["caratula", "cabecilla", "cabecilla_texto", "html_relevancia"]   # caratula: D28
RE_CARATULA = re.compile(r"\b[cs]/")                # un título con "c/" o "s/" trae un pedazo de carátula
DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
RE_TOMO = re.compile(r"^\s*Fallos:\s*(\d+)\s*:\s*(\d+)\s*$")
RE_ETIQUETA = re.compile(r"<[^>]+>")
RE_BLANCOS = re.compile(r"\s+")
RE_SALTO = re.compile(r"[\r\n]+")


def columna(nombre):
    """idAnalisis -> id_analisis · numeroID -> numero_id · htmlRelevancia -> html_relevancia"""
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", nombre).lower()


def valor(campo, v):
    if v is None: return ""
    if isinstance(v, bool): return "1" if v else "0"
    if not isinstance(v, str): return json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else str(v)
    if campo not in SIN_CONVERTIR: v = html.unescape(v)
    return RE_SALTO.sub(" ", v).strip()


def sin_etiquetas(v):
    return RE_BLANCOS.sub(" ", html.unescape(RE_ETIQUETA.sub(" ", v or ""))).strip()


def leer_corpus(ruta):
    """Las llaves <tomo>_p<pagina> del corpus con su tipo de entrada y carátula. None si no está el archivo."""
    ruta = Path(ruta)
    if not ruta.exists(): return None
    with ruta.open(encoding="utf-8", newline="") as h:
        return {r["caso_id_canonico"]: (r.get("tipo_entrada", ""), r.get("case_name_indice", "")) for r in csv.DictReader(h)}


class Avance:
    """Un renglón que se reescribe: cuántos van, porcentaje, tiempo que lleva y tiempo que falta."""
    def __init__(self, que, total, cada=0.2):
        self.que, self.total, self.cada, self.t0, self.ultimo = que, max(total, 1), cada, time.time(), 0.0

    def mostrar(self, van, nota="", final=False):
        ahora = time.time()
        if not final and ahora - self.ultimo < self.cada: return
        self.ultimo = ahora
        lleva = ahora - self.t0
        falta = lleva / van * (self.total - van) if van else 0
        print(f"\r  {self.que}: {van} de {self.total} ({100 * van // self.total} %){nota} · lleva {lleva:.0f} s · "
              f"faltan unos {falta:.0f} s".ljust(110), end="\n" if final else "", flush=True)


def armar(carpeta, corpus):
    """Lee los acuerdos. Devuelve (columnas, filas por fallo, filas por fecha, campos que el sitio agregó)."""
    carpeta = Path(carpeta)
    archivos = sorted(carpeta.glob("ac_*_crudo.json"))
    if not archivos: sys.exit(f"No hay acuerdos bajados en {carpeta}.")
    inc = carpeta / "incompletos.json"
    incompletos = json.loads(inc.read_text(encoding="utf-8")) if inc.exists() else {}
    campos, filas, fechas, av = list(DEL_SITIO), [], [], Avance("leyendo acuerdos", len(archivos))
    for n, p in enumerate(archivos, 1):
        iso = f"{p.name[3:7]}-{p.name[7:9]}-{p.name[9:11]}"
        dia = f"{iso[8:]}/{iso[5:7]}/{iso[:4]}"
        regs = json.loads(p.read_text(encoding="utf-8"))
        con_tomo = en_corpus = 0
        for r in regs:
            if (r.get("fecha") or "").strip() != dia:
                sys.exit(f"\n{p.name}: un fallo trae la fecha {r.get('fecha')!r} y el archivo es del {dia}. No sigo.")
            for k in r:
                if k not in campos: campos.append(k)
            fila = {"fecha_iso": iso, "anio": iso[:4], "tomo": "", "pagina": "", "caso_id_canonico": "", "en_corpus": "",
                    "cabecilla_texto": sin_etiquetas(r.get("cabecilla")),
                    "relevancia_asteriscos": str((r.get("htmlRelevancia") or "").count("fa-asterisk fa-sm") or "")}
            m = RE_TOMO.match(r.get("tomoPagina") or "")
            if m:
                con_tomo += 1
                fila.update(tomo=m.group(1), pagina=m.group(2), caso_id_canonico=f"{m.group(1)}_p{m.group(2)}")
                if corpus is not None:
                    fila["en_corpus"] = "1" if fila["caso_id_canonico"] in corpus else "0"
                    en_corpus += fila["en_corpus"] == "1"
            elif (r.get("tomoPagina") or "").strip():
                sys.exit(f"\n{p.name}: tomoPagina con otra forma, {r['tomoPagina']!r}. No sigo.")
            fila.update({columna(k): valor(k, v) for k, v in r.items()})
            filas.append(fila)
        d = incompletos.get(iso, {})
        fechas.append({"fecha_iso": iso, "anio": iso[:4], "dia_semana": DIAS[date.fromisoformat(iso).weekday()],
                       "n_fallos": len(regs), "n_con_tomo_pagina": con_tomo,
                       "n_en_corpus": en_corpus if corpus is not None else "",
                       "n_que_el_sitio_no_entrega": len(d.get("posiciones_que_faltan", []))})
        av.mostrar(n, f" · {len(filas)} fallos", final=n == len(archivos))
    columnas = DERIVADAS + [columna(k) for k in campos]
    return columnas, filas, fechas, campos[len(DEL_SITIO):]


def escribir(ruta, columnas, filas, que):
    """Graba el CSV entero o nada, con fin de línea Unix."""
    ruta = Path(ruta); tmp = ruta.with_suffix(".tmp")
    av, paso = Avance(que, len(filas)), max(len(filas) // 200, 1)
    with tmp.open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=columnas, restval="", lineterminator="\n")
        w.writeheader()
        for n, f in enumerate(filas, 1):
            w.writerow(f)
            if n % paso == 0 or n == len(filas): av.mostrar(n, final=n == len(filas))
    tmp.replace(ruta)


def publicable(columnas, filas):
    """La tabla por fallo sin las columnas con nombres. Devuelve (columnas, filas, títulos que quedaron vacíos)."""
    cols = [c for c in columnas if c not in NO_PUBLICAR]
    out, vaciados = [], 0
    for f in filas:
        g = {c: f.get(c, "") for c in cols}
        if RE_CARATULA.search(g.get("titulo", "")): g["titulo"] = ""; vaciados += 1
        out.append(g)
    return cols, out, vaciados


def informe(columnas, filas, fechas, nuevos, corpus, vaciados=0):
    out = [f"tabla_acuerdos_sjconsulta v{__version__} · {date.today().isoformat()}", "",
           f"Fechas del calendario: {len(fechas)} · fallos: {len(filas)}"]
    ids = Counter(f["id_analisis"] for f in filas)
    out += [f"id_analisis distintos: {len(ids)} · repetidos: {len(filas) - len(ids)}"]
    if nuevos: out += [f"CAMPOS QUE EL SITIO AGREGÓ y este script no conocía (van al final de la tabla): {', '.join(nuevos)}"]
    faltan = sum(f["n_que_el_sitio_no_entrega"] for f in fechas)
    if faltan: out += [f"Fallos que el sitio no entrega: {faltan} (" + ", ".join(
        f"{f['fecha_iso']}: {f['n_que_el_sitio_no_entrega']}" for f in fechas if f["n_que_el_sitio_no_entrega"]) + ")"]
    out += ["", "Por año (fechas · fallos · con tomo y página · en el corpus):"]
    por = defaultdict(Counter)
    for f in fechas:
        c = por[f["anio"]]; c["fechas"] += 1; c["fallos"] += f["n_fallos"]; c["tomo"] += f["n_con_tomo_pagina"]; c["corpus"] += f["n_en_corpus"] or 0
    out += [f"  {a}: {c['fechas']} · {c['fallos']} · {c['tomo']} · {c['corpus'] if corpus is not None else 'sin corpus'}"
            for a, c in sorted(por.items(), reverse=True)]
    out += ["", "Columnas (cuántos fallos traen dato):"]
    fijas = []
    for k in columnas:
        vals = Counter(f.get(k, "") for f in filas)
        n = len(filas) - vals.get("", 0)
        out += [f"  {k}: {n} ({100 * n / len(filas):.1f} %)"]
        if len(vals) == 1: fijas.append(f"{k} (siempre {next(iter(vals)) or 'vacía'})")
    out += ["", "Columnas que no varían en ningún fallo (siguen en la tabla; quitarlas es decisión del operador):"]
    out += [f"  {x}" for x in fijas] or ["  ninguna"]
    out += ["", f"Versión publicable: {len(columnas) - len([c for c in columnas if c in NO_PUBLICAR])} columnas. "
            f"Quedan afuera {', '.join(c for c in columnas if c in NO_PUBLICAR)}. Títulos con un pedazo de carátula que "
            f"quedan vacíos: {vaciados}."]
    if nuevos: out += ["  OJO: los campos nuevos del sitio entran en la versión publicable sin revisar. Mirarlos antes de publicar."]
    if corpus is None: return out + ["", "No se leyó csjn_casos.csv: en_corpus queda vacía y no hay cruce."]
    ac = defaultdict(list)
    for f in filas:
        if f["caso_id_canonico"]: ac[f["caso_id_canonico"]].append(f)
    tomos = sorted({k.split("_p")[0] for k in ac}, key=int)
    co = {k: v for k, v in corpus.items() if k.split("_p")[0] in tomos}
    out += ["", f"Cruce con el corpus por tomo y página, tomos {tomos[0]} a {tomos[-1]}:",
            f"  fallos de acuerdos con tomo y página: {sum(map(len, ac.values()))} · llaves distintas: {len(ac)} "
            f"(comparten página: {sum(len(v) for v in ac.values() if len(v) > 1)})",
            f"  entradas del corpus en esos tomos: {len(co)} · con par en acuerdos: {len(set(co) & set(ac))} "
            f"({100 * len(set(co) & set(ac)) / max(len(co), 1):.1f} %)", "",
            "  tomo: en acuerdos · en el corpus · en los dos · solo en acuerdos · solo en el corpus"]
    for t in tomos:
        a = {k for k in ac if k.split("_p")[0] == t}; c = {k for k in co if k.split("_p")[0] == t}
        out += [f"  {t}: {len(a)} · {len(c)} · {len(a & c)} · {len(a - c)} · {len(c - a)}"]
    orden = lambda k: tuple(map(int, k.split("_p")))   # noqa: E731
    ultima = defaultdict(int)                          # la última página que el corpus tiene de cada tomo
    for k in co: ultima[k.split("_p")[0]] = max(ultima[k.split("_p")[0]], orden(k)[1])
    solo_ac, solo_co = sorted(set(ac) - set(co), key=orden), sorted(set(co) - set(ac), key=orden)
    despues = Counter(k.split("_p")[0] for k in solo_ac if orden(k)[1] > ultima[k.split("_p")[0]])
    solo_ac = [k for k in solo_ac if orden(k)[1] <= ultima[k.split("_p")[0]]]
    if despues: out += ["", "En acuerdos, con página posterior a la última que el corpus tiene de ese tomo (tomo sin terminar "
                        "de convertir; no se listan): " + ", ".join(f"tomo {t}: {n}" for t, n in sorted(despues.items()))]
    out += ["", f"En acuerdos con tomo y página y sin par en el corpus: {len(solo_ac)}"]
    out += [f"  {k} · {ac[k][0]['fecha_iso']} · {ac[k][0]['caratula'][:90]}" for k in solo_ac]
    out += ["", f"En el corpus (esos tomos) y sin par en acuerdos: {len(solo_co)}"]
    out += [f"  {k} · {co[k][0]} · {co[k][1][:90]}" for k in solo_co]
    return out


def main():
    ap = argparse.ArgumentParser(description="pasa a CSV la descarga de acuerdos de sjconsulta")
    ap.add_argument("--carpeta", default=str(CARPETA)); ap.add_argument("--casos", default=str(CASOS))
    ap.add_argument("--salida", default=None, help="carpeta donde escribir (por defecto, la misma de los acuerdos)")
    a = ap.parse_args()
    salida = Path(a.salida or a.carpeta); salida.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    print(f"tabla_acuerdos_sjconsulta v{__version__} · lee {a.carpeta} · escribe en {salida}\n")
    corpus = leer_corpus(a.casos)
    print(f"  corpus: {len(corpus)} entradas de {a.casos}" if corpus is not None else f"  corpus: no está {a.casos}")
    columnas, filas, fechas, nuevos = armar(a.carpeta, corpus)
    escribir(salida / "acuerdos_sjconsulta_fallos.csv", columnas, filas, "escribiendo fallos")
    cols_pub, filas_pub, vaciados = publicable(columnas, filas)
    escribir(salida / "acuerdos_sjconsulta_fallos_publicable.csv", cols_pub, filas_pub, "escribiendo la publicable")
    escribir(salida / "acuerdos_sjconsulta_fechas.csv", list(fechas[0]), fechas, "escribiendo fechas")
    txt = informe(columnas, filas, fechas, nuevos, corpus, vaciados)
    (salida / "tabla_acuerdos_informe.txt").write_text("\n".join(txt) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(txt))
    print(f"\nListo en {time.time() - t0:.0f} s. Quedaron en {salida}: acuerdos_sjconsulta_fallos.csv y su versión publicable ({len(filas)} filas), "
          f"acuerdos_sjconsulta_fechas.csv ({len(fechas)} filas) y tabla_acuerdos_informe.txt.")


if __name__ == "__main__":
    main()
