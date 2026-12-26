"""votos_tomo_335_336.py — contrasta los votos de sjconsulta de los tomos 335 y 336 con lo que el tomo tiene escrito (M66, B098)

Las firmas de esos tomos son imágenes, pero quedan tres rastros de texto que el OCR lee en buena parte:
  encabezado  "-//-TO DEL SEÑOR MINISTRO…" y "-//-DENCIA PARCIAL DE LA SEÑORA…" al comienzo de cada voto aparte
  sumario     "(Voto de la Dra. …)" y "(Disidencia de los jueces …)" al pie de un sumario
  nota        "–Los jueces …, en disidencia, consideraron que…"
Lee votos_335_336.csv (salida de votos_sjconsulta.py --tabla) y corpus/, no se conecta al sitio. En la misma carpeta,
que es solo local, escribe contraste_tomo.csv (una fila por fallo, juez y rastro) y contraste_tomo.txt, y le agrega a la
tabla la columna tomo_dice. La columna posicion queda siempre como la da el sitio. tomo_dice vacía quiere decir que el
tomo no permite saberlo. Si se vuelve a correr --tabla hay que volver a correr este script, porque la tabla se rehace.

  python scripts/validacion/votos_tomo_335_336.py [--carpeta DIR]

Límites: solo ve a quien votó aparte, así que no confirma mayorías. Que no haya rastro no prueba nada. Un rastro que
no coincide es una señal para leer la firma y no un error probado: el OCR puede cortar un encabezado, y un sumario
puede atribuir a un juez un punto en el que acompaña aunque disienta en el resto.
"""
__version__ = "0.2"  # agrega la columna tomo_dice a votos_335_336.csv // 0.1: solo el contraste
import argparse, bisect, csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cruce_sjconsulta as cx   # noqa: E402
import votos_sjconsulta as vs   # noqa: E402

# Apellidos y nombres de pila de los siete titulares de 2012 y 2013, sin espacios: el OCR parte los apellidos.
SENAS = {"Lorenzetti": r"LORENZET|RICARDO", "Highton de Nolasco": r"HIGHTON|NOLASCO|ELENA", "Fayt": r"FAYT|CARLOSS(?!C)",
         "Petracchi": r"PETRAC|ENRIQUE", "Maqueda": r"MAQUEDA|JUANCARLOS", "Zaffaroni": r"ZAFFAR|RAUL",
         "Argibay": r"ARGIBAY|CARMEN"}
COMUNES = set("ESTADO NACIONAL PROVINCIA BUENOS AIRES OTROS OTRO ACCION RECURSO EXTRAORDINARIO DAÑOS DANOS PERJUICIOS AMPARO MINISTERIO GENERAL ADMINISTRACION SEGURIDAD SOCIAL PROCESO CONOCIMIENTO DECLARATIVA".split())
CABEZAL = re.compile(r"FALLOS DE LA CORTE SUPREMA|DE JUSTICIA DE LA NACI[OÓ]N")
RE_ENC = re.compile(r"(?://\W{0,4}(TO|10|DENCIA)|^\W*(VOTO|DISIDENCIA))[\W_]*(PARCIAL\W+)?DE(?:L|\W+LA|\W+LOS|\W+LAS)?\b\W*(?=.{0,40}(?:SE.{1,3}OR|VICEPRES|PRESID|MINISTR))")
RE_FIN_ENC = re.compile(r"Consideran|CONSIDERAN|Vistos|Autos|^\W*\d+\W{1,3}\)|Que |Por ello|^\W*Suprema")
RE_SUM = re.compile(r"\((Voto|Disidencia(?: parcial)?)\s+(?:de|del)\s([^)]{4,220})\)")
RE_NOTA = re.compile(r"[–—-]\s?(?:El|La|Los|Las)\s(?:juez|jueza|jueces|juezas|Dr|Dra|Dres)\w*\.?\s(.{3,140}?)[,–\s]+(en disidencia parcial|en disidencia|por su voto|por sus votos|en voto aparte)")
RE_CUERPO = re.compile(r"^\W*(?:Suprema Corte|FALLO DE LA CORTE|Vistos los autos|Considerando|Autos y Vistos)", re.I)

def quien(texto):
    t = re.sub(r"[^A-Z]", "", cx.norm(re.sub(r"\b1\.", "I.", texto)))
    return {j for j, p in SENAS.items() if re.search(p, t)}

def paginas(lineas, desde, hasta):
    """{página: línea en que empieza}. El número va en la línea del cabezal o solo y cerca de él; queda la sucesión creciente."""
    cand = []
    for i, l in enumerate(lineas):
        s = l.strip()
        m = re.fullmatch(r"(\d{1,4}) FALLOS DE LA CORTE.*|DE JUSTICIA DE LA NACI[OÓ]N (\d{1,4})", s)   # número en la línea del cabezal
        if m: cand.append((int(m[1] or m[2]), i))
        elif s.isdigit() and desde <= int(s) <= hasta and CABEZAL.search(" ".join(lineas[max(0, i - 4):i + 5])): cand.append((int(s), i))
    # la sucesión creciente más larga descarta los números mal leídos
    colas, idx, previo = [], [], [None] * len(cand)
    for k, (p, _) in enumerate(cand):
        x = bisect.bisect_left(colas, p)
        if x == len(colas): colas.append(p); idx.append(k)
        else: colas[x] = p; idx[x] = k
        previo[k] = idx[x - 1] if x else None
    out, k = {}, idx[-1] if idx else None
    while k is not None: out[cand[k][0]] = cand[k][1]; k = previo[k]
    out = sorted(out.items())
    while len(out) > 1 and out[1][0] - out[0][0] > 50: out.pop(0)     # el número del tomo leído como página
    return dict(out)

def inicio(lineas, a, b, centro, caratula):
    """Línea de la carátula del fallo entre dos líneas, la más parecida y, a igualdad, la más cercana a su página; o None."""
    ws = {w for w in vs.palabras(caratula) if len(w) > 3} - COMUNES or set(vs.iniciales(caratula)[:4])
    cands = []
    for i in range(max(a, 0), min(b, len(lineas))):
        s = lineas[i].strip()
        if len(s) < 5 or not re.match(r"\W*[A-ZÁÉÍÓÚÑÜ][A-ZÁÉÍÓÚÑÜ.,\s]{2,}", s) or re.search(r"DOCTOR|MINISTR|FALLOS DE", s): continue
        t = set(vs.iniciales(" ".join(lineas[i:i + 3])))
        if set(vs.iniciales(s)) & ws: cands.append((-len(ws & t), abs(i - centro), i))
    if not cands: return None
    n, _, i = min(cands)
    return i if -n >= min(2, len(ws)) else None

def rastros(lineas, a, b):
    """[(tipo de rastro, posición, juez, cita)] entre dos líneas."""
    out = []
    corte = next((i for i in range(a, b) if RE_CUERPO.search(lineas[i])), b)
    for i in range(a, b):
        m = RE_ENC.search(lineas[i] + " " + (lineas[i + 1].strip() if i + 1 < b else ""))
        if not m or m.start() > len(lineas[i]): continue
        txt = lineas[i]
        for l in lineas[i + 1:min(i + 7, b)]:
            if RE_FIN_ENC.search(l): break
            txt += " " + l.strip()
        txt = re.sub(r"-\s+", "", txt)
        base = m[1] or m[2]
        pos = "disid_parcial" if m[3] or re.search(r"PARCIAL", txt[:60]) else "disidencia" if "DENCIA" in base else "voto"
        out += [("encabezado", pos, j, re.sub(r"\s+", " ", txt).strip()[:200]) for j in quien(txt)]
    sumarios = re.sub(r"[-\u00ad]\n\s*", "", "\n".join(l.strip() for l in lineas[a:corte])).replace("\n", " ")
    for m in RE_SUM.finditer(sumarios):
        for parte in re.split(r"\s+y\s+(?=(?:Voto|Disidencia)\s)", m[0].strip("()")):   # "(Voto de X y Disidencia parcial de Z)"
            pos = "voto" if parte.startswith("Voto") else "disid_parcial" if "parcial" in parte[:22] else "disidencia"
            out += [("sumario", pos, j, m[0][:200]) for j in quien(parte)]
    for m in RE_NOTA.finditer(sumarios):
        pos = "voto" if "voto" in m[2] else "disid_parcial" if "parcial" in m[2] else "disidencia"
        out += [("nota", pos, j, m[0][:200]) for j in quien(m[1])]
    return sorted(set(out))

def agregar_columna(ruta, dice):
    """Reescribe la tabla con tomo_dice al lado de posicion. No toca ninguna otra columna."""
    with ruta.open(encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f); filas = list(lector)
        cols = [c for c in lector.fieldnames if c != "tomo_dice"]
    cols.insert(cols.index("posicion") + 1, "tomo_dice")
    for r in filas: r["tomo_dice"] = dice.get((int(r["tomo"]), int(r["pagina"]), r["juez"]), "")
    tmp = ruta.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(filas)
    tmp.replace(ruta)

def main(argv=None):
    ap = argparse.ArgumentParser(description="votos de sjconsulta contra el texto de los tomos 335 y 336")
    ap.add_argument("--carpeta", type=Path, default=vs.CARPETA)
    a = ap.parse_args(argv)
    tabla, car = defaultdict(dict), {}
    with (a.carpeta / "votos_335_336.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            k = (int(r["tomo"]), int(r["pagina"])); tabla[k][r["juez"]] = r["posicion"]; car[k] = r["caratula"]
    for t in (335, 336):                                   # los fallos sin votos no están en la tabla: salen del índice
        for p, n in vs.indice(t)[0].items():
            if t == 335 and (t, p) not in car: car[(t, p)] = n; tabla[(t, p)] = {}
    filas, sin_ubicar = [], []
    for t in (335, 336):
        claves = sorted(k for k in tabla if k[0] == t)
        for archivo in sorted(vs.CORPUS.glob(f"LibroVol{t}.*.md")):
            L = archivo.read_text(encoding="utf-8").split("\n")
            pag = paginas(L, 1, 2800)
            if not pag: continue
            lo, hi = min(pag), max(pag)
            pp = sorted(pag)
            linea = lambda p: next((pag[q] for q in pp if q >= p), len(L))
            mios = [k for k in claves if lo <= k[1] <= hi]
            ini, piso = {}, 0
            for k in mios:
                x = inicio(L, max(piso, linea(k[1] - 2)), linea(k[1] + 2), linea(k[1]), car[k])
                ini[k] = x if x is not None else max(piso, linea(k[1]))
                piso = ini[k] + 1
                if x is None: sin_ubicar.append(k)
            for k, sig in zip(mios, mios[1:] + [None]):
                fin = ini[sig] if sig else linea(k[1] + 60)
                for tipo, pos, juez, cita in rastros(L, ini[k], fin):
                    filas.append({"tomo": t, "pagina": k[1], "juez": juez, "rastro": tipo, "tomo_dice": pos,
                                  "sjconsulta_dice": tabla[k].get(juez, ""), "coincide": tabla[k].get(juez, "") == pos,
                                  "cita": cita, "caratula": car[k]})
    with (a.carpeta / "contraste_tomo.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]), lineterminator="\n"); w.writeheader(); w.writerows(filas)
    # por fallo y juez
    por = defaultdict(list)
    for r in filas: por[(r["tomo"], r["pagina"], r["juez"])].append(r)
    def acuerdo(rs):
        """Manda el rastro más firme que haya: encabezado, después sumario, después nota. Un sumario que atribuye la doctrina
        al "voto" de quien está en la mayoría no la desmiente, porque así se cita al grupo que encabeza sin ser mayoría."""
        for tipo in ("encabezado", "sumario", "nota"):
            x = [r for r in rs if r["rastro"] == tipo]
            if x: return any(r["coincide"] or (tipo == "sumario" and r["tomo_dice"] == "voto" and r["sjconsulta_dice"] == "mayoria"
                                               ) or (tipo == "nota" and r["sjconsulta_dice"] == "disid_parcial") for r in x)
    ok = {k for k, rs in por.items() if acuerdo(rs)}
    mal = {k: rs for k, rs in por.items() if k not in ok}
    aparte = {(*k, j) for k, v in tabla.items() for j, p in v.items() if p != "mayoria"}
    dice = {k: rs[0]["sjconsulta_dice"] for k, rs in por.items() if k in aparte & ok}
    dice.update({k: min(rs, key=lambda r: ("encabezado", "sumario", "nota").index(r["rastro"]))["tomo_dice"] for k, rs in mal.items()})
    agregar_columna(a.carpeta / "votos_335_336.csv", dice)
    L = [f"votos_tomo_335_336 v{__version__}",
         f"Fallos sin carátula reconocida en su página (el corte con el anterior es aproximado): {len(sin_ubicar)}",
         f"Votos aparte en la tabla: {len(aparte)} · con rastro en el tomo que coincide {len(aparte & ok)}"
         f" · con rastro que no coincide {len(aparte & set(mal))} · sin rastro {len(aparte - set(por))}",
         f"Rastros que no coinciden (juez y fallo): {len(mal)}"]
    for k in sorted(mal):
        L.append(f"\n{k[0]}:{k[1]} · {k[2]} · sjconsulta: {mal[k][0]['sjconsulta_dice'] or 'no figura'} · {mal[k][0]['caratula'][:60]}")
        L += [f"    {r['rastro']} → {r['tomo_dice']}: {r['cita'][:150]}" for r in mal[k]]
    L.append(f"\nSin rastro en el tomo: {', '.join(f'{t}:{p} {j}' for t, p, j in sorted(aparte - set(por)))}")
    vs.escribir(a.carpeta / "contraste_tomo.txt", L)
    return 0

if __name__ == "__main__":
    sys.exit(main())
