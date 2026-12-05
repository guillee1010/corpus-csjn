#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_tablero_deuda.py — arma el tablero de la deuda abierta y el índice de intentos descartados.

Ubicación en el repo: scripts/auxiliares/generar_tablero_deuda.py
Solo biblioteca estándar. No toca scripts/pipeline/ ni output/.

Desde H233 (paso 2 de la reorganización de la DEUDA) cada deuda abierta vive en deuda/CODIGO.md, con un
encabezado de datos. El estado de una deuda está en un solo lugar, ese encabezado. DEUDA_TECNICA.md (el
tablero) y deuda/INTENTOS_DESCARTADOS.md los escribe este script leyendo los encabezados y la sección
"Intentos descartados" de cada archivo. Nadie los edita a mano.

MODOS
  (sin argumentos)   Valida deuda/ y escribe DEUDA_TECNICA.md y deuda/INTENTOS_DESCARTADOS.md.
  --check            Valida y compara lo generado con lo que hay en disco. No escribe. Sale con código 1 si
                     hay un error de validación o una diferencia. Es el control del cierre de sesión.
  cerrar CODIGO --sesion HNNN --motivo "..." [--descarte]
                     Muda deuda/CODIGO.md a DEUDA_CERRADA.md (al final de las entradas), agrega su línea al
                     índice, borra el archivo, corre el candado de esa mudanza y regenera el tablero.
                     Si el candado falla no escribe nada.
  fundir ORIGEN DESTINO --sesion HNNN --motivo "..."
                     Pasa el contenido de deuda/ORIGEN.md al final de deuda/DESTINO.md, suma ORIGEN a los alias
                     del destino (y sus variables y sesiones), borra el archivo de origen, corre el candado de
                     esa fusión y regenera el tablero. El estado y la magnitud del destino no cambian.

LO QUE VALIDA
  El encabezado de cada archivo tiene todos los campos y ninguno de más; el código coincide con el nombre
  del archivo; estado y componente pertenecen al vocabulario cerrado; cada variable existe en
  _meta/documentacion/variables.csv; cada decisión pendiente existe en deuda/DECISIONES.md (o dice
  "sin número"); la sección "Intentos descartados" existe y su tabla tiene cuatro columnas; ningún código
  está a la vez en deuda/ y en DEUDA_CERRADA.md; cada línea del índice de DEUDA_CERRADA.md resuelve a
  exactamente un título y cada entrada cerrada tiene su línea.

CANDADO DEL MODO cerrar (lo que demuestra)
  1. El bloque que entra a DEUDA_CERRADA.md es el archivo de la deuda, línea por línea. Lo único que
     cambia es el nivel de los títulos del archivo, que bajan dos niveles para que el título de cierre
     sea el único de nivel 3 con ese código, y el encabezado, que pasa a una lista con los mismos valores.
  2. DEUDA_CERRADA.md nueva, sin ese bloque y sin la línea del índice, es byte a byte la anterior.
  3. La línea nueva del índice resuelve a exactamente un título.
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

__version__ = "0.2"  # H233: modo fundir (una deuda abierta pasa a ser parte de otra, con candado) y tabla de códigos y nombres fundidos en el tablero. // 0.1 H233: tablero generado desde los encabezados de deuda/, índice de intentos descartados, --check y modo cerrar con candado (cierra M77 y M79).

RAIZ = Path(__file__).resolve().parents[2]
DIR_DEUDA = "deuda"
TABLERO = "DEUDA_TECNICA.md"
CERRADAS = "DEUDA_CERRADA.md"
CONVENCION = "deuda/README.md"
DECISIONES = "deuda/DECISIONES.md"
INTENTOS = "deuda/INTENTOS_DESCARTADOS.md"
INTENTOS_CERRADAS = "deuda/INTENTOS_DE_CERRADAS.md"
VARIABLES = "_meta/documentacion/variables.csv"

CAMPOS = ["codigo", "titulo", "estado", "componente", "variables", "toca_tesis", "bloquea_republicar", "magnitud",
          "magnitud_parser", "magnitud_sesion", "sesiones", "decision_pendiente", "sin_verificar_desde", "alias"]
LISTAS = {"variables", "sesiones", "alias"}
ESTADOS = ["abierta", "diseñada", "parcial", "en_validacion", "diferida"]
COMPONENTES = ["parser", "derivers", "catalogo", "mapa", "cruzador", "validacion", "orquestador", "herramientas",
               "documentacion", "publicacion", "metodologia"]
PLURAL = {"abierta": "abiertas", "diseñada": "diseñadas", "parcial": "parciales", "en_validacion": "en validación", "diferida": "diferidas"}
SIN_NUMERO = "sin número"

RE_ARCHIVO = re.compile(r"^([A-Z]+-?\d+[a-z]?)\.md$")
RE_SIMPLE = re.compile(r"^[A-Za-z0-9_.\-]+$")
RE_HEAD = re.compile(r"^(#{1,6}) (.*)$")
RE_FENCE = re.compile(r"^\s*(```|~~~)")
RE_COD_TITULO = re.compile(r"^([A-Z]+-?\d+[a-z]?)\b")
RE_DECISION = re.compile(r"^- (D\d+)\b")
PALABRAS_YAML = {"si", "no", "true", "false", "null", "yes", "on", "off", "~"}

TAG_CIERRES = "deuda:cierres-desde-H233"   # región del índice de DEUDA_CERRADA.md que este script amplía
SEC_INTENTOS = "## Intentos descartados"
SIN_INTENTOS = "Ninguno registrado."
AVISO = "<!-- GENERADO por scripts/auxiliares/generar_tablero_deuda.py. No editar a mano: el próximo generado lo pisa. -->"


# --------------------------------------------------------------------------------------
# Encabezado de datos
# --------------------------------------------------------------------------------------
def escalar(s):
    if s == "":
        return ""
    if RE_SIMPLE.match(s) and s.lower() not in PALABRAS_YAML:
        return s
    return json.dumps(s, ensure_ascii=False)


def formatear_encabezado(d):
    """Encabezado de datos como lista de líneas (sin fin de línea). d trae todos los CAMPOS."""
    out = ["---"]
    for k in CAMPOS:
        v = d[k]
        if k in LISTAS:
            if all(RE_SIMPLE.match(x) for x in v):
                out.append("%s: [%s]" % (k, ", ".join(v)))
            else:
                out.append("%s: %s" % (k, json.dumps(list(v), ensure_ascii=False)))
        else:
            e = escalar(v)
            out.append("%s:%s" % (k, (" " + e) if e else ""))
    out.append("---")
    return out


def _valor(crudo, es_lista):
    crudo = crudo.strip()
    if es_lista:
        if crudo == "":
            return []
        if not (crudo.startswith("[") and crudo.endswith("]")):
            raise ValueError("se esperaba una lista entre corchetes")
        try:
            v = json.loads(crudo)
            if isinstance(v, list) and all(isinstance(x, str) for x in v):
                return v
        except ValueError:
            pass
        dentro = crudo[1:-1].strip()
        return [x.strip().strip('"') for x in dentro.split(",") if x.strip()] if dentro else []
    if crudo.startswith('"'):
        return json.loads(crudo)
    return crudo


def leer_archivo_deuda(texto, nombre):
    """Devuelve (encabezado, resto_lineas, intentos). Lanza ValueError con el motivo si el archivo no cumple."""
    L = texto.split("\n")
    if not L or L[0] != "---":
        raise ValueError("no empieza con el encabezado de datos (---)")
    try:
        fin = L.index("---", 1)
    except ValueError:
        raise ValueError("el encabezado de datos no cierra (---)")
    enc = {}
    for l in L[1:fin]:
        if not l.strip():
            continue
        if ":" not in l:
            raise ValueError("línea del encabezado sin clave: %r" % l)
        k, v = l.split(":", 1)
        k = k.strip()
        if k not in CAMPOS:
            raise ValueError("campo desconocido en el encabezado: %s" % k)
        if k in enc:
            raise ValueError("campo repetido en el encabezado: %s" % k)
        try:
            enc[k] = _valor(v, k in LISTAS)
        except ValueError as e:
            raise ValueError("campo %s: %s" % (k, e))
    faltan = [k for k in CAMPOS if k not in enc]
    if faltan:
        raise ValueError("faltan campos en el encabezado: %s" % ", ".join(faltan))
    resto = L[fin + 1:]
    return enc, resto, leer_intentos(resto, 4)


def celdas(t):
    """Celdas de una fila de tabla markdown; no corta en las barras escapadas ni en las que están dentro de `código`."""
    t = t.strip()
    if not t.startswith("|"):
        return None
    cel, cur, en_codigo, i = [], [], False, 1
    while i < len(t):
        ch = t[i]
        if ch == "\\" and i + 1 < len(t) and t[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "`":
            en_codigo = not en_codigo
        if ch == "|" and not en_codigo:
            cel.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    if "".join(cur).strip():
        cel.append("".join(cur).strip())
    return cel


def leer_intentos(lineas, n_columnas):
    """Filas de la tabla de la sección 'Intentos descartados'. Lanza ValueError si la sección falta o está mal."""
    if SEC_INTENTOS not in lineas:
        raise ValueError("falta la sección '%s'" % SEC_INTENTOS)
    ini = lineas.index(SEC_INTENTOS) + 1
    fin = next((i for i in range(ini, len(lineas)) if lineas[i].startswith("## ")), len(lineas))
    cuerpo = [l for l in lineas[ini:fin] if l.strip()]
    if cuerpo == [SIN_INTENTOS]:
        return []
    filas = [celdas(l) for l in cuerpo]
    if any(f is None for f in filas) or len(filas) < 3:
        raise ValueError("la sección de intentos descartados lleva '%s' o una tabla con encabezado, separador y filas" % SIN_INTENTOS)
    datos = filas[2:]
    for f in datos:
        if len(f) != n_columnas or not all(f):
            raise ValueError("fila de intentos con %d columnas (van %d, todas con texto): %s" % (len(f), n_columnas, " | ".join(f)[:80]))
    return datos


# --------------------------------------------------------------------------------------
# Lectura del árbol
# --------------------------------------------------------------------------------------
def clave_codigo(c):
    m = re.match(r"^([A-Z]+)-?(\d+)([a-z]?)$", c)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (c, 0, "")


def titulos_cerradas(texto):
    """Títulos con código de DEUDA_CERRADA.md (nivel 3, o nivel 2 con código): lista de (codigo, titulo)."""
    out, en_cerco = [], False
    for l in texto.split("\n"):
        if RE_FENCE.match(l):
            en_cerco = not en_cerco
            continue
        if en_cerco:
            continue
        m = RE_HEAD.match(l)
        if m and len(m.group(1)) in (2, 3):
            c = RE_COD_TITULO.match(m.group(2))
            if c:
                out.append((c.group(1), m.group(2)))
    return out


def lineas_indice(texto):
    """Líneas del índice de DEUDA_CERRADA.md que nombran una entrada: lista de títulos (lo que va antes de ' · ')."""
    out, dentro = [], False
    for l in texto.split("\n"):
        if l in ("<!-- H232:indice:inicio -->", "<!-- %s:inicio -->" % TAG_CIERRES):
            dentro = True
            continue
        if l in ("<!-- H232:indice:fin -->", "<!-- %s:fin -->" % TAG_CIERRES):
            dentro = False
            continue
        if dentro and l.startswith("- ") and " · " in l and "resumen de sesión del encabezado" not in l and "Constancia del encabezado" not in l:
            out.append(l[2:].rsplit(" · ", 2)[0])
    return out


def cargar(raiz):
    """Lee y valida. Devuelve (deudas, intentos_cerradas, convencion, errores)."""
    raiz = Path(raiz)
    errores, deudas = [], []
    variables = set()
    with open(raiz / VARIABLES, encoding="utf-8", newline="") as fh:
        for f in csv.DictReader(fh):
            variables.add(f["variable"])
    decisiones = set()
    for l in (raiz / DECISIONES).read_text(encoding="utf-8").split("\n"):
        m = RE_DECISION.match(l)
        if m:
            decisiones.add(m.group(1))
    cerr_txt = (raiz / CERRADAS).read_text(encoding="utf-8")
    cerradas = titulos_cerradas(cerr_txt)
    cods_cerradas = [c for c, _ in cerradas]

    for p in sorted((raiz / DIR_DEUDA).iterdir(), key=lambda p: clave_codigo(p.stem)):
        m = RE_ARCHIVO.match(p.name)
        if not m:
            if p.name not in ("README.md", "DECISIONES.md", "INTENTOS_DESCARTADOS.md", "INTENTOS_DE_CERRADAS.md"):
                errores.append("%s/%s: nombre de archivo inesperado" % (DIR_DEUDA, p.name))
            continue
        cod = m.group(1)
        try:
            enc, resto, intentos = leer_archivo_deuda(p.read_text(encoding="utf-8"), p.name)
        except ValueError as e:
            errores.append("%s/%s: %s" % (DIR_DEUDA, p.name, e))
            continue
        e = lambda s: errores.append("%s/%s: %s" % (DIR_DEUDA, p.name, s))
        if enc["codigo"] != cod:
            e("el código del encabezado (%s) no coincide con el nombre del archivo" % enc["codigo"])
        if not enc["titulo"]:
            e("título vacío")
        if enc["estado"] not in ESTADOS:
            e("estado fuera del vocabulario: %r (van %s)" % (enc["estado"], ", ".join(ESTADOS)))
        if enc["componente"] not in COMPONENTES:
            e("componente fuera del vocabulario: %r" % enc["componente"])
        for v in enc["variables"]:
            if v not in variables:
                e("variable que no está en %s: %s" % (VARIABLES, v))
        for k in ("toca_tesis", "bloquea_republicar"):
            if enc[k] not in ("si", "no"):
                e("%s lleva si o no, no %r" % (k, enc[k]))
        if not enc["magnitud"]:
            e("magnitud vacía (si nunca se midió va 'sin medir')")
        for d in [x.strip() for x in enc["decision_pendiente"].split(",") if x.strip()]:
            if d != SIN_NUMERO and d not in decisiones:
                e("decisión pendiente que no está en %s: %s" % (DECISIONES, d))
        if cod in cods_cerradas:
            e("el código también es un título de %s" % CERRADAS)
        if "## Entrada" not in resto:
            e("falta la sección '## Entrada'")
        deudas.append({"enc": enc, "intentos": intentos, "ruta": "%s/%s" % (DIR_DEUDA, p.name)})

    # alias: no puede coincidir con un código vivo
    vivos = {d["enc"]["codigo"] for d in deudas}
    for d in deudas:
        for a in d["enc"]["alias"]:
            if a in vivos:
                errores.append("%s: el alias %s es el código de otra deuda abierta" % (d["ruta"], a))

    # intentos de deudas cerradas
    int_cerr = []
    try:
        for f in leer_intentos((raiz / INTENTOS_CERRADAS).read_text(encoding="utf-8").split("\n"), 5):
            if f[0] in vivos:
                errores.append("%s: %s está abierta; su intento va en su archivo" % (INTENTOS_CERRADAS, f[0]))
            elif f[0] not in cods_cerradas:
                errores.append("%s: %s no es un título de %s" % (INTENTOS_CERRADAS, f[0], CERRADAS))
            int_cerr.append(f)
    except ValueError as ex:
        errores.append("%s: %s" % (INTENTOS_CERRADAS, ex))

    # índice de DEUDA_CERRADA.md
    tits = [t for _, t in cerradas]
    ind = lineas_indice(cerr_txt)
    for t in ind:
        if tits.count(t) != 1:
            errores.append("%s: la línea del índice «%s» resuelve a %d títulos" % (CERRADAS, t[:70], tits.count(t)))
    for t in tits:
        if t not in ind:
            errores.append("%s: la entrada «%s» no tiene línea en el índice" % (CERRADAS, t[:70]))
    for c in set(cods_cerradas):
        if cods_cerradas.count(c) > 1:
            errores.append("%s: el código %s titula %d entradas" % (CERRADAS, c, cods_cerradas.count(c)))

    conv = (raiz / CONVENCION).read_text(encoding="utf-8")
    return deudas, int_cerr, conv, errores


# --------------------------------------------------------------------------------------
# Generación
# --------------------------------------------------------------------------------------
def celda(s):
    return s.replace("|", "\\|").replace("\n", " ")


def fila_tablero(d):
    e = d["enc"]
    estado = e["estado"] + (", sin verificar desde %s" % e["sin_verificar_desde"] if e["sin_verificar_desde"] else "")
    med = ", ".join(x for x in (e["magnitud_parser"], e["magnitud_sesion"]) if x)
    magnitud = e["magnitud"] + (" (%s)" % med if med else "")
    return "| [%s](%s) | %s | %s | %s | %s | %s | %s |" % (
        e["codigo"], d["ruta"], celda(e["titulo"]), estado, ", ".join("`%s`" % v for v in e["variables"]),
        celda(magnitud), e["decision_pendiente"], "sí" if e["bloquea_republicar"] == "si" else "")


CAB_TABLERO = ["| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |", "|---|---|---|---|---|---|---|"]


def generar_tablero(deudas, convencion):
    n = len(deudas)
    por_estado = [(s, sum(1 for d in deudas if d["enc"]["estado"] == s)) for s in ESTADOS]
    tesis = [d for d in deudas if d["enc"]["toca_tesis"] == "si"]
    repub = [d for d in deudas if d["enc"]["bloquea_republicar"] == "si" and d["enc"]["toca_tesis"] != "si"]
    resto = [d for d in deudas if d["enc"]["toca_tesis"] != "si" and d["enc"]["bloquea_republicar"] != "si"]
    out = ["# Deuda técnica", "", AVISO, "",
           "Tablero de la deuda abierta del proyecto corpus-csjn. Este archivo se genera. Cada deuda abierta vive en "
           "`%s/CODIGO.md` y su estado está en un solo lugar, el encabezado de ese archivo. Para cambiar algo se edita "
           "el archivo de la deuda y se corre `python scripts/auxiliares/generar_tablero_deuda.py`." % DIR_DEUDA, "",
           "- Deuda abierta: %d archivos en `%s/` (%s)." % (n, DIR_DEUDA, ", ".join("%d %s" % (c, PLURAL[s]) for s, c in por_estado if c)),
           "- Sin verificar: %d de esas llevan la nota de que nadie las re-midió desde la sesión indicada." % sum(1 for d in deudas if d["enc"]["sin_verificar_desde"]),
           "- Deuda cerrada: `%s`, con su índice al comienzo. Se busca por el código." % CERRADAS,
           "- Decisiones pendientes del operador: `%s`." % DECISIONES,
           "- Intentos descartados, revertidos o con rollback: `%s` (generado)." % INTENTOS, ""]
    conv = convencion.split("\n")
    if conv and conv[0].startswith("# "):
        conv = conv[1:]
    while conv and not conv[0].strip():
        conv = conv[1:]
    while conv and not conv[-1].strip():
        conv = conv[:-1]
    out += ["## Convención", "", "Copia de `%s`, que es donde se edita." % CONVENCION, ""]
    out += [("#" + l) if RE_HEAD.match(l) else l for l in conv]
    out += ["", "## Tablero", ""]
    out += ["### Tocan la tesis (%d)" % len(tesis), ""] + CAB_TABLERO + [fila_tablero(d) for d in tesis] + [""]
    out += ["### Bloquean republicar y no tocan la tesis (%d)" % len(repub), ""] + CAB_TABLERO + [fila_tablero(d) for d in repub] + [""]
    out += ["### El resto, por componente (%d)" % len(resto), ""]
    for c in COMPONENTES:
        g = [d for d in resto if d["enc"]["componente"] == c]
        if g:
            out += ["#### %s (%d)" % (c, len(g)), ""] + CAB_TABLERO + [fila_tablero(d) for d in g] + [""]
    alias = [(a, d) for d in deudas for a in d["enc"]["alias"]]
    alias.sort(key=lambda x: (0, clave_codigo(x[0]), "") if RE_ARCHIVO.match(x[0] + ".md") else (1, ("", 0, ""), x[0].lower()))
    if alias:
        out += ["### Códigos y nombres que ahora están dentro de otra deuda (%d)" % len(alias), "",
                "Una deuda que se fundió en otra, o un nombre viejo sin código, se busca acá.", "",
                "| Código o nombre viejo | Está en |", "|---|---|"]
        out += ["| %s | [%s](%s) |" % (celda(a), d["enc"]["codigo"], d["ruta"]) for a, d in alias] + [""]
    return "\n".join(out).rstrip("\n") + "\n"


def generar_intentos(deudas, int_cerr):
    filas = []
    for d in deudas:
        for f in d["intentos"]:
            filas.append((clave_codigo(d["enc"]["codigo"]), f[0], "| [%s](%s) | abierta | %s |" % (
                d["enc"]["codigo"], d["ruta"][len(DIR_DEUDA) + 1:], " | ".join(celda(x) for x in f))))
    for f in int_cerr:
        filas.append((clave_codigo(f[0]), f[1], "| %s | cerrada | %s |" % (f[0], " | ".join(celda(x) for x in f[1:]))))
    filas.sort(key=lambda x: (x[0], x[1]))
    out = ["# Intentos descartados", "", AVISO, "",
           "Una línea por cada cosa que se probó y se descartó, se revirtió o terminó en rollback. Antes de proponer un "
           "arreglo, buscar acá la idea. La columna Relato dice dónde está contado completo. Este archivo se genera. "
           "Los intentos de una deuda abierta se anotan en la sección \"Intentos descartados\" de su archivo, y los de "
           "una deuda cerrada en `%s`." % INTENTOS_CERRADAS, "",
           "Intentos registrados: %d." % len(filas), ""]
    if filas:
        out += ["| Código | Deuda | Sesión | Qué se probó | Por qué se descartó | Relato |", "|---|---|---|---|---|---|"]
        out += [f[2] for f in filas]
    return "\n".join(out).rstrip("\n") + "\n"


def generar(raiz):
    deudas, int_cerr, conv, errores = cargar(raiz)
    return {TABLERO: generar_tablero(deudas, conv), INTENTOS: generar_intentos(deudas, int_cerr)}, errores, len(deudas)


# --------------------------------------------------------------------------------------
# Modo cerrar
# --------------------------------------------------------------------------------------
def _sin_nivel(l):
    m = RE_HEAD.match(l)
    return ("H:" + m.group(2)) if m else l


def cerrar(raiz, codigo, sesion, motivo, descarte, salida=print):
    raiz = Path(raiz)
    ruta = raiz / DIR_DEUDA / (codigo + ".md")
    if not ruta.exists():
        salida("No existe %s/%s.md." % (DIR_DEUDA, codigo))
        return False
    if not re.match(r"^H\d{3}$", sesion):
        salida("La sesión va como HNNN.")
        return False
    texto = ruta.read_text(encoding="utf-8")
    enc, resto, _ = leer_archivo_deuda(texto, ruta.name)
    cerr_antes = (raiz / CERRADAS).read_bytes()
    L = cerr_antes.decode("utf-8").split("\n")

    marca = "DESCARTADO" if descarte else "CERRADO"
    titulo = "%s — %s — %s %s" % (codigo, enc["titulo"], marca, sesion)
    while resto and not resto[0].strip():
        resto = resto[1:]
    while resto and not resto[-1].strip():
        resto = resto[:-1]
    en_cerco, cuerpo = False, []
    for l in resto:
        if RE_FENCE.match(l):
            en_cerco = not en_cerco
        m = None if en_cerco else RE_HEAD.match(l)
        cuerpo.append(("#" * min(6, len(m.group(1)) + 2) + " " + m.group(2)) if m else l)
    bloque = ["### " + titulo, "",
              "Cerrada en %s con `generar_tablero_deuda.py cerrar`. Motivo: %s" % (sesion, motivo.strip()), "",
              "Encabezado del archivo `%s/%s.md` al cierre:" % (DIR_DEUDA, codigo), ""]
    bloque += ["- %s" % l for l in formatear_encabezado(enc)[1:-1]]
    bloque += [""] + cuerpo + [""]

    # dónde entra: al final de las entradas, antes de la sección de resúmenes
    try:
        i_res = next(i for i, l in enumerate(L) if l.startswith("## Resúmenes de sesión del encabezado"))
    except StopIteration:
        salida("No encuentro la sección de resúmenes en %s." % CERRADAS)
        return False
    if i_res > 0 and L[i_res - 1].startswith("<!-- ") and L[i_res - 1].endswith(":inicio -->"):
        i_res -= 1
    fin_reg = "<!-- %s:fin -->" % TAG_CIERRES
    if L.count(fin_reg) != 1:
        salida("No encuentro la región del índice (%s) en %s." % (TAG_CIERRES, CERRADAS))
        return False
    i_ind = L.index(fin_reg)
    etiqueta = ("descarte %s" if descarte else "cierre %s") % sesion
    linea_ind = "- %s · %s · %s" % (titulo, etiqueta, CERRADAS)
    N = L[:i_ind] + [linea_ind] + L[i_ind:i_res] + bloque + L[i_res:]
    nuevo = "\n".join(N).encode("utf-8")

    # candado
    ok = []

    def chk(nombre, cond):
        ok.append(bool(cond))
        salida("  [%s] %s" % ("OK" if cond else "FALLA", nombre))

    salida("Candado del cierre de %s (%s):" % (codigo, sesion))
    ini_b = N.index("### " + titulo)
    blq = N[ini_b:ini_b + len(bloque)]
    cab = len(bloque) - len(cuerpo) - 1
    chk("el cuerpo del bloque es el archivo de la deuda, línea por línea (solo cambia el nivel de los títulos)",
        [_sin_nivel(l) for l in blq[cab:cab + len(cuerpo)]] == [_sin_nivel(l) for l in resto])
    enc_bloque = [l[2:] for l in blq[6:6 + len(CAMPOS)]]
    chk("el encabezado del bloque tiene los %d campos con los mismos valores" % len(CAMPOS),
        enc_bloque == formatear_encabezado(enc)[1:-1])
    quitado = [l for k, l in enumerate(N) if not (ini_b <= k < ini_b + len(bloque))]
    quitado.remove(linea_ind)
    chk("%s sin el bloque y sin la línea del índice es byte a byte la anterior" % CERRADAS,
        "\n".join(quitado).encode("utf-8") == cerr_antes)
    tits = [t for _, t in titulos_cerradas("\n".join(N))]
    chk("la línea nueva del índice resuelve a exactamente un título", tits.count(titulo) == 1)
    chk("el código %s titula una sola entrada de %s" % (codigo, CERRADAS),
        [c for c, _ in titulos_cerradas("\n".join(N))].count(codigo) == 1)
    if not all(ok):
        salida("Candado: FALLA. No se escribió nada.")
        return False
    (raiz / CERRADAS).write_bytes(nuevo)
    ruta.unlink()
    salida("Candado: PASA (%d de %d). %s/%s.md pasó a %s." % (sum(ok), len(ok), DIR_DEUDA, codigo, CERRADAS))
    return True


# --------------------------------------------------------------------------------------
# Modo fundir
# --------------------------------------------------------------------------------------
def fundir(raiz, origen, destino, sesion, motivo, salida=print):
    raiz = Path(raiz)
    r_o, r_d = raiz / DIR_DEUDA / (origen + ".md"), raiz / DIR_DEUDA / (destino + ".md")
    if origen == destino or not r_o.exists() or not r_d.exists():
        salida("Hacen falta dos deudas abiertas distintas: %s/%s.md y %s/%s.md." % (DIR_DEUDA, origen, DIR_DEUDA, destino))
        return False
    if not re.match(r"^H\d{3}$", sesion):
        salida("La sesión va como HNNN.")
        return False
    enc_o, resto_o, int_o = leer_archivo_deuda(r_o.read_text(encoding="utf-8"), r_o.name)
    enc_d, resto_d, _ = leer_archivo_deuda(r_d.read_text(encoding="utf-8"), r_d.name)
    if int_o:
        salida("%s tiene intentos descartados. Pasarlos antes a la tabla de %s, a mano, y volver a correr." % (origen, destino))
        return False

    def unir(a, b):
        return a + [x for x in b if x not in a]

    enc_n = dict(enc_d)
    enc_n["alias"] = unir(enc_d["alias"], [origen] + enc_o["alias"])
    enc_n["variables"] = unir(enc_d["variables"], enc_o["variables"])
    enc_n["sesiones"] = sorted(set(enc_d["sesiones"]) | set(enc_o["sesiones"]) | {sesion})
    for k in ("toca_tesis", "bloquea_republicar"):
        if enc_o[k] == "si":
            enc_n[k] = "si"
    while resto_o and not resto_o[0].strip():
        resto_o = resto_o[1:]
    while resto_o and not resto_o[-1].strip():
        resto_o = resto_o[:-1]
    en_cerco, cuerpo = False, []
    for l in resto_o:
        if RE_FENCE.match(l):
            en_cerco = not en_cerco
        m = None if en_cerco else RE_HEAD.match(l)
        cuerpo.append(("#" * min(6, len(m.group(1)) + 1) + " " + m.group(2)) if m else l)
    cab = ["## Fundida en %s: %s" % (sesion, origen), "",
           "%s se fundió en esta deuda en %s con `generar_tablero_deuda.py fundir`. Motivo: %s" % (origen, sesion, motivo.strip()), "",
           "Encabezado del archivo `%s/%s.md` al fundirse:" % (DIR_DEUDA, origen), ""]
    cab += ["- %s" % l for l in formatear_encabezado(enc_o)[1:-1]] + [""]
    viejo = list(resto_d)
    while viejo and not viejo[-1].strip():
        viejo = viejo[:-1]
    nuevo = "\n".join(formatear_encabezado(enc_n) + viejo + [""] + cab + cuerpo + [""])

    ok = []

    def chk(nombre, cond):
        ok.append(bool(cond))
        salida("  [%s] %s" % ("OK" if cond else "FALLA", nombre))

    salida("Candado de la fusión de %s en %s (%s):" % (origen, destino, sesion))
    enc_r, resto_r, _ = leer_archivo_deuda(nuevo, r_d.name)
    i = resto_r.index(cab[0])
    chk("el texto de %s está en %s, línea por línea (solo cambia el nivel de los títulos)" % (origen, destino),
        [_sin_nivel(l) for l in resto_r[i + len(cab):i + len(cab) + len(cuerpo)]] == [_sin_nivel(l) for l in resto_o])
    chk("el encabezado de %s quedó copiado con sus %d campos" % (origen, len(CAMPOS)),
        [l[2:] for l in resto_r[i + 6:i + 6 + len(CAMPOS)]] == formatear_encabezado(enc_o)[1:-1])
    chk("el texto que %s ya tenía no cambió" % destino, resto_r[:i - 1] == viejo)
    fijos = [k for k in CAMPOS if k not in ("alias", "variables", "sesiones", "toca_tesis", "bloquea_republicar")]
    chk("el estado, la magnitud y los demás datos de %s no cambiaron" % destino, all(enc_r[k] == enc_d[k] for k in fijos))
    chk("%s quedó entre los alias de %s, con sus variables y sesiones" % (origen, destino),
        origen in enc_r["alias"] and set(enc_o["variables"]) <= set(enc_r["variables"]) and set(enc_o["sesiones"]) <= set(enc_r["sesiones"]))
    if not all(ok):
        salida("Candado: FALLA. No se escribió nada.")
        return False
    r_d.write_bytes(nuevo.encode("utf-8"))
    r_o.unlink()
    salida("Candado: PASA (%d de %d). %s/%s.md pasó a ser parte de %s/%s.md." % (sum(ok), len(ok), DIR_DEUDA, origen, DIR_DEUDA, destino))
    return True


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------
def escribir(raiz, archivos):
    for rel, txt in archivos.items():
        (Path(raiz) / rel).write_bytes(txt.encode("utf-8"))


def main(argv=None):
    for _s in (sys.stdout, sys.stderr):   # consola de Windows: que un carácter fuera de la página de códigos no corte la salida
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Tablero de la deuda abierta e índice de intentos descartados (corpus-csjn).")
    ap.add_argument("--raiz", default=str(RAIZ), help="raíz del repo (por defecto, la de este script)")
    ap.add_argument("--check", action="store_true", help="no escribe; sale con 1 si hay errores o lo generado difiere de lo que está en disco")
    sub = ap.add_subparsers(dest="modo")
    c = sub.add_parser("cerrar", help="muda una deuda a DEUDA_CERRADA.md con candado")
    c.add_argument("codigo")
    c.add_argument("--sesion", required=True)
    c.add_argument("--motivo", required=True)
    c.add_argument("--descarte", action="store_true", help="la deuda se descarta (no era bug, o se decidió no hacerla)")
    f = sub.add_parser("fundir", help="pasa una deuda abierta a ser parte de otra, con candado")
    f.add_argument("origen")
    f.add_argument("destino")
    f.add_argument("--sesion", required=True)
    f.add_argument("--motivo", required=True)
    a = ap.parse_args(argv)

    if a.modo == "fundir":
        _, errores, _ = generar(a.raiz)
        if errores:
            print("Antes de fundir hay que arreglar esto:")
            print("\n".join("  - " + e for e in errores))
            return 1
        if not fundir(a.raiz, a.origen, a.destino, a.sesion, a.motivo):
            return 1

    if a.modo == "cerrar":
        _, errores, _ = generar(a.raiz)
        if errores:
            print("Antes de cerrar hay que arreglar esto:")
            print("\n".join("  - " + e for e in errores))
            return 1
        if not cerrar(a.raiz, a.codigo, a.sesion, a.motivo, a.descarte):
            return 1

    archivos, errores, n = generar(a.raiz)
    if errores:
        print("Errores de validación (%d):" % len(errores))
        print("\n".join("  - " + e for e in errores))
        return 1
    if a.check:
        difieren = [rel for rel, txt in archivos.items()
                    if not (Path(a.raiz) / rel).exists() or (Path(a.raiz) / rel).read_bytes() != txt.encode("utf-8")]
        if difieren:
            print("[FAIL] lo generado no coincide con lo que está en disco: %s. Correr el generador sin --check y commitear." % ", ".join(difieren))
            return 1
        print("[CLEAN] %d deudas abiertas; %s y %s coinciden con lo generado." % (n, TABLERO, INTENTOS))
        return 0
    escribir(a.raiz, archivos)
    print("Escritos %s y %s (%d deudas abiertas)." % (TABLERO, INTENTOS, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
