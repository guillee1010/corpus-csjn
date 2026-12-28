"""kappa_sjconsulta_posiciones.py (H224, M66) — κ de posiciones corpus × SJ recomputado sobre el parser vigente, y las
posiciones que cambiaron desde la primera medición (H221).
Reusa pos_sj, cat_corpus, norm_juez, posiciones_del_parser (cruce_sjconsulta) y kappa, boot (kappa_sjconsulta); no
duplica lógica.
Brazo A = posiciones del corpus en H221. Brazo B = posiciones de output/parser/csjn_casos.csv vigente, con las
correcciones de B198 deshechas (cx.posiciones_del_parser), como kappa_sjconsulta.py.
v0.5 (H269): lee la tabla publicada de sjconsulta (sjconsulta_publicada) en lugar de los posiciones_AAAA.csv del cache,
y el brazo A sale del historial de git: csjn_casos.csv en el commit de H221 (8185ef7). Los fallos son los de
kappa_sjconsulta.py, con sus mismas reglas (afuera los que tienen conjueces, las páginas con más de un fallo de SJ y los
fallos sin fecha de SJ); el año es el de la fecha de SJ. Por eso el brazo B da lo mismo que kappa_sjconsulta.csv.
v0.2 (H235, M72): nombres con norm_juez; afuera las páginas con más de un fallo de SJ.
Uso: python scripts/validacion/kappa_sjconsulta_posiciones.py [--tabla CSV] [--h221 CSV] [--salida DIR]
  --h221 toma el csjn_casos.csv de H221 de un archivo, para correr sin git.
Escribe kappa_sjconsulta_posiciones.csv (brazo B por año y total) y kappa_sjconsulta_posiciones_cambios.csv
(posiciones que cambiaron entre el brazo A y el B, sin datos personales), en output/validacion/ o en --salida."""
__version__ = "0.6"  # H269: kappa sale de scripts/pipeline/comunes.py (mejora 9); mismo cálculo // 0.5 H269: tabla publicada en lugar del cache; brazo A desde git (8185ef7); mismas reglas que kappa_sjconsulta.py; versión del parser y fuente en el encabezado de los dos archivos; --salida // 0.4 H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // 0.3 H244-22: el brazo B mide al parser, con las correcciones de B198 deshechas (cx.posiciones_del_parser), como kappa_sjconsulta.py // 0.2 H235 (M72, D6 a): norm_juez, excluye páginas con más de un fallo de SJ, columna corpus_vigente // 0.1 H224
import argparse, csv, io, json, random, subprocess, sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
csv.field_size_limit(2**31 - 1)
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts/validacion"))
import cruce_sjconsulta as cx
import sjconsulta_publicada as sp
from kappa_sjconsulta import boot
from comunes import kappa   # v0.6: el κ de scripts/pipeline/comunes.py (kappa_sjconsulta suma esa carpeta a sys.path)
COMMIT_H221 = "8185ef7"

ap = argparse.ArgumentParser(description="κ de posiciones corpus × SJ y cambios desde H221")
ap.add_argument("--tabla", default=str(sp.TABLA))
ap.add_argument("--h221", help=f"csjn_casos.csv de H221 (por defecto, el del commit {COMMIT_H221} en git)")
ap.add_argument("--salida", default=str(RAIZ / "output/validacion"))
a = ap.parse_args()
PARSER = json.loads((RAIZ / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]
if a.h221:
    texto_h221 = Path(a.h221).read_text(encoding="utf-8")
else:
    r = subprocess.run(["git", "-C", str(RAIZ), "show", f"{COMMIT_H221}:output/parser/csjn_casos.csv"], capture_output=True)
    if r.returncode: sys.exit(f"ERROR: no pude leer csjn_casos.csv del commit {COMMIT_H221} ({r.stderr.decode(errors='replace').strip()}); usá --h221")
    texto_h221 = r.stdout.decode("utf-8")
h221 = {c["caso_id_canonico"]: c["posiciones"] for c in csv.DictReader(io.StringIO(texto_h221, newline=""))}
cur = {c["caso_id_canonico"]: json.dumps(cx.posiciones_del_parser(c["caso_id_canonico"], c["posiciones"]), ensure_ascii=False)
       for c in csv.DictReader((RAIZ / "output/parser/csjn_casos.csv").open(encoding="utf-8", newline=""))}
filas_sj = sp.fallos(a.tabla); col = sp.misma_pagina(filas_sj)
brazos = {"A": defaultdict(list), "B": defaultdict(list)}; dif = []; excl = set()
for s in filas_sj:
    cid = s["caso_id_canonico"]
    if cid not in cur: continue
    votos = sp.votos(s)
    if not votos: continue
    try: y = datetime.strptime(s["fecha"], "%d/%m/%Y").year
    except ValueError: continue
    if any("CONJUE" in cx.norm(m) for v in votos for m in v["ministros"]): continue
    if col[cid] > 1:   # v0.2: página con más de un fallo de SJ
        excl.add(cid); continue
    sj = cx.pos_sj(votos)
    coA = {cx.norm_juez(k): cx.cat_corpus(v) for k, v in json.loads(h221.get(cid) or "{}").items()}
    for br, raw in (("A", h221.get(cid)), ("B", cur[cid])):
        co = {cx.norm_juez(k): cx.cat_corpus(v) for k, v in json.loads(raw or "{}").items()}
        cel = Counter((sj[j], co[j]) for j in set(sj) & set(co))
        if cel: brazos[br][y].append(cel)
        if br == "B":
            for j in set(sj) & set(co):
                if coA.get(j, "") != co[j]: dif.append((cid, j, sj[j], coA.get(j, ""), co[j]))
print(f"kappa_sjconsulta_posiciones v{__version__} · cruce v{cx.__version__} · parser v{PARSER} · brazo A {COMMIT_H221}"
      f" · afuera por más de un fallo de SJ en la página: {len(excl)}")
for br in ("A", "B"):
    rng = random.Random(42); pa = brazos[br]
    fl = [f for y in pa for f in pa[y]]; tot = Counter()
    for f in fl: tot.update(f)
    kk = kappa(tot); po, k = kk.acuerdo, kk.kappa; lo, hi = boot(fl, 2000, rng)
    n = sum(tot.values()); ok = sum(v for (x, z), v in tot.items() if x == z)
    print(f"brazo {br}: fallos {len(fl)} · posiciones {n} · coinciden {ok} · acuerdo {po:.4f} · κ {k:.4f} [{lo:.4f}; {hi:.4f}]")
    if br == "B":
        print("  desacuerdos SJ×corpus:", dict(Counter({kk: v for kk, v in tot.items() if kk[0] != kk[1]}).most_common(10)))
mv = Counter((x, y, z) for _, _, x, y, z in dif)
print(f"posiciones que cambiaron de A a B: {len(dif)} · (SJ, corpus_H221, corpus_v{PARSER}):", dict(mv.most_common(12)))
mejora = sum(1 for _, _, s, x, z in dif if z == s and x != s); empeora = sum(1 for _, _, s, x, z in dif if x == s and z != s)
print(f"  pasan a coincidir con SJ {mejora} · dejan de coincidir {empeora}")
salida = Path(a.salida); salida.mkdir(parents=True, exist_ok=True)
with open(salida / "kappa_sjconsulta_posiciones_cambios.csv", "w", encoding="utf-8", newline="") as fh:
    fh.write(f"# kappa_sjconsulta_posiciones v{__version__} · corpus_vigente = posiciones del parser v{PARSER} · fuente tabla publicada\n")
    w = csv.writer(fh, lineterminator="\n"); w.writerow(["caso_id_canonico", "juez", "sj", "corpus_h221", "corpus_vigente"]); w.writerows(sorted(dif))

rng = random.Random(42); filas = []
for y in sorted(brazos["B"]) + ["total"]:
    fl = [f for yy in brazos["B"] for f in brazos["B"][yy]] if y == "total" else brazos["B"][y]
    tot = Counter()
    for f in fl: tot.update(f)
    kk = kappa(tot); po, k = kk.acuerdo, kk.kappa; lo, hi = boot(fl, 2000, rng)
    filas.append({"anio": y, "fallos": len(fl), "posiciones": sum(tot.values()), "coinciden": sum(v for (x, z), v in tot.items() if x == z),
                  "acuerdo": round(po, 4), "kappa": round(k, 4), "ic95_inf": round(lo, 4), "ic95_sup": round(hi, 4)})
with open(salida / "kappa_sjconsulta_posiciones.csv", "w", encoding="utf-8", newline="") as fh:
    fh.write(f"# kappa_sjconsulta_posiciones v{__version__} · brazo B (posiciones del csjn_casos.csv vigente, parser v{PARSER}) · fuente tabla publicada · boot 2000 seed 42\n")
    w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n"); w.writeheader(); w.writerows(filas)
if salida.resolve() == (RAIZ / "output/validacion").resolve():   # v0.4 (H274)
    import kappas_vigentes; kappas_vigentes.anotar("kappa_sjconsulta_posiciones.csv")
print(f"Archivos: {salida / 'kappa_sjconsulta_posiciones.csv'} · kappa_sjconsulta_posiciones_cambios.csv")
