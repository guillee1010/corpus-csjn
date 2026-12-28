#!/usr/bin/env python3
import csv, random, sys, collections, glob
repo, cod, out = sys.argv[1:4]
C = {r['caso_id']: r for r in csv.DictReader(open(cod, encoding='utf-8'))}
P = {r['caso_id_canonico']: r for r in csv.DictReader(open(f'{repo}/output/parser/csjn_casos_recursos.csv', encoding='utf-8'))}
K = {r['caso_id_canonico']: r for r in csv.DictReader(open(f'{repo}/output/parser/csjn_casos.csv', encoding='utf-8'))}
# fallos tocados por otras lecturas
otras = set()
for f in glob.glob(f'{repo}/output/validacion/*.csv') + glob.glob(f'{repo}/scripts/validacion/*.csv') + glob.glob(f'{repo}/estadisticas/validacion/**/*.csv', recursive=True):
    rd = csv.DictReader(open(f, encoding='utf-8')); k = [x for x in (rd.fieldnames or []) if x in ('caso_id_canonico', 'caso_id')]
    if k: otras |= {r[k[0]] for r in rd}
def kappa(pairs):
    n = len(pairs)
    if n == 0: return None, None
    po = sum(a == b for a, b in pairs) / n
    ca = collections.Counter(a for a, _ in pairs); cb = collections.Counter(b for _, b in pairs)
    pe = sum(ca[x] * cb[x] for x in set(ca) | set(cb)) / n / n
    return po, (po - pe) / (1 - pe) if pe < 1 else 1.0
def ic(pairs, B=5000, seed=42):
    rnd = random.Random(seed); ks = []
    for _ in range(B):
        s = [pairs[rnd.randrange(len(pairs))] for _ in pairs]; k = kappa(s)[1]
        if k is not None: ks.append(k)
    ks.sort(); return ks[int(.025 * len(ks))], ks[int(.975 * len(ks)) - 1]
def gb(v): return {'recurrente_gana': 'gana', 'parcial': 'gana', 'reenvio_sin_resultado': 'gana', 'recurrente_pierde': 'pierde'}.get(v)
res = []; desac = []
def medir(nombre, ids, f_c, f_p, sub):
    pairs = []
    for i in ids:
        a, b = f_c(i), f_p(i)
        if a is None or b is None: continue
        pairs.append((a, b))
        if a != b and sub == 'todos': desac.append((nombre, i, a, b, C[i]['confianza'], C[i]['notas'][:200]))
    po, k = kappa(pairs); lo, hi = ic(pairs)
    res.append([nombre, sub, len(pairs), round(po, 3), round(k, 3), round(lo, 3), round(hi, 3), sum(a != b for a, b in pairs)])
    return pairs
for sub, ids in [('todos', list(C)), ('sin_otras_lecturas', [i for i in C if i not in otras])]:
    medir('es_revision_fondo', ids, lambda i: C[i]['es_revision_fondo'], lambda i: P[i]['es_revision_fondo'], sub)
    medir('es_revision_fondo_criterio_gold_M20', ids, lambda i: 'no' if C[i]['es_originaria'] == 'si' else C[i]['es_revision_fondo'],
          lambda i: 'no' if K[i]['is_originaria'] == '1' else P[i]['es_revision_fondo'], sub)
    both = [i for i in ids if C[i]['es_revision_fondo'] == 'si' and P[i]['es_revision_fondo'] == 'si']
    medir('disposicion', both, lambda i: C[i]['disposicion'] or None, lambda i: P[i]['disposicion'], sub)
    medir('reenvia', both, lambda i: C[i]['reenvia'] or None, lambda i: P[i]['reenvia'], sub)
    medir('parte_ganadora', both, lambda i: gb(C[i]['parte_ganadora']), lambda i: gb(P[i]['parte_ganadora']), sub)
w = csv.writer(open(out, 'w', encoding='utf-8', newline=''))
w.writerow(['variable', 'subconjunto', 'n', 'acuerdo', 'kappa', 'ic_inf', 'ic_sup', 'desacuerdos']); w.writerows(res)
for r in res: print(r)
d = csv.writer(open(out.replace('.csv', '_desacuerdos.csv'), 'w', encoding='utf-8', newline=''))
d.writerow(['variable', 'caso_id', 'codificador', 'programa', 'confianza', 'notas']); d.writerows(desac)
print('otras lecturas en la muestra', sum(i in otras for i in C))
