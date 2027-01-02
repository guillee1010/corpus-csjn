#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_documentacion.py — candado de cifras documentadas (H231).

Compara lo que README, CODEBOOK, MAPA y el README de Dataverse (_meta/dataverse/README.md) afirman con
los CSV canónicos y falla si no coincide.
Es de SOLO LECTURA: no escribe nada (actualizar_codebook.py es el que repara el CODEBOOK).

Tres tablas declarativas, en _meta/documentacion/:
  variables.csv            una fila por columna documentada: archivo, variable, origen, universo.
                           origen  = archivo donde la variable vive como columna propia (distinto del
                                     archivo cuando la columna es una copia denormalizada).
                           universo = sobre qué filas se mide (ver UNIVERSOS). Es de la VARIABLE, no de
                                     cada cifra: un porcentaje se calcula sobre el universo de su variable.
  cifras_documentadas.csv  una fila por cifra o línea de cifras de la documentación (ver TIPOS DE FILA).
  versiones_historicas.csv menciones de versiones viejas que son históricas a propósito (“since parser v42.0”).

Qué chequea
  [1] CODEBOOK: tablas de archivos (§2), cifras en línea del diccionario (§3 a §7), tablas de valores (§8),
      valores de los datos sin fila en su tabla de §8 y versión del parser. Reutiliza actualizar_codebook.actualizar() en memoria.
  [2] Variables: cada columna de cada CSV está declarada y documentada; cada tipo que declara el CODEBOOK
      (integer, integer (0/1), string, string (si/no), boolean) contra los valores de ESE archivo.
  [3] Versiones: toda mención “script vX.Y” en los cuatro documentos, más la cadena de versiones del
      README, contra el __version__ del script. Una versión vieja pasa solo si está en versiones_historicas.csv.
  [4] Copias denormalizadas: cada copia declarada en variables.csv, igual a su origen fila por fila.
  [5] Cifras declaradas: cada fila de cifras_documentadas.csv contra los datos.
  [6] Cobertura (avisa, no bloquea): cifras de README, CODEBOOK y README de Dataverse que no están
      declaradas. Detecta porcentajes, números con separador de miles, decimales y, en el README, pares
      “`valor` N”.
  [7] Valores fuera de universo (informa, no bloquea): variables con valor en filas que no son de su universo.

TIPOS DE FILA de cifras_documentadas.csv (columnas: id, documento, ancla, tipo, fuente, selector, numero,
columnas, universo, hasta, conocidas, nota). El ancla es un texto que aparece UNA sola vez en el documento
(“Título >> texto” lo busca solo dentro de la sección de ese título). La tabla NO guarda las cifras: dice
dónde están (“numero” = cuál de los números que siguen al ancla; 1 si está vacío) y el candado lee la que el
documento dice hoy. Por eso no hay que tocar la tabla cuando cambian los datos y se actualiza el documento.
  universo        fuente = nombre del universo. Verifica el tamaño del universo.
  filas           fuente = archivo CSV canónico. Verifica su cantidad de filas.
  conteo          fuente = variable; selector = valor (“(vacio)”, “(no_vacio)” o varios valores separados
                  por “|”).
  porcentaje      igual que conteo, dividido por el tamaño del universo de la variable.
  distintos       fuente = variable. Cantidad de valores distintos no vacíos en su universo.
  suma            fuente = variable entera. Suma de la columna en su universo.
  distribucion    fuente = variable. Lee todos los pares “`valor` N” y “`valor` N (P %)” desde el ancla hasta
                  el fin de la línea (o hasta el texto de “hasta”) y verifica cada uno. selector: “parcial”
                  si la línea no lista todos los valores; “linea” para leer la línea desde su inicio.
  fila_archivo    fuente = CSV de resultados (ruta desde la raíz); selector = “columna=valor” que elige la
                  fila; columnas = las del CSV, en el orden de los números que siguen al ancla (“_” saltea).
                  Verifica la documentación contra el archivo de resultados guardado; NO recalcula.
  excepcion_tipo  fuente = “archivo:variable”: el tipo declarado no se cumple y está registrado.
  sello           fuente = manifest (ruta desde la raíz). Cantidad de archivos que verifica
                  generar_manifiesto.py --verify.
  no_verificable  cifra que el candado no sabe verificar desde el repo; nota = motivo. Queda listada.
  “universo” (columna): solo cuando el TEXTO nombra otra base (“311 entries”); el candado lo informa aparte.
  “conocidas”: “*” = discrepancia registrada en DEUDA_TECNICA (M78), avisa y no bloquea. En distribucion,
  lista de ítems separados por “;” (“valor”, “valor%”, “*%” = todos los porcentajes de la línea).

Uso (desde la raíz del repo)
  python scripts/tests/check_documentacion.py            # resumen
  python scripts/tests/check_documentacion.py --detalle  # además lista las no verificables y [7] completo

Exit 0 = sin FALLOS (puede haber avisos)   |   Exit 1 = hay al menos un FALLO
"""
__version__ = "0.4"  # H320: [1] falla si los datos traen un valor que su tabla del CODEBOOK §8 no lista. // 0.3: H316: tipo de fila “sello”, la cantidad de archivos del sello que dice el README. // 0.2: H231 (revisión previa al merge): universo y archivo de origen por variable (variables.csv); distribuciones y filas contra archivos de resultados; versiones en los cuatro documentos (README, CODEBOOK, MAPA y README de Dataverse) con tabla de históricas; la tabla de cifras guarda la posición y no el número; detector de cifras con la convención de cada documento; cobertura y valores fuera de universo. // 0.1 H231: primera versión (no llegó a main).

import argparse
import collections
import csv
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts" / "auxiliares"))
import actualizar_codebook as AC  # noqa: E402  (reutiliza cargar() y actualizar(); no duplica la lógica)
sys.path.insert(0, str(RAIZ / "scripts" / "pipeline"))
from generar_manifiesto import AUTORADAS  # noqa: E402  (las secciones del sello que listan archivos)

OUT = RAIZ / "output" / "parser"
META = RAIZ / "_meta" / "documentacion"
DV = "_meta/dataverse/README.md"   # el README que se publica en Dataverse
DOCS = {"README.md": RAIZ / "README.md", "CODEBOOK.md": RAIZ / "CODEBOOK.md", "MAPA.md": RAIZ / "MAPA.md",
        DV: RAIZ / DV}
CONVENCION = {"README.md": "es", "MAPA.md": "es", "CODEBOOK.md": "en", DV: "en"}   # es: 5.894 y 50,6 · en: 5,894 y 50.6
CON_CIFRAS = ("README.md", "CODEBOOK.md", DV)   # documentos donde [6] busca cifras sin declarar
CASOS = "csjn_casos.csv"
CLAVE = "caso_id_canonico"

# Universos: nombre -> (archivo que lo define, filtro, unidad). Filtro: “col=valor” y “col!=valor”, unidos
# por “;”. Unidad: None = una fila; o las columnas que identifican la unidad (se toma una fila por unidad).
VOTOS = "csjn_casos_votos.csv"
UNIVERSOS = {
    "casos":           (CASOS, "", None),                             # todas las entradas: fallos y sumarios
    "fallos":          (CASOS, "tipo_entrada=fallo", None),
    "quejas":          (CASOS, "tipo_entrada=fallo;es_queja=1", None),
    "votos":           (VOTOS, "", None),                             # una fila por juez y fallo
    "votos_con_texto": (VOTOS, "texto_voto!=", None),                 # filas de jueces con voto separado
    "votos_distintos": (VOTOS, "texto_voto!=", (CLAVE, "voto_firmantes")),   # un voto conjunto cuenta una vez
    "zonas":           ("csjn_casos_zonas.csv", "", None),
    "editorial":       ("csjn_casos_editorial.csv", "", None),
    "normas":          ("csjn_casos_normas.csv", "", None),
    "voces":           ("csjn_casos_voces.csv", "", None),
    "inconst":         ("csjn_casos_inconstitucionalidad.csv", "", None),   # solo los fallos con valor (H260)
}

TIPOS = {   # validadores de los tipos que usa el CODEBOOK; un valor vacío siempre se acepta
    "integer": lambda v: re.fullmatch(r"-?\d+", v) is not None,
    "integer (0/1)": lambda v: v in ("0", "1"),
    "string": lambda v: True,
    "string (si/no)": lambda v: v in ("si", "no"),
    "boolean": lambda v: v in ("True", "False"),
}

# Números que no son cifras del dataset y el detector de cobertura [6] saltea.
IGNORAR = [re.compile(p) for p in (
    r"CC-BY[ -]4\.0", r"(?i)version:? \d+\.\d+", r"DOI-10\.7910%2FDVN",   # licencia, versión del dataset, DOI
    r"^#+ \d+(?:\.\d+)*",                                    # numeración de títulos
    r"95% (?:CI|bootstrap)", r"B = [\d,.]+",                  # parámetros de método (IC, bootstrap)
)]

RE_VERSION = re.compile(r"""^__version__\s*=\s*["']([^"']+)["']""", re.M)
RE_PAR_CADENA = re.compile(r"(\w+) `([\d.]+)`")
RE_V = re.compile(r"(?<![\w.])v(\d+(?:\.\d+)+)")
RE_FILA_VAR = re.compile(r"^\|\s*`(\w+)`\s*\|\s*([^|]+?)\s*\|")
NUM = {   # número con separador de miles y decimales opcionales, y “%” opcional
    "es": re.compile(r"(?<![\w.,/])(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?)( ?%)?(?![\d/])"),
    "en": re.compile(r"(?<![\w.,/§])(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?)( ?%)?(?![\d/])"),
}
ITEM = {   # “`valor` N” con porcentaje opcional, y “vacío N”
    "es": re.compile(r"(?:`([^`]+)`|(vacío))\s+(\d{1,3}(?:\.\d{3})+|\d+)(?:\s+\((\d+(?:,\d+)?) ?%)?"),
    "en": re.compile(r"(?:`([^`]+)`|(null))\s+\(?(\d{1,3}(?:,\d{3})+|\d+)(?:\s+\((\d+(?:\.\d+)?) ?%)?"),
}


# ── utilidades ───────────────────────────────────────────────────────────────

def valor_num(tok, conv):
    """'50,6 %' (es) -> (50.6, 1) · '5,894' (en) -> (5894.0, 0). Devuelve (valor, decimales)."""
    t = tok.replace("%", "").strip()
    mil, dec = (".", ",") if conv == "es" else (",", ".")
    t = t.replace(mil, "")
    if dec in t:
        ent, d = t.split(dec, 1)
        return float(f"{ent}.{d}"), len(d)
    return float(t), 0


def escribe(x, dec, conv):
    """Número calculado, con los decimales y la coma o el punto del documento."""
    t = f"{x:.{dec}f}"
    return t.replace(".", ",") if conv == "es" else t


def coincide(calc, doc, dec):
    """El número escrito es un redondeo correcto del calculado, con los decimales que muestra."""
    return abs(calc - doc) <= 0.5 * 10 ** (-dec) + 1e-9


def leer_csv(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(l for l in f if not l.startswith("#")))


def cumple(fila, filtro):
    for c in (c for c in filtro.split(";") if c.strip()):
        if "!=" in c:
            k, v = c.split("!=", 1)
            if fila.get(k) == v:
                return False
        else:
            k, v = c.split("=", 1)
            if fila.get(k) != v:
                return False
    return True


class Datos:
    """Los CSV canónicos, las variables declaradas y los universos."""

    def __init__(self, T, variables):
        self.T = T
        self.vars = variables
        self.propias = collections.defaultdict(list)   # variable -> filas donde es columna propia
        for v in variables:
            if v["archivo"] == v["origen"]:
                self.propias[v["variable"]].append(v)
        self._u = {}

    def filas_u(self, universo):
        if universo not in self._u:
            arch, filtro, unidad = UNIVERSOS[universo]
            filas = [r for r in self.T[arch][1] if cumple(r, filtro)]
            if unidad:
                filas = list({tuple(r[c] for c in unidad): r for r in reversed(filas)}.values())
            self._u[universo] = filas
        return self._u[universo]

    def tam(self, universo):
        return len(self.filas_u(universo))

    def variable(self, fuente):
        """'variable' o 'archivo:variable' -> fila de variables.csv donde es columna propia."""
        arch, _, var = fuente.rpartition(":")
        cand = [v for v in self.propias.get(var, []) if not arch or v["archivo"] == arch]
        if len(cand) != 1:
            raise ValueError(f"“{fuente}” corresponde a {len(cand)} columnas propias en variables.csv "
                             f"(usar “archivo:variable” si el nombre se repite)")
        return cand[0]

    def filas_de(self, archivo, universo):
        """Filas de `archivo` que pertenecen a `universo`."""
        arch_u, filtro, unidad = UNIVERSOS[universo]
        h, filas = self.T[archivo]
        if archivo == arch_u:
            return self.filas_u(universo)
        if arch_u == CASOS and CLAVE in h and not unidad:
            ids = {r[CLAVE] for r in self.filas_u(universo)}
            return [r for r in filas if r[CLAVE] in ids]
        raise ValueError(f"el universo “{universo}” no se puede aplicar a {archivo}")


def leer_diccionario(cb):
    """Variables documentadas en §3 a §7 del CODEBOOK: (archivo, variable, tipo o None, n° de línea)."""
    ini = next(i for i, l in enumerate(cb) if l.startswith("## 3."))
    fin = next(i for i, l in enumerate(cb) if l.startswith("## 8."))
    res, archivo, denorm = [], None, False
    for i in range(ini, fin):
        l = cb[i]
        m = AC.RE_DICC_ARCHIVO.match(l)
        if m:
            archivo, denorm = m.group(1), False
            continue
        if l.startswith("### "):
            denorm = l.startswith("### Denormalized")
            continue
        if denorm and l.startswith("`"):     # lista en prosa de campos denormalizados
            res += [(archivo, v, None, i + 1) for v in re.findall(r"`(\w+)`", l.split("—")[0])]
            denorm = False
            continue
        m = RE_FILA_VAR.match(l)
        if m and archivo:
            res.append((archivo, m.group(1), m.group(2), i + 1))
    return res


def versiones_reales():
    """{nombre de script: __version__} para scripts/ (sin los PoC por sesión de diagnostico/ y auditoria/)."""
    res, repetidos = {}, set()
    for p in sorted((RAIZ / "scripts").rglob("*.py")):
        rel = p.relative_to(RAIZ / "scripts").parts
        if rel[0] in ("diagnostico", "auditoria") and len(rel) > 2:
            continue
        m = RE_VERSION.search(p.read_text(encoding="utf-8", errors="replace"))
        if m:
            if p.stem in res:
                repetidos.add(p.stem)
            res[p.stem] = m.group(1)
    return {k: v for k, v in res.items() if k not in repetidos}


# ── chequeos ─────────────────────────────────────────────────────────────────

def check_variables(D, dicc, excepciones):
    """[2] Declaración, documentación y tipos. Devuelve (fallos, avisos, n_tipos)."""
    fallos, avisos, n = [], [], 0
    decl = {(v["archivo"], v["variable"]): v for v in D.vars}
    docu = {(a, v) for a, v, _, _ in dicc}
    for archivo, (h, _) in D.T.items():
        for col in h:
            if (archivo, col) not in decl:
                fallos.append(f"{archivo} · {col}: columna sin fila en variables.csv")
            elif (archivo, col) not in docu:
                fallos.append(f"{archivo} · {col}: columna sin documentar en el diccionario del CODEBOOK")
    for (archivo, col), v in decl.items():
        if archivo not in D.T or col not in D.T[archivo][0]:
            fallos.append(f"variables.csv declara {archivo} · {col}, que no existe en los datos")
            continue
        if v["origen"] not in D.T or col not in D.T[v["origen"]][0]:
            fallos.append(f"variables.csv: el origen de {archivo} · {col} ({v['origen']}) no tiene esa columna")
        if v["universo"] not in UNIVERSOS:
            fallos.append(f"variables.csv: {archivo} · {col} sin universo válido (“{v['universo']}”)")
    usadas = set()
    for archivo, col, tipo, _ in dicc:
        if tipo is None or archivo not in D.T or col not in D.T[archivo][0]:
            continue
        if tipo not in TIPOS:
            fallos.append(f"{archivo} · {col}: el CODEBOOK declara un tipo que el candado no conoce (“{tipo}”)")
            continue
        n += 1
        malos = collections.Counter(r[col] for r in D.T[archivo][1] if r[col] != "" and not TIPOS[tipo](r[col]))
        if not malos:
            continue
        msg = f"{archivo} · {col} declara “{tipo}” pero trae {dict(malos.most_common(4))}"
        if (archivo, col) in excepciones:
            usadas.add((archivo, col))
            avisos.append(f"[{excepciones[(archivo, col)]}] conocida: {msg}")
        else:
            fallos.append(msg)
    for k, id_ in excepciones.items():
        if k not in usadas:
            avisos.append(f"[{id_}] conocida que ya no falla: {k[0]} · {k[1]} cumple su tipo; quitar la fila")
    return fallos, avisos, n


def check_versiones(docs, historicas):
    """[3] Devuelve (fallos, avisos, n_vigentes, n_historicas, n_sin_script)."""
    reales = versiones_reales()
    fallos, avisos, n_ok, n_hist, sin_script = [], [], 0, 0, 0
    re_nombre = re.compile(r"(?<!\w)(" + "|".join(sorted(map(re.escape, reales), key=len, reverse=True))
                           + r")(?:\.py)?(?!\w|\.csv|/)")
    usadas = set()
    for doc, lineas in docs.items():
        for i, l in enumerate(lineas):
            if doc == "README.md" and l.startswith("Versiones de la cadena:"):
                for nombre, v in RE_PAR_CADENA.findall(l):
                    if nombre not in reales:
                        fallos.append(f"README L{i + 1}: la cadena lista “{nombre}”, que no es un script con __version__")
                    elif reales[nombre] != v:
                        fallos.append(f"README L{i + 1}: dice {nombre} {v}; el script tiene __version__ = {reales[nombre]}")
                    else:
                        n_ok += 1
                continue
            nombres = list(re_nombre.finditer(l))
            atribuidas = set()
            for k, mn in enumerate(nombres):
                tope = nombres[k + 1].start() if k + 1 < len(nombres) else len(l)
                for mv in RE_V.finditer(l, mn.end(), min(tope, mn.end() + 70)):
                    atribuidas.add(mv.start())
                    nombre, v = mn.group(1), mv.group(1)
                    hist = next((j for j, r in enumerate(historicas)
                                 if r["documento"] == doc and r["script"] == nombre and r["version"] == v
                                 and r["ancla"] in l), None)
                    if hist is not None:
                        usadas.add(hist)
                        n_hist += 1
                    elif reales[nombre] == v:
                        n_ok += 1
                    else:
                        fallos.append(f"{doc} L{i + 1}: dice {nombre} v{v}; el script tiene __version__ = "
                                      f"{reales[nombre]} (si es una mención histórica, declararla en versiones_historicas.csv)")
            sin_script += sum(1 for mv in RE_V.finditer(l) if mv.start() not in atribuidas)
    for j, r in enumerate(historicas):
        if j not in usadas:
            avisos.append(f"versiones_historicas.csv: “{r['ancla']}” ({r['script']} v{r['version']}) ya no está "
                          f"en {r['documento']}; quitar la fila")
    return fallos, avisos, n_ok, n_hist, sin_script


def check_copias(D):
    """[4] Cada copia declarada (origen distinto del archivo) igual a su origen, fila por fila."""
    fallos, n = [], 0
    for v in D.vars:
        if v["archivo"] == v["origen"] or v["archivo"] not in D.T or v["origen"] not in D.T:
            continue
        col = v["variable"]
        if col not in D.T[v["archivo"]][0] or col not in D.T[v["origen"]][0]:
            continue
        n += 1
        origen = {r[CLAVE]: r[col] for r in D.T[v["origen"]][1]}
        malas = sum(1 for r in D.T[v["archivo"]][1] if origen.get(r[CLAVE]) != r[col])
        if malas:
            fallos.append(f"{v['archivo']} · {col}: {malas} filas distintas de {v['origen']}")
    return fallos, n


class Problema(Exception):
    """La fila no se puede evaluar (ancla, fuente o declaración): siempre es FALLO."""


def ubicar(row, lineas):
    """Línea del ancla. “Título >> texto” busca el texto solo dentro de la sección de ese título.
    Devuelve (índice de línea, línea, inicio del ancla, fin del ancla, fin del tramo a leer)."""
    seccion, sep, ancla = row["ancla"].rpartition(" >> ")
    desde, hasta_l = 0, len(lineas)
    if sep:
        tit = [i for i, l in enumerate(lineas) if l.startswith("#") and seccion in l]
        if len(tit) != 1:
            raise Problema(f"el título “{seccion}” aparece {len(tit)} veces en {row['documento']} (debe ser 1)")
        desde = tit[0] + 1
        hasta_l = next((i for i in range(desde, len(lineas)) if lineas[i].startswith("#")), len(lineas))
    hits = [i for i in range(desde, hasta_l) if ancla in lineas[i]]
    if len(hits) != 1:
        raise Problema(f"el ancla “{row['ancla']}” aparece {len(hits)} veces en {row['documento']} (debe ser 1)")
    i, l = hits[0], lineas[hits[0]]
    pos = l.index(ancla)
    fin = len(l)
    if row["hasta"]:
        fin = l.find(row["hasta"], pos + len(ancla))
        if fin < 0:
            raise Problema(f"no se encuentra “{row['hasta']}” después del ancla “{row['ancla']}”")
    return i, l, pos, pos + len(ancla), fin


def numero(row, l, tras, fin, conv, porcentaje=False):
    """El número que la fila señala: el n-ésimo después del ancla (columna “numero”; 1 si está vacía).
    La tabla no guarda la cifra: se lee la que el documento dice hoy."""
    n = int(row["numero"] or 1)
    toks = list(NUM[conv].finditer(l, tras, fin))
    if len(toks) < n:
        raise Problema(f"después del ancla “{row['ancla']}” hay {len(toks)} número(s) y la fila pide el {n}.º")
    m = toks[n - 1]
    if bool(m.group(2)) != porcentaje:
        raise Problema(f"el {n}.º número después del ancla “{row['ancla']}” es “{m.group(0).strip()}” y la fila "
                       f"espera {'un porcentaje' if porcentaje else 'una cifra que no sea porcentaje'}")
    return m


def archivos_del_sello(ruta):
    """Cuántos archivos verifica generar_manifiesto.py --verify con ese manifest."""
    g = json.loads(ruta.read_text(encoding="utf-8"))
    return (sum(len(g.get(c, {}).get("files", {})) for c in ("corpus", *AUTORADAS))
            + len(g.get("inputs", {})) + len(g.get("outputs", {})))


def evaluar(row, D, lineas, conv):
    """[5] Evalúa una fila. Devuelve (problemas {ítem: mensaje}, tramos cubiertos [(i, ini, fin)], n_cifras)."""
    i, l, pos, tras, fin = ubicar(row, lineas)
    tipo = row["tipo"]
    if tipo == "no_verificable":
        toks = list(NUM[conv].finditer(l, tras, fin))
        if row["numero"]:
            n = int(row["numero"])
            if len(toks) < n:
                raise Problema(f"después del ancla “{row['ancla']}” hay {len(toks)} número(s) y la fila pide el {n}.º")
            toks = [toks[n - 1]]
        return {}, [(i, m.start(1), m.end()) for m in toks], len(toks)

    if tipo == "fila_archivo":
        arch, (k, _, v) = RAIZ / row["fuente"], row["selector"].partition("=")
        if not arch.exists():
            raise Problema(f"no existe {row['fuente']}")
        filas = [r for r in leer_csv(arch) if r.get(k) == v]
        if len(filas) != 1:
            raise Problema(f"{row['fuente']}: {len(filas)} filas con {row['selector']} (debe ser 1)")
        cols = row["columnas"].split(",")
        toks = list(NUM[conv].finditer(l, tras, fin))
        if len(toks) != len(cols):
            raise Problema(f"después del ancla “{row['ancla']}” hay {len(toks)} números y la fila declara "
                           f"{len(cols)} columnas")
        probs, tramos = {}, []
        for m, col in zip(toks, cols):
            if col == "_":
                continue
            doc, dec = valor_num(m.group(1), conv)
            calc = float(filas[0][col]) * (100 if m.group(2) else 1)
            tramos.append((i, m.start(1), m.end()))
            if not coincide(calc, doc, dec):
                probs[col] = f"{col}: dice “{m.group(0).strip()}” y {arch.name} trae {filas[0][col]}"
        return probs, tramos, len(tramos)

    if tipo == "sello":
        ruta = RAIZ / row["fuente"]
        if not ruta.exists():
            raise Problema(f"no existe {row['fuente']}")
        m = numero(row, l, tras, fin, conv)
        doc, _ = valor_num(m.group(1), conv)
        calc = archivos_del_sello(ruta)
        return ({} if calc == doc else {"*": f"dice “{m.group(1)}” y {row['fuente']} verifica {calc} archivos"}), \
            [(i, m.start(1), m.end())], 1

    if tipo in ("universo", "filas"):
        m = numero(row, l, tras, fin, conv)
        doc, _ = valor_num(m.group(1), conv)
        if tipo == "filas":
            if row["fuente"] not in D.T:
                raise Problema(f"no existe el archivo “{row['fuente']}” entre los CSV canónicos")
            calc, que = len(D.T[row["fuente"]][1]), f"{row['fuente']} tiene {{}} filas"
        else:
            if row["fuente"] not in UNIVERSOS:
                raise Problema(f"universo “{row['fuente']}” no definido")
            calc, que = D.tam(row["fuente"]), f"el universo {row['fuente']} tiene {{}}"
        return ({} if calc == doc else {"*": f"dice “{m.group(1)}” y {que.format(calc)}"}), \
            [(i, m.start(1), m.end())], 1

    try:
        var = D.variable(row["fuente"])
    except ValueError as e:
        raise Problema(str(e))
    u = row["universo"] or var["universo"]
    if u not in UNIVERSOS:
        raise Problema(f"universo “{u}” no definido")
    try:
        filas = D.filas_de(var["archivo"], u)
    except ValueError as e:
        raise Problema(str(e))
    col, total = var["variable"], D.tam(u)
    cuenta = collections.Counter(r[col] for r in filas)
    sobre = f"sobre {u} ({total})"

    if tipo in ("conteo", "porcentaje", "distintos", "suma"):
        m = numero(row, l, tras, fin, conv, porcentaje=(tipo == "porcentaje"))
        doc, dec = valor_num(m.group(1), conv)
        if tipo == "distintos":
            calc = float(len([k for k in cuenta if k != ""]))
        elif tipo == "suma":
            calc = float(sum(int(k) * n for k, n in cuenta.items() if k != ""))
        else:
            if row["selector"] == "(no_vacio)":
                n = sum(c for k, c in cuenta.items() if k != "")
            else:
                n = sum(cuenta.get("" if s == "(vacio)" else s, 0) for s in row["selector"].split("|"))
            calc = float(n) if tipo == "conteo" else n / total * 100
        ok = coincide(calc, doc, dec)
        return ({} if ok else {"*": f"dice “{m.group(0).strip()}” y los datos dan {escribe(calc, dec, conv)} {sobre}"}), \
            [(i, m.start(1), m.end())], 1

    if tipo == "distribucion":
        probs, tramos, vistos = {}, [], set()
        opciones = set(row["selector"].split(","))
        for m in ITEM[conv].finditer(l, 0 if "linea" in opciones else pos, fin):
            valor = "" if m.group(2) else m.group(1)
            nombre = valor or "(vacio)"
            vistos.add(valor)
            n_doc, _ = valor_num(m.group(3), conv)
            tramos.append((i, m.start(3), m.end(3)))
            if cuenta.get(valor, 0) != n_doc:
                probs[nombre] = f"`{nombre}` dice {m.group(3)} y los datos dan {cuenta.get(valor, 0)} {sobre}"
            if m.group(4):
                p_doc, dec = valor_num(m.group(4), conv)
                tramos.append((i, m.start(4), m.end(4)))
                calc = cuenta.get(valor, 0) / total * 100
                if not coincide(calc, p_doc, dec):
                    probs[nombre + "%"] = (f"`{nombre}` dice {m.group(4)} % y los datos dan "
                                           f"{escribe(calc, dec, conv)} % {sobre}")
        if not vistos:
            raise Problema(f"no se encontró ningún par “`valor` N” después del ancla “{row['ancla']}”")
        if "parcial" not in opciones:
            faltan = {k: n for k, n in cuenta.items() if k != "" and k not in vistos}
            if faltan:
                probs["(faltan)"] = f"valores de los datos que la línea no lista: {dict(sorted(faltan.items()))}"
        return probs, tramos, len(tramos)

    raise Problema(f"tipo de fila desconocido: “{tipo}”")


def es_conocida(item, conocidas):
    return "*" in conocidas or item in conocidas or (item.endswith("%") and "*%" in conocidas)


def check_cifras(D, cifras, docs):
    """[5] Devuelve (fallos, avisos, cubiertas, no_verificables, otro_universo, n_cifras, n_ok)."""
    fallos, avisos, n_cifras, n_ok = [], [], 0, 0
    cubiertas = collections.defaultdict(list)
    no_verif, otro_u = [], []
    for row in cifras:
        if row["tipo"] == "excepcion_tipo":
            continue
        doc, conocidas = row["documento"], {c for c in row["conocidas"].split(";") if c}
        try:
            probs, tramos, n = evaluar(row, D, docs[doc], CONVENCION[doc])
        except Problema as e:
            fallos.append(f"[{row['id']}] {doc}: {e}")
            continue
        for i, a, b in tramos:
            cubiertas[doc].append((i, a, b))
        if row["tipo"] == "no_verificable":
            no_verif.append((row, n))
            continue
        n_cifras += n
        n_ok += n - len([k for k in probs if k != "(faltan)"])
        if row["universo"]:
            otro_u.append(row)
        for item, msg in probs.items():
            if es_conocida(item, conocidas):
                avisos.append(f"[{row['id']}] conocida: {doc}, {msg}")
            else:
                fallos.append(f"[{row['id']}] {doc}: {msg}")
        for c in sorted(conocidas):
            sigue = any(es_conocida(item, {c}) for item in probs)
            if not sigue:
                avisos.append(f"[{row['id']}] “{c}” figura como conocida y ya coincide: quitarla de “conocidas”")
    return fallos, avisos, cubiertas, no_verif, otro_u, n_cifras, n_ok


def cobertura(docs, cubiertas):
    """[6] Cifras candidatas sin cubrir: porcentajes, números con separador de miles, decimales y “`valor` N”."""
    res = {}
    for doc in CON_CIFRAS:
        conv, sin = CONVENCION[doc], []
        mil, dec = (".", ",") if conv == "es" else (",", ".")
        por_linea = collections.defaultdict(list)
        for i, a, b in cubiertas.get(doc, []):
            por_linea[i].append((a, b))
        for i, l in enumerate(docs[doc]):
            ignorados = [m.span() for p in IGNORAR for m in p.finditer(l)]
            for m in NUM[conv].finditer(l):
                tok = m.group(1)
                candidata = (bool(m.group(2)) or mil in tok or dec in tok   # “`valor` N” solo en el README:
                             or (conv == "es" and re.search(r"`\s+$", l[:m.start()]) is not None))  # en el CODEBOOK lo cubre [1]
                if not candidata:
                    continue
                if any(a <= m.start() < b for a, b in ignorados):
                    continue
                if any(a < m.end() and m.start() < b for a, b in por_linea[i]):
                    continue
                sin.append((i + 1, m.group(0).strip(), l[max(0, m.start() - 35):m.start()].strip()))
        res[doc] = sin
    return res


def fuera_de_universo(D):
    """[7] Variables con valor no vacío en filas de su archivo que no pertenecen a su universo."""
    res = []
    for v in D.vars:
        if v["archivo"] != v["origen"] or v["universo"] not in UNIVERSOS or v["archivo"] not in D.T:
            continue
        col = v["variable"]
        if col not in D.T[v["archivo"]][0]:
            continue
        try:
            dentro = {id(r) for r in D.filas_de(v["archivo"], v["universo"])}
        except ValueError:
            continue
        c = collections.Counter(r[col] for r in D.T[v["archivo"]][1] if id(r) not in dentro and r[col] != "")
        if c:
            res.append((v, c))
    return res


NO_CUBIERTO = """NO CUBIERTO (el candado no lo verifica; no lo da por bueno)
  · Si el universo declarado para una variable es el correcto: lo declara el operador en variables.csv.
  · El sentido de las descripciones (qué significa una variable o un valor).
  · Las cifras de validación (κ, acuerdo): se comparan con el archivo de resultados guardado en
    output/validacion/, no se recalculan (el cache de sjconsulta no está en el repo).
  · Números sin separador de miles en prosa que no estén declarados, fechas y parámetros de método
    (bootstrap, intervalo de confianza).
  · Versiones escritas sin el nombre del script al lado (“desde v43.3”).
  · Scripts sin __version__ y documentos fuera del repo (Dataverse, tesis)."""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--detalle", action="store_true", help="lista las cifras no verificables y [7] completo")
    args = ap.parse_args()

    docs = {n: p.read_text(encoding="utf-8").split("\n") for n, p in DOCS.items()}
    T = AC.cargar(OUT)
    version_parser = versiones_reales()["parser"]
    variables = leer_csv(META / "variables.csv")
    cifras = leer_csv(META / "cifras_documentadas.csv")
    historicas = leer_csv(META / "versiones_historicas.csv")
    D = Datos(T, variables)
    dicc = leer_diccionario(docs["CODEBOOK.md"])
    excepciones = {tuple(r["fuente"].split(":", 1)): r["id"] for r in cifras if r["tipo"] == "excepcion_tipo"}
    F, A = [], []

    def cierra(n, titulo, fallos, avisos=()):
        print(f"[{n}] {titulo}: {'CLEAN' if not fallos else f'FALLA ({len(fallos)})'}")
        F.extend((n, m) for m in fallos)
        A.extend((n, m) for m in avisos)

    cub_ac, sin_fila = [], []
    cambios = AC.actualizar(list(docs["CODEBOOK.md"]), T, version_parser, AC.cargar_origenes(), cub_ac, sin_fila)
    cierra(1, f"CODEBOOK, tablas y cifras en línea ({len(cub_ac)} números)",
           [f"CODEBOOK L{n}: dice “{v[:80]}” · los datos dan “{nv[:80]}”" for n, v, nv in cambios]
           + [f"CODEBOOK L{n}: a la tabla de `{col}` le faltan valores de los datos: {s}" for n, col, s in sin_fila])

    f2, a2, n2 = check_variables(D, dicc, excepciones)
    cierra(2, f"Variables: {len(variables)} declaradas, {n2} tipos contra los valores", f2, a2)

    f3, a3, n_ok, n_hist, sin_script = check_versiones(docs, historicas)
    cierra(3, f"Versiones en los cuatro documentos ({n_ok} vigentes, {n_hist} históricas declaradas)", f3, a3)

    f4, n4 = check_copias(D)
    cierra(4, f"Copias denormalizadas contra su origen ({n4} columnas)", f4)

    f5, a5, cubiertas, no_verif, otro_u, n_cifras, n_ok5 = check_cifras(D, cifras, docs)
    cierra(5, f"Cifras declaradas ({n_cifras} cifras en {len(cifras)} filas; {n_ok5} coinciden)", f5, a5)

    cubiertas["CODEBOOK.md"] += cub_ac
    sin = cobertura(docs, cubiertas)
    n_nv = sum(n for _, n in no_verif)
    print(f"[6] Cobertura (avisa, no bloquea): {n_nv} cifras declaradas como no verificables · sin declarar: "
          + " · ".join(f"{d} {len(v)}" for d, v in sin.items()))
    for d, v in sin.items():
        A.extend((6, f"cifra sin declarar en {d} L{n}: “{tok}” (… {antes}). Agregarla a cifras_documentadas.csv")
                 for n, tok, antes in v)
    if otro_u:
        print(f"    {len(otro_u)} fila(s) sobre un universo distinto al de su variable, porque el texto lo nombra: "
              + ", ".join(f"{r['id']} ({r['universo']})" for r in otro_u))
    if args.detalle:
        for row, n in no_verif:
            print(f"    no verificable [{row['id']}] {row['documento']} “{row['ancla'][:50]}”: {row['nota']}")

    fu = fuera_de_universo(D)
    print(f"[7] Valores fuera de universo (informa): {len(fu)} variables tienen valor en filas que no son de su universo")
    for v, c in (fu if args.detalle else fu[:0]):
        print(f"    {v['archivo']} · {v['variable']} (universo {v['universo']}): {dict(c.most_common(3))}")
    if not args.detalle:
        print("    (lista completa de [6] y [7] con --detalle)")

    print("\nAVISOS (no bloquean)")
    for n, m in A:
        print(f"  [{n}] {m}")
    if not A:
        print("  (ninguno)")
    print("\nFALLOS (bloquean)")
    for n, m in F:
        print(f"  [{n}] {m}")
    if not F:
        print("  (ninguno)")
    print("\n" + NO_CUBIERTO)
    print(f"  · Versiones sin script al lado: {sin_script} · cifras no verificables declaradas: {n_nv} · "
          f"cifras sin declarar: {sum(len(v) for v in sin.values())}")

    print(f"\ncheck_documentacion v{__version__} · parser v{version_parser}")
    if F:
        print(f"[CHECK] FALLA: {len(F)} discrepancia(s) sin registrar.")
        return 1
    print("[CHECK] CLEAN" + (f" con {len(A)} aviso(s) (discrepancias conocidas, M78, o cifras sin declarar)." if A else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
