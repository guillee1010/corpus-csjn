#!/usr/bin/env python3
"""
clasificador_causa.py — fuente ÚNICA de la causa de inadmisibilidad (corpus-csjn).
==================================================================================
Paralelo a clasificador_disposicion / via / admision. Portado de
parser.clasificar_causa_inadmisibilidad (H092..H107, v21.01) con el RE-CABLEO M26
paso 3: el GATE deja de ser `outcome` y pasa a `admisibilidad=="inadmite"`.

Importado por derivar_recursos.py (producción) y (futuro) build_m20/kappa (validación).

Cambios M26 paso 3:
  - GATE outcome -> admisibilidad=="inadmite".
  - DETECTORES NUEVOS anclados al tratado de la Secretaría (documento__37_.md):
      · CADUCIDAD §2.6 (por_ello, +guard polisemia §2.6.1/§2.6.2).
      · DESISTIMIENTO §2.1.11 (por_ello; 9/10 = default de depósito).
      · CUESTION_ABSTRACTA: mootness = decisión de admisibilidad (actualidad del
        agravio). Reusa la señal VALIDADA del parser (outcome=="abstracto", 148 casos
        vía H105/B113/B129) + RE_MOOT de respaldo, con guard `disposicion∉fondo`
        (separa los 96 puros de los 50 mixtos con verbo de mérito real).
  - Cola verbatim H092 (SD/FUND/DEPOSITO/FUERA/NO_RECURRIBLE) + guards holding-vs-
    antecedente (B100/B101/B103) SIN cambios, abierta a TODO `inadmite`.

Cambios M27 (tratado de la Secretaría, un detector por causal, commit separado):
  - INTERPOSICION_INCORRECTA §1.2.2: REX ante foro equivocado (no el tribunal que
    dictó la resolución, art. 257 CPCCN). Tratado §1.2.2 (1 prop, fallos 329:1538,
    312:1613, 307:639). Señal = foro equivocado + violación no subsanada, NO el
    "ante el tribunal que dictó" suelto (FP de antecedente: 339_p1417 explica la
    regla; 347_p352 la causa real es fundamentación). Va al FINAL de la cola, DESPUÉS de remite-dictamen
    (v0.5): solo drena SIN_CAUSAL, nunca preempta una causal etiquetada.
    Rinde: 2 (329_p1538/340_p1068), 0 FP. v0.2 tenía P3 ("REX presentado ante
    juzgado") → FP en 348_p1130 (holding real = extemporaneidad, no foro). v0.3
    remueve P3 tras eyeball (Guillermo).

Cambios H151 (bucket 1 del cajón SIN_CAUSAL — recall-gap remite-dictamen):
  - REMITE_DICTAMEN recall-gap: la variante "de conformidad con lo dictaminado por
    el Procurador" vive en el DISPOSITIVO (por_ello), NO en el considerando; el
    detector base sólo mira `co`. Nueva rama anclada a `pe` + verbo desestima/
    inadmisible (RE_REMITE_DICT_DISP / _VERBO), guard `disposicion∉_DISP_FONDO`
    (excluye 329_p2523/334_p109 = `confirma`, mérito). NO 'mal concedido' (bucket 3,
    329_p2005 queda en SIN_CAUSAL). GATEADA en dictamen_presente igual que la rama
    base (robusto/consistente: NO se workaroundea el parser). Rinde +5 con el flag
    actual (6º limpio 334_p417 + 345_p608 tienen wc_dictamen=0 → dictamen_presente
    False por un gap de SEGMENTACIÓN del parser en tomos recientes [Bxxx, dx. H151];
    se recuperan SOLOS al arreglar la fuente). Incluye 330_p170 (inhibitoria) que se
    auto-corrige cuando B135 le flipee la admisibilidad. Extiende el detector
    EXISTENTE, no agrega valor. Eyeball del banco completo (Guillermo).

Cambios H250 (M27, v0.6). Leídos los 484 rechazos que quedaban como SIN_CAUSAL, en ninguno de
los que rechazan un recurso falta la razón: faltaba el detector. `_causas_del_residual` agrega
los requisitos de admisibilidad del tratado y los de la queja y el recurso ordinario. Va al
final de la cascada y solo vacía el residual, nunca reemplaza una causa ya asignada. Corrige a
H150-03, que había dado el residual por irreducible: medía frases sueltas sobre todo el
residual, y la mitad de ese residual no eran rechazos de un recurso (ver clasificador_admision 0.3).

Cambios H250 (M27, v0.7). La remisión al dictamen es la forma de fundar el rechazo y no su causa.
`causa_y_fuente` la busca, en este orden, en lo que la Corte agrega de propio y en el dictamen al
que remite, y dice en cuál la leyó. Queda INADMISIBLE_REMITE_DICTAMEN solo cuando el dictamen no
da un motivo de rechazo (abre el recurso y contesta la cuestión de fondo) o el programa no lo
reconoce. Los dictámenes suelen sumar motivos: se toma el primero que la tabla encuentra.

Cambios H250 (M27, v0.8). `rechazo_que_contesta` reconoce los "se desestima" en que la Corte trata la
cuestión y el recurrente pierde. No son inadmisibilidades. Los usan derivar_recursos y el parser.

Cascada (dispositivo/explícito antes que considerando/inferencia; espejo B109):
  caducidad → desistimiento → abstracta → 280 → ac4 → SD → FUND → DEPOSITO →
  FUERA → NO_RECURRIBLE → REMITE_DICTAMEN(co) → REMITE_DICTAMEN(disp,H151) → INTERPOSICION_INCORRECTA → SIN_CAUSAL.
  (caducidad/desistimiento van PRIMERO: son holdings del por_ello; el 280/ac4 se
   ancla al considerando y puede venir de un antecedente citado — testigo 340_p251.)

NO modificar sin re-validar contra el gold/A/B.
"""
import re

__version__ = "0.10"  # H273 (mejora 9 de la auditoría del 27/12): _unhyphenate es unir_cortes() de comunes.py, que no pega "-II- Es"; el capítulo de la opinión del dictamen se encuentra en 339_p658 (causa de INADMISIBLE_REMITE_DICTAMEN a FALTA_SENTENCIA_DEFINITIVA). 0.9: H250 (M27): lectura de los 457 rechazos que faltaban; la acordada 4/2007 y el art. 280 solo son la causa si los aplica la Corte; el 280 parcial no borra lo que se contesta. 0.8: H250 (M27): rechazo_que_contesta separa los dos usos de "se desestima"; la opinión del dictamen empieza en el capítulo II si ahí ya opina. 0.7: H250 (M27): lee en el dictamen la causa de los rechazos que remiten a él. 0.6: causas del tratado que quedaban en el residual

# disposiciones de FONDO (verbo de mérito) — espejo de clasificador_disposicion._FONDO.
# Se replica como literal para no acoplar el import a la firma; si _FONDO cambia allá,
# sincronizar (igual criterio que RE_RUNNING_HEAD verbatim).
_DISP_FONDO = {"revoca", "deja_sin_efecto", "nulidad", "confirma", "modifica",
               "grant_remand_implicito"}

# ── normalización: la misma unión de palabras cortadas que el parser (comunes.unir_cortes) + whitespace ─────────
from comunes import unir_cortes as _unhyphenate  # noqa: E402

# el encabezado de página del tomo cae a veces en medio de una palabra ("sustancial- 647 DE JUSTICIA DE LA NACIÓN 337 mente")
_RE_ENCABEZADO = re.compile(r"\s*(?:\b\d{1,6}\s+)?(?:FALLOS DE LA CORTE SUPREMA|DE JUSTICIA DE LA NACI[OÓ]N)(?:\s+\d{1,6}\b)?\s*")
_RE_ENCABEZADO_COLA = re.compile(r"\s+\d{3}\s+(?=\d{1,6}\s+(?:FALLOS DE LA CORTE|DE JUSTICIA DE LA NAC))")


def _prep(text):
    text = _RE_ENCABEZADO.sub(" ", _RE_ENCABEZADO_COLA.sub(" ", re.sub(r"\s+", " ", text or "")))
    return re.sub(r"\s+", " ", _unhyphenate(text)).strip()


# v0.9 (H250). Lo que la Corte cuenta no es lo que la Corte decide.
# Los sumarios del editor, cuando el tomo los imprime pegados al fallo, traen hasta el voto de un solo juez (330_p4454).
_RE_SUMARIOS = re.compile(r"^.*\bFALLO DE LA CORTE SUPREMA\b", re.S)
# el 280 de otra causa ("declarado inadmisible (artículo 280…) en fecha 1º de julio de 2008", 331_p2376)
_RE_280_DE_OTRA_CAUSA = re.compile(r"declarad\w+\s+inadmisibles?\s+\(art[^)]{0,90}280[^)]*\)\s+(?:en|con)\s+fecha", re.I)
# la acordada 4/2007 con que el tribunal apelado denegó el recurso, o la carátula que ella prevé (345_p1421, 348_p1502)
_RE_ACORDADA_CONTADA = re.compile(
    r"a\s+juicio\s+del\s+a\s+quo|(?:la|dicha)\s+(?:alzada|c[aá]mara)\s+(?:rechaz|deneg)|car[aá]tula\s+prevista|por\s+no\s+presentado\s+el\s+recurso", re.I)
# después de mencionar la acordada, la Corte dice por qué rechaza
_CIERRE_DEL_RECHAZO = (
    ("SIN_CUESTION_FEDERAL", re.compile(r"no\s+hay\s+materia\s+federal\s+que\s+habilite|ausencia\s+de\s+toda\s+demostraci[oó]n[^.]{0,90}debido\s+proceso", re.I)),
    ("FALTA_SENTENCIA_DEFINITIVA", re.compile(r"ausencia\s+de\s+sentencia\s+definitiva\s+que[^.]{0,60}determina", re.I)),
)


# el motivo que la Corte da para un agravio suelto no es la causa del rechazo si dio otra (330_p834, 343_p15)
_RE_DEFINITIVA_PARCIAL = re.compile(r"en\s+(?:este|ese)\s+(?:aspecto|punto),?\s+el\s+recurso\s+extraordinario\s+no\s+se\s+dirige[^.]*", re.I)
_RE_280_RESTANTES = re.compile(
    r"(?:\brestantes\s+agravios\b|\bagravios\b[^.;]{0,160}\b(?:tambi[eé]n|tampoco)\b)[^;]{0,200}?\(art[^)]{0,10}280[^)]*\)", re.I)
_RE_RECHAZA_ANTES = re.compile(r"(?:desestim|rechaz)\w*\s+(?:la\s+queja|por\s+falta\s+de\s+fundamentaci[oó]n)\b.{0,220}inoficioso", re.I)


def _solo_la_corte(co):
    co = _RE_280_DE_OTRA_CAUSA.sub(" ", _RE_SUMARIOS.sub("", co))
    return _RE_DEFINITIVA_PARCIAL.sub(" ", co)


def _acordada_4(co):
    """Causa de un rechazo que menciona la acordada 4/2007. "" si no la menciona, o si solo cuenta que otro la aplicó."""
    menciones = [m for patron in (RE_ACORDADA_4_CONSIDERANDO, RE_ACORDADA_4_REGLAMENTO, RE_ACORDADA_4_DIRECTA) for m in patron.finditer(co)]
    propias = [m for m in menciones if not _RE_ACORDADA_CONTADA.search(co[max(0, m.start() - 330):m.end()])]
    if not propias:
        return ""
    cola = co[min(m.start() for m in propias):]
    return next((causa for causa, patron in _CIERRE_DEL_RECHAZO if patron.search(cola)), "ACORDADA_4_2007")

# ── 280 / Acordada 4 (VERBATIM parser L276-318) ───────────────────────────────
RE_280_CONSIDERANDO = re.compile(
    r"recurso\s+extraordinario.{0,150}?"
    r"(es|resulta|se\s+declara)\s+inadmisible"
    r".{0,150}?(?:art\.?|art[íi]culo)\s*280\s+del\s+C[óo]digo\s+Procesal",
    re.I | re.DOTALL)
RE_280_LIBRE = re.compile(
    r"\(?\s*(?:art\.?|art[íi]culo)\s*280\s+del\s+C[óo]digo\s+Procesal\s+Civil\s+y\s+Comercial",
    re.I)
RE_ACORDADA_4_CONSIDERANDO = re.compile(
    r"(?:art[s]?\.?\s*|art[íi]culo\s*)\d+\s*[°º]?\s*"
    r"(?:,\s*inc[s.]?.{0,30}?)?\s*del\s+reglamento"
    r".{0,80}?acordada\s*(?:n[°º]?\s*)?4(?!\d)\s*/?\s*(?:(?:del?\s+)?(?:20)?07)?",
    re.I | re.DOTALL)
RE_ACORDADA_4_REGLAMENTO = re.compile(
    r"reglamento.{0,60}?acordada\s*(?:n[°º]?\s*)?4(?!\d)\s*/?\s*(?:(?:del?\s+)?(?:20)?07)?",
    re.I | re.DOTALL)
RE_ACORDADA_4_DIRECTA = re.compile(
    r"(?:art[s]?\.?\s*|art[íi]culo\s*)\d+\s*[°º]?\s*"
    r"(?:,\s*inc[s.]?.{0,30}?)?\s*de\s+la\s+"
    r"acordada\s*(?:n[°º]?\s*)?4(?!\d)\s*/?\s*(?:(?:del?\s+)?(?:20)?07)?",
    re.I | re.DOTALL)

# ── DETECTORES NUEVOS (M26 paso 3) — tratado de la Secretaría ──────────────────
# CADUCIDAD §2.6: ancla dispositivo. Tratado L4941/4976/4997.
RE_CADUCIDAD_DISP = re.compile(
    r"(?:se\s+)?(?:declara|declarar|resuelve\b.{0,15})\s*(?:operada\s+)?(?:la\s+)?"
    r"caducidad\s+de\s+(?:la\s+)?instancia", re.I)
# Guard polisemia §2.6.1 (hace lugar) / §2.6.2 (rechaza): apercibimiento o rechazo del planteo.
RE_CADUCIDAD_GUARD = re.compile(
    r"apercibimiento\s+de\s+declarar|"
    r"(?:rechaz|desestim)\w*.{0,25}?(?:planteo|pedido|incidente|excepci[oó]n)\s+"
    r"(?:de\s+)?caducidad", re.I)

# DESISTIMIENTO §2.1.11: "se (lo) tiene por desistid{o} ... queja/recurso/presentación".
# Tolera adjetivo intercalado ("la presente queja") con gap acotado, sin cruzar '.'/';'.
RE_DESISTIMIENTO = re.compile(
    r"se\s+(?:lo\s+|la\s+|los\s+|las\s+)?tiene\s+por\s+desisti\w+"
    r"[^.;]{0,30}?(?:queja|recurso|presentaci[oó]n|hecho)", re.I)

# CUESTION_ABSTRACTA (respaldo textual; la señal primaria es outcome=="abstracto").
# Extiende inoficioso a 'dictar/el tratamiento/un pronunciamiento'. Guard B129 (no aside
# del dictamen) embebido como lookahead.
RE_MOOT = re.compile(
    r"inoficioso\s+(?:emitir|expedirse|pronunciarse|dictar|"
    r"(?:un\s+|el\s+|su\s+)?(?:pronunciamiento|tratamiento))"
    r"(?![^.]{0,40}(?:dictamin|procurador))|"
    r"(?:deviene|devino|devenid\w*|torn[oóa]\w*|result[oóa]\w*|qued[oó]\w*)\s+"
    r"(?:inoficioso|abstract\w+)(?![^.]{0,40}(?:dictamin|procurador))|"
    r"(?:se\s+)?declara\w*\s+abstract\w+\s+(?:la\s+)?cuesti[oó]n|"
    r"declarar\s+abstract\w+", re.I)

# ── Cola validada H092 (VERBATIM parser L630-697) ─────────────────────────────
RE_CAUSA_SENTENCIA_DEFINITIVA = re.compile(
    r"no\s+se\s+dirige\s+contra\s+(?:una\s+|la\s+)?sentencia\s+definitiva"
    r"(?:\s+o\s+equiparable)?|"
    r"no\s+(?:constituye|reviste\s+(?:el\s+)?car[aá]cter\s+de|es)\s+"
    r"(?:la\s+|una\s+)?sentencia\s+definitiva|"
    r"recurso\s+extraordinario.{0,60}?no.{0,20}?sentencia\s+definitiva", re.I)
RE_CAUSA_FUNDAMENTACION = re.compile(
    r"(?:no\s+cumple\s+con\s+el\s+requisito\s+de|carece\s+de|sin|"
    r"defectuosa|insuficiente|deficiente)\s+(?:la\s+)?"
    r"fundamentaci[oó]n\s+aut[oó]noma|"
    r"fundamentaci[oó]n\s+aut[oó]noma\s+(?:exigid|que\s+exige|requerid)", re.I)
RE_CAUSA_DEPOSITO = re.compile(
    r"no\s+(?:ha(?:berse)?\s+|se\s+ha\s+)?"
    r"(?:integrad|efectuad|abonad|acreditad|cumplid)\w+\s+(?:con\s+)?el\s+dep[oó]sito|"
    r"intimad\w+\s+a\s+(?:efectuar|integrar|abonar)\s+el\s+dep[oó]sito"
    r".{0,120}?(?:no\s+|sin\s+)", re.I)
RE_CAUSA_DEPOSITO_EXCL = re.compile(
    r"la\s+resoluci[oó]n\s+de\s+fs\.?\s*\d+[\s,]+que\s+desestim[oó]\b"
    r".{0,80}?no\s+haberse\s+(?:efectuad|integrad|abonad|acreditad|cumplid)\w*"
    r"\s+(?:con\s+)?el\s+dep[oó]sito", re.I)
RE_CAUSA_FUERA_TERMINO = re.compile(
    r"(?:recurso|queja|apelaci[oó]n|remedio|presentaci[oó]n)\s+\w*\s*"
    r"(?:fue\s+|ha\s+sido\s+|resulta\s+|es\s+|deducid[ao]\s+)?"
    r"(?:interpuest|deducid|present)?\w*\s+(?:de\s+manera\s+|en\s+forma\s+)?"
    r"extempor[aá]ne|"
    r"(?:recurso|queja|apelaci[oó]n)\s+\w*\s*(?:fue\s+|ha\s+sido\s+)?"
    r"(?:interpuest|deducid)\w+\s+fuera\s+del?\s+(?:plazo|t[eé]rmino)", re.I)
RE_CAUSA_FUERA_TERMINO_EXCL = re.compile(
    r"declar[oó]\s+extempor|"
    r"constancia\s+\w+\s+(?:resulta\s+|es\s+)?extempor|"
    r"(?:declaraci[oó]n\s+de\s+incompetencia|demanda)\s+\w*\s*"
    r"(?:resulta\s+|fue\s+|es\s+)?extempor", re.I)
RE_CAUSA_FUERA_TERMINO_EXCL_DISP = re.compile(
    r"(?:se\s+)?(?:desestima\w*|rechaza\w*|no\s+ha\s+lugar\s+a)\s+"
    r"(?:el\s+|la\s+|los\s+|las\s+)?(?:recurso\s+de\s+)?"
    r"(?:reposici[oó]n|revocatoria|aclaratoria)", re.I)
RE_CAUSA_REMITE_DICTAMEN = re.compile(
    r"se\s+remite|comparte\s+(?:los\s+)?(?:sus\s+)?fundamentos|"
    r"adecuado\s+tratamiento\s+en\s+el\s+dictamen|"
    r"dictamen\s+(?:de|del|de\s+la)\s+(?:se[ñn]or|se[ñn]ora)\s+[Pp]rocurador", re.I)

# ── REMITE_DICTAMEN recall-gap (H151 bucket 1) — variante del DISPOSITIVO ───────
# "de conformidad con lo dictaminado por el/la (señor/a) Procurador..." en el por_ello
# (el detector base sólo mira `co`). GATEADA en dictamen_presente igual que la base —
# NO se workaroundea el parser. Los casos con remisión real pero wc_dictamen=0
# (334_p417/345_p608) son un gap de SEGMENTACIÓN del parser (Bxxx, clusteriza en tomos
# recientes); se recuperan al arreglar la fuente, no acá. Va con verbo desestima/
# inadmisible (NO 'mal concedido' = bucket 3) y guard ∉ fondo.
RE_REMITE_DICT_DISP = re.compile(
    r"de\s+conformidad\s+con\s+lo\s+dictaminad\w+\s+por\s+(?:el\s+|la\s+)?"
    r"(?:se[ñn]or\w?\s+|se[ñn]ora\s+)?procurador", re.I)
RE_REMITE_DICT_DISP_VERBO = re.compile(
    r"se\s+desestima|desestimar\b|"
    r"(?:se\s+declara|declarar)\s+inadmisible|inadmisible\s+el\s+recurso", re.I)

RE_CAUSA_NO_RECURRIBLE = re.compile(
    r"(?:las\s+(?:decisiones|sentencias|resoluciones)\s+(?:dictadas?\s+)?"
    r"(?:de|por)\s+(?:esta\s+|la\s+)?corte|las\s+sentencias\s+del\s+tribunal)"
    r".{0,130}?no\s+son,?\s*(?:como\s+principio,?\s*)?suscepti\w*\s+de\s+"
    r"(?:recurso|reposici[oó]n|revocatoria|nulidad)", re.I)
RE_CAUSA_NO_RECURRIBLE_EXCL = re.compile(
    r"(?:se\s+resuelve\s+)?hac(?:er|e)\s+lugar\s+(?:a\s+)?(?:al?\s+|la\s+)?"
    r"(?:recurso\s+de\s+)?(?:reposici[oó]n|revocatoria)", re.I)

# ── INTERPOSICION_INCORRECTA §1.2.2 (M27) — REX ante foro equivocado ───────────
# Foro equivocado + violación NO subsanada. NO el "ante el tribunal que dictó"
# suelto (eso es la regla; FP de antecedente 339_p1417/347_p352). Anclado a
# considerando+por_ello; va al final de la cola (solo drena SIN_CAUSAL).
RE_INTERP_INCORRECTA = re.compile(
    # P1: (no) presentado/interpuesto ante el tribunal/cámara que dictó
    r"(?:no\s+fue\s+|no\s+se\s+ha\s+)(?:present|interpu|deduc)\w+\s+ante\s+(?:el\s+|la\s+)?"
    r"(?:tribunal|c[aá]mara|[oó]rgano)\s+que\s+(?:dict|pronunci)\w*"
    r"|"
    # P2: debe/debía interponerse ante el tribunal que dictó … sin que … subsane
    r"(?:debe\s+ser\s+|deb[ií]a\s+(?:ser\s+)?)(?:interpu|present|deduc)\w+\s+ante\s+(?:el\s+|la\s+)?"
    r"(?:tribunal|c[aá]mara|[oó]rgano)\s+que\s+(?:dict|pronunci)\w*[^.]{0,160}?"
    r"(?:sin\s+que|no)[^.]{0,90}?subsan",
    re.I)
# NOTA: P3 ("REX presentado ante juzgado de primera instancia") REMOVIDA — era FP:
# 348_p1130 se presentó ante el juzgado pero el holding es EXTEMPORANEIDAD (llegó
# vencido el plazo del art. 257), no foro equivocado. El hecho del foro ≠ el ground.


# ── Requisitos que quedaban en el residual (v0.6, H250) ───────────────────────
def _c(p):
    return re.compile(p, re.I)

# Orden: primero los defectos de la presentación (firma, tribunal, plazo, depósito), que cortan
# el examen; después los del recurso; al final, la falta de cuestión federal y las remisiones.
_RESIDUAL_CONSIDERANDO = (
    ("INADMISIBLE_REMITE_DICTAMEN", _c(
        r"(?:comparte|hace\s+suy[oa]s?)\b[^.]{0,120}(?:fundamentos|consideraciones|conclusiones)[^.]{0,120}(?:dictamen|procurador)|"
        r"encuentran\s+adecuada\s+respuesta\s+en\s+el\s+dictamen")),
    # enjuiciamiento de magistrados: fórmula fija, va antes porque el fallo repasa otras reglas
    ("SIN_CUESTION_FEDERAL", _c(r"no\s+hay\s+materia\s+federal|vicios\s+de\s+fundamento\s+que\s+susciten\s+cuesti[oó]n\s+federal|s[oó]lo\s+cuando\s+se\s+acredita\s+la\s+violaci[oó]n\s+del\s+debido\s+proceso")),
    ("RECURRENTE_PROFUGO", _c(r"\bpr[oó]fug[oa]\b[^.]{0,120}(?:obsta|jurisprudencia)")),
    ("FALTA_FIRMA_O_PERSONERIA", _c(
        r"firmad\w+\s+[uú]nicamente\s+por\s+el\s+letrado|solo\s+cuenta\s+con\s+la\s+firma\s+del\s+letrado|"
        r"acto\s+jur[ií]dico\s+inexistente|requisito\s+esencial,?\s+como\s+es\s+la\s+firma|"
        r"ratifica\w+\s+(?:de\s+)?la\s+gesti[oó]n|como\s+gestora?\s+procesal")),
    ("DESISTIMIENTO", _c(r"tener\s+por\s+desistida\s+la\s+presente\s+queja")),
    ("PAGO_SIN_RESERVA", _c(r"t[aá]citamente\s+desistida|(?:renuncia|desistimiento)\s+(?:o\s+desistimiento\s+)?t[aá]cit[oa]\s+de(?:l|\s+su)\s+recurso")),
    ("INTERPOSICION_INCORRECTA", _c(
        r"inv[aá]lida\s+la\s+presentaci[oó]n\s+del\s+escrito\s+que\s+se\s+haga\s+ante\s+los\s+tribunales|"
        r"tal\s+defecto\s+no\s+se\s+suple\s+con\s+la\s+ulterior|susceptible\s+de\s+ser\s+deducido\s+por\s+medio\s+postal")),
    ("QUEJA_IMPROCEDENTE", _c(
        r"\b(?:queja|recurso\s+(?:directo|de\s+queja|de\s+hecho))\b[^.]{0,260}(?:medio\s+de\s+impugnaci[oó]n\s+s[oó]lo|"
        r"tal\s+recurso\s+no\s+ha\s+sido\s+interpuesto|no\s+medi[oó]\s+una\s+denegatoria)|"
        r"recurso\s+no\s+ha\s+sido\s+interpuesto|no\s+constituye\s+v[ií]a\s+h[aá]bil\s+para\s+que\s+la\s+corte|"
        r"interpuesto\s+y\s+denegado\s+una\s+apelaci[oó]n|debi[oó]\s+interponer\s+directamente\s+el\s+recurso\s+de\s+queja|"
        r"recurso\s+de\s+apelaci[oó]n\s+al\s+que\s+se\s+vincula\s+esta\s+queja\s+no\s+re[uú]ne\s+ese\s+car[aá]cter")),
    ("DEPOSITO_PREVIO", _c(
        r"boleta\s+bancaria\s+no\s+corresponde\s+atribuir|dep[oó]sito[^.]{0,80}acompa[ñn]ad[oa]\s+extempor|"
        r"no\s+haberse\s+(?:efectuado|acreditado)\s+en\s+t[eé]rmino|incumplimiento\s+de\s+una\s+exigencia\s+enteramente\s+previsible|"
        r"(?:requerimiento\s+de\s+la\s+previsi[oó]n\s+presupuestaria|acordada\s+47/91)[^.]{0,200}(?:no\s+es\s+id[oó]nea|caducidad|quinto\s+d[ií]a)|"
        r"(?:no\s+cumpli[oó]\s+con\s+el|dejar\s+de\s+lado\s+la\s+exigencia\s+del)\s+dep[oó]sito|caducidad\s+autom[aá]tica\s+del\s+acogimiento")),
    ("FUERA_DE_TERMINO", _c(
        r"inadmisible\s+por\s+extempor[aá]ne|(?:recurso|remedio|queja|apelaci[oó]n)[^.]{0,220}(?:extempor[aá]ne\w+|(?:vencid|fenecid)\w+\s+el\s+(?:plazo|t[eé]rmino)|fuera\s+(?:de|del)\s+(?:plazo|t[eé]rmino))|"
        r"plazo[^.]{0,200}(?:hab[ií]a\s+(?:vencido|expirado)|perentorio\s+y\s+no\s+se\s+interrumpe)")),
    ("SALTO_DE_INSTANCIA_SIN_REQUISITOS", _c(r"(?:recurso\s+(?:extraordinario\s+)?por\s+salto\s+de\s+instancia|art[^ ]*\s+257\s+bis)")),
    ("RECURSO_CONDICIONADO", _c(
        r"(?:recurso|remedio|apelaci[oó]n)[^.]{0,160}(?:en\s+forma\s+condicionada|condicionado\s+a|modo\s+subsidiario)|"
        r"inadmisible\s+la\s+adhesi[oó]n|v[aá]lida\s+la\s+adhesi[oó]n")),
    ("CUESTION_FEDERAL_NO_INTRODUCIDA", _c(
        r"(?:no\s+ha\w*\s+sido\s+(?:oportunamente\s+)?(?:introducid|invocad|interpuest|plantead)\w+\s*(?:oportunamente\s+)?en\s+el\s+(?:curso\s+del\s+)?proceso)|"
        r"no\s+fueron\s+mantenidas\s+durante|fruto\s+de\s+una\s+reflexi[oó]n\s+tard[ií]a|no\s+expres[oó]\s+agravios\s+sobre")),
    ("SUPERINTENDENCIA", _c(r"actuaciones\s+de\s+superintendencia\s+que\s+no\s+constituyen")),
    ("LAUDO_IRRECURRIBLE", _c(r"renunciado\s+expresamente\s+a\s+interponer\s+recursos\s+judiciales")),
    ("FALTA_SENTENCIA_DEFINITIVA", _c(
        r"no\s+(?:es|son|resulta\s+ser|reviste|constituyen?|configuran?|se\s+dirigen?\s+contra)[^.]{0,60}(?:sentencia\s+definitiva|definitiv[oa]s?\b)|"
        r"sentencias\s+incompletas|resolu(?:ci[oó]n\s+de|ver)\s+la\s+causa\s+por\s+partes|fraccionamiento\s+de\s+su\s+jurisdicci[oó]n|falta\s+de\s+sentencia\s+definitiva|"
        r"carece\s+de\s+(?:la\s+mencionada\s+calidad|car[aá]cter\s+de\s+sentencia\s+definitiva)|improcedente\s+—por\s+prematuro—")),
    ("SUPERIOR_TRIBUNAL_DE_LA_CAUSA", _c(
        r"recaudo\s+formal\s+de\s+superior\s+tribunal|no\s+se\s+dirige\s+contra\s+la\s+sentencia\s+(?:dictada\s+por\s+el|del)\s+(?:tribunal\s+superior|superior\s+tribunal)|"
        r"pronunciamiento\s+final\s+dictado\s+por\s+el\s+superior\s+tribunal|car[aá]cter\s+de\s+tribunal\s+intermedio|"
        r"recurso\s+pertinente\s+ante\s+el\s+tribunal\s+intermedio|radicaci[oó]n\s+de\s+los\s+autos\s+en\s+el\s+tribunal\s+casatorio")),
    ("FALTA_GRAVAMEN", _c(r"afectar\s+en\s+forma\s+personal|no\s+se\s+advierte\s+el\s+gravamen|resultan\s+meramente\s+conjeturales")),
    ("FALTA_FUNDAMENTACION_AUTONOMA", _c(
        r"no\s+(?:refut[aó]|rebat[ei]|controvierte)n?\s+(?:todos|los\s+(?:motivos|argumentos|fundamentos)|el\s+fundamento)|omitido\s+refutar|"
        r"debe\s+rebatir\s+todos\s+y\s+cada\s+uno|exigencia\s+de\s+precisar\s+y\s+demostrar|omisi[oó]n\s+argumentativa|requisitos\s+m[ií]nimos\s+de\s+desarrollo\s+argumentativo|no\s+ha\s+sido\s+adecuadamente\s+rebatid|carece\s+de\s+(?:la\s+debida\s+)?fundamentaci[oó]n\s+suficiente|"
        r"no\s+satisfacen?\s+(?:el|los)\s+(?:requisitos?|recaudos?)\s+(?:legal\s+previsto|de\s+fundamentaci[oó]n)|cr[ií]tica\s+(?:prolija|concreta\s+y\s+razonada)")),
    ("CASO_NO_JUSTICIABLE", _c(r"no\s+constituye\s+una\s+cuesti[oó]n\s+justiciable|declaraci[oó]n\s+general\s+y\s+directa\s+de\s+inconstitucionalidad|"
        r"no\s+demuestra\s+que[^.]{0,80}habilitad\w+\s+para\s+(?:promover|demandar)")),
    ("SIN_CUESTION_FEDERAL", _c(
        r"no\s+hay\s+materia\s+federal|autoridad\s+ejercida\s+en\s+nombre\s+de\s+la\s+naci[oó]n|resoluci[oó]n\s+contraria\s+al\s+derecho\s+federal\s+invocado|(?:no\s+guardan|carecen\s+de)\s+relaci[oó]n\s+directa|no\s+se\s+advierte\s+un\s+caso\s+de\s+arbitrariedad|"
        r"n[ií]tida,\s+inequ[ií]voca\s+y\s+concluyente|fundamentos\s+de\s+hecho\s+y\s+de\s+derecho\s+no\s+federal|"
        r"cuesti[oó]n\s+de\s+[ií]ndole\s+procesal|sin\s+que\s+se\s+observen\s+razones\s+que\s+tornen\s+arbitraria|"
        r"cuestiones\s+de\s+(?:hecho|derecho)[^.]{0,80}(?:com[uú]n|procesal|no\s+federal|local)|equivocaci[oó]n\s+(?:del\s+pronunciamiento\s+)?[^.]{0,30}tan\s+grosera|"
        r"hecho\s+y\s+prueba\s+y\s+de\s+derecho\s+procesal|aspectos\s+de\s+hecho\s+y\s+derecho\s+com[uú]n|cuestiones\s+de\s+naturaleza\s+procesal\s+extra[ñn]as|conducen\s+al\s+examen\s+de\s+los\s+hechos|no\s+tiene\s+el\s+car[aá]cter\s+que\s+le\s+atribuy[oó]\s+el\s+a\s+quo|derecho\s+p[uú]blico\s+local|interpretaci[oó]n\s+de\s+normas\s+locales|sin\s+incurrir\s+en\s+arbitrariedad|resuelta\s+sin\s+arbitrariedad|vicios\s+de\s+fundamento\s+que\s+susciten\s+cuesti[oó]n\s+federal")),
    ("REMITE_PRECEDENTE", _c(
        r"(?:sustancial(?:mente)?\s+an[aá]log\w+|a\s+cuyos?\s+(?:fundamentos|conclusiones)[^.]{0,60}(?:cabe|corresponde)\s+remitir|"
        r"ya\s+(?:fueron\s+resueltas|han\s+sido\s+examinadas)\b[^.]{0,60}(?:tribunal|corte)|consolidado\s+una\s+jurisprudencia)")),
)
_PAGO = dict(_RESIDUAL_CONSIDERANDO)["PAGO_SIN_RESERVA"]
_RE_ORDINARIO = _c(r"recursos?\s+ordinarios?(?:\s+(?:de\s+apelaci[oó]n|interpuesto|deducido|planteado))?")
_RE_ORDINARIO_DENEGADO = _c(r"recurso\s+ordinario\s+de\s+apelaci[oó]n\b[^.]{0,120}\bdenega\w+[^.]{0,80}(?:queja|presentaci[oó]n)")
_RE_ABREVIATURA = _c(r"\b(arts?|incs?|fs|conf|confr|vta|ap)\.")


_REMISIONES = ("INADMISIBLE_REMITE_DICTAMEN", "REMITE_PRECEDENTE")


def _causas_del_residual(co, pe, con_remisiones=True):
    """Causa de un rechazo que la cascada anterior no reconoció. "" si tampoco se la encuentra acá."""
    co, pe = _RE_ABREVIATURA.sub(r"\1", co), _RE_ABREVIATURA.sub(r"\1", pe)   # el punto de "art." no cierra la oración
    ordinario = _RE_ORDINARIO.search(pe) or _RE_ORDINARIO_DENEGADO.search(co) or (
        not re.search(r"recurso\s+extraordinario|remedio\s+federal", co, re.I) and _RE_ORDINARIO.search(co))
    if ordinario:
        return "RECURSO_ORDINARIO_SIN_REQUISITOS"
    if re.search(r"mal\s+concedido\b[^.;]{0,20}\s+el\s+recurso\s+de\s+apelaci[oó]n", pe, re.I):   # el de la ley de extradición
        return "RECURSO_ORDINARIO_SIN_REQUISITOS"
    if re.search(r"ti[eé]nese\s+por\s+desistid", pe, re.I):
        return "PAGO_SIN_RESERVA" if _PAGO.search(co) else "DESISTIMIENTO"
    if re.search(r"perenci[oó]n\s+de\s+la\s+instancia", pe, re.I):
        return "CADUCIDAD_INSTANCIA"
    if re.search(r"280\s+del\s+c[oó]digo\s+(?:procesal|citado)|280\s+del\s+texto\s+legal", co + " " + pe, re.I):
        return "ART_280"
    for causa, patron in _RESIDUAL_CONSIDERANDO:
        if patron.search(co) and (con_remisiones or causa not in _REMISIONES):
            return causa
    if re.search(r"inoficioso\s+un\s+pronunciamiento|se\s+ha\s+tornado\s+(?:inoficioso|abstract)|perdido\s+actualidad\s+el\s+agravio|circunstancias\s+existentes\s+al\s+momento\s+de\s+(?:la\s+decisi[oó]n|decidir)", co, re.I):
        return "CUESTION_ABSTRACTA"
    return ""


def causa_inadmisibilidad(admisibilidad, disposicion, considerando_text,
                          por_ello_text, dictamen_presente="", outcome=""):
    """Causa de inadmisibilidad. Gate = admisibilidad=="inadmite". "" si no es inadmite.

    disposicion: para el guard de mootness (B133: abstracta solo si NO hay verbo de mérito).
    outcome: señal primaria validada de mootness (=="abstracto"); RE_MOOT es respaldo.
    """
    if admisibilidad != "inadmite":
        return ""
    co = _solo_la_corte(_prep(considerando_text))
    pe = _prep(por_ello_text)
    txt = co + " || " + pe

    # 1. holdings del DISPOSITIVO (por_ello), explícitos
    if RE_CADUCIDAD_DISP.search(pe) and not RE_CADUCIDAD_GUARD.search(txt):
        return "CADUCIDAD_INSTANCIA"
    if RE_DESISTIMIENTO.search(pe):
        return "DESISTIMIENTO"
    # mootness (admisibilidad): guard disposicion∉fondo separa puros de mixtos.
    # Señal primaria = outcome=="abstracto" (validada por el parser). El respaldo RE_MOOT
    # se ancla al DISPOSITIVO (pe), NO al considerando: un "inoficioso/abstracto" incidental
    # del considerando es antecedente, no holding (testigos 329_p4446/344_p2011/345_p423).
    # v0.9: "se desestima la queja y, en consecuencia, es inoficioso pronunciarse sobre los amigos del tribunal"
    # rechaza por otra causa (338_p1291)
    if (disposicion not in _DISP_FONDO and (outcome == "abstracto" or RE_MOOT.search(pe))
            and not _RE_RECHAZA_ANTES.search(pe)):
        return "CUESTION_ABSTRACTA"

    # v0.6: el recurso ordinario desierto cita el art. 280, párrafo segundo (memorial), que no es el
    # certiorari del recurso extraordinario
    if re.search(r"\bdesiert\w+", pe, re.I):
        return "RECURSO_ORDINARIO_DESIERTO"

    # 2. fórmulas del CONSIDERANDO (280/ac4)
    sin_restantes = _RE_280_RESTANTES.sub(" ", co)
    if RE_280_CONSIDERANDO.search(sin_restantes) or RE_280_LIBRE.search(sin_restantes):
        return "ART_280"
    if sin_restantes != co:      # el 280 cubre solo los agravios que quedaban: manda el motivo de los otros
        otra = causa_inadmisibilidad(admisibilidad, disposicion, sin_restantes, por_ello_text, dictamen_presente, outcome)
        return otra if otra != "INADMISIBLE_SIN_CAUSAL_EXPLICITA" else "ART_280"
    acordada = _acordada_4(co)
    if acordada:
        return acordada

    # 3. cola validada H092 (inferencia sobre el fundamento) + guards antecedente
    if RE_CAUSA_SENTENCIA_DEFINITIVA.search(txt):
        return "FALTA_SENTENCIA_DEFINITIVA"
    if RE_CAUSA_FUNDAMENTACION.search(txt):
        return "FALTA_FUNDAMENTACION_AUTONOMA"
    if RE_CAUSA_DEPOSITO.search(txt) and not RE_CAUSA_DEPOSITO_EXCL.search(co):
        return "DEPOSITO_PREVIO"
    if (RE_CAUSA_FUERA_TERMINO.search(txt)
            and not RE_CAUSA_FUERA_TERMINO_EXCL.search(txt)
            and not RE_CAUSA_FUERA_TERMINO_EXCL_DISP.search(pe)):
        return "FUERA_DE_TERMINO"
    if (RE_CAUSA_NO_RECURRIBLE.search(co)
            and not RE_CAUSA_NO_RECURRIBLE_EXCL.search(pe)):
        return "RESOLUCION_NO_RECURRIBLE"

    # 4. residual
    if (RE_CAUSA_REMITE_DICTAMEN.search(co)
            and str(dictamen_presente).strip().lower() in ("true", "1", "presente")):
        return "INADMISIBLE_REMITE_DICTAMEN"
    # recall-gap H151 (bucket 1): remite-dictamen anclado al DISPOSITIVO (el detector
    # base sólo mira `co`) + verbo desestima/inadmisible, guard ∉ fondo. GATEADO en
    # dictamen_presente igual que la rama base — NO se workaroundea el parser. Los casos
    # con remisión real pero wc_dictamen=0 (334_p417/345_p608, gap de SEGMENTACIÓN del
    # parser clusterizado en tomos recientes, Bxxx) se recuperan SOLOS al arreglar la fuente.
    if (str(dictamen_presente).strip().lower() in ("true", "1", "presente")
            and disposicion not in _DISP_FONDO
            and RE_REMITE_DICT_DISP.search(pe)
            and RE_REMITE_DICT_DISP_VERBO.search(pe)):
        return "INADMISIBLE_REMITE_DICTAMEN"
    # interposición incorrecta §1.2.2 (M27) — al FINAL de la cola (post remite-dictamen,
    # v0.5): solo drena SIN_CAUSAL, nunca preempta una causal etiquetada.
    if RE_INTERP_INCORRECTA.search(txt):
        return "INTERPOSICION_INCORRECTA"
    residual = _causas_del_residual(co, pe)
    if residual:
        return residual
    return "INADMISIBLE_SIN_CAUSAL_EXPLICITA"


# ── La causa en el dictamen (v0.7, H250) ──────────────────────────────────────
_RE_PUNTO = re.compile(r"\b(arts?|incs?|fs|conf|confr|cfr|vta|ap|cons|Nros?|V\. ?E|S\. ?C|L|E|n)\.", re.I)
_RE_CIERRE = _c(r"(?:Buenos\s+Aires|Bs\.\s*As\.),?\s+(?:de\s+)?\d{0,2}\s*(?:de\s+)?\w*\s+de\s+\d{4}\.?[^.]*\.?[^.]*\.?\s*$")
# los dictámenes van en capítulos: I los antecedentes, II los agravios, III en adelante la opinión
_RE_CAPITULO_II = _c(r"[–-]\s?II\s?[–-]")
_RE_CAPITULO_III = _c(r"[–-]\s?III\s?(?:[–-]|(?=[A-ZÉ]))")
_RE_OPINA = _c(
    r"\b(?:a\s+mi\s+(?:modo\s+de\s+ver|juicio|entender|ver)|en\s+mi\s+(?:opini[oó]n|criterio|concepto|parecer)|adelanto\s+(?:que|desde)|"
    r"cabe\s+(?:recordar|se[ñn]alar|precisar|advertir|destacar|aclarar)|corresponde\s+(?:recordar|se[ñn]alar|precisar)|tiene\s+dicho|es\s+doctrina|"
    r"estimo|considero|opino|entiendo|pienso|advierto|ante\s+todo|en\s+primer\s+(?:lugar|t[eé]rmino)|creo\s+conveniente)\b")
_RE_CONFIRMAR = _c(r"confirmar?(?:se)?\s+(?:la|el)\s+(?:sentencia|pronunciamiento|fallo|decisi)")
_RE_RECHAZAR = _c(r"desestim|rechaz|inadmis|improced|mal\s+conced|bien\s+deneg")
_ABRE_EL_RECURSO = "ABRE_EL_RECURSO"   # interno: el dictamen admite el recurso y contesta la cuestión

# Orden: lo que corta el examen, después si el dictamen abre el recurso, después los requisitos y al
# final la falta de cuestión federal, que casi todos mencionan aunque el motivo sea otro.
_CAUSAS_DICTAMEN = (
    ("PAGO_SIN_RESERVA", _c(r"desistimiento\s+t[aá]cito|t[aá]citamente,?\s+implic[oó]\s+haber\s+desistido")),
    ("SUPERIOR_TRIBUNAL_DE_LA_CAUSA", _c(r"no\s+se\s+dirige\s+contra\s+una\s+sentencia\s+dictada\s+por\s+el\s+tribunal\s+superior")),
    ("QUEJA_IMPROCEDENTE", _c(r"requiere\s+una\s+denegatoria\s+expresa")),
    ("INTERPOSICION_INCORRECTA", _c(r"debe\s+interponerse\s+ante\s+el\s+tribunal\s+que\s+dict[oó][^.]{0,120}sin\s+que")),
    ("CUESTION_ABSTRACTA", _c(
        r"(?:cuesti[oó]n|agravio)[^.]{0,120}carece\s+de\s+actualidad|resulta\s+meramente\s+te[oó]rica|torna\s+inoficiosa\s+una\s+decisi[oó]n|"
        r"devenido\s+inoficioso|vuelve\s+insustancial\s+la\s+cuesti[oó]n|no\s+se\s+reduzca\s+a\s+una\s+cuesti[oó]n\s+abstracta")),
    ("FUERA_DE_TERMINO", _c(
        r"art[^ ]*\s+257[^.]{0,160}no\s+se\s+(?:suspende|interrumpe)\s+ni\s+(?:se\s+)?(?:suspende|interrumpe)|interpuesto\s+extempor[aá]neamente")),
    (_ABRE_EL_RECURSO, _c(
        r"(?:recurso|remedio|apelaci[oó]n)[^.]{0,60}(?<!no )\bes\s+(?:formalmente\s+)?(?:admisible|procedente)(?:\s+(?:en\s+cuanto|pues|dado|toda|ya)|,)|"
        r"recurso\s+extraordinario\s+(?:fue|ha\s+sido)\s+(?:correctamente|bien)\s+concedido|en\s+el\s+caso\s+existe\s+cuesti[oó]n\s+federal\s+suficiente|"
        r"cabe\s+hacer\s+una\s+excepci[oó]n\s+a\s+este\s+principio[^.]{0,120}denegatoria\s+del\s+fuero|ha\s+hecho\s+excepci[oó]n\s+a\s+tal\s+criterio")),
    ("FALTA_SENTENCIA_DEFINITIVA", _c(
        r"no\s+(?:se\s+dirige\s+contra|constituy\w+|rev[ei]st\w+|configur\w+|es|tiene|son|puede\s+considerarse|re[uú]nen?|logr\w+\s+acreditar|consigue\s+acreditar)\b[^.]{0,90}\bdefinitiv[oa]s?\b|"
        r"(?:ausencia|requisito)\s+de\s+(?:la\s+)?sentencia\s+definitiva|falta\s+(?:del\s+car[aá]cter\s+de|de)\s+.{0,3}definitiv|"
        r"no\s+(?:se\s+da|est[aá]|existe|se\s+verifica)[^.]{0,60}(?:sentencia|decisi[oó]n)\s+definitiva|"
        r"resoluciones\s+en\s+materia\s+de\s+competencia\s+no\s+habilitan|medidas\s+precautorias[^.]{0,120}no\s+constituyen|"
        r"equiparar\s+la\s+interlocutoria\s+atacada|continuar\s+sometido\s+al?\s+proceso[^.]{0,40}no\s+(?:re[uú]nen|constituyen)")),
    ("CUESTION_FEDERAL_NO_INTRODUCIDA", _c(r"fundadas\s+por\s+primera\s+vez|agravio\s+extempor[aá]neo|introducci[oó]n\s+tard[ií]a\s+de\s+nuevos\s+agravios")),
    ("CASO_NO_JUSTICIABLE", _c(r"no\s+se\s+encuentra\s+legitimad")),
    ("FALTA_GRAVAMEN", _c(
        r"no\s+le\s+causa\s+gravamen|ausencia\s+de\s+gravamen|no\s+logran\s+demostrar\s+el\s+perjuicio\s+concreto|no\s+se\s+demuestra\s+cu[aá]l\s+ser[ií]a\s+el\s+perjuicio")),
    ("FALTA_FUNDAMENTACION_AUTONOMA", _c(
        r"(?:no\s+(?:cumple|cuentan?|intent[oó]\s+cumplir|satisface|ha\s+sido\s+satisfecho)|carecen?)\b[^.]{0,60}(?:fundamentaci[oó]n|fundamento)[^.]{0,60}(?:aut[oó]noma|art[^ ]*\s+15|suficiente)|"
        r"requisito\s+no\s+ha\s+sido\s+satisfecho|por\s+no\s+satisfacer\s+la\s+exigencia\s+de\s+fundamentaci[oó]n|carece\s+de\s+la\s+debida\s+fundamentaci[oó]n|"
        r"no\s+se\s+hace\s+cargo\s+de\s+todos|no\s+han\s+sido\s+impugnados|no\s+rebate\s+en\s+forma\s+suficiente|suple\s+la\s+cr[ií]tica\s+concreta|"
        r"debida\s+fundamentaci[oó]n\s+del\s+remedio\s+federal|carece\s+en\s+todos|ninguna\s+idea\s+que\s+siquiera\s+intente\s+refutar|"
        r"dista\s+de\s+contener\s+una\s+cr[ií]tica|no\s+(?:formula|contiene)[^.]{0,50}cr[ií]tica\s+concreta")),
    ("SIN_CUESTION_FEDERAL", _c(
        r"arbitrari|(?:cuestiones|aspectos|temas)\s+(?:de\s+hecho|f[aá]ctic|ajenos\s+a\s+la\s+instancia)|relaci[oó]n\s+directa|cuesti[oó]n\s+federal|"
        r"derecho\s+(?:p[uú]blico\s+)?local|insustancial|debido\s+proceso")),
)

# la falta de fundamentación de un agravio suelto, o la de la sentencia, no es el motivo del rechazo
_RE_FUNDAMENTACION_PARCIAL = _c(
    r"\b(?:este|ese|dicho|tal|otro)\s+(?:agravio|aspecto|planteo)|en\s+(?:este|ese)\s+(?:aspecto|punto)|agravio\s+(?:referente|relacionado|vinculado|relativo)|"
    r"en\s+cuanto\s+(?:cuestiona|controvierte)|(?:pronunciamiento|resoluci[oó]n|sentencia|fallo)\s+(?:recurrid[oa]\s+|apelad[oa]\s+)?care[cz]")


# "si bien no constituye sentencia definitiva, es equiparable": el requisito está cumplido
_RE_DEFINITIVA_EQUIPARADA = _c(r"\bsi\s+bien\b.*\b(?:(?:es|son)\s+equiparab|hace\w*\s+excepci[oó]n)")
_SALVEDAD = {"FALTA_FUNDAMENTACION_AUTONOMA": _RE_FUNDAMENTACION_PARCIAL, "FALTA_SENTENCIA_DEFINITIVA": _RE_DEFINITIVA_EQUIPARADA}


def _reconoce(causa, patron, texto):
    """Primera coincidencia cuya oración no lleve la salvedad que le quita valor."""
    if causa not in _SALVEDAD:
        return patron.search(texto)
    for m in patron.finditer(texto):
        ini, fin = texto.rfind(".", 0, m.start()) + 1, texto.find(".", m.end())
        if not _SALVEDAD[causa].search(texto[ini:fin if fin > 0 else len(texto)]):
            return m
    return None


def _opinion(dictamen):
    """Tramo donde el Procurador opina. Antes cuenta el caso, y ahí el motivo puede ser el del tribunal apelado."""
    ii, iii = _RE_CAPITULO_II.search(dictamen), _RE_CAPITULO_III.search(dictamen)
    # el II ya es la opinión si empieza opinando, o si el III es solo el cierre
    if ii and (_RE_OPINA.search(dictamen[ii.end():ii.end() + 90]) or (iii and len(dictamen) - iii.end() <= 500)):
        return dictamen[ii.end():]
    if iii and len(dictamen) - iii.end() > 500:
        return dictamen[iii.end():]
    ini = ii.end() if ii and len(dictamen) - ii.end() > 300 else int(len(dictamen) * .3)
    m = _RE_OPINA.search(dictamen, ini)
    return dictamen[m.start() if m else ini:]


def _opinion_limpia(dictamen_text):
    t = _RE_PUNTO.sub(lambda m: m.group(1).replace(".", ""), _opinion(_prep(dictamen_text)))
    return _RE_CIERRE.sub("", t)


def causa_del_dictamen(dictamen_text):
    """Motivo por el que el dictamen aconseja rechazar. "" si abre el recurso o no se lo reconoce."""
    t = _opinion_limpia(dictamen_text)
    if _RE_CONFIRMAR.search(t[-260:]) and not _RE_RECHAZAR.search(t[-320:]):
        return ""
    for causa, patron in _CAUSAS_DICTAMEN:
        if _reconoce(causa, patron, t):
            return "" if causa == _ABRE_EL_RECURSO else causa
    return ""


def causa_y_fuente(admisibilidad, disposicion, considerando_text, por_ello_text,
                   dictamen_presente="", outcome="", dictamen_text=""):
    """(causa, fuente). Fuente: "fallo" si la da la Corte, "dictamen" si la Corte remite a él."""
    causa = causa_inadmisibilidad(admisibilidad, disposicion, considerando_text,
                                  por_ello_text, dictamen_presente, outcome)
    if causa != "INADMISIBLE_REMITE_DICTAMEN":
        return causa, "fallo" if causa else ""
    propia = _causas_del_residual(_prep(considerando_text), _prep(por_ello_text), con_remisiones=False)
    if propia:
        return propia, "fallo"
    return causa_del_dictamen(dictamen_text) or causa, "dictamen"


# ── El otro "se desestima": la Corte contesta y el recurrente pierde (v0.8, H250) ──
# Con el mismo verbo la Corte hace dos cosas. Rechaza el recurso porque no reúne los requisitos, y no
# contesta nada, o lo rechaza porque el recurrente no tiene razón, y la sentencia apelada queda en pie.
# El verbo no los distingue. Los distingue la razón, que está en el fallo o en el dictamen.
_RE_DESESTIMA_RECURSO = _c(
    r"(?:desest\w+|rechaz\w+|improcedentes?)\b[^.;]{0,60}(?:\bquejas?\b|recursos?\s+extraordinarios?|recursos?\s+de\s+hecho|presentaci[oó]n\s+directa|"
    r"resuelve:?\s+rechazar)|resuelve:?\s+rechazar\s+el\s+recurso")
_RE_PALABRA_DE_RECHAZO = _c(
    r"\binadmisib|mal\s+concedid|bien\s+denegad|\bdesiert|inoficios|\babstract|desistid|caducidad|"
    r"recurso\s+(?:ordinario|de\s+(?:reposici[oó]n|revocatoria|aclaratoria))")
_RE_RECURSO_INADMISIBLE = _c(r"(?:recurso|queja|remedio|apelaci[oó]n)[^.]{0,120}(?:es|resulta|deviene)\s+(?:formalmente\s+)?(?:inadmisible|improcedente)|insustancial")
_RE_REMITE_AL_DICTAMEN = _c(
    r"(?:dictam|procurador)[^.]{0,260}(?:comparte|hace\s+suy|hacen\s+suy|remit|adecuad)|(?:comparte|hace\s+suy|hacen\s+suy|remit|adecuad)[^.]{0,260}(?:dictam|procurador)")
_RE_ADMITE_Y_TRATA = _c(
    r"(?:recurso|remedio|apelaci[oó]n)[^.;]{0,60}(?<!no )\b(?:es|resulta)\s+formalmente\s+(?:admisible|procedente)")
# la Corte contesta sin decir que el recurso es admisible
_RE_CORTE_CONTESTA = _c(
    r"lo\s+expuesto\s+lleva\s+a\s+concluir\s+que|no\s+advierte\s+la\s+presencia\s+de\s+norma\s+alguna")
_RE_280_PARCIAL = _c(r"\bagravios\b[^.;]{0,120}(?:inadmisibles|h[aá]biles)\b[^;]{0,90}\(art[^)]{0,10}280")
_RE_POR_PRECEDENTE = _c(r"sustancialmente\s+an[aá]log\w+\s+a\s+(?:la|las|lo|los)\s+(?:resuelt|decidid|examinad|tratad)[^;]{0,400}\bremitir")
_RE_FUERO_NEGADO = _c(r"excepci[oó]n[^.]{0,140}(?:denegatoria|denegaci[oó]n)\s+del\s+fuero\s+federal")
_RE_DICTAMEN_CONTESTA = _c(
    r"asist(?:e|i[oó])\s+raz[oó]n\s+a|regla\s+de\s+interpretaci[oó]n\s+de\s+las\s+leyes|"
    r"confirmar?(?:se)?\s+(?:la|el)\s+(?:sentencia|pronunciamiento|fallo|decisi)")


def _dictamen_contesta(dictamen_text):
    """"fondo" o "competencia" si el dictamen aconseja rechazar porque el recurrente no tiene razón."""
    if causa_del_dictamen(dictamen_text):
        return ""                               # da un motivo de rechazo
    t = _opinion_limpia(dictamen_text)
    if _RE_FUERO_NEGADO.search(t):
        return "competencia"
    abre = dict(_CAUSAS_DICTAMEN)[_ABRE_EL_RECURSO].search(t)
    return "fondo" if abre or _RE_DICTAMEN_CONTESTA.search(t) else ""


def rechazo_que_contesta(considerando_text, por_ello_text, dictamen_text=""):
    """"fondo", "competencia" o "". Si la Corte escribe que el recurso es inadmisible, vale su palabra."""
    co, pe = _prep(considerando_text), _prep(por_ello_text)
    if not _RE_DESESTIMA_RECURSO.search(pe) or _RE_PALABRA_DE_RECHAZO.search(pe) or _RE_RECURSO_INADMISIBLE.search(co):
        return ""
    if _RE_REMITE_AL_DICTAMEN.search(co) and len(co) < 1500:
        return _dictamen_contesta(dictamen_text)
    if _RE_ADMITE_Y_TRATA.search(co) or _RE_CORTE_CONTESTA.search(co):
        return "fondo"
    # v0.9: el art. 280 cubre solo algunos agravios y los otros reciben respuesta por un precedente (337_p637)
    if _RE_280_PARCIAL.search(co) and _RE_POR_PRECEDENTE.search(co):
        return "fondo"
    return ""
