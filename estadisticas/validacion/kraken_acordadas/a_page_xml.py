"""a_page_xml.py 0.1 (H280). Arma un PAGE XML por página con los renglones de la referencia, para ketos train y ketos test.

Uso: python a_page_xml.py <imagenes> <segmentacion> <referencia> <salida>
"""
__version__ = "0.1"
import json, sys, os
from xml.sax.saxutils import escape
from PIL import Image
nat, seg, ref, out = sys.argv[1:5]
for f in sorted(os.listdir(ref)):
    page = f[:-5]; r = json.load(open(os.path.join(ref, f))); sj = json.load(open(os.path.join(seg, page + '.json')))
    img = os.path.abspath(os.path.join(nat, page + '.png')); w, h = Image.open(img).size
    L = []
    for i, t in r.items():
        l = sj['lines'][int(i)]
        bl = ' '.join(f'{x},{y}' for x, y in l['baseline']); bd = ' '.join(f'{x},{y}' for x, y in l['boundary'])
        L.append(f'<TextLine id="l{i}"><Coords points="{bd}"/><Baseline points="{bl}"/><TextEquiv><Unicode>{escape(t)}</Unicode></TextEquiv></TextLine>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<PcGts xmlns="http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15">'
           f'<Metadata><Creator>x</Creator><Created>2026-12-28T00:00:00</Created><LastChange>2026-12-28T00:00:00</LastChange></Metadata>'
           f'<Page imageFilename="{img}" imageWidth="{w}" imageHeight="{h}"><TextRegion id="r0"><Coords points="0,0 {w},0 {w},{h} 0,{h}"/>'
           + ''.join(L) + '</TextRegion></Page></PcGts>')
    open(os.path.join(out, page + '.xml'), 'w').write(xml)
