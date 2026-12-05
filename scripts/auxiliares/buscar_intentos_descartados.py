#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
buscar_intentos_descartados.py — lista las líneas de la documentación que hablan de algo
descartado, revertido o con rollback.

Ubicación en el repo: scripts/auxiliares/buscar_intentos_descartados.py
Solo biblioteca estándar. SOLO LECTURA sobre la documentación: lo único que escribe es el CSV
de salida. No toca scripts/pipeline/ ni output/.

Sesión H234 (U4.1 de la pasada histórica de intentos descartados, paso 2 de la reorganización
de la deuda).

DÓNDE BUSCA
  BITACORA.md, CHANGELOG.md, DEUDA_CERRADA.md y deuda/CODIGO.md (un archivo por deuda abierta).
  No busca en DEUDA_TECNICA.md (tablero generado: repetiría los títulos) ni en deuda/README.md,
  deuda/DECISIONES.md, deuda/INTENTOS_DESCARTADOS.md ni deuda/INTENTOS_DE_CERRADAS.md.
  Se saltea, porque es el destino de la pasada y no su insumo:
    - el índice de DEUDA_CERRADA.md (repite los títulos de las entradas),
    - las secciones "Intentos descartados" de DEUDA_CERRADA.md y de deuda/CODIGO.md,
    - el encabezado de datos (entre dos líneas ---) de deuda/CODIGO.md.

QUÉ BUSCA
  NÚCLEO: los términos que H230 nombró (descartado, revertido, rollback, muerto, fallido, no rinde).
  AMPLIADO: el núcleo más parecidos (deshecho, abandonado, marcha atrás, no prosperó, sin éxito,
  no funciona, no sirve, fracaso). El CSV marca cada fila con sus términos y con nucleo=si/no.
  H230 no dejó su patrón exacto: por eso el recuento puede no coincidir con el suyo.
  La búsqueda ignora mayúsculas y tildes.

TRAMO REPETIDO
  Se parte cada documento en bloques (de un encabezado al siguiente, sin mirar dentro de bloques
  de código). Un bloque cuyo texto, encabezado incluido, es idéntico al de otro bloque anterior
  del mismo documento es "repetido" y no se cuenta: queda solo su primera aparición. Así se
  cubre el tramo repetido de la BITACORA, y cualquier otro. Con --incluir-repetidos las filas
  repetidas también se escriben, marcadas repetido=si, para auditar.

CÓDIGO AL LADO
  codigos_linea:     códigos B, M, A, VIS o HM que aparecen en la misma línea.
  codigo_contenedor: el de la entrada o el bloque que la contiene (el encabezado más cercano
                     que lleva código; en deuda/CODIGO.md, el código del archivo).
  codigo_origen:     linea, contenedor o ninguno.

SALIDA
  CSV en _meta/deuda/busqueda_intentos_h234.csv (se cambia con --salida) y un resumen de conteos
  por pantalla. La columna linea sirve para leer el bloque al trabajar; los relatos se citan por
  documento y sesión, nunca por número de línea.

USO (PowerShell, desde la raíz del repo)
    python scripts/auxiliares/buscar_intentos_descartados.py
    python scripts/auxiliares/buscar_intentos_descartados.py --incluir-repetidos
"""
import argparse
import csv
import hashlib
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

__version__ = "0.1"  # H234: versión inicial (U4.1)

RAIZ = Path(__file__).resolve().parents[2]
SALIDA_DEFECTO = "_meta/deuda/busqueda_intentos_h234.csv"

RE_HEAD = re.compile(r"^(#{1,6}) (.*)$")
RE_FENCE = re.compile(r"^\s*(```|~~~)")
RE_ARCHIVO = re.compile(r"^([A-Z]+-?\d+[a-z]?)\.md$")
RE_CODIGO = re.compile(r"\b(?:HM-?|VIS|B|M|A)\d{1,3}[a-z]?\b")
RE_COD_INICIO = re.compile(r"^(?:HM-?|VIS|B|M|A)\d{1,3}[a-z]?\b")
RE_SESION = re.compile(r"\bH\d{3}\b")
RE_SESION_PAREN = re.compile(r"\((H\d{3})\b")

NUCLEO = [
    ("descartado", r"\bdescart\w*"),
    ("revertido", r"\b(?:revert|revirt|revier)\w*"),
    ("rollback", r"\broll-?back\w*"),
    ("muerto", r"\bmuert[oa]s?\b"),
    ("fallido", r"\bfallid[oa]s?\b"),
    ("no rinde", r"\bno rind(?:e|en|io|ieron)\b"),
]
AMPLIADO = [
    ("deshecho", r"\b(?:deshech|deshiz)\w*|\bdeshacer\b"),
    ("abandonado", r"\babandon\w*"),
    ("marcha atras", r"\b(?:marcha|vuelta) atras\b"),
    ("no prospero", r"\bno prosper\w*"),
    ("sin exito", r"\bsin exito\b"),
    ("no funciona", r"\bno funcion\w*"),
    ("no sirve", r"\bno sirv\w*"),
    ("fracaso", r"\bfracas\w*"),
]
TERMINOS = [(n, re.compile(p), True) for n, p in NUCLEO] + [(n, re.compile(p), False) for n, p in AMPLIADO]

H230 = {"DEUDA": (125, 69), "BITACORA": (253, 54), "CHANGELOG": (26, 7)}

CAMPOS = ["n", "documento", "region", "bloque", "sesion_bloque", "sesiones_linea", "codigos_linea",
          "codigo_contenedor", "codigo_origen", "codigo_archivo", "terminos", "nucleo", "en_cerco",
          "repetido", "linea", "recorte"]


def plano(s):
    """Minúsculas y sin tildes, un carácter por carácter (las posiciones coinciden con el original)."""
    out = []
    for ch in s:
        b = unicodedata.normalize("NFD", ch)[0]
        low = b.lower()
        out.append(low if len(low) == 1 else b)
    return "".join(out)


def partir(texto, nivel_max, usar_cercos=True):
    """Parte el texto en bloques de un encabezado (nivel <= nivel_max) al siguiente. No mira dentro de cercos de código
    (salvo usar_cercos=False). Cada bloque: dict(nivel, titulo, pila, lineas=[(n, texto, en_cerco)])."""
    bloques, pila, en_cerco = [], [], False
    actual = {"nivel": 0, "titulo": "", "pila": [], "lineas": []}
    bloques.append(actual)
    for i, l in enumerate(texto.split("\n"), 1):
        l = l.rstrip("\r")
        if usar_cercos and RE_FENCE.match(l):
            en_cerco = not en_cerco
            actual["lineas"].append((i, l, True))
            continue
        m = None if en_cerco else RE_HEAD.match(l)
        if m and len(m.group(1)) <= nivel_max:
            nivel, titulo = len(m.group(1)), m.group(2).strip()
            while pila and pila[-1][0] >= nivel:
                pila.pop()
            pila.append((nivel, titulo))
            actual = {"nivel": nivel, "titulo": titulo, "pila": list(pila), "lineas": [(i, l, False)]}
            bloques.append(actual)
            continue
        actual["lineas"].append((i, l, en_cerco))
    return bloques


def codigos_en(t):
    return list(dict.fromkeys(RE_CODIGO.findall(t)))


def sesion_de_pila(pila):
    for _, t in reversed(pila):
        m = RE_SESION.search(t)
        if m:
            return m.group(0)
    return ""


def region_cerrada(pila):
    """Región de un bloque de DEUDA_CERRADA.md según su pila de encabezados. 'saltear' si es el índice o un 'Intentos descartados'."""
    if pila and pila[-1][1] == "Intentos descartados":
        return "saltear"
    region = "preambulo"
    for nivel, t in pila:
        if nivel == 2:
            if t.startswith("Índice"):
                region = "indice"
            elif RE_COD_INICIO.match(t):
                region = "entrada"
            elif t.startswith("Resúmenes de sesión"):
                region = "resumen_sesion"
            else:
                region = "historica"
        elif nivel >= 3:
            if RE_COD_INICIO.match(t) or region == "indice":
                region = "entrada"
    if region == "indice" and pila and pila[-1][0] == 2:
        return "saltear"
    return region


def region_deuda(pila):
    if pila and pila[-1][1] == "Intentos descartados":
        return "saltear"
    for nivel, t in pila:
        if t == "Intentos descartados":
            return "saltear"
    return "entrada" if pila else "nota_triage"


def codigo_contenedor(tipo, pila, codigo_archivo):
    for _, t in reversed(pila):
        if tipo in ("bitacora", "changelog"):
            c = codigos_en(t)
            if c:
                return "|".join(c)
        else:
            m = RE_COD_INICIO.match(t)
            if m:
                return m.group(0)
    return codigo_archivo or ""


def recorte(orig, span, ancho=170):
    a, b = max(0, span[0] - ancho), min(len(orig), span[1] + ancho)
    return ("…" if a > 0 else "") + " ".join(orig[a:b].split()) + ("…" if b < len(orig) else "")


def procesar(nombre, tipo, texto, codigo_archivo="", avisos=None):
    """Devuelve (filas, rangos_repetidos). Cada fila lleva repetido='si'/'no'."""
    n_cercos = sum(1 for l in texto.split("\n") if RE_FENCE.match(l.rstrip("\r")))
    usar_cercos = n_cercos % 2 == 0
    if not usar_cercos and avisos is not None:
        avisos.append("%s tiene %d líneas de cerco de código (número impar): se ignoran los cercos en ese documento." % (nombre, n_cercos))
    nivel_max = {"bitacora": 3, "changelog": 3, "cerrada": 4, "deuda": 3}[tipo]
    fin_enc = 0
    if tipo == "deuda":
        ls = texto.split("\n")
        if ls and ls[0].strip() == "---":
            for k in range(1, len(ls)):
                if ls[k].strip() == "---":
                    fin_enc = k + 1
                    break
    vistos, filas, rangos = {}, [], []
    for b in partir(texto, nivel_max, usar_cercos):
        cuerpo = [x for x in b["lineas"] if x[0] > fin_enc]
        if not cuerpo:
            continue
        if tipo == "cerrada":
            region = region_cerrada(b["pila"]) if b["nivel"] else "preambulo"
        elif tipo == "deuda":
            region = region_deuda(b["pila"]) if b["nivel"] else "nota_triage"
        else:
            region = "cuerpo"
        if region == "saltear":
            continue
        repetido = False
        if b["nivel"] > 0 and len(b["lineas"]) > 1:
            h = hashlib.sha1("\n".join(x[1] for x in b["lineas"]).strip().encode("utf-8")).hexdigest()
            if h in vistos:
                repetido = True
                a, z = b["lineas"][0][0], b["lineas"][-1][0]
                if rangos and a == rangos[-1][1] + 1:
                    rangos[-1][1] = z
                else:
                    rangos.append([a, z])
            else:
                vistos[h] = b["lineas"][0][0]
        contenedor = codigo_contenedor(tipo, b["pila"], codigo_archivo)
        if tipo == "cerrada" and region in ("preambulo", "resumen_sesion", "historica"):
            contenedor = ""
        ses_bloque = sesion_de_pila(b["pila"])
        for n, l, en_cerco in cuerpo:
            if not l.strip():
                continue
            p = plano(l)
            hallados = [(nom, nuc, rx.search(p)) for nom, rx, nuc in TERMINOS]
            hallados = [(nom, nuc, m) for nom, nuc, m in hallados if m]
            if not hallados:
                continue
            ini = min(m.start() for _, _, m in hallados)
            fin = max(m.end() for _, _, m in hallados if m.start() == ini)
            cods = codigos_en(l)
            ses = ses_bloque
            if tipo == "cerrada" and region in ("resumen_sesion", "historica"):
                mm = RE_SESION_PAREN.search(l)
                ses = mm.group(1) if mm else ""
            filas.append({
                "documento": nombre, "region": region, "bloque": b["titulo"][:90], "sesion_bloque": ses,
                "sesiones_linea": ";".join(list(dict.fromkeys(RE_SESION.findall(l)))[:6]),
                "codigos_linea": ";".join(cods), "codigo_contenedor": contenedor,
                "codigo_origen": "linea" if cods else ("contenedor" if contenedor else "ninguno"),
                "codigo_archivo": codigo_archivo,
                "terminos": ";".join(nom for nom, _, _ in hallados),
                "nucleo": "si" if any(nuc for _, nuc, _ in hallados) else "no",
                "en_cerco": "si" if en_cerco else "no", "repetido": "si" if repetido else "no",
                "linea": n, "recorte": recorte(l, (ini, fin)),
            })
    return filas, rangos


def clave_archivo(p):
    m = re.match(r"^([A-Z]+)-?(\d+)([a-z]?)$", p.stem)
    return (m.group(1), int(m.group(2)), m.group(3)) if m else (p.stem, 0, "")


def resumen(filas, rangos_por_doc, salida, avisos=()):
    def contar(sel, solo_nucleo):
        f = [r for r in filas if sel(r) and (r["nucleo"] == "si" or not solo_nucleo)]
        crudo = len(f)
        u = [r for r in f if r["repetido"] == "no"]
        return (crudo, len(u), sum(1 for r in u if r["codigos_linea"]), sum(1 for r in u if r["codigo_origen"] != "ninguno"))
    grupos = [("BITACORA", lambda r: r["documento"] == "BITACORA.md"),
              ("CHANGELOG", lambda r: r["documento"] == "CHANGELOG.md"),
              ("DEUDA_CERRADA.md", lambda r: r["documento"] == "DEUDA_CERRADA.md"),
              ("deuda/*.md", lambda r: r["documento"].startswith("deuda/")),
              ("DEUDA (las dos)", lambda r: r["documento"] == "DEUDA_CERRADA.md" or r["documento"].startswith("deuda/"))]
    for titulo, solo_nucleo in (("NÚCLEO (los seis términos de H230)", True), ("AMPLIADO (núcleo + parecidos)", False)):
        print("\n" + titulo)
        print("%-18s %8s %12s %8s %14s %12s" % ("grupo", "crudo", "sin repetido", "cód.lín.", "cód.lín/cont.", "sin código"))
        for g, sel in grupos:
            crudo, unico, c_lin, c_cont = contar(sel, solo_nucleo)
            print("%-18s %8d %12d %8d %14d %12d" % (g, crudo, unico, c_lin, c_cont, unico - c_cont))
    print("\nComparación con H230 (líneas / con código). H230 no dejó su patrón ni su definición de 'con código'.")
    for k, (t, c) in H230.items():
        sel = {"DEUDA": grupos[4][1], "BITACORA": grupos[0][1], "CHANGELOG": grupos[1][1]}[k]
        crudo, unico, c_lin, c_cont = contar(sel, True)
        print("  %-10s H230 %3d / %2d   |   núcleo crudo %3d, sin repetido %3d, con código en la línea %3d" % (k, t, c, crudo, unico, c_lin))
    print("\nPor término (filas sin repetido):")
    cnt = Counter()
    for r in filas:
        if r["repetido"] == "no":
            for t in r["terminos"].split(";"):
                cnt[t] += 1
    print("  " + "; ".join("%s %d" % (t, n) for t, n in cnt.most_common()))
    print("\nPor región (filas sin repetido):")
    reg = Counter((r["documento"] if not r["documento"].startswith("deuda/") else "deuda/*.md", r["region"]) for r in filas if r["repetido"] == "no")
    for (d, rg), n in sorted(reg.items()):
        print("  %-18s %-15s %d" % (d, rg, n))
    print("\nTramos repetidos (bloques idénticos a uno anterior del mismo documento):")
    for doc, rangos in rangos_por_doc.items():
        if rangos:
            tot = sum(z - a + 1 for a, z in rangos)
            grandes = sorted(rangos, key=lambda r: r[0] - r[1])[:3]
            print("  %-18s %d tramos, %d líneas; los más largos: %s" % (doc, len(rangos), tot, ", ".join("%d-%d" % (a, z) for a, z in grandes)))
    for av in avisos:
        print("\nAVISO: " + av)
    print("\nCSV: %s (%d filas)" % (salida, sum(1 for r in filas if r["repetido"] == "no")))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lista las líneas que hablan de algo descartado, revertido o con rollback (solo lectura).")
    ap.add_argument("--raiz", default=str(RAIZ))
    ap.add_argument("--salida", default=SALIDA_DEFECTO)
    ap.add_argument("--incluir-repetidos", action="store_true", help="escribe también las filas de bloques repetidos, marcadas repetido=si")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raiz = Path(a.raiz)
    docs = [("BITACORA.md", "bitacora", ""), ("CHANGELOG.md", "changelog", ""), ("DEUDA_CERRADA.md", "cerrada", "")]
    for p in sorted((raiz / "deuda").glob("*.md"), key=clave_archivo):
        m = RE_ARCHIVO.match(p.name)
        if m:
            docs.append(("deuda/" + p.name, "deuda", m.group(1)))
    filas, rangos_por_doc, avisos = [], {}, []
    for nombre, tipo, cod in docs:
        texto = (raiz / nombre).read_text(encoding="utf-8")
        f, rg = procesar(nombre, tipo, texto, cod, avisos)
        filas.extend(f)
        rangos_por_doc[nombre] = rg
    escribir = [r for r in filas if a.incluir_repetidos or r["repetido"] == "no"]
    for i, r in enumerate(escribir, 1):
        r["n"] = i
    destino = raiz / a.salida
    destino.parent.mkdir(parents=True, exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CAMPOS)
        w.writeheader()
        w.writerows(escribir)
    resumen(filas, {k: v for k, v in rangos_por_doc.items() if not k.startswith("deuda/")}, a.salida, avisos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
