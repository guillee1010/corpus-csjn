#!/usr/bin/env python3
"""Voces de los sumarios que imprime cada tomo de Fallos, por fallo.

Antes de cada fallo el tomo imprime sus sumarios, y cada sumario lleva un título
que pone la Secretaría de Jurisprudencia de la Corte (la voz):

    tomos 329 a 334    JURISDICCION Y COMPETENCIA: Competencia ordinaria. Por la
                       materia. Cuestiones penales.
    tomos 337 en más   MIGRACIONES            (sola en su renglón)

Esta etapa guarda esos títulos, no el texto de los sumarios. Lee el `.md` del tomo
entre la carátula y el comienzo de la decisión o del dictamen. Los renglones en
mayúsculas de esa franja que no son voces se descartan por forma (encabezados de
página, nombres de jueces) o porque repiten el nombre de las partes.

Salida (una fila por voz distinta de cada fallo, en el orden impreso):
    caso_id_canonico, orden, voz, detalle
`voz` es el título hasta los dos puntos, sin tildes; `detalle`, lo que sigue.

Uso:
    python scripts/pipeline/extraer_voces.py
"""
import argparse
import csv
import re
import unicodedata
from collections import Counter
from pathlib import Path

__version__ = "1.0"  # H250 (M86): primera versión.

RAIZ = Path(__file__).resolve().parents[2]
PARSER = RAIZ / "output" / "parser"
COLUMNAS = ["caso_id_canonico", "orden", "voz", "detalle"]

FRANJA = 700            # renglones, desde el comienzo del fallo, donde puede haber sumarios
BUSCA_CARATULA = 140    # antes de la carátula está la cola del fallo anterior
VOZ_CONOCIDA = 3        # una voz que se repite en tres fallos no es el nombre de una parte

MAY = "A-ZÁÉÍÓÚÑÜ"
CON_DETALLE = re.compile(rf"^([{MAY}][{MAY},\-\(\) ]{{3,}}): ([{MAY}¿0-9].*)$")
SOLA = re.compile(rf"^[{MAY}][{MAY},\-\(\) ]{{3,}}\.?$")
FIN = re.compile(r"^(Buenos Aires,? |Suprema Corte ?:|Vistos los autos|Autos y Vistos|FALLO DE LA CORTE"
                 r"|DICTAMEN|Dictamen de la Procura|Considerando)", re.I)
ENCABEZADO = re.compile(r"^(fallos? de la corte|de justicia de la naci|dictamen|sentencia de la|voto |disidencia"
                        r"|considerando|vistos|autos y vistos|ano del"
                        r"|(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre)$)")
JUEZ = re.compile(r"\b(maqueda|zaffaroni|lorenzetti|petracchi|highton|rosatti|rosenkrantz|garcia.mansilla|belluscio"
                  r"|boggiano|fayt|argibay|ministr[oa]|doctora?|senor)\b")
PARTE = re.compile(r"\bC/|\bS/|S\.A\b|\bY OTR[OA]S?\b", re.I)
OTRO_ROL = re.compile(r"interpuest|representad|patrocin|deducid|tribunal|vistos|causa")
GENERICAS = {"recurso", "hecho", "deducido", "causa", "estado", "nacional", "provincia", "otros", "otro",
             "sociedad", "banco", "administracion", "municipalidad", "nacion"}


def norm(t):
    t = unicodedata.normalize("NFD", (t or "").lower())
    return "".join(x for x in t if not unicodedata.combining(x))


def sin_tildes(t):
    """La misma voz aparece con y sin tilde (JUBILACIÓN, JUBILACION); la eñe se conserva."""
    return t.translate(str.maketrans("ÁÉÍÓÚÜ", "AEIOUU"))


def caratula(caso):
    return caso["case_name_cuerpo"] or caso["case_name_indice"]


def buscar_caratula(renglones, ini, fin, nombre):
    """Renglón donde está impresa la carátula: el primero con el apellido de la parte."""
    nombre = re.sub(r"(?i)^.*?en (la causa|los autos) ", "", nombre)[:80]
    palabras = [p for p in re.findall(r"[a-z]{4,}", norm(nombre)) if p not in GENERICAS]
    if not palabras:
        return None
    for j in range(ini, min(fin, ini + BUSCA_CARATULA)):
        s = norm(renglones[j])
        if palabras[0] in s and not OTRO_ROL.search(s):
            comienzo = renglones[j][:12]
            if comienzo == comienzo.upper() or " c/" in s or "s/" in s or j < ini + 4:
                return j
    return None


def leer_voces(renglones, ini, fin, nombre):
    fin = min(fin, ini + FRANJA)
    desde = buscar_caratula(renglones, ini, fin, nombre)
    if desde is None:
        return []
    voces = []
    for j in range(desde, fin):
        s = renglones[j]
        if FIN.match(s) and j > desde + 1:
            break
        m = CON_DETALLE.match(s)
        if not (m or SOLA.match(s)) or ENCABEZADO.match(norm(s)) or JUEZ.search(norm(s)) or PARTE.search(s):
            continue
        k = j + 1
        while m and not s.endswith(".") and k < min(fin, j + 4) and renglones[k]:
            s = s[:-1] + renglones[k] if s.endswith("-") else f"{s} {renglones[k]}"
            k += 1
        voz, _, detalle = re.sub(r"\s+", " ", s).partition(":")
        voces.append((sin_tildes(voz.strip(" .)(")), detalle.strip()))
    return list(dict.fromkeys(voces))


def es_parte(voz, nombre):
    """¿El renglón repite el nombre de las partes? Alcanza con la mayoría de sus palabras."""
    palabras = set(re.findall(r"[a-z]{3,}", norm(voz)))
    comunes = palabras & set(re.findall(r"[a-z]{3,}", norm(nombre)))
    return len(comunes) > len(palabras) / 2


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def extraer(casos, localizados, corpus):
    lugar = {r["caso_id_canonico"]: r for r in localizados if r["linea_inicio"]}
    tomos, crudas, nombres = {}, {}, {}
    for c in casos:
        cid = c["caso_id_canonico"]
        r = lugar.get(cid)
        if c["tipo_entrada"] != "fallo" or not r:
            continue
        if r["archivo"] not in tomos:
            texto = (corpus / r["archivo"]).read_text(encoding="utf-8")
            tomos[r["archivo"]] = [x.strip().replace("\u00ad", "-") for x in texto.split("\n")]
        nombres[cid] = f"{c['case_name_cuerpo']} {c['case_name_indice']}"
        crudas[cid] = leer_voces(tomos[r["archivo"]], int(r["linea_inicio"]) - 1,
                                 int(r["linea_fin"] or r["linea_inicio"]), caratula(c))
    veces = Counter(v for vs in crudas.values() for v in {v for v, _ in vs})
    for cid, vs in crudas.items():
        buenas = [(v, d) for v, d in vs if d or veces[v] >= VOZ_CONOCIDA or not es_parte(v, nombres[cid])]
        for orden, (voz, detalle) in enumerate(buenas, 1):
            yield {"caso_id_canonico": cid, "orden": orden, "voz": voz, "detalle": detalle}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--casos", default=PARSER / "csjn_casos.csv")
    ap.add_argument("--localizados", default=RAIZ / "output" / "localizacion" / "fallos_localizados.csv")
    ap.add_argument("--corpus", type=Path, default=RAIZ / "corpus")
    ap.add_argument("--output", default=PARSER / "csjn_casos_voces.csv")
    a = ap.parse_args()
    filas = list(extraer(leer(a.casos), leer(a.localizados), a.corpus))
    with open(a.output, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"[extraer_voces v{__version__}] {len(filas)} voces de "
          f"{len({r['caso_id_canonico'] for r in filas})} fallos -> {Path(a.output).name}")


if __name__ == "__main__":
    main()
