"""respaldar.py — copia comprimida de la carpeta del proyecto en otro disco (Google Drive), para correr una vez por día

Hace dos cosas en la carpeta de destino:

  trabajo/corpus-csjn_AAAA-MM-DD_HHMM.zip   el proyecto sin las descargas crudas. Uno nuevo por corrida; quedan los
                                            últimos --conservar (7) y se borran los anteriores, solo los de esta forma.
  descargas/<carpeta>/<archivo>.zst         las descargas crudas de sjconsulta, comprimidas una por una. Se copia solo
                                            lo nuevo o lo que cambió desde la última vez; de acá no se borra nada.

Las descargas van en zstd con ventana de 128 MB y no en zip. Cada sumario trae adentro el PDF del fallo, repetido una
vez por sumario, y el zip solo ve repeticiones a 32 KB de distancia (H249: en diez meses, 3.612 MB de PDF son 158 MB sin
las repeticiones). Pide Python 3.14, que trae zstd. Para recuperar un archivo:
  python scripts/auxiliares/respaldar.py --recuperar ARCHIVO.zst    lo deja descomprimido al lado; no pisa uno que exista

Cada archivo se arma en una carpeta temporal del disco local, se verifica entero y recién ahí se copia. Así el programa de
Drive nunca ve un archivo a medio escribir, y el .git nunca queda dentro de una carpeta sincronizada.

No copia: .git (está en GitHub; lo que falte confirmar va igual, porque van los archivos), .env (tiene claves), los
temporales y casos_sjconsulta_funcionarial.csv. Las descargas crudas sí pueden traer nombres de quienes cargan las
fichas: el destino tiene que ser una carpeta privada.

No modifica nada del proyecto. Se puede correr con una descarga en curso: un archivo crudo escrito hace menos de diez
minutos queda para la próxima.

Uso, desde la raíz del repo:
  python scripts/auxiliares/respaldar.py --destino "G:\\My Drive\\Respaldos corpus-csjn" [--conservar 7]
"""
__version__ = "0.3"  # H249: Drive informa tarde el tamaño de lo recién copiado, se le da hasta un minuto (la 0.2 daba por incompleto un zip sano). 0.2: descargas en zstd de ventana larga (la 0.1 las hacía zip y no aprovechaba los PDF repetidos); --recuperar
import argparse, hashlib, os, re, shutil, sys, tempfile, time, zipfile
from datetime import datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

try:
    from compression import zstd  # Python 3.14
except ImportError:
    zstd = None

RAIZ = Path(__file__).resolve().parents[2]
CRUDAS = [Path("scripts/diagnostico/sjconsulta_v04"), Path("scripts/diagnostico/sjconsulta_historico")]
CARPETAS_FUERA = {".git", "__pycache__", ".tmp.driveupload", ".tmp.drivedownload", "_tmp_candados"}
ARCHIVOS_FUERA = {".env", "casos_sjconsulta_funcionarial.csv"}
RECIENTE = 600  # segundos
TROZO = 8 << 20
ESPERA = 60  # segundos que se le dan a Drive para informar el tamaño de lo copiado
FORMA = re.compile(r"corpus-csjn_\d{4}-\d{2}-\d{2}_\d{4}\.zip")


def archivos(base, omitir=()):
    for d, subs, nombres in os.walk(base):
        rel = Path(d).relative_to(RAIZ)
        subs[:] = sorted(s for s in subs if s not in CARPETAS_FUERA and rel / s not in omitir)
        for n in sorted(nombres):
            if n not in ARCHIVOS_FUERA:
                yield rel / n


def copiar(local, destino):
    """Copia y comprueba el tamaño. Google Drive puede tardar en informarlo, así que se vuelve a mirar."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(local, destino)
    tam, limite = local.stat().st_size, time.monotonic() + ESPERA
    while (visto := destino.stat().st_size) != tam:
        if time.monotonic() > limite:
            raise OSError(f"la copia quedó en {visto} bytes de {tam}")
        time.sleep(1)
    local.unlink()
    return tam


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
    return n, copiar(local, destino), fallidos


def huella(f):
    h = hashlib.sha256()
    while b := f.read(TROZO):
        h.update(b)
    return h.digest()


def comprimir_cruda(origen, destino, tmp):
    """Comprime con zstd en tmp, comprueba que se recupera idéntico y lo copia. Devuelve los bytes que ocupa."""
    P = zstd.CompressionParameter
    opciones = {P.compression_level: 6, P.window_log: 27, P.enable_long_distance_matching: 1, P.checksum_flag: 1}
    local = Path(tmp) / destino.name
    with open(origen, "rb") as e, zstd.open(local, "wb", options=opciones) as s:
        shutil.copyfileobj(e, s, TROZO)
    with open(origen, "rb") as e, zstd.open(local, "rb") as s:
        if huella(e) != huella(s):
            raise OSError("no se recupera idéntico (¿cambió mientras se copiaba?)")
    return copiar(local, destino)


def recuperar(ruta):
    salida = ruta.with_suffix("")
    if ruta.suffix != ".zst":
        raise SystemExit("[FAIL] --recuperar espera un archivo .zst")
    with zstd.open(ruta, "rb") as e, open(salida, "xb") as s:
        shutil.copyfileobj(e, s, TROZO)
    print(f"[PASS] {salida}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--destino", type=Path)
    ap.add_argument("--recuperar", type=Path)
    ap.add_argument("--conservar", type=int, default=7)
    a = ap.parse_args()
    if zstd is None:
        raise SystemExit("[FAIL] hace falta Python 3.14 o posterior")
    if a.recuperar:
        return recuperar(a.recuperar)
    if not a.destino:
        ap.error("falta --destino")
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
        try:
            n, tam, f = comprimir(archivos(RAIZ, CRUDAS), z, tmp)
        except OSError as e:
            raise SystemExit(f"[FAIL] {z}: {e}")
        fallidos += f
        print(f"Trabajo: {n} archivos, {tam / 1e6:.0f} MB, {z.name}")

        nuevos = iguales = recientes = total = leido = 0
        for base in CRUDAS:
            for r in archivos(RAIZ / base):
                origen, copia = RAIZ / r, dest / "descargas" / r.relative_to("scripts/diagnostico")
                copia = copia.with_name(copia.name + ".zst")
                mtime = origen.stat().st_mtime
                if copia.exists() and copia.stat().st_mtime >= mtime:
                    iguales += 1
                elif time.time() - mtime < RECIENTE:
                    recientes += 1
                else:
                    try:
                        tam = comprimir_cruda(origen, copia, tmp)
                    except OSError as e:
                        fallidos.append(f"{r}: {e}")
                        continue
                    nuevos, total, leido = nuevos + 1, total + tam, leido + origen.stat().st_size
                    if nuevos % 25 == 0:
                        print(f"  descargas: {nuevos} copiadas", flush=True)
        print(f"Descargas: {nuevos} nuevas ({leido / 1e6:.0f} MB que ocupan {total / 1e6:.0f}), {iguales} ya estaban, "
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
