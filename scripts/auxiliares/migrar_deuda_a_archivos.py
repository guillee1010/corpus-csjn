#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
migrar_deuda_a_archivos.py — pasa la deuda abierta de DEUDA_TECNICA.md a un archivo por deuda (deuda/CODIGO.md).

Ubicación en el repo: scripts/auxiliares/migrar_deuda_a_archivos.py
Solo biblioteca estándar. No toca scripts/pipeline/ ni output/.

Sesión H233 (paso 2 de la reorganización de la documentación de deuda; el paso 1 es archivar_deuda_cerrada.py).
La regla es la misma: nada se resume, nada se reescribe. Este script mueve texto y le antepone un encabezado de
datos. El destino y el encabezado de cada entrada salen de la tabla de triage que aprobó el operador
(_meta/deuda/triage_h233.csv).

MODOS
  migrar      Lee DEUDA_TECNICA.md, DEUDA_CERRADA.md y la tabla de triage. Escribe deuda/CODIGO.md (uno por deuda
              abierta), deuda/DECISIONES.md, deuda/INTENTOS_DE_CERRADAS.md y la nueva DEUDA_CERRADA.md, y corre
              el candado. No escribe DEUDA_TECNICA.md: la genera después generar_tablero_deuda.py.
  verificar   Candado de conservación. Los originales se leen de un commit (--origen-git REF) y lo nuevo del
              disco o de otro commit (--nuevo-git REF). Sale con código 1 si algo falla.

A DÓNDE VA CADA LÍNEA DE DEUDA_TECNICA.md
  - Cada entrada: a su archivo, al archivo de la deuda en que se funde, o a DEUDA_CERRADA.md si el triage la cerró.
  - Las filas sin código del tablero que el triage convirtió en deuda o fundió en una: al archivo de esa deuda.
  - La sección "Decisiones pendientes del operador": a deuda/DECISIONES.md.
  - El índice de deuda cerrada: al comienzo de DEUDA_CERRADA.md.
  - El párrafo "Última actualización" del encabezado: al comienzo de los resúmenes de sesión de DEUDA_CERRADA.md.
  - Todo lo demás (título, convención vieja, estado del corpus, tablero escrito a mano, títulos de sección, mapeo
    histórico y resumen ejecutivo): al final de DEUDA_CERRADA.md, en el orden en que estaba.

CANDADO DE CONSERVACIÓN (lo que demuestra)
  1. La tabla de triage describe el DEUDA_TECNICA.md original (línea y sha256 de cada entrada).
  2. Las piezas en que se parte el original cubren todas sus líneas, sin repetir ninguna.
  3. Cada pieza está exactamente una vez, byte a byte, en su archivo de destino (mismo sha256 antes y después).
  4. deuda/DECISIONES.md, sin el bloque agregado, es la sección original.
  5. DEUDA_CERRADA.md nueva, sin los bloques agregados y sin las piezas que recibió, es byte a byte la anterior,
     salvo los tres títulos renumerados (B201, B202 y B203), que se informan.
  6. Cada archivo de deuda/ tiene un encabezado legible, con el código y el estado de la tabla de triage.
  7. Cada entrada cerrada tiene su línea en el índice, y cada línea resuelve a exactamente un título.
"""

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archivar_deuda_cerrada as A   # partir, txt, sha, parsear, encabezados, bloque, quitar_bloques
import generar_tablero_deuda as G    # formato del encabezado y lectura de deuda/

__version__ = "0.1"  # H233: migración a un archivo por deuda y candado de conservación del paso 2.

RAIZ = Path(__file__).resolve().parents[2]
VIVO = "DEUDA_TECNICA.md"
CERRADAS = "DEUDA_CERRADA.md"
TRIAGE = "_meta/deuda/triage_h233.csv"
TAG = "H233:agregado"
SESION = "H233"

# B077, B078 y B079 nombraban dos bugs cada uno. Conserva el número el que se registró primero (el trío editorial
# de H057 a H061). El trío de H066 y H067, ya archivado, pasa a B201, B202 y B203. Decisión del operador, H233.
RENOMBRES = [
    ("B077", "B201", "Quiebres de línea con guión rompen detección de outcomes — APLICADO H066"),
    ("B078", "B202", 'RE_ACORDADA_4 no captura "art. N de la acordada 4/2007" — APLICADO H066'),
    ("B079", "B203", "MERIT_OUTCOMES incompleto en classify_outcome — CERRADO H067"),
]
ANTES = "(antes %s, H066 a H068)"

# Intentos descartados cargados como muestra en H233, tomados del cuerpo de las entradas. La pasada completa
# sobre DEUDA, BITACORA y CHANGELOG es la unidad U4, que queda para otra sesión.
INTENTOS_ABIERTAS = {
    "B078": [("H058", "Zonas `acordada`, `indice` y `discurso` en la Pasada 1 de `zonificar_bloque`, como red de seguridad para contenido editorial dentro de un bloque",
              "Regresión. La marca `_en_editorial`, que no se desactiva, se prendía con un ACORDADAS suelto en sumarios temáticos y suprimía la firma; `sin_firma` subió de 34 a 74",
              "Entrada de este archivo; CHANGELOG, bloque \"B077 cerrado: secciones editoriales detectadas y extraídas\"")],
}
INTENTOS_CERRADAS = [
    ("B080", "H067", "Regex `RE_280_ABREVIADO` para las formas CPCCN y C.P.C.C.N. del art. 280",
     "Recuperaba un solo caso; se revirtió porque un caso no justifica una regex más",
     "Entrada B080 en DEUDA_CERRADA.md; CHANGELOG, línea de B080"),
    ("B086", "H072", "Tomar \"Hágase saber\" como fórmula dispositiva",
     "La revisión manual mostró que es una providencia de mero trámite; el dispositivo real está dentro del considerando",
     "BITACORA H072; entrada B086 en DEUDA_CERRADA.md"),
]


# --------------------------------------------------------------------------------------
# Lectura
# --------------------------------------------------------------------------------------
def leer_triage(datos):
    import io
    return list(csv.DictReader(io.StringIO(datos.decode("utf-8"), newline="")))


def lista(s):
    return [x.strip() for x in s.split(";") if x.strip()]


def git_show(raiz, ref, ruta):
    r = subprocess.run(["git", "-C", str(raiz), "show", "%s:%s" % (ref, ruta)], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def renombrar(lineas):
    """Aplica los tres cambios de código declarados a una lista de líneas (bytes). Devuelve (lineas, cambios)."""
    out, cambios = [], []
    for l in lineas:
        t = A.txt(l)
        nuevo = None
        for viejo, cod, tit in RENOMBRES:
            for pre in ("### ", "- "):
                base = "%s%s — %s" % (pre, viejo, tit)
                if t == base or t.startswith(base + " · "):
                    nuevo = "%s%s %s — %s%s" % (pre, cod, ANTES % viejo, tit, t[len(base):])
        if nuevo is None:
            out.append(l)
        else:
            cambios.append((t, nuevo))
            out.append((nuevo + "\n").encode("utf-8"))
    return out, cambios


# --------------------------------------------------------------------------------------
# Plan: en qué piezas se parte el original y a dónde va cada una
# --------------------------------------------------------------------------------------
def destino_de(f):
    if f["destino"] == "archivo":
        return "%s/%s.md" % (G.DIR_DEUDA, f["codigo"])
    if f["destino"] == "fundida":
        return "%s/%s.md" % (G.DIR_DEUDA, f["destino_codigo"])
    if f["destino"] in ("cerrada", "descartada"):
        return CERRADAS
    return None


def plan(O, triage):
    """Devuelve (piezas, Lo, errores). Cada pieza: tipo, clave, idx (índices de línea), destino, fila, item."""
    Lo = A.partir(O)
    T = [A.txt(l) for l in Lo]
    items, _ = A.parsear(Lo)
    filas = {f["clave"]: f for f in triage}
    errores, piezas, usados = [], [], set()

    def tomar(tipo, clave, idx, destino, fila=None, item=None):
        idx = list(idx)
        if usados & set(idx):
            errores.append("la pieza %s pisa líneas ya asignadas" % clave)
        usados.update(idx)
        piezas.append({"tipo": tipo, "clave": clave, "idx": idx, "destino": destino, "fila": fila, "item": item})

    vistas = set()
    for it in items:
        k = it["codigo"] or "L%d" % it["ini"]
        f = filas.get(k)
        if f is None or f["origen"] != "entrada":
            errores.append("la entrada %s (línea %d) no tiene fila en el triage" % (k, it["ini"]))
            continue
        vistas.add(k)
        if int(f["linea"]) != it["ini"] or f["sha256"] != it["sha256"]:
            errores.append("la fila %s del triage no describe la entrada (línea o sha256 distintos)" % k)
        if destino_de(f) is None:
            errores.append("la entrada %s no tiene destino" % k)
        tomar("entrada", k, range(it["ini"] - 1, it["fin"]), destino_de(f), f, it)
    for k, f in filas.items():
        if f["origen"] == "entrada":
            if k not in vistas:
                errores.append("la fila %s del triage no corresponde a ninguna entrada" % k)
            continue
        i = int(f["linea"]) - 1
        es_fila = T[i].lstrip().startswith("|")
        if (f["origen"] == "fila_tablero") != es_fila:
            errores.append("la línea %s no es lo que el triage dice (%s)" % (k, f["origen"]))
        if destino_de(f) is not None:
            tomar("fila" if es_fila else "parrafo", k, [i], destino_de(f), f)

    try:
        i0, i1 = T.index("<!-- H232:indice:inicio -->"), T.index("<!-- H232:indice:fin -->")
        tomar("indice", "indice", range(i0, i1 + 1), CERRADAS)
    except ValueError:
        errores.append("no encuentro el bloque del índice (H232:indice)")
    heads = A.encabezados(T)
    d0 = next((i for i, n, t in heads if n == 2 and t.startswith("Decisiones pendientes del operador")), None)
    d1 = next((i for i, n, t in heads if n == 2 and t.startswith("Tablero de estado")), None)
    if d0 is None or d1 is None or d1 <= d0:
        errores.append("no encuentro la sección de decisiones pendientes antes del tablero")
    else:
        tomar("decisiones", "decisiones", range(d0, d1), G.DECISIONES)
    u = next((i for i, t in enumerate(T) if t.startswith("**Última actualización:**")), None)
    if u is None:
        errores.append("no encuentro el párrafo de última actualización")
    else:
        fin = u + 1
        while fin < len(T) and A.es_blanca(T[fin]) and fin not in usados:
            fin += 1
        tomar("ultima", "ultima_actualizacion", range(u, fin), CERRADAS)
    resto = [i for i in range(len(Lo)) if i not in usados]
    tomar("historico", "secciones_historicas", resto, CERRADAS)
    return piezas, Lo, errores


def octetos(p, Lo):
    return b"".join(Lo[i] for i in p["idx"])


# --------------------------------------------------------------------------------------
# Armado
# --------------------------------------------------------------------------------------
def u8(lineas):
    return [(l + "\n").encode("utf-8") for l in lineas]


def punto(s):
    s = s.strip()
    return s if s.endswith((".", "?", "!")) else s + "."


def may(s):
    """Mayúscula inicial, salvo que la primera palabra sea un nombre de archivo, de función o un código."""
    primera = s.split(" ", 1)[0]
    return s[0].upper() + s[1:] if primera.isalpha() and primera.islower() else s


def archivo_deuda(f, propia, fund_ent, fund_tab, Lo):
    """Contenido de deuda/CODIGO.md. propia: pieza de la deuda. fund_ent, fund_tab: piezas que recibe."""
    todas = [propia] + fund_ent + fund_tab
    texto = b"".join(octetos(p, Lo) for p in todas).decode("utf-8")
    enc = {"codigo": f["codigo"], "titulo": f["titulo"], "estado": f["estado"], "componente": f["componente"],
           "variables": lista(f["variables"]), "toca_tesis": f["toca_tesis"], "bloquea_republicar": f["bloquea_republicar"],
           "magnitud": f["magnitud"], "magnitud_parser": f["magnitud_parser"], "magnitud_sesion": f["magnitud_sesion"],
           "sesiones": sorted(set(re.findall(r"\bH\d{3}\b", texto))), "decision_pendiente": f["decision_pendiente"],
           "sin_verificar_desde": f["sin_verificar_desde"], "alias": lista(f["alias"])}
    nota = "> **Triage %s.** %s" % (SESION, punto(may(f["evidencia"])))
    if f["control_h233"]:
        nota += " **Control sobre el código o los datos (v45.0).** %s" % punto(may(f["control_h233"]))
    if f["candidata_cierre"]:
        nota += " **Candidata a cierre.** %s" % punto(may(f["candidata_cierre"]))
    out = u8(G.formatear_encabezado(enc) + ["", nota, "", G.SEC_INTENTOS, ""])
    intentos = INTENTOS_ABIERTAS.get(f["codigo"])
    if intentos:
        out += u8(["| Sesión | Qué se probó | Por qué se descartó | Relato |", "|---|---|---|---|"])
        out += u8(["| %s |" % " | ".join(G.celda(x) for x in fila) for fila in intentos])
    else:
        out += u8([G.SIN_INTENTOS])
    out += u8(["", "## Entrada", ""])
    cab_tabla = u8(["| Ítem | Qué | Estado |", "|------|-----|--------|"])

    def separar():
        if not b"".join(out).endswith(b"\n\n"):
            out.extend(u8([""]))

    if propia["tipo"] == "entrada":
        out.append(octetos(propia, Lo))
    else:
        out.extend(u8(["Esta deuda no tenía entrada propia. Su único texto era esta fila del tablero de `DEUDA_TECNICA.md`, que se copia sin cambios.", ""]))
        out.extend(cab_tabla)
        out.append(octetos(propia, Lo))
    if fund_ent:
        separar()
        out.extend(u8(["## Entradas fundidas en %s" % SESION, ""]))
        for p in fund_ent:
            out.append(octetos(p, Lo))
            separar()
    filas_tab = [p for p in fund_tab if p["tipo"] == "fila"]
    parrafos = [p for p in fund_tab if p["tipo"] == "parrafo"]
    if fund_tab:
        separar()
        out.extend(u8(["## Del tablero anterior (texto sin código, %s)" % SESION, ""]))
        if filas_tab:
            out.extend(cab_tabla)
            for p in filas_tab:
                out.append(octetos(p, Lo))
        for p in parrafos:
            separar()
            out.append(octetos(p, Lo))
    return b"".join(out)


def linea_indice(p):
    f = p["fila"]
    etiqueta = "descarte" if f["destino"] == "descartada" else "cierre"
    return "- %s · %s %s · %s" % (p["item"]["titulo"], etiqueta, f["sesion_cierre"], CERRADAS)


def armar(O, C0, triage):
    """Devuelve ({ruta: bytes}, piezas, Lo, cambios_declarados). Lanza SystemExit si el plan no cierra."""
    piezas, Lo, errores = plan(O, triage)
    if errores:
        raise SystemExit("El plan no cierra:\n  - " + "\n  - ".join(errores))
    salida = {}
    por_destino = {}
    for p in piezas:
        por_destino.setdefault(p["destino"], []).append(p)

    # archivos de deuda
    for f in triage:
        if f["destino"] != "archivo":
            continue
        ruta = destino_de(f)
        ps = sorted(por_destino.get(ruta, []), key=lambda p: p["idx"][0])
        propia = [p for p in ps if p["clave"] == f["clave"]]
        if len(propia) != 1:
            raise SystemExit("la deuda %s no tiene una pieza propia" % f["codigo"])
        otras = [p for p in ps if p["clave"] != f["clave"]]
        salida[ruta] = archivo_deuda(f, propia[0], [p for p in otras if p["tipo"] == "entrada"],
                                     [p for p in otras if p["tipo"] != "entrada"], Lo)

    # decisiones
    dec = [p for p in piezas if p["tipo"] == "decisiones"][0]
    salida[G.DECISIONES] = b"".join(A.bloque(TAG, [
        "# Decisiones pendientes del operador", "",
        "Este archivo se edita a mano. Hasta H232 era una sección de `DEUDA_TECNICA.md` y pasó acá en %s, sin cambios. "
        "El campo `decision_pendiente` del encabezado de cada deuda cita el número de la decisión (D11, por ejemplo), "
        "y `generar_tablero_deuda.py` controla que ese número exista en esta lista. Cuando una decisión se toma, se "
        "anota acá con la sesión y se vacía el campo en la deuda." % SESION])) + octetos(dec, Lo)

    # intentos de deudas cerradas
    salida[G.INTENTOS_CERRADAS] = b"".join(u8([
        "# Intentos descartados de deudas cerradas", "",
        "Una deuda cerrada no tiene archivo en esta carpeta, así que sus intentos descartados se anotan acá, con el "
        "código en la primera columna. `generar_tablero_deuda.py` los suma al índice general "
        "(`deuda/INTENTOS_DESCARTADOS.md`) y controla que cada código sea un título de `DEUDA_CERRADA.md`. "
        "Este archivo se edita a mano.", "", G.SEC_INTENTOS, "",
        "| Código | Sesión | Qué se probó | Por qué se descartó | Relato |", "|---|---|---|---|---|"]
        + ["| %s |" % " | ".join(G.celda(x) for x in fila) for fila in INTENTOS_CERRADAS]))

    # DEUDA_CERRADA.md
    Lc, cambios_c = renombrar(A.partir(C0))
    Tc = [A.txt(l) for l in Lc]
    ini, fin = "<!-- H232:agregado:inicio -->", "<!-- H232:agregado:fin -->"
    inis = [i for i, t in enumerate(Tc) if t == ini]
    fins = [i for i, t in enumerate(Tc) if t == fin]
    if len(inis) != 2 or len(fins) != 2:
        raise SystemExit("%s no tiene los dos bloques agregados de H232 que espero." % CERRADAS)
    p1 = fins[0] + 1
    if p1 < len(Tc) and A.es_blanca(Tc[p1]):
        p1 += 1
    p2 = inis[1]
    p3 = fins[1] + 1
    if p3 < len(Tc) and A.es_blanca(Tc[p3]):
        p3 += 1
    cerradas = sorted([p for p in piezas if p["tipo"] == "entrada" and p["destino"] == CERRADAS], key=lambda p: p["idx"][0])
    # Algunas entradas viejas terminan en "---" sin línea en blanco. No hace falta agregarla: lo que sigue a cada
    # entrada es un título o un marcador, y agregar una línea rompería la comparación byte a byte del candado.
    if not A.es_blanca(Tc[p2 - 1]) or not A.es_blanca(Tc[-1]):
        raise SystemExit("%s no tiene las líneas en blanco que el armado espera." % CERRADAS)
    indice, cambios_i = renombrar([Lo[i] for i in [p for p in piezas if p["tipo"] == "indice"][0]["idx"]])
    ultima = [p for p in piezas if p["tipo"] == "ultima"][0]
    hist = [p for p in piezas if p["tipo"] == "historico"][0]
    nota = A.bloque(TAG, [
        "**Cambios de %s.** El índice de este archivo estaba hasta H232 en `DEUDA_TECNICA.md` y ahora está acá abajo. "
        "Su texto dice \"este archivo\" porque se escribió allá. Tres entradas cambiaron de código porque compartían "
        "número con otra. Son B201 (antes B077), B202 (antes B078) y B203 (antes B079), y la tabla completa está en "
        "`deuda/README.md`. Al final de las entradas se agregaron, sin cambios, las %d que el triage de %s dio por "
        "cerradas o descartadas. Al final del archivo están las secciones que `DEUDA_TECNICA.md` tenía escritas a mano "
        "hasta H232. La deuda abierta vive desde %s en `deuda/`, un archivo por código." % (SESION, len(cerradas), SESION, SESION)])
    region = A.bloque(G.TAG_CIERRES, [
        "**Entradas cerradas desde %s**" % SESION, "",
        "Las primeras %d salen del triage de %s. Las que siguen las agrega `generar_tablero_deuda.py cerrar`, una por cierre." % (len(cerradas), SESION),
        ""] + [linea_indice(p) for p in cerradas])
    cab_hist = A.bloque(TAG, [
        "## Secciones históricas de DEUDA_TECNICA.md (hasta H232)", "",
        "Lo que sigue es el texto que `DEUDA_TECNICA.md` tenía fuera de las entradas cuando se migró en %s. Está sin "
        "cambios y en el orden en que estaba. Incluye el título y la convención vieja, el estado del corpus (con "
        "cifras de H079), el tablero que se escribía a mano (sin las filas que pasaron a un archivo de `deuda/`), los "
        "títulos de sección, el mapeo de IDs históricos y el resumen ejecutivo. Es historia. El tablero vigente es "
        "`DEUDA_TECNICA.md`, que se genera." % SESION])
    nuevo = (Lc[:p1] + nota + indice + region + Lc[p1:p2] + [octetos(p, Lo) for p in cerradas] + Lc[p2:p3]
             + [octetos(ultima, Lo)] + Lc[p3:] + cab_hist + [octetos(hist, Lo)])
    salida[CERRADAS] = b"".join(nuevo)
    return salida, piezas, Lo, cambios_c + cambios_i


# --------------------------------------------------------------------------------------
# Candado de conservación
# --------------------------------------------------------------------------------------
def verificar(O, C0, triage, leer, salida=print):
    """leer(ruta) devuelve los bytes del archivo nuevo o None. Imprime el candado y devuelve True si todo pasa."""
    res = []

    def chk(nombre, cond, detalle=""):
        res.append(bool(cond))
        salida("  [%s] %s%s" % ("OK" if cond else "FALLA", nombre, (" — " + detalle) if detalle else ""))

    piezas, Lo, errores = plan(O, triage)
    ent = [p for p in piezas if p["tipo"] == "entrada"]
    chk("la tabla de triage describe el %s original (línea y sha256 de %d entradas)" % (VIVO, len(ent)), not errores,
        "; ".join(errores[:3]))
    cubre = sorted(i for p in piezas for i in p["idx"])
    chk("las %d piezas cubren las %d líneas del original, sin repetir" % (len(piezas), len(Lo)),
        cubre == list(range(len(Lo))) and sum(len(octetos(p, Lo)) for p in piezas) == len(O),
        "%d bytes" % len(O))

    nuevos, faltan, mal, ent_mal = {}, [], [], 0
    for p in piezas:
        d = p["destino"]
        if d not in nuevos:
            nuevos[d] = leer(d)
        if nuevos[d] is None:
            faltan.append(d)
            ent_mal += p["tipo"] == "entrada"
            continue
        b = octetos(p, Lo)
        if p["tipo"] == "indice":
            b = b"".join(renombrar([Lo[i] for i in p["idx"]])[0])
        if nuevos[d].count(b) != 1:
            mal.append("%s en %s (%d veces)" % (p["clave"], d, nuevos[d].count(b)))
            ent_mal += p["tipo"] == "entrada"
    chk("cada pieza está exactamente una vez, byte a byte, en su destino (%d piezas, %d archivos)" % (len(piezas), len(nuevos)),
        not faltan and not mal, "; ".join((["falta " + x for x in sorted(set(faltan))] + mal)[:4]))
    a_arch = [p for p in ent if p["destino"] != CERRADAS]
    chk("entradas con el mismo sha256 antes y después: %d en deuda/ y %d en %s" % (len(a_arch), len(ent) - len(a_arch), CERRADAS),
        ent_mal == 0, "%d entradas no coinciden" % ent_mal if ent_mal else "")

    dn = leer(G.DECISIONES)
    dec = [p for p in piezas if p["tipo"] == "decisiones"]
    chk("%s, sin el bloque agregado, es la sección original" % G.DECISIONES,
        dn is not None and dec and b"".join(A.quitar_bloques(A.partir(dn), TAG)[0]) == octetos(dec[0], Lo))

    cn = leer(CERRADAS)
    C0r, cambios = renombrar(A.partir(C0))
    ok_c, detalle = False, ""
    if cn is not None:
        R, n1 = A.quitar_bloques(A.partir(cn), TAG)
        R, n2 = A.quitar_bloques(R, G.TAG_CIERRES)
        R = b"".join(R)
        problemas = []
        for p in piezas:
            if p["destino"] != CERRADAS:
                continue
            b = octetos(p, Lo)
            if p["tipo"] == "indice":
                b = b"".join(renombrar([Lo[i] for i in p["idx"]])[0])
            if R.count(b) != 1:
                problemas.append(p["clave"])
            R = R.replace(b, b"", 1)
        ok_c = not problemas and R == b"".join(C0r)
        if ok_c:
            detalle = "%d bloques agregados; %d bytes de antes" % (n1 + n2, len(C0))
        elif problemas:
            detalle = "piezas con problema: %s" % ", ".join(problemas[:5])
        else:
            detalle = "lo que queda no es el archivo anterior (%d bytes contra %d)" % (len(R), len(b"".join(C0r)))
    chk("%s nueva, sin lo agregado y sin las piezas recibidas, es byte a byte la anterior" % CERRADAS, ok_c, detalle)
    cambios_i = renombrar([Lo[i] for p in piezas if p["tipo"] == "indice" for i in p["idx"]])[1]
    chk("cambios de texto declarados: %d líneas (3 títulos y 3 líneas del índice, por la renumeración)" % (len(cambios) + len(cambios_i)),
        len(cambios) == 3 and len(cambios_i) == 3)
    for viejo, nuevo in cambios + cambios_i:
        salida("        %s\n     -> %s" % (viejo[:110], nuevo[:110]))

    mal_enc, n_arch = [], 0
    for f in triage:
        if f["destino"] != "archivo":
            continue
        n_arch += 1
        b = leer(destino_de(f))
        if b is None:
            mal_enc.append(f["codigo"] + " (no está)")
            continue
        try:
            enc, _, _ = G.leer_archivo_deuda(b.decode("utf-8"), f["codigo"] + ".md")
            if enc["codigo"] != f["codigo"] or enc["estado"] != f["estado"] or enc["titulo"] != f["titulo"]:
                mal_enc.append(f["codigo"] + " (no coincide con el triage)")
        except ValueError as e:
            mal_enc.append("%s (%s)" % (f["codigo"], e))
    chk("los %d archivos de deuda/ tienen encabezado legible, con el código, el título y el estado del triage" % n_arch,
        not mal_enc, "; ".join(mal_enc[:4]))

    ok_i, det_i = False, ""
    if cn is not None:
        txt_c = cn.decode("utf-8")
        tits = [t for _, t in G.titulos_cerradas(txt_c)]
        ind = G.lineas_indice(txt_c)
        nuevas = [p["item"]["titulo"] for p in ent if p["destino"] == CERRADAS]
        sin = [t for t in tits if ind.count(t) != 1]
        rotas = [t for t in ind if tits.count(t) != 1]
        ok_i = not sin and not rotas and all(t in ind for t in nuevas)
        det_i = "%d títulos, %d líneas, %d cerradas en %s" % (len(tits), len(ind), len(nuevas), SESION) if ok_i else "sin línea: %s; rotas: %s" % (sin[:3], rotas[:3])
    chk("cada entrada cerrada tiene su línea en el índice y cada línea resuelve a exactamente un título", ok_i, det_i)

    salida("Candado: %s (%d de %d)." % ("PASA" if all(res) else "FALLA", sum(res), len(res)))
    return all(res)


# --------------------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------------------
def main(argv=None):
    for _s in (sys.stdout, sys.stderr):   # consola de Windows: que un carácter fuera de la página de códigos no corte la salida
        if hasattr(_s, "reconfigure"):
            _s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Migración de la deuda abierta a un archivo por deuda (corpus-csjn, H233).")
    ap.add_argument("modo", choices=["migrar", "verificar"])
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--triage", default=TRIAGE)
    ap.add_argument("--origen-git", help="commit del que se leen DEUDA_TECNICA.md y DEUDA_CERRADA.md originales")
    ap.add_argument("--nuevo-git", help="verificar: commit del que se leen los archivos nuevos (por defecto, el disco)")
    a = ap.parse_args(argv)
    raiz = Path(a.raiz)

    if a.origen_git:
        O, C0 = git_show(raiz, a.origen_git, VIVO), git_show(raiz, a.origen_git, CERRADAS)
        if O is None or C0 is None:
            print("No pude leer los originales de %s." % a.origen_git)
            return 1
    else:
        O, C0 = (raiz / VIVO).read_bytes(), (raiz / CERRADAS).read_bytes()

    if a.modo == "migrar":
        triage = leer_triage((raiz / a.triage).read_bytes())
        archivos, piezas, Lo, _ = armar(O, C0, triage)
        (raiz / G.DIR_DEUDA).mkdir(exist_ok=True)
        for rel, datos in archivos.items():
            (raiz / rel).write_bytes(datos)
        n = sum(1 for r in archivos if G.RE_ARCHIVO.match(Path(r).name))
        print("Escritos %d archivos de deuda, %s, %s y %s." % (n, G.DECISIONES, G.INTENTOS_CERRADAS, CERRADAS))
        print("Candado de conservación (original contra el disco):")
        ok = verificar(O, C0, triage, lambda r: (raiz / r).read_bytes() if (raiz / r).exists() else None)
        print("Falta generar el tablero: python scripts/auxiliares/generar_tablero_deuda.py")
        return 0 if ok else 1

    if not a.origen_git:
        print("verificar necesita --origen-git REF: después de migrar, DEUDA_TECNICA.md ya no es el original.")
        return 1
    if a.nuevo_git:
        leer = lambda r: git_show(raiz, a.nuevo_git, r)
        t = git_show(raiz, a.nuevo_git, a.triage)
    else:
        leer = lambda r: (raiz / r).read_bytes() if (raiz / r).exists() else None
        t = (raiz / a.triage).read_bytes()
    if t is None:
        print("No pude leer la tabla de triage.")
        return 1
    print("Candado de conservación (%s contra %s):" % (a.origen_git, a.nuevo_git or "el disco"))
    return 0 if verificar(O, C0, leer_triage(t), leer) else 1


if __name__ == "__main__":
    sys.exit(main())
