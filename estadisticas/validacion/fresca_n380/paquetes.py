#!/usr/bin/env python3
"""Arma un paquete de texto crudo por fallo de la muestra, sacado del .md del tomo.
Usa de csjn_casos.csv solo source_file, linea_inicio, linea_fin_real y status_localizacion
(dónde está el fallo). No lee ninguna columna de clasificación."""
import csv, sys, os
repo, muestra, outdir = sys.argv[1:4]
ANTES, DESPUES = 8, 25
casos = {r['caso_id_canonico']: r for r in csv.DictReader(open(f'{repo}/output/parser/csjn_casos.csv', encoding='utf-8'))}
os.makedirs(outdir, exist_ok=True)
cache = {}
def lineas(f):
    if f not in cache: cache[f] = open(f'{repo}/corpus/{f}', encoding='utf-8').read().split('\n')
    return cache[f]
tot = 0; avisos = []
for r in csv.DictReader(open(muestra, encoding='utf-8')):
    cid = r['caso_id_canonico']; c = casos[cid]
    f = c['source_file']; ini = int(c['linea_inicio']); fin = int(c['linea_fin_real'])
    L = lineas(f)
    if fin >= len(L) or fin < ini: avisos.append((cid, c['status_localizacion'], ini, fin, len(L)))
    a, b = max(0, ini - ANTES), min(len(L) - 1, fin + DESPUES)
    out = [f'# Paquete {r["orden"]} — {cid} — tomo {cid.split("_")[0]} — {f}, líneas {ini}–{fin} (0-based)', '']
    for k in range(a, b + 1):
        if k == ini: out.append('>>>>>>>> INICIO DEL FALLO SEGÚN LA LOCALIZACIÓN <<<<<<<<')
        out.append(L[k])
        if k == fin: out.append('>>>>>>>> FIN DEL FALLO SEGÚN LA LOCALIZACIÓN (lo que sigue es contexto) <<<<<<<<')
    txt = '\n'.join(out); tot += len(txt.split())
    open(f'{outdir}/{int(r["orden"]):03d}_{cid}.md', 'w', encoding='utf-8').write(txt)
print('palabras totales', tot, 'avisos', avisos)
