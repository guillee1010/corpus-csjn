"""check_votos_embebidos.py — votos dichos dentro del voto común: cada uno con su lectura (B179, H252)

Un juez puede votar dentro de la opinión que firman todos, sin aclaración en la firma ni voto aparte con título:
se remite a su disidencia, funda aparte un punto, deja a salvo su opinión. Esos votos no tienen `texto_voto`.
La lectura de los conocidos está en output/validacion/votos_embebidos.csv, una fila por juez.

Lista lo que el parser encuentra y la tabla no tiene:
  - filas de csjn_casos_votos.csv con `remision_en_texto` que no están en la tabla;
  - fallos con `voting_pattern` = por_mayoria que no están en la tabla.
Los falsos positivos ya leídos (la remisión es de otro fallo, citado) van en NO_SON.
Avisa también si la tabla trae una `posicion_publicada` distinta de la del dataset. Sale con código 1 si hay algo para leer.
Correr al sumar un tomo. No encuentra las formas que el parser no copia (un juez que funda aparte un punto): esas
se buscaron leyendo las oraciones que nombran a un firmante.

Uso: python scripts/validacion/check_votos_embebidos.py
"""
__version__ = "0.1"  # H252
import csv, sys
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
csv.field_size_limit(2**31 - 1)

RAIZ = Path(__file__).resolve().parents[2]
TABLA = RAIZ / "output" / "validacion" / "votos_embebidos.csv"
NO_SON = {"329_p318": "la remisión es de los jueces en Martínez Areco (328:3741), citado en el considerando 4"}


def _filas(path):
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main():
    tabla = {(r["caso_id_canonico"], r["juez"]): r for r in _filas(TABLA)}
    fallos = {c for c, _ in tabla}
    votos = _filas(RAIZ / "output" / "parser" / "csjn_casos_votos.csv")
    casos = _filas(RAIZ / "output" / "parser" / "csjn_casos.csv")
    pub = {(v["caso_id_canonico"], v["juez"]): v["posicion"] for v in votos}
    leer = [f"{v['caso_id_canonico']} | {v['juez']} · {v['remision_en_texto'][:120]}" for v in votos
            if v["remision_en_texto"] and v["caso_id_canonico"] not in NO_SON
            and (v["caso_id_canonico"], v["juez"]) not in tabla]
    leer += [f"{c['caso_id_canonico']} · por_mayoria" for c in casos
             if c["voting_pattern"] == "por_mayoria" and c["caso_id_canonico"] not in fallos]
    viejas = [f"{c} | {j} · tabla '{r['posicion_publicada']}' · dataset '{pub.get((c, j), 'no está')}'"
              for (c, j), r in tabla.items() if pub.get((c, j)) != r["posicion_publicada"]]
    print(f"[votos embebidos] {len(tabla)} posiciones en {len(fallos)} fallos · sin leer {len(leer)} · tabla desactualizada {len(viejas)}")
    for x in leer: print("  sin leer:", x)
    for x in viejas: print("  desactualizada:", x)
    return 1 if leer or viejas else 0


if __name__ == "__main__":
    sys.exit(main())
