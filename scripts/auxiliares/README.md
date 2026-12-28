# scripts/auxiliares/

Herramientas que se corren a mano, fuera de la cadena. Ninguna la llama `correr_pipeline.py`
y ninguna escribe en `output/parser/`. Cada una explica su uso completo en su encabezado; acá
solo se dice qué hace y cuándo se usa. Se corren desde la raíz del repositorio.

## Insumos de la cadena

- `pdf_to_md_v2.py`: pasa un PDF de la *Colección de Fallos* a `.md`, un volumen por vez, con
  PyMuPDF en la versión fija de `requirements.txt` (H261). Ver el README raíz.
- `generar_catalogo_volumenes.py`: arma `catalogo_volumenes.csv` (página mínima y máxima de cada
  archivo de tomo) a partir de `mapa_paginas.csv`.
- `normalizar_fin_de_linea.py`: deja con fin de línea Unix los archivos del disco que el
  repositorio guarda así (H237, M70). Sin `--convertir` solo lee.

## Documentación y deuda

- `actualizar_codebook.py`: recalcula las cifras tabulares del CODEBOOK desde los CSV canónicos
  (H227). No toca la prosa.
- `generar_tablero_deuda.py`: arma `DEUDA_TECNICA.md` y el índice de intentos descartados desde
  `deuda/`. Con `--check` es el candado `deuda` de `correr_candados.py`.
- `archivar_deuda_cerrada.py`: mueve la deuda cerrada a `DEUDA_CERRADA.md`.
- `buscar_intentos_descartados.py` y `cargar_intentos_descartados.py`: la pasada histórica de
  intentos descartados (H234). La primera lista candidatos; la segunda escribe los aprobados.
- `migrar_deuda_a_archivos.py`: la migración de H233 a un archivo por deuda (`deuda/CODIGO.md`).
  Ya se corrió; queda como registro.

## Publicación

- `preparar_bundle_dataverse.py`: arma el paquete de Dataverse según
  `_meta/dataverse/archivos_publicacion.txt`. Corre en GitHub Actions, nunca en el disco propio,
  porque borra archivos de la copia.
- `subir_dataverse.py`: sube ese paquete a Harvard Dataverse como borrador (H224). También corre
  en GitHub Actions.

## Disco propio

- `respaldar.py`: copia comprimida diaria del proyecto en otro disco (el trabajo en zip, las
  descargas crudas de sjconsulta en zstd). Pide Python 3.14. `--recuperar` descomprime un archivo.
- `descargar_acordadas.py`: baja todas las acordadas del sitio de la CSJN a
  `scripts/diagnostico/acordadas/`, que el `.gitignore` ignora. `--sondear` prueba una página.
- `auditar_sincro.ps1`: inventario de los scripts del disco y su sincronía con `_manifest.json`
  (PowerShell).
