#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""derivar_inconstitucionalidad.py — los fallos en que la Corte declara inconstitucional una norma (M87, H258)

Lee csjn_casos.csv, csjn_casos_textos.csv, csjn_casos_recursos.csv, los sumarios impresos en el tomo y las tablas de
lecturas. Escribe csjn_casos_inconstitucionalidad.csv, que desde H260 tiene solo esos fallos, una fila por fallo. El
fallo que está en la lista es un 1 y el que no está es un 0.

  inconstitucionalidad   declara    la Corte declara inconstitucional una norma, para el caso o en general
                         confirma   confirma la sentencia que la había declarado inconstitucional
  inconst_fuente         dónde está dicho: dispositivo, considerandos, dictamen o precedente. Las dos últimas son
                         fallos que remiten a otro texto; ahí la frase sale del sumario del tomo, que transcribe la
                         doctrina del dictamen o del precedente al que la Corte remite ("El art. 39, inc. 1, de la Ley
                         de Riesgos del Trabajo es inconstitucional", 329_p473, que remite a "Aquino")
  inconst_nivel          de quién es la norma: nacional, provincial o municipal
  inconst_norma          qué es la norma: constitucion (provincial), ley (también códigos y decretos-leyes), decreto,
                         resolucion (también disposiciones, acordadas y reglamentos), ordenanza, convenio (colectivo o
                         entre estados) u omision (la norma que falta dictar). Si son varias van separadas por "|".
                         Vacío si el fallo no la identifica
  inconst_frase          la frase de donde sale, para poder controlarla

Cuenta si la Corte decide sobre la constitucionalidad. No entra el fallo que rechaza la apelación por inadmisible o por
falta de fundamentación, aunque quede firme la inconstitucionalidad declarada por el tribunal inferior. Tampoco el que
revoca esa declaración ni el que rechaza el planteo. No cuenta lo que dice la parte, la cámara o una disidencia.

El orden de lectura es parte resolutiva, considerandos, sumario y relato de la causa ("la cámara declaró la
inconstitucionalidad de…", cuando la Corte después confirma). La regla reconoce también la sentencia que se revoca, para
no confundirla con una declaración de la Corte, y no la escribe.

Los fallos que la regla no lee bien están en _meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv, leídos en el
tomo, y los que no dicen en la frase qué norma es, en lecturas_tipo_de_norma.csv. Cada fila guarda qué daba la regla
(`valor_regla`, `norma_regla`); si la regla cambia y ya no da eso, la corrida frena.

Uso: python scripts/pipeline/derivar_inconstitucionalidad.py [--casos CSV] [--textos CSV] [--recursos CSV]
         [--localizados CSV] [--corpus DIR] [--lecturas CSV] [--normas-leidas CSV] [--output CSV]

Con --revisar TOMO no escribe nada: lista los fallos de ese tomo que hay que leer antes de publicarlo, que son los que
la regla marca y los que nombran una inconstitucionalidad en la parte resolutiva o en un sumario sin que la regla los
tome. En un tomo nuevo la regla sola no alcanza.
"""
__version__ = "2.3"  # H312: nombres nuevos de disposicion (hace_lugar_demanda, rechaza_demanda); misma salida. // 2.2 H276: la lectura de cada fallo (sumarios, regla y nivel) se reparte por tomo entre los núcleos (repartir() de comunes.py); las tablas de lecturas se aplican después, en el orden de siempre. --procesos 1 lee los tomos uno detrás del otro, como antes. Misma salida. // 2.1 H273 (mejora 9 de la auditoría del 27/12): la regla de leyes provinciales de hasta cuatro cifras no lee la ley de un decreto-ley ("decreto-ley 1285/58", nacional, 338_p724), que limpiar() ya no pega desde derivar_dictamen 1.2. // 2.0 H260: solo los fallos en que la Corte declara o confirma la inconstitucionalidad, una fila por fallo; salen revoca y rechaza. 1.1: H259: columna inconst_norma. 1.0: H258 (M87)
import argparse, csv, re, sys
from collections import Counter
from pathlib import Path

from extraer_voces import CON_DETALLE, SOLA, buscar_caratula, caratula, FIN, FRANJA
from derivar_dictamen import limpiar
from comunes import repartir

try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
PARSER = RAIZ / "output" / "parser"
COLUMNAS = ["caso_id_canonico", "inconstitucionalidad", "inconst_fuente", "inconst_nivel", "inconst_norma", "inconst_frase"]
DECLARADA = ("declara", "confirma")   # lo que se escribe
ANULAN = ("revoca", "deja_sin_efecto", "nulidad", "modifica")
RELATO = 3500      # caracteres iniciales de los considerandos donde se cuenta lo que decidió la cámara
ANTES = 130        # caracteres previos donde se busca a quién se le atribuye la frase

# ── Vocabulario ──────────────────────────────────────────────────────────────
NORMA = r"(?:art|ley|decreto|resoluci|ordenanza|norma|disposici|r[eé]gimen|prohibici|enmienda)\w*"
INC = (r"(?:inconstitucional\w*|invalidez\s+constitucional|constitucionalmente\s+inv[aá]lid\w*"
       rf"|invalidez\s+(?:absoluta\s+)?de\s*l?(?:os|as|a)?\s+{NORMA})")
# "acción declarativa de inconstitucionalidad" y "recurso de inconstitucionalidad" nombran una vía
RE_VIA = re.compile(r"(?i)acci[oó]n(?:es)?\s+(?:meramente\s+|mere\s+)?(?:declarativas?\s+)?(?:de\s+certeza\s+e\s+|de\s+)inconstitucionalidad"
                    r"|recursos?\s+(?:\w+\s+){0,3}?de\s+inconstitucionalidad|constitucionalidad e inconstitucionalidad")
RE_TITULO = re.compile(r"^(?:[A-ZÁÉÍÓÚÑÜ,()\-]+\s+)+(?=[A-ZÁÉÍÓÚ][a-záéíóú ]|El |La |Es )")
DECLARAR = (r"(?:declarar(?:se|la|lo|las|los)?|decl[aá]r[ae]se|decl[aá]randose|declar[aá]ndose|se\s+declaran?|se\s+declarar[aá]"
            r"|(?:corte|tribunal)\s+declara|decretar(?:se)?|concluir\s+(?:en|que)|decidir\s+que|dispone\s+declarar)")
# "se revoca la sentencia y se declara la inconstitucionalidad" son dos decisiones; "se revoca la sentencia que declaró" es una
Y_DECLARA = r"(?:,|\by)\s+(?:en\s+uso\s+de[^;]{0,130}?,\s*)?(?:en\s+consecuencia,?\s*)?(?:se\s+)?declarar?\b"
SENALES = [(t, re.compile(p, re.I)) for t, p in (
    ("declara", rf"(?:,|\by)\s+(?:en\s+consecuencia,?\s+)?se\s+declara\s+(?:la\s+)?{INC}"),
    ("declara", rf"(?:revo[cq]\w+|dej\w+\s+sin\s+efecto|confirm\w+)(?:(?!en\s+cuanto|\bque\b)[^;]){{0,180}}?{Y_DECLARA}[^;]{{0,60}}?{INC}"),
    ("revoca", rf"(?:revo[cq]\w+|dej\w+\s+sin\s+efecto|descalific\w+)(?:(?!revo[cq])[^;]){{0,260}}?declar(?:\w+|aci[oó]n\s+de)[^;]{{0,110}}?{INC}"),
    ("confirma", rf"confirm\w+[^;]{{0,320}}?(?:declar\w+[^;]{{0,120}}?|\bla\s+){INC}"),
    ("declara", rf"(?:corresponde|cabe)\s+hacer\s+lugar\s+a\s+la\s+(?:demanda|acci[oó]n)[^;]{{0,330}}?declar\w+[^;]{{0,60}}?{INC}"),
    ("declara", rf"{DECLARAR}[^;]{{0,90}}?{INC}"),
    ("declara", rf"\b(?:es|son|resultan?|deviene\w*|torna\w*|patentiza\w*|de manifiesto)\b\s+(?:\S+\s+){{0,4}}?{INC}"),
    ("declara", r"constitucionalmente\s+inv[aá]lid\w*"))]
RE_NIEGA = re.compile(r"\b(?:no|ni|improcedente|descartarse|innecesari\w+|tampoco|sin|si|cuando|salvo|pueda|podr[íi]an?|fuer[ae]n?|sea[n]?)\b(?:\s+\S+){0,5}\s*$", re.I)
RE_NIEGA_DENTRO = re.compile(r"\bno\s+(?:\S+\s+){0,4}?inconst|\bimproceden", re.I)
RE_RECHAZO_DENTRO = re.compile(r"rechaz|desestim|abstract", re.I)
RE_ATRIBUYE = re.compile(
    r"\b(?:sostien\w*|sostuv\w*|sosten\w+|aleg\w+|aduc\w+|solicit\w+|plante\w+|afirm\w+|tach\w+|tild\w+|argument\w+|pretend\w+"
    r"|pretensi\w+|cuestion\w+|invoc\w+|peticion\w+|persigu\w+|persecu\w+|c[aá]mara|a quo|alzada|recurrente|apelante|actora?s?"
    r"|demandad[ao]s?|excepcional|[uú]ltima ratio|gravedad|promov\w+|promuev\w+|entabl\w+|iniciad?\w*|recurso|juez(?:a)?"
    r"|magistrad\w+|tribunal superior|superior tribunal|agravi\w+|se declaren?|a fin de|con el objeto|fin de obtener|tendiente"
    r"|mera|potestad|facultad(?:es)?|atribuci[oó]n|dictamen|precedente|causa|autos|concluye que|explicó|sostuvo)\b", re.I)
RE_CONCLUYE = re.compile(
    r"\b(?:corresponde|corresponder[ií]a|cabe|debe\w*|procede|compete|impone\w*|habr[aá]\w*\s+de|lleva\w*|conduce\w*|ineludible"
    r"|concluy\w+|conclusi[oó]n|consecuencia|ende|ello|tanto|suma|s[ií]ntesis|definitiva|condiciones|expuesto|motivos|razones"
    r"|caso)\W+(?:\S+\s+){0,3}$", re.I)
# En los considerandos la frase tiene que venir como conclusión de la Corte
RE_CONCLUSION = re.compile(
    r"\b(?:corresponde|corresponder[ií]a|cabe|debe\w*|procede|se impone|habr[aá]\w*\s+de|conducen?|llevan?|ineludible|en consecuencia|por ende"
    r"|por ello|por lo tanto|en suma|en s[ií]ntesis|en conclusi[oó]n|en definitiva|en tales condiciones|en esas condiciones|expuesto|motivos"
    r"|razones|esta corte declara|se declara la|lo que as[ií] se declara|de manifiesto)\b", re.I)
RE_EN_EL_RELATO = re.compile(
    r"\b(?:al|para|luego de|tras|despu[eé]s de|posibilidad de|imposib\w+|impid\w+|fines de|innecesari\w+|necesidad de|resolvi[oó]|se le|lo contrario,?)\s*$", re.I)
RE_ABREVIATURA = re.compile(r"\b(arts?|incs?|fs|vta|p[aá]gs?|cit|cap|ap|Dres|Dra?|Sra?|n|nº|cfr|confr?|p[aá]rr|ptos?|ej|[A-Z])\.", re.I)
RE_FIN_ORACION = re.compile(r"(?<=[\w)”\"%º°·–])\.\s+(?=[A-ZÁÉÍÓÚ“\"–\d(])")
RE_RELATO = re.compile(r"\b(?:declar[oó]|declarado|al declarar|decret[oó]|declar[oó] tambi[eé]n)\b[^.;]{0,130}?(?:inconstitucional\w*|invalidez\s+constitucional)", re.I)
RE_QUIEN = re.compile(r"c[aá]mara|sala|tribunal|sentencia|juez|a quo|alzada|pronunciamiento|fallo|instancia|decisi[oó]n", re.I)
RE_RELATO_NO = re.compile(r"objeto|fin de|solicit|pretens|tendiente|requiri|rechaz\w+|se declare|declarara\b|declarase|desestim|revoc[oó]"
                          r"|dej[oó] sin efecto|no haber|sin declar|esta corte|sostien|sostenido|aduce|aleg|afirma|requiri|atribuye|precedente|firmes?\b|consinti|primer pronunciamiento", re.I)
RE_COLA = re.compile(r"\(\s*(Disidencia|Voto)[^()]*(?:\([^()]*\)[^()]*)*\)", re.I)
RE_DEL_DICTAMEN = re.compile(r"[Dd]el dictamen de la Procurac")
RE_DEL_PRECEDENTE = re.compile(r"[Dd]el (?:precedente|voto|fallo)|[Dd]e la disidencia")


def oraciones(texto):
    t = RE_VIA.sub("(vía)", RE_ABREVIATURA.sub(r"\1·", texto))
    return [o.replace("·", ".") for o in RE_FIN_ORACION.split(t)]


def recorte(o, a, b, antes=110, despues=140):
    return o[max(0, a - antes):b + despues].strip()


def leer_senales(texto, donde):
    """[(valor, frase)] de las oraciones en que habla la Corte, en el orden del texto. `donde`: dispositivo,
    considerandos o sumario. En la parte resolutiva habla siempre la Corte; en los considerandos, solo si concluye."""
    out = []
    for o in oraciones(texto):
        if not re.search(INC, o, re.I):
            continue
        for valor, patron in SENALES:
            m = patron.search(o)
            if not m:
                continue
            previo, dentro = o[:m.start()], m.group(0)
            atribuida = donde != "dispositivo" and RE_ATRIBUYE.search(previo[-ANTES:]) and not RE_CONCLUYE.search(previo[-ANTES:])
            if donde == "considerandos":
                atribuida = atribuida or RE_EN_EL_RELATO.search(previo) or not RE_CONCLUSION.search(o[:m.end() + 60])
            niega = RE_NIEGA.search(previo) or RE_NIEGA_DENTRO.search(dentro)
            if not (atribuida or niega or RE_RECHAZO_DENTRO.search(dentro)):
                out.append((valor, recorte(o, m.start(), m.end())))
            break
    return out


def leer_dispositivo(por_ello):
    t = limpiar(por_ello)
    for valor, frase in sorted(leer_senales(t, "dispositivo"),
                               key=lambda x: ("declara", "confirma", "revoca").index(x[0])):
        return valor, frase
    return "", ""


def leer_relato(considerando, disposicion):
    """La cámara la declaró inconstitucional, dicho en el relato, y la Corte confirma o revoca."""
    valor = "confirma" if disposicion == "confirma" else "revoca" if disposicion in ANULAN else ""
    if not valor:
        return "", ""
    for o in oraciones(considerando[:RELATO]):
        m = RE_RELATO.search(o)
        if m and RE_QUIEN.search(o[:m.start() + 20]) and not RE_RELATO_NO.search(o[max(0, m.start() - 200):m.end()]):
            return valor, recorte(o, m.start(), m.end(), 170, 120)
    return "", ""


def sumarios(renglones, ini, fin, nombre):
    """Los sumarios del fallo, uno por voz, sin los que son solo título."""
    fin = min(fin, ini + FRANJA)
    desde = buscar_caratula(renglones, ini, fin, nombre)
    if desde is None:
        return []
    bloques = [[]]
    for j in range(desde, fin):
        s = renglones[j]
        if FIN.match(s) and j > desde + 1:
            break
        if CON_DETALLE.match(s) or SOLA.match(s):
            bloques.append([])
        bloques[-1].append(s)
    return [limpiar("\n".join(b)) for b in bloques if len(b) > 1]


def leer_sumarios(lista, considerando):
    """Lo que dicen por la Corte. Los sumarios de una disidencia o de un voto aparte no cuentan."""
    corto = len(considerando) < 1500
    for s in lista:
        if RE_COLA.search(s):
            continue
        for valor, frase in leer_senales(RE_TITULO.sub("", s), "sumario"):
            if RE_DEL_DICTAMEN.search(s): fuente = "dictamen"
            elif RE_DEL_PRECEDENTE.search(s): fuente = "precedente"
            elif corto and re.search(r"dictam", considerando, re.I): fuente = "dictamen"
            elif corto and re.search(r"an[aá]log|precedente|Fallos", considerando): fuente = "precedente"
            else: fuente = "considerandos"
            yield valor, fuente, frase


def compatible(valor, disposicion):
    """Lo hallado tiene que cerrar con lo que la Corte resolvió. Devuelve el valor, o vacío."""
    if disposicion == "confirma":
        return "confirma" if valor != "revoca" else ""   # la norma ya venía declarada inconstitucional
    if valor == "revoca":
        return valor if disposicion in ANULAN else ""
    return "" if valor == "confirma" else valor


# ── De quién es la norma ─────────────────────────────────────────────────────
RE_MUNICIPAL = re.compile(r"\bordenanza|\bmunicipal|\bmunicipio", re.I)
RE_PROVINCIAL = re.compile(
    r"\bprovincia(?:l|les)?\b|\bPcia\b|\blocal(?:es)?\b|Constituci[oó]n de (?!la Naci)|\bley(?:es)? [IVXL]+[-\s]|\bdecretos?[- ]ley(?:es)? (?:7290|9038)"
    r"|\b(?:Buenos Aires|C[oó]rdoba|Santa Fe|Mendoza|Tucum[aá]n|Entre R[ií]os|Salta|Chaco|Corrientes|Misiones|San Juan|Jujuy|R[ií]o Negro"
    r"|Formosa|Neuqu[eé]n|Chubut|San Luis|Catamarca|La Rioja|La Pampa|Santa Cruz|Santiago del Estero|Tierra del Fuego)\b")
# "ley 10.606, de la Provincia de Buenos Aires"; las de hasta cuatro cifras son provinciales, salvo las antiguas nacionales
# y los decretos-leyes, que se numeran aparte ("decreto-ley 1285/58" es nacional; los provinciales están en RE_PROVINCIAL)
RE_LEY_PROVINCIAL = re.compile(
    r"\b(?:ley(?:es)?|decretos?) (?:N[º°] ?)?[\d./]+(?: y [\d./]+)?,?(?: \([^)]*\),?)? (?:de|del|de la) (?:Provincia|Pcia)"
    r"|(?<!decreto[- ])(?<!decretos[- ])\bley(?:es)? (?:N[º°] ?)?(?!48\b|346\b|9688\b|9\.688\b|4055\b)\d{1,4}\b(?![.\d])|modificatoria del art[^;]{0,20} de la ley provincial")
RE_NACIONAL = re.compile(
    r"\bley(?:es)? (?:N[º°] ?)?(?:1[0-9]|2[0-9])\.?\d{3}\b|C[oó]digo (?:Penal|Civil|Aduanero|Electoral|Procesal Penal de la Naci|Procesal Penal Federal)|L\.?C\.?T"
    r"|\bPoder Ejecutivo Nacional|de la Naci[oó]n\b|Ley de (?:Contrato|Riesgos)|\bAFIP|\bANSeS|normas de emergencia", re.I)


def leer_nivel(frase, caso):
    """Municipal, provincial o nacional, por la norma que nombra la frase. En las demandas contra una provincia, provincial."""
    m = re.search(INC, frase, re.I)
    despues = frase[m.end():] if m else ""
    for t in (despues, frase):
        if RE_MUNICIPAL.search(t):
            return "municipal"
        if RE_LEY_PROVINCIAL.search(t):
            return "provincial"
        if RE_PROVINCIAL.search(t) and not (RE_NACIONAL.search(t) and RE_NACIONAL.search(t).start() < RE_PROVINCIAL.search(t).start()):
            return "provincial"
        if RE_NACIONAL.search(t):
            return "nacional"
    return "provincial" if caso["is_originaria"] == "1" else "nacional"


# ── Qué norma es ─────────────────────────────────────────────────────────────
TIPOS = [(t, re.compile(p, re.I)) for t, p in (
    ("constitucion", r"constituci[oó]n (?:de la provincia|provincial)"),
    ("ley", r"\bley(?:es)?\b(?! (?:suprema|fundamental))|\bc[oó]digos?\b|\bL\.?C\.?T\b|\bL\.?R\.?T\b"),
    ("decreto", r"\bdecretos?\b"),
    ("resolucion", r"\bresoluci[oó]n(?:es)?\b|\bacordadas?\b|\bdisposici[oó]n (?:normativa|de la|\d)|\breglamento\b|\bRG \d"),
    ("ordenanza", r"\bordenanzas?\b"))]
RE_DECRETO_LEY = re.compile(r"\bdecretos?[- ]?ley(?:es)?\b", re.I)   # tiene rango de ley
# desde acá la frase explica la norma y puede nombrar otras: "del decreto 472/14, reglamentario de la ley 26.773"
RE_EXPLICA = re.compile(
    r"[–(]| -|-que|\b(?:reglamentari[oa]s? de|que reglamenta|modificatori[oa]s?|modificad[oa]|sustitutiv[oa]|aprobad[oa]|ratificad[oa]"
    r"|texto|t\.o\.|en cuanto|en la medida|pues|si bien|cuando|si|atribuciones|e hizo|por(?:que)?|al"
    r"|y (?:dejar|revoc|confirm|disponer|orden|se |lo |hizo|ajust|anul|permiti|exhort)\w*)\b", re.I)


def leer_norma(frase):
    """Los tipos de norma que nombra la frase después de la señal o, si no hay ninguno, antes."""
    frase = RE_DECRETO_LEY.sub("ley", frase)
    m = re.search(INC, frase, re.I)
    if not m:
        return ""
    corte = RE_EXPLICA.search(frase, m.end())
    antes = re.split(r"[;.] (?=[A-ZÁÉÍÓÚ])", frase[:m.start()])[-1]
    for t in (frase[m.end():corte.start() if corte else None], antes, frase):
        tipos = [n for n, p in TIPOS if p.search(t)]
        if tipos:
            return "|".join(tipos)
    return ""


def regla(caso, textos, recursos, lista):
    """(valor, fuente, frase) según la regla, sin la tabla de lecturas. `revoca` se reconoce y no se informa."""
    valor, fuente, frase = primera_senal(caso, textos, recursos, lista)
    return (valor, fuente, frase) if valor in DECLARADA else ("", "", "")


def primera_senal(caso, textos, recursos, lista):
    disposicion = recursos["disposicion"]
    valor, frase = leer_dispositivo(textos["por_ello_text"])
    if valor:
        return valor, "dispositivo", frase
    if recursos["es_revision_fondo"] == "si" or disposicion in ANULAN + ("confirma", "hace_lugar_demanda", "rechaza_demanda"):
        considerando = limpiar(textos["considerando_text"])
        hallados = list(leer_sumarios(lista, considerando))
        hallados += [(v, "considerandos", f) for v, f in reversed(leer_senales(considerando, "considerandos"))]
        v, f = leer_relato(considerando, disposicion)
        hallados += [(v, "considerandos", f)] if v else []
        for v, fuente, f in hallados:
            if compatible(v, disposicion):
                return compatible(v, disposicion), fuente, f
    return "", "", ""


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def aplicar_lectura(cid, hallado, lectura):
    """La tabla corrige lo que la regla lee mal. Frena si la regla ya no da lo que la tabla espera."""
    if lectura["valor_regla"] != hallado[0]:
        sys.exit(f"[FATAL] lecturas_inconstitucionalidad.csv: {cid} espera '{lectura['valor_regla']}' de la regla y da '{hallado[0]}'")
    return lectura["valor_leido"], lectura["fuente_leida"], lectura["frase"]


def aplicar_norma_leida(cid, norma, lectura):
    if lectura["norma_regla"] != norma:
        sys.exit(f"[FATAL] lecturas_tipo_de_norma.csv: {cid} espera '{lectura['norma_regla']}' de la regla y da '{norma}'")
    return lectura["norma_leida"]


def _leer_tomos(grupos):
    """Para cada (tomo, fallos) de `grupos`, lee el tomo una vez y devuelve, por fallo, (cid, (valor, fuente,
    frase, nivel, sumarios)) según la regla, sin las tablas de lecturas."""
    salida = []
    for ruta, items in grupos:
        lineas = [x.strip().replace("\u00ad", "-") for x in Path(ruta).read_text(encoding="utf-8").split("\n")]
        for c, t, r, linea_inicio, linea_fin in items:
            lista = sumarios(lineas, int(linea_inicio) - 1, int(linea_fin or linea_inicio), caratula(c))
            valor, fuente, frase = regla(c, t, r, lista)
            nivel = leer_nivel(frase, c) if valor else ""
            salida.append((c["caso_id_canonico"], (valor, fuente, frase, nivel, lista)))
    return salida


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--casos", default=PARSER / "csjn_casos.csv")
    ap.add_argument("--textos", default=PARSER / "csjn_casos_textos.csv")
    ap.add_argument("--recursos", default=PARSER / "csjn_casos_recursos.csv")
    ap.add_argument("--localizados", default=RAIZ / "output" / "localizacion" / "fallos_localizados.csv")
    ap.add_argument("--corpus", type=Path, default=RAIZ / "corpus")
    ap.add_argument("--lecturas", default=RAIZ / "_meta" / "inconstitucionalidad" / "lecturas_inconstitucionalidad.csv")
    ap.add_argument("--normas-leidas", default=RAIZ / "_meta" / "inconstitucionalidad" / "lecturas_tipo_de_norma.csv")
    ap.add_argument("--output", default=PARSER / "csjn_casos_inconstitucionalidad.csv")
    ap.add_argument("--revisar", metavar="TOMO", help="lista los fallos de ese tomo que hay que leer, sin escribir")
    ap.add_argument("--procesos", type=int, default=0,
                    help="procesos para repartir los tomos; 0: los núcleos de la máquina; 1: uno detrás del otro")
    a = ap.parse_args()
    textos = {r["caso_id_canonico"]: r for r in leer(a.textos)}
    recursos = {r["caso_id_canonico"]: r for r in leer(a.recursos)}
    lugar = {r["caso_id_canonico"]: r for r in leer(a.localizados) if r["linea_inicio"]}
    lecturas = {r["caso_id_canonico"]: r for r in leer(a.lecturas)}
    normas = {r["caso_id_canonico"]: r for r in leer(a.normas_leidas)}
    casos = [c for c in leer(a.casos) if not (a.revisar and c["tomo"] != a.revisar)]
    # 2.2 (H276): la lectura de cada fallo (sumarios del tomo, regla y nivel) no depende de los demás. Se hace
    # por tomo, repartida entre los núcleos; las tablas de lecturas se aplican después, acá, en el orden de siempre.
    por_tomo = {}
    for c in casos:
        r = lugar.get(c["caso_id_canonico"])
        if c["tipo_entrada"] == "fallo" and r:
            por_tomo.setdefault(r["archivo"], []).append(
                (c, textos[c["caso_id_canonico"]], recursos[c["caso_id_canonico"]], r["linea_inicio"], r["linea_fin"]))
    grupos = [(a.corpus / archivo, items) for archivo, items in por_tomo.items()]
    leido = {cid: x for parte in repartir(_leer_tomos, grupos, a.procesos) for cid, x in parte}
    filas, usadas = [], set()
    for c in casos:
        cid = c["caso_id_canonico"]
        valor = fuente = frase = nivel = norma = ""
        if cid in leido:
            valor, fuente, frase, nivel, lista = leido[cid]
            if a.revisar:
                nombra = [x for x in [textos[cid]["por_ello_text"], *lista] if re.search(INC, RE_VIA.sub(" ", x), re.I)]
                if valor or nombra:
                    print(f"{cid} · regla: {valor or '—'} · {'leído' if cid in lecturas else 'sin lectura en la tabla'} · {frase or nombra[0][:300]}")
                continue
            if cid in lecturas:
                valor, fuente, frase = aplicar_lectura(cid, (valor, fuente, frase), lecturas[cid])
                nivel = lecturas[cid]["nivel_leido"]
                usadas.add(cid)
            norma = leer_norma(frase)
            if cid in normas and valor:
                norma = aplicar_norma_leida(cid, norma, normas[cid])
                usadas.add(cid)
        if valor:
            filas.append(dict(zip(COLUMNAS, (cid, valor, fuente, nivel, norma, frase))))
    if a.revisar:
        return
    if sobran := (set(lecturas) | set(normas)) - usadas:
        sys.exit(f"[FATAL] las tablas de lecturas tienen fallos que no están: {sorted(sobran)}")
    with open(a.output, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"[derivar_inconstitucionalidad v{__version__}] {len(filas)} filas -> {Path(a.output).name} · {len(lecturas)} por lectura · {len(normas)} con la norma leída")
    for col in COLUMNAS[1:5]:
        print(f"  {col}: {dict(Counter(r[col] for r in filas).most_common())}")


if __name__ == "__main__":
    main()
