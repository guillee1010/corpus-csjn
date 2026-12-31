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

## Datos externos

- `sellar_externos.py`: sella los CSV de `output/externos/` en `output/externos/_manifest.csv` (H310, D43).
  Se corre después de bajar o rehacer una de esas tablas, y muestra qué cambió. Con `--verify` es el candado
  `externos` de `correr_candados.py`.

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
  Muestra en la ventana la etapa, el porcentaje, los MB y el tiempo, también en la tarea programada.
- `descargar_acordadas.py`: baja todas las acordadas del sitio de la CSJN a
  `scripts/diagnostico/acordadas/`, que el `.gitignore` ignora. `--sondear` prueba una página.
- `descargar_oficina_estadisticas.py`: baja los tableros de Tableau de la Oficina de Estadísticas de la CSJN y
  arma `output/externos/oficina_estadisticas/` (H294). Lo crudo queda en
  `scripts/diagnostico/oficina_estadisticas/`, que el `.gitignore` ignora. Para bajar pide `requests`; con
  `--solo-armar` rehace los CSV sin red.
- `medir_acordadas.py`: solo lee las acordadas bajadas y mide, archivo por archivo, si traen texto,
  si son escaneos, si el escaneo tiene OCR y con qué resolución (H277). Arma una muestra por década
  y clase en un zip.
- `convertir_acordadas.py`: pasa a `.md` las acordadas legibles (H277). Las que traen texto propio
  salen del PDF; las demás pasan por OCR con Tesseract y el modelo `spa` de tessdata_best. Hasta 1965
  deja sin `.md` las manuscritas (confianza del OCR menor que 65); desde 1966 pasa todas y marca con
  calidad baja las de confianza menor que 65. Va en un entorno aparte con `PyMuPDF==2.3` (los tomos
  siguen con 1.27.2.3) y pide Tesseract instalado (en Windows, `winget install --id
  UB-Mannheim.TesseractOCR -e`) y `spa.traineddata` de tessdata_best en una carpeta propia
  (`--tessdata`). Escribe en `scripts/diagnostico/acordadas/md/`, retoma después de un corte y anota
  cada archivo en `conversion.csv`.
  Las manuscritas tampoco las lee Kraken con los modelos públicos: la prueba está en
  `estadisticas/validacion/kraken_acordadas/` (H280).
  Lo que se publica en `output/externos/acordadas/` lo arma `scripts/analisis/tabla_acordadas_csjn.py` (H295).
- `auditar_sincro.ps1`: inventario de los scripts del disco y su sincronía con `_manifest.json`
  (PowerShell).
