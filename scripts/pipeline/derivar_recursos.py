#!/usr/bin/env python3
"""
derivar_recursos.py — capa de recursos/disposición sobre el corpus (corpus-csjn).
=================================================================================
Lee los outputs canónicos del parser y deriva la disposición de fondo y la vía
recursiva, keyed por caso. NO toca parser.py: capa aparte (patrón derivar_materia).
La lógica se importa de módulos fuente-única (mismos que validan en build_m20):
  - clasificador_disposicion.py  -> disposicion, reenvia, parte_ganadora, es_revision_fondo
  - clasificador_via.py          -> via_recurso, multi_recurso
  - clasificador_admision.py     -> admisibilidad (eje puro de acceso)
  - clasificador_causa.py         -> causa_inadmisibilidad y causa_fuente (gate=inadmite)

Salida: output/parser/csjn_casos_recursos.csv (1 fila por caso).

v0.6 — B136 (H169): es_revision_fondo pasa el `considerando` (clasificador_disposicion
       v1.10). El branch originaria del gate deja de ser hard-'no' y usa es_de_fondo
       (mérito por verbo-que-resuelve-la-demanda, mismo detector que el is_merit del
       parser → ejes coinciden). Solo cambia la originaria: es_revision_fondo=si pasa
       2816→2949 (+133), 0 no-originarias tocadas (verificado en disco recomputando vs
       la columna publicada). recursos.csv sin columnas nuevas (mismos campos) →
       check_regresion del parser [CLEAN] por construcción PERO is_merit del parser
       cambia (frente parser) → re-derivar recursos + re-sellar manifest.
v0.5 — M26 paso 3: RE-CABLEO de `causa_inadmisibilidad`. La columna sale del parser
       (clasificador_causa.py, fuente única) y su GATE pasa de `outcome` a
       `admisibilidad=="inadmite"`. Detectores textuales nuevos (caducidad/desistimiento/
       abstracta) anclados al tratado de la Secretaría; cola H092 verbatim. Acoplado a
       B133 (clasificador_admision v0.2: mootness puro -> inadmite). Validado en disco vs
       columna publicada: caducidad 13/13, desistimiento 10/10, abstracto puros 89/89,
       0 mixtos mal-etiquetados; A/B causa 134 deltas (68 ganancias inadmite-real,
       64 pérdidas correctas [56 abstracto admite/no_aplica + 8 contradicciones->κ]).
       Parser pierde la columna -> re-golden consciente + re-sello (columna nueva en
       recursos.csv, clasificador_causa.py nuevo en provenance).

v0.4 — M26 Fase 2: agrega la columna `admisibilidad` (eje PURO de acceso, valores
       {admite, inadmite, no_aplica, sin_marcador}) vía clasificador_admision v0.1.
       La VÍA (queja vs REX directo vs ordinario) es TRANSVERSAL: vive en es_queja /
       via_recurso / is_originaria, NO se fusiona en el valor (decisión H146; HM-01 se
       lee como el cruce admisibilidad × es_queja, no como admite_queja/admite_rex).
       Object-aware acotado recupera 'admisible/hace lugar' + REX/queja del sin_marcador.
       Distribución en disco (5890): admite 2896 / sin_marcador 1450 / inadmite 1020 /
       no_aplica 524. Parser INTACTO (capa-deriver) → check_regresion [CLEAN] por
       construcción; recursos.csv gana 1 columna → REQUIERE re-sellar manifest.
v0.3 — M26 rewiring del gate: es_revision_fondo deja de ser la copia perezosa de
       is_merit_decision (parser) y pasa a derivarse de caseDisposition + guards
       (es_revision_fondo() de clasificador_disposicion v1.08). Cierra el gate-gap del
       de-interleave (gate κ 0,933→0,946) y absorbe B129. is_merit corpus 2870→2816.
v0.2 — agrega la VÍA recursiva (via_recurso + multi_recurso) vía clasificador_via
       (fuente única, primacía del ordinario). Lee considerando además del dispositivo
       (la vía a veces vive en los fundamentos). Hereda el norm() v1.01 (\xad-aware),
       que recupera disposición/vía/parte partidas por el soft-hyphen del OCR.
       Métricas en disco vs gold: vía 0,956 · disposición 0,930 · parte 0,862.
v0.1 — núcleo blind-validado: disposicion (0,857) + reenvia (0,773) + parte_ganadora
       (0,794).
"""
import argparse, csv, sys
from pathlib import Path
import pandas as pd
csv.field_size_limit(10**7)

HERE = Path(__file__).resolve().parent       # scripts/pipeline/
ROOT = HERE.parents[1]                        # raiz del repo
sys.path.insert(0, str(HERE))
from clasificador_disposicion import disposicion, parte_ganadora_regla, es_revision_fondo, leer_demanda, DEMANDA, __version__ as CLF_VER
from clasificador_via import via_recurso, completar_via, acceso_mixto, __version__ as VIA_VER
from clasificador_admision import admisibilidad, __version__ as ADM_VER
from clasificador_causa import causa_y_fuente, rechazo_que_contesta, __version__ as CAUSA_VER
from comunes import repartir

__version__ = "1.3"  # H312 (B221, D45): en la originaria que decide el fondo, disposicion dice si se hizo lugar a la demanda o se la rechazó, y parte_ganadora, si ganó el actor (actor_gana, actor_pierde). 1.2: H276: los casos se reparten entre los núcleos en trozos seguidos (repartir() de comunes.py) y se juntan en el mismo orden; --procesos 1 los lee uno detrás del otro, como antes. Misma salida. 1.1: H250 (M27): los rechazos que contestan la cuestión salen de inadmite. 1.0: H250 (M27): lee el dictamen para la causa del rechazo que remite a él; columna causa_fuente. 0.9: H250 (M27): pasa el considerando a admisibilidad. 0.8: H250 (M23): columna via_fuente. 0.7: H250 (M23, D24): lee el epílogo; via_recurso completada, con salto_de_instancia, y columna acceso_mixto

CASOS  = ROOT / "output" / "parser" / "csjn_casos.csv"
TEXTOS = ROOT / "output" / "parser" / "csjn_casos_textos.csv"
EPILOGO = ROOT / "output" / "parser" / "csjn_casos_epilogo.csv"
OUT    = ROOT / "output" / "parser" / "csjn_casos_recursos.csv"
GANA_ACTOR = {"hace_lugar_demanda": "actor_gana", "rechaza_demanda": "actor_pierde"}

def derivar(casos_path=CASOS, textos_path=TEXTOS, epilogo_path=EPILOGO, procesos=0):
    casos = pd.read_csv(casos_path, dtype=str, keep_default_na=False)
    textos = pd.read_csv(textos_path, dtype=str, keep_default_na=False)[
        ["caso_id_canonico", "por_ello_text", "considerando_text", "dictamen_text"]]
    df = casos.merge(textos, on="caso_id_canonico", how="left")
    df["por_ello_text"] = df["por_ello_text"].fillna("")
    df["considerando_text"] = df["considerando_text"].fillna("")
    df["dictamen_text"] = df["dictamen_text"].fillna("")
    epilogos = pd.read_csv(epilogo_path, dtype=str, keep_default_na=False)[["caso_id_canonico", "epilogo_text"]]
    df = df.merge(epilogos, on="caso_id_canonico", how="left")
    df["epilogo_text"] = df["epilogo_text"].fillna("")
    # 1.2 (H276): las filas se leen cada una sola, así que se reparten entre los núcleos en trozos seguidos
    # y se juntan en el mismo orden.
    tam = -(-len(df) // max(1, min(len(df), 64)))
    trozos = [df.iloc[i:i + tam].reset_index(drop=True) for i in range(0, len(df), tam)]
    partes = [p for r in repartir(_derivar_trozos, trozos, procesos) for p in r]
    return pd.concat(partes, ignore_index=True) if partes else _derivar_df(df)


def _derivar_trozos(trozos):
    return [_derivar_df(t) for t in trozos]


def _derivar_df(df):
    """Las columnas de csjn_casos_recursos.csv para las filas de `df` (casos ya unidos con sus textos y su
    epílogo, con el índice desde 0)."""
    res = df["por_ello_text"].map(disposicion)
    out = pd.DataFrame({
        "caso_id_canonico": df["caso_id_canonico"],
        "disposicion": res.map(lambda r: r[0]),
        "reenvia": res.map(lambda r: "si" if r[1] else "no"),
    })
    out["parte_ganadora"] = out["disposicion"].map(parte_ganadora_regla)

    # vía recursiva (v0.2): dispositivo + considerando, primacía del ordinario
    v = df.apply(lambda r: via_recurso(r["por_ello_text"], r["considerando_text"]), axis=1)
    # v0.7: los vacíos se completan con el epílogo, la carátula y es_queja (clasificador_via 0.2)
    completas = [
        completar_via(t[0], pe, ep, f"{cu} {ci}", q == "1", o == "1") if tipo == "fallo" else (t[0], "")
        for t, pe, ep, cu, ci, q, o, tipo in zip(
            v, df["por_ello_text"], df["epilogo_text"], df["case_name_cuerpo"], df["case_name_indice"],
            df["es_queja"], df["is_originaria"], df["tipo_entrada"])]
    out["via_recurso"] = [via for via, _ in completas]
    out["multi_recurso"] = v.map(lambda t: "si" if t[1] else "no")

    # es_revision_fondo (M26 v0.3 + B136 H169): GATE derivado de caseDisposition + guards;
    # la originaria ya NO es hard-'no' (usa es_de_fondo dentro del gate) → pasa el considerando.
    out["es_revision_fondo"] = [es_revision_fondo(d, pe, o == "1", co)
        for d, pe, o, co in zip(out["disposicion"], df["por_ello_text"],
                                df["is_originaria"], df["considerando_text"])]

    # admisibilidad (M26 Fase 2 v0.4): eje PURO de acceso {admite/inadmite/no_aplica/sin_marcador}
    # (clasificador_admision). La vía (queja/REX/ordinario) es transversal (es_queja/via_recurso),
    # NO se fusiona en el valor. HM-01 = cruce admisibilidad × es_queja.
    out["admisibilidad"] = [admisibilidad(q, o, d, orig == "1", pe, co)
        for q, o, d, orig, pe, co in zip(
            df["queja_resultado"], df["outcome"], out["disposicion"],
            df["is_originaria"], df["por_ello_text"], df["considerando_text"])]

    # v1.1: "se desestima" también se usa cuando la Corte contesta y el recurrente pierde. La
    # sentencia apelada queda en pie: es confirma, o competencia si eso es lo que se decidió.
    contesta = [
        rechazo_que_contesta(co, pe, dt) if d == "no_fondo" and o != "1" else ""
        for d, o, co, pe, dt in zip(out["disposicion"], df["is_originaria"],
                                    df["considerando_text"], df["por_ello_text"], df["dictamen_text"])]
    for i, que in enumerate(contesta):
        if que:
            out.loc[i, "admisibilidad"] = "admite"
            out.loc[i, "disposicion"] = "confirma" if que == "fondo" else "no_revision_competencia"
            out.loc[i, "es_revision_fondo"] = "si" if que == "fondo" else "no"
            out.loc[i, "parte_ganadora"] = parte_ganadora_regla(out.loc[i, "disposicion"])

    # La originaria no revisa la sentencia de otro tribunal. Si decide el fondo, lo que se dispuso es hacer
    # lugar a la demanda o rechazarla, aunque además anule un acto, y quien gana o pierde es el actor.
    originaria, fondo = df["is_originaria"] == "1", out["es_revision_fondo"] == "si"
    out.loc[originaria & fondo, "disposicion"] = df.loc[originaria & fondo, "por_ello_text"].map(leer_demanda)
    out.loc[originaria, "parte_ganadora"] = "no_aplica"
    out.loc[originaria & fondo, "parte_ganadora"] = out["disposicion"].map(GANA_ACTOR)
    # Si el recurso es inadmisible, la Corte no llegó a la demanda (347_p329, 331_p530).
    out.loc[(out["admisibilidad"] == "inadmite") & out["disposicion"].isin(DEMANDA), "disposicion"] = "no_fondo"

    # causa_inadmisibilidad (M26 paso 3 v0.5): RE-CABLEADA del parser al deriver.
    # GATE = admisibilidad=="inadmite" (eje puro), ya NO `outcome`. Detectores textuales
    # caducidad/desistimiento/abstracta anclados al tratado de la Secretaría; cola H092
    # verbatim. La columna sale del parser (clasificador_causa fuente única).
    # v1.0: si la Corte remite al dictamen, la causa se lee ahí y causa_fuente lo dice.
    causas = [
        causa_y_fuente(adm, d, co, pe, dic, o, dt)
        for adm, d, co, pe, dic, o, dt in zip(
            out["admisibilidad"], out["disposicion"],
            df["considerando_text"], df["por_ello_text"],
            df["dictamen_presente"], df["outcome"], df["dictamen_text"])]
    out["causa_inadmisibilidad"] = [causa for causa, _ in causas]

    out["es_queja"] = df.get("es_queja", "")
    out["acceso_mixto"] = [acceso_mixto(q == "1", pe, ep)
                           for q, pe, ep in zip(df["es_queja"], df["por_ello_text"], df["epilogo_text"])]
    out["via_fuente"] = [fuente for _, fuente in completas]
    out["causa_fuente"] = [fuente for _, fuente in causas]
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--casos"); ap.add_argument("--textos"); ap.add_argument("--epilogo"); ap.add_argument("--out")
    ap.add_argument("--procesos", type=int, default=0,
                    help="procesos para repartir los casos; 0: los núcleos de la máquina; 1: uno detrás del otro")
    a = ap.parse_args()
    out = derivar(Path(a.casos) if a.casos else CASOS,
                  Path(a.textos) if a.textos else TEXTOS,
                  Path(a.epilogo) if a.epilogo else EPILOGO, a.procesos)
    dest = Path(a.out) if a.out else OUT
    out.to_csv(dest, index=False, lineterminator="\n")
    print(f"[derivar_recursos v{__version__} / disp v{CLF_VER} / via v{VIA_VER} / adm v{ADM_VER} / causa v{CAUSA_VER}]  {len(out)} filas -> {dest.name}")
    DISPVALS = {"revoca","deja_sin_efecto","confirma","nulidad","modifica"}
    es_disp = out.disposicion.isin(DISPVALS)
    print(f"  disposición de fondo leída: {es_disp.sum()}  ({100*es_disp.mean():.1f}%)")
    print("  dist disposicion:"); print(out.disposicion.value_counts().to_string())
    print("  dist via_recurso:");  print(out.via_recurso.value_counts().to_string())
    print(f"  multi_recurso=si: {(out.multi_recurso=='si').sum()}")
    print("  dist admisibilidad:"); print(out.admisibilidad.value_counts().to_string())
    print("  dist causa_inadmisibilidad:"); print(out.causa_inadmisibilidad.value_counts().to_string())
    print("  dist causa_fuente:"); print(out.causa_fuente.value_counts().to_string())

if __name__ == "__main__":
    main()
