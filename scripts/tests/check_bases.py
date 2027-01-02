#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_bases.py — las dos bases listas para usar son iguales a la unión de los otros CSV (H317, D51). Solo lectura.

Compara csjn_base_por_caso.csv y csjn_base_por_juez.csv, celda por celda, con los archivos de donde salen, tal como están
en el disco. No usa el código de construir_bases.py, así un error de ese script no pasa inadvertido.

Qué columnas tienen que estar lo dicen los encabezados de los archivos de origen y no una lista. Si un archivo de origen
suma, pierde o cambia de nombre una columna y las bases no se volvieron a construir, falla.

Falla si
  - falta o sobra una columna en alguna de las dos, o está repetida;
  - `outcome` o `texto_voto` están en alguna (D47, D49);
  - las filas no son las de los fallos de csjn_casos.csv (por caso) o las de csjn_casos_votos.csv (por juez), en ese orden;
  - una celda es distinta de la del archivo de origen. La de un fallo que no está en csjn_casos_inconstitucionalidad.csv
    tiene que estar vacía;
  - una columna que está en dos archivos de origen trae valores distintos;
  - el capítulo 2 del CODEBOOK dice otra cantidad de filas o de columnas.

Uso, desde la raíz del repo:
  python scripts/tests/check_bases.py [--carpeta output/parser] [--codebook CODEBOOK.md]

Exit 0 = iguales   |   Exit 1 = alguna diferencia
"""
__version__ = "0.1"  # H317
import argparse, csv, re, sys
from pathlib import Path

try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
CLAVE = "caso_id_canonico"
CASOS, VOTOS, INCONST = "csjn_casos.csv", "csjn_casos_votos.csv", "csjn_casos_inconstitucionalidad.csv"
# Los archivos que forman la base por caso (D46, D48). Las columnas salen de sus encabezados.
ORIGENES = [CASOS, "csjn_casos_recursos.csv", "csjn_casos_materia.csv", "csjn_casos_partes.csv",
            "csjn_casos_dictamen.csv", "csjn_casos_arbitrariedad.csv", INCONST]
AFUERA = {"outcome", "texto_voto"}
MAX_EJEMPLOS = 5


def leer(ruta):
    with open(ruta, encoding="utf-8", newline="") as f:
        filas = list(csv.reader(f))
    return filas[0], filas[1:]


def comparar(nombre, base, claves, origenes):
    """Diferencias entre una base y sus orígenes. claves: la fila esperada de cada renglón, en orden. origenes: lista de
    (archivo, encabezado, {clave: fila}, clave de la fila esperada que usa ese archivo)."""
    encabezado, filas = base
    fallas = []
    esperadas = {c for _, h, _, _ in origenes for c in h} - AFUERA
    for que, cols in (("falta", esperadas - set(encabezado)), ("sobra", set(encabezado) - esperadas),
                      ("está repetida", {c for c in encabezado if encabezado.count(c) > 1})):
        for c in sorted(cols):
            de = [a for a, h, _, _ in origenes if c in h]
            fallas.append(f"{nombre}: {que} la columna `{c}`" + (f" (está en {', '.join(de)})" if de else ""))
    if len(filas) != len(claves):
        fallas.append(f"{nombre}: tiene {len(filas)} filas y tendría que tener {len(claves)}")
    for archivo, h, por_clave, clave_de in origenes:
        pares = [(c, encabezado.index(c), h.index(c)) for c in h if c in encabezado and c not in AFUERA]
        distintas, ejemplos = 0, []
        for fila, clave in zip(filas, claves):
            origen = por_clave.get(clave_de(clave))
            for c, i, j in pares:
                # fallo que no está en el archivo de origen: la celda va vacía, salvo la que lo identifica
                debe = origen[j] if origen is not None else (clave[0] if c == CLAVE else "")
                if fila[i] != debe:
                    distintas += 1
                    if len(ejemplos) < MAX_EJEMPLOS:
                        ejemplos.append(f"      {' · '.join(clave)} · `{c}`: dice “{fila[i][:80]}” y {archivo} dice “{debe[:80]}”")
        if distintas:
            fallas.append(f"{nombre}: {distintas} celda(s) distintas de {archivo}\n" + "\n".join(ejemplos))
    return fallas


def segun_codebook(ruta, nombre):
    """(filas, columnas) que dice la tabla de archivos del CODEBOOK, o None."""
    m = re.search(rf"^\|\s*`{re.escape(nombre)}`\s*\|[^|]*\|\s*([\d,]+)\s*\|\s*(\d+)\s*\|", ruta.read_text(encoding="utf-8"), re.M)
    return (int(m.group(1).replace(",", "")), int(m.group(2))) if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--carpeta", type=Path, default=RAIZ / "output" / "parser")
    ap.add_argument("--codebook", type=Path, default=RAIZ / "CODEBOOK.md")
    a = ap.parse_args()
    nombres = ["csjn_base_por_caso.csv", "csjn_base_por_juez.csv"]
    faltan = [n for n in [*ORIGENES, VOTOS, *nombres] if not (a.carpeta / n).exists()]
    if faltan:
        print(f"[FAIL] no están en {a.carpeta}: {', '.join(faltan)}")
        return 1

    fallas, del_caso = [], []
    for nombre in ORIGENES:
        h, filas = leer(a.carpeta / nombre)
        k = h.index(CLAVE)
        por_caso = {f[k]: f for f in filas}
        if len(por_caso) != len(filas):
            fallas.append(f"{nombre}: hay casos con más de una fila")
        del_caso.append((nombre, h, por_caso, lambda clave: clave[0]))
    h_casos, casos = del_caso[0][1], del_caso[0][2]
    fallos = [(c,) for c, f in casos.items() if f[h_casos.index("tipo_entrada")] == "fallo"]
    for nombre, _, por_caso, _ in del_caso:
        sin_fila = sum(c not in por_caso for c, in fallos)
        if sin_fila and nombre != INCONST:
            fallas.append(f"{nombre}: le faltan {sin_fila} fallos de {CASOS}")

    h, filas = leer(a.carpeta / VOTOS)
    k, j = h.index(CLAVE), h.index("juez")
    votos = [(f[k], f[j]) for f in filas]
    por_juez = dict(zip(votos, filas))
    if len(por_juez) != len(filas):
        fallas.append(f"{VOTOS}: hay jueces repetidos en un fallo")
    del_juez = [(VOTOS, h, por_juez, lambda clave: clave), *del_caso]

    for nombre, claves, origenes in zip(nombres, (fallos, votos), (del_caso, del_juez)):
        base = leer(a.carpeta / nombre)
        propias = comparar(nombre, base, claves, origenes)
        tamano = (len(base[1]), len(base[0]))
        dice = segun_codebook(a.codebook, nombre)
        if dice != tamano:
            propias.append(f"{nombre}: tiene {tamano[0]} filas y {tamano[1]} columnas, y el CODEBOOK (capítulo 2) "
                           + (f"dice {dice[0]} y {dice[1]}" if dice else "no lo nombra"))
        fallas += propias
        print(f"  {nombre}: {tamano[0]} filas, {tamano[1]} columnas, {len(propias)} diferencia(s)")

    print(f"\ncheck_bases v{__version__}")
    if fallas:
        print("\n".join(f"  - {f}" for f in fallas))
        print("[FAIL] las bases no son iguales a la unión. Si cambió un archivo de origen, volver a construirlas:\n"
              "       python scripts/pipeline/construir_bases.py\n"
              "       Si lo que no coincide es el CODEBOOK, corregir su capítulo 2.")
        return 1
    print("[CLEAN] las dos bases son iguales, celda por celda, a los archivos de donde salen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
