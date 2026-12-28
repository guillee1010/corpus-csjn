"""convertir_acordadas.py — pasa a .md las acordadas bajadas con descargar_acordadas.py (las que se pueden leer)

Receta, elegida con la medición de medir_acordadas.py y las pruebas sobre la muestra (28/12/2026):
  texto propio    las que traen texto y ninguna imagen tapa la página (texto_nativo): el texto sale
                  directo del PDF con PyMuPDF, ordenado por posición en la página. No se usa la receta
                  de los tomos (pdf_to_md_v2.py), que en las acordadas parte los renglones.
  OCR             todas las demás (escaneos con o sin OCR de la Corte, texto dibujado): Tesseract en
                  castellano, modelo spa de tessdata_best, detección automática de la página (psm 3).
                  La página se lee a la resolución de su escaneo, con tope de 300 dpi; si no hay
                  escaneo, a 300 dpi. Las que traen texto con la codificación rota también van a OCR.
                  El OCR que ya traen 402 escaneos no se usa: sale palabra por palabra y con el orden cambiado.
  sin .md         las de 1965 o antes con confianza media del OCR menor que 65, y las que dan menos de 10
                  palabras. Medido en la corrida completa de la 0.1: hasta 1965 las escritas a máquina
                  dieron 79,5 o más y las manuscritas 56,3 o menos (dos de ellas, de 1955 y 1963, pasaban el
                  umbral de 55 de la 0.1).
  .md con aviso   desde 1966 no hay manuscritas: las 12 con confianza baja son copias a máquina
                  desvaídas (vistas una por una). Van a .md con "calidad: baja" en el encabezado y
                  estado md_confianza_baja en conversion.csv si la confianza da menos de 65.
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
--umbral N (default 65) · --anio-maquina N (default 1966, desde ese año todo va a .md) · --limite N ·
--rehacer-02 (rehace solo lo que la 0.1 hizo distinto: escaneos de más de 300 dpi, nativas con el
texto roto y las que cambian de estado con la regla nueva; saca esas filas de conversion.csv y las
vuelve a hacer).

Qué deja en la carpeta de salida (no va al repo):
  <id>.md          una por acordada legible: encabezado con id, año, número, tipo, fecha y método,
                   y el texto con una marca de página
  conversion.csv   una fila por archivo: método, páginas, palabras, confianza, estado y segundos;
                   también las que quedan sin .md y por qué
  receta.json      versiones de PyMuPDF, Tesseract y el modelo, umbral y fecha de cada corrida
Solo lee la carpeta de las acordadas. Muestra el avance (archivo, porcentaje, año, tiempo que falta) y
retoma: lo que ya está en conversion.csv no se vuelve a hacer. Un corte pierde a lo sumo los archivos en curso.
"""
__version__ = "0.2"  # 28/12/2026: regla de decisión medida en la corrida completa de la 0.1: hasta 1965, sin .md si la confianza da menos de 65 (antes 55: entraban 2 manuscritas); desde 1966, todo a .md y con aviso de calidad baja si da menos de 65 (antes quedaban afuera 12 copias a máquina desvaídas); tope de 300 dpi para el OCR (a 400 dpi los escaneos a 600 perdían texto); las nativas con el texto roto (más del 10 % de caracteres de control) van a OCR; --rehacer-02 rehace solo los archivos que la 0.1 hizo distinto; si un archivo rehecho queda sin .md, se borra el .md viejo. Medido sobre la corrida completa de la 0.1 en el disco del operador // 0.1 28/12/2026: primera versión, pedido del operador (pasar a .md las acordadas legibles con la mejor versión de cada herramienta)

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


def escala_escaneo(page):
    """Resolución del escaneo más grande de la página (px por punto), o None si no hay escaneo."""
    mejor = None
    for im in page.get_image_info():
        ancho = im["bbox"][2] - im["bbox"][0]
        if ancho > page.rect.width * 0.5 and (mejor is None or ancho > mejor[0]):
            mejor = (ancho, im["width"] / ancho if ancho else 0)
    return mejor[1] if mejor and mejor[1] else None


def escala(page):
    """Resolución a la que se lee la página: la de su escaneo, con tope de 300 dpi; si no hay, 300 dpi.
    0.2: el tope era 400 dpi y en los escaneos a 600 dpi Tesseract perdía texto (14281: 8 palabras a
    400 dpi, 253 a 300)."""
    s = escala_escaneo(page) or 300 / 72
    return max(min(s, 300 / 72), 1.0)


def texto_roto(paginas):
    """Texto del PDF con la codificación rota: más del 10 % de caracteres de control. En las nativas
    medidas, 123233 da 66 % y las demás 0 %."""
    t = "".join(paginas)
    return bool(t) and sum(1 for ch in t if ord(ch) < 32 and ch not in "\n\t\r\f") / len(t) > 0.10


def afectado_por_02(fitz, ruta):
    """Si la 0.1 lo hizo distinto de como lo haría la 0.2: un escaneo de más de 300 dpi leído con OCR,
    o una nativa con el texto roto."""
    m = medir_pdf(ruta, fitz)
    doc = fitz.open(ruta)
    try:
        if m["clase"] == "texto_nativo":
            return texto_roto([p.get_text("text") for p in doc])
        return any((escala_escaneo(p) or 0) > 300 / 72 + 0.01 for p in doc)
    finally:
        doc.close()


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


def decidir(metodo, palabras, conf, anio, umbral, anio_maquina):
    """Estado del archivo según la regla de la 0.2."""
    if palabras < 10:
        return "sin_md_ocr_ilegible" if metodo == "ocr" else "sin_md_sin_texto"
    if metodo != "ocr" or conf >= umbral:
        return "md"
    if anio.isdigit() and int(anio) >= anio_maquina:
        return "md_confianza_baja"
    return "sin_md_ocr_ilegible"


def convertir(fitz, ruta, tess, tessdata, umbral, anio_maquina, anio, tmp):
    """Devuelve (fila parcial, texto o None)."""
    t0 = time.time()
    m = medir_pdf(ruta, fitz)
    fila = {"clase": m["clase"], "paginas": m["paginas"]}
    doc = fitz.open(ruta)
    try:
        paginas, confs = [], []
        if m["clase"] == "texto_nativo" and not texto_roto([p.get_text("text") for p in doc]):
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
    conf = sum(confs) / len(confs) if confs else 0
    fila["estado"] = decidir(fila["metodo"], palabras, conf, anio, umbral, anio_maquina)
    texto = paginas if fila["estado"].startswith("md") else None
    fila["segundos"] = round(time.time() - t0, 1)
    return fila, texto


def escribir_md(salida, id_, fila_listado, fila, paginas):
    enc = ["---", f"id: {id_}", f"anio: {fila['anio']}", f"numero: {fila['numero']}",
           f"tipo: {fila_listado.get('descripcionTipo', '') if isinstance(fila_listado, dict) else ''}",
           f"fecha: {fila_listado.get('fechaCompleta', '') if isinstance(fila_listado, dict) else ''}",
           f"metodo: {fila['metodo']}"]
    if fila["metodo"] == "ocr":
        enc.append(f"confianza_ocr: {fila['confianza_media']}")
    if fila["estado"] == "md_confianza_baja":
        enc.append("calidad: baja")
    enc += [f"receta: convertir_acordadas {__version__}", "---", ""]
    cuerpo = []
    for k, t in enumerate(paginas, 1):
        cuerpo += [f"<!-- página {k} -->", "", t, ""]
    tmp = salida / f"{id_}.md.part"
    tmp.write_text("\n".join(enc + cuerpo), encoding="utf-8")
    tmp.replace(salida / f"{id_}.md")


def rehacer_02(fitz, entrada, log, umbral, anio_maquina):
    """Saca de conversion.csv las filas que la 0.2 haría distinto, para que se vuelvan a hacer."""
    filas = list(csv.DictReader(log.open(encoding="utf-8", newline="")))
    av, sacar = Avance("revisión 0.2", len(filas)), set()
    for k, r in enumerate(filas, 1):
        p = entrada / "archivos" / r["archivo"]
        try:
            conf = float(r["confianza_media"]) if r.get("confianza_media") else 0
            nuevo_estado = decidir(r["metodo"], int(r["palabras"] or 0), conf, r["anio"], umbral, anio_maquina)
            if nuevo_estado != r["estado"] or (p.exists() and afectado_por_02(fitz, p)):
                sacar.add(r["id"])
        except Exception:
            sacar.add(r["id"])
        av.mostrar(k, f"año {r['anio']} · a rehacer {len(sacar)}")
    av.fin()
    if not sacar:
        print("Nada que rehacer.", flush=True)
        return
    tmp = log.with_name(log.name + ".part")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        w.writeheader()
        for r in filas:
            if r["id"] not in sacar:
                w.writerow({c: r.get(c, "") for c in CAMPOS})
    tmp.replace(log)
    print(f"A rehacer con la 0.2: {num(len(sacar))} archivos (salen de conversion.csv y se vuelven a hacer).", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--entrada", type=Path, default=ENTRADA)
    ap.add_argument("--salida", type=Path)
    ap.add_argument("--tesseract", type=Path)
    ap.add_argument("--tessdata", type=Path, required=True)
    ap.add_argument("--hilos", type=int, default=max((os.cpu_count() or 2) - 1, 1))
    ap.add_argument("--umbral", type=float, default=65)
    ap.add_argument("--anio-maquina", type=int, default=1966)
    ap.add_argument("--limite", type=int)
    ap.add_argument("--rehacer-02", action="store_true")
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
              "psm": 3, "umbral": a.umbral, "anio_maquina": a.anio_maquina, "tope_dpi": 300, "rehacer_02": a.rehacer_02}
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
    if a.rehacer_02 and log.exists():
        rehacer_02(fitz, entrada, log, a.umbral, a.anio_maquina)
    hechos = {r["id"] for r in csv.DictReader(log.open(encoding="utf-8", newline=""))} if log.exists() else set()
    nuevo = not log.exists()
    pendientes = [p for p in archivos if p.stem not in hechos]
    print(f"{num(len(archivos))} archivos · ya hechos {num(len(archivos) - len(pendientes))} · "
          f"faltan {num(len(pendientes))}", flush=True)
    av = Avance("acordadas", len(archivos))
    k = len(archivos) - len(pendientes)
    cuenta = {"md": 0, "md_confianza_baja": 0, "sin_md_ocr_ilegible": 0, "sin_md_sin_texto": 0, "error": 0}
    with log.open("a", encoding="utf-8", newline="") as f, tempfile.TemporaryDirectory() as tmp, \
            ThreadPoolExecutor(max_workers=a.hilos) as pool:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if nuevo:
            w.writeheader()
        def anio_de(p):
            fl = listado.get(p.stem, {})
            return anio_de_fila(fl) if fl else "?"
        futuros = {pool.submit(convertir, fitz, p, tess, a.tessdata, a.umbral, a.anio_maquina, anio_de(p), tmp): p
                   for p in pendientes}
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
                else:
                    (salida / f"{p.stem}.md").unlink(missing_ok=True)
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
