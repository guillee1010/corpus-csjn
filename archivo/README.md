# archivo/

**Material deprecado, conservado como historia. No correr.**

Versiones históricas de scripts, superadas por la tubería actual en `scripts/pipeline/`.
Se preserva por trazabilidad del desarrollo; no es reproducible ni parte del dataset.
Cubierto por la regla `archivo/` del `.gitignore` (las copias ya trackeadas persisten
hasta un `git rm --cached`).

## Contenido

- **`scripts_historicos/parsers/`** (7) — parsers previos a `parser.py` 22.0.
- **`scripts_historicos/auxiliares/`** (7) — auxiliares viejos (tiene su propio README).
- **`scripts_historicos/analisis/`** (1) — análisis histórico.
- **`diagnostico_viejo/`** (H272) — los diecisiete scripts y tablas de prueba de las sesiones H109 a H196 que estaban versionados en `scripts/diagnostico/` aunque el `.gitignore` los excluye. Pruebas previas a cambios del parser ya fusionados. Dos comentarios del código los citan: `clasificador_disposicion.py` (H177, `poc_b143_guard.py`) y `parser.py` (H196, `poc_b159_superficie`). En git quedan en el historial hasta el commit de H272-03.
- **`validacion_vieja/`** (H272) — `kappa_resultados.csv` (parser v43.3, 22/11/2026) y `kappa_resultados_v22.csv` (junio de 2026), corridas anteriores del κ contra la codificación manual. La vigente es `output/validacion/kappa_resultados_parte.csv`.
- **`funciones_retiradas/`** (H272) — las versiones de `parser.py`, `construir_catalogo.py` y `detectar_paginas.py` anteriores a la limpieza de H272, con las piezas sin uso que se sacan en H272-04.
- `335_y_336_ocr_legacy/` y `fosiles/` siguen versionados por decisión del operador (H272).

