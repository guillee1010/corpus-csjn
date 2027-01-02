"""kappa_disposicion_via_sj.py — κ de disposición y vía: corpus vs sjconsulta (M66, H224)

Segundo codificador externo para los ejes de recursos (`csjn_casos_recursos.csv`): el `sentido` y el
`tipo_recurso` que carga la Secretaría de Jurisprudencia. Lee `casos_sjconsulta.csv` (salida de
`scripts/analisis/unir_sjconsulta.py`, cache local; SIN datos de funcionarios) y los canónicos (solo
lectura). Las tablas de equivalencia de abajo son DECISIÓN DEL OPERADOR (propuesta H224): una etiqueta
de SJ que no figura en la tabla deja el par fuera del cálculo y se informa.

v0.5 (H269): por defecto lee la tabla publicada (output/externos/csjn_sjconsulta_fallos.csv, por medio de
sjconsulta_publicada.por_caso), así se repite desde un clon. --sj sigue leyendo el casos_sjconsulta.csv del cache.
Medido en H269 con el parser 49.0, el de la publicación anterior: las dos fuentes dan los dos archivos idénticos.

Uso:
  python scripts/validacion/kappa_disposicion_via_sj.py [--sj RUTA] [--boot 2000] [--salida DIR]
Escribe kappa_disposicion_via_sj.csv (κ, IC 95% bootstrap, n) y kappa_disposicion_via_sj_matriz.csv (matriz de
confusión por eje) en output/validacion/ o en --salida. La primera línea de cada uno dice la versión del parser y la
fuente.
"""
__version__ = "0.7"  # H312: nombres nuevos de disposicion (hace_lugar_demanda, rechaza_demanda) // 0.6 H269: kappa sale de scripts/pipeline/comunes.py (mejora 9); mismo cálculo // 0.5 H269: lee la tabla publicada por defecto (--sj para el cache); --salida; versión del parser y fuente en la primera línea de los dos archivos // 0.4 H274: anota la huella de los datos que usó (kappas_vigentes.py); mismo cálculo // 0.3 H250: valor salto_de_instancia de via_recurso // 0.2: H224: competencia = sin_revision (criterio del operador: la competencia no es fondo) + eje binario fondo / no fondo // 0.1 H224
import argparse, csv, json, random, sys
from collections import Counter
from pathlib import Path
csv.field_size_limit(2**31 - 1)
RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "scripts/validacion"))
sys.path.insert(0, str(RAIZ / "scripts/pipeline"))
from comunes import kappa  # noqa: E402  (v0.6: el κ de scripts/pipeline/comunes.py)
import sjconsulta_publicada as sp  # noqa: E402  (v0.4)

# --- equivalencias (propuesta H224; cambiar acá y re-correr) ---
DISP_CORPUS = {
    "deja_sin_efecto": "deja_sin_efecto", "grant_remand_implicito": "deja_sin_efecto",
    "revoca": "revoca", "modifica": "revoca",
    "confirma": "confirma",
    "no_revision_competencia": "sin_revision",  # v0.2, criterio del operador
    "nulidad": "nulidad", "nulidad_concesion": "nulidad",
    "no_fondo": "sin_revision", "no_revision_procesal": "sin_revision",
    "hace_lugar_demanda": "demanda", "rechaza_demanda": "demanda",
}
DISP_SJ = {
    "DEJA SIN EFECTO": "deja_sin_efecto",
    "REVOCA": "revoca", "REVOCA PARCIALMENTE": "revoca", "MODIFICA": "revoca",
    "CONFIRMA": "confirma", "CONFIRMA PARCIALMENTE": "confirma",
    "DECLARA COMPETENCIA": "sin_revision", "DECLARA INCOMPETENCIA": "sin_revision",  # v0.2
    "DECLARA NULIDAD": "nulidad",
    "DESESTIMA": "sin_revision", "RECHAZA": "sin_revision", "DECLARA INADMISIBLE": "sin_revision",
    "DECLARA MAL CONCEDIDO": "sin_revision", "DECLARA INOFICIOSO": "sin_revision",
    "DECLARA ABSTRACTA LA CUESTION": "sin_revision", "DECLARA CADUCIDAD": "sin_revision",
    "DECLARA DESIERTO": "sin_revision", "RECHAZA MEDIDA CAUTELAR": "sin_revision",
    "DECLARA IMPROCEDENTE": "sin_revision",
    "HACE LUGAR A  LA DEMANDA": "demanda", "HACE LUGAR A LA DEMANDA": "demanda",
    "HACE LUGAR PARCIALMENTE A LA DEMANDA": "demanda", "RECHAZA LA DEMANDA": "demanda",
}
VIA_CORPUS = {"recurso_extraordinario": "extraordinario", "recurso_ordinario": "ordinario",
              "salto_de_instancia": "extraordinario", "": "otra_o_ninguna"}
VIA_SJ = {
    "RECURSO EXTRAORDINARIO FEDERAL": "extraordinario", "RECURSO DE QUEJA": "extraordinario",
    "RECURSO EXTRAORDINARIO POR SALTO DE INSTANCIA": "extraordinario",
    "RECURSO ORDINARIO DE APELACION": "ordinario",
    "RECURSO DE REVOCATORIA": "otra_o_ninguna", "RECURSO DE ACLARATORIA": "otra_o_ninguna",
    "RECURSO DE NULIDAD": "otra_o_ninguna",
}

def ic(pares, boot, seed=224):
    rnd = random.Random(seed); ks = []
    for _ in range(boot):
        ks.append(kappa([pares[rnd.randrange(len(pares))] for _ in pares]).kappa)
    ks.sort(); return ks[int(0.025 * boot)], ks[int(0.975 * boot) - 1]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sj", help="casos_sjconsulta.csv del cache (unir_sjconsulta.py); sin esta opción se lee la tabla publicada")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--salida", default=str(RAIZ / "output/validacion"))
    a = ap.parse_args()
    SJ = {r["caso_id_canonico"]: r for r in csv.DictReader(open(a.sj, encoding="utf-8"))} if a.sj else sp.por_caso()
    parser = json.loads((RAIZ / "output/parser/_manifest.json").read_text(encoding="utf-8"))["pipeline_scripts"]["parser.py"]
    meta = f"# kappa_disposicion_via_sj v{__version__} · parser v{parser} · fuente {'casos_sjconsulta.csv del cache' if a.sj else 'tabla publicada'} · boot {a.boot} seed 224\n"
    fallo = {c["caso_id_canonico"] for c in csv.DictReader((RAIZ / "output/parser/csjn_casos.csv").open(encoding="utf-8", newline="")) if c["tipo_entrada"] == "fallo"}
    rec = {r["caso_id_canonico"]: r for r in csv.DictReader((RAIZ / "output/parser/csjn_casos_recursos.csv").open(encoding="utf-8", newline=""))}
    ks = sorted(k for k in SJ if k in fallo and SJ[k].get("fallos_sj_misma_pagina", "1") == "1")
    ejes = {}
    # disposición
    P, fuera = [], Counter()
    for k in ks:
        s = SJ[k]["sentido"].strip()
        if not s: continue
        if s not in DISP_SJ: fuera[s] += 1; continue
        P.append((DISP_CORPUS[rec[k]["disposicion"]], DISP_SJ[s]))
    ejes["disposicion"] = (P, fuera)
    # v0.2: fondo / no fondo (revisión de la sentencia apelada vs. el resto), desde la misma tabla
    FONDO = {"deja_sin_efecto", "revoca", "confirma", "nulidad"}
    ejes["fondo_binario"] = ([(a in FONDO, b in FONDO) for a, b in P if a != "demanda" and b != "demanda"], Counter())
    # vía (3 clases) y queja (binario)
    P, Q, fuera = [], [], Counter()
    for k in ks:
        t = SJ[k]["tipo_recurso"].strip()
        if not t: continue
        if t not in VIA_SJ: fuera[t] += 1; continue
        P.append((VIA_CORPUS[rec[k]["via_recurso"]], VIA_SJ[t]))
        Q.append((rec[k]["es_queja"] == "1", t == "RECURSO DE QUEJA"))
    ejes["via_recurso"] = (P, fuera); ejes["es_queja"] = (Q, Counter())
    filas, mat = [], []
    print(f"kappa_disposicion_via_sj v{__version__} · pares corpus×SJ (fallo, una sola entrada SJ por página) {len(ks)}")
    for eje, (P, fuera) in ejes.items():
        kk = kappa(P); k, po = kk.kappa, kk.acuerdo; lo, hi = ic(P, a.boot)
        print(f"  {eje:12s} n {len(P):5d} · acuerdo {po*100:5.1f}% · κ {k:.3f} [{lo:.3f}; {hi:.3f}]" + (f" · fuera de tabla {sum(fuera.values())}: {dict(fuera.most_common(5))}" if fuera else ""))
        filas.append({"eje": eje, "n": len(P), "acuerdo": round(po, 4), "kappa": round(k, 4), "ic95_inf": round(lo, 4), "ic95_sup": round(hi, 4), "fuera_de_tabla": sum(fuera.values())})
        for (x, y), v in Counter(P).items(): mat.append({"eje": eje, "corpus": x, "sj": y, "n": v})
    out = Path(a.salida); out.mkdir(parents=True, exist_ok=True)
    with (out / "kappa_disposicion_via_sj.csv").open("w", encoding="utf-8", newline="") as fh:
        fh.write(meta)
        w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n"); w.writeheader(); w.writerows(filas)
    with (out / "kappa_disposicion_via_sj_matriz.csv").open("w", encoding="utf-8", newline="") as fh:
        fh.write(meta)
        w = csv.DictWriter(fh, fieldnames=["eje", "corpus", "sj", "n"], lineterminator="\n"); w.writeheader()
        w.writerows(sorted(mat, key=lambda r: (r["eje"], -r["n"])))
    if out.resolve() == (RAIZ / "output/validacion").resolve():   # v0.4 (H274)
        import kappas_vigentes; kappas_vigentes.anotar("kappa_disposicion_via_sj.csv")

if __name__ == "__main__":
    main()
