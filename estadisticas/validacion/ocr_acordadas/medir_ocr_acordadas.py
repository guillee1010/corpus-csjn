"""medir_ocr_acordadas.py 0.1 (H298). Mide los caracteres y las palabras mal leídos en los .md de las acordadas.

Uso: python medir_ocr_acordadas.py <referencia> <md> <muestra.csv> <paginas_por_decada.csv> <salida>
Pide rapidfuzz.

Compara cada transcripción de la referencia (<id>_p<página>.txt) con la misma página de <id>.md.
Marcas de la referencia:
  {texto}               escrito a mano dentro de un renglón
  S| texto              sello con el nombre y el cargo del firmante, o firma digital
  L| texto              membrete impreso en letra cursiva
  [cuadro] [/cuadro]    cuadro
  [firma] [sello] [relleno]   firma, sello redondo o renglón de barras: no se transcriben; lo que el
                        OCR haya puesto ahí se cuenta aparte, como ruido
Estricto y flexible son los de medir_kraken.py (H280). Estricto: NFC, espacios simples, sin el guión de
corte. Flexible: además minúsculas, sin tildes y sin puntuación. En los dos valen como iguales º y °,
las comillas curvas y rectas y los guiones largo y corto, y no cuentan los renglones en blanco (____).
Además, sin mirar el orden (un renglón bien leído y puesto en otro lugar no es un error): palabras de
cuatro letras o más, números y ordinales (1º) del texto a máquina que no aparecen en la página del .md.
"""
__version__ = "0.1"
import collections as C, csv, os, random, re, sys, unicodedata
from rapidfuzz.distance import Levenshtein

N = '\ue000'  # marca de firma, sello o relleno
IGUAL = str.maketrans({'º': '°', '“': '"', '”': '"', '’': "'", '‘': "'", '–': '-', '—': '-'})

def estricto(s):
    s = unicodedata.normalize('NFC', s).translate(IGUAL)
    s = re.sub(r'_{2,}', ' ', s)
    s = re.sub(r'[-¬=]+\s*$', '', s.strip())
    return re.sub(r'\s+', ' ', s).strip()

def flexible(s):
    s = unicodedata.normalize('NFD', estricto(s).lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = ''.join(c if c == N or c.isalnum() else ' ' for c in s)
    return re.sub(r'\s+', ' ', s).strip()

def leer_ref(ruta):
    """Lista de (texto, clase) en orden, por tramo."""
    tramos, cuadro = [], False
    for l in open(ruta, encoding='utf-8').read().splitlines():
        if l == '[cuadro]': cuadro = True
        elif l == '[/cuadro]': cuadro = False
        elif l in ('[firma]', '[sello]', '[relleno]'): tramos.append((N, 'N'))
        elif l[:3] in ('S| ', 'L| '): tramos.append((l[3:], l[0]))
        else:
            for k, p in enumerate(re.split(r'[{}]', l)):
                if p.strip(): tramos.append((p, 'H' if k % 2 else ('C' if cuadro else 'M')))
    return tramos

def pagina_md(ruta, n):
    t = open(ruta, encoding='utf-8').read()
    return re.split(r'<!-- página \d+ -->', t)[[int(x) for x in re.findall(r'<!-- página (\d+) -->', t)].index(n) + 1]

def contar(ref, clases, hip):
    """Errores por clase. Lo insertado se carga a la clase del vecino; pegado a una marca, es ruido."""
    err, tot = C.Counter(), C.Counter(c for c in clases if c != 'N')
    ops = Levenshtein.editops(ref, hip)
    for o in ops:
        if o.tag == 'insert':
            v = {clases[i] for i in (o.src_pos - 1, o.src_pos) if 0 <= i < len(clases)}
            c = next(k for k in 'NSLHCM' if k in v)
        else:
            c = clases[o.src_pos]
        err[c] += 1
    return err, tot, ops

def medir(tramos, hip, norma):
    ref, cl = [], []
    for t, c in tramos:
        t = N if c == 'N' else norma(t)
        if not t: continue
        if ref: ref.append(' '); cl.append(cl[-1] if cl[-1] != 'N' else c if c != 'N' else 'M')
        ref += t; cl += [c] * len(t)
    h = ' '.join(x for x in (norma(l) for l in hip.splitlines()) if x)
    ec, tc, _ = contar(''.join(ref), cl, h)
    pal, pc = [], []
    for t, c in tramos:
        for w in ([N] if c == 'N' else norma(t).split()): pal.append(w); pc.append(c)
    ew, tw, ops = contar(pal, pc, h.split())
    return ec, tc, ew, tw, ops, pal, pc, h.split()

def sin_orden(tramos, hip):
    """(faltan, hay) de palabras de cuatro letras o más, números y ordinales del texto a máquina."""
    busca = {'palabras4': (flexible, r'(?<!\S)[^\W\d_]{4,}(?!\S)'), 'numeros': (estricto, r'(?<![\d.,/])\d[\d.,/]*(?![\d°ª])'), 'ordinales': (estricto, r'\b\d+°')}
    res = {}
    for k, (f, p) in busca.items():
        j = lambda t: C.Counter(x.rstrip('.,/') for x in re.findall(p, t))
        a = C.Counter()
        for t, c in tramos:
            if c == 'M': a += j(f(t))
        res[k] = (sum((a - j(' '.join(f(l) for l in hip.splitlines()))).values()), sum(a.values()))
    return res

def pct(a, b): return '' if not b else round(100 * a / b, 2)

def main(ref, md, muestra, pesos, out):
    os.makedirs(out, exist_ok=True)
    M = [r for r in csv.DictReader(open(muestra, encoding='utf-8')) if r['orden'].isdigit()]
    W = {r['decada']: int(r['paginas']) for r in csv.DictReader(open(pesos, encoding='utf-8'))}
    filas, malas, mano = [], [], []
    for r in M:
        tr = leer_ref(f"{ref}/{r['id']}_p{r['pagina']}.txt"); hip = pagina_md(f"{md}/{r['id']}.md", int(r['pagina']))
        fila = {k: r[k] for k in ('decada', 'id', 'pagina', 'numero', 'anio', 'confianza_doc')}
        for nom, f in (('est', estricto), ('flex', flexible)):
            ec, tc, ew, tw, ops, pal, pc, hp = medir(tr, hip, f)
            for c in 'MHCLS':
                fila.update({f'{nom}_{c}_car': tc[c], f'{nom}_{c}_car_mal': ec[c], f'{nom}_{c}_pal': tw[c], f'{nom}_{c}_pal_mal': ew[c]})
            fila.update({f'{nom}_ruido_car': ec['N'], f'{nom}_ruido_pal': ew['N']})
            if nom == 'flex':
                for o in ops:
                    malas.append({'id': r['id'], 'pagina': r['pagina'], 'decada': r['decada'], 'que': {'replace': 'cambiada', 'delete': 'falta', 'insert': 'sobra'}[o.tag],
                                  'clase': pc[min(o.src_pos, len(pc) - 1)], 'referencia': '' if o.tag == 'insert' else pal[o.src_pos].replace(N, '[marca]'),
                                  'ocr': '' if o.tag == 'delete' else hp[o.dest_pos]})
                mal, k = {o.src_pos for o in ops}, 0
                for t, c in tr:
                    n = 1 if c == 'N' else len(f(t).split())
                    if c == 'H': mano.append({'id': r['id'], 'pagina': r['pagina'], 'decada': r['decada'], 'a_mano': t.strip(), 'bien': int(not mal & set(range(k, k + n)))})
                    k += n
        for k, (a, b) in sin_orden(tr, hip).items(): fila.update({f'{k}_faltan': a, k: b})
        filas.append(fila)
    def guardar(n, L):
        with open(f'{out}/{n}', 'w', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=list(L[0]), lineterminator='\n'); w.writeheader(); w.writerows(L)
    guardar('paginas.csv', filas); guardar('a_mano.csv', mano); guardar('palabras_mal_leidas.csv', malas)
    decs = sorted({f['decada'] for f in filas})
    def tasa(F, nom, cl, u, peso=None):
        a = b = 0
        for d in decs:
            G = [f for f in F if f['decada'] == d]
            if not G: continue
            k = W[d] / len(G) if peso else 1
            a += k * sum(f[f'{nom}_{c}_{u}_mal'] for f in G for c in cl); b += k * sum(f[f'{nom}_{c}_{u}'] for f in G for c in cl)
        return pct(a, b)
    res = []
    for d in decs + ['TODAS']:
        F = [f for f in filas if d in (f['decada'], 'TODAS')]
        for cl, nm in (('M', 'a máquina'), ('H', 'a mano'), ('C', 'cuadro'), ('L', 'membrete'), ('S', 'sello de firma'), ('MHCL', 'todo menos firmas')):
            n = sum(f[f'est_{c}_car'] for f in F for c in cl)
            if n: res.append({'decada': d, 'texto': nm, 'paginas': sum(any(f[f'est_{c}_car'] for c in cl) for f in F), 'caracteres': n, 'palabras': sum(f[f'est_{c}_pal'] for f in F for c in cl),
                              **{f'{x}_{y}': tasa(F, nom, cl, u) for nom, x in (('est', 'estricto'), ('flex', 'flexible')) for u, y in (('car', 'caracteres_mal'), ('pal', 'palabras_mal'))}})
    rnd = random.Random(20261230)
    for cl, nm in (('M', 'a máquina'), ('MHCL', 'todo menos firmas')):
        x = {'decada': 'PONDERADO', 'texto': nm, 'paginas': len(filas), 'caracteres': '', 'palabras': ''}
        for nom, a in (('est', 'estricto'), ('flex', 'flexible')):
            for u, y in (('car', 'caracteres_mal'), ('pal', 'palabras_mal')):
                B = sorted(tasa([f for d in decs for G in [[g for g in filas if g['decada'] == d]] for f in rnd.choices(G, k=len(G))], nom, cl, u, 1) for _ in range(2000))
                x[f'{a}_{y}'] = f"{tasa(filas, nom, cl, u, 1)} ({B[50]}–{B[1949]})"
        res.append(x)
    guardar('resumen.csv', res)
    for r in res: print(' | '.join(str(v) for v in r.values()))
    so = []
    for d in decs + ['TODAS']:
        F = [f for f in filas if d in (f['decada'], 'TODAS')]
        so.append({'decada': d, **{x: v for k in ('palabras4', 'numeros', 'ordinales') for x, v in ((k, sum(f[k] for f in F)), (f'{k}_faltan', sum(f[f'{k}_faltan'] for f in F)), (f'{k}_pct', pct(sum(f[f'{k}_faltan'] for f in F), sum(f[k] for f in F))))}})
    P = lambda G, k: pct(sum(W[d] / len(X) * sum(f[f'{k}_faltan'] for f in X) for d, X in G.items()), sum(W[d] / len(X) * sum(f[k] for f in X) for d, X in G.items()))
    G = {d: [f for f in filas if f['decada'] == d] for d in decs}
    B = sorted(P({d: rnd.choices(X, k=len(X)) for d, X in G.items()}, 'palabras4') for _ in range(2000))
    so.append({'decada': 'PONDERADO', 'palabras4_pct': f"{P(G, 'palabras4')} ({B[50]}–{B[1949]})"})
    so[-1] = {**dict.fromkeys(so[0], ''), **so[-1]}
    guardar('sin_orden.csv', so)
    for r in so: print(' | '.join(str(v) for v in r.values()))
    print('a mano, bien:', sum(x['bien'] for x in mano), 'de', len(mano), [x['a_mano'] for x in mano if x['bien']])
    print('ruido (car., pal.):', sum(f['est_ruido_car'] for f in filas), sum(f['est_ruido_pal'] for f in filas))

if __name__ == '__main__':
    main(*sys.argv[1:6])
