"""convertir_acordadas.py — pasa a .md las acordadas bajadas con descargar_acordadas.py (las que se pueden leer)

Receta, elegida con la medición de medir_acordadas.py y las pruebas sobre la muestra (28/12/2026):
  texto propio    las que traen texto y ninguna imagen tapa la página (texto_nativo): el texto sale
                  directo del PDF con PyMuPDF, ordenado por posición en la página. No se usa la receta
                  de los tomos (pdf_to_md_v2.py), que en las acordadas parte los renglones.
  OCR             todas las demás (escaneos con o sin OCR de la Corte, texto dibujado): Tesseract en
                  castellano, modelo spa de tessdata_best, detección automática de la página (psm 3).
                  La página se lee a la resolución de su escaneo; si no hay escaneo, a 300 dpi.
                  El OCR que ya traen 402 escaneos no se usa: sale palabra por palabra y con el orden cambiado.
  sin .md         si la confianza media del OCR del archivo da menos de 55 o salen menos de 10 palabras.
                  En la muestra, las manuscritas dieron entre 31 y 48 y las escritas a máquina entre 61 y 95.
                  Se decide por archivo, no por año, y queda anotado en conversion.csv.
Versiones: las mejores al 28/12/2026, que no son las de los tomos. PyMuPDF 2.3 (los tomos siguen con
1.27.2.3, por eso va en un entorno aparte) y el modelo spa de tessdata_best con sha256 e2c1ffda…ab2c.
Tesseract: la última que haya para Windows (las pruebas se hicieron con 5.3.4; el modelo es el mismo).
El script anota en receta.json las versiones con que corrió y avisa si el modelo no es ese.

Uso, desde la raíz del repo, con el Python del entorno de las acordadas:
  python scripts/auxiliares/convertir_acordadas.py --tessdata C:\\ruta\\a\\tessdata_best
  python scripts/auxiliares/convertir_acordadas.py --limite 30     prueba con las primeras 30
Opciones: --entrada DIR (default scripts/diagnostico/acordadas/) · --salida DIR (default <entrada>/md/) ·
--tesseract RUTA (default el que esté en el PATH o C:\\Program Files\\Tesseract-OCR\\tesseract.exe) ·
--tessdata DIR (carpeta con spa.traineddata de tessdata_best) · --hilos N (default núcleos menos uno) ·
--umbral N (default 55) · --limite N.

Qué deja en la carpeta de salida (no va al repo):
  <id>.md          una por acordada legible: encabezado con id, año, número, tipo, fecha y método,
                   y el texto con una marca de página
  conversion.csv   una fila por archivo: método, páginas, palabras, confianza, estado y segundos;
                   también las que quedan sin .md y por qué
  receta.json      versiones de PyMuPDF, Tesseract y el modelo, umbral y fecha de cada corrida
Solo lee la carpeta de las acordadas. Muestra el avance (archivo, porcentaje, año, tiempo que falta) y
retoma: lo que ya está en conversion.csv no se vuelve a hacer. Un corte pierde a lo sumo los archivos en curso.
"""
__version__ = "0.1"  # 28/12/2026: primera versión, pedido del operador (pasar a .md las acordadas legibles con la mejor versión de cada herramienta)

import argparse, csv, hashlib, json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from descargar_acordadas import anio_de_fila, num, Avance  # noqa: E402
from medir_acordadas import medir_pdf  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
ENTRADA = RAIZ / "scripts" / "diagnostico" / "acordadas"
SHA_SPA_BEST = "e2c1ffdad8b30f26c45d4017a9183d3a7f9aa69e59918be4f88b126fac99ab2c"
TESS_WIN = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
CAMPOS = ["id", "archivo", "anio", "numero", "clase", "metodo", "paginas", "palabras", "confianza_media",
          "estado", "segundos", "error"]


def importar_pymupdf():
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError:
            sys.exit("[FATAL] falta PyMuPDF: instalá la versión de las acordadas (pip install PyMuPDF==2.3)")
    return fitz


def leer_indice(entrada):
    """id → la fila del listado tal cual vino."""
    res = {}
    p = entrada / "indice.jsonl"
    if p.exists():
        for linea in p.open(encoding="utf-8"):
            try:
                d = json.loads(linea)
            except Exception:
                continue
            if d.get("id"):
                res[str(d["id"])] = d.get("fila") or {}
    return res


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def escala(page):
    """Resolución a la que se lee la página: la de su escaneo más grande; si no hay, 300 dpi."""
    mejor = None
    for im in page.get_image_info():
        ancho = im["bbox"][2] - im["bbox"][0]
        if ancho > page.rect.width * 0.5 and (mejor is None or ancho > mejor[0]):
            mejor = (ancho, im["width"] / ancho if ancho else 0)
    s = mejor[1] if mejor and mejor[1] else 300 / 72
    return max(min(s, 400 / 72), 1.0)


def ocr_pagina(tess, tessdata, png):
    """Corre Tesseract y arma el texto por renglón y párrafo con su TSV. Devuelve (texto, confianzas)."""
    cmd = [str(tess), str(png), "-", "--tessdata-dir", str(tessdata), "-l", "spa", "--psm", "3",
           "-c", "tessedit_create_tsv=1"]
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if r.returncode != 0:
        raise RuntimeError(f"tesseract terminó con {r.returncode}: {r.stderr.strip()[:200]}")
    renglones, confs, clave_ant, par_ant = [], [], None, None
    for linea in r.stdout.splitlines()[1:]:
        c = linea.split("\t")
        if len(c) != 12 or not c[11].strip():
            continue
        conf = float(c[10])
        if conf < 0:
            continue
        confs.append(conf)
        clave, par = (c[2], c[3], c[4]), (c[2], c[3])
        if clave != clave_ant:
            if par_ant is not None and par != par_ant:
                renglones.append("")
            renglones.append(c[11])
            clave_ant, par_ant = clave, par
        else:
            renglones[-1] += " " + c[11]
    return "\n".join(renglones), confs


def convertir(fitz, ruta, tess, tessdata, umbral, tmp):
    """Devuelve (fila parcial, texto o None)."""
    t0 = time.time()
    m = medir_pdf(ruta, fitz)
    fila = {"clase": m["clase"], "paginas": m["paginas"]}
    doc = fitz.open(ruta)
    try:
        paginas, confs = [], []
        if m["clase"] == "texto_nativo":
            fila["metodo"] = "texto_pdf"
            paginas = [p.get_text("text", sort=True).strip() for p in doc]
        else:
            fila["metodo"] = "ocr"
            for k, p in enumerate(doc):
                s = escala(p)
                png = Path(tmp) / f"{ruta.stem}_{k}.png"
                p.get_pixmap(matrix=fitz.Matrix(s, s), colorspace=fitz.csGRAY).save(png)
                try:
                    texto, c = ocr_pagina(tess, tessdata, png)
                finally:
                    png.unlink(missing_ok=True)
                paginas.append(texto)
                confs += c
    finally:
        doc.close()
    palabras = sum(len(t.split()) for t in paginas)
    fila["palabras"] = palabras
    fila["confianza_media"] = round(sum(confs) / len(confs), 1) if confs else ""
    if fila["metodo"] == "ocr" and (not confs or sum(confs) / len(confs) < umbral or palabras < 10):
        fila["estado"] = "sin_md_ocr_ilegible"
        texto = None
    elif palabras < 10:
        fila["estado"] = "sin_md_sin_texto"
        texto = None
    else:
        fila["estado"] = "md"
        texto = paginas
    fila["segundos"] = round(time.time() - t0, 1)
    return fila, texto


def escribir_md(salida, id_, fila_listado, fila, paginas):
    enc = ["---", f"id: {id_}", f"anio: {fila['anio']}", f"numero: {fila['numero']}",
           f"tipo: {fila_listado.get('descripcionTipo', '') if isinstance(fila_listado, dict) else ''}",
           f"fecha: {fila_listado.get('fechaCompleta', '') if isinstance(fila_listado, dict) else ''}",
           f"metodo: {fila['metodo']}"]
    if fila["metodo"] == "ocr":
        enc.append(f"confianza_ocr: {fila['confianza_media']}")
    enc += [f"receta: convertir_acordadas {__version__}", "---", ""]
    cuerpo = []
    for k, t in enumerate(paginas, 1):
        cuerpo += [f"<!-- página {k} -->", "", t, ""]
    tmp = salida / f"{id_}.md.part"
    tmp.write_text("\n".join(enc + cuerpo), encoding="utf-8")
    tmp.replace(salida / f"{id_}.md")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--entrada", type=Path, default=ENTRADA)
    ap.add_argument("--salida", type=Path)
    ap.add_argument("--tesseract", type=Path)
    ap.add_argument("--tessdata", type=Path, required=True)
    ap.add_argument("--hilos", type=int, default=max((os.cpu_count() or 2) - 1, 1))
    ap.add_argument("--umbral", type=float, default=55)
    ap.add_argument("--limite", type=int)
    a = ap.parse_args()
    fitz = importar_pymupdf()
    tess = a.tesseract or (Path(shutil.which("tesseract")) if shutil.which("tesseract") else TESS_WIN)
    if not Path(tess).exists():
        sys.exit(f"[FATAL] no encuentro Tesseract en {tess}; pasá la ruta con --tesseract")
    modelo = a.tessdata / "spa.traineddata"
    if not modelo.exists():
        sys.exit(f"[FATAL] no está {modelo}")
    sha = sha256(modelo)
    if sha != SHA_SPA_BEST:
        print(f"[aviso] el modelo spa no es el de tessdata_best medido (sha256 {sha[:12]}…)", flush=True)
    vt = subprocess.run([str(tess), "--version"], capture_output=True, text=True).stdout.splitlines()
    entrada = a.entrada.resolve()
    salida = (a.salida or entrada / "md").resolve()
    salida.mkdir(parents=True, exist_ok=True)
    receta = {"cuando": datetime.now().isoformat(timespec="seconds"), "script": __version__,
              "pymupdf": fitz.VersionBind, "tesseract": vt[0] if vt else "?", "modelo_spa_sha256": sha,
              "psm": 3, "umbral": a.umbral}
    with (salida / "receta.json").open("a", encoding="utf-8") as f:
        f.write(json.dumps(receta, ensure_ascii=False) + "\n")
    print(f"convertir_acordadas v{__version__} · PyMuPDF {fitz.VersionBind} · {receta['tesseract']} · "
          f"{a.hilos} hilos · salida en {salida}", flush=True)
    if fitz.VersionBind != "2.3":
        print(f"[aviso] la receta se midió con PyMuPDF 2.3 y estás usando {fitz.VersionBind}", flush=True)

    listado = leer_indice(entrada)
    if not listado:
        print("[aviso] no encontré indice.jsonl: el año, el tipo y el número quedan vacíos", flush=True)
    archivos = sorted((p for p in (entrada / "archivos").glob("*.pdf")), key=lambda p: (len(p.stem), p.stem))
    if a.limite:
        archivos = archivos[:a.limite]
    log = salida / "conversion.csv"
    hechos = {r["id"] for r in csv.DictReader(log.open(encoding="utf-8", newline=""))} if log.exists() else set()
    nuevo = not log.exists()
    pendientes = [p for p in archivos if p.stem not in hechos]
    print(f"{num(len(archivos))} archivos · ya hechos {num(len(archivos) - len(pendientes))} · "
          f"faltan {num(len(pendientes))}", flush=True)
    av = Avance("acordadas", len(archivos))
    k = len(archivos) - len(pendientes)
    cuenta = {"md": 0, "sin_md_ocr_ilegible": 0, "sin_md_sin_texto": 0, "error": 0}
    with log.open("a", encoding="utf-8", newline="") as f, tempfile.TemporaryDirectory() as tmp, \
            ThreadPoolExecutor(max_workers=a.hilos) as pool:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if nuevo:
            w.writeheader()
        futuros = {pool.submit(convertir, fitz, p, tess, a.tessdata, a.umbral, tmp): p for p in pendientes}
        for fut in as_completed(futuros):
            p = futuros[fut]
            fl = listado.get(p.stem, {})
            fila = {"id": p.stem, "archivo": p.name, "anio": anio_de_fila(fl) if fl else "?",
                    "numero": fl.get("nroDoc", "") if isinstance(fl, dict) else ""}
            try:
                parcial, texto = fut.result()
                fila.update(parcial)
                if texto is not None:
                    escribir_md(salida, p.stem, fl, fila, texto)
            except Exception as e:
                fila.update({"estado": "error", "error": f"{type(e).__name__}: {e}"[:200]})
            w.writerow(fila)
            f.flush()
            cuenta[fila["estado"]] = cuenta.get(fila["estado"], 0) + 1
            k += 1
            av.mostrar(k, f"año {fila['anio']} · {fila['estado']}")
    av.fin()
    print("\nEn esta corrida: " + " · ".join(f"{e} {num(n)}" for e, n in cuenta.items()), flush=True)
    print(f"Detalle en {log}", flush=True)


if __name__ == "__main__":
    main()
