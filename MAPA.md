# MAPA del pipeline — corpus-csjn

Grafo de dependencias **consume → produce** de `scripts/pipeline/`, y el orden de
ejecución que se deriva de él. Pensado para reconstruir el pipeline sin abrir cada
script ni adivinar el orden.

**Verificado en disco (jun-2026)** por inspección de los `DEFAULT_*`, los `.open()`
y los imports de cada script (greps + lectura de `derivar_partes.py` y
`check_regresion.py`). Lo que NO se pudo confirmar está marcado con ⚠.
**Actualizado H209 (jul-2026):** etapa `extraer_normas.py` (M59 paso 1) — sidecar
de normas citadas, insumo de `derivar_materia` v6.3.
**Actualizado H244 (dic-2026):** entradas que el mapa no nombraba, leídas en el código
(`DEFAULT_*`, `argv`, `add_argument` y los `open` de cada script): las dos tablas de
`_meta/jueces/` que lee `parser.py`, la fe de erratas del catálogo, los vocabularios de
materia y el corpus y `secciones_indices.csv` que recibe `cruzar_catalogo_y_mapa.py`.
**Actualizado H261 (dic-2026):** el paso previo al DAG, la conversión de los PDF a
`corpus/*.md` con `scripts/auxiliares/pdf_to_md_v2.py` y PyMuPDF 1.27.2.3.

---

## DAG

```
PDF de los tomos
  │
  └─ pdf_to_md_v2.py  (scripts/auxiliares/, PyMuPDF 1.27.2.3; fuera del orquestador, un volumen por vez)
       │
corpus/*.md
  │
  ├─ construir_catalogo.py     [corpus, suplemento*] → catalogo.csv, secciones_indices.csv
  │
  ├─ detectar_paginas.py       [corpus, catalogo]  → mapa_paginas.csv  (+ sidecars*)
  │
  └─ (los dos de arriba alimentan:)
       cruzar_catalogo_y_mapa.py [catalogo, mapa, corpus, secciones_indices]
                                 → fallos_localizados.csv  (+ _huerfanos, _resumen, _log.txt)

parser.py   [fallos_localizados, mapa_paginas, corpus, tablas de jueces*]
            → csjn_casos.csv, csjn_casos_textos.csv, csjn_casos_votos.csv,
              csjn_casos_zonas.csv, csjn_casos_editorial.csv          (5 CSV)

extraer_epilogos.py  [casos, zonas, corpus]        → csjn_casos_epilogo.csv
derivar_partes.py    [casos, epilogo]              → csjn_casos_partes.csv
extraer_normas.py    [casos, textos, votos]        → csjn_casos_normas.csv   (M59, H209)
extraer_voces.py     [casos, localización, corpus]  → csjn_casos_voces.csv (M86, H250)
derivar_materia.py   [casos, textos, normas, voces, vocabularios*] → csjn_casos_materia.csv
derivar_recursos.py  [casos, textos] + clasif.(lib) → csjn_casos_recursos.csv
derivar_dictamen.py  [casos, textos, recursos]     → csjn_casos_dictamen.csv (M81, H250)
derivar_inconstitucionalidad.py [casos, textos, recursos, localización, corpus, lecturas*] → csjn_casos_inconstitucionalidad.csv (M87, H258)
derivar_arbitrariedad.py [casos, textos, recursos, dictamen, voces] → csjn_casos_arbitrariedad.csv (M90, H308)

construir_bases.py   [casos, recursos, materia, partes, dictamen, arbitrariedad, inconstitucionalidad, votos] → csjn_base_por_caso.csv, csjn_base_por_juez.csv (H317)

⚠ parser_editorial.py  [catalogo]                  → (sin salida propia; librería, ver nota abajo)

generar_manifiesto.py  [lee toda la cadena]        → _manifest.json   (sella, no produce datos)
```
\* `detectar_paginas` también emite `_resumen`, `_filtradas`, `_inferidas`,
`_sin_banner`; el canónico que consume `cruzar` es `mapa_paginas.csv`.
\* Tablas de `_meta/`, escritas a mano y versionadas en git (ninguna etapa las genera):
- suplemento: `_meta/catalogo_suplemento_editorial.csv`, fe de erratas del catálogo (H189), con `--suplemento`.
- tablas de jueces: `_meta/jueces/jueces_csjn.csv` (patrones de los jueces desde B153, H191, variantes que se leen solo en el
  encabezado del voto desde la v47.13, B188, y períodos de los titulares desde la v46.0, H243) y `_meta/jueces/is_full_bench_vacio.csv`
  (fallos con `is_full_bench` vacío por adjudicación, B186, desde la v46.0) y `_meta/jueces/correcciones_posiciones.csv`
  (posiciones que el tomo corrige contra la firma impresa, leídas una por una, B198, desde H244). `parser.py` las lee
  al importarse, sin argumento. Si falta alguna, frena.
- vocabularios: `_meta/vocab_materia/` (`indice_normas`, `vocab_keywords`, `vocab_partes`,
  `vocab_objeto`, `vocab_coocurrencia`, `vocab_voces`, `vocab_terminos`, `vocab_originarias`), con `--vocab-dir`.
- lecturas: `_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv`, fallos que la regla no lee bien (M87, H258), con `--lecturas`, y `lecturas_tipo_de_norma.csv`, qué norma es cuando la frase no lo dice (H259), con `--normas-leidas`.

---

## Orden de ejecución (topológico)

1. `construir_catalogo.py`      — corpus → `catalogo.csv`, `secciones_indices.csv`
2. `detectar_paginas.py`        — corpus + catalogo → `mapa_paginas.csv` (el catálogo es obligatorio desde v1.02, H236: sin él el script sale con error)
3. `cruzar_catalogo_y_mapa.py`  — catalogo + mapa → `fallos_localizados.csv`
4. `parser.py`                  — localizados + mapa + corpus → los 5 CSV del parser
5. `extraer_epilogos.py`        — casos + zonas → `csjn_casos_epilogo.csv`
6. derivers (todos dependen de `parser.py`; desde H209 **materia depende además
   de extraer_normas** y, desde H250, **dictamen e inconstitucionalidad de recursos**, y desde H308 **arbitrariedad de recursos, dictamen y voces** — el resto son independientes entre sí):
   - `derivar_partes.py`    — casos + epilogo → `csjn_casos_partes.csv`
   - `extraer_normas.py`    — casos + textos + votos → `csjn_casos_normas.csv` (M59)
   - `derivar_materia.py`   — casos + textos + **normas** + **voces** → `csjn_casos_materia.csv`
   - `derivar_recursos.py`  — casos + textos → `csjn_casos_recursos.csv`
   - `derivar_dictamen.py`  — casos + textos + **recursos** → `csjn_casos_dictamen.csv` (M81)
   - `derivar_inconstitucionalidad.py` — casos + textos + **recursos** + localizados + corpus → `csjn_casos_inconstitucionalidad.csv` (M87)
   - `derivar_arbitrariedad.py` — casos + textos + **recursos** + **dictamen** + **voces** → `csjn_casos_arbitrariedad.csv` (M90)
7. `construir_bases.py`         — une lo de los pasos 4 y 6 → `csjn_base_por_caso.csv`, `csjn_base_por_juez.csv` (H317)
8. `generar_manifiesto.py`      — relee todo y sella `_manifest.json` (último paso)

`parser_editorial.py` → ver nota ⚠.

---

## Cómo correr la cadena

Desde H179 la cadena canónica se corre con el **orquestador**
`scripts/pipeline/correr_pipeline.py` (M42; v1.12 desde H317), que implementa
este grafo:

```powershell
python scripts\pipeline\correr_pipeline.py --plan            # dry-run: secuencia exacta, nada se ejecuta
python scripts\pipeline\correr_pipeline.py                   # cadena completa, una sola vez: parser → derivers → bases → gate (compara lo producido con el golden) → verificación del manifest (no sella)
python scripts\pipeline\correr_pipeline.py --solo-derivers   # sin parser (epilogos → partes → normas → voces → materia → recursos → dictamen → inconstitucionalidad → arbitrariedad)
python scripts\pipeline\correr_pipeline.py --consciente      # post-fix: tolera [FAIL], muestra el diff y FRENA
python scripts\pipeline\correr_pipeline.py --regolden        # tras adjudicar: congela golden (catorce CSV) + assert + re-sello; no vuelve a correr la cadena si nada cambió desde la última corrida completa
```

Gates automáticos: fail-fast por etapa · versiones en pre-flight (pin opcional
`--esperar "parser=24.0,..."`) · frescura post-etapa · **gate de regresión**
(`scripts/tests/check_regresion.py` v2.6: compara los catorce CSV contra el golden. Corrido suelto,
corre antes el parser y los nueve derivers en una carpeta temporal, con los mismos comandos del
orquestador. Desde H265 el orquestador, que acaba de correr la cadena, le pasa `output/parser/`
con `--carpeta` y la cadena no corre dos veces; en `--solo-derivers` sí la corre aparte, porque
el parser no se corrió; un cambio en un deriver, un clasificador o un vocabulario de materia frena igual
que un cambio del parser; si cambia un encabezado, las columnas que ya existían se comparan
celda por celda y las nuevas se informan aparte) · assert **golden == producción**
(sha256, los catorce CSV: 5 del parser y 9 de los derivers) en toda corrida · verificación del manifest en toda corrida
(desde v1.3, H237, la corrida normal y `--solo-derivers` no sellan: si el disco no coincide
con el sello frenan con código 4 y el manifest queda intacto; sella `--regolden`) ·
**huella de la última corrida completa** (H265): la corrida completa guarda en
`output/_tmp_corrida_cadena/` (local, ignorada por git) la huella sha256 de lo que lee la cadena
y el sha256 de los catorce CSV que produjo; `--regolden` congela `output/parser/` sin correr la
cadena solo si las dos cosas siguen iguales, y si no la corre y dice qué cambió
(`--forzar-cadena` la corre siempre) ·
**candado de documentación** (`scripts/tests/check_documentacion.py`, H231), siempre
último: compara README, CODEBOOK y MAPA con los datos; en `--regolden` un fallo frena
la corrida con el golden y el sello ya hechos, en la corrida normal solo informa.

**El parser en varios procesos** (H276): `parser.py` procesa los archivos de tomo en varios
procesos a la vez, tantos como núcleos tenga la máquina, y arma la salida en el orden de
siempre, así los cinco CSV salen iguales byte por byte. `--procesos N` fija la cantidad y
`--procesos 1` los procesa uno detrás del otro, como antes, para comparar. El orquestador y
`check_regresion.py` lo corren con la cantidad por defecto.

**Los derivers a la vez** (desde H276; hoy `correr_pipeline.py` v1.12, `check_regresion.py` v2.6): cada
deriver arranca apenas terminaron los que escriben lo que lee, así los que no dependen entre sí
corren a la vez (epílogos, normas y voces; después partes, materia y recursos; dictamen e
inconstitucionalidad, y arbitrariedad al final). Las dependencias salen de los comandos de `etapas_cadena()`, no
de una lista aparte. Cada deriver escribe solo su CSV, así los catorce salen iguales. Lo que imprime
cada uno sale entero cuando termina. `--derivers-de-a-uno` los corre uno detrás del otro, como antes.

**Los fallos repartidos dentro de cada deriver** (H278): `derivar_recursos`, `derivar_dictamen`,
`derivar_inconstitucionalidad` y `derivar_materia` leen cada fallo sin mirar los demás, así que
reparten los fallos entre los núcleos con `repartir()` de `comunes.py` y juntan el resultado en el
orden de siempre. Los CSV y lo que imprimen salen iguales. Cada uno tiene `--procesos N`; `--procesos 1`
los lee uno detrás del otro, como antes.

**Las dos bases listas para usar** (H317): `construir_bases.py` corre después de los derivers y, en
`--regolden`, otra vez justo antes de sellar. No está en `etapas_cadena()`, porque de esa lista sale el
golden y las bases no van ahí (D51). Van al sello. Que sean iguales a los archivos de donde salen lo
controla `scripts/tests/check_bases.py`, celda por celda y sin usar el código de la etapa.

**Corpus-drift** (H231): si hay `.md` en `corpus/` fuera del universo `source_file`,
el orquestador muestra una ALERTA con la lista al inicio y al final de la corrida y
sigue. Ya no frena; `--ignorar-corpus-drift` quedó sin efecto.

**Sello y fin de línea** (H237, M70): `generar_manifiesto.py` (v1.21) guarda el sha256 de los
bytes de cada archivo y se niega a sellar (código 3) si alguno de los 80 trae fin de línea de
Windows; nombra el archivo y no convierte nada. `--verify` falla también si
la lista de archivos del sello no es la que declara el código (H310, B229). Todas las etapas escriben con fin de línea Unix
en cualquier sistema. Para dejar un disco igual al repositorio está
`scripts/auxiliares/normalizar_fin_de_linea.py` (sin `--convertir` solo lee).

**Upstream (orden 1–3: catálogo, páginas, cruce) queda FUERA del orquestador v1:**
se corre a mano, en ese orden. Los comandos exactos de las catorce etapas, con sus
argumentos y todos desde la raíz, están en `README.md` (“Cómo reproducir el dataset”)
y en el README del paquete de Dataverse (“Reproducing the dataset”). El orquestador
necesita `scripts/tests/`, que no va en el paquete de Dataverse, así que ahí la cadena
se corre con esos comandos. La v2 lo incorpora cuando haya
tomos nuevos reales (leyendo las CLIs de esas etapas, hoy no leídas).

---

## Dependencias por script (verificado)

| script | consume | produce | tipo |
|---|---|---|---|
| `construir_catalogo.py` | `corpus/*.md`, `_meta/catalogo_suplemento_editorial.csv` (`--suplemento`) | `catalogo.csv`, `secciones_indices.csv` | etapa |
| `detectar_paginas.py` | `corpus/*.md`, `catalogo.csv` (obligatorio desde v1.02, argv) | `mapa_paginas.csv` + sidecars | etapa |
| `cruzar_catalogo_y_mapa.py` | `catalogo.csv`, `mapa_paginas.csv`, `corpus/*.md`, `secciones_indices.csv` (los dos últimos opcionales, argv) | `fallos_localizados.csv` (+ `_huerfanos`, `_resumen`, `_log.txt`) | etapa |
| `parser.py` | `fallos_localizados.csv`, `mapa_paginas.csv`, `corpus/*.md`, `_meta/jueces/jueces_csjn.csv`, `_meta/jueces/is_full_bench_vacio.csv`, `_meta/jueces/correcciones_posiciones.csv` | `csjn_casos`, `_textos`, `_votos`, `_zonas`, `_editorial` | etapa |
| `extraer_epilogos.py` | `csjn_casos.csv`, `csjn_casos_zonas.csv`, `corpus/*.md` | `csjn_casos_epilogo.csv` | etapa |
| `derivar_partes.py` | `csjn_casos.csv`, `csjn_casos_epilogo.csv` | `csjn_casos_partes.csv` | etapa |
| `extraer_normas.py` | `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_votos.csv` (+ `_norm` importado de `derivar_materia`) | `csjn_casos_normas.csv` | etapa (M59, H209) |
| `extraer_voces.py` | `csjn_casos.csv`, `fallos_localizados.csv`, `corpus/*.md` | `csjn_casos_voces.csv` | etapa (M86, H250) |
| `derivar_materia.py` | `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_normas.csv`, `csjn_casos_voces.csv`, `_meta/vocab_materia/` (7 tablas) | `csjn_casos_materia.csv` | etapa |
| `derivar_recursos.py` | `csjn_casos.csv`, `csjn_casos_textos.csv` + clasificadores | `csjn_casos_recursos.csv` | etapa |
| `derivar_dictamen.py` | `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_recursos.csv` | `csjn_casos_dictamen.csv` | etapa (M81, H250) |
| `derivar_inconstitucionalidad.py` | `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_recursos.csv`, `fallos_localizados.csv`, `corpus/*.md`, `_meta/inconstitucionalidad/` (2 tablas) | `csjn_casos_inconstitucionalidad.csv` | etapa (M87, H258) |
| `derivar_arbitrariedad.py` | `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_recursos.csv`, `csjn_casos_dictamen.csv`, `csjn_casos_voces.csv` | `csjn_casos_arbitrariedad.csv` | etapa (M90, H308) |
| `construir_bases.py` | `csjn_casos.csv`, `_recursos`, `_materia`, `_partes`, `_dictamen`, `_arbitrariedad`, `_inconstitucionalidad`, `_votos` | `csjn_base_por_caso.csv`, `csjn_base_por_juez.csv` | etapa (H317) |
| `parser_editorial.py` | `catalogo.csv` | — (librería; el CSV `csjn_editorial_indice_partes.csv` fue eliminado, M35) | librería del parser |
| `generar_manifiesto.py` | toda la cadena | `_manifest.json` | sello |

Nota M59: `extraer_normas` importa `derivar_materia` **como librería** (solo
`_norm`, fuente única de normalización) — dependencia de código, no de datos;
no hay ciclo: `derivar_materia` consume el **CSV** de `extraer_normas`, no su
módulo. RE_LEY (extracción de leyes numeradas) vive en `extraer_normas.py`
desde H209.

### Clasificadores = librerías, no etapas

`clasificador_admision.py`, `clasificador_causa.py`, `clasificador_via.py`,
`clasificador_disposicion.py` **no tienen `__main__` ni producen CSV propio**. Se
importan: `admision` y `via` toman `norm` de `disposicion`; y `derivar_recursos.py`
importa los cuatro (`disposicion`, `via_recurso`, `admisibilidad`,
`causa_inadmisibilidad`), trayéndose su `__version__`. La etapa con I/O es
`derivar_recursos`; los clasificadores son su lógica.

### comunes.py — funciones compartidas (H273)

Sin `__main__` ni CSV propio. Tiene una sola versión de tres funciones que antes estaban copiadas: `unir_cortes` (la palabra cortada con guion a fin de renglón), `kappa` (κ de Cohen) y `wilson` (intervalo de confianza). La importan `parser.py`, `clasificador_causa.py`, `clasificador_disposicion.py` (y con su `norm`, `clasificador_admision` y `clasificador_via`), `derivar_materia.py` y `derivar_dictamen.py` (y con su `limpiar`, `derivar_inconstitucionalidad`), además de scripts de validación y de la consulta, que suman `scripts/pipeline/` a `sys.path`. Test: `scripts/tests/test_comunes.py`.

### parser_editorial.py — librería del parser (CSV eliminado, M35)

Verificado: **no tiene `__main__`**, lo importa `parser.py` (`from parser_editorial import clasificar_editorial`, línea 28) y su comentario declara que consume `catalogo.csv`. El CSV histórico `csjn_editorial_indice_partes.csv` fue eliminado del pipeline (M35): ninguna corrida de la cadena lo produce y no figura entre los CSV canónicos del parser. La salida editorial vigente del parser es `csjn_casos_editorial.csv`.

---

## Cómo se mantiene este mapa

Hecho a mano contra el disco, no autogenerado. Al **agregar o reconectar una etapa**
del pipeline, actualizar la tabla y el orden — **y el orquestador** (`correr_pipeline.py`,
H179): este grafo es su especificación; mapa y orquestador se mueven juntos.
