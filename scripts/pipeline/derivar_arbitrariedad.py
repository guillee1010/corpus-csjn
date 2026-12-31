#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""derivar_arbitrariedad.py — los fallos en que la Corte aplica la doctrina de la arbitrariedad (M90, H308)

Lee csjn_casos.csv, csjn_casos_textos.csv, csjn_casos_recursos.csv, csjn_casos_dictamen.csv y csjn_casos_voces.csv.
Escribe csjn_casos_arbitrariedad.csv, una fila por entrada:

  arbitrariedad   1 si la Corte deja sin efecto o revoca la sentencia por arbitraria, 0 si no. Vacío en las entradas que
                  no son fallos
  arb_fuente      dónde está dicho: considerandos, dictamen (cuando la Corte remite a él) o sumario (la voz del tomo)
  arb_senal       por qué dio 1, una o más separadas por "|":
      descalifica     "corresponde descalificar el fallo", "acto jurisdiccional válido"
      doctrina        nombra la doctrina: "doctrina de la arbitrariedad", "sentencia arbitraria"
      derivacion      "derivación razonada del derecho vigente"
      garantias       "las garantías constitucionales que se invocan como vulneradas"
      excepcion       "aunque remite a cuestiones de hecho o de derecho común, ello no es óbice cuando…"
      voz             el sumario del tomo lleva la voz de sentencia arbitraria
  arb_frase       la frase de la primera señal, para poder controlarla. Vacía si solo está la voz

Es un dato distinto de `tipo_cuestion_federal`, que dice si la arbitrariedad aparece nombrada, también cuando la alega
la parte y la Corte la rechaza (B111).

La regla tiene tres pasos.
  1. Hay recurso extraordinario, concedido o por queja (`via_recurso`).
  2. La parte resolutiva deja sin efecto o revoca (`disposicion`). Si la Corte desestima o confirma, no aplicó la doctrina.
  3. Aparece una de las fórmulas o la voz. Las oraciones que nombran la arbitrariedad porque la alega la parte, porque el
     recurso se denegó por esa causal o porque se trata junto con la cuestión federal por inescindible no cuentan. Si la
     única voz es de cuestión federal, es 0.

Las fórmulas salieron de comparar los fallos que la Secretaría de Jurisprudencia marca en sjconsulta con los que no. Los
valores no se toman de ahí: el script no lee esa base. Contra esa marca se mide en scripts/validacion/
kappa_arbitrariedad.py. La regla se equivoca en parte de los fallos (CODEBOOK §9.1), así que sirve para comparar años o
materias y no para afirmar que un fallo es de arbitrariedad sin leerlo.

Uso: python scripts/pipeline/derivar_arbitrariedad.py [--casos CSV] [--textos CSV] [--recursos CSV] [--dictamen CSV]
         [--voces CSV] [--output CSV]
"""
__version__ = "1.0"  # H308 (M90)
import argparse, csv, re, sys
from collections import Counter
from pathlib import Path

from derivar_dictamen import limpiar

try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

PARSER = Path(__file__).resolve().parents[2] / "output" / "parser"
COLUMNAS = ["caso_id_canonico", "arbitrariedad", "arb_fuente", "arb_senal", "arb_frase"]
DISPOSICIONES = ("deja_sin_efecto", "revoca", "grant_remand_implicito")   # la sentencia apelada no queda en pie
LARGO_FRASE = 320

# Todos los patrones se buscan en minúscula y sin tildes. plano() no cambia el largo del texto, así la posición de
# lo hallado sirve para copiar la frase del original.
TILDES = str.maketrans("áéíóúüñàèìòù", "aeiouunaeiou")


def plano(texto):
    return "".join(c.lower() if len(c.lower()) == 1 else c for c in texto).translate(TILDES)


# ── Fórmulas ─────────────────────────────────────────────────────────────────
FORMULAS = [(n, re.compile(p)) for n, p in (
    ("descalifica", r"descalific\w+ (?:\w+ ){0,8}(?:acto (?:jurisdiccional|judicial)|pronunciamiento|fallo|sentencia|decision|decisorio|resolucion)"
                    r"|(?:como )?acto jurisdiccional valido"),
    ("doctrina", r"(?:doctrina|materia|supuestos?|vicio|causal)(?: \w+){0,6} (?:de|sobre|en materia de|de la) (?:la )?arbitrariedad"
                 r"|sentencias? arbitrarias?|arbitrariedad de (?:la )?sentencias?"),
    ("derivacion", r"derivacion (?:logica y )?razonada (?:y logica )?del (?:derecho|ordenamiento)|aplicacion razonada del derecho"),
    ("garantias", r"garantias constitucionales que se (?:invocan|dicen|consideran|estiman|alegan)"
                  r"|entre lo (?:debatido y )?resuelto y las garantias|relacion directa e inmediata (?:\w+ ){0,8}garantias"))]

# "aunque remite a cuestiones de hecho o de derecho común, ajenas a la instancia, ello no es óbice cuando…": las cuatro
# partes tienen que estar en la misma oración
EXCEPCION = [re.compile(p) for p in (
    r"derecho comun|derecho procesal|naturaleza procesal|(?:cuestion|materia|aspecto|circunstancia)\w* (?:de hecho|factic|procesal)"
    r"|hecho y prueba|hecho, prueba|derecho (?:publico )?local|caracter (?:procesal|local)",
    r"\bajen|materia propia|no (?:son|resultan|es) (?:susceptible|revisable)|en principio|como regla|por regla|si bien|aunque|aun cuando",
    r"no (?:es|son|constituye|constituyen|resulta) (?:obice|obstaculo)|no obsta|no impide|excepcion|cabe admitir|cabe apartarse"
    r"|ello no (?:es|resulta|constituye)",
    r"\bcuando\b|toda vez|en tanto|si (?:la|el|lo|se)|en los? (?:caso|supuesto)|aquellos supuestos")]

# ── Oraciones que nombran la arbitrariedad y no la aplican ───────────────────
RE_FIN = re.compile(r"(?<=[a-z0-9)\"”])[.;] (?=[a-z\d“\"-])")
RE_CONJUNTO = re.compile(r"inescindibl|estrechamente vinculad|en forma conjunta|de manera conjunta|conjuntamente")
RE_NO_ADMITE = re.compile(r"denego|denegad|desestim|rechaz|concedi|inadmisible|280")
RE_PARTE = re.compile(r"recurrente|apelante|\bactora\b|demandad[ao]|la defensa|agravia|sostiene|\balega|aduce|\binvoca|afirma que|\btacha"
                      r"|atribuye|cuestiona|plantea|postula|sostuvo|adujo|alego")
RE_HABLA_LA_CORTE = re.compile(r"asiste razon|esta corte|este tribunal|corresponde descalificar|conocida doctrina")

# ── Voces del sumario ────────────────────────────────────────────────────────
RE_VOZ_ARBITRARIEDAD = re.compile(r"sentencias? arbitraria|exceso ritual|cuestiones no federales")
RE_VOZ_FEDERAL = re.compile(r"cuestion(?:es)? federal(?:es)? (?:simple|compleja)|leyes federales|inconstitucionalidad de normas")


def oraciones(texto):
    """[(inicio, fin)] de cada oración de un texto ya pasado por plano()."""
    cortes = [m.end() for m in RE_FIN.finditer(texto)]
    return list(zip([0, *cortes], [*cortes, len(texto)]))


def no_la_aplica(o):
    """La oración nombra la arbitrariedad porque la alega la parte, porque no se admitió o porque se trata en conjunto."""
    if "arbitrari" not in o:
        return False
    if RE_CONJUNTO.search(o):
        return True
    return not RE_HABLA_LA_CORTE.search(o) and bool(RE_NO_ADMITE.search(o) or (RE_PARTE.search(o) and "doctrina" not in o))


def buscar(texto, es_dictamen):
    """[(señal, frase)] de las fórmulas que hay en el texto (ya limpio), en el orden de FORMULAS."""
    t, halladas = plano(texto), []
    tramos = oraciones(t)
    utiles = tramos if es_dictamen else [(a, b) for a, b in tramos if not no_la_aplica(t[a:b])]
    for nombre, patron in FORMULAS:
        for a, b in reversed(utiles):   # la última es la conclusión y no el relato
            m = patron.search(t, a, b)
            if m:
                desde = max(a, m.start() - LARGO_FRASE // 2)
                halladas.append((nombre, texto[desde:min(b, desde + LARGO_FRASE)].strip()))
                break
    for a, b in tramos:
        if all(p.search(t, a, b) for p in EXCEPCION):
            halladas.append(("excepcion", texto[a:min(b, a + LARGO_FRASE)].strip()))
            break
    return halladas


def leer_voces(voces):
    """'arbitrariedad', 'federal' o '' según las voces del sumario del tomo, [(voz, detalle)]."""
    planas = [plano(f"{v} | {d}") for v, d in voces]
    if any(RE_VOZ_ARBITRARIEDAD.search(v) and "improcedencia" not in v for v in planas):
        return "arbitrariedad"
    return "federal" if any(RE_VOZ_FEDERAL.search(v) for v in planas) else ""


def regla(recursos, uso_dictamen, considerando, dictamen, voces):
    """(valor, fuente, señales, frase) de un fallo."""
    no = ("0", "", "", "")
    if recursos["via_recurso"] != "recurso_extraordinario" or recursos["disposicion"] not in DISPOSICIONES:
        return no
    voz = leer_voces(voces)
    if voz == "federal":
        return no
    halladas, fuente = buscar(limpiar(considerando), False), "considerandos"
    if uso_dictamen.startswith("remite"):
        vistas = {n for n, _ in halladas}
        del_dictamen = [x for x in buscar(limpiar(dictamen), True) if x[0] not in vistas]
        fuente = "considerandos" if halladas else "dictamen"
        halladas += del_dictamen
    senales = [n for n, _ in halladas] + (["voz"] if voz == "arbitrariedad" else [])
    if not senales:
        return no
    return ("1", fuente if halladas else "sumario", "|".join(senales), halladas[0][1] if halladas else "")


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    for nombre in ("casos", "textos", "recursos", "dictamen", "voces"):
        ap.add_argument(f"--{nombre}", default=PARSER / ("csjn_casos.csv" if nombre == "casos" else f"csjn_casos_{nombre}.csv"))
    ap.add_argument("--output", default=PARSER / "csjn_casos_arbitrariedad.csv")
    a = ap.parse_args()
    textos, recursos, dictamen = ({r["caso_id_canonico"]: r for r in leer(x)} for x in (a.textos, a.recursos, a.dictamen))
    voces = {}
    for r in leer(a.voces):
        voces.setdefault(r["caso_id_canonico"], []).append((r["voz"], r["detalle"]))
    filas = []
    for c in leer(a.casos):
        cid, valores = c["caso_id_canonico"], ("", "", "", "")
        if c["tipo_entrada"] == "fallo":
            valores = regla(recursos[cid], dictamen[cid]["uso_dictamen"], textos[cid]["considerando_text"],
                            textos[cid]["dictamen_text"], voces.get(cid, []))
        filas.append((cid, *valores))
    with open(a.output, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNAS)
        w.writerows(filas)
    si = [f for f in filas if f[1] == "1"]
    print(f"[derivar_arbitrariedad v{__version__}] {len(filas)} filas -> {Path(a.output).name} · {len(si)} fallos con arbitrariedad")
    print(f"  arb_fuente: {dict(Counter(f[2] for f in si).most_common())}")
    print(f"  arb_senal: {dict(Counter(s for f in si for s in f[3].split('|')).most_common())}")


if __name__ == "__main__":
    main()
