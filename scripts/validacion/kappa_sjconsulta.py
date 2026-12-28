"""kappa_sjconsulta.py — κ y acuerdo corpus × sjconsulta, reproducible desde el cache (M66, H221)

Hace auditable la validación externa de la variable de votos:
  1. Recalcula, desde los JSON del cache (sj_AAAAMM_v03.json) y output/parser/csjn_casos.csv, los
     pares juez×fallo con la MISMA lógica de cruce_sjconsulta.py (importa pos_sj, cat_corpus, norm, norm_juez,
     colisiones_pagina; no la duplica). Excluye conjueces, fallos sin bloque de votos y (v0.2) las páginas con
     más de un fallo de SJ, la misma regla que kappa_disposicion_via_sj.py. Compara la intersección de jueces
     y (v0.2) también en modo estricto: el juez que está en una sola de las dos fuentes cuenta como desacuerdo.
  2. Acuerdo y κ de Cohen por año y total, con IC 95% por bootstrap por FALLO (las posiciones de un
     mismo fallo no son independientes). Seed fija.
  3. Manifiesto del cache: archivo, sha256, bytes, registros. Permite verificar que los números salen
     de esos archivos exactos sin publicar los datos (el cache trae la capa funcionarial).

No hace pedidos al sitio. Escribe en output/validacion/ (fuera del manifest del pipeline, allow-list):
  kappa_sjconsulta.csv · kappa_sjconsulta_matriz.csv · sjconsulta_manifest.csv  (agregados y hashes; sin datos personales)
  kappa_sjconsulta_cobertura.csv  (v0.2: fallos del corpus por período y por qué quedan dentro o fuera de la comparación)

Columnas de kappa_sjconsulta.csv (v0.2; el año es el de la fecha de SJ):
  fallos, posiciones, coinciden, acuerdo, kappa, ic95_*   jueces presentes en las dos fuentes
  panel_igual, panel_distinto      fallos con posiciones en las dos fuentes, mismo conjunto de jueces o no
  sin_posiciones_corpus            entradas del corpus sin posiciones (sumarios, fallo sin firma); no son fallos comparados
  *_estricto                       mismas cuentas con el juez de una sola fuente como desacuerdo ("ausente")
  conjueces_excluidos, misma_pagina_excluidos   fallos del corpus que quedan afuera por cada regla
  (hasta la v0.1, conjuntos_distintos = sin_posiciones_corpus + panel_distinto)

Uso:
  python scripts/validacion/kappa_sjconsulta.py [--cache DIR] [--boot 2000] [--seed 42] [--salida DIR]
--salida (v0.4) escribe los cuatro archivos en otra carpeta y deja sin tocar los de output/validacion/. La usa
sjconsulta_sin_funcionarios.py para comparar el κ del cache completo con el de la copia sin funcionarios.
"""
__version__ = "0.6"  # H269: por defecto lee la tabla publicada (output/externos/csjn_sjconsulta_fallos.csv, módulo sjconsulta_publicada); el cache v03 queda con --cache; el encabezado dice la fuente y la versión del parser; mismo cálculo // 0.5 H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // 0.4 M84: --salida, para escribir en otra carpeta sin pisar output/validacion/; sin cambio de cálculo // 0.3 H244-22: mide al parser, con las correcciones de B198 deshechas (cx.posiciones_del_parser); --dataset mide la salida corregida, otra cifra con su propio nombre // 0.2 H235 (M72, D6 a; M69, D5 a): excluye las páginas con más de un fallo de SJ, nombres con norm_juez, separa conjuntos_distintos en sin_posiciones_corpus y panel_distinto, κ estricto, archivo de cobertura // 0.1 H221
import argparse, csv, glob, hashlib, json, random, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import cruce_sjconsulta as cx  # noqa: E402  (fuente única de la equivalencia)
import sjconsulta_publicada as sp  # noqa: E402  (v0.6: la tabla publicada)

RAIZ = AQUI.parents[1]
OUT = RAIZ / "output" / "validacion"

def kappa(c):
    n = sum(c.values())
    if not n: return None, None
    cats = {a for a, _ in c} | {b for _, b in c}
    po = sum(v for (a, b), v in c.items() if a == b) / n
    fa = Counter(); fb = Counter()
    for (a, b), v in c.items(): fa[a] += v; fb[b] += v
    pe = sum(fa[k] * fb[k] for k in cats) / (n * n)
    return po, (po - pe) / (1 - pe) if pe < 1 else 1.0

def boot(fallos, reps, rng):
    ks = []
    for _ in range(reps):
        c = Counter()
        for i in (rng.randrange(len(fallos)) for _ in range(len(fallos))):
            c.update(fallos[i])
        k = kappa(c)[1]
        if k is not None: ks.append(k)
    ks.sort()
    if not ks: return None, None
    return ks[int(0.025 * len(ks))], ks[min(len(ks) - 1, int(0.975 * len(ks)))]

def main():
    ap = argparse.ArgumentParser(description="κ corpus × sjconsulta (M66)")
    ap.add_argument("--cache", help="carpeta del cache v03 (sj_*_v03.json); sin esta opción se lee la tabla publicada")
    ap.add_argument("--tabla", default=str(sp.TABLA), help="tabla publicada de sjconsulta (v0.6, por defecto)")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--salida", default=str(OUT), help="carpeta donde se escriben los archivos (por defecto output/validacion/)")
    ap.add_argument("--dataset", action="store_true",
                    help="κ del dataset: compara la salida con las correcciones de B198 aplicadas (por defecto, κ del parser)")
    a = ap.parse_args()
    # v0.6: dos fuentes con la misma forma, una lista de fallos de SJ (caso del corpus, fecha, bloques de voto) y el
    # conteo de fallos de SJ por página. Sin --cache se lee la tabla publicada.
    casos = list(csv.DictReader(cx.CASOS.open(encoding="utf-8", newline="")))
    idx = {tuple(map(int, c["caso_id_canonico"].split("_p"))): c for c in casos}
    man, sj_fallos = [], []
    if a.cache:
        cache = Path(a.cache)
        archivos = sorted(glob.glob(str(cache / "sj_*_v03.json")))
        if not archivos: sys.exit(f"ERROR: no hay sj_*_v03.json en {cache}")
        regs = []
        for p in archivos:
            b = Path(p).read_bytes()
            rr = json.loads(b.decode("utf-8"))
            regs += rr
            man.append({"archivo": Path(p).name, "sha256": hashlib.sha256(b).hexdigest(),
                        "bytes": len(b), "registros": len(rr)})
        pf = defaultdict(list)
        for r in regs: pf[r["id_fallo"]].append(r)
        col = cx.colisiones_pagina(regs)   # v0.2
        for ss in pf.values():
            s = ss[0]
            c = idx.get((s["tomo"], s["pagina"])) if s.get("tomo") else None
            if c: sj_fallos.append((c, s.get("fecha"), s.get("an_votos") or []))
        fuente = f"{len(archivos)} archivos de {cache.name}/ (cache v03, datos locales, no versionados)"
    else:
        tabla = Path(a.tabla)
        b = tabla.read_bytes()
        filas = sp.fallos(tabla)
        man.append({"archivo": tabla.name, "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b), "registros": len(filas)})
        col = sp.misma_pagina(filas)
        for s in filas:
            c = idx.get(tuple(map(int, s["caso_id_canonico"].split("_p")))) if s["caso_id_canonico"] else None
            if c: sj_fallos.append((c, s["fecha"], sp.votos(s)))
        fuente = f"tabla publicada {tabla.name}"
    parser = json.loads((RAIZ / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]

    por_anio = defaultdict(list)    # año -> [Counter por fallo], jueces presentes en las dos fuentes
    estr_anio = defaultdict(list)   # año -> [Counter por fallo], estricto (v0.2)
    igual, distinto, sin_pos = Counter(), Counter(), Counter()
    excl_conj, excl_pag = defaultdict(set), defaultdict(set)
    destino = {}                    # caso_id_canonico -> motivo (para la cobertura)
    for c, fecha_sj, votos_sj in sj_fallos:
        cid = c["caso_id_canonico"]
        if not votos_sj:
            destino.setdefault(cid, "sj_sin_votos"); continue
        try: y = datetime.strptime(fecha_sj, "%d/%m/%Y").year
        except (TypeError, ValueError): continue
        if any("CONJUE" in cx.norm(m) for v in votos_sj for m in v["ministros"]):
            excl_conj[y].add(cid); destino[cid] = "conjueces"; continue
        if col[cid] > 1:            # v0.2: página con más de un fallo de SJ (M72, D6 a)
            excl_pag[y].add(cid); destino[cid] = "misma_pagina"; continue
        sj = cx.pos_sj(votos_sj)
        if a.dataset:
            try: co_raw = json.loads(c["posiciones"] or "{}")
            except json.JSONDecodeError: co_raw = {}
        else:
            co_raw = cx.posiciones_del_parser(cid, c["posiciones"])   # v0.3
        co = {cx.norm_juez(k): cx.cat_corpus(v) for k, v in co_raw.items()}
        if not co:
            sin_pos[y] += 1; destino[cid] = "corpus_sin_posiciones"; continue
        destino[cid] = "comparado"
        (igual if set(sj) == set(co) else distinto)[y] += 1
        cel = Counter((sj[j], co[j]) for j in set(sj) & set(co))
        if cel: por_anio[y].append(cel)
        estr_anio[y].append(Counter((sj.get(j, "ausente"), co.get(j, "ausente")) for j in set(sj) | set(co)))

    rng = random.Random(a.seed); rng_e = random.Random(a.seed)
    filas, matriz = [], []
    print(f"kappa_sjconsulta v{__version__} · cruce v{cx.__version__} · parser v{parser} · {fuente} · boot {a.boot} · seed {a.seed}\n")
    print("  año  · fallos · posiciones · coinciden · acuerdo · κ      · IC95% (bootstrap por fallo) · panel igual/distinto · sin posiciones · κ estricto · conjueces · misma página")
    anios = sorted(set(por_anio) | set(estr_anio) | set(sin_pos) | set(excl_conj) | set(excl_pag))
    def r4(x): return round(x, 4) if x is not None else ""
    for y in anios + ["total"]:
        def junta(d): return [f for yy in d for f in d[yy]] if y == "total" else d.get(y, [])
        def suma(d): return sum(d.values()) if y == "total" else d[y]
        def cuenta(d): return sum(len(v) for v in d.values()) if y == "total" else len(d.get(y, ()))
        fl, fe = junta(por_anio), junta(estr_anio)
        tot, tote = Counter(), Counter()
        for f in fl: tot.update(f)
        for f in fe: tote.update(f)
        po, k = kappa(tot); poe, ke = kappa(tote)
        lo, hi = boot(fl, a.boot, rng) if fl else (None, None)
        loe, hie = boot(fe, a.boot, rng_e) if fe else (None, None)
        n = sum(tot.values()); ok = sum(v for (p, q), v in tot.items() if p == q)
        ne = sum(tote.values()); oke = sum(v for (p, q), v in tote.items() if p == q)
        filas.append({"anio": y, "fallos": len(fl), "posiciones": n, "coinciden": ok,
                      "acuerdo": r4(po), "kappa": r4(k), "ic95_inf": r4(lo), "ic95_sup": r4(hi),
                      "panel_igual": suma(igual), "panel_distinto": suma(distinto), "sin_posiciones_corpus": suma(sin_pos),
                      "posiciones_estricto": ne, "coinciden_estricto": oke, "acuerdo_estricto": r4(poe),
                      "kappa_estricto": r4(ke), "ic95_inf_estricto": r4(loe), "ic95_sup_estricto": r4(hie),
                      "conjueces_excluidos": cuenta(excl_conj), "misma_pagina_excluidos": cuenta(excl_pag)})
        for (p, q), v in sorted(tot.items(), key=lambda kv: -kv[1]):
            matriz.append({"anio": y, "sj": p, "corpus": q, "n": v})
        f = filas[-1]
        print(f"  {str(y):5s}· {f['fallos']:6d} · {n:10d} · {ok:9d} · {f['acuerdo']!s:7} · {f['kappa']!s:6} · [{f['ic95_inf']}, {f['ic95_sup']}]"
              f" · {f['panel_igual']}/{f['panel_distinto']} · {f['sin_posiciones_corpus']} · {f['kappa_estricto']} [{f['ic95_inf_estricto']}, {f['ic95_sup_estricto']}]"
              f" · {f['conjueces_excluidos']} · {f['misma_pagina_excluidos']}")

    # v0.2: cobertura. Fallos del corpus (tipo_entrada fallo) por período del año de su fecha y por destino.
    def anio_corpus(c):
        m = re.search(r"de\s+(\d{4})", c.get("date") or ""); return int(m.group(1)) if m else None
    def periodo(y):
        if y is None or y < 2006: return "sin_fecha_o_anterior"
        return "2006-2014" if y <= 2014 else ("2015-2021" if y <= 2021 else "2022-2026")
    MOTIVOS = ("comparado", "sj_sin_votos", "conjueces", "misma_pagina", "corpus_sin_posiciones", "sin_par_en_sj")
    cob = defaultdict(Counter)
    for c in casos:
        if c["tipo_entrada"] != "fallo": continue
        cob[periodo(anio_corpus(c))][destino.get(c["caso_id_canonico"], "sin_par_en_sj")] += 1
    cob["total"] = sum(cob.values(), Counter())
    filas_cob = []
    print("\nCobertura (fallos del corpus por año de su fecha):")
    for per in ("2006-2014", "2015-2021", "2022-2026", "sin_fecha_o_anterior", "total"):
        t = sum(cob[per].values())
        filas_cob.append({"periodo": per, "fallos_corpus": t, **{m: cob[per][m] for m in MOTIVOS},
                          "prop_comparados": round(cob[per]["comparado"] / t, 4) if t else ""})
        print(f"  {per:21s} {t:5d} · " + " · ".join(f"{m} {cob[per][m]}" for m in MOTIVOS) + (f" · {100 * cob[per]['comparado'] / t:.1f}%" if t else ""))

    salida = Path(a.salida)   # v0.4
    salida.mkdir(parents=True, exist_ok=True)
    def esc(nombre, rows, meta=None):
        if a.dataset:   # v0.3: el κ del dataset va en archivos propios; los publicados son del parser
            if nombre == "sjconsulta_manifest.csv": return
            nombre = nombre.replace("kappa_sjconsulta", "kappa_dataset_sjconsulta")
        with (salida / nombre).open("w", encoding="utf-8", newline="") as fh:
            if meta: fh.write(f"# {meta}\n")
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
    gen = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    meta = (f"generado {gen} · {'κ del dataset (correcciones de B198 aplicadas)' if a.dataset else 'κ del parser (correcciones de B198 deshechas)'} · parser v{parser}"
            f" · fuente {'cache v03' if a.cache else 'tabla publicada ' + man[0]['archivo'] + ' sha256 ' + man[0]['sha256'][:12]} · kappa_sjconsulta v{__version__} · cruce_sjconsulta v{cx.__version__} · boot {a.boot} seed {a.seed}")
    esc("kappa_sjconsulta.csv", filas, meta)
    esc("kappa_sjconsulta_matriz.csv", matriz, meta)
    esc("kappa_sjconsulta_cobertura.csv", filas_cob, meta)
    if a.cache:   # v0.6: el manifiesto describe el cache; con la tabla publicada su huella va en el encabezado
        esc("sjconsulta_manifest.csv", man, f"generado {gen} · {fuente}")
    if salida.resolve() == Path(OUT).resolve() and not a.dataset:   # v0.5 (H274)
        import kappas_vigentes; kappas_vigentes.anotar("kappa_sjconsulta.csv")
    print(f"\nEscritos en {salida}: kappa_sjconsulta.csv · kappa_sjconsulta_matriz.csv · kappa_sjconsulta_cobertura.csv" + (" · sjconsulta_manifest.csv" if a.cache else ""))

if __name__ == "__main__":
    main()
