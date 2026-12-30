"""controlar_fechas.py 0.1 (H298). Busca acordadas cuyo .md no es el que declara el sitio.

Uso, desde la raíz del repo: python estadisticas/validacion/ocr_acordadas/controlar_fechas.py . > lista.txt
Pide rapidfuzz. No escribe nada en el repo. Imprime:
  - cuántas coinciden en mes y año con la fecha del sitio, leyendo la fórmula "a los ... días del mes de ..."
  - las que traen otro mes u otro año
  - las que casi no comparten palabras con el resumen del sitio
  - las que comparten más palabras con una acordada vecina que con la suya
Son listas para leer, no un resultado. La mayoría son errores del OCR o fechas de otra norma citada.
"""
__version__ = "0.1"
import collections as C, csv, math, re, sys, unicodedata as U
from rapidfuzz import fuzz
from rapidfuzz.distance import Levenshtein as L
B = sys.argv[1].rstrip('/') + '/output/externos/acordadas/'
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
UNI=dict(zip('uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte veintiuno veintidos veintitres veinticuatro veinticinco veintiseis'.split(),range(1,27)))
DEC=dict(zip('treinta cuarenta cincuenta sesenta setenta ochenta noventa'.split(),range(30,100,10)))
def norm(t):
    t=''.join(c for c in U.normalize('NFD',t.lower()) if not U.combining(c))
    t=re.sub(r'<!--.*?-->',' ',t);t=re.sub(r'(\w)[-¬]\s*/*\s*\n\s*(\w)',r'\1\2',t);t=re.sub(r'\s/+\s*\n',' ',t)
    return re.sub(r'\s+',' ',re.sub(r'[^\w/ ]',' ',t))
SW=set('para corte csjn acordada acordadas sobre entre desde hasta como designar designa designacion autoridades modifica establecer establece judicial suprema justicia nacion poder articulo'.split())
R=[r for r in csv.DictReader(open(B+'csjn_acordadas.csv',encoding='utf-8-sig')) if r['tiene_md']=='1']
cnt=C.Counter();cand=[];sinf=[];low=[]
def y_let(v):
    m=re.search(r'\bmil novecientos (\w+)(?: y (\w+))?',v)
    if m and m[1] in DEC: return 1900+DEC[m[1]]+(UNI.get(m[2],0) if m[2] else 0), bool(m[2]) and m[2] in UNI
    m=re.search(r'\bdos mil (\w+)',v)
    if m and m[1] in UNI: return 2000+UNI[m[1]],True
    m=re.search(r'\b(?:ano|de) ((?:19|20)\d\d)\b',v)
    if m: return int(m[1]),True
    return None,False
for r in R:
    t=norm(open(B+f"md/{r['id']}.md",encoding='utf-8').read().split('---',2)[2]);A,M=int(r['fecha'][:4]),int(r['fecha'][5:7])
    al=fuzz.partial_ratio_alignment('aires a los dias del mes de',t[:6000]);v=t[max(0,al.dest_start-5):al.dest_end+110]
    form=al.score>=70 and re.search(r'reunid|suscrib|acuerdo|sala|senor',v)
    W={w for w in norm(r['resumen']).split() if len(w)>4 and w not in SW and not w.isdigit()};P={w[:5] for w in t.split()};ov=sum(w[:5] in P for w in W)/len(W) if W else 1
    if ov<.3 and len(W)>=2: low.append((r['id'],f"{r['numero']}/{r['anio']}",round(ov,2),len(t.split()),r['confianza_ocr'],r['resumen'][:90]))
    if not form:
        firma=re.findall(r'fecha (20\d\d) (\d\d) \d\d',t)+[(a,m) for m,a in re.findall(r'fecha y hora \d\d (\d\d) (20\d\d)',t)]
        k='firma digital de la fecha' if any(int(a)==A and int(m) in (M,M%12+1) for a,m in firma) else 'año en el texto' if str(A) in t[:1500] or f'/{A%100:02d} ' in t[:300] else 'nada'
        cnt['sin fórmula: '+k]+=1
        if k=='nada': sinf.append((r['id'],f"{r['numero']}/{r['anio']}",r['parte'],round(ov,2),r['resumen'][:70]))
        continue
    ms=[w for w in re.findall(r'[a-z]+',v[20:75]) if min(L.distance(w,m) for m in MES+['setiembre'])<=(1 if len(w)>4 else 0)]
    mm=None
    if ms:
        x=min(MES+['setiembre'],key=lambda m:L.distance(ms[0],m));mm=9 if x=='setiembre' else MES.index(x)+1
    y,full=y_let(v)
    ym=y is not None and full and y!=A
    if mm and mm!=M or ym: cand.append((r['id'],f"{r['numero']}/{r['anio']}",r['fecha'],mm,y,round(ov,2),v[:150],r['resumen'][:80]))
    cnt['fórmula: '+('mes' if mm==M else 'mes DISTINTO' if mm else 'mes ilegible')+' / '+('año' if y==A else 'año DISTINTO' if ym else 'año ilegible')]+=1
for k,v in sorted(cnt.items()): print(v,k)
print('--- mes o año distinto del sitio',len(cand));[print(*c,sep=' | ') for c in cand]
print('--- resumen que no aparece',len(low));[print(*c,sep=' | ') for c in low]
print('--- sin ninguna prueba de fecha',len(sinf));[print(*c,sep=' | ') for c in sinf if c[3]<.5]
R.sort(key=lambda r:(int(r['anio']),int(re.sub(r'\D.*','',r['numero']) or 0)))
T=[{w[:6] for w in norm(open(B+f"md/{r['id']}.md",encoding='utf-8').read().split('---',2)[2]).split() if len(w)>3} for r in R]
Q=[{w[:6] for w in norm(r['resumen']).split() if len(w)>3} for r in R]
df=C.Counter(w for t in T for w in t);n=len(T);idf=lambda w:math.log(n/(1+df[w]))+.1
def s(q,t):
    d=sum(idf(w) for w in q); return sum(idf(w) for w in q if w in t)/d if d else 0
print('--- resumen más parecido al texto de una vecina')
for i,r in enumerate(R):
    if len(Q[i])<2: continue
    p=s(Q[i],T[i]);v=[(s(Q[i],T[j]),j) for j in range(max(0,i-4),min(n,i+5)) if j!=i]
    m,j=max(v)
    if m-p>.2 and m>=.45:
        print(r['id'],f"{r['numero']}/{r['anio']}",round(p,2),'| mejor',R[j]['id'],f"{R[j]['numero']}/{R[j]['anio']}",round(m,2),'| conf',r['confianza_ocr'],'|',r['resumen'][:90])
