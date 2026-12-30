"""tabla_acordadas_csjn.py — arma lo que se publica de las acordadas de la Corte: un CSV con todas y los .md

Lee la carpeta local scripts/diagnostico/acordadas/ (ignorada por git), que dejan descargar_acordadas.py y
convertir_acordadas.py: indice.jsonl, md/conversion.csv y md/*.md. No hace pedidos al sitio y no modifica lo que lee.

Escribe en output/externos/acordadas/, o en la carpeta que diga --salida:
  csjn_acordadas.csv   una fila por documento del sitio, también las manuscritas que no tienen .md
  md/<id>.md           los .md, sin tocar el texto. Solo cambia el fin de línea, que pasa a ser el de Unix

Columnas:
  id               el número de descarga del sitio, que es el nombre del .md
  fecha            la que declara el sitio, AAAA-MM-DD
  anio, numero     los del número que declara el sitio ("42/2026"); el año puede no ser el de la fecha
  resumen          el del sitio, sin las etiquetas HTML de los enlaces ni saltos de línea
  expediente       el del sitio; vacío si no lo trae
  parte            acordada, anexo, otra_version o duplicado
  tiene_md         1 o 0
  metodo           cómo se leyó el PDF: texto_pdf (traía el texto) u ocr
  confianza_ocr    la media de Tesseract, de 0 a 100; vacía si no hubo OCR
  enlace           el PDF en el sitio de la Corte
  observacion      lo que se vio al revisar los repetidos
parte y observacion salen de _meta/acordadas/observaciones.csv, que se llenó leyendo cada caso.
pathTemas viene vacío en todas y descripcionTipo es siempre "Acordada", así que no se publican.

Frena sin escribir si hay ids repetidos, si a una acordada le falta su fila de conversión, si los .md no son los que
dice conversion.csv o si una observación nombra un id que no está.

Uso, desde la raíz del repo:
  python scripts/analisis/tabla_acordadas_csjn.py [--carpeta DIR] [--salida DIR]
"""
__version__ = "0.1"  # H295: primera versión
import argparse, csv, html, json, re, sys
from collections import Counter
from pathlib import Path
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tabla_acuerdos_sjconsulta import Avance, escribir  # noqa: E402

CARPETA = RAIZ / "scripts" / "diagnostico" / "acordadas"
SALIDA = RAIZ / "output" / "externos" / "acordadas"
OBSERVACIONES = RAIZ / "_meta" / "acordadas" / "observaciones.csv"
ENLACE = "https://www.csjn.gov.ar/documentos/descargar?ID="
COLUMNAS = ["id", "fecha", "anio", "numero", "resumen", "expediente", "parte", "tiene_md", "metodo", "confianza_ocr",
            "enlace", "observacion"]
PARTES = {"acordada", "anexo", "otra_version", "duplicado"}
RE_ETIQUETA = re.compile(r"</?[A-Za-z][^>]*>")
RE_FECHA = re.compile(r"(\d\d)/(\d\d)/(\d{4})")
RE_NUMERO = re.compile(r"(\d+)/(\d{4}|\d\d)")


def limpiar(v):
    """El texto del sitio sin etiquetas, entidades HTML ni blancos de más. No cambia ninguna palabra."""
    return " ".join(html.unescape(RE_ETIQUETA.sub("", v or "")).split())


def leer_csv(ruta):
    with Path(ruta).open(encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))


def armar(carpeta, observaciones):
    carpeta = Path(carpeta)
    indice = [json.loads(x) for x in (carpeta / "indice.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    conv = {r["id"]: r for r in leer_csv(carpeta / "md" / "conversion.csv")}
    obs = {r["id"]: r for r in leer_csv(observaciones)}
    ids = [r["id"] for r in indice]
    if len(set(ids)) != len(ids): sys.exit("Hay ids repetidos en indice.jsonl. No sigo.")
    if set(ids) != set(conv): sys.exit(f"El índice y conversion.csv no tienen los mismos ids ({len(set(ids) ^ set(conv))}). No sigo.")
    if set(obs) - set(ids): sys.exit(f"Observaciones de ids que no están: {sorted(set(obs) - set(ids))}. No sigo.")
    malas = [i for i, o in obs.items() if o["parte"] not in PARTES]
    if malas: sys.exit(f"parte desconocida en {malas}. No sigo.")
    en_disco = {p.stem for p in (carpeta / "md").glob("*.md")}
    con_md = {i for i, r in conv.items() if r["estado"].startswith("md")}
    if en_disco != con_md: sys.exit(f"Los .md del disco no son los de conversion.csv ({len(en_disco ^ con_md)}). No sigo.")
    filas = []
    for r in indice:
        i, f = r["id"], r["fila"]
        mf, mn = RE_FECHA.fullmatch(f["fecha"].strip()), RE_NUMERO.fullmatch(f["nroDoc"].strip())
        if not mf or not mn: sys.exit(f"{i}: fecha o número inesperado, {f['fecha']!r} {f['nroDoc']!r}. No sigo.")
        anio = mn[2] if len(mn[2]) == 4 else mf[3][:2] + mn[2]
        filas.append({"id": i, "fecha": f"{mf[3]}-{mf[2]}-{mf[1]}", "anio": anio, "numero": str(int(mn[1])),
                      "resumen": limpiar(f["detalle"]), "expediente": limpiar(f["nroExpe"]),
                      "parte": obs.get(i, {}).get("parte", "acordada"), "tiene_md": "1" if i in con_md else "0",
                      "metodo": conv[i]["metodo"], "confianza_ocr": conv[i]["confianza_media"], "enlace": ENLACE + i,
                      "observacion": obs.get(i, {}).get("observacion", "")})
    filas.sort(key=lambda x: (int(x["anio"]), int(x["numero"]), int(x["id"])))
    return filas


def copiar_md(origen, destino, ids):
    destino.mkdir(parents=True, exist_ok=True)
    for viejo in destino.glob("*.md"):
        if viejo.stem not in ids: viejo.unlink()
    av = Avance("copiando los .md", len(ids))
    for n, i in enumerate(sorted(ids, key=int), 1):
        (destino / f"{i}.md").write_bytes((origen / f"{i}.md").read_bytes().replace(b"\r\n", b"\n"))
        av.mostrar(n, final=n == len(ids))


def main():
    ap = argparse.ArgumentParser(description="arma lo que se publica de las acordadas de la Corte")
    ap.add_argument("--carpeta", type=Path, default=CARPETA); ap.add_argument("--salida", type=Path, default=SALIDA)
    ap.add_argument("--observaciones", type=Path, default=OBSERVACIONES)
    a = ap.parse_args()
    print(f"tabla_acordadas_csjn v{__version__} · lee {a.carpeta} · escribe en {a.salida}\n")
    filas = armar(a.carpeta, a.observaciones)
    a.salida.mkdir(parents=True, exist_ok=True)
    escribir(a.salida / "csjn_acordadas.csv", COLUMNAS, filas, "escribiendo la tabla")
    con = {f["id"] for f in filas if f["tiene_md"] == "1"}
    copiar_md(a.carpeta / "md", a.salida / "md", con)
    print(f"\n{len(filas)} filas · {len({(f['anio'], f['numero']) for f in filas})} acordadas distintas · "
          f"{len(con)} con .md · de {filas[0]['anio']} a {filas[-1]['anio']}")
    for c in ("parte", "metodo", "tiene_md"): print(f"  {c}: {dict(Counter(f[c] for f in filas))}")
    print(f"  sin expediente: {sum(not f['expediente'] for f in filas)} · con observación: {sum(bool(f['observacion']) for f in filas)}")


if __name__ == "__main__":
    main()
