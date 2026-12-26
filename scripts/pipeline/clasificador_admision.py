#!/usr/bin/env python3
"""
clasificador_admision.py — fuente ÚNICA del eje de admisibilidad (corpus-csjn).
==============================================================================
Paralelo a clasificador_disposicion.py / clasificador_via.py. Reusa su norm()
(normalizador compartido, \xad-aware) para no divergir. Importado por:
  - scripts/diagnostico/H120/build_m20.py   (validación: clave admisibilidad)
  - scripts/pipeline/derivar_recursos.py     (producción: csjn_casos_recursos.csv)
Una sola copia de la lógica => el número validado describe lo que se shippea. Sin drift.

EJE PURO (decisión H146). `admisibilidad ∈ {admite, inadmite, no_aplica, sin_marcador}`
= SOLO la decisión de acceso. La VÍA (queja vs REX directo vs ordinario) es TRANSVERSAL:
ya vive en `es_queja` / `via_recurso` / `is_originaria`, NO se fusiona en el valor.
HM-01 (dos vías de acceso, el aporte vs SCDB) se lee como el cruce `admisibilidad × es_queja`,
no como valores compuestos (admite_queja/admite_rex). Verificado en disco (H146):
  - admitir la queja IMPLICA resolver el REX (87% de las admite_queja no enuncian
    'procedente' pero 1235/1292 resuelven al fondo) → la queja es modo de acceso, no disposición;
  - la queja es transversal a la vía-tipo (98,5% REX pero 30 ordinario), a la admisibilidad
    (admite 1598 / inadmite 624) y al mérito (revoca+deja 1412 / confirma 106).

v0.3 (H250, M27). Hasta 0.2 cualquier "se desestima" contaba como rechazo del recurso, y
"agréguese la queja al principal" (la fórmula de cuando la queja se admite) también. Leídos los
484 rechazos que no tenían causa, solo 245 rechazaban un recurso. Desde 0.3 las señales de
rechazo del parser (queja_resultado, outcome) son candidatas y `_decision_rechazo` mira en el
dispositivo cuál es el objeto:
  - admite el recurso o revoca / deja sin efecto / confirma la sentencia -> admite;
  - rechaza una queja, un recurso extraordinario, ordinario o por salto  -> inadmite;
  - incidencia (reposición, eximición del depósito, recusación, nulidad, suspensión del
    trámite, denuncia por retardo)                                       -> sin_marcador;
  - juicio originario sin recurso rechazado                              -> no_aplica.

Precedencia (gate externo → interno → estructural):
  1. eje queja  (queja_resultado, parser)  — la puerta externa; estable (1485/595).
  2. eje REX    (outcome=procedente / inadmisibles del considerando+dispositivo).
  3. REX-admit por TEXTO (object-aware): 'admisible/hace lugar' + objeto∈{REX, recurso de
     queja} cuando el outcome no lo nombró 'procedente' (recupera ~10 fugas de sin_marcador).
     Objeto acotado: NO reposición, NO demanda/cautelar (esos no son acceso al REX).
  4. originaria → no_aplica (sin gate de admisibilidad: competencia originaria, art. 117).
  5. disposición ∈ fondo → admite_implicito (revoca/deja/confirma sobre el REX, sin marcador).
  6. resto → sin_marcador (competencia/liquidación/honorarios/aclaratoria: por_ello legible,
     sin decisión de acceso al REX).

NO modificar sin re-validar contra el gold como held-out.
"""
import re
from clasificador_disposicion import norm   # normalizador compartido (\xad-aware)

__version__ = "0.4"  # H250 (B218): saltea toda la cláusula "bajo apercibimiento" y reconoce "el planteo… como así también la queja" (340_p217). 0.3: H250 (M27): el rechazo mira QUÉ se desestima. 0.2: B133, mootness puro -> inadmite

# ── Eje queja (de queja_resultado, parser — ESTABLE, A/B reproducido 1485/595) ──
Q_ADMITE   = {"hace_lugar", "admisible", "procedente"}
Q_INADMITE = {"desestima", "rechaza", "inadmisible", "improcedente",
              "nula", "suspendida", "desistida"}
# 'agreguese' salió de Q_INADMITE en 0.3: "agréguese la queja al principal" es la fórmula de la queja admitida.
# 'abstracta' (queja moot) NO entra a ninguno: cae a la cascada estructural (no es admite ni inadmite).

# ── Eje REX (de outcome) ───────────────────────────────────────────────────────
R_ADMITE   = {"procedente"}
R_INADMITE = {"inadmisible_280", "inadmisible_acordada_4", "desestima", "mal_concedido",
              "desierto", "caducidad", "inadmisible", "improcedente"}

# ── Disposición de fondo (de clasificador_disposicion) = admite_implicito ───────
_FONDO = {"revoca", "deja_sin_efecto", "confirma", "modifica", "nulidad", "grant_remand_implicito"}

# ── REX-admit por TEXTO (object-aware) ─────────────────────────────────────────
# Recupera 'se declara admisible el recurso extraordinario / el recurso de queja' y
# 'hace lugar al recurso extraordinario' cuando el outcome no salió 'procedente'.
# \b antes de 'admisible' para NO disparar dentro de 'inadmisible'. Objeto acotado al
# recurso (REX/queja), NO reposición (procesal) ni demanda/cautelar (no es acceso al REX).
RE_ADMITE_REX_TXT = re.compile(
    r"(?:se\s+)?declara\w*\s+(?:formalmente\s+|parcialmente\s+)?\badmisibles?\s+"
    r"(?:el\s+|la\s+|los\s+|las\s+)?(?:recursos?\s+extraordinarios?|recursos?\s+de\s+queja)|"
    r"(?:se\s+)?hace\w*\s+lugar\s+al?\s+recursos?\s+extraordinarios?", re.I)


# ── Objeto de lo que se rechaza (v0.3) ─────────────────────────────────────────
_LIMPIA = [re.compile(x, re.I) for x in (
    r"\([^()]{0,160}\)",
    r"(?<=\bart)\.",
    r"\b(?:de|a)\s+fs\.\s*[\d/]+(?:\s*vta\.)?(?:\s*(?:,|y)\s*[\d/]+(?:\s*vta\.)?)*",
    r"bajo\s+(?:el\s+)?apercibimiento\b[^.;]*",
    r"dif(?:iér|ier|er)\w*\s+(?:la\s+consideraci[oó]n|el\s+(?:estudio|tratamiento))\s+[^.;]*",
    r"para\s+evitar\s+que\s+se\s+declare[^.;]*",
    r"(?:en\s+el\s+)?punto\s+\w+\s+de\s+(?:esta|la|su)\s+(?:presente\s+)?(?:queja|presentaci[oó]n\s+directa)",
    # la resolución del a quo que concedió o denegó el recurso no es el recurso
    r"(?:resoluci[oó]n(?:es)?|auto|decisi[oó]n|pronunciamiento\s+judicial)\b[^.;]{0,90}?\b(?:conced\w+|deneg\w+|denegatoria)\s+(?:el|los|del|en\s+la)\s+(?:recursos?|remedio)[^.;]*",
    r"pronunciamiento\s+judicial\s+del\s+auto[^.;]*")]
_VERBO_RECHAZA = r"(?:desestim\w*|rechaz\w*|declara\w*|deneg\w*|no\s+(?:se\s+)?ha(?:ce)?\s+lugar)"
_RECURSO = (
    r"(?:(?:presentes?\s+)?quejas?\b(?!\s+(?:por|de)\s+(?:retardo|denegaci[oó]n\s+de\s+justicia))|"
    r"(?:presentes?\s+)?recursos?\s+(?:extraordinari\w*|de\s+hecho|de\s+queja|ordinari\w*|directos?|"
    r"federal\w*|por\s+salto|(?:de\s+)?apelaci[oó]n|per\s+saltum)|"
    r"presentaci[oó]n(?:es)?\s+directas?|apelaci[oó]n\s+(?:extraordinaria|federal|ordinaria)|"
    r"remedios?\s+(?:federal|extraordinario)\w*)")
_RE_RECHAZA_RECURSO = re.compile(_VERBO_RECHAZA + r"[^.;]{0,120}?\b" + _RECURSO, re.I)
_RE_REPOSICION = re.compile(r"recursos?\s+(?:de\s+)?(?:reconsideraci[oó]n|aclaratoria|nulidad)|revocatoria|reposici[oó]n", re.I)
# "la petición formulada en esta queja" no es rechazar la queja; "el planteo de nulidad y la queja", sí
_RE_OTRO_OBJETO = re.compile(r"(?:petici[oó]n|planteos?|pedidos?|solicitad)(?!.*\b(?:y|como\s+as[ií]\s+tambi[eé]n)\s+(?:se\s+\w+\s+)?(?:la|el|los|las)\s+\S+(?:\s+\S+){0,2}$)", re.I)
_RE_PIERDE_DEPOSITO = re.compile(r"perdido\s+el\s+dep[oó]sito", re.I)
_RE_FORMULA_RECHAZO = re.compile(
    r"\bmal\s+concedid\w+|\bdesiert\w+|perenci[oó]n\s+de\s+la\s+instancia|"
    r"(?:declara\w*|operada)[^.;]{0,40}caducidad\s+de\s+(?:la\s+)?instancia|\binadmisible\w*|\bimprocedente\w*|"
    r"desistid\w+\s+(?:la\s+(?:presente\s+)?queja|(?:el|los)\s+recursos?|(?:esta|la)\s+presentaci[oó]n)", re.I)
_RE_FORMULA_EXCL = re.compile(
    r"(?:desestim|rechaz)\w*\s+(?:el\s+(?:planteo|pedido)|la\s+caducidad|el\s+recurso\s+de\s+(?:re|nulidad|aclar))|recusaci|"
    r"(?:inadmisible|improcedente)\w*\s+(?:la\s+(?:acci[oó]n|presentaci[oó]n|demanda))", re.I)
_RE_ADMITE_RECURSO = re.compile(
    r"(?:declara\w*|resuelve:?)[^.;]{0,60}?(?<!in)\b(?:admisibles?|procedentes?)\s+(?:la\s+queja|esta\s+queja|"
    r"(?:el|los)\s+recu\w*\s+(?:extraordinari|ordinari|de\s+queja|interpuest))|"
    r"(?:hac\w*|haber)\s+lugar\s+(?:a\s+la\s+(?:presente\s+)?queja|al?\s+(?:presente\s+)?recursos?\s+"
    r"(?:extraordinari|de\s+hecho|de\s+queja|directo|ordinari))|mal\s+denegados?|procedente\s+el\s+interpuesto", re.I)
_RE_TOCA_SENTENCIA = re.compile(
    r"\b(?:revoca|revocan|revocar|revocando(?:\s+parcialmente)?|revoc[aá]ndose|deja\w*\s+sin\s+efecto)\b[^.;]{0,60}(?:sentencia|pronunciamiento|fallo|decisi[oó]n)|"
    r"\bconfirma\w*\s+(?:la\s+)?(?:sentencia|resoluci[oó]n|decisi[oó]n)", re.I)
_RE_REPONE = re.compile(r"hac\w*\s+lugar\s+(?:al\s+recurso\s+de\s+|a\s+la\s+)?(?:reposici[oó]n|revocatoria)", re.I)
_RE_PRONOMBRE = re.compile(r"\bse\s+(?:lo|la|los|las)\s+(?:desestima|rechaza|declara)|(?:desestima|rechaza)\w*\s+(?:el|los)\s+recursos?\b", re.I)
_RE_ESTESE = re.compile(r"est[eé]se\s+a\s+lo", re.I)
_RE_CONSID_RECURSO = re.compile(r"\b(?:quejas?|recursos?\s+(?:extraordinarios?|de\s+hecho|ordinarios?|de\s+apelaci[oó]n)|interposici[oó]n\s+del\s+recurso)", re.I)
_RE_CONSID_NO_RECURSO = re.compile(r"no\s+constituyen?\b[^.]{0,60}acci[oó]n\s+o\s+recurso|retardo\s+de\s+justicia|privaci[oó]n\s+de\s+justicia", re.I)
_RE_PRESENTACION = re.compile(r"(?:desestima|rechaza)\w*\s+(?:la|las)\s+presentaci[oó]n", re.I)
_RE_CONSID_PRESENTACION = re.compile(
    r"queja\s+(?:prevista|reglada|contemplada)\s+(?:por|en)|presentaci[oó]n\s+directa[^.]{0,60}carece\s+de|"
    r"recurso\s+de\s+queja\s+no\s+es\s+susceptible|por\s+salto\s+de\s+instancia\s+que\s+se\s+promueve", re.I)
_RE_ANULA_QUEJA = re.compile(r"nulo\s+(?:todo\s+)?lo\s+actuado[^.]*queja", re.I)


def _decision_rechazo(por_ello, considerando, is_originaria):
    """Un dispositivo con señal de rechazo: ¿qué rechaza? Ver v0.3 en el encabezado."""
    p, c = norm(por_ello or ""), norm(considerando or "")
    for patron in _LIMPIA:
        p, c = patron.sub(" ", p), (patron.sub(" ", c) if patron is not _LIMPIA[0] else c)
    if _RE_ADMITE_RECURSO.search(p):
        return "admite"
    if _RE_TOCA_SENTENCIA.search(p) and not _RE_REPONE.search(p) and not re.search(r"abstract|inoficios", p, re.I):
        return "admite"
    # "se desestima el recurso y se rechaza la demanda" (art. 16, segunda parte, ley 48) resuelve el pleito
    if not is_originaria and re.search(r"recurso[^.;]*\by\s+se\s+rechaza\w*\s+la\s+demanda", p, re.I):
        return "admite"
    for rechazo in _RE_RECHAZA_RECURSO.finditer(p):
        objeto = rechazo.group(0)
        if not _RE_REPOSICION.search(objeto) and not _RE_OTRO_OBJETO.search(objeto):
            return "inadmite"
    if re.search(r"pedido\s+de\s+extradici[oó]n|improcedente\s+la\s+extradici[oó]n", p, re.I):
        return "admite"
    if (_RE_FORMULA_RECHAZO.search(p) and not _RE_FORMULA_EXCL.search(p)
            and re.search(r"recurso|queja|instancia|concedid", p, re.I)):
        return "inadmite"
    if _RE_PIERDE_DEPOSITO.search(p) and not _RE_ESTESE.search(p):
        return "inadmite"
    if is_originaria:
        return "no_aplica"
    if _RE_PRONOMBRE.search(p) and not _RE_REPOSICION.search(p) and not _RE_ESTESE.search(p):
        if _RE_CONSID_RECURSO.search(c) and not _RE_CONSID_NO_RECURSO.search(c):
            return "inadmite"
    if _RE_PRESENTACION.search(p) and _RE_CONSID_PRESENTACION.search(c) and not _RE_ESTESE.search(p):
        return "inadmite"
    if _RE_ANULA_QUEJA.search(p):
        return "inadmite"
    return "sin_marcador"


def admisibilidad(queja_resultado, outcome, disposicion, is_originaria, por_ello="", considerando=""):
    """Eje puro de admisibilidad. Devuelve 'admite' | 'inadmite' | 'no_aplica' | 'sin_marcador'.

    is_originaria: bool (el caller pasa is_originaria == '1', espejo de es_revision_fondo).
    La vía (queja/REX/ordinario) NO sale de acá: es transversal (es_queja/via_recurso).
    """
    if queja_resultado in Q_ADMITE:   return "admite"        # 1. gate queja (externo)
    if outcome != "abstracto" and (queja_resultado in Q_INADMITE or (outcome in R_INADMITE and outcome not in R_ADMITE)):
        return _decision_rechazo(por_ello, considerando, is_originaria)   # v0.3: qué se rechaza
    if queja_resultado in Q_INADMITE: return "inadmite"
    if outcome in R_ADMITE:           return "admite"        # 2. gate REX directo
    if RE_ADMITE_REX_TXT.search(norm(por_ello)):             # 3. REX-admit por texto (object-aware)
        return "admite"
    if is_originaria:                 return "no_aplica"     # 4. originaria: sin gate de admisibilidad
    # B133 (M26 paso3): mootness PURO = inadmisibilidad por falta de actualidad del agravio.
    # outcome=="abstracto" (señal validada del parser) + SIN verbo de mérito (disposicion∉fondo)
    # => los ~96 puros que devienen inadmite; los mixtos (verbo de mérito real) caen al fondo (admite).
    if outcome == "abstracto" and disposicion not in _FONDO: return "inadmite"
    if disposicion in _FONDO:         return "admite"        # 5. admite_implicito (fondo sin marcador)
    # 6. sin señal del parser: el dispositivo puede decidir igual sobre el recurso ("se rechaza la
    #    recusación y se declara inadmisible el recurso"). Si no lo hace, sin_marcador.
    return _decision_rechazo(por_ello, considerando, is_originaria)
