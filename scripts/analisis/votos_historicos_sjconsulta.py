"""Los votos de los fallos de 1990 a 2005, tal como los carga la Secretaría de Jurisprudencia.

En cada sumario de esos años sjconsulta dice quiénes forman la mayoría, quiénes votan por
separado, quiénes disienten y quiénes no firman. La tabla de los históricos
(csjn_sjconsulta_fallos_historico.csv) cuenta esos sumarios y no transcribe los votos. Este
script los transcribe, con un fallo por fila.

    python scripts/analisis/votos_historicos_sjconsulta.py extraer
    python scripts/analisis/votos_historicos_sjconsulta.py tabla
    python scripts/analisis/votos_historicos_sjconsulta.py comparar --meses CARPETA

`extraer` lee la descarga original (scripts/diagnostico/sjconsulta_historico, 17 GB de 1983 a
2005), muestra el avance y graba un archivo chico por mes en scripts/diagnostico/sjconsulta_votos.
Si se corta, la corrida siguiente retoma desde ahí. No guarda ningún dato de quienes cargan la
base. `tabla` arma output/externos/csjn_sjconsulta_votos_historico.csv con esos archivos.

Un fallo es un tomo, una página y un expediente. Si el sitio lo cargó con dos expedientes y la
misma carátula, es uno solo. Si sus sumarios traen votos distintos se toman
los del que más se repite, y la columna `revisar` lo dice. Los nombres de los jueces se leen con
_meta/jueces/jueces_sjconsulta.csv. El que no está ahí se cuenta como conjuez.

`comparar` pone los votos leídos de los sumarios de 2006 contra csjn_casos.csv, juez por juez. 2006 es
el único año que está en las dos fuentes. Necesita los meses de 2006, que se sacan con
`extraer --crudos scripts/diagnostico/sjconsulta_v04 --desde 2006 --hasta 2006 --meses CARPETA`.
"""
__version__ = "0.1"  # H302: primera versión.

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ / "scripts" / "validacion"), str(RAIZ / "scripts" / "analisis"),
                str(RAIZ / "scripts" / "pipeline")]

CRUDOS = RAIZ / "scripts" / "diagnostico" / "sjconsulta_historico"
MESES = RAIZ / "scripts" / "diagnostico" / "sjconsulta_votos"
JUECES = RAIZ / "_meta" / "jueces" / "jueces_sjconsulta.csv"
SALIDA = RAIZ / "output" / "externos" / "csjn_sjconsulta_votos_historico.csv"

# campo de sjconsulta: posición con el vocabulario de csjn_casos_votos.csv
ESTADOS = {"mayoria": "mayoria", "voto": "según su voto", "disidencia": "en disidencia",
           "abstencion": "no firma"}
ROTULOS = {"may": "mayoria", "vot": "voto", "dis": "disidencia", "abs": "abstencion"}
RE_ROTULO = re.compile(r"\b(mayoria|votos?|dis[a-z]*|abs[a-z¢]*)\s*:")      # también Disidenicia y Abstenicón
RE_RELLENO = re.compile(r"\b(mag+istrados?|ministros?|mayoria|[vd]otos?|abstencion|disidencia)\b")
COLUMNAS = ["tomo", "pagina", "fecha", "anio", "autos", "expediente", "id_expediente_sj", "n_sumarios",
            "mayoria_sj", "voto_sj", "disidencia_sj", "abstencion_sj",
            "posiciones", "patron", "n_firmantes", "n_conjueces", "revisar"]


# ── extraer ──────────────────────────────────────────────────────────────────

def registro(reg):
    """Lo que hace falta de un sumario. None si no trae votos."""
    c = reg.get("crudo") or {}
    v = c.get("votos")
    if not isinstance(v, dict) or not any((v.get(k) or "").strip() for k in ESTADOS):
        return None
    ex, doc = c.get("expedienteSumario") or {}, c.get("documentoSumario") or {}
    import descargar_sjconsulta as ds
    f = ds.aplanar(reg)
    limpio = lambda x: " ".join(str(x).split()) if x else ""
    return {"id_sumario": reg.get("id_sumario"), "tomo": f["tomo"] or doc.get("tomo"),
            "pagina": f["pagina"] or doc.get("pagina"), "fecha": f["fecha"], "autos": limpio(f["autos"]),
            "expediente": limpio(f["expediente"]), "id_expediente_sj": ex.get("id"),
            **{k: limpio(v.get(k)) for k in ESTADOS}}


def extraer(crudos, meses, desde, hasta):
    import sjconsulta_sin_funcionarios as sf
    meses.mkdir(parents=True, exist_ok=True)
    rutas = [r for r in sorted(crudos.glob("sj_*_crudo.json")) if desde <= int(r.name[3:7]) <= hasta]
    if not rutas:
        sys.exit(f"No hay archivos de {desde} a {hasta} en {crudos}")
    avance, n = sf.Avance(len(rutas), sum(r.stat().st_size for r in rutas)), 0
    for r in rutas:
        destino = meses / f"{r.name[3:9]}.json"
        hecho = destino.exists()
        if not hecho:
            regs = [x for x in map(registro, sf.leer_crudo(r, False)[0]) if x]
            temporal = destino.with_suffix(".tmp")
            temporal.write_text(json.dumps(regs, ensure_ascii=False), encoding="utf-8", newline="\n")
            temporal.replace(destino)
        n += len(json.loads(destino.read_text(encoding="utf-8")))
        avance.archivo(r.name[3:9], r.stat().st_size, hecho, n)
    avance.fin()
    print(f"{n} sumarios con votos en {meses}")


# ── leer los nombres ─────────────────────────────────────────────────────────

def cargar_jueces(ruta=JUECES):
    with open(ruta, encoding="utf-8", newline="") as f:
        return [(j["juez"], re.compile(rf"\b(?:{j['patron']})\b")) for j in csv.DictReader(f)]


def sin_tildes(t):
    return "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c)).lower()


def como_vino(nombre, texto):
    """El nombre con las tildes y las mayúsculas que trae el texto, que se perdieron al buscarlo."""
    plano = sin_tildes(texto)
    m = re.search(r"\W+".join(map(re.escape, nombre.split())), plano)
    return " ".join(texto[m.start():m.end()].split()) if m and len(plano) == len(texto) else nombre.title()


def leer_nombres(texto, jueces):
    """(titulares, conjueces) de una lista como "Mayoría: Nazareno, Boss-  sert, Vázquez."."""
    texto = re.sub(r"-\s+", "", texto)                      # une el apellido cortado por el renglón
    t = re.sub(r"[(\[][^)\]]*[)\]]", " ", sin_tildes(texto))  # (excusación), (h.)
    t = re.sub(r"[´'`’.:]", " ", re.sub(r"\by\b|;", ",", t))
    t = re.sub(r"\s+", " ", RE_RELLENO.sub(",", t))
    titulares = []
    for juez, patron in jueces:
        t, veces = patron.subn(",", t)
        if veces:
            titulares.append(juez)
    otros = [x.strip(" -") for x in t.split(",")]
    return titulares, [como_vino(x, texto) for x in otros if len(x) > 2]


def partir_rotulos(campos):
    """Un rótulo adentro de un campo ("Barra. Abstención: Levene") manda lo que sigue al campo que nombra."""
    partes, movido = {k: "" for k in ESTADOS}, False
    for campo, texto in campos.items():
        actual, desde, t = campo, 0, sin_tildes(texto)
        if len(t) != len(texto):                             # sin poder ubicar el corte, queda como vino
            t = texto.lower()
        for m in RE_ROTULO.finditer(t):
            partes[actual] += " , " + texto[desde:m.start()]
            nuevo = ROTULOS[m.group(1)[:3]]
            movido |= nuevo != campo
            actual, desde = nuevo, m.end()
        partes[actual] += " , " + texto[desde:]
    return partes, movido


def posiciones(campos, jueces):
    """({juez: posición}, cuántos conjueces firman, [motivos para revisar])."""
    partes, movido = partir_rotulos(campos)
    pos, motivos, conjueces = {}, (["rótulo dentro de otro campo"] if movido else []), 0
    for campo in ("abstencion", "mayoria", "voto", "disidencia"):     # si un juez está en dos, vale la última
        titulares, otros = leer_nombres(partes[campo], jueces)
        for j in titulares:
            if j in pos:
                motivos.append(f"{j} en dos posiciones")
            estado = ESTADOS[campo]
            if campo == "disidencia" and re.search(r"parcial", campos["disidencia"], re.I):
                estado = "en disidencia parcial"
            pos[j] = estado
        for o in otros:
            pos[f"{o} (conjuez)"] = ESTADOS[campo]
            conjueces += campo != "abstencion"
    if "mayoria" not in pos.values():
        motivos.append("sin mayoría")
    return pos, conjueces, motivos


def patron(pos):
    """El vocabulario de voting_pattern en csjn_casos.csv."""
    p = set(pos.values())
    voto, dis = "según su voto" in p, bool(p & {"en disidencia", "en disidencia parcial"})
    return "mixed" if voto and dis else "disidencia" if dis else "segun_su_voto" if voto else "unanime"


# ── tabla ────────────────────────────────────────────────────────────────────

def armar(sumarios, jueces):
    """Una fila por fallo. `sumarios` son los registros de `extraer`, de todos los meses."""
    fallos, vistos = {}, set()
    for s in sumarios:
        if s["id_sumario"] in vistos:
            continue
        vistos.add(s["id_sumario"])
        k = (s["tomo"], s["pagina"], s["id_expediente_sj"]) if s["tomo"] else (None, None, s["id_expediente_sj"])
        fallos.setdefault(k, []).append(s)
    unicos = {}
    for (tomo, pagina, exp), grupo in fallos.items():
        unicos.setdefault((tomo, pagina, sin_tildes(grupo[0]["autos"])) if tomo else exp, []).extend(grupo)
    filas = []
    for grupo in unicos.values():
        cuenta = Counter(tuple(s[c] for c in ESTADOS) for s in grupo)
        elegido = dict(zip(ESTADOS, cuenta.most_common(1)[0][0]))
        pos, conjueces, motivos = posiciones(elegido, jueces)
        if len({json.dumps(posiciones(dict(zip(ESTADOS, c)), jueces)[0], sort_keys=True) for c in cuenta}) > 1:
            motivos.append("sus sumarios traen votos distintos")
        s = grupo[0]
        d, m, a = s["fecha"].split("/") if s["fecha"].count("/") == 2 else ("", "", s["fecha"][-4:])
        filas.append({
            "tomo": s["tomo"], "pagina": s["pagina"], "fecha": f"{a}-{m}-{d}" if d else a, "anio": a,
            "autos": s["autos"], "expediente": s["expediente"], "id_expediente_sj": s["id_expediente_sj"],
            "n_sumarios": len(grupo), **{f"{c}_sj": elegido[c] for c in ESTADOS},
            "posiciones": json.dumps(pos, ensure_ascii=False), "patron": patron(pos),
            "n_firmantes": sum(p != "no firma" for p in pos.values()), "n_conjueces": conjueces,
            "revisar": " | ".join(motivos)})
    num = lambda x: int(x) if str(x or "").isdigit() else 0
    return sorted(filas, key=lambda f: (f["fecha"], num(f["tomo"]), num(f["pagina"]), num(f["id_expediente_sj"])))


def leer_meses(meses):
    return [s for r in sorted(meses.glob("*.json")) for s in json.loads(r.read_text(encoding="utf-8"))]


def tabla(meses, salida, desde, hasta):
    filas = [f for f in armar(leer_meses(meses), cargar_jueces()) if desde <= int(f["anio"]) <= hasta]
    if not filas:
        sys.exit(f"No hay votos en {meses}. Primero hay que correr `extraer`.")
    with open(salida, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    print(f"{len(filas)} fallos en {salida}, {sum(bool(f['revisar']) for f in filas)} para revisar")


def comparar(meses):
    """Los votos de los sumarios contra los del corpus. Solo titulares que firman; la disidencia
    parcial cuenta como disidencia, porque sjconsulta no las distingue."""
    with open(RAIZ / "output" / "parser" / "csjn_casos.csv", encoding="utf-8", newline="") as f:
        corpus = {c["caso_id_canonico"]: c for c in csv.DictReader(f) if c["tipo_entrada"] == "fallo"}
    filas = armar(leer_meses(meses), cargar_jueces())
    paginas = Counter((f["tomo"], f["pagina"]) for f in filas)
    firman = lambda pos: {j: p.replace(" parcial", "") for j, p in pos.items()
                          if p != "no firma" and "(conjuez" not in j}
    n = iguales = fallos = clase = 0
    for f in filas:
        c = corpus.get(f"{f['tomo']}_p{f['pagina']}")
        if c is None or paginas[f["tomo"], f["pagina"]] > 1:
            continue
        a, b = firman(json.loads(f["posiciones"])), firman(json.loads(c["posiciones"] or "{}"))
        fallos, clase = fallos + 1, clase + (f["patron"] == c["voting_pattern"])
        for j in sorted(a.keys() | b.keys()):
            n, iguales = n + 1, iguales + (a.get(j) == b.get(j))
            if a.get(j) != b.get(j):
                print(f"  {c['caso_id_canonico']} {j}. sjconsulta: {a.get(j, 'no está')}. corpus: {b.get(j, 'no está')}")
    print(f"{fallos} fallos. Posiciones iguales, {iguales} de {n} ({100 * iguales / n:.1f} %). "
          f"Misma clase (unánime, con disidencia…), {clase}.")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("paso", choices=["extraer", "tabla", "comparar"])
    p.add_argument("--crudos", type=Path, default=CRUDOS)
    p.add_argument("--meses", type=Path, default=MESES)
    p.add_argument("--salida", type=Path, default=SALIDA)
    p.add_argument("--desde", type=int, default=1983)
    p.add_argument("--hasta", type=int, default=2005)
    a = p.parse_args()
    if a.paso == "extraer":
        extraer(a.crudos, a.meses, a.desde, a.hasta)
    elif a.paso == "comparar":
        comparar(a.meses)
    else:
        tabla(a.meses, a.salida, a.desde, a.hasta)


if __name__ == "__main__":
    main()
