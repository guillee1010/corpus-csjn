#!/usr/bin/env python3
"""Sorteo de la muestra fresca para la validación ciega de M20/M19.
Lee de csjn_casos.csv solo caso_id_canonico y tipo_entrada. Excluye el frame M20 (300)
y el Marco A de muestra_clave_v18.15 (308 en la unión). Muestreo simple al azar."""
import csv, random, sys, hashlib, platform
repo, out, n, seed = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
fal = sorted(r['caso_id_canonico'] for r in csv.DictReader(open(f'{repo}/output/parser/csjn_casos.csv', encoding='utf-8')) if r['tipo_entrada'] == 'fallo')
g300 = {r['caso_id_canonico'] for r in csv.DictReader(open(f'{repo}/scripts/validacion/M20_clave_parser_n300.csv', encoding='utf-8'))}
mA = {r['caso_id_canonico'] for r in csv.DictReader(open(f'{repo}/estadisticas/validacion/ground_truth/muestra_clave_v18.15.csv', encoding='utf-8')) if r['marco'] == 'A'}
excl = g300 | mA
marco = [i for i in fal if i not in excl]
muestra = random.Random(seed).sample(marco, n)
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['orden', 'caso_id_canonico'])
    for k, i in enumerate(muestra, 1): w.writerow([k, i])
print(f'python {platform.python_version()} | fallos {len(fal)} | excluidos {len(excl)} (de ellos fallos {len(set(fal)&excl)}) | marco {len(marco)} | n {n} | semilla {seed}')
print('sha256 marco', hashlib.sha256('\n'.join(marco).encode()).hexdigest())
