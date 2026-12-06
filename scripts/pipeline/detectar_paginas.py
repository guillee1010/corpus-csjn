#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
detectar_paginas.py

Detecta los headers de página dentro de los .md del corpus CSJN.

Heurística:
  - Para cada archivo, recorre línea por línea.
  - Cuando una línea (después de strip y reemplazo de NBSP) es exactamente
    el número del tomo, mira las vecinas i-3..i-1, i+1..i+2.
  - Si alguna vecina es un entero plausible (1..5000), la considera el
    número de página y registra la detección.
  - Si hay más de una vecina candidata, se queda con la más cercana al
    número del tomo.
  - Las apariciones del número del tomo en medio del cuerpo del texto, sin
    número plausible cerca, no se cuentan.

Uso (PowerShell o cualquier shell), desde la raíz del repo:
    python scripts/pipeline/detectar_paginas.py corpus output/mapa/mapa_paginas.csv output/catalogo/catalogo.csv

Forma general:
    python detectar_paginas.py <carpeta_corpus> [<salida_csv>] [<ruta_catalogo>]

Si no se pasa salida_csv, escribe mapa_paginas.csv en el directorio actual.
Si no se pasa ruta_catalogo, busca ../../output/catalogo/catalogo.csv desde el
directorio actual (sirve solo si se lo llama parado en scripts/pipeline/).

EL CATÁLOGO ES OBLIGATORIO (v1.02, H236). Esta etapa corre DESPUÉS de
construir_catalogo.py. Sin catálogo no hay interpolación B116 y el mapa sale
con 44 headers menos (46.936 filas en lugar de 46.980 sobre el corpus de
v45.0) sin que nada lo delate, así que el script sale con error y no escribe
nada si el catálogo no existe o no trae filas.

Asume que construir_catalogo.py está en la misma carpeta que este script
(usa su función extraer_tomo_de_filename).
"""

__version__ = "1.03"  # H237 (M70): los cinco CSV y el log se escriben con fin de línea Unix en cualquier sistema, y el log guarda las rutas relativas a la raíz del repo y con '/' (antes, como se pasaban por argumento, con la barra del sistema). Los CSV regenerados salen byte a byte iguales a los del repo; en el log cambian 5 líneas (la barra de las rutas). // 1.02 H236: el catalogo es obligatorio; sin catalogo (ruta inexistente o sin filas) sale con error y no escribe nada. Con catalogo la salida es byte a byte la de 1.01. // 1.01 H110 — B116: interpolacion de headers en paginas-apertura-de-seccion


import csv
import re
import sys
from collections import Counter
from pathlib import Path

# Importar la lógica de filename → tomo desde construir_catalogo.py
# para no duplicar parsers.
sys.path.insert(0, str(Path(__file__).parent))
from construir_catalogo import extraer_tomo_de_filename


# ---------------------------------------------------------------------------
# Detector
# ---------------------------------------------------------------------------

GAP_FLAG = 3  # Saltos > 3 páginas se reportan como sospechosos


def _es_numero(s, lo=1, hi=10000):
    """¿La cadena `s` (ya strip + sin NBSP) es un entero entre lo y hi?"""
    if not s.isdigit():
        return False
    n = int(s)
    return lo <= n <= hi


def _norm(linea):
    """Strip + reemplazo de NBSP por espacio + strip de nuevo."""
    return linea.replace('\xa0', ' ').strip()


def detectar_paginas_en_md(ruta_md, tomo, ventana=(3, 2), limpiar=True):
    """
    Detecta headers de página en un .md.

    Parámetros
    ----------
    ruta_md : str o Path
    tomo    : int — número del tomo del archivo
    ventana : tuple (atras, adelante) — cuántas líneas mirar a cada lado
              cuando se ve la línea-tomo. Default: 3 atrás, 2 adelante.
    limpiar : bool — si True (default) aplica post-procesamiento para
              filtrar duplicados consecutivos y outliers.

    Devuelve
    --------
    Si limpiar=True (default):
        tuple (detecciones, conteos_filtrado)
        - detecciones: list de (linea_header, pagina), 0-indexada
        - conteos_filtrado: dict con n filas filtradas por regla
    Si limpiar=False:
        list de tuplas (linea_header, pagina), sin filtrar.
    """
    with open(ruta_md, encoding='utf-8') as f:
        lineas = f.readlines()
    raw = detectar_en_lineas(lineas, tomo, ventana)
    if not limpiar:
        return raw
    return limpiar_detecciones(raw)


def detectar_en_lineas(lineas, tomo, ventana=(3, 2)):
    """Versión testeable: recibe lista de líneas en lugar de ruta."""
    tomo_str = str(tomo)
    atras, adelante = ventana

    detecciones = []
    for i, l in enumerate(lineas):
        if _norm(l) != tomo_str:
            continue
        # Buscar candidatas. El patrón editorial real tiene la página ANTES
        # del tomo (offset negativo), así que priorizamos negativas sobre
        # positivas. Dentro de cada signo, la más cercana gana.
        cand_atras = []   # offsets negativos: (distancia, pagina)
        cand_adelante = []  # offsets positivos
        for offset in range(-atras, adelante + 1):
            if offset == 0:
                continue
            j = i + offset
            if j < 0 or j >= len(lineas):
                continue
            s = _norm(lineas[j])
            if _es_numero(s):
                if offset < 0:
                    cand_atras.append((abs(offset), int(s)))
                else:
                    cand_adelante.append((abs(offset), int(s)))
        if cand_atras:
            cand_atras.sort()
            _, pagina = cand_atras[0]
        elif cand_adelante:
            cand_adelante.sort()
            _, pagina = cand_adelante[0]
        else:
            continue
        detecciones.append((i, pagina))

    return detecciones


# ---------------------------------------------------------------------------
# B116: interpolacion de headers en paginas-apertura-de-seccion
# ---------------------------------------------------------------------------
#
# En las paginas que abren una seccion del tomo (cada mes, "Acordadas y
# Resoluciones", etc.) la imprenta SUPRIME el running-head superior
# `NNNN / DE JUSTICIA DE LA NACION / 33X`: la pagina arranca directamente con
# un banner de seccion en mayusculas seguido del titulo del primer fallo. El
# detector principal keya en una linea == tomo con entero vecino, por lo que no
# emite header para esas paginas -> no entran al mapa -> `cruzar` las marca
# `pagina_no_en_mapa` (familia B009, lado cuerpo). Empiricamente ~11/tomo en
# 331-334.
#
# Recuperacion (REE: quirurgica, anclada a la fuente):
#   1) Guiada por catalogo: solo se interpola una pagina que el catalogo espera
#      como `pagina_inicio` (descarta colaterales sin caso, como la ultima
#      pagina de una seccion, o el inicio del Indice).
#   2) Anclada al banner: el `linea_header` sintetico apunta a la linea del
#      banner de seccion, que cumple el mismo rol estructural que la linea-tomo
#      en una pagina normal (ultima linea antes del titulo) -> el titulo queda
#      en banner+1, igual que los casos `ok`.
#   3) Region file-local: hueco interior (entre dos headers del mismo archivo)
#      o abridor de chunk (P == min_detectado - 1). Nunca toma paginas de otros
#      archivos.

_MESES = (r'ENERO|FEBRERO|MARZO|ABRIL|MAYO|JUNIO|JULIO|AGOSTO|'
          r'SEPTIEMBRE|OCTUBRE|NOVIEMBRE|DICIEMBRE')
RE_BANNER_SECCION = re.compile(
    rf'^({_MESES}|ACORDADAS Y RESOLUCIONES|ACORDADAS|RESOLUCIONES)$')


def cargar_paginas_catalogo(ruta_catalogo):
    """
    Devuelve {tomo: set(pagina_inicio)} a partir del catalogo.
    Si el catalogo no existe, devuelve {}.
    """
    p = Path(ruta_catalogo)
    if not p.exists():
        return {}
    paginas = {}
    with open(p, encoding='utf-8') as f:
        for row in csv.DictReader(f):
            t = int(row['tomo'])
            pg = int(row['pagina_inicio'])
            paginas.setdefault(t, set()).add(pg)
    return paginas


def _banner_en_rango(lineas, lo, hi):
    """Indice (0-based) de la ultima linea-banner en [lo, hi). None si no hay."""
    hit = None
    for k in range(max(0, lo), min(len(lineas), hi)):
        if RE_BANNER_SECCION.match(_norm(lineas[k])):
            hit = k
    return hit


def interpolar_secciones(detecciones, lineas, paginas_cat_tomo):
    """
    Emite headers sinteticos para paginas-apertura-de-seccion que el catalogo
    espera pero que no tienen running-head (suprimido por la imprenta).

    Parametros
    ----------
    detecciones : list de (linea_header, pagina) ya limpias para este archivo.
    lineas      : lineas del .md (para buscar el banner de seccion).
    paginas_cat_tomo : set de paginas-inicio que el catalogo espera para el tomo.

    Devuelve
    --------
    tuple (detecciones_aumentadas, inferidas, sin_banner)
      - detecciones_aumentadas: detecciones + sinteticas, ordenadas por linea.
      - inferidas: list de (linea_header, pagina) sinteticas emitidas.
      - sin_banner: list de (region_lo, region_hi, pagina) — paginas de catalogo
        en una region resoluble (hueco interior o abridor de chunk) para las que
        NO se hallo banner. Red de cobertura REE: no se interpolan, se loguean
        para inspeccion manual.
    """
    if not detecciones or not paginas_cat_tomo:
        return detecciones, [], []
    det = sorted(detecciones)
    detectadas = {p for _, p in det}
    inferidas = []
    sin_banner = []

    # (a) huecos interiores: catalogo espera P pero no esta entre dos headers.
    for (l0, p0), (l1, p1) in zip(det, det[1:]):
        if p1 - p0 > 1:
            for P in range(p0 + 1, p1):
                if P in paginas_cat_tomo and P not in detectadas:
                    bl = _banner_en_rango(lineas, l0 + 1, l1)
                    if bl is not None:
                        inferidas.append((bl, P))
                        detectadas.add(P)
                    else:
                        sin_banner.append((l0 + 1, l1, P))

    # (b) abridor de chunk: la primera pagina del archivo (P = min_detectado - 1).
    P = min(detectadas) - 1
    if P in paginas_cat_tomo and P not in detectadas:
        bl = _banner_en_rango(lineas, 0, det[0][0])
        if bl is not None:
            inferidas.append((bl, P))
            detectadas.add(P)
        else:
            sin_banner.append((0, det[0][0], P))

    return sorted(det + inferidas), inferidas, sin_banner


# ---------------------------------------------------------------------------
# Post-procesamiento: limpieza de falsos positivos
# ---------------------------------------------------------------------------

# Si dos detecciones tienen la misma página y están a menos de N líneas, la
# segunda es un duplicado del header (típicamente cuando la página coincide
# numéricamente con el tomo y ambas líneas matchean como "línea-tomo").
DUP_LINEAS_UMBRAL = 5

# Si una página rompe monotonía y se aleja más de M páginas de ambas vecinas,
# es un outlier (típicamente apariciones del número del tomo en cuerpo de
# texto que coinciden por azar con un número plausible cerca).
OUTLIER_PAGINAS_UMBRAL = 10


def filtrar_duplicados_consecutivos(detecciones, umbral_lineas=DUP_LINEAS_UMBRAL):
    """
    Elimina detecciones que tienen la misma página que la inmediata anterior
    y están a ≤ umbral_lineas líneas. Devuelve (lista_filtrada, n_filtradas).
    """
    if not detecciones:
        return detecciones, 0
    out = [detecciones[0]]
    n_filtradas = 0
    for ln, pg in detecciones[1:]:
        ln_prev, pg_prev = out[-1]
        if pg == pg_prev and (ln - ln_prev) <= umbral_lineas:
            n_filtradas += 1
            continue
        out.append((ln, pg))
    return out, n_filtradas


def filtrar_outliers(detecciones, umbral_paginas=OUTLIER_PAGINAS_UMBRAL):
    """
    Elimina detecciones cuya página difiere de ambas vecinas (anterior y
    siguiente en la misma lista) en más de umbral_paginas, mientras que
    las dos vecinas están razonablemente cerca entre sí.

    Captura tanto outliers descendentes (1591 → 338 → 1593) como
    ascendentes (19 → 339 → 21).

    Solo aplica a detecciones que tienen vecinas a ambos lados (no toca
    primera ni última).

    Devuelve (lista_filtrada, n_filtradas).
    """
    if len(detecciones) < 3:
        return detecciones, 0
    out = [detecciones[0]]
    n_filtradas = 0
    for k in range(1, len(detecciones) - 1):
        pg_prev = detecciones[k - 1][1]
        pg_curr = detecciones[k][1]
        pg_next = detecciones[k + 1][1]
        # Outlier: página actual lejos de ambas vecinas, mientras que las
        # vecinas están cerca entre sí (la secuencia continúa sin la actual).
        lejos_de_prev = abs(pg_curr - pg_prev) > umbral_paginas
        lejos_de_next = abs(pg_curr - pg_next) > umbral_paginas
        vecinas_cercanas = abs(pg_next - pg_prev) <= umbral_paginas
        if lejos_de_prev and lejos_de_next and vecinas_cercanas:
            n_filtradas += 1
            continue
        out.append(detecciones[k])
    out.append(detecciones[-1])
    return out, n_filtradas


def limpiar_detecciones(detecciones):
    """
    Aplica las dos reglas de post-procesamiento.
    Devuelve (detecciones_limpias, dict con conteos por regla).
    """
    d1, n_dup = filtrar_duplicados_consecutivos(detecciones)
    d2, n_out = filtrar_outliers(d1)
    return d2, {'duplicados_consecutivos': n_dup, 'outliers': n_out}


# ---------------------------------------------------------------------------
# Reporte por archivo
# ---------------------------------------------------------------------------

def diagnosticar(detecciones, archivo, tomo):
    """
    Devuelve un dict con métricas + lista de anomalías para reportar.
    No imprime nada por sí mismo.
    """
    n = len(detecciones)
    if n == 0:
        return {
            'archivo': archivo,
            'tomo': tomo,
            'n_headers': 0,
            'pagina_min': None,
            'pagina_max': None,
            'monotonia_pct': None,
            'gaps_grandes': [],
            'paginas_duplicadas': {},
            'fuera_de_orden': [],
            'anomalias': ['sin headers detectados'],
        }

    paginas = [p for _, p in detecciones]
    pagina_min = min(paginas)
    pagina_max = max(paginas)

    fuera_de_orden = []
    gaps_grandes = []
    for k in range(len(paginas) - 1):
        a, b = paginas[k], paginas[k + 1]
        if b < a:
            fuera_de_orden.append((detecciones[k], detecciones[k + 1]))
        elif b - a > GAP_FLAG:
            gaps_grandes.append((a, b, b - a))

    pares_ok = (n - 1) - len(fuera_de_orden)
    monotonia_pct = 100.0 * pares_ok / max(1, n - 1)

    repetidas = {p: c for p, c in Counter(paginas).items() if c > 1}

    anomalias = []
    if fuera_de_orden:
        anomalias.append(f"{len(fuera_de_orden)} pares fuera de orden")
    if gaps_grandes:
        gaps_orden = sorted(gaps_grandes, key=lambda x: -x[2])
        top = gaps_orden[:3]
        anomalias.append(
            f"{len(gaps_grandes)} gap(s) > {GAP_FLAG}p (mayores: " +
            ", ".join(f"{a}->{b} (d{d})" for a, b, d in top) + ")"
        )
    if repetidas:
        anomalias.append(f"{len(repetidas)} pagina(s) duplicada(s)")

    return {
        'archivo': archivo,
        'tomo': tomo,
        'n_headers': n,
        'pagina_min': pagina_min,
        'pagina_max': pagina_max,
        'monotonia_pct': monotonia_pct,
        'gaps_grandes': gaps_grandes,
        'paginas_duplicadas': repetidas,
        'fuera_de_orden': fuera_de_orden,
        'anomalias': anomalias,
    }


def resumen_linea(diag):
    """Una línea por archivo para el log de consola."""
    if diag['n_headers'] == 0:
        return f"  {diag['archivo']:<28}  0 headers   ! sin deteccion"
    base = (
        f"  {diag['archivo']:<28}  "
        f"{diag['n_headers']:>5} headers, "
        f"p.{diag['pagina_min']}-{diag['pagina_max']}, "
        f"monot.{diag['monotonia_pct']:>5.1f}%"
    )
    if diag.get('filtrado'):
        base += f"   [{diag['filtrado']}]"
    if diag['anomalias']:
        base += "   ! " + " | ".join(diag['anomalias'])
    return base


# ---------------------------------------------------------------------------
# Validación cruzada: rango detectado vs. rango del catálogo
# ---------------------------------------------------------------------------

def cargar_rangos_catalogo(ruta_catalogo):
    """
    Devuelve {tomo: (pagina_min, pagina_max)} a partir del catálogo.
    Si el catálogo no existe, devuelve {}.
    """
    p = Path(ruta_catalogo)
    if not p.exists():
        return {}
    rangos = {}
    with open(p, encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            t = int(row['tomo'])
            pg = int(row['pagina_inicio'])
            if t not in rangos:
                rangos[t] = [pg, pg]
            else:
                rangos[t][0] = min(rangos[t][0], pg)
                rangos[t][1] = max(rangos[t][1], pg)
    return {t: tuple(v) for t, v in rangos.items()}


def chequear_coherencia_tomo(diag, rango_catalogo_tomo):
    """
    Si el rango detectado en este archivo está totalmente fuera del rango
    del catálogo, o lo excede notablemente, devolver mensaje de aviso.
    """
    if rango_catalogo_tomo is None:
        return None
    cat_min, cat_max = rango_catalogo_tomo
    det_min, det_max = diag['pagina_min'], diag['pagina_max']
    if det_min is None:
        return None
    if det_max < cat_min or det_min > cat_max:
        return (f"rango detectado {det_min}-{det_max} "
                f"fuera del rango del catalogo ({cat_min}-{cat_max})")
    if det_min < cat_min - 5 or det_max > cat_max + 5:
        return (f"rango detectado {det_min}-{det_max} "
                f"excede el del catalogo ({cat_min}-{cat_max})")
    return None


# ---------------------------------------------------------------------------
# Recorrido del corpus + escritura del CSV
# ---------------------------------------------------------------------------

def descubrir_archivos(carpeta):
    """
    Devuelve lista de (Path, tomo) ordenada por (tomo, nombre).
    Filtra .md cuyo filename no permite extraer tomo, y los tomos 335 y 336.
    """
    carpeta = Path(carpeta)
    archivos = []
    descartados = []
    for p in sorted(carpeta.glob('*.md')):
        t = extraer_tomo_de_filename(p.name)
        if t is None:
            descartados.append((p.name, "no se pudo extraer tomo del nombre"))
            continue
        if t in (335, 336):
            descartados.append((p.name, f"tomo {t} excluido (problemas conocidos)"))
            continue
        archivos.append((p, t))
    archivos.sort(key=lambda x: (x[1], x[0].name))
    return archivos, descartados


def _exigir_catalogo(ruta_catalogo):
    """
    v1.02 (H236): el catalogo es obligatorio. Devuelve (rangos, paginas) o sale
    con error (codigo 1) ANTES de escribir nada si la ruta no existe o no trae
    filas. Hasta 1.01 la corrida seguia sin interpolacion B116, terminaba con
    codigo 0 y el mapa salia con 44 headers menos.
    """
    rangos = cargar_rangos_catalogo(ruta_catalogo) if ruta_catalogo else {}
    paginas = cargar_paginas_catalogo(ruta_catalogo) if ruta_catalogo else {}
    if rangos and paginas:
        return rangos, paginas
    if not ruta_catalogo or not Path(ruta_catalogo).exists():
        motivo = f"no existe: {ruta_catalogo}"
    else:
        motivo = f"existe pero no trae filas: {ruta_catalogo}"
    sys.stderr.write(
        "ERROR: detectar_paginas.py necesita el catalogo y " + motivo + "\n"
        "  Esta etapa corre DESPUES de construir_catalogo.py. Sin catalogo el mapa\n"
        "  sale con menos headers (no hay interpolacion B116) y no se nota.\n"
        "  Desde la raiz del repo:\n"
        "    python scripts/pipeline/construir_catalogo.py --input-dir corpus "
        "--output-catalogo output/catalogo/catalogo.csv "
        "--output-secciones output/catalogo/secciones_indices.csv\n"
        "    python scripts/pipeline/detectar_paginas.py corpus "
        "output/mapa/mapa_paginas.csv output/catalogo/catalogo.csv\n"
        "  No se escribio ningun archivo.\n")
    sys.exit(1)


# H237 (M70): raíz del repo, para escribir en el log rutas que no dependan del disco.
_REPO_ROOT = Path(__file__).resolve().parents[2]


def _ruta_para_log(ruta):
    """Ruta tal como va al log: relativa a la raíz del repo y con '/', para que
    el log salga igual desde cualquier disco y cualquier carpeta de trabajo.
    Si la ruta queda fuera del repo, va como se pasó, con '/'."""
    p = Path(ruta)
    try:
        return p.resolve().relative_to(_REPO_ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def procesar_corpus(carpeta_corpus, salida_csv, ruta_catalogo=None):
    # v1.02: antes de tocar el disco. Sin catalogo no se escribe nada.
    rangos_catalogo, paginas_catalogo = _exigir_catalogo(ruta_catalogo)

    archivos, descartados = descubrir_archivos(carpeta_corpus)

    # Preparar archivo de log paralelo a la consola
    salida_csv_path = Path(salida_csv)
    log_path = salida_csv_path.with_name(salida_csv_path.stem + '_log.txt')
    log_lines = []

    def emit(s=""):
        """Imprime y acumula para el log."""
        print(s)
        log_lines.append(s)

    emit(f"Carpeta corpus: {_ruta_para_log(carpeta_corpus)}")
    emit(f"Archivos a procesar: {len(archivos)}")
    if descartados:
        emit(f"Archivos descartados ({len(descartados)}):")
        for nombre, motivo in descartados:
            emit(f"  {nombre}: {motivo}")
    emit()

    emit(f"Catalogo cargado: rangos para {len(rangos_catalogo)} tomos, "
         f"paginas-inicio para {len(paginas_catalogo)} tomos")
    emit()

    filas_csv = []
    filas_filtradas = []  # registro de detecciones eliminadas en post-procesamiento
    filas_inferidas = []  # B116: headers sinteticos emitidos por interpolacion
    filas_sin_banner = []  # B116: paginas de catalogo sin banner (cobertura)
    diagnosticos = []
    archivos_con_anomalias = []
    total_dup = 0
    total_out = 0
    total_inf = 0

    for ruta, tomo in archivos:
        # Detectar crudas y filtrar para tener visibilidad de qué se descartó
        with open(ruta, encoding='utf-8') as f:
            lineas = f.readlines()
        raw = detectar_en_lineas(lineas, tomo)
        # Aplicar filtros uno por uno para registrar qué quedó afuera
        d_sin_dup, n_dup = filtrar_duplicados_consecutivos(raw)
        descartadas_dup = _descartadas(raw, d_sin_dup)
        for ln, pg in descartadas_dup:
            filas_filtradas.append({
                'tomo': tomo, 'archivo': ruta.name,
                'linea_header': ln, 'pagina': pg,
                'motivo': 'duplicado_consecutivo',
            })

        d_sin_out, n_out = filtrar_outliers(d_sin_dup)
        descartadas_out = _descartadas(d_sin_dup, d_sin_out)
        for ln, pg in descartadas_out:
            filas_filtradas.append({
                'tomo': tomo, 'archivo': ruta.name,
                'linea_header': ln, 'pagina': pg,
                'motivo': 'outlier',
            })

        detecciones = d_sin_out
        total_dup += n_dup
        total_out += n_out

        # B116: interpolar headers de paginas-apertura-de-seccion (suprimidos
        # por la imprenta). Guiado por catalogo + anclado al banner de seccion.
        detecciones, inferidas, sin_banner = interpolar_secciones(
            detecciones, lineas, paginas_catalogo.get(tomo, set()))
        for ln, pg in inferidas:
            filas_inferidas.append({
                'tomo': tomo, 'archivo': ruta.name,
                'linea_header': ln, 'pagina': pg,
            })
        for lo, hi, pg in sin_banner:
            filas_sin_banner.append({
                'tomo': tomo, 'archivo': ruta.name,
                'pagina': pg, 'region_lo': lo, 'region_hi': hi,
            })
        total_inf += len(inferidas)

        diag = diagnosticar(detecciones, ruta.name, tomo)

        if n_dup or n_out:
            partes = []
            if n_dup:
                partes.append(f"{n_dup} dup")
            if n_out:
                partes.append(f"{n_out} outlier(s)")
            diag['filtrado'] = " + ".join(partes) + " filtrado"
        else:
            diag['filtrado'] = ""

        coherencia = chequear_coherencia_tomo(diag, rangos_catalogo.get(tomo))
        if coherencia:
            diag['anomalias'].append(coherencia)

        diagnosticos.append(diag)
        if diag['anomalias']:
            archivos_con_anomalias.append(diag['archivo'])

        for linea_header, pagina in detecciones:
            filas_csv.append({
                'tomo': tomo,
                'archivo': ruta.name,
                'linea_header': linea_header,
                'pagina': pagina,
            })

        emit(resumen_linea(diag))

    total_headers = sum(d['n_headers'] for d in diagnosticos)
    emit()
    emit("=" * 70)
    emit(f"Total: {len(archivos)} archivos, {total_headers} headers detectados")
    emit(f"Filtrados en post-procesamiento: {total_dup} duplicados, {total_out} outliers")
    emit(f"Interpolados (B116, apertura-de-seccion): {total_inf} headers sinteticos")
    if filas_sin_banner:
        emit(f"  ! paginas de catalogo sin banner (no interpoladas): {len(filas_sin_banner)}")
        for r in filas_sin_banner:
            emit(f"    tomo {r['tomo']} {r['archivo']} pag {r['pagina']} "
                 f"(region L{r['region_lo']}-{r['region_hi']})")
    if archivos_con_anomalias:
        emit(f"Archivos con anomalias ({len(archivos_con_anomalias)}):")
        for a in archivos_con_anomalias:
            emit(f"  - {a}")
    else:
        emit("Sin anomalias reportadas.")
    emit("=" * 70)

    # Escribir mapa principal
    with open(salida_csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(
            f, fieldnames=['tomo', 'archivo', 'linea_header', 'pagina'],
            lineterminator="\n")
        writer.writeheader()
        writer.writerows(filas_csv)
    emit(f"\nCSV escrito: {_ruta_para_log(salida_csv_path)}  ({len(filas_csv)} filas)")

    # Escribir resumen por archivo
    resumen_path = salida_csv_path.with_name(salida_csv_path.stem + '_resumen.csv')
    with open(resumen_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'tomo', 'archivo', 'n_headers', 'pagina_min', 'pagina_max',
            'monotonia_pct', 'dup_filtrados', 'outliers_filtrados',
            'n_gaps_grandes', 'n_paginas_duplicadas_postfiltro',
            'n_pares_fuera_de_orden', 'anomalias',
        ], lineterminator="\n")
        writer.writeheader()
        for d, (ruta, tomo) in zip(diagnosticos, archivos):
            # n_dup y n_out por archivo: hay que mirar filas_filtradas
            n_dup_arch = sum(1 for r in filas_filtradas
                             if r['archivo'] == d['archivo'] and r['motivo'] == 'duplicado_consecutivo')
            n_out_arch = sum(1 for r in filas_filtradas
                             if r['archivo'] == d['archivo'] and r['motivo'] == 'outlier')
            writer.writerow({
                'tomo': d['tomo'],
                'archivo': d['archivo'],
                'n_headers': d['n_headers'],
                'pagina_min': d['pagina_min'] if d['pagina_min'] is not None else '',
                'pagina_max': d['pagina_max'] if d['pagina_max'] is not None else '',
                'monotonia_pct': f"{d['monotonia_pct']:.2f}" if d['monotonia_pct'] is not None else '',
                'dup_filtrados': n_dup_arch,
                'outliers_filtrados': n_out_arch,
                'n_gaps_grandes': len(d.get('gaps_grandes', [])),
                'n_paginas_duplicadas_postfiltro': len(d.get('paginas_duplicadas', {})),
                'n_pares_fuera_de_orden': len(d.get('fuera_de_orden', [])),
                'anomalias': ' | '.join(d['anomalias']) if d['anomalias'] else '',
            })
    emit(f"Resumen escrito: {_ruta_para_log(resumen_path)}  ({len(diagnosticos)} filas)")

    # Escribir filtradas
    filtradas_path = salida_csv_path.with_name(salida_csv_path.stem + '_filtradas.csv')
    with open(filtradas_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'tomo', 'archivo', 'linea_header', 'pagina', 'motivo'],
            lineterminator="\n")
        writer.writeheader()
        writer.writerows(filas_filtradas)
    emit(f"Filtradas escritas: {_ruta_para_log(filtradas_path)}  ({len(filas_filtradas)} filas)")

    # B116: escribir inferidas (headers sinteticos) para trazabilidad
    inferidas_path = salida_csv_path.with_name(salida_csv_path.stem + '_inferidas.csv')
    with open(inferidas_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'tomo', 'archivo', 'linea_header', 'pagina'], lineterminator="\n")
        writer.writeheader()
        writer.writerows(filas_inferidas)
    emit(f"Inferidas escritas: {_ruta_para_log(inferidas_path)}  ({len(filas_inferidas)} filas)")

    # B116: paginas de catalogo en region resoluble pero sin banner (cobertura)
    sin_banner_path = salida_csv_path.with_name(salida_csv_path.stem + '_sin_banner.csv')
    with open(sin_banner_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'tomo', 'archivo', 'pagina', 'region_lo', 'region_hi'],
            lineterminator="\n")
        writer.writeheader()
        writer.writerows(filas_sin_banner)
    emit(f"Sin-banner escritas: {_ruta_para_log(sin_banner_path)}  ({len(filas_sin_banner)} filas)")

    # Escribir log
    with open(log_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(log_lines))
    print(f"Log escrito: {log_path}")


def _descartadas(antes, despues):
    """Devuelve la lista de tuplas (linea, pagina) que están en `antes` pero
    no en `despues`. Asume que `despues` es subconjunto ordenado de `antes`."""
    set_despues = set(despues)
    return [t for t in antes if t not in set_despues]


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        sys.exit(1)
    carpeta_corpus = argv[1]
    salida_csv = argv[2] if len(argv) >= 3 else 'mapa_paginas.csv'
    ruta_catalogo = argv[3] if len(argv) >= 4 else '../../output/catalogo/catalogo.csv'
    procesar_corpus(carpeta_corpus, salida_csv, ruta_catalogo)


if __name__ == '__main__':
    main(sys.argv)
