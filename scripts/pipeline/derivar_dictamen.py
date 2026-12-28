#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""derivar_dictamen.py — cómo usa la Corte el dictamen de la Procuración (M81, D11 opción a; H250)

Lee csjn_casos.csv, csjn_casos_textos.csv y csjn_casos_recursos.csv. Escribe csjn_casos_dictamen.csv, una fila por
entrada, con tres columnas que no se mezclan:

  dictamen_dispositivo   qué dice la parte resolutiva (idea del operador):
      conformidad   "de conformidad con lo dictaminado", "concordemente con…", "por los fundamentos del dictamen"
      oido          "oído el señor Procurador", "habiendo dictaminado", "se tiene presente lo dictaminado"
      inoficioso    "resultando inoficioso que dictamine"
      vacío         no lo nombra
  uso_dictamen           cómo resuelve la mayoría:
      remite              adopta los fundamentos del dictamen y casi no agrega otros
      remite_parcial      los adopta en algún punto: excluye partes, señala apartados o da además razones propias
      remite_dispositivo  no tiene fundamentos propios y resuelve de conformidad ("Autos y Vistos: De conformidad…")
      conformidad         resuelve de conformidad y da razones propias
      oido                solo dice que intervino
      inoficioso          dice que es inoficioso el dictamen
      menciona            solo remite al relato de los hechos, o discrepa, o habla del dictamen de otro fallo
      vacío               nada de lo anterior
  resultado_vs_dictamen  coincide | se_aparta | vacío: lo que pide el dictamen (favorable o no al recurrente) contra
      lo que resuelve la Corte. Vacío cuando el dictamen no está impreso, pide las dos cosas o la decisión no es
      comparable. Compara el RESULTADO y no las razones.

Sale solo del texto de la mayoría. Una disidencia que remite al dictamen no cuenta.
El cargo no importa: "procurador" cubre general, fiscal, adjunto, subrogante, sustituto e interino, en los dos géneros.

Uso: python scripts/pipeline/derivar_dictamen.py [--casos CSV] [--textos CSV] [--recursos CSV] [--output CSV]
"""
__version__ = "1.3"  # H276: los casos se reparten entre los núcleos (repartir() de comunes.py); --procesos 1 los lee uno detrás del otro, como antes. Misma salida. // 1.2 H273 (mejora 9 de la auditoría del 27/12): limpiar() une las palabras cortadas con unir_cortes() de comunes.py, que exige el espacio después del guion; ya no pega "decreto-ley", "14-bis" ni "co-demandada". csjn_casos_dictamen.csv no cambia; cambian dos frases de csjn_casos_inconstitucionalidad.csv, que usa limpiar(). // 1.1 H273 (mejora 6 de la auditoría del 27/12): usar() limpia el considerando una sola vez y se lo pasa ya limpio a leer_considerandos, oraciones y palabras_propias, que antes lo limpiaban cada una (hasta tres veces por fallo). Misma salida. // 1.0 H250 (M81, D11)
import argparse, csv, re, sys
from collections import Counter
from pathlib import Path

from comunes import repartir, unir_cortes
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

PARSER = Path(__file__).resolve().parents[2] / "output" / "parser"
COLUMNAS = ["caso_id_canonico", "dictamen_dispositivo", "uso_dictamen", "resultado_vs_dictamen"]
LARGO_ENCABEZADO = 900     # caracteres de la parte resolutiva donde se busca la fórmula
SIN_FUNDAMENTOS = 12       # con menos palabras propias que estas, el considerando está vacío
REMISION_BREVE = 150       # con más palabras que estas hay razones propias (calibrado con remision_sj: 98 % de las
                           # remisiones totales de sjconsulta tienen menos)
CERCA = 230                # distancia máxima, en caracteres, entre "dictamen" y el verbo de remisión

# ── Limpieza ─────────────────────────────────────────────────────────────────
RE_BANNER = re.compile(
    r"\b\d{3}\s+\d{1,4}\s+(?:FALLOS DE LA CORTE SUPREMA|DE JUSTICIA DE LA NACI[OÓ]N)"
    r"|FALLOS DE LA CORTE SUPREMA\s+\d{3}\s+\d{1,4}|\d{1,4}\s+DE JUSTICIA DE LA NACI[OÓ]N\s+\d{3}")


def limpiar(s):
    """Une las palabras cortadas por guion (unir_cortes) o por el OCR y saca los encabezados de página."""
    s = unir_cortes(s)
    s = re.sub(r"\s+", " ", RE_BANNER.sub(" ", s))
    for a, b in (("dic", "t[aá]m"), ("dicta", "m[ie]n"), ("pro", "cura"), ("procu", "ra"), ("procura", "d")):
        s = re.sub(rf"(?i)\b({a}) ({b})", r"\1\2", s)
    return s.strip()


# ── Parte resolutiva ─────────────────────────────────────────────────────────
MPF = r"(?:dict[aá]m\w*|dictamin\w*|procurador\w*|procuraci[oó]n general|ministerio p[uú]blico)"
RE_CONFORMIDAD = re.compile(
    r"(?i)(?:conformidad|conforme|concord\w*|de acuerdo|en consonancia|coincid\w*"
    r"|sentido (?:concordante|coincidente|an[aá]logo)|(?:por los?|y) (?:mismos |dem[aá]s )?fundamentos?[^.]{0,30}|por ello,? y,? lo dictaminado|remit\w*"
    r"|que (?:este tribunal|esta corte) comparte|alcance (?:indicado|que (?:surge|resulta)|señalado)[^.]{0,20})"
    rf"[^.;]{{0,90}}?{MPF}"
    rf"|{MPF}[^.;]{{0,70}}(?:concordante|en igual sentido|comparte|cabe remitir|corresponde remitir)")
RE_OIDO = re.compile(
    r"(?i)\bo[ií]d[oa]s?\b|habi[eé]ndo\w*[^.;]{0,50}(?:dictaminado|expedido|intervenci|vista|o[ií]do)"
    rf"|(?:intervenci[oó]n|vista)[^.;]{{0,50}}{MPF}|dictaminad[oa][^.;]{{0,30}}{MPF}|tiene presente lo dictaminado")
RE_INOFICIOSO = re.compile(
    r"(?i)(?:inoficioso|innecesari\w*|no resulta necesari\w*)[^.;]{0,60}(?:dictamin|dict[aá]m|vista)")


def leer_dispositivo(por_ello):
    cabeza = limpiar(por_ello)[:LARGO_ENCABEZADO]
    for valor, patron in (("inoficioso", RE_INOFICIOSO), ("conformidad", RE_CONFORMIDAD), ("oido", RE_OIDO)):
        if patron.search(cabeza):
            return valor
    return ""


# ── Considerandos ────────────────────────────────────────────────────────────
RE_ABREVIATURA = re.compile(
    r"\b(fs|arts?|incs?|vta|p[aá]gs?|cit|cap|ap|Dres|Dra?|Sra?|nº|n|cfr|confr?|Fallos|ptos?|punto|[A-Z])\.", re.I)
RE_FIN_ORACION = re.compile(r"(?<=[\wº°”\"\)·%-])\.\s+(?=[A-ZQ\d“\"])")
RE_NOTA_SUMARIO = re.compile(r"^\W*Del dictamen de la Procurac")
RE_DICTAMEN = re.compile(r"(?i)dict[aá]men(?:es)?\b|dictaminad[oa]|procurador(?:a)?\b")
RE_REMITE = re.compile(
    r"(?i)\bremit(?:e|en|ir|irse|irnos|imos|irlas?)\b|\bremisi[oó]n\b|reproducid|brevedad|hac(?:e|en) suy"
    r"|\bcompart(?:e|en|id[ao]s?|ir|imos)\b|reiteraciones")
RE_ADOPTA = re.compile(r"(?i)fundamentos|conclusion|adecuad[oa] (?:respuesta|tratamiento)|compart|hace suy")
RE_RELATO = re.compile(r"(?i)antecedentes|rese[ñn]|relaci[oó]n de (?:los hechos|la causa)|circunstancias|relatad|hechos"
                       r"|agravios[^.]{0,60}(?:relat|expuest|descript)")
RE_SOLO_RELATO = re.compile(r"(?i)comparte (?:el relato|la rese[ñn]a|la relaci[oó]n|la s[ií]ntesis)|adecuada s[ií]ntesis")
RE_OTRO_FALLO = re.compile(r"(?i)(?:causa|autos|precedente|caso|in re)\s+(?:[A-Z]·|“|\"|CSJ|Fallos)|Fallos·?:?\s*\d{3}")
RE_ESTE_FALLO = re.compile(r"(?i)que antecede|precedente dictamen|dictamen precedente|raz(?:[oó]n|ones) de brevedad"
                           r"|honor a la brevedad|brevitatis|reiteraciones|repeticiones")
RE_PARTE = re.compile(r"(?i)con (?:la )?(?:exclusi[oó]n|excepci[oó]n|salvedad)|salvo|excepto"
                      r"|(?:puntos?|ac[aá]pites?|apartados?|cap[ií]tulos?|p[aá]rrafos?)\s+[\"“]?(?:[IVX]+|\d+)\b")
RE_DISCREPA = re.compile(r"(?i)\bno (?:se )?(?:comparte|remite)")
RE_OTRO_TRIBUNAL = re.compile(r"(?i)a quo|c[aá]mara|superior tribunal|tribunal oral|fiscal general")
RE_ESTA_CORTE = re.compile(r"(?i)esta corte|este tribunal|el tribunal (?:comparte|se remite)|cabe|corresponde|procurador")


def oraciones(limpio):
    t = RE_ABREVIATURA.sub(lambda m: m.group(1) + "·", limpio)
    t = re.sub(r"(?i)FALLO DE LA CORTE SUPREMA|Vistos los autos:?|Autos y Vistos", ". ", t)
    return [o for o in RE_FIN_ORACION.split(t) if o.strip() and not RE_NOTA_SUMARIO.match(o)]


def leer_considerandos(limpio, propias):
    """'remite', 'remite_parcial', 'menciona' o ''. Alcanza con una oración que remita al dictamen de este fallo.
    limpio es el considerando ya pasado por limpiar() y propias, sus palabras_propias()."""
    menciona = False
    parcial = propias > REMISION_BREVE
    for o in oraciones(limpio):
        donde = [m.start() for m in RE_DICTAMEN.finditer(o)]
        if not any(abs(m.start() - k) < CERCA for m in RE_REMITE.finditer(o) for k in donde):
            continue
        menciona = True
        if RE_DISCREPA.search(o):
            continue
        if RE_SOLO_RELATO.search(o) or (RE_RELATO.search(o) and not RE_ADOPTA.search(o)):
            continue
        if RE_OTRO_FALLO.search(o) and not RE_ESTE_FALLO.search(o):
            continue
        if RE_OTRO_TRIBUNAL.search(o) and not RE_ESTA_CORTE.search(o):
            continue
        return "remite_parcial" if parcial or RE_PARTE.search(o) else "remite"
    return "menciona" if menciona else ""


def palabras_propias(limpio):
    """Palabras de los considerandos (ya pasados por limpiar) sin el título, la fecha ni las fórmulas de apertura."""
    t = re.split(r"(?i)FALLO DE LA CORTE SUPREMA", limpio)[-1]
    t = re.sub(r"(?i)^\W*Buenos Aires,?[^.]{0,40}\.", "", t)
    t = re.sub(r"(?i)Autos y Vistos\W*|Vistos los autos:?\s*[“\"][^”\"]{0,250}[”\"]\W*|Considerando\W*|Resulta\W*", "", t)
    return len(re.findall(r"\w+", t))


def usar(dispositivo, considerando):
    """Limpia el considerando una sola vez y lo lee con leer_considerandos y palabras_propias."""
    limpio = limpiar(considerando)
    propias = palabras_propias(limpio)
    c = leer_considerandos(limpio, propias)
    if c.startswith("remite"):
        return c
    if dispositivo == "conformidad" and propias < SIN_FUNDAMENTOS:
        return "remite_dispositivo"
    return dispositivo or c


# ── Resultado contra lo que pide el dictamen ─────────────────────────────────
RE_OPINA = re.compile(r"(?i)\b(?:opino|considero|estimo|entiendo|pienso|soy de)\b")
RE_CORRESPONDE = re.compile(r"(?i)\b(?:corresponde|V\.? ?E\.? (?:debe|puede)|cabe|solicito|debe(?:r[ií]a)?|opini[oó]n)\b")
RE_PIDE_NO = re.compile(r"(?i)confirm|rechaz|desestim|improceden|inadmisib|mal concedid|no (?:hacer|ha) lugar"
                        r"|bien denegad|declarar(?:se)? desierto")
RE_PIDE_SI = re.compile(r"(?i)revoc|dej\w+ sin efecto|descalific|anul|nulidad|(?<!im)procedente|hacer(?:se)? lugar"
                        r"|admitir|abrir la queja|casar")
OUTCOME_NO = {"confirma", "desestima", "rechaza", "inadmisible", "inadmisible_280", "inadmisible_acordada_4",
              "improcedente", "mal_concedido", "nulidad_concesion", "desierto"}


def pide(dictamen):
    """'si' (a favor del recurrente), 'no' o '' según el pedido final del dictamen."""
    fin = limpiar(dictamen)[-900:]
    m = list(RE_OPINA.finditer(fin)) or list(RE_CORRESPONDE.finditer(fin))
    pedido = fin[m[-1].start():] if m else fin[-350:]
    si, no = bool(RE_PIDE_SI.search(pedido)), bool(RE_PIDE_NO.search(pedido))
    return "" if si == no else "si" if si else "no"


def resuelve(disposicion, outcome):
    if disposicion in ("revoca", "deja_sin_efecto", "nulidad"):
        return "si"
    if disposicion == "confirma" or (disposicion in ("no_fondo", "no_revision_procesal") and outcome in OUTCOME_NO):
        return "no"
    return ""


def comparar(dictamen, disposicion, outcome):
    p, r = pide(dictamen) if dictamen else "", resuelve(disposicion, outcome)
    return "" if not p or not r else "coincide" if p == r else "se_aparta"


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _filas(trozo):
    """Una fila por caso de `trozo`, una lista de (caso, textos, disposición); los textos y la disposición
    solo hacen falta en los fallos. Cada caso se lee solo, así que los trozos pueden ir a procesos distintos."""
    filas = []
    for c, t, disposicion in trozo:
        fila = dict.fromkeys(COLUMNAS, "")
        fila["caso_id_canonico"] = c["caso_id_canonico"]
        if c["tipo_entrada"] == "fallo":
            d = fila["dictamen_dispositivo"] = leer_dispositivo(t["por_ello_text"])
            fila["uso_dictamen"] = usar(d, t["considerando_text"])
            fila["resultado_vs_dictamen"] = comparar(t["dictamen_text"], disposicion, c["outcome"])
        filas.append(fila)
    return filas


def derivar(casos, textos, recursos, procesos=0):
    """Las filas de csjn_casos_dictamen.csv, en el orden de `casos`. Desde 1.3 (H276) los casos se reparten
    entre `procesos` procesos (0: los núcleos de la máquina; 1: acá mismo, uno detrás del otro)."""
    T = {r["caso_id_canonico"]: r for r in textos}
    R = {r["caso_id_canonico"]: r for r in recursos}
    items = [(c, T[c["caso_id_canonico"]], R[c["caso_id_canonico"]]["disposicion"])
             if c["tipo_entrada"] == "fallo" else (c, None, None) for c in casos]
    return [f for trozo in repartir(_filas, items, procesos) for f in trozo]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--casos", default=PARSER / "csjn_casos.csv")
    ap.add_argument("--textos", default=PARSER / "csjn_casos_textos.csv")
    ap.add_argument("--recursos", default=PARSER / "csjn_casos_recursos.csv")
    ap.add_argument("--output", default=PARSER / "csjn_casos_dictamen.csv")
    ap.add_argument("--procesos", type=int, default=0,
                    help="procesos para repartir los casos; 0: los núcleos de la máquina; 1: uno detrás del otro")
    a = ap.parse_args()
    filas = derivar(leer(a.casos), leer(a.textos), leer(a.recursos), a.procesos)
    with open(a.output, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"[derivar_dictamen v{__version__}] {len(filas)} filas -> {Path(a.output).name}")
    for col in COLUMNAS[1:]:
        print(f"  {col}: {dict(Counter(r[col] for r in filas).most_common())}")


if __name__ == "__main__":
    main()
