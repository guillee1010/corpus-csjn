#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""comunes.py — funciones que usan varios scripts del repo, una sola versión de cada una (H273)

  unir_cortes(texto)       une la palabra que el tomo corta con guion al final del renglón
  kappa(pares)             κ de Cohen y acuerdo observado entre dos codificaciones
  wilson(k, n)             intervalo de confianza de Wilson para una proporción

Cada una tiene su test en scripts/tests/test_comunes.py. Está en scripts/pipeline/ porque la cadena la importa
sin tocar sys.path y porque esa carpeta va entera al paquete de Dataverse. Los scripts de otras carpetas suman
scripts/pipeline/ a sys.path, como ya hacen para importar otros módulos de la cadena.
"""
__version__ = "1.0"  # H273 (mejora 9 de la auditoría del 27/12)
import math
import re
from collections import Counter, namedtuple
from collections.abc import Mapping

# ── Palabras cortadas a fin de renglón ───────────────────────────────────────
# En los textos de csjn_casos_textos.csv los renglones ya vienen unidos por un espacio, así que un corte se ve como
# "confir- mó" o "de\u00ad sestimó". El corte exige el espacio y una minúscula después, porque la continuación de una
# palabra va en minúscula. Así no se pegan "decreto-ley" ni "14-bis" (no hay espacio), ni "II- La" ni "ex- Banco"
# ni el número de página que el encabezado del tomo mete en medio ("debe- 13 DE JUSTICIA"), que no siguen en
# minúscula. No distingue un corte de un guion de inciso seguido de minúscula ("-segundo párrafo- dice"), porque en
# el texto unido se escriben igual.
MINUSCULA = "a-záéíóúüñ"
RE_CORTE = re.compile(rf"(\w)[\u00ad-]\s+(?=[{MINUSCULA}])")


def unir_cortes(texto):
    """Une la palabra cortada con guion o guion blando (U+00AD) y un espacio o salto de renglón, seguida de
    minúscula, y borra los guiones blandos que quedan sueltos. "confir- mó" da "confirmó"; "decreto-ley 1285/58",
    "art. 14-bis", "II- La" y "ex- Banco" quedan como están."""
    return RE_CORTE.sub(r"\1", texto).replace("\u00ad", "")


# ── κ de Cohen ───────────────────────────────────────────────────────────────
Kappa = namedtuple("Kappa", "kappa acuerdo n")


def kappa(pares):
    """κ de Cohen entre dos codificaciones de los mismos casos.

    pares: una lista de (a, b), una por caso, o un dict o Counter {(a, b): cantidad de casos}.
    Devuelve Kappa(kappa, acuerdo, n). Se lee por nombre (k.kappa, k.acuerdo) para no publicar el acuerdo como si
    fuera el κ. kappa es None si no hay casos o si las dos codificaciones usan una sola y la misma categoría: el azar
    ya explica todo el acuerdo y el κ no está definido. acuerdo es None si no hay casos."""
    tabla = Counter(pares) if not isinstance(pares, Mapping) else Counter(dict(pares))
    n = sum(tabla.values())
    if not n:
        return Kappa(None, None, 0)
    acuerdo = sum(v for (a, b), v in tabla.items() if a == b) / n
    fa, fb = Counter(), Counter()
    for (a, b), v in tabla.items():
        fa[a] += v
        fb[b] += v
    azar = sum(fa[c] * fb[c] for c in fa.keys() | fb.keys()) / (n * n)
    if azar >= 1:
        return Kappa(None, acuerdo, n)
    return Kappa((acuerdo - azar) / (1 - azar), acuerdo, n)


# ── Intervalo de Wilson ──────────────────────────────────────────────────────
def wilson(k, n, z=1.96):
    """(inferior, superior) del intervalo de Wilson para k aciertos en n casos, con z = 1,96 para el 95 %.
    Con n = 0 no hay intervalo y devuelve (nan, nan). Los extremos quedan entre 0 y 1."""
    if not n:
        return float("nan"), float("nan")
    p = k / n
    d = 1 + z * z / n
    centro = (p + z * z / (2 * n)) / d
    medio = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, centro - medio), min(1.0, centro + medio)
