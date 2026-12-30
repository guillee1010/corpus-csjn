"""tabla_temas_acordadas.py — un tema por acordada, según las palabras del resumen

El sitio de la Corte no carga el tema de las acordadas, solo un resumen. Este script lo compara con los patrones de
_meta/acordadas/temas.csv, en el orden de la tabla, y gana el primero que coincide. Si no coincide ninguno, el tema es
Otros, que junta las de asunto suelto y las que el resumen no permite ubicar (por ejemplo, las que solo dicen que
modifican otra acordada). Los patrones se comparan sin tildes ni mayúsculas.

    python scripts/analisis/tabla_temas_acordadas.py          arma output/externos/acordadas/csjn_acordadas_temas.csv
    python scripts/analisis/tabla_temas_acordadas.py medir    compara el resultado con la muestra leída

La tabla tiene una fila por acordada (parte = acordada, sin los anexos ni las repetidas) con `id`, `anio`, `numero` y
`tema`. Cuando `observacion` dice que el resumen del sitio no corresponde, se usa lo que dice la observación.
No modifica csjn_acordadas.csv.
"""
__version__ = "0.1"  # H304: primera versión
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabla_acordadas_csjn import SALIDA, leer_csv  # noqa: E402
from tabla_acuerdos_sjconsulta import escribir  # noqa: E402

ACORDADAS = SALIDA / "csjn_acordadas.csv"
TEMAS = SALIDA / "csjn_acordadas_temas.csv"
PATRONES = RAIZ / "_meta" / "acordadas" / "temas.csv"
MUESTRA = RAIZ / "estadisticas" / "validacion" / "temas_acordadas" / "muestra.csv"
COLUMNAS = ["id", "anio", "numero", "tema"]
OTROS = "Otros"
RE_NO_CORRESPONDE = re.compile(r"^El resumen del sitio no corresponde.*?La acordada ")


def normalizar(texto):
    """Minúsculas, sin tildes y con un solo espacio entre palabras."""
    sin_tildes = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return " ".join(sin_tildes.lower().split())


def leer_patrones(ruta=PATRONES):
    """[(tema, patrón compilado)] en el orden en que se prueban."""
    return [(f["tema"], re.compile(f["patron"])) for f in sorted(leer_csv(ruta), key=lambda f: int(f["orden"]))]


def tema(texto, patrones):
    texto = normalizar(texto)
    return next((t for t, p in patrones if p.search(texto)), OTROS)


def texto_de(fila):
    """El resumen del sitio, o la observación si dice que ese resumen es de otra acordada."""
    m = RE_NO_CORRESPONDE.match(fila["observacion"])
    return fila["observacion"][m.end():] if m else fila["resumen"]


def armar(acordadas, patrones):
    return [{**{c: f[c] for c in COLUMNAS[:3]}, "tema": tema(texto_de(f), patrones)}
            for f in acordadas if f["parte"] == "acordada"]


def medir(muestra, filas):
    """(aciertos, total, [(id, leído, programa)]) de la muestra contra la tabla."""
    programa = {f["id"]: f["tema"] for f in filas}
    malos = [(m["id"], m["tema_leido"], programa[m["id"]]) for m in muestra if m["tema_leido"] != programa[m["id"]]]
    return len(muestra) - len(malos), len(muestra), malos


def main():
    que = sys.argv[1] if len(sys.argv) > 1 else "tabla"
    if que not in ("tabla", "medir"): sys.exit(f"No conozco {que!r}. Se usa sin nada o con medir.")
    acordadas = leer_csv(ACORDADAS)
    print(f"tabla_temas_acordadas v{__version__} · lee {ACORDADAS.name} y {PATRONES.name}\n")
    if que == "tabla":
        filas = armar(acordadas, leer_patrones())
        escribir(TEMAS, COLUMNAS, filas, "escribiendo la tabla")
        print(f"\n{len(filas)} acordadas")
        for t, n in Counter(f["tema"] for f in filas).most_common(): print(f"  {n:5} · {100 * n / len(filas):4.1f} % · {t}")
        return
    bien, total, malos = medir(leer_csv(MUESTRA), leer_csv(TEMAS))
    resumen = {f["id"]: f["resumen"] for f in acordadas}
    print(f"Coinciden {bien} de {total} ({100 * bien / total:.1f} %)\n")
    for i, leido, programa in malos: print(f"  {i} · leído: {leido} · programa: {programa} · {resumen[i][:90]}")


if __name__ == "__main__":
    main()
