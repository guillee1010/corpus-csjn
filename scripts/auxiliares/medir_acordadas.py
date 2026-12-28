"""medir_acordadas.py — mide las acordadas bajadas con descargar_acordadas.py, antes de decidir cuáles pasar a .md

Solo lee. No convierte nada ni toca la carpeta de las acordadas: escribe lo suyo en una subcarpeta aparte.

Para cada archivo de archivos/ mide qué trae, sin decidir nada:
  formato y bytes; si es PDF, páginas, caracteres de texto por página, páginas sin texto,
  cuánto de ese texto es invisible (la capa de OCR que se pone sobre un escaneo), cuánto de la
  página tapa la imagen más grande y con qué resolución está escaneada, el productor y el creador
  que dice el PDF, cuántas fuentes usa, y qué parte de las palabras son palabras comunes del
  castellano (de, la, que, el, en…). Un texto bueno anda por 0,40; un OCR roto cae cerca de 0.
De la fila del listado toma el año, el tipo y el número tal cual vinieron (indice.jsonl).

Con esas medidas pone una clase provisoria a cada archivo, solo para agrupar y elegir la muestra:
  texto_nativo     tiene texto y ninguna imagen tapa más de la mitad de la página
  escaneo_con_ocr  una imagen tapa casi toda la página y además hay texto (visible o invisible)
  escaneo_sin_texto  una imagen tapa casi toda la página y no hay texto
  sin_texto        ni texto ni imagen grande (vacío, vectorial o raro)
  otro_formato     no es PDF
  error            no se pudo abrir
La clase no dice si el escaneo es a mano o a máquina: eso se ve en la muestra.

Uso, desde la raíz del repo (con el Python que tiene PyMuPDF 1.27.2.3, el de la receta H261):
  python scripts/auxiliares/medir_acordadas.py
  python scripts/auxiliares/medir_acordadas.py --entrada C:\\ruta\\a\\acordadas
Opciones: --entrada DIR (default scripts/diagnostico/acordadas/, donde baja descargar_acordadas.py) ·
--salida DIR (default <entrada>/medicion/) · --muestra-mb N (default 24, tamaño máximo del zip de la
muestra) · --por-grupo N (default 2, archivos por década y clase en la muestra) · --semilla N.

Qué deja en la carpeta de salida:
  medicion_por_archivo.csv   una fila por archivo, se graba de a una y retoma si se corta
  resumen_por_anio.csv       por año: archivos por clase, páginas, mediana de caracteres por página
                             y de palabras comunes
  muestra.csv                qué archivos van a la muestra y por qué grupo
  acordadas_muestra.zip      la muestra (por década y clase, al azar con la semilla, sin pasar
                             --muestra-mb) con los tres CSV adentro, para probar los métodos de conversión

Muestra el avance desde el principio (archivo, porcentaje, año, tiempo que falta). Un corte pierde a lo
sumo el archivo que estaba midiendo: al volver a correr, saltea los que ya están en el CSV.
"""
__version__ = "0.1"  # 28/12/2026: primera versión, pedido del operador (medir las acordadas antes de decidir cuáles pasar a .md y con qué receta)

import argparse, csv, json, random, re, statistics, sys, time, zipfile
from collections import Counter, defaultdict
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from descargar_acordadas import anio_de_fila, num, Avance  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
ENTRADA = RAIZ / "scripts" / "diagnostico" / "acordadas"

COMUNES = set("""de la que el en y a los se del las un por con no una su para es al lo como más mas o pero sus le
ha si sin sobre este ya entre cuando todo esta ser son dos también tambien fue había habia era muy hasta desde
está esta porque sólo solo han hay vez puede todos así asi nos ni parte tiene él uno donde bien mismo ese cada e
otro después despues otros esa eso otra tan durante día dia tres según segun menos dicho dicha dichos lo cual
corte suprema justicia nación nacion artículo articulo acordada resolución resolucion tribunal señores senores
ministros dijeron consideraron fecha año ano buenos aires presidente secretario señor senor quien cargo""".split())

CAMPOS = ["id", "archivo", "extension", "bytes", "anio", "tipo", "numero", "clase", "paginas", "caracteres",
          "car_por_pagina_mediana", "paginas_sin_texto", "pct_texto_invisible", "pct_palabras_comunes",
          "palabras", "imagenes", "img_cobertura_mediana", "img_dpi_mediana", "fuentes", "productor",
          "creador", "error"]


def leer_indice(entrada):
    """id → (año, tipo, número) de la fila del listado, tal cual vino."""
    res = {}
    p = entrada / "indice.jsonl"
    if not p.exists():
        return res
    for linea in p.open(encoding="utf-8"):
        try:
            d = json.loads(linea)
        except Exception:
            continue
        fila = d.get("fila") or {}
        if d.get("id"):
            res[str(d["id"])] = (anio_de_fila(fila),
                                 str(fila.get("descripcionTipo", "")) if isinstance(fila, dict) else "",
                                 str(fila.get("nroDoc", "")) if isinstance(fila, dict) else "")
    return res


def pct_comunes(texto):
    palabras = re.findall(r"[a-záéíóúüñ]+", texto.lower())
    if not palabras:
        return 0, 0.0
    return len(palabras), sum(p in COMUNES for p in palabras) / len(palabras)


def medir_pdf(ruta, fitz):
    m = {}
    doc = fitz.open(ruta)
    try:
        m["paginas"] = doc.page_count
        meta = doc.metadata or {}
        m["productor"] = (meta.get("producer") or "").strip()[:80]
        m["creador"] = (meta.get("creator") or "").strip()[:80]
        car_pag, sin_texto, invisibles, total_car, imgs = [], 0, 0, 0, 0
        coberturas, dpis, fuentes, textos = [], [], set(), []
        for page in doc:
            t = page.get_text("text")
            n = len(re.sub(r"\s", "", t))
            car_pag.append(n)
            total_car += n
            if n < 20:
                sin_texto += 1
            textos.append(t)
            try:
                for s in page.get_texttrace():
                    k = len(s.get("chars", ()))
                    if s.get("type") == 3 or s.get("opacity", 1) == 0:
                        invisibles += k
                    fuentes.add(s.get("font", ""))
            except Exception:
                pass
            area = abs(page.rect) or 1
            mejor, dpi = 0.0, None
            for im in page.get_image_info():
                imgs += 1
                r = fitz.Rect(im["bbox"]) & page.rect
                c = abs(r) / area if not r.is_empty else 0
                if c > mejor:
                    mejor = c
                    dpi = im["width"] / (r.width / 72) if r.width else None
            coberturas.append(mejor)
            if dpi:
                dpis.append(dpi)
        trazados = sum(car_pag) or 1
        palabras, comunes = pct_comunes("\n".join(textos))
        m.update({
            "caracteres": total_car,
            "car_por_pagina_mediana": round(statistics.median(car_pag)) if car_pag else 0,
            "paginas_sin_texto": sin_texto,
            "pct_texto_invisible": round(min(invisibles / trazados, 1), 3) if total_car else 0,
            "pct_palabras_comunes": round(comunes, 3),
            "palabras": palabras,
            "imagenes": imgs,
            "img_cobertura_mediana": round(statistics.median(coberturas), 3) if coberturas else 0,
            "img_dpi_mediana": round(statistics.median(dpis)) if dpis else "",
            "fuentes": len(fuentes - {""}),
        })
    finally:
        doc.close()
    cob = m["img_cobertura_mediana"]
    hay_texto = m["caracteres"] >= 20 * max(m["paginas"], 1)
    if cob >= 0.8:
        m["clase"] = "escaneo_con_ocr" if hay_texto else "escaneo_sin_texto"
    elif hay_texto and cob < 0.5:
        m["clase"] = "texto_nativo"
    elif hay_texto:
        m["clase"] = "escaneo_con_ocr"
    else:
        m["clase"] = "sin_texto"
    return m


def ya_medidos(p):
    if not p.exists():
        return set()
    return {r["id"] for r in csv.DictReader(p.open(encoding="utf-8", newline=""))}


def medir(entrada, salida, fitz):
    archivos = sorted((p for p in (entrada / "archivos").glob("*") if p.is_file() and not p.name.endswith(".part")),
                      key=lambda p: (len(p.stem), p.stem))
    if not archivos:
        sys.exit(f"[FATAL] no hay archivos en {entrada / 'archivos'}")
    indice = leer_indice(entrada)
    if not indice:
        print("[aviso] no encontré indice.jsonl: el año, el tipo y el número quedan vacíos", flush=True)
    csv_p = salida / "medicion_por_archivo.csv"
    hechos = ya_medidos(csv_p)
    nuevo = not csv_p.exists()
    print(f"{num(len(archivos))} archivos en {entrada / 'archivos'} · ya medidos {num(len(hechos))}", flush=True)
    av = Avance("medición", len(archivos))
    with csv_p.open("a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CAMPOS)
        if nuevo:
            w.writeheader()
        for k, p in enumerate(archivos, 1):
            id_ = p.stem
            anio, tipo, numero = indice.get(id_, ("?", "", ""))
            if id_ in hechos:
                av.mostrar(k, f"año {anio} · ya estaba", nuevo=False)
                continue
            fila = {"id": id_, "archivo": p.name, "extension": p.suffix.lower(), "bytes": p.stat().st_size,
                    "anio": anio, "tipo": tipo, "numero": numero}
            if p.suffix.lower() == ".pdf":
                try:
                    fila.update(medir_pdf(p, fitz))
                except Exception as e:
                    fila.update({"clase": "error", "error": f"{type(e).__name__}: {e}"[:200]})
            else:
                fila["clase"] = "otro_formato"
            w.writerow(fila)
            f.flush()
            av.mostrar(k, f"año {anio} · {fila['clase']}")
    av.fin()
    return list(csv.DictReader(csv_p.open(encoding="utf-8", newline="")))


def mediana(vals):
    vals = [float(v) for v in vals if v not in ("", None)]
    return round(statistics.median(vals), 3) if vals else ""


def resumen(filas, salida):
    clases = sorted({r["clase"] for r in filas})
    por_anio = defaultdict(list)
    for r in filas:
        por_anio[r["anio"]].append(r)
    with (salida / "resumen_por_anio.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["anio", "archivos"] + clases + ["paginas", "car_por_pagina_mediana", "pct_palabras_comunes_mediana"])
        for a in sorted(por_anio):
            rs = por_anio[a]
            c = Counter(r["clase"] for r in rs)
            w.writerow([a, len(rs)] + [c.get(x, 0) for x in clases]
                       + [sum(int(r["paginas"] or 0) for r in rs),
                          mediana(r["car_por_pagina_mediana"] for r in rs),
                          mediana(r["pct_palabras_comunes"] for r in rs if r["clase"] != "otro_formato")])
    # pantalla: por década
    dec = defaultdict(Counter)
    for r in filas:
        d = r["anio"][:3] + "0" if r["anio"][:3].isdigit() else "?"
        dec[d][r["clase"]] += 1
    print("\nArchivos por década y clase", flush=True)
    print("década  " + "  ".join(f"{c[:17]:>17}" for c in clases))
    for d in sorted(dec):
        print(f"{d:6}  " + "  ".join(f"{num(dec[d].get(c, 0)):>17}" for c in clases))
    tot = Counter(r["clase"] for r in filas)
    print("total   " + "  ".join(f"{num(tot.get(c, 0)):>17}" for c in clases), flush=True)


def muestra(filas, entrada, salida, por_grupo, tope_mb, semilla):
    rnd = random.Random(semilla)
    grupos = defaultdict(list)
    for r in filas:
        d = r["anio"][:3] + "0" if r["anio"][:3].isdigit() else "?"
        grupos[(d, r["clase"])].append(r)
    for g in grupos.values():
        rnd.shuffle(g)
    elegidos, mb, tope = [], 0.0, tope_mb * 1024 * 1024 * 0.9
    for vuelta in range(por_grupo):  # primero uno por grupo, después el segundo
        for g in sorted(grupos):
            for r in grupos[g][vuelta:]:
                b = int(r["bytes"])
                if b > 3 * 1024 * 1024 or r in elegidos:
                    continue
                if mb + b > tope:
                    break
                elegidos.append(r)
                mb += b
                break
    with (salida / "muestra.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "archivo", "decada", "clase", "anio", "paginas", "bytes"])
        for r in elegidos:
            d = r["anio"][:3] + "0" if r["anio"][:3].isdigit() else "?"
            w.writerow([r["id"], r["archivo"], d, r["clase"], r["anio"], r["paginas"], r["bytes"]])
    z = salida / "acordadas_muestra.zip"
    with zipfile.ZipFile(z.with_suffix(".zip.part"), "w", zipfile.ZIP_DEFLATED) as zf:
        for n in ("medicion_por_archivo.csv", "resumen_por_anio.csv", "muestra.csv"):
            zf.write(salida / n, n)
        for r in elegidos:
            zf.write(entrada / "archivos" / r["archivo"], "archivos/" + r["archivo"])
    z.with_suffix(".zip.part").replace(z)
    con = {(r["anio"][:3] + "0" if r["anio"][:3].isdigit() else "?", r["clase"]) for r in elegidos}
    sin = sorted(g for g in grupos if g not in con)
    if sin:
        print("\nGrupos sin archivo en la muestra (todos pasan de 3 MB o no entraron en el tope): "
              + ", ".join(f"{d} {c}" for d, c in sin), flush=True)
    print(f"\nMuestra: {len(elegidos)} archivos de {len(grupos)} grupos (década y clase), "
          f"{num(z.stat().st_size / 1024 / 1024, 1)} MB en {z}", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--entrada", type=Path, default=ENTRADA)
    ap.add_argument("--salida", type=Path)
    ap.add_argument("--muestra-mb", type=float, default=24)
    ap.add_argument("--por-grupo", type=int, default=2)
    ap.add_argument("--semilla", type=int, default=20261228)
    a = ap.parse_args()
    try:
        import fitz
    except ImportError:
        sys.exit("[FATAL] falta PyMuPDF: usá el Python de la receta (PyMuPDF 1.27.2.3, ver requirements.txt)")
    entrada = a.entrada.resolve()
    salida = (a.salida or entrada / "medicion").resolve()
    salida.mkdir(parents=True, exist_ok=True)
    print(f"medir_acordadas v{__version__} · PyMuPDF {fitz.VersionBind} · salida en {salida}", flush=True)
    t0 = time.time()
    filas = medir(entrada, salida, fitz)
    resumen(filas, salida)
    muestra(filas, entrada, salida, a.por_grupo, a.muestra_mb, a.semilla)
    print(f"Listo en {round(time.time() - t0)} s.", flush=True)


if __name__ == "__main__":
    main()
