"""sortear_paginas.py 0.1 (H298). Sortea las 30 páginas por década, y tres de reserva, entre los .md con OCR.

Uso, desde la raíz del repo: python estadisticas/validacion/ocr_acordadas/sortear_paginas.py . muestra.csv
Quedan afuera las 30 acordadas de la muestra de H295-03 y 155224, cuyo .md se había visto al abrir la sesión.
"""
import csv,random,re,collections as C,sys
R,SALIDA=sys.argv[1:3]
H295="155662 155654 155542 155576 155159 155453 155162 155092 154999 154916 154883 154562 154967 154435 154363 153743 154298 154050 154144 153596 4713 153595 17745 95512 86073 101643 104127 127301 126058 145382".split()
VISTAS=["155224"]  # leída al abrir la sesión
SEM=20261230
q={'1960':4,'1970':5,'1980':5,'1990':5,'2000':4,'2010':4,'2020':3}
g=C.defaultdict(list)
for x in csv.DictReader(open(R+'/output/externos/acordadas/csjn_acordadas.csv',encoding='utf-8-sig')):
    if x['tiene_md']!='1' or x['metodo']!='ocr' or x['id'] in H295+VISTAS: continue
    t=open(f"{R}/output/externos/acordadas/md/{x['id']}.md",encoding='utf-8').read()
    for p in re.findall(r'<!-- página (\d+) -->',t): g[x['anio'][:3]+'0'].append((int(x['id']),int(p),x['numero'],x['anio'],x['confianza_ocr']))
rnd=random.Random(SEM)
w=csv.writer(open(SALIDA,'w',newline='',encoding='utf-8'),lineterminator='\n');w.writerow('decada orden id pagina numero anio confianza_doc'.split())
for d in sorted(g):
    L=sorted(g[d]);rnd.shuffle(L);s=set();k=0
    for f in L:
        if f[0] in s: continue
        s.add(f[0]);k+=1
        w.writerow([d,k if k<=q[d] else f'reserva{k-q[d]}',*f])
        if k==q[d]+3: break
