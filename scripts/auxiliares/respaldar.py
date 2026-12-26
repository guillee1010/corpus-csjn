"""respaldar.py — copia comprimida de la carpeta del proyecto en otro disco (Google Drive), para correr una vez por día

Hace dos cosas en la carpeta de destino:

  trabajo/corpus-csjn_AAAA-MM-DD_HHMM.zip   el proyecto sin las descargas crudas. Uno nuevo por corrida; quedan los
                                            últimos --conservar (7) y se borran los anteriores, solo los de esta forma.
  descargas/<carpeta>/<archivo>.zip         las descargas crudas de sjconsulta, un zip por archivo. Se copia solo lo
                                            nuevo o lo que cambió desde la última vez; de acá no se borra nada.

Cada zip se arma en una carpeta temporal del disco local, se verifica entero y recién ahí se copia. Así el programa de
Drive nunca ve un zip a medio escribir, y el .git nunca queda dentro de una carpeta sincronizada.

No copia: .git (está en GitHub; lo que falte confirmar va igual, porque van los archivos), .env (tiene claves), los
temporales y casos_sjconsulta_funcionarial.csv. Las descargas crudas sí pueden traer nombres de quienes cargan las
fichas: el destino tiene que ser una carpeta privada.

No modifica nada del proyecto. Se puede correr con una descarga en curso: un archivo crudo escrito hace menos de diez
minutos queda para la próxima.

Uso, desde la raíz del repo:
  python scripts/auxiliares/respaldar.py --destino "G:\\My Drive\\Respaldos corpus-csjn" [--conservar 7]
"""
__version__ = "0.1"  # H249
import argparse, os, re, shutil, sys, tempfile, time, zipfile
from datetime import datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
CRUDAS = [Path("scripts/diagnostico/sjconsulta_v04"), Path("scripts/diagnostico/sjconsulta_historico")]
CARPETAS_FUERA = {".git", "__pycache__", ".tmp.driveupload", ".tmp.drivedownload", "_tmp_candados"}
ARCHIVOS_FUERA = {".env", "casos_sjconsulta_funcionarial.csv"}
RECIENTE = 600  # segundos
FORMA = re.compile(r"corpus-csjn_\d{4}-\d{2}-\d{2}_\d{4}\.zip")


def archivos(base, omitir=()):
    for d, subs, nombres in os.walk(base):
        rel = Path(d).relative_to(RAIZ)
        subs[:] = sorted(s for s in subs if s not in CARPETAS_FUERA and rel / s not in omitir)
        for n in sorted(nombres):
            if n not in ARCHIVOS_FUERA:
                yield rel / n


def comprimir(rutas, destino, tmp):
    """Arma el zip en tmp, lo verifica y lo copia. Devuelve (archivos, bytes, los que no se pudieron leer)."""
    local, fallidos, n = Path(tmp) / destino.name, [], 0
    with zipfile.ZipFile(local, "w", zipfile.ZIP_DEFLATED, compresslevel=6, strict_timestamps=False) as z:
        for r in rutas:
            try:
                z.writestr(zipfile.ZipInfo.from_file(RAIZ / r, r.as_posix(), strict_timestamps=False),
                           (RAIZ / r).read_bytes(), zipfile.ZIP_DEFLATED, 6)
                n += 1
            except OSError as e:
                fallidos.append(f"{r}: {e}")
    with zipfile.ZipFile(local) as z:
        malo = z.testzip()
    if malo:
        raise SystemExit(f"[FAIL] el zip salió dañado en {malo}; no se copió")
    tam = local.stat().st_size
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(local, destino)
    if destino.stat().st_size != tam:
        raise SystemExit(f"[FAIL] {destino} quedó incompleto")
    local.unlink()
    return n, tam, fallidos


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--destino", required=True, type=Path)
    ap.add_argument("--conservar", type=int, default=7)
    a = ap.parse_args()
    dest = a.destino.resolve()
    if dest == RAIZ or RAIZ in dest.parents:
        raise SystemExit("[FAIL] el destino no puede estar dentro del proyecto")
    if not dest.parent.is_dir():
        raise SystemExit(f"[FAIL] no existe {dest.parent}; ¿está abierto Google Drive?")
    if a.conservar < 1:
        raise SystemExit("[FAIL] --conservar tiene que ser 1 o más")

    fallidos = []
    with tempfile.TemporaryDirectory(prefix="respaldo_corpus_") as tmp:
        z = dest / "trabajo" / f"corpus-csjn_{datetime.now():%Y-%m-%d_%H%M}.zip"
        n, tam, f = comprimir(archivos(RAIZ, CRUDAS), z, tmp)
        fallidos += f
        print(f"Trabajo: {n} archivos, {tam / 1e6:.0f} MB, {z.name}")

        nuevos = iguales = recientes = total = 0
        for base in CRUDAS:
            for r in archivos(RAIZ / base):
                origen, copia = RAIZ / r, dest / "descargas" / r.relative_to("scripts/diagnostico")
                copia = copia.with_name(copia.name + ".zip")
                mtime = origen.stat().st_mtime
                if copia.exists() and copia.stat().st_mtime >= mtime:
                    iguales += 1
                elif time.time() - mtime < RECIENTE:
                    recientes += 1
                else:
                    n, tam, f = comprimir([r], copia, tmp)
                    fallidos += f
                    nuevos, total = nuevos + n, total + tam
                    if nuevos % 25 == 0:
                        print(f"  descargas: {nuevos} copiadas", flush=True)
        print(f"Descargas: {nuevos} nuevas ({total / 1e6:.0f} MB), {iguales} ya estaban, "
              f"{recientes} recién escritas quedan para la próxima")

    viejos = sorted(p for p in (dest / "trabajo").iterdir() if FORMA.fullmatch(p.name))[:-a.conservar]
    if not fallidos:
        for p in viejos:
            p.unlink()
    for x in fallidos:
        print("  sin copiar:", x)
    print(f"[{'FAIL' if fallidos else 'PASS'}] respaldo en {dest}")
    sys.exit(1 if fallidos else 0)


if __name__ == "__main__":
    main()
