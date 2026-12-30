"""Los votos de los fallos de 1983 a 2026, tal como los carga la Secretaría de Jurisprudencia.

sjconsulta los carga de tres formas, según la época, y la columna `fuente` dice cuál es.

  sumario       de 1990 a 2006. Cada sumario dice quiénes forman la mayoría, quiénes votan por
                separado, quiénes disienten y quiénes no firman. Las tablas publicadas cuentan
                esos sumarios y no transcriben los votos.
  por_ministro  de 2006 a 2011. Una letra por juez (M, V, D o A).
  bloques       en algunos fallos de cada año, y en todos desde 2017. Un bloque por voto. Se leen con la regla de
                scripts/validacion/cruce_sjconsulta.py (pos_sj). No dice quién no firmó.

Los dos últimos salen de csjn_sjconsulta_fallos.csv y csjn_sjconsulta_fallos_historico.csv.

    python scripts/analisis/tabla_votos_sjconsulta.py extraer
    python scripts/analisis/tabla_votos_sjconsulta.py extraer --crudos scripts/diagnostico/sjconsulta_v04 --desde 2006 --hasta 2006
    python scripts/analisis/tabla_votos_sjconsulta.py tabla
    python scripts/analisis/tabla_votos_sjconsulta.py comparar

`extraer` lee los votos de los sumarios en la descarga original (17 GB de 1983 a 2005), muestra el
avance y graba un archivo chico por mes en scripts/diagnostico/sjconsulta_votos. Si se corta, la
corrida siguiente retoma desde ahí. No guarda ningún dato de quienes cargan la base.

`tabla` arma output/externos/csjn_sjconsulta_votos.csv, con un fallo por fila, y
csjn_sjconsulta_votos_anios.csv, con cuántos fallos de cada año tienen votos.

`comparar` pone esos votos contra csjn_casos.csv, juez por juez, en los fallos que están en los dos.

Un fallo es un tomo, una página y un expediente. Si el sitio lo cargó con dos expedientes y la
misma carátula, es uno solo. Si sus sumarios traen votos distintos se toman los del que más se
repite, y la columna `revisar` lo dice. Los nombres de los jueces se leen con
_meta/jueces/jueces_sjconsulta.csv. El que no está ahí, o está fuera de su período, se cuenta como conjuez.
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
EXTERNOS = RAIZ / "output" / "externos"
SALIDA = EXTERNOS / "csjn_sjconsulta_votos.csv"
ANIOS = EXTERNOS / "csjn_sjconsulta_votos_anios.csv"
PUBLICADAS = [EXTERNOS / "csjn_sjconsulta_fallos_historico.csv", EXTERNOS / "csjn_sjconsulta_fallos.csv"]
DESDE = 1983

# campo: posición con el vocabulario de csjn_casos_votos.csv
ESTADOS = {"mayoria": "mayoria", "voto": "según su voto", "disidencia": "en disidencia",
           "disidencia_parcial": "en disidencia parcial", "abstencion": "no firma"}
SUMARIO = ["mayoria", "voto", "disidencia", "abstencion"]          # los campos que trae un sumario
LETRAS = {"M": "mayoria", "V": "voto", "D": "disidencia", "A": "abstencion"}
BLOQUES = {"mayoria": "mayoria", "voto": "voto", "disidencia": "disidencia",
           "disid_parcial": "disidencia_parcial", "abstencion": "abstencion"}     # los nombres de pos_sj
ROTULOS = {"may": "mayoria", "vot": "voto", "dis": "disidencia", "abs": "abstencion"}
RE_ROTULO = re.compile(r"\b(mayoria|votos?|dis[a-z]*|abs[a-z¢]*)\s*:")      # también Disidenicia y Abstenicón
RE_RELLENO = re.compile(r"\b(mag+istrados?|ministros?|mayoria|[vd]otos?|abstencion|disidencia)\b")
RE_CONJUEZ = re.compile(r"([^,;:]+?)\s*\(\s*conjuez[a]?\s*\)", re.I)
COLUMNAS = ["tomo", "pagina", "fecha", "anio", "autos", "expediente", "id_expediente_sj", "fuente", "n_sumarios",
            "mayoria_sj", "voto_sj", "disidencia_sj", "disidencia_parcial_sj", "abstencion_sj",
            "posiciones", "patron", "n_firmantes", "n_conjueces", "revisar"]


# ── extraer ──────────────────────────────────────────────────────────────────

def registro(reg):
    """Lo que hace falta de un sumario. None si no trae votos."""
    c = reg.get("crudo") or {}
    v = c.get("votos")
    if not isinstance(v, dict) or not any((v.get(k) or "").strip() for k in SUMARIO):
        return None
    ex, doc = c.get("expedienteSumario") or {}, c.get("documentoSumario") or {}
    import descargar_sjconsulta as ds
    f = ds.aplanar(reg)
    limpio = lambda x: " ".join(str(x).split()) if x else ""
    return {"id_sumario": reg.get("id_sumario"), "tomo": f["tomo"] or doc.get("tomo"),
            "pagina": f["pagina"] or doc.get("pagina"), "fecha": f["fecha"], "autos": limpio(f["autos"]),
            "expediente": limpio(f["expediente"]), "id_expediente_sj": ex.get("id"),
            **{k: limpio(v.get(k)) for k in SUMARIO}}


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
        return [(j["juez"], re.compile(rf"\b(?:{j['patron']})\b"), int(j["desde"] or 0), int(j["hasta"] or 9999))
                for j in csv.DictReader(f)]


def sin_tildes(t):
    return "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c)).lower()


def como_vino(nombre, texto):
    """El nombre con las tildes y las mayúsculas que trae el texto, que se perdieron al buscarlo."""
    plano = sin_tildes(texto)
    m = re.search(r"\W+".join(map(re.escape, nombre.split())), plano)
    return " ".join(texto[m.start():m.end()].split()) if m and len(plano) == len(texto) else nombre.title()


def leer_nombres(texto, jueces, anio):
    """(titulares, conjueces) de una lista como "Mayoría: Nazareno, Boss-  sert, Vázquez."."""
    declarados = [" ".join(x.split()) for x in RE_CONJUEZ.findall(texto)]     # "GONZALEZ (conjuez)"
    texto = RE_CONJUEZ.sub(" ", texto)
    texto = re.sub(r"-\s+", "", texto)                      # une el apellido cortado por el renglón
    t = re.sub(r"[(\[][^)\]]*[)\]]", " ", sin_tildes(texto))  # (excusación), (h.)
    t = re.sub(r"[´'`’.:]", " ", re.sub(r"\by\b|;", ",", t))
    t = re.sub(r"\s+", " ", RE_RELLENO.sub(",", t))
    titulares = []
    for juez, patron, desde, hasta in jueces:
        if desde <= anio <= hasta:
            t, veces = patron.subn(",", t)
            if veces:
                titulares.append(juez)
    otros = [x.strip(" -") for x in t.split(",")]
    return titulares, declarados + [como_vino(x, texto) for x in otros if len(x) > 2]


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


def posiciones(campos, jueces, anio):
    """({juez: posición}, cuántos conjueces firman, [motivos para revisar])."""
    partes, movido = partir_rotulos(campos)
    pos, motivos, conjueces = {}, (["rótulo dentro de otro campo"] if movido else []), 0
    for campo in ("abstencion", "mayoria", "voto", "disidencia_parcial", "disidencia"):     # si un juez está en dos, vale la última
        titulares, otros = leer_nombres(partes[campo], jueces, anio)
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

def de_bloques(votos):
    """Los campos de un fallo cargado en bloques. Qué es cada bloque lo dice pos_sj."""
    import cruce_sjconsulta as cx
    letra = lambda i: "BLOQUE" + chr(65 + i)
    clase = cx.pos_sj([{"tipo": b["tipo"], "ministros": [letra(i)]} for i, b in enumerate(votos)])
    campos = {k: [] for k in ESTADOS}
    for i, b in enumerate(votos):
        campos[BLOQUES[clase[letra(i)]]] += [m for m in b.get("ministros") or [] if m]
    return {k: ", ".join(v) for k, v in campos.items()}


def de_ministros(votos):
    campos = {k: [] for k in ESTADOS}
    for v in votos:
        campos[LETRAS[v["tipo"]]].append(v["ministro"])
    return {k: ", ".join(v) for k, v in campos.items()}


def fecha_iso(f):
    partes = (f or "").split("/")
    return "-".join(reversed(partes)) if len(partes) == 3 else f


def fila(s, campos, fuente, n_sumarios, jueces, motivos=()):
    anio = fecha_iso(s["fecha"])[:4]
    pos, conjueces, otros = posiciones(campos, jueces, int(anio))
    return {"tomo": str(s["tomo"] or ""), "pagina": str(s["pagina"] or ""), "fecha": fecha_iso(s["fecha"]), "anio": anio,
            "autos": " ".join(s["autos"].split()), "expediente": s["expediente"],
            "id_expediente_sj": s["id_expediente_sj"], "fuente": fuente, "n_sumarios": n_sumarios,
            **{f"{c}_sj": campos[c] for c in ESTADOS},
            "posiciones": json.dumps(pos, ensure_ascii=False), "patron": patron(pos),
            "n_firmantes": sum(p != "no firma" for p in pos.values()), "n_conjueces": conjueces,
            "revisar": " | ".join([*otros, *motivos])}


def letras(autos):
    return re.sub(r"[^a-z]", "", sin_tildes(autos))


def agrupar(registros):
    """Los registros de cada fallo, por tomo, página y expediente, o carátula si coincide."""
    fallos, unicos = {}, {}
    for r in registros:
        lugar = (str(r["tomo"]), str(r["pagina"])) if r["tomo"] and r["pagina"] else None
        fallos.setdefault((lugar, str(r["id_expediente_sj"] or "") or letras(r["autos"])), []).append(r)
    for (lugar, exp), grupo in fallos.items():
        unicos.setdefault((lugar, letras(grupo[0]["autos"])) if lugar else (None, exp), []).extend(grupo)
    return list(unicos.values())


def de_sumarios(sumarios, jueces):
    """Una fila por fallo, con los votos de sus sumarios."""
    vistos, filas = set(), []
    unicos = [s for s in sumarios if not (s["id_sumario"] in vistos or vistos.add(s["id_sumario"]))]
    for grupo in agrupar(unicos):
        cuenta = Counter(tuple(s[c] for c in SUMARIO) for s in grupo)
        campos = lambda c: {**dict.fromkeys(ESTADOS, ""), **dict(zip(SUMARIO, c))}
        anio = int(fecha_iso(grupo[0]["fecha"])[:4])
        leidos = {json.dumps(posiciones(campos(c), jueces, anio)[0], sort_keys=True) for c in cuenta}
        filas.append(fila(grupo[0], campos(cuenta.most_common(1)[0][0]), "sumario", len(grupo), jueces,
                          ["sus sumarios traen votos distintos"] if len(leidos) > 1 else []))
    return filas


def de_publicadas(registros, jueces):
    """Una fila por fallo con votos en bloques o por ministro. Si tiene las dos cosas, los bloques."""
    filas = []
    for grupo in agrupar(registros):
        for columna, leer, fuente in [("votos_json", de_bloques, "bloques"),
                                      ("votos_ministro_json", de_ministros, "por_ministro")]:
            con = [r for r in grupo if r[columna]]
            if con:
                filas.append(fila(con[0], leer(json.loads(con[0][columna])), fuente, len(grupo), jueces))
                break
    return filas


def sin_repetir(principal, otras):
    """`otras` sin los fallos que ya están en `principal`, por página y expediente o comienzo de la carátula."""
    esta = {}
    for f in principal:
        esta.setdefault((f["tomo"], f["pagina"]), []).append(f)
    igual = lambda a, b: (str(a["id_expediente_sj"]) == str(b["id_expediente_sj"])
                          or letras(a["autos"])[:8] == letras(b["autos"])[:8])
    return [f for f in otras if not (f["tomo"] and any(igual(f, g) for g in esta.get((f["tomo"], f["pagina"]), [])))]


def leer_meses(meses):
    return [s for r in sorted(meses.glob("*.json")) for s in json.loads(r.read_text(encoding="utf-8"))]


def leer_publicadas():
    csv.field_size_limit(2**31 - 1)
    for ruta in PUBLICADAS:
        with open(ruta, encoding="utf-8", newline="") as f:
            yield from (r for r in csv.DictReader(f) if int(r["anio"]) >= DESDE)


def escribir(ruta, columnas, filas):
    with open(ruta, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, columnas, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)


def tabla(meses, salida, anios):
    jueces, sumarios, publicadas = cargar_jueces(), leer_meses(meses), list(leer_publicadas())
    if not sumarios:
        sys.exit(f"No hay votos en {meses}. Primero hay que correr `extraer`.")
    filas = de_sumarios(sumarios, jueces)
    filas += sin_repetir(filas, de_publicadas(publicadas, jueces))
    num = lambda x: int(x) if str(x or "").isdigit() else 0
    filas.sort(key=lambda f: (f["fecha"], num(f["tomo"]), num(f["pagina"]), num(f["id_expediente_sj"])))
    escribir(salida, COLUMNAS, filas)
    total = Counter(fecha_iso(g[0]["fecha"])[:4] for g in agrupar(publicadas))
    con = {f: Counter(x["anio"] for x in filas if x["fuente"] == f) for f in ("sumario", "por_ministro", "bloques")}
    resumen = []
    for a in sorted(total):
        n = sum(c[a] for c in con.values())
        resumen.append({"anio": a, "n_fallos": total[a], "n_con_votos": n,
                        **{f"n_{f}": c[a] for f, c in con.items()}})
    escribir(anios, list(resumen[0]), resumen)
    print(f"{len(filas)} fallos en {salida}, {sum(bool(f['revisar']) for f in filas)} para revisar")


def comparar(salida):
    """Los votos de sjconsulta contra los del corpus. Solo titulares que firman."""
    with open(RAIZ / "output" / "parser" / "csjn_casos.csv", encoding="utf-8", newline="") as f:
        corpus = {c["caso_id_canonico"]: c for c in csv.DictReader(f) if c["tipo_entrada"] == "fallo"}
    with open(salida, encoding="utf-8", newline="") as f:
        filas = [x for x in csv.DictReader(f) if int(x["anio"]) >= 2006 and x["tomo"]]
    paginas = Counter((f["tomo"], f["pagina"]) for f in filas)
    firman = lambda pos: {j: p.replace(" parcial", "") for j, p in pos.items()
                          if p != "no firma" and "(conjuez" not in j}
    cuenta, distintas = {}, Counter()
    for f in filas:
        c = corpus.get(f"{f['tomo']}_p{f['pagina']}")
        if c is None or paginas[f["tomo"], f["pagina"]] > 1:
            continue
        a, b = firman(json.loads(f["posiciones"])), firman(json.loads(c["posiciones"] or "{}"))
        n = cuenta.setdefault(f["fuente"], Counter())
        n["fallos"] += 1
        n["misma clase"] += f["patron"] == c["voting_pattern"]
        for j in a.keys() | b.keys():
            n["posiciones"] += 1
            n["iguales"] += a.get(j) == b.get(j)
            if a.get(j) != b.get(j):
                distintas[f["fuente"], a.get(j, "no está"), b.get(j, "no está")] += 1
    for fuente, n in {**cuenta, "TOTAL": sum(cuenta.values(), Counter())}.items():
        print(f"{fuente}. {n['fallos']} fallos. Posiciones iguales, {n['iguales']} de {n['posiciones']} "
              f"({100 * n['iguales'] / n['posiciones']:.1f} %). Misma clase, {n['misma clase']} "
              f"({100 * n['misma clase'] / n['fallos']:.1f} %)")
    print("Distintas (fuente, sjconsulta, corpus):")
    for k, n in distintas.most_common():
        print(f"  {n}  {k}")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("paso", choices=["extraer", "tabla", "comparar"])
    p.add_argument("--crudos", type=Path, default=CRUDOS)
    p.add_argument("--meses", type=Path, default=MESES)
    p.add_argument("--salida", type=Path, default=SALIDA)
    p.add_argument("--anios", type=Path, default=ANIOS)
    p.add_argument("--desde", type=int, default=DESDE)
    p.add_argument("--hasta", type=int, default=2005)
    a = p.parse_args()
    if a.paso == "extraer":
        extraer(a.crudos, a.meses, a.desde, a.hasta)
    elif a.paso == "comparar":
        comparar(a.salida)
    else:
        tabla(a.meses, a.salida, a.anios)


if __name__ == "__main__":
    main()
