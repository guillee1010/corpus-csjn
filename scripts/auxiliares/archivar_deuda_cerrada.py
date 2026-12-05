#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
archivar_deuda_cerrada.py — mueve la deuda cerrada de DEUDA_TECNICA.md a DEUDA_CERRADA.md.

Ubicación en el repo: scripts/auxiliares/archivar_deuda_cerrada.py
Solo biblioteca estándar. No toca scripts/pipeline/ ni output/.

Sesión H232 (paso 1 de la reorganización de la documentación de deuda). La regla del
proyecto sobre estos archivos es que nada se resume, nada se reescribe y todo sigue
encontrándose por código. Este script mueve texto, no lo edita.

MODOS
  inventario   Una fila por entrada de DEUDA_TECNICA.md (títulos de nivel 3 y los de nivel 2
               con código tipo B077) y una fila por cada resumen "Anterior:" del encabezado y por
               la Constancia H184. Escribe el CSV (--csv) e imprime qué se mueve, qué se queda y
               cuánto pesa cada archivo después (armando los dos archivos en memoria, sin escribir).
  mudanza      Lee el CSV, comprueba que describe el archivo actual byte a byte, escribe
               DEUDA_CERRADA.md y la nueva DEUDA_TECNICA.md (en --salida) y corre el candado.
               Se niega a correr si queda alguna fila PENDIENTE.
  verificar    Candado de conservación. Compara el DEUDA_TECNICA.md original (--origen RUTA o
               --origen-git REF) contra los dos archivos nuevos, que se leen del disco o, con
               --nuevo-git REF, de un commit. Sale con código 1 si algo falla.

CANDADO DE CONSERVACIÓN (lo que demuestra)
  1. El original coincide con el inventario (sha256 de cada ítem que se muda).
  2. DEUDA_TECNICA.md nueva == original menos los ítems mudados (línea por línea, en orden),
     descontando solamente el bloque de índice marcado.
  3. DEUDA_CERRADA.md == ítems mudados en su orden relativo original, descontando solamente
     los bloques marcados. Cada ítem tiene el mismo sha256 antes y después.
  4. Ninguna línea se pierde ni se duplica (multiconjunto de líneas y total de bytes).
  5. El índice tiene una línea por entrada mudada, cada una resuelve a exactamente un título
     de DEUDA_CERRADA.md, y buscar el código en el archivo vivo cae en el índice.

ESTADO DESDE H233
  Este script queda como registro de la mudanza de H232. Desde H233 DEUDA_TECNICA.md es un tablero generado y
  la deuda abierta vive en deuda/CODIGO.md, así que los modos inventario y mudanza ya no tienen sobre qué
  correr. Una deuda se cierra con generar_tablero_deuda.py cerrar. El candado de H232 se sigue pudiendo probar
  con verificar --origen-git 09a29c7 --nuevo-git 09549f4. El commit 09a29c7 no está en main: quedó en la rama
  h232-archivar-deuda-cerrada (PR #9, fusionado con squash), así que en un clon nuevo hay que traer esa rama
  antes (git fetch origin h232-archivar-deuda-cerrada). migrar_deuda_a_archivos.py reusa de acá el lector de
  entradas y las utilidades de bytes.

DECISIONES DE H232 (operador)
  Se muda lo que no deja nada abierto en el cuerpo. Si el residuo se escindió a otro código, la
  original está cerrada. Los casos concretos están en DECISIONES, con el motivo de cada uno.
  Cada entrada se identifica por (código, nivel, línea) porque B077 y B078 están duplicados.
"""

import argparse
import csv
import hashlib
import io
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

__version__ = "0.3"  # H233: solo documentación (nota "ESTADO DESDE H233" en el encabezado); sin cambios de código. // H232: inventario, mudanza y candado de conservación del paso 1 (DEUDA cerrada). // 0.2 H232: verificar acepta --nuevo-git REF para leer DEUDA_TECNICA.md y DEUDA_CERRADA.md desde un commit; sin eso, cualquier edición posterior al merge hace fallar el candado de la mudanza aunque la mudanza esté bien (el candado describe ese par de archivos, no el árbol de hoy). // 0.1 inventario, mudanza y candado.

ARCHIVO_VIVO = "DEUDA_TECNICA.md"
ARCHIVO_CERRADAS = "DEUDA_CERRADA.md"
CSV_DEFECTO = "_meta/deuda/inventario_deuda.csv"

TAG_INDICE = "H232:indice"      # bloque agregado en DEUDA_TECNICA.md
TAG_AGREGADO = "H232:agregado"  # bloques agregados en DEUDA_CERRADA.md

# --------------------------------------------------------------------------------------
# Marcas de título
# --------------------------------------------------------------------------------------
RE_CERRADO = re.compile(r"CERRAD[OA]S?")
RE_OTRA_PALABRA = re.compile(r"APLICADO|IMPLEMENTADO|DESCARTADO|INVALIDADO|CANCELADO")
RE_PARCIAL_ETC = re.compile(r"PARCIAL|\(parcial\)|DIFERIDOS?|ADJUDICADA|REVERTIDO|\(revertido\)|PAUSADA")

RE_HEAD = re.compile(r"^(#{1,6}) (.*)$")
RE_FENCE = re.compile(r"^\s*(```|~~~)")
RE_CODIGO = re.compile(r"^([A-Z]+-?\d+[a-z]?)\b")
RE_N2_ENTRADA = re.compile(r"^[BM]\d+\b")
RE_HR = re.compile(r"^-{3,}\s*$")
RE_ANTERIOR = re.compile(r"^\*\*Anterior:\*\*\s+(\d{4}-\d{2}-\d{2})\s+\((H\d+)\b")
RE_CONSTANCIA = re.compile(r"^\*\*Constancia (H\d+) \(encabezado histórico\):\*\*")
RE_SESION = re.compile(r"\bH\d{3}\b")
RE_ESTADO_CERRADO = re.compile(r"CERRAD|DESCARTAD|APLICAD|IMPLEMENTAD|INVALIDAD|CANCELAD")

# --------------------------------------------------------------------------------------
# Decisiones del operador (H232). Clave (código, nivel). Todo lo que no figura acá se decide
# por la marca del título: CERRADO/CERRADA y "otra palabra de cierre" se mudan; el resto se queda.
# --------------------------------------------------------------------------------------
_V = "leído el cuerpo en H232; "
DECISIONES = {
    # C2: CERRADO con salvedad en el título
    ("B139", 3): ("SE_QUEDA", "el título dice (a) resuelto sin guard y (b) cerrado; operador H232: se queda"),
    ("B140", 3): ("SE_QUEDA", "el título dice (b) cerrado y (a) resuelto sin guard; operador H232: se queda"),
    ("B168", 3): ("SE_QUEDA", "CERRADOS H217 con residual 329_p5741; operador H232: se queda"),
    ("B159", 3): ("MUEVE", "residuo escindido a B161 (clase A); criterio del operador H232: la original está cerrada"),
    ("M21", 3): ("MUEVE", "operador H232: la Fase 2 se cerró con la medición de H232 (0 banners en por_ello_text, control 4.067 en considerando_text) y 330_p563 pasó a B200"),
    ("B149", 3): ("MUEVE", "operador H232: residuos con dueño (B159 se muda, B160 abierta, multivoto en B166 y B162 con línea agregada al cuerpo)"),
    # Viejos de la sección 'Deuda CERRADA' sin marca en el título: se muda solo lo que confirma el cierre
    ("B001", 3): ("MUEVE", _V + "Fix aplicado 2026-05-09, medido (5.695/5.695 pares)"),
    ("B002", 3): ("MUEVE", _V + "disuelto como efecto colateral de B001; cierre 2026-05-09"),
    ("B003", 3): ("MUEVE", _V + "Fix aplicado (Fase 1); la Fase 2 se escindió a B009. Operador H232: el estado de B009 no importa, el residuo tiene dueño"),
    ("B004", 3): ("MUEVE", _V + "Fix aplicado 2/5/2026, 19 casos cubiertos"),
    ("B005", 3): ("MUEVE", _V + "Fix aplicado; el caso 18 (343_p646) y las otras variantes se escindieron a B015 y B016, que tienen entrada propia. Operador H232: el estado de B015 y B016 no importa. El título dice (parcial)"),
    ("B006", 3): ("SE_QUEDA", _V + "no confirma cierre: el bug aritmético sobrevive en el código, solo se re-evaluó como prioridad baja"),
    ("B007", 3): ("MUEVE", _V + "no era bug, reclasificado como fenómeno editorial; sin residuo. Operador H232: es un descarte y el índice lo dice así"),
    ("B008", 3): ("MUEVE", _V + "Fix aplicado (commit 2adda06); el 33% restante se escindió a B172, hoy CERRADO H218"),
    ("B013", 3): ("MUEVE", _V + "Fix aplicado en dos fases (H035, H038), 0 regresiones"),
    ("B029", 3): ("MUEVE", _V + "Cerrado H062; resuelto por B055"),
    ("B030", 3): ("MUEVE", _V + "Cerrado H062; redundante con B018, el mecanismo ya no existe"),
    ("B039", 3): ("MUEVE", _V + "Cerrado H062; no era bug"),
    ("B046", 3): ("MUEVE", _V + "Cerrado H062; sin testigo empírico, se explicaba por B009"),
    ("B060", 3): ("MUEVE", _V + "Fix aplicado 2026-05-18 (H040), 32 mejoras, 0 regresiones"),
}

# Sesión de cierre cuando el título no la trae. Fuente: lectura del cuerpo en H232.
SESION_MANUAL = {
    ("B001", 3): "2026-05-09",
    ("B002", 3): "2026-05-09",
    ("B003", 3): "2026-05-09",
    ("B004", 3): "2/5/2026",
    ("B005", 3): "2026-05-09",
    ("B007", 3): "descarte: reclasificado como fenómeno editorial, no es bug del pipeline",
    ("B008", 3): "commit 2adda06",
    ("B013", 3): "H035 y H038",
    ("B029", 3): "H062",
    ("B030", 3): "H062",
    ("B039", 3): "H062",
    ("B046", 3): "H062",
    ("B060", 3): "H040",
    ("B063", 3): "H043",
    ("B064", 3): "H043",
    ("B066", 3): "H044",
    ("B067", 3): "H044",
    ("B068", 3): "H045",
}
SIN_SESION = "sin dato en la entrada"


# --------------------------------------------------------------------------------------
# Utilidades de bytes y líneas
# --------------------------------------------------------------------------------------
def sha(b):
    return hashlib.sha256(b).hexdigest()


def partir(data):
    """Parte bytes en líneas conservando el b'\\n' final de cada una. b''.join(partir(x)) == x."""
    partes = data.split(b"\n")
    out = [p + b"\n" for p in partes[:-1]]
    if partes[-1]:
        out.append(partes[-1])
    return out


def txt(linea):
    return linea.decode("utf-8").rstrip("\n")


def es_blanca(t):
    return t.strip() == ""


# --------------------------------------------------------------------------------------
# Análisis del archivo
# --------------------------------------------------------------------------------------
def encabezados(T):
    """Encabezados fuera de cercos de código: lista de (idx, nivel, título)."""
    out, en_cerco = [], False
    for i, t in enumerate(T):
        if RE_FENCE.match(t):
            en_cerco = not en_cerco
            continue
        if en_cerco:
            continue
        m = RE_HEAD.match(t)
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def fin_de_entrada(T, ini, sig_idx, sig_nivel):
    """Fin exclusivo de la entrada. Si lo que sigue es un título de nivel 1 o 2, el '---' final y lo
    que le sigue es separador de sección y no texto de la entrada."""
    fin = sig_idx
    if sig_nivel is not None and sig_nivel <= 2:
        j = fin
        while j - 1 > ini and (es_blanca(T[j - 1]) or RE_HR.match(T[j - 1])):
            j -= 1
        for k in range(j, fin):
            if RE_HR.match(T[k]):
                return k
    return fin


def clase_marca(titulo):
    if RE_CERRADO.search(titulo):
        return "CERRADO", RE_CERRADO.search(titulo).group(0)
    if RE_OTRA_PALABRA.search(titulo):
        return "OTRA_PALABRA_DE_CIERRE", RE_OTRA_PALABRA.search(titulo).group(0)
    if RE_PARCIAL_ETC.search(titulo):
        return "PARCIAL_DIFERIDO_ADJUDICADA_REVERTIDO", RE_PARCIAL_ETC.search(titulo).group(0)
    return "SIN_MARCA", ""


def sesion_de_titulo(titulo):
    m = RE_CERRADO.search(titulo) or RE_OTRA_PALABRA.search(titulo)
    if m:
        s = RE_SESION.search(titulo[m.end():])
        if s:
            return s.group(0)
    return ""


def celdas(t):
    """Celdas de una fila de tabla markdown, sin cortar en las barras que están dentro de `código`."""
    t = t.strip()
    if not t.startswith("|"):
        return None
    cel, cur, en_codigo = [], [], False
    for ch in t[1:]:
        if ch == "`":
            en_codigo = not en_codigo
        if ch == "|" and not en_codigo:
            cel.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        cel.append("".join(cur).strip())
    return cel


def leer_tablero(T, heads):
    ini = next((i for i, n, t in heads if n == 2 and t.startswith("Tablero de estado")), None)
    if ini is None:
        return {}
    fin = next((i for i, n, t in heads if n <= 2 and i > ini), len(T))
    tab = {}
    for i in range(ini, fin):
        c = celdas(T[i])
        if c and len(c) >= 3 and re.match(r"^[A-Z]+-?\d+[a-z]?$", c[0]):
            tab[c[0]] = c[-1]
    return tab


def parsear(lineas):
    """Devuelve (items, tablero). Un ítem es una entrada o un resumen/constancia del encabezado."""
    T = [txt(l) for l in lineas]
    heads = encabezados(T)
    cortes = [h for h in heads if h[1] <= 3]
    tablero = leer_tablero(T, heads)
    items = []

    # Entradas
    seccion = ""
    for k, (idx, nivel, titulo) in enumerate(cortes):
        es_entrada = nivel == 3 or (nivel == 2 and RE_N2_ENTRADA.match(titulo))
        if nivel == 2 and not es_entrada:
            seccion = titulo.strip()
        if not es_entrada:
            continue
        sig_idx, sig_nivel = (cortes[k + 1][0], cortes[k + 1][1]) if k + 1 < len(cortes) else (len(T), None)
        fin = fin_de_entrada(T, idx, sig_idx, sig_nivel)
        m = RE_CODIGO.match(titulo)
        codigo = m.group(1) if m else ""
        chunk = b"".join(lineas[idx:fin])
        clase, palabra = clase_marca(titulo)
        items.append({
            "tipo": "entrada", "codigo": codigo, "nivel": nivel, "titulo": titulo, "seccion": seccion,
            "ini": idx + 1, "fin": fin, "lineas": fin - idx, "bytes": len(chunk), "sha256": sha(chunk),
            "clase_marca": clase, "marca_titulo": palabra,
            "en_tablero": "si" if codigo in tablero else "no",
            "tablero_estado_inicio": tablero.get(codigo, "")[:100],
            "_tablero_estado": tablero.get(codigo, ""),
        })

    # Encabezado: resúmenes "Anterior:" y Constancia H184
    primer_h2 = next((i for i, n, t in heads if n == 2), len(T))
    for i in range(primer_h2):
        m = RE_ANTERIOR.match(T[i])
        c = RE_CONSTANCIA.match(T[i])
        if not (m or c):
            continue
        fin = i + 1
        while fin < len(T) and es_blanca(T[fin]) and fin < primer_h2:
            fin += 1
        chunk = b"".join(lineas[i:fin])
        items.append({
            "tipo": "resumen_encabezado" if m else "constancia_encabezado",
            "codigo": (m or c).group(2 if m else 1), "nivel": "", "titulo": T[i][:100],
            "seccion": "Encabezado", "ini": i + 1, "fin": fin, "lineas": fin - i, "bytes": len(chunk),
            "sha256": sha(chunk), "clase_marca": "ENCABEZADO", "marca_titulo": "",
            "en_tablero": "no", "tablero_estado_inicio": "", "_tablero_estado": "",
            "fecha": m.group(1) if m else "",
        })
    items.sort(key=lambda f: f["ini"])
    return items, tablero


def decidir(f):
    """Asigna decision, motivo y sesion_cierre a un ítem (cambia f)."""
    if f["tipo"] != "entrada":
        f["decision"] = "MUEVE"
        f["motivo"] = "decisión del operador H232 (U0.3): resúmenes del encabezado y Constancia H184 al archivo de cerradas"
        f["sesion_cierre"] = ""
        return
    k = (f["codigo"], f["nivel"])
    if k in DECISIONES:
        f["decision"], f["motivo"] = DECISIONES[k]
    elif f["clase_marca"] == "CERRADO":
        f["decision"], f["motivo"] = "MUEVE", "marca de cierre total en el título (%s)" % f["marca_titulo"]
    elif f["clase_marca"] == "OTRA_PALABRA_DE_CIERRE":
        f["decision"], f["motivo"] = "MUEVE", "cierre con otra palabra (%s); operador H232: se muda entera" % f["marca_titulo"]
    elif f["clase_marca"] == "PARCIAL_DIFERIDO_ADJUDICADA_REVERTIDO":
        f["decision"], f["motivo"] = "SE_QUEDA", "marca %s: parcial, diferido, adjudicada, revertido o pausada se quedan" % f["marca_titulo"]
    else:
        f["decision"], f["motivo"] = "SE_QUEDA", "sin marca de cierre en el título"
    s = SESION_MANUAL.get(k)
    f["sesion_cierre"] = s if s is not None else sesion_de_titulo(f["titulo"])


# --------------------------------------------------------------------------------------
# Armado de los dos archivos
# --------------------------------------------------------------------------------------
def bloque(tag, cuerpo):
    """Bloque agregado, delimitado por marcadores y terminado en una línea en blanco."""
    out = ["<!-- %s:inicio -->" % tag] + cuerpo + ["<!-- %s:fin -->" % tag, ""]
    return [(l + "\n").encode("utf-8") for l in out]


def linea_indice(f):
    ses = f["sesion_cierre"] or SIN_SESION
    if ses.startswith("descarte:"):
        return "- %s · %s · %s" % (f["titulo"], ses, ARCHIVO_CERRADAS)
    return "- %s · cierre %s · %s" % (f["titulo"], ses, ARCHIVO_CERRADAS)


def armar(lineas, items):
    mueven = [f for f in items if f["decision"] == "MUEVE"]
    entradas = [f for f in mueven if f["tipo"] == "entrada"]
    resumenes = [f for f in mueven if f["tipo"] != "entrada"]
    sacar = set()
    for f in mueven:
        sacar.update(range(f["ini"] - 1, f["fin"]))

    # Índice en DEUDA_TECNICA.md
    cuerpo = ["## Índice de deuda cerrada", "",
              "Las entradas cerradas de este archivo se mudaron sin cambios a `%s` en la sesión H232. "
              "Esta lista tiene una línea por entrada mudada, con el título tal como figura allá y la sesión de cierre. "
              "Buscando el código en este archivo se ve que la entrada existe, que está cerrada y dónde leerla. "
              "Cuando un bug se cierra, su entrada se muda y se agrega su línea acá." % ARCHIVO_CERRADAS, "",
              "**Entradas mudadas (%d)**" % len(entradas), ""]
    cuerpo += [linea_indice(f) for f in entradas]
    cuerpo += ["", "**Resúmenes de sesión del encabezado y Constancia H184, mudados (%d)**" % len(resumenes), "",
               "Los resúmenes de sesión que estaban encadenados en el encabezado, y la Constancia H184 (encabezado histórico), "
               "están en `%s`, sección propia, en el orden en que estaban." % ARCHIVO_CERRADAS, ""]
    for f in resumenes:
        if f["tipo"] == "resumen_encabezado":
            cuerpo.append("- %s · resumen de sesión del encabezado (%s) · %s" % (f["codigo"], f["fecha"], ARCHIVO_CERRADAS))
        else:
            cuerpo.append("- %s · Constancia del encabezado histórico · %s" % (f["codigo"], ARCHIVO_CERRADAS))
    bloque_indice = bloque(TAG_INDICE, cuerpo)

    # Dónde va el índice: justo antes de '## Deuda CERRADA'
    T = [txt(l) for l in lineas]
    heads = encabezados(T)
    donde = next((i for i, n, t in heads if n == 2 and t.strip() == "Deuda CERRADA"), None)
    if donde is None:
        raise SystemExit("No encuentro el título '## Deuda CERRADA' donde insertar el índice.")

    vivo = []
    for i, l in enumerate(lineas):
        if i == donde:
            vivo.extend(bloque_indice)
        if i not in sacar:
            vivo.append(l)

    # DEUDA_CERRADA.md
    cerr = []
    pref = ["# Deuda técnica CERRADA", "",
            "Archivo de la deuda cerrada del proyecto corpus-csjn. Las entradas de este archivo se mudaron desde `%s` "
            "en la sesión H232, sin cambiar una letra, y conservan el orden relativo que tenían allá. "
            "Para encontrar una entrada se busca su código (B131, M21 y similares). `%s` tiene un índice de lo mudado, "
            "con una línea por entrada." % (ARCHIVO_VIVO, ARCHIVO_VIVO), "",
            "La regla fue que no quede nada abierto en el cuerpo de la entrada, y que si el residuo se escindió a otro "
            "código, la entrada original está cerrada. El criterio aplicado a cada entrada está en `%s`. "
            "La mudanza la hizo `scripts/auxiliares/archivar_deuda_cerrada.py`, que también demuestra con su modo "
            "`verificar` que no se perdió ningún byte." % CSV_DEFECTO]
    cerr.extend(bloque(TAG_AGREGADO, pref))
    for f in entradas:
        cerr.extend(lineas[f["ini"] - 1:f["fin"]])
    if entradas and not es_blanca(txt(cerr[-1])):
        raise SystemExit("La última entrada mudada no termina en línea en blanco; el armado necesita revisión.")
    sec = ["## Resúmenes de sesión del encabezado de %s y Constancia H184" % ARCHIVO_VIVO, "",
           "Los resúmenes de sesión que estaban encadenados en el encabezado de `%s` y la Constancia H184 "
           "(encabezado histórico) se mudaron acá en H232, sin cambios y en el orden en que estaban, del más nuevo "
           "al más viejo. Cada uno tiene su línea en el índice de `%s`." % (ARCHIVO_VIVO, ARCHIVO_VIVO)]
    cerr.extend(bloque(TAG_AGREGADO, sec))
    for f in resumenes:
        cerr.extend(lineas[f["ini"] - 1:f["fin"]])
    return b"".join(vivo), b"".join(cerr)


# --------------------------------------------------------------------------------------
# CSV
# --------------------------------------------------------------------------------------
COLUMNAS = ["tipo", "id", "codigo", "nivel", "titulo", "seccion", "linea_ini", "linea_fin", "lineas", "bytes",
            "sha256", "clase_marca", "marca_titulo", "en_tablero", "tablero_estado_inicio", "decision", "motivo",
            "sesion_cierre"]


def identificador(f):
    return "%s@L%d" % (f["codigo"] or "SIN_CODIGO", f["ini"])


def escribir_csv(items, ruta):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(COLUMNAS)
        for f in items:
            w.writerow([f["tipo"], identificador(f), f["codigo"], f["nivel"], f["titulo"], f["seccion"], f["ini"],
                        f["fin"], f["lineas"], f["bytes"], f["sha256"], f["clase_marca"], f["marca_titulo"],
                        f["en_tablero"], f["tablero_estado_inicio"], f["decision"], f["motivo"], f["sesion_cierre"]])


def leer_csv(ruta):
    with open(ruta, encoding="utf-8", newline="") as fh:
        filas = list(csv.DictReader(fh))
    for f in filas:
        for c in ("linea_ini", "linea_fin", "lineas", "bytes"):
            f[c] = int(f[c])
        f["ini"], f["fin"] = f["linea_ini"], f["linea_fin"]
        f["nivel"] = int(f["nivel"]) if f["nivel"] else ""
        f["fecha"] = ""
        if f["tipo"] == "resumen_encabezado":
            m = re.search(r"(\d{4}-\d{2}-\d{2})", f["titulo"])
            f["fecha"] = m.group(1) if m else ""
    return filas


# --------------------------------------------------------------------------------------
# Candado de conservación
# --------------------------------------------------------------------------------------
def quitar_bloques(lineas, tag):
    """Quita los bloques marcados (marcadores incluidos y una línea en blanco final). Devuelve (resto, n_bloques)."""
    ini, fin = "<!-- %s:inicio -->" % tag, "<!-- %s:fin -->" % tag
    out, i, n = [], 0, 0
    while i < len(lineas):
        t = txt(lineas[i])
        if t == ini:
            j = i
            while j < len(lineas) and txt(lineas[j]) != fin:
                j += 1
            if j >= len(lineas):
                raise SystemExit("Bloque %s sin marcador de cierre." % tag)
            j += 1
            if j < len(lineas) and es_blanca(txt(lineas[j])):
                j += 1
            i, n = j, n + 1
            continue
        out.append(lineas[i])
        i += 1
    return out, n


def verificar(origen, vivo, cerr, filas, salida=print):
    """Imprime el candado y devuelve True si todo pasa."""
    resultados = []

    def chk(nombre, cond, detalle=""):
        resultados.append(bool(cond))
        salida("  [%s] %s%s" % ("OK" if cond else "FALLA", nombre, (" — " + detalle) if detalle else ""))

    Lo, Lv, Lc = partir(origen), partir(vivo), partir(cerr)
    mueven = [f for f in filas if f["decision"] == "MUEVE"]
    entradas = [f for f in mueven if f["tipo"] == "entrada"]
    resumenes = [f for f in mueven if f["tipo"] != "entrada"]
    salida("Candado de conservación")
    salida("  original: %d líneas, %d bytes, sha256 %s" % (len(Lo), len(origen), sha(origen)[:16]))

    # 1. el original coincide con el inventario
    malos = [identificador_fila(f) for f in mueven if sha(b"".join(Lo[f["ini"] - 1:f["fin"]])) != f["sha256"]]
    chk("1. el original coincide con el inventario (sha256 de %d ítems que se mudan)" % len(mueven), not malos,
        ("difieren: %s" % ", ".join(malos[:5])) if malos else "")

    # 2. el archivo vivo nuevo == original menos lo mudado
    sacar = set()
    for f in mueven:
        sacar.update(range(f["ini"] - 1, f["fin"]))
    esperado_vivo = [l for i, l in enumerate(Lo) if i not in sacar]
    vivo_base, n_idx = quitar_bloques(Lv, TAG_INDICE)
    chk("2. %s == original menos los ítems mudados (%d líneas), con 1 bloque de índice descontado" % (ARCHIVO_VIVO, len(esperado_vivo)),
        vivo_base == esperado_vivo and n_idx == 1,
        "bloques de índice: %d; líneas vivas: %d contra %d esperadas" % (n_idx, len(vivo_base), len(esperado_vivo)))

    # 3. DEUDA_CERRADA == ítems mudados en orden, con el mismo sha256 cada uno
    cerr_base, n_ag = quitar_bloques(Lc, TAG_AGREGADO)
    orden = entradas + resumenes
    pos, mal_sha, mal_titulo = 0, [], []
    for f in orden:
        n = f["fin"] - f["ini"] + 1
        trozo = cerr_base[pos:pos + n]
        if sha(b"".join(trozo)) != f["sha256"]:
            mal_sha.append(identificador_fila(f))
        if f["tipo"] == "entrada" and (not trozo or txt(trozo[0]).lstrip("#").strip() != f["titulo"]):
            mal_titulo.append(identificador_fila(f))
        pos += n
    chk("3a. cada uno de los %d ítems mudados tiene en %s el mismo sha256 que tenía antes" % (len(orden), ARCHIVO_CERRADAS),
        not mal_sha, ("difieren: %s" % ", ".join(mal_sha[:5])) if mal_sha else "")
    chk("3b. los títulos de las %d entradas mudadas están en %s en su orden relativo original" % (len(entradas), ARCHIVO_CERRADAS),
        not mal_titulo, ("difieren: %s" % ", ".join(mal_titulo[:5])) if mal_titulo else "")
    chk("3c. %s no tiene nada más que los ítems mudados y %d bloques agregados marcados" % (ARCHIVO_CERRADAS, n_ag),
        pos == len(cerr_base) and n_ag == 2, "líneas sobrantes: %d" % (len(cerr_base) - pos))

    # 4. conservación global
    c_o, c_v, c_c = Counter(Lo), Counter(vivo_base), Counter(cerr_base)
    chk("4a. ninguna línea se pierde ni se duplica (multiconjunto de líneas: %d == %d + %d)" % (len(Lo), len(vivo_base), len(cerr_base)),
        c_o == c_v + c_c, "")
    b_o, b_v, b_c = len(origen), sum(map(len, vivo_base)), sum(map(len, cerr_base))
    chk("4b. ningún byte de texto se pierde (%d == %d + %d)" % (b_o, b_v, b_c), b_o == b_v + b_c, "")

    # 5. índice
    idx_lineas = extraer_indice(Lv)
    esperado = [f["titulo"] for f in entradas]
    obtenidos = [t for t, _ in idx_lineas["entradas"]]
    chk("5a. el índice tiene una línea por entrada mudada (%d)" % len(entradas), Counter(obtenidos) == Counter(esperado) and len(obtenidos) == len(esperado),
        "índice: %d, mudadas: %d" % (len(obtenidos), len(esperado)))
    cabeceras = Counter(txt(l) for l in cerr_base if l.startswith(b"#"))
    sin_resolver = [t for t in obtenidos if cabeceras.get("### " + t, 0) + cabeceras.get("## " + t, 0) != 1]
    chk("5b. cada línea del índice resuelve a exactamente un título de %s" % ARCHIVO_CERRADAS, not sin_resolver,
        ("sin resolver: %s" % "; ".join(sin_resolver[:3])) if sin_resolver else "")
    texto_vivo = "".join(txt(l) + "\n" for l in Lv)
    sin_codigo = [f["codigo"] for f in entradas
                  if not re.search(r"(?m)^- %s\b.* · (?:cierre|descarte:) .* · %s$" % (re.escape(f["codigo"]), re.escape(ARCHIVO_CERRADAS)), texto_vivo)]
    chk("5c. buscar el código de cada entrada mudada en %s cae en su línea del índice" % ARCHIVO_VIVO, not sin_codigo,
        ("sin línea: %s" % ", ".join(sin_codigo[:5])) if sin_codigo else "")
    cods_res = sorted(f["codigo"] for f in resumenes)
    obt_res = sorted(c for c, _ in idx_lineas["resumenes"])
    chk("5d. cada resumen de sesión y la Constancia mudados tiene su línea en el índice (%d)" % len(resumenes),
        cods_res == obt_res, "")

    ok = all(resultados)
    salida("RESULTADO: %s (%d de %d comprobaciones)" % ("CANDADO CERRADO, sin pérdida" if ok else "FALLA", sum(resultados), len(resultados)))
    return ok


def identificador_fila(f):
    return "%s@L%d" % (f.get("codigo") or "SIN_CODIGO", f["ini"])


def extraer_indice(Lv):
    """Del bloque de índice de DEUDA_TECNICA.md: [(título, sesión)] de entradas y [(código, '')] de resúmenes."""
    dentro, entradas, resumenes = False, [], []
    for l in Lv:
        t = txt(l)
        if t == "<!-- %s:inicio -->" % TAG_INDICE:
            dentro = True
            continue
        if t == "<!-- %s:fin -->" % TAG_INDICE:
            dentro = False
            continue
        if not dentro or not t.startswith("- "):
            continue
        sufijo = " · %s" % ARCHIVO_CERRADAS
        if not t.endswith(sufijo):
            continue
        cuerpo = t[2:-len(sufijo)]
        if " · resumen de sesión del encabezado (" in cuerpo:
            resumenes.append((cuerpo.split(" · ", 1)[0], ""))
        elif " · Constancia del encabezado histórico" in cuerpo:
            resumenes.append((cuerpo.split(" · ", 1)[0], ""))
        elif " · cierre " in cuerpo:
            titulo, ses = cuerpo.rsplit(" · cierre ", 1)
            entradas.append((titulo, ses))
        elif " · descarte: " in cuerpo:
            titulo, ses = cuerpo.rsplit(" · descarte: ", 1)
            entradas.append((titulo, "descarte: " + ses))
    return {"entradas": entradas, "resumenes": resumenes}


# --------------------------------------------------------------------------------------
# Modos
# --------------------------------------------------------------------------------------
def kb(n):
    return "%d B (%.1f KiB)" % (n, n / 1024.0)


def leer_origen(args, raiz):
    if args.origen_git:
        r = subprocess.run(["git", "show", "%s:%s" % (args.origen_git, ARCHIVO_VIVO)], cwd=str(raiz), capture_output=True)
        if r.returncode != 0:
            raise SystemExit("git show %s:%s falló: %s" % (args.origen_git, ARCHIVO_VIVO, r.stderr.decode("utf-8", "replace")))
        return r.stdout
    return Path(args.origen).read_bytes()


def modo_inventario(args, raiz):
    origen = Path(args.deuda or raiz / ARCHIVO_VIVO)
    datos = origen.read_bytes()
    lineas = partir(datos)
    items, tablero = parsear(lineas)
    for f in items:
        decidir(f)
    escribir_csv(items, args.csv or raiz / CSV_DEFECTO)
    ent = [f for f in items if f["tipo"] == "entrada"]
    print("Inventario de %s (%s)" % (origen, kb(len(datos))))
    print("  %d líneas; %d entradas (nivel 3: %d, nivel 2: %d); %d resúmenes 'Anterior:'; %d constancia; %d filas de tablero leídas" % (
        len(lineas), len(ent), sum(1 for f in ent if f["nivel"] == 3), sum(1 for f in ent if f["nivel"] == 2),
        sum(1 for f in items if f["tipo"] == "resumen_encabezado"), sum(1 for f in items if f["tipo"] == "constancia_encabezado"), len(tablero)))
    print("  CSV escrito en %s" % (args.csv or raiz / CSV_DEFECTO))
    print()
    print("%-22s %-12s %8s %10s" % ("tipo", "decisión", "ítems", "bytes"))
    tot = Counter(), Counter()
    for f in items:
        tot[0][(f["tipo"], f["decision"])] += 1
        tot[1][(f["tipo"], f["decision"])] += f["bytes"]
    for k in sorted(tot[0]):
        print("%-22s %-12s %8d %10d" % (k[0], k[1], tot[0][k], tot[1][k]))
    print()
    pend = [f for f in items if f["decision"] == "PENDIENTE"]
    if pend:
        print("PENDIENTES (no se mudan hasta que el operador decida): %s" % ", ".join(identificador_fila(f) for f in pend))
    # Pesos después, armando en memoria
    filas = [dict(f) for f in items]
    for f in filas:
        if f["decision"] == "PENDIENTE":
            f["decision"] = "SE_QUEDA"
    vivo, cerr = armar(lineas, filas)
    print("Pesos (PENDIENTE contado como SE_QUEDA)")
    print("  DEUDA_TECNICA.md  antes %s  después %s  (%.1f%%)" % (kb(len(datos)), kb(len(vivo)), 100.0 * len(vivo) / len(datos)))
    print("  DEUDA_CERRADA.md  antes (no existe)  después %s" % kb(len(cerr)))
    # Aviso si algún ítem a mudar figura en el tablero sin estado de cierre
    raros = [f for f in items if f["decision"] == "MUEVE" and f["en_tablero"] == "si" and not RE_ESTADO_CERRADO.search(f["_tablero_estado"])]
    if raros:
        print("AVISO: se mudan ítems cuyo estado en el tablero no dice cierre ni descarte: %s" % ", ".join(f["codigo"] for f in raros))
    print()
    print("Candado sobre el armado en memoria")
    verificar(datos, vivo, cerr, filas)


def modo_mudanza(args, raiz):
    origen = Path(args.deuda or raiz / ARCHIVO_VIVO)
    datos = origen.read_bytes()
    lineas = partir(datos)
    filas = leer_csv(args.csv or raiz / CSV_DEFECTO)
    pend = [identificador_fila(f) for f in filas if f["decision"] == "PENDIENTE"]
    if pend:
        raise SystemExit("Hay filas PENDIENTE (%s). Resolvé la decisión y regenerá el inventario." % ", ".join(pend))
    # El CSV tiene que describir el archivo actual
    for f in filas:
        if sha(b"".join(lineas[f["ini"] - 1:f["fin"]])) != f["sha256"]:
            raise SystemExit("El inventario no coincide con %s en %s. Regenerá el inventario." % (origen.name, identificador_fila(f)))
    # Los ítems que se mudan no pueden figurar en el tablero con un estado que no sea de cierre
    items_tab, tablero = parsear(lineas)
    por_id = {(f["tipo"], f["codigo"], f["ini"]): f for f in items_tab}
    for f in filas:
        if f["decision"] == "MUEVE" and f["tipo"] == "entrada":
            x = por_id[(f["tipo"], f["codigo"], f["ini"])]
            if x["en_tablero"] == "si" and not RE_ESTADO_CERRADO.search(x["_tablero_estado"]):
                raise SystemExit("%s se muda pero el tablero no dice cierre ni descarte. Corregí el tablero antes." % f["codigo"])
    vivo, cerr = armar(lineas, filas)
    salida_dir = Path(args.salida or origen.parent)
    salida_dir.mkdir(parents=True, exist_ok=True)
    (salida_dir / ARCHIVO_VIVO).write_bytes(vivo)
    (salida_dir / ARCHIVO_CERRADAS).write_bytes(cerr)
    print("Mudanza escrita en %s" % salida_dir)
    print("  %s  antes %s  después %s" % (ARCHIVO_VIVO, kb(len(datos)), kb(len(vivo))))
    print("  %s  %s" % (ARCHIVO_CERRADAS, kb(len(cerr))))
    print()
    ok = verificar(datos, (salida_dir / ARCHIVO_VIVO).read_bytes(), (salida_dir / ARCHIVO_CERRADAS).read_bytes(), filas)
    sys.exit(0 if ok else 1)


def leer_de_git(raiz, ref, nombre):
    r = subprocess.run(["git", "show", "%s:%s" % (ref, nombre)], cwd=str(raiz), capture_output=True)
    if r.returncode != 0:
        raise SystemExit("git show %s:%s falló: %s" % (ref, nombre, r.stderr.decode("utf-8", "replace")))
    return r.stdout


def modo_verificar(args, raiz):
    if not (args.origen or args.origen_git):
        raise SystemExit("Indicá el DEUDA_TECNICA.md original con --origen RUTA o --origen-git REF.")
    origen = leer_origen(args, raiz)
    if args.nuevo_git:
        vivo = leer_de_git(raiz, args.nuevo_git, ARCHIVO_VIVO)
        cerr = leer_de_git(raiz, args.nuevo_git, ARCHIVO_CERRADAS)
    else:
        base = Path(args.salida or raiz)
        vivo = (base / ARCHIVO_VIVO).read_bytes()
        cerr = (base / ARCHIVO_CERRADAS).read_bytes()
    filas = leer_csv(args.csv or raiz / CSV_DEFECTO)
    ok = verificar(origen, vivo, cerr, filas)
    sys.exit(0 if ok else 1)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raiz = Path(__file__).resolve().parents[2]
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1], formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modo", choices=["inventario", "mudanza", "verificar"])
    ap.add_argument("--deuda", help="DEUDA_TECNICA.md de entrada (por defecto, el de la raíz del repo)")
    ap.add_argument("--csv", help="CSV de inventario (por defecto %s)" % CSV_DEFECTO)
    ap.add_argument("--salida", help="carpeta donde mudanza escribe, o donde verificar lee los dos archivos nuevos")
    ap.add_argument("--origen", help="verificar: ruta del DEUDA_TECNICA.md original")
    ap.add_argument("--origen-git", help="verificar: referencia de git del DEUDA_TECNICA.md original (p. ej. un hash)")
    ap.add_argument("--nuevo-git", help="verificar: referencia de git desde la que leer DEUDA_TECNICA.md y DEUDA_CERRADA.md nuevos (p. ej. el commit del merge); si falta se leen del disco")
    ap.add_argument("--version", action="version", version="archivar_deuda_cerrada %s" % __version__)
    args = ap.parse_args()
    {"inventario": modo_inventario, "mudanza": modo_mudanza, "verificar": modo_verificar}[args.modo](args, raiz)


if __name__ == "__main__":
    main()
