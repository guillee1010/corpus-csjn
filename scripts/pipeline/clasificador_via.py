#!/usr/bin/env python3
"""
clasificador_via.py — fuente ÚNICA de la vía recursiva (corpus-csjn).
=====================================================================
Paralelo a clasificador_disposicion.py. Reusa su norm() (normalizador compartido,
\xad-aware desde v1.01) para no divergir. Importado por:
  - scripts/diagnostico/H120/build_m20.py   (validación: clave cod_via_recurso)
  - scripts/pipeline/derivar_recursos.py     (producción: csjn_casos_recursos.csv)
Una sola copia de la lógica => el número validado describe lo que se shippea. Sin drift.

Diseño (validado en disco vs gold n=136):
  - Vocabulario, no umbral: la vía está en el texto, no requiere tuneo de threshold.
  - Lee dispositivo (por_ello) y, si no aparece, considerando: la vía a veces vive
    en los fundamentos, no en el dispositivo (sobre todo el ordinario).
  - Plural + des-hifenado (vía norm v1.01): 'recurso ex­ traordinario', 'recursos
    ordinarios' se capturan igual que el singular limpio.
  - PRIMACÍA DEL ORDINARIO (doctrina, Klein): cuando coexisten 'recurso ordinario de
    apelación' y 'extraordinario', gana el ordinario. Regla con fundamento, no ad-hoc.
  - multi_recurso: flag (plural o ambos tipos presentes). Marca los candidatos a
    desagregación parte×recurso (cola SCDB ~2%); NO la resuelve.

Métrica en disco (n=136 del gold, sobre por_ello+considerando): vía 0,956.
NO modificar sin re-validar contra el gold como held-out.

Desde v0.2 (H250, M23) la vía publicada se completa con el epílogo editorial del
tomo ("Recurso ordinario interpuesto por ..."), la carátula y es_queja. Eso lo hacen
completar_via() y acceso_mixto(); via_recurso(), que lee el fallo, no cambió.
"""
import re
from clasificador_disposicion import norm   # normalizador compartido (\xad-aware v1.01)

__version__ = "0.3"  # H250 (M23): completar_via() devuelve también de dónde salió la vía. 0.2: H250 (M23, D24): completar_via() llena los vacíos y separa el salto de instancia; acceso_mixto(). Medido contra el tipo de recurso de sjconsulta. 0.1: H120

RE_ORD_AP = re.compile(r"recursos?\s+ordinarios?\s+de\s+apelaci[oó]n", re.I)  # frase canónica
RE_EXT    = re.compile(r"recursos?\s+extraordinarios?", re.I)
RE_ORD    = re.compile(r"recursos?\s+ordinarios?", re.I)
RE_PLURAL = re.compile(r"recursos\s+(?:extra)?ordinarios", re.I)


def via_recurso(por_ello, considerando=""):
    """(via, multi) a partir del dispositivo y, en su defecto, del considerando.

    via   ∈ {'recurso_extraordinario', 'recurso_ordinario', ''}  ('' = no detectada)
    multi : bool — hay más de un recurso (plural) o ambos tipos presentes.
    """
    pe, co = norm(por_ello), norm(considerando)
    tipo = ""
    for z in (pe, co):
        if RE_ORD_AP.search(z):
            tipo = "recurso_ordinario"; break        # primacía del ordinario
        if RE_EXT.search(z):
            tipo = "recurso_extraordinario"; break
        if RE_ORD.search(z):
            tipo = "recurso_ordinario"; break
    blob = pe + " || " + co
    multi = bool(RE_PLURAL.search(blob)) or (bool(RE_EXT.search(blob)) and bool(RE_ORD.search(blob)))
    return tipo, multi


# ── v0.2: lo que dicen el epílogo editorial, la carátula y es_queja ──────────
RE_EP_ORD   = re.compile(r"recursos?\s+ordinarios?", re.I)
RE_EP_EXT   = re.compile(r"recursos?\s+extraordinarios?\s+(?:federal(?:es)?\s+)?(?:(?:y\s+)?(?:interpuest|deducid)|y\b)", re.I)
RE_EP_AMBOS = re.compile(r"recursos?\s+extraordinarios?\s+(?:federal(?:es)?\s+)?y\s+(?:de\s+|recursos?\s+de\s+)?(?:queja|hecho)", re.I)
RE_EP_DENEG = re.compile(r"denegaci|denegatori|denegad", re.I)
RE_SALTO    = re.compile(r"salto\s+de\s+instancia|per\s+saltum", re.I)
RE_EXTRAD   = re.compile(r"extradici", re.I)
RE_PE_CONC  = re.compile(r"recursos?\s+extraordinarios?\s+concedid|mal\s+concedid", re.I)


def completar_via(via, por_ello, epilogo, caratula, es_queja, es_originaria):
    """(vía publicada, de dónde salió). La que se lee en el fallo y, si falta, la de otra fuente.

    fuente: `fallo` y `epilogo` son lecturas del tomo; `extradicion` sale de la ley; `queja`
    es un supuesto; `` si no hay vía.

    El salto de instancia es una forma del extraordinario (art. 257 bis CPCCN) con valor
    propio. La extradición llega siempre por recurso ordinario (ley 24.767, art. 33). La
    queja sin otra seña es por extraordinario denegado: la de un ordinario se nombra."""
    ep = norm(epilogo)
    if RE_SALTO.search(norm(por_ello)):
        return "salto_de_instancia", "fallo"
    if RE_SALTO.search(ep):
        return "salto_de_instancia", "epilogo"
    if via or es_originaria:
        return via, "fallo" if via else ""
    if RE_EP_ORD.search(ep):
        return "recurso_ordinario", "epilogo"
    if RE_EXTRAD.search(norm(caratula)):
        return "recurso_ordinario", "extradicion"
    if RE_EP_EXT.search(ep):
        return "recurso_extraordinario", "epilogo"
    if es_queja:
        return "recurso_extraordinario", "queja"
    return "", ""


def acceso_mixto(es_queja, por_ello, epilogo):
    """'si' cuando el fallo resuelve una queja y además un recurso extraordinario que la
    instancia anterior había concedido (en parte, o a otra parte); 'no' si es solo queja;
    '' si no es queja."""
    if not es_queja:
        return ""
    ep = norm(epilogo)
    concedido = (RE_EP_AMBOS.search(ep) or RE_PE_CONC.search(norm(por_ello))
                 or (RE_EP_EXT.search(ep) and not RE_EP_DENEG.search(ep)))
    return "si" if concedido else "no"
