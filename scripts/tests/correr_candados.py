"""correr_candados.py — corre todos los candados del repo y resume PASS o FAIL. Solo lectura.

Junta en un comando los candados que se corren antes de cada commit. Cada uno sigue en su
script, con su versión, y se corre con el mismo comando que se usaba a mano. Este script no
reimplementa ninguno. Solo los llama en orden y mira su código de salida (0 = PASS).

La salida de cada candado (lo que imprime y los CSV que escribe) queda en
output/_tmp_candados/, que el .gitignore ya ignora (regla output/_tmp_*/), así que no aparece en
git status ni en check_allowlist_paths. La carpeta se vacía al empezar cada corrida.

Uso, desde la raíz del repo:
  python scripts/tests/correr_candados.py                    # todos
  python scripts/tests/correr_candados.py --sin regresion    # todos menos el lento (corre la cadena entera)
  python scripts/tests/correr_candados.py --solo doc,allowlist
  python scripts/tests/correr_candados.py --lista            # nombres y comandos, sin correr nada

Sale con 0 si todos dan PASS y con 1 si alguno falla; de los que fallan muestra el final de lo
que imprimieron. Un candado que no se corre por --solo o --sin no cuenta como PASS. El resumen
lo marca como no corrido.
"""
__version__ = "0.1"  # H244-09: primera versión, pedido del operador (un solo comando, partes opcionales, salidas en carpeta ignorada)

import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "output" / "_tmp_candados"
PY = sys.executable


def candados(out):
    """(nombre, descripción, comando). El orden es el de la corrida: primero los rápidos."""
    casos = "output/parser/csjn_casos.csv"
    return [
        ("allowlist", "rutas permitidas, lo agregado al commit",
         ["scripts/tests/check_allowlist_paths.py"]),
        ("allowlist_todo", "rutas permitidas, todo el repo",
         ["scripts/tests/check_allowlist_paths.py", "--all"]),
        ("append_only", "BITACORA y CHANGELOG solo suman líneas",
         ["scripts/tests/check_append_only_docs.py"]),
        ("version", "un script de la cadena que cambia sube su versión",
         ["scripts/tests/check_version_bump.py"]),
        ("deuda", "tablero de la deuda igual a lo generado",
         ["scripts/auxiliares/generar_tablero_deuda.py", "--check"]),
        ("manifiesto", "disco igual al sello",
         ["scripts/tests/gate_manifiesto.py"]),
        ("doc", "cifras de README, CODEBOOK, MAPA y Dataverse contra los datos",
         ["scripts/tests/check_documentacion.py"]),
        ("m55", "lista los fallos con 1 o 2 jueces (quórum); frena solo si csjn_casos no tiene 5.894 filas",
         ["scripts/validacion/check_m55_quorum.py", "--casos", casos,
          "--out", str(out / "m55.csv"), "--esperar-filas", "5894"]),
        ("m68", "encabezado de voto o disidencia × posiciones",
         ["scripts/validacion/validar_m68.py", "--baseline", "output/validacion/m68_pool_baseline.csv",
          "--out", str(out / "m68.csv")]),
        ("m68_juez", "lo mismo, juez por juez",
         ["scripts/validacion/validar_m68.py", "--por-juez",
          "--baseline", "output/validacion/m68_por_juez_baseline.csv", "--out", str(out / "m68j.csv")]),
        ("b206", "ningún fallo con la firma del fallo anterior",
         ["scripts/validacion/medir_b206.py", "--outputs", "output/parser", "--corpus", "corpus",
          "--out", str(out / "b206.csv"), "--esperar", "0"]),
        ("regresion", "corre la cadena entera y compara los diez CSV con el golden (lento)",
         ["scripts/tests/check_regresion.py"]),
    ]


def _nombres(texto, validos, opcion):
    if texto is None:
        return None
    pedidos = [n.strip() for n in texto.split(",") if n.strip()]
    malos = [n for n in pedidos if n not in validos]
    if malos:
        sys.exit(f"{opcion}: no hay candado llamado {', '.join(malos)}. Los nombres son: {', '.join(validos)}")
    return set(pedidos)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--solo", help="corre solo estos (nombres separados por coma)")
    ap.add_argument("--sin", help="corre todos menos estos (nombres separados por coma)")
    ap.add_argument("--lista", action="store_true", help="muestra nombres y comandos y sale")
    a = ap.parse_args(argv)
    if a.solo and a.sin:
        sys.exit("--solo y --sin no van juntos")

    todos = candados(SALIDA)
    validos = [n for n, _, _ in todos]
    if a.lista:
        for n, d, cmd in todos:
            print(f"{n:15} {d}\n{'':15} python {' '.join(cmd)}")
        return 0
    solo = _nombres(a.solo, validos, "--solo")
    sin = _nombres(a.sin, validos, "--sin") or set()

    if SALIDA.exists():
        shutil.rmtree(SALIDA)
    SALIDA.mkdir(parents=True)

    # En Windows, un hijo con la salida en un pipe escribe en cp1252 y falla con «κ» o «→»:
    # se le pide UTF-8, que es también como se lee acá.
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    print(f"correr_candados v{__version__} · salidas en {SALIDA.relative_to(RAIZ).as_posix()}/")
    filas = []
    for n, d, cmd in todos:
        if (solo is not None and n not in solo) or n in sin:
            filas.append((n, "NO CORRIDO", 0.0))
            continue
        t0 = time.monotonic()
        r = subprocess.run([PY, *cmd], cwd=RAIZ, env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        seg = time.monotonic() - t0
        log = SALIDA / f"{n}.log"
        log.write_text(f"$ python {' '.join(cmd)}\n\n{r.stdout}{r.stderr}", encoding="utf-8", newline="\n")
        estado = "PASS" if r.returncode == 0 else f"FAIL ({r.returncode})"
        filas.append((n, estado, seg))
        print(f"  {estado:10} {n:15} {seg:6.1f} s  {d}", flush=True)
        if r.returncode != 0:
            cola = (r.stdout + r.stderr).rstrip().splitlines()[-15:]
            print("\n".join(f"      | {l}" for l in cola))

    fallan = [n for n, e, _ in filas if e.startswith("FAIL")]
    no_corridos = [n for n, e, _ in filas if e == "NO CORRIDO"]
    print()
    if no_corridos:
        print(f"No corridos: {', '.join(no_corridos)}")
    if fallan:
        print(f"[FAIL] {len(fallan)} candado(s): {', '.join(fallan)}. Lo que imprimió cada uno está en {SALIDA.relative_to(RAIZ).as_posix()}/<nombre>.log")
        return 1
    print(f"[PASS] {len(filas) - len(no_corridos)} candado(s) corridos, todos en PASS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
