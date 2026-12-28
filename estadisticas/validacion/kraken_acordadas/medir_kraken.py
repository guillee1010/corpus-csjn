"""medir_kraken.py 0.1 (H280). Mide CER y WER de modelos Kraken sobre los renglones de la referencia.

Uso: python medir_kraken.py <imagenes> <segmentacion> <referencia> <salida> modelo1.mlmodel ...
Pide kraken 7.3 y rapidfuzz 4.0.1, en un entorno aparte. Ver README.md de esta carpeta.
"""
__version__ = "0.1"
import json, sys, os, glob, time, unicodedata, re, csv
from PIL import Image
from kraken import rpred
from kraken.lib import models
from kraken.containers import Segmentation, BaselineLine
from rapidfuzz.distance import Levenshtein

def strict(s):
    s = unicodedata.normalize('NFC', s)
    s = re.sub(r'[-¬=]+\s*$', '', s.strip())
    return re.sub(r'\s+', ' ', s).strip()

def lenient(s):
    s = unicodedata.normalize('NFD', strict(s).lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'[^\w\s]|_', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

def main(nat, seg, ref, out, model_paths):
    os.makedirs(out, exist_ok=True)
    resumen = []
    for mp in model_paths:
        name = os.path.basename(mp).replace('.mlmodel', '')
        net = models.load_any(mp)
        tot = {'s': [0, 0, 0, 0], 'l': [0, 0, 0, 0]}  # err_c, len_c, err_w, len_w
        filas = []
        t0 = time.time()
        refs = sorted(glob.glob(os.path.join(ref, '*.json')))
        for k, rf in enumerate(refs, 1):
            page = os.path.basename(rf)[:-5]
            r = json.load(open(rf))
            sj = json.load(open(os.path.join(seg, page + '.json')))
            im = Image.open(os.path.join(nat, page + '.png'))
            lines = [BaselineLine(id=i, baseline=[tuple(p) for p in sj['lines'][int(i)]['baseline']],
                                  boundary=[tuple(p) for p in sj['lines'][int(i)]['boundary']]) for i in r]
            s = Segmentation(type='baselines', imagename=page, text_direction='horizontal-lr',
                             script_detection=False, lines=lines)
            pg = {'s': [0, 0, 0, 0], 'l': [0, 0, 0, 0]}
            for rec, i in zip(rpred.rpred(net, im, s), r):
                hyp = rec.prediction
                for key, f in (('s', strict), ('l', lenient)):
                    a, b = f(r[i]), f(hyp)
                    e = [Levenshtein.distance(a, b), len(a), Levenshtein.distance(a.split(), b.split()), len(a.split())]
                    for j in range(4):
                        pg[key][j] += e[j]; tot[key][j] += e[j]
                filas.append({'modelo': name, 'pagina': page, 'renglon': i, 'referencia': r[i], 'kraken': hyp,
                              'cer_estricto': round(Levenshtein.distance(strict(r[i]), strict(hyp)) / max(1, len(strict(r[i]))), 3)})
            el = time.time() - t0
            print(f'{name}: página {k}/{len(refs)} ({page}) CER {pg["s"][0]/pg["s"][1]:.1%} '
                  f'[{k/len(refs):.0%}, faltan ~{el/k*(len(refs)-k):.0f} s]', flush=True)
            resumen.append({'modelo': name, 'pagina': page, 'renglones': len(r),
                            'cer_estricto': round(pg['s'][0]/pg['s'][1], 4), 'wer_estricto': round(pg['s'][2]/pg['s'][3], 4),
                            'cer_flexible': round(pg['l'][0]/pg['l'][1], 4), 'wer_flexible': round(pg['l'][2]/pg['l'][3], 4)})
        resumen.append({'modelo': name, 'pagina': 'TOTAL', 'renglones': sum(len(json.load(open(x))) for x in refs),
                        'cer_estricto': round(tot['s'][0]/tot['s'][1], 4), 'wer_estricto': round(tot['s'][2]/tot['s'][3], 4),
                        'cer_flexible': round(tot['l'][0]/tot['l'][1], 4), 'wer_flexible': round(tot['l'][2]/tot['l'][3], 4)})
        with open(os.path.join(out, f'renglones_{name}.csv'), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
        with open(os.path.join(out, 'resumen.csv'), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(resumen[0])); w.writeheader(); w.writerows(resumen)
        print(f'== {name}: CER {tot["s"][0]/tot["s"][1]:.1%} WER {tot["s"][2]/tot["s"][3]:.1%} | '
              f'flexible CER {tot["l"][0]/tot["l"][1]:.1%} WER {tot["l"][2]/tot["l"][3]:.1%}', flush=True)

if __name__ == '__main__':
    main(*sys.argv[1:5], sys.argv[5:])
