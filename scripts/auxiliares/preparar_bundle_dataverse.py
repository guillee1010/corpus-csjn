"""preparar_bundle_dataverse.py — arma el paquete a subir a Dataverse en una copia descartable del repo (H224)

Corre en el runner de GitHub Actions sobre la copia que hace `actions/checkout` (NUNCA en el disco del
operador: BORRA archivos). Deja en la copia SOLO lo que lista `_meta/dataverse/archivos_publicacion.txt`:

  1. crea `dataverse/` con `README.md` (desde `_meta/dataverse/README.md`), `CODEBOOK.md`, `MAPA.md` y
     `requirements.txt` (copias de la raíz);
  2. dentro de las carpetas que se suben (ver CARPETAS) borra todo
     archivo que no esté en la lista;
  3. verifica que lo que queda sea EXACTAMENTE la lista (ni uno más, ni uno menos) y que el manifest
     declare los 10 CSV que se suben; si no, sale con error y el workflow no sube nada.

Uso:  python scripts/auxiliares/preparar_bundle_dataverse.py RAIZ_DE_LA_COPIA [--yo-se-que-borra]
Imprime la lista final con tamaños. Sin `--yo-se-que-borra` solo verifica, no borra ni copia.
"""
__version__ = "0.10"  # H310: también la sección tablas_catalogo del manifest (_meta/catalogo_suplemento_editorial.csv). 0.9: H262: también output/externos (lo que codifica SJ, fuera del sello: tres archivos). 0.8: H258: también _meta/inconstitucionalidad, con la sección tablas_lecturas. 0.7: H244-22: las tablas de _meta/jueces se comparan con la sección tablas_jueces del manifest // 0.6 H236: copia requirements.txt de la raíz a dataverse/requirements.txt // 0.5 H224: deja _lista_subida.txt en la raíz de la copia para subir_dataverse.py // 0.4 H224: sin README corta con un solo mensaje // 0.3 H224: + output/validacion (lo que cita el CODEBOOK) // 0.2 H224: + corpus, insumos de localización, tablas y vocabularios (reproducción) y MAPA; chequeo contra corpus/inputs/vocabularios del manifest // 0.1 H224
import json, shutil, sys
from pathlib import Path

CARPETAS = ("output/parser", "output/mapa", "output/catalogo", "output/localizacion", "output/validacion", "output/externos", "corpus", "_meta", "scripts/pipeline", "dataverse")


def main():
    if len(sys.argv) < 2:
        sys.exit("uso: preparar_bundle_dataverse.py RAIZ [--yo-se-que-borra]")
    raiz = Path(sys.argv[1]).resolve()
    borra = "--yo-se-que-borra" in sys.argv
    lista_p = raiz / "_meta/dataverse/archivos_publicacion.txt"
    lista = [l.strip() for l in lista_p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    if len(set(lista)) != len(lista):
        sys.exit("ERROR: la lista tiene duplicados")
    errores = []
    for x in lista:
        if not x.startswith(tuple(c + "/" for c in CARPETAS)):
            errores.append(f"en la lista pero fuera de las carpetas que se suben: {x}")

    readme_src = raiz / "_meta/dataverse/README.md"
    if not readme_src.is_file():
        print("ERROR, no se sube nada: falta _meta/dataverse/README.md (el README del dataset, se escribe antes de publicar)")
        sys.exit(1)  # v0.4: corta acá, sin listar sobrantes que todavía no se borraron
    if borra and not errores:
        (raiz / "dataverse").mkdir(exist_ok=True)
        shutil.copyfile(readme_src, raiz / "dataverse/README.md")
        shutil.copyfile(raiz / "CODEBOOK.md", raiz / "dataverse/CODEBOOK.md")
        shutil.copyfile(raiz / "MAPA.md", raiz / "dataverse/MAPA.md")
        shutil.copyfile(raiz / "requirements.txt", raiz / "dataverse/requirements.txt")  # v0.6
        for c in CARPETAS:
            for p in sorted((raiz / c).rglob("*")):
                if p.is_file() and p.relative_to(raiz).as_posix() not in lista:
                    p.unlink()

    presentes = sorted(p.relative_to(raiz).as_posix() for c in CARPETAS if (raiz / c).exists()
                       for p in (raiz / c).rglob("*") if p.is_file())
    sobran = sorted(set(presentes) - set(lista))
    faltan = sorted(set(lista) - set(presentes))
    if borra:
        errores += [f"sobra: {x}" for x in sobran] + [f"falta: {x}" for x in faltan]
    else:
        errores += [f"falta: {x}" for x in faltan if not x.startswith("dataverse/")]
        if sobran: print(f"(modo verificación: {len(sobran)} archivos se borrarían en la copia de CI)")

    man = json.loads((raiz / "output/parser/_manifest.json").read_text(encoding="utf-8"))
    csv_lista = {Path(x).name for x in lista if x.startswith("output/parser/") and x.endswith(".csv")}
    csv_man = {Path(k).name for k in man.get("outputs", {})}
    if csv_lista != csv_man:
        errores.append(f"los CSV de la lista no coinciden con los outputs del manifest: {sorted(csv_lista ^ csv_man)}")

    esperado = {f"corpus/{f}" for f in man["corpus"]["files"]} | {v["path"] for v in man["inputs"].values()} \
        | {f"_meta/vocab_materia/{f}" for f in man["vocabularios"]["files"]}
    esperado |= {f"_meta/jueces/{f}" for f in man.get("tablas_jueces", {}).get("files", {})}  # v0.7
    esperado |= {f"_meta/inconstitucionalidad/{f}" for f in man.get("tablas_lecturas", {}).get("files", {})}  # v0.8
    esperado |= {f"_meta/{f}" for f in man.get("tablas_catalogo", {}).get("files", {})}  # v0.10
    en_lista = {x for x in lista if x.startswith(("corpus/", "output/mapa/", "output/catalogo/", "output/localizacion/", "_meta/vocab_materia/", "_meta/jueces/", "_meta/inconstitucionalidad/", "_meta/catalogo_"))}
    if esperado != en_lista:
        errores.append(f"corpus/insumos/vocabularios de la lista no coinciden con el manifest: {sorted(esperado ^ en_lista)}")
    print(f"preparar_bundle_dataverse v{__version__} · {'BORRA (copia de CI)' if borra else 'solo verifica'} · {len(lista)} archivos en la lista")
    for x in lista:
        p = raiz / x
        print(f"  {x}  {p.stat().st_size if p.exists() else 'NO ESTÁ'}")
    if errores:
        print("\nERROR, no se sube nada:")
        for e in errores: print("  - " + e)
        sys.exit(1)
    if borra:
        (raiz / "_lista_subida.txt").write_text("\n".join(lista) + "\n", encoding="utf-8")  # v0.5: la lista original se borra con _meta/
    print("\nOK: el paquete es exactamente la lista.")


if __name__ == "__main__":
    main()
