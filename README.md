# corpus-csjn

[![DOI](https://img.shields.io/badge/DOI-10.7910%2FDVN%2FTJTVKW-blue)](https://doi.org/10.7910/DVN/TJTVKW)

Fallos, acordadas y resoluciones de la Corte Suprema de Justicia de la Nación (CSJN), Argentina, en formato de datos. El pipeline y las variables son de los fallos de los tomos 329 a 349 (2006 a 2026). De los fallos de 1863 a 2005 está el índice de sumarios de la Secretaría de Jurisprudencia, con tomo, página, fecha y carátula. Las acordadas (1863 a 2026) están en una tabla y en texto. Las resoluciones administrativas (1996 a 2026) están en una tabla, con el resumen de cada una.

Producto base de la tesis de Maestría en Teoría del Derecho Aplicada y Argumentación Jurídica (UBA), director Dr. Eugenio Sarrabayrouse: *"Diseño institucional y coordinación judicial. Un análisis comparado de los mecanismos de formación de mayorías en la Corte Suprema argentina frente al modelo estadounidense"*.

## Los datos

Para usar los datos no hace falta leer los scripts. Las partes 1 y 2 son 25 archivos CSV en dos carpetas. La parte 3 son las estadísticas oficiales de la Corte, en una carpeta por informe. La parte 4 son las acordadas, en una tabla y en texto. La parte 5 son las resoluciones administrativas, en una tabla. Cada tabla dice qué trae el archivo y qué script lo produce. El significado de cada columna está en el [CODEBOOK](CODEBOOK.md).

### 1. Los fallos publicados en la colección Fallos

Carpeta [`output/parser`](output/parser).

**Origen.** Los [tomos de la colección Fallos](https://sjservicios.csjn.gov.ar/sj/tomosFallos.do?method=iniciar) en PDF que publica la Secretaría de Jurisprudencia de la Corte. Son los tomos 329 a 349 (2006 a 2026), sin el 335 y el 336. Los datos son elaboración propia a partir de ese texto.

**Para empezar, abrir uno de estos dos archivos.** `csjn_base_por_caso.csv` tiene una fila por fallo, con los datos generales, lo que decidió la Corte, la materia, las partes, el uso del dictamen, la arbitrariedad y la inconstitucionalidad. `csjn_base_por_juez.csv` tiene una fila por juez y por fallo, con lo mismo más lo que votó cada juez. Los textos, las normas citadas y las voces están en sus propios archivos. Los dos se generan a partir de los otros catorce, que siguen siendo la fuente y se unen por la columna `caso_id_canonico`, salvo `csjn_casos_editorial.csv`, que va por tomo.

La tercera columna es para quien conoce la [Supreme Court Database (SCDB)](https://scdb.la.psu.edu/online-codebook), la base de la Corte Suprema de los Estados Unidos. La equivalencia es conceptual, no idéntica (CODEBOOK, capítulo 10).

| Archivo | Qué trae | Equivalente aproximado en la SCDB | Lo produce |
|---|---|---|---|
| [`csjn_base_por_caso.csv`](output/parser/csjn_base_por_caso.csv) | Una fila por fallo, lista para usar. Une los datos de siete de los archivos que siguen | La base por caso (*case-centered*) | [`construir_bases.py`](scripts/pipeline/construir_bases.py) |
| [`csjn_base_por_juez.csv`](output/parser/csjn_base_por_juez.csv) | Una fila por juez y por fallo, lista para usar. Trae lo que votó cada juez y todos los datos de la base por caso | La base por juez (*justice-centered*) | [`construir_bases.py`](scripts/pipeline/construir_bases.py) |
| [`csjn_casos.csv`](output/parser/csjn_casos.csv) | Los datos generales de cada fallo (carátula, fecha, tomo, jueces, tribunal de origen) | — | [`parser.py`](scripts/pipeline/parser.py) |
| [`csjn_casos_votos.csv`](output/parser/csjn_casos_votos.csv) | Qué votó cada juez en cada fallo, con el texto de su voto | *vote* | [`parser.py`](scripts/pipeline/parser.py) |
| [`csjn_casos_recursos.csv`](output/parser/csjn_casos_recursos.csv) | Qué decidió la Corte en cada fallo y por qué vía llegó el caso | *caseDisposition*, *partyWinning* y, para la vía, *jurisdiction* | [`derivar_recursos.py`](scripts/pipeline/derivar_recursos.py) |
| [`csjn_casos_materia.csv`](output/parser/csjn_casos_materia.csv) | De qué materia es cada fallo | *issueArea* | [`derivar_materia.py`](scripts/pipeline/derivar_materia.py) |
| [`csjn_casos_partes.csv`](output/parser/csjn_casos_partes.csv) | Quién recurrió y contra quién en cada fallo, cuando el tomo lo dice | *petitioner* y *respondent* | [`derivar_partes.py`](scripts/pipeline/derivar_partes.py) |
| [`csjn_casos_inconstitucionalidad.csv`](output/parser/csjn_casos_inconstitucionalidad.csv) | Qué norma se declaró inconstitucional, en los fallos que lo declaran o confirman | *declarationUncon* | [`derivar_inconstitucionalidad.py`](scripts/pipeline/derivar_inconstitucionalidad.py) |
| [`csjn_casos_arbitrariedad.csv`](output/parser/csjn_casos_arbitrariedad.csv) | En qué fallos la Corte deja sin efecto la sentencia por arbitraria | — | [`derivar_arbitrariedad.py`](scripts/pipeline/derivar_arbitrariedad.py) |
| [`csjn_casos_normas.csv`](output/parser/csjn_casos_normas.csv) | Qué normas cita cada fallo | *lawType* y *lawSupp* | [`extraer_normas.py`](scripts/pipeline/extraer_normas.py) |
| [`csjn_casos_dictamen.csv`](output/parser/csjn_casos_dictamen.csv) | Qué uso hizo la Corte del dictamen de la Procuración en cada fallo | — | [`derivar_dictamen.py`](scripts/pipeline/derivar_dictamen.py) |
| [`csjn_casos_voces.csv`](output/parser/csjn_casos_voces.csv) | Qué voces le puso el tomo a cada fallo | — | [`extraer_voces.py`](scripts/pipeline/extraer_voces.py) |
| [`csjn_casos_textos.csv`](output/parser/csjn_casos_textos.csv) | El texto de cada fallo (considerandos, parte dispositiva, firma y dictamen) | — | [`parser.py`](scripts/pipeline/parser.py) |
| [`csjn_casos_epilogo.csv`](output/parser/csjn_casos_epilogo.csv) | El texto que sigue a las firmas en cada fallo | — | [`extraer_epilogos.py`](scripts/pipeline/extraer_epilogos.py) |
| [`csjn_casos_zonas.csv`](output/parser/csjn_casos_zonas.csv) | En qué líneas del tomo está cada parte de cada fallo | — | [`parser.py`](scripts/pipeline/parser.py) |
| [`csjn_casos_editorial.csv`](output/parser/csjn_casos_editorial.csv) | Qué partes del tomo no son fallos | — | [`parser.py`](scripts/pipeline/parser.py) |

De las 5.894 filas de `csjn_casos.csv`, 5.737 son fallos. Las otras 157 son entradas en las que el tomo publica solo el sumario. Se distinguen por la columna `tipo_entrada`. Las dos bases listas para usar traen solo los fallos. En la base por juez los datos del fallo se repiten en la fila de cada juez, así que para contar fallos hay que usar la base por caso.

### 2. Lo que carga la Secretaría de Jurisprudencia de la Corte (sjconsulta)

Carpeta [`output/externos`](output/externos).

**Origen.** El sitio de consulta de la [Secretaría de Jurisprudencia de la Corte](https://sj.csjn.gov.ar/sj/). Los datos los carga la Secretaría y acá están pasados a tabla. Salen de dos páginas del sitio que cubren universos distintos, así que no conviene sumarlos entre sí.

Una celda vacía quiere decir que la Secretaría no cargó el dato, no que la respuesta sea no.

| Archivo | Qué trae | Origen | Lo produce |
|---|---|---|---|
| [`csjn_sjconsulta_acuerdos_fallos.csv`](output/externos/csjn_sjconsulta_acuerdos_fallos.csv) | Qué fallos firmó la Corte en cada acuerdo desde 2015, publicados o no | Secretaría de Jurisprudencia, [Acuerdos](https://sjconsulta.csjn.gov.ar/sjconsulta/acuerdos/consulta.html) | [`tabla_acuerdos_sjconsulta.py`](scripts/analisis/tabla_acuerdos_sjconsulta.py) |
| [`csjn_sjconsulta_acuerdos_fechas.csv`](output/externos/csjn_sjconsulta_acuerdos_fechas.csv) | Qué acuerdos hubo desde 2015 y cuántos fallos se firmaron en cada uno | Secretaría de Jurisprudencia, [Acuerdos](https://sjconsulta.csjn.gov.ar/sjconsulta/acuerdos/consulta.html) | [`tabla_acuerdos_sjconsulta.py`](scripts/analisis/tabla_acuerdos_sjconsulta.py) |
| [`csjn_sjconsulta_fallos.csv`](output/externos/csjn_sjconsulta_fallos.csv) | Cómo clasificó la Secretaría cada fallo desde 2006 (materia, sentido de la decisión, tipo de recurso, normas y votos) | Secretaría de Jurisprudencia, [Sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/consultaSumarios/consulta.html) | [`sjconsulta_sin_funcionarios.py`](scripts/validacion/sjconsulta_sin_funcionarios.py) |
| [`csjn_sjconsulta_fallos_historico.csv`](output/externos/csjn_sjconsulta_fallos_historico.csv) | Los sumarios y fallos de 1863 a 2005 (tomo, página, fecha y carátula). La clasificación de la Secretaría está solo en 2.735 de las 85.903 filas | Secretaría de Jurisprudencia, [Sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/consultaSumarios/consulta.html) | [`sjconsulta_sin_funcionarios.py`](scripts/validacion/sjconsulta_sin_funcionarios.py) |
| [`csjn_sjconsulta_votos.csv`](output/externos/csjn_sjconsulta_votos.csv) y [`csjn_sjconsulta_votos_anios.csv`](output/externos/csjn_sjconsulta_votos_anios.csv) | Cómo votó cada juez en los fallos de 1983 a 2026, según la Secretaría, y cuántos fallos de cada año tienen los votos cargados. Son muy pocos antes de 1990 y menos de la mitad en 1990 y de 2012 a 2016 | Secretaría de Jurisprudencia, [Sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/consultaSumarios/consulta.html) | [`tabla_votos_sjconsulta.py`](scripts/analisis/tabla_votos_sjconsulta.py) |
| [`csjn_sjconsulta_cobertura.csv`](output/externos/csjn_sjconsulta_cobertura.csv) y [`csjn_sjconsulta_cobertura_historico.csv`](output/externos/csjn_sjconsulta_cobertura_historico.csv) | Cuántas filas de las dos tablas anteriores tienen cada dato, año por año | Secretaría de Jurisprudencia, [Sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/consultaSumarios/consulta.html) | [`sjconsulta_sin_funcionarios.py`](scripts/validacion/sjconsulta_sin_funcionarios.py) |
| [`csjn_casos_sjconsulta.csv`](output/externos/csjn_casos_sjconsulta.csv) | Qué secretaría de la Corte intervino en cada fallo de la parte 1 y cómo se lo clasificó (competencia, tipo de recurso, sentido y remisión) | Secretaría de Jurisprudencia, [Sumarios](https://sjconsulta.csjn.gov.ar/sjconsulta/consultaSumarios/consulta.html), unida con la parte 1 | [`datos_sjconsulta_por_fallo.py`](scripts/analisis/datos_sjconsulta_por_fallo.py) |

### 3. Las estadísticas oficiales de la Corte (Oficina de Estadísticas)

Carpeta [`output/externos/oficina_estadisticas`](output/externos/oficina_estadisticas).

**Origen.** Los [informes de la Oficina de Estadísticas de la Corte](https://www.csjn.gov.ar/transparencia/datos-estadisticos), que se publican en PDF y en tableros de Tableau. Los números son los de los tableros, pasados a tabla.

Cuentan todo lo que ingresa y todo lo que se resuelve, no solo los fallos publicados. Son totales y no traen los casos uno por uno. **Para empezar, abrir el [`LEEME.md`](output/externos/oficina_estadisticas/LEEME.md).** Los produce [`descargar_oficina_estadisticas.py`](scripts/auxiliares/descargar_oficina_estadisticas.py).

| Informe | Ingresados | Resueltos |
|---|---|---|
| Anuario 2025 | [carpeta](output/externos/oficina_estadisticas/anuario_2025_casos_ingresados) | [carpeta](output/externos/oficina_estadisticas/anuario_2025_casos_resueltos) |
| Anuario 2024 | [carpeta](output/externos/oficina_estadisticas/anuario_2024_casos_ingresados) | [carpeta](output/externos/oficina_estadisticas/anuario_2024_casos_resueltos) |
| Primer semestre de 2026 | [carpeta](output/externos/oficina_estadisticas/informe_semestre_1_2026_casos_ingresados) | [carpeta](output/externos/oficina_estadisticas/informe_semestre_1_2026_casos_resueltos) |
| Primer semestre de 2025 | [carpeta](output/externos/oficina_estadisticas/informe_semestre_1_2025_casos_ingresados) | [carpeta](output/externos/oficina_estadisticas/informe_semestre_1_2025_casos_resueltos) |

El informe temático sobre el IWECS, el sistema de presentación web de recursos, tiene [su propia carpeta](output/externos/oficina_estadisticas/informe_tematico_iwecs).

### 4. Las acordadas de la Corte

Carpeta [`output/externos/acordadas`](output/externos/acordadas).

**Origen.** La página de [acordadas](https://www.csjn.gov.ar/decisiones/acordadas) del sitio de la Corte Suprema. Los datos de la tabla son los que declara el sitio y el texto sale de los PDF que publica.

Son las 4.694 que el sitio tenía el 27 de diciembre de 2026, de 1863 a 2026. La [tabla](output/externos/acordadas/csjn_acordadas.csv) las trae todas, con fecha, número, resumen, expediente y enlace al PDF. El texto está en 3.099. Las otras 1.595 son manuscritas y no se pudieron leer. Otra [tabla](output/externos/acordadas/csjn_acordadas_temas.csv) dice el tema de cada una, que no lo carga la Corte. Lo pone un programa por las palabras del resumen. No son fallos y no se suman con ellos. **Para empezar, abrir el [`LEEME.md`](output/externos/acordadas/LEEME.md).** Las arma [`tabla_acordadas_csjn.py`](scripts/analisis/tabla_acordadas_csjn.py).

### 5. Las resoluciones administrativas de la Corte

Carpeta [`output/externos/resoluciones`](output/externos/resoluciones).

**Origen.** La página de [resoluciones](https://www.csjn.gov.ar/decisiones/resoluciones) del sitio de la Corte Suprema. Los datos de la tabla son los que declara el sitio.

Son las 102.722 que el sitio tenía el 29 de diciembre de 2026, de octubre de 1996 a diciembre de 2026. Tratan de personal, contrataciones, partidas, vehículos, feriados y convenios. La [tabla](output/externos/resoluciones/csjn_resoluciones.csv) trae fecha, número, resumen, expediente, tema y enlace al PDF. El texto completo hay que verlo en el PDF. No son fallos ni acordadas y no se suman con ellos. **Para empezar, abrir el [`LEEME.md`](output/externos/resoluciones/LEEME.md).** Las baja [`descargar_resoluciones_csjn.py`](scripts/validacion/descargar_resoluciones_csjn.py) y las arma [`tabla_resoluciones_csjn.py`](scripts/analisis/tabla_resoluciones_csjn.py).

### El resto de los CSV

Los demás CSV del repositorio son pasos intermedios, tablas que lee el pipeline, controles, mediciones y material de trabajo. No hacen falta para usar estos datos.

## Dataset publicado

El corpus está disponible como dataset académico de acceso libre:

> **Rubinetti, Guillermo (2026).** *corpus-csjn: A Structured Dataset of Argentine Supreme Court Rulings, Volumes 329–349 (2006–2026).* Harvard Dataverse. <https://doi.org/10.7910/DVN/TJTVKW>

Licencia: CC-BY 4.0 para los datos y MIT para el código (ver [Licencias](#licencias)).

## Consulta en línea (beta)

<https://corpus-csjn.streamlit.app/> permite consultar los datos sin descargar nada. Tiene seis pestañas, una para analizar los votos de 2006 a 2026 (por juez, año e integración, unanimidad y disidencias, regla de mayoría, acuerdo entre pares, conjueces), una para filtrar y descargar las bases por caso y por juez, tres para buscar en los históricos, en las acordadas y en las resoluciones y una con las estadísticas oficiales. La de los históricos tiene además los votos que carga la Secretaría de Jurisprudencia, con sus gráficos. Lee la rama main de este repo y dice con qué versión del parser. Es una beta: los errores y las sugerencias se reciben como issues desde la misma app. Código en `scripts/consulta/`.

## Qué es

Un pipeline en Python que toma los `.md` de los Tomos de Fallos de la CSJN (publicación oficial de la Secretaría de Jurisprudencia) y produce un dataset estructurado con metadatos por fallo, organizado en ejes analíticos separados:

- **Composición y voto:** firmantes, `voting_pattern` (unánime, disidencia, según su voto, mixed), número de jueces / titulares / disidencias, votos individuales denormalizados.
- **Eje de mérito:** `is_merit_decision` — si la Corte decidió el fondo; la SCDB no tiene un campo así — derivado del gate del clasificador como fuente única, con `is_originaria` como rama propia.
- **Eje de disposición:** `disposicion` (multiclass fino: revoca, confirma, deja sin efecto, nulidad, no-fondo, no-revisión, etc.).
- **Eje de admisibilidad / gatekeeping:** `admisibilidad` (admite / inadmite / no aplica) y `causa_inadmisibilidad` (vocabulario controlado: por qué la Corte no entra al fondo) y `causa_fuente` (si la causa la da el fallo o el dictamen al que remite).
- **Vía y queja:** `via_recurso` (extraordinario / ordinario / salto de instancia), `via_fuente` (de dónde sale), `es_queja`, `acceso_mixto`, `queja_resultado`.
- **Cuestión federal, materia, partes:** `tipo_cuestion_federal`; `materia` inferida; recurrente/recurrido y sus roles; tribunal de origen; fecha; y zonas de texto (dictamen, considerandos, parte dispositiva, firma).

El objetivo metodológico es producir el equivalente argentino del [Supreme Court Database (SCDB)](http://scdb.wustl.edu/) para análisis cuantitativo de patrones de decisión de la CSJN.

La SCDB tiene dos direcciones. En [scdb.la.psu.edu](https://scdb.la.psu.edu) están los datos y el codebook. [scdb.wustl.edu](http://scdb.wustl.edu/) es el sitio anterior y tiene el [análisis en línea](http://scdb.wustl.edu/analysis.php).

## Estado actual

- **Versión del parser:** v58.0
- **Universo procesable:** 19 tomos (329–349, excluidos 335 y 336, cuyas firmas de votos son imagen: ver §11 del CODEBOOK)
- **Casos:** 5.894 (5.737 fallos + 136 sumarios con link a fallo + 21 sumarios editoriales)
- **Votos individuales:** 28.169
- **Zonas de texto:** 138.121
- **Zonas editoriales:** 152
- **Normas citadas:** 15.187
- **Manifiesto:** `_manifest.json` sella 80 artefactos `[CLEAN]` (sello H318 sobre el dataset de parser v58.0; el sello H237, sobre la v45.0, verificaba igual en su disco, en un clon limpio de Linux y en el paquete de Dataverse)

Versiones de la cadena: parser `58.0` · extraer_epilogos `0.5` · extraer_normas `1.2` · derivar_partes `0.18` · extraer_voces `1.0` · derivar_materia `6.3` · derivar_recursos `1.3` · derivar_dictamen `1.3` · derivar_inconstitucionalidad `2.3` · derivar_arbitrariedad `1.0` · construir_bases `1.0` · clasificador_disposicion `1.23` · clasificador_via `0.3` · clasificador_admision `0.4` · clasificador_causa `0.10` · generar_manifiesto `1.21` · correr_pipeline `1.12`.

### Validación

La validación principal es un censo contra la base de sumarios de la Secretaría de Jurisprudencia de la Corte (sjconsulta), un codificador externo e independiente del pipeline (CODEBOOK §9.1). Lo que esa base carga de cada fallo (secretaría, competencia, tipo de recurso, sentido y remisión) está en `output/externos/csjn_casos_sjconsulta.csv`, fuera de los catorce CSV sellados (CODEBOOK §9.2). La tabla de SJ por fallo desde 2006, sin los datos de quienes cargan la base, está en `output/externos/csjn_sjconsulta_fallos.csv`, con lo que trae cada año en `csjn_sjconsulta_cobertura.csv`, y la de 1863 a 2005 en `csjn_sjconsulta_fallos_historico.csv` y `csjn_sjconsulta_cobertura_historico.csv` (CODEBOOK §9.3).

| Variable | N | Acuerdo | κ |
|---|---|---|---|
| Posición de cada juez | 10.359 posiciones en 2.492 fallos | 99,7 % | **0,987** |
| Posición de cada juez, modo estricto | 10.367 posiciones | 99,6 % | **0,985** |
| Mérito (fondo / no fondo) | 2.999 | 97,7 % | **0,947** |
| Disposición | 3.140 | 95,3 % | **0,936** |
| Queja | 4.914 | 94,6 % | **0,891** |
| Vía del recurso | 3.836 | 96,5 % | **0,933** |
| Competencia originaria | 5.086 | 99,4 % | **0,971** |
| Norma declarada inconstitucional | 5.244 | 99,4 % | **0,898** |
| Arbitrariedad de sentencia | 5.075 | 92,4 % | **0,792** |

El primer renglón de posiciones compara los jueces que están en las dos fuentes, y el modo estricto cuenta como desacuerdo al juez que está en una sola. El panel (el conjunto de jueces) es el mismo en 2.484 fallos y distinto en 8 (M69). La cobertura depende del período, porque antes de 2015 SJ cargó los votos de pocos fallos. De 2006 a 2014 se comparan 234 de 3.123 fallos (7,5 %); de 2015 a 2021, 1.534 de 1.791 (85,7 %); de 2022 a 2026, 722 de 806 (89,6 %). Los otros 17 fallos tienen fecha anterior a 2006 o no tienen una que el script lea, y de ellos se comparan 2. Quedan afuera 59 fallos con conjueces y 15 cuya página SJ comparte con otra sentencia (CODEBOOK §9.1). Cifras sobre parser v57.0 (las de mérito y disposición, recalculadas en H312), calculadas desde la tabla publicada `csjn_sjconsulta_fallos.csv`, así que se repiten desde un clon (H269). La vía tiene una brecha de detección chica (21 fallos sin vía en el corpus que el análisis de SJ registra como extraordinario u ordinario; eran 187 antes de H250). Parte ganadora y reenvío no tienen contraparte en SJ; para esas dos variables vale la validación manual previa sobre una muestra de 300 entradas, contada sobre sus 298 fallos (κ 0,804 y 0,778, este último no reportable; CODEBOOK §9).

### Eje de mérito

Tras el cierre de M39 (paso 3, H178), `is_merit_decision` se deriva del gate del clasificador (`es_revision_fondo`) como fuente única para todo el corpus; la divergencia entre ambas capas es **0 por construcción**.

Las cifras de esta sección y las de admisibilidad, vía y queja, materia y partes se cuentan sobre las 5.894 entradas, fallos y sumarios. Los 157 sumarios llevan `0`, `sin_marcador`, `no_aplica` o vacío en estas variables (M78), así que sobre los 5.737 fallos los porcentajes son otros.

`is_merit_decision = 1`: **3.059** (51,9 %) · `= 0`: 2.835 (48,1 %), idéntico a `es_revision_fondo = si`: 3.059.
`is_originaria = 1`: **780** (13,2 %).

### Disposición (`disposicion`), eje de mérito canónico

Derivado por `derivar_recursos` / `clasificador_disposicion`. Distribución sobre los 5.894 casos (12 valores). `hace_lugar_demanda` y `rechaza_demanda` son los fallos en que la Corte resuelve ella misma la demanda, casi siempre en competencia originaria:

`no_fondo` 1.699 · `deja_sin_efecto` 1.390 · `revoca` 944 · `no_revision_competencia` 612 · `confirma` 554 · `no_revision_procesal` 393 · `hace_lugar_demanda` 116 · `rechaza_demanda` 80 · `nulidad` 49 · `nulidad_concesion` 43 · `grant_remand_implicito` 10 · `modifica` 4.

### Admisibilidad y gatekeeping

`admisibilidad`: `admite` 3.008 (51,0 %) · `sin_marcador` 1.280 (21,7 %) · `inadmite` 831 (14,1 %) · `no_aplica` 775 (13,1 %).

`causa_inadmisibilidad` separa el **gate** (por qué la Corte no entra al fondo) de la **acción** (`disposicion`). Vocabulario controlado, anclado al recurso efectivamente decidido. Distribución (28 valores):

`ART_280` 220 · `SIN_CUESTION_FEDERAL` 119 · `CUESTION_ABSTRACTA` 89 · `FALTA_SENTENCIA_DEFINITIVA` 86 · `FALTA_FUNDAMENTACION_AUTONOMA` 60 · `FUERA_DE_TERMINO` 26 · `QUEJA_IMPROCEDENTE` 26 · `ACORDADA_4_2007` 25 · `RECURSO_ORDINARIO_SIN_REQUISITOS` 22 · `RECURSO_ORDINARIO_DESIERTO` 16 · `CADUCIDAD_INSTANCIA` 15 · `DEPOSITO_PREVIO` 14 · `CUESTION_FEDERAL_NO_INTRODUCIDA` 13 · `INTERPOSICION_INCORRECTA` 12 · `DESISTIMIENTO` 12 · `PAGO_SIN_RESERVA` 11 · `FALTA_FIRMA_O_PERSONERIA` 11 · `SUPERIOR_TRIBUNAL_DE_LA_CAUSA` 9 · `INADMISIBLE_SIN_CAUSAL_EXPLICITA` 9 · `FALTA_GRAVAMEN` 7 · `SALTO_DE_INSTANCIA_SIN_REQUISITOS` 6 · `RECURRENTE_PROFUGO` 5 · `CASO_NO_JUSTICIABLE` 5 · `RECURSO_CONDICIONADO` 4 · `REMITE_PRECEDENTE` 3 · `INADMISIBLE_REMITE_DICTAMEN` 2 · `LAUDO_IRRECURRIBLE` 2 · `SUPERINTENDENCIA` 2.

`INADMISIBLE_SIN_CAUSAL_EXPLICITA` es un residual del programa, no un rechazo sin fundamentos. Leídos los 484 que tenía hasta H250, los 245 que rechazaban un recurso dan una razón o remiten a un dictamen o precedente que la da. Los otros 239 no eran rechazos de un recurso.

Cuando la Corte remite al dictamen, la causa se lee en el dictamen y `causa_fuente` vale `dictamen`. En esos casos la causa es menos segura que la que da el fallo, porque los dictámenes suelen sumar motivos.

No todo "se desestima" es una inadmisibilidad. En 11 fallos la Corte contesta la cuestión, por sí o remitiendo al dictamen o a un precedente, y el recurrente pierde. Desde H250 están como `admite`, 9 con `disposicion = confirma` y 2 como competencia.

Invariante (post-M26): `causa_inadmisibilidad != "" ⇔ admisibilidad = inadmite` (**831** casos, 14,1 %; se cumple en los 5.894).

### Vía y queja

`via_recurso`: `recurso_extraordinario` 3.680 (62,4 %) · `recurso_ordinario` 390 (6,6 %) · `salto_de_instancia` 11 (0,2 %) · vacío 1813.
`es_queja = 1`: 2.351 (39,9 %). `queja_resultado` (sobre las quejas): `hace_lugar` 1.237 · `desestima` 510 · `procedente` 206 · `admisible` 103 · `agreguese` 70 · resto ≤ 18 · vacío 163.

### Inconstitucionalidad

`csjn_casos_inconstitucionalidad.csv` tiene solo los fallos en que la Corte declara inconstitucional una norma o confirma la sentencia que la había declarado, 157, uno por fila. El fallo que está es un 1 y el que no está es un 0. Guarda dónde está dicho, de quién es la norma, qué norma es (ley, decreto, resolución, ordenanza) y la frase. No entra el que rechaza la apelación sin decidir sobre la constitucionalidad. Incluye los fallos que remiten a un precedente o al dictamen, por el sumario que imprime el tomo. Una parte sale de la lectura de los fallos (`_meta/inconstitucionalidad/`; CODEBOOK §7).

`inconstitucionalidad`: `declara` 116 · `confirma` 41.

`inconst_norma`: `ley` 78 · `decreto` 27 · `resolucion` 18 · `ley|decreto` 8 · `ley|resolucion` 7 · `ordenanza` 6 · `decreto|resolucion` 3 · `constitucion` 2 · `convenio` 2 · `constitucion|ley` 1 · `ley|decreto|resolucion` 1 · `omision` 1 · vacío 3.

### Arbitrariedad

`csjn_casos_arbitrariedad.csv` dice en qué fallos la Corte aplica la doctrina de la arbitrariedad para dejar sin efecto o revocar la sentencia apelada. Guarda dónde está dicho, qué señal lo mostró y la frase. Es distinto de `tipo_cuestion_federal`, que marca la arbitrariedad también cuando solo la alega la parte.

`arbitrariedad`: `1` 1.302 · `0` 4.435 · vacío 157.

`arb_fuente`: `considerandos` 662 · `dictamen` 526 · `sumario` 114.

Es una regla y se equivoca. Contra la marca de la Secretaría de Jurisprudencia coincide en ocho de cada diez fallos que marca y encuentra cerca de nueve de cada diez que ella marca (CODEBOOK §9.1). Sirve para comparar años o materias. Para afirmar que un fallo es de arbitrariedad hay que leerlo.

### Materia (inferida)

`derivar_materia` (lectura del tribunal de origen, del texto, de las voces y del dictamen; las causas originarias incluidas desde H251). 16 valores, uno de ellos `procedimiento`, que no es un tema y marca los fallos que solo resuelven una cuestión del proceso (`materia_fuente` dice cuál, por ejemplo `procedimiento:caducidad`):

`civil_comercial` 1.179 · `contencioso_administrativo` 999 · `penal` 1.077 · `laboral` 522 · `previsional` 396 · `tributario` 583 · `ambiental` 142 · `constitucional` 52 · `electoral` 58 · `consumo` 68 · `salud` 105 · `procedimiento` 126 · `cambiario` 8 · `lesa_humanidad` 4 · `penal_tributario` 2 · `penal_cambiario` 3 · vacío 570 (9,7 %; `sin_clasificar` 399, `no_aplica` 157, `sui_generis` 8, `residual` 6).

### Partes (recurrente / recurrido)

`derivar_partes` (deriva del epílogo + carátula). Rol del recurrente (10 valores): `actora` 591 · `demandada` 517 · `penal` 394 · `mp_fiscal` 90 · `por_derecho_propio` 45 · `codemandada` 35 · `querellante` 25 · `mp_defensa` 14 · `solo_letrado` 10 · `coactora` 7 · sin rol 4.166. Cobertura del epílogo (`csjn_casos_epilogo.csv`): `ok` 4.736 / 5.737 fallos (82,6 %).

### Outcome (legacy)

`outcome` es el campo plano heredado, **congelado como legacy** tras el refactor M26 (los ejes canónicos son `disposicion` + `admisibilidad` + `causa_inadmisibilidad`). Se conserva por continuidad. Está solo en `csjn_casos.csv`. Hasta H317 `csjn_casos_votos.csv` traía una copia, que sigue en la versión 6.0 de Dataverse. Distribución (22 valores):

`hace_lugar` 1420 · `competencia` 958 · `desestima` 822 · `procedente` 772 · `confirma` 359 · `otro` 303 · `revoca` 371 · `rechaza` 286 · `abstracto` 119 · `deja_sin_efecto` 91 · `nulidad` 44 · `mal_concedido` 42 · `nulidad_concesion` 31 · `inadmisible_280` 24 · `inadmisible` 23 · `improcedente` 23 · `sin_dispositivo` 0 · `caducidad` 17 · `desierto` 12 · `desistimiento` 10 · `cautelar` 6 · `inadmisible_acordada_4` 4.

### Voting pattern y posiciones

`unanime` 3.508 (61,1 %) · `disidencia` 1.151 (20,1 %) · `segun_su_voto` 766 (13,4 %) · `mixed` 312 (5,4 %) · `sin_firma` 0 (+ 157 sumarios). `division_por_cuestiones` (desde v53.0) vale 1 en 5 fallos: la Corte divide la decisión en puntos y en cada uno votan todos, también el que perdió en el anterior.

`posicion` (votos): `mayoria` 24.224 · `según su voto` 1.600 · `en disidencia` 2.055 · `en disidencia parcial` 290. Fuente, la firma impresa completada por el encabezado del voto (desde v43.3). Cuando un juez se remite a su voto o disidencia solo dentro del voto común, la frase va en `remision_en_texto` (desde v48.0). Si se remite a una disidencia queda en disidencia (desde v55.0); si se remite a un voto, la posición no cambia. Las excepciones leídas en el tomo están en `_meta/jueces/correcciones_posiciones.csv` (B179, CODEBOOK §11).

## Estructura del repositorio

```
corpus-csjn/
├── README.md                          ← este archivo
├── DEUDA_TECNICA.md                   ← tablero de la deuda abierta (generado desde deuda/, no se edita a mano)
├── deuda/                             ← un archivo por deuda abierta (deuda/B171.md), la convención y las decisiones pendientes
├── DEUDA_CERRADA.md                   ← deuda técnica cerrada, con su índice, y las secciones históricas de la DEUDA
├── BITACORA.md                        ← log cronológico de sesiones
├── CHANGELOG.md                       ← cambios versionados al pipeline
├── MAPA.md                            ← mapa de arquitectura + orden de ejecución (spec del DAG)
├── CODEBOOK.md                        ← diccionario de variables, valores, validación y limitaciones
├── LICENSE                            ← licencia del código (MIT)
├── LICENSE-DATA                       ← licencia de los datos y la documentación (CC-BY 4.0)
├── requirements.txt                   ← dependencias de Python (pandas para la cadena; numpy y openpyxl para la validación)
├── scripts/
│   ├── pipeline/                      ← pipeline productivo + orquestador + sello
│   │   ├── correr_pipeline.py         ← orquestador de la cadena (v1.12)
│   │   ├── parser.py                  ← parser principal (v58.0)
│   │   ├── parser_editorial.py        ← zonas editoriales (librería)
│   │   ├── construir_catalogo.py      ← catálogo (etapa de localización)
│   │   ├── detectar_paginas.py        ← mapa de páginas (etapa de localización)
│   │   ├── cruzar_catalogo_y_mapa.py  ← localizador (etapa de localización)
│   │   ├── extraer_epilogos.py        ← extrae epílogos (v0.5)
│   │   ├── extraer_normas.py          ← normas citadas (v1.2)
│   │   ├── derivar_partes.py          ← recurrente/recurrido (v0.18)
│   │   ├── derivar_materia.py         ← materia inferida (v6.3)
│   │   ├── derivar_recursos.py        ← disposición/admisibilidad/causa/vía (v1.3)
│   │   ├── extraer_voces.py           ← voces de los sumarios del tomo (v1.0)
│   │   ├── derivar_dictamen.py        ← uso del dictamen de la Procuración (v1.3)
│   │   ├── derivar_inconstitucionalidad.py ← normas declaradas inconstitucionales (v2.3)
│   │   ├── derivar_arbitrariedad.py   ← fallos que aplican la doctrina de la arbitrariedad (v1.0)
│   │   ├── construir_bases.py         ← une los CSV en las dos bases listas para usar, por caso y por juez (v1.0)
│   │   ├── clasificador_disposicion.py ← lógica de disposición/mérito (v1.23, librería)
│   │   ├── clasificador_admision.py   ← lógica de admisibilidad (v0.4, librería)
│   │   ├── clasificador_causa.py      ← lógica de causa de inadmisibilidad (v0.10, librería)
│   │   ├── clasificador_via.py        ← lógica de vía del recurso (v0.3, librería)
│   │   ├── comunes.py                 ← unión de palabras cortadas, κ de Cohen e intervalo de Wilson, una sola versión de cada uno (v1.0, librería)
│   │   └── generar_manifiesto.py      ← sella output/parser/_manifest.json (v1.21)
│   ├── validacion/                    ← confiabilidad: censo contra sjconsulta + gold n300 (ver su README)
│   │   ├── cruce_sjconsulta.py        ← baja sjconsulta y cruza posiciones
│   │   ├── kappa_sjconsulta.py        ← κ de posiciones contra SJ, desde la tabla publicada
│   │   ├── sjconsulta_publicada.py    ← lectura de la tabla publicada de SJ para los κ
│   │   ├── comparar_fuentes_sjconsulta.py ← los κ contra SJ con el cache y con la tabla publicada, lado a lado
│   │   ├── kappa_inconstitucionalidad.py ← κ de la inconstitucionalidad contra SJ
│   │   ├── kappa_arbitrariedad.py     ← κ de la arbitrariedad contra SJ
│   │   ├── cruce_anuario_acuerdos.py  ← los totales de los acuerdos contra los de la Oficina de Estadísticas
│   │   ├── kappa_via_sjconsulta.py    ← κ de vía, queja y originaria contra SJ, solo con archivos versionados
│   │   ├── kappa_disposicion_via_sj.py ← κ de disposición, mérito, vía y queja contra SJ
│   │   ├── kappa_confiabilidad.py     ← κ contra el gold n300
│   │   ├── kappa_sjconsulta_posiciones.py ← κ de posiciones contra SJ sobre el csjn_casos.csv vigente y cambios desde H221
│   │   ├── validar_full_bench_sjconsulta.py ← is_full_bench y titulares_ausentes contra SJ
│   │   ├── sjconsulta_sin_funcionarios.py ← tabla de SJ por fallo sin los datos de quienes la cargan, y prueba de que no se pierde nada más
│   │   ├── descargar_acuerdos_sjconsulta.py ← listado de fallos de cada acuerdo de la Corte desde 2015 (sjconsulta), a una carpeta local
│   │   ├── descargar_resoluciones_csjn.py ← listado de resoluciones administrativas de la Corte desde 1996 (csjn.gov.ar), a una carpeta local
│   │   ├── check_m55_quorum.py · validar_m68.py ← candados de quórum (M55) y de encabezado × posición (M68)
│   │   ├── medir_b206.py · medir_b207.py ← medición de B206 (firma del fallo anterior) y B207 (sumario con fallo impreso)
│   │   └── descargar_sjconsulta.py · build_m20.py · validar_H120.py · analizar_validacion_M20.py · superficie_b177.py · superficie_b179.py
│   ├── analisis/                      ← análisis para la tesis (M67, secretarías) y tablas de datos externos
│   │   ├── tabla_votos_sjconsulta.py  ← arma la tabla de los votos que carga la Secretaría de Jurisprudencia
│   │   ├── tabla_acordadas_csjn.py    ← arma output/externos/acordadas/ (tabla y .md)
│   │   ├── tabla_temas_acordadas.py   ← el tema de cada acordada, por las palabras del resumen
│   │   └── tabla_resoluciones_csjn.py ← arma output/externos/resoluciones/ (tabla y años)
│   ├── auxiliares/                    ← herramientas de mantenimiento (tablero de la deuda, paquete de Dataverse)
│   │   ├── descargar_acordadas.py · medir_acordadas.py · convertir_acordadas.py ← bajan las acordadas (csjn.gov.ar), miden los PDF y los pasan a .md, en una carpeta local
│   │   ├── sellar_externos.py         ← sello de los CSV de output/externos/, separado del sello del dataset; --verify compara
│   │   ├── normalizar_fin_de_linea.py ← pasa a fin de línea Unix los archivos del disco que quedaron con el de Windows
│   │   └── pdf_to_md_v2.py            ← convierte los PDF de los tomos en los .md de corpus/ (con PyMuPDF 1.27.2.3)
│   ├── tests/                         ← harness de regresión + gates
│   │   ├── check_regresion.py         ← regresión contra el golden, los catorce CSV (v2.6)
│   │   ├── correr_candados.py         ← corre todos los candados de una vez, con --solo y --sin; saltea la regresión si no cambió nada de lo que lee la cadena (--forzar-regresion la corre igual); muestra el porcentaje y lo que falta de cada candado y del total con los tiempos de la última corrida (output/_tmp_tiempos_candados/); salidas en output/_tmp_candados/ (v0.18)
│   │   └── test_*.py · gate_manifiesto.py · check_*.py   (en cada PR los corre GitHub, .github/workflows/controles.yml)
│   ├── auditoria/                     ← auditor canónico (+ PoCs por sesión)
│   │   └── auditar_fallo.py
│   ├── diagnostico/                   ← PoCs y diagnósticos por sesión (H0NN/, B0NN/)
│   │   └── extraer_caso.py            ← extrae considerando+por_ello de un fallo
│   ├── consulta/                      ← consulta para terceros en Streamlit, en beta: análisis de los votos por juez, año e integración, filtrar y descargar las bases, y búsqueda en históricos, acordadas y resoluciones (app.py v0.13, analisis.py, filtrar.py, vista_filtrar.py, criterios.csv, externos.py, vista_externos.py, vista_temas.py, estadisticas.py, vista_estadisticas.py)
│   ├── explorador/                    ← explorador Streamlit del corpus, para auditar los fallos y buscar en históricos, acordadas y resoluciones (exploradorv8.py)
│   └── visor/                         ← visor de auditoría
├── output/
│   ├── parser/                        ← outputs canónicos del parser + derivers
│   │   ├── csjn_base_por_caso.csv     ← una fila por fallo, lista para usar
│   │   ├── csjn_base_por_juez.csv     ← una fila por juez y por fallo, lista para usar
│   │   ├── csjn_casos.csv             ← dataset de casos (5.894 · 43 columnas)
│   │   ├── csjn_casos_textos.csv      ← blobs de texto crudos (considerando/por_ello/firma)
│   │   ├── csjn_casos_votos.csv       ← votos individuales (28.169)
│   │   ├── csjn_casos_zonas.csv       ← zonas de texto por caso (138.121)
│   │   ├── csjn_casos_editorial.csv   ← zonas editoriales por tomo (152)
│   │   ├── csjn_casos_epilogo.csv     ← epílogos extraídos (deriver)
│   │   ├── csjn_casos_normas.csv      ← normas citadas (15.187, extractor)
│   │   ├── csjn_casos_partes.csv      ← recurrente/recurrido (deriver)
│   │   ├── csjn_casos_voces.csv       ← voces de los sumarios impresos en el tomo
│   │   ├── csjn_casos_materia.csv     ← materia inferida (deriver)
│   │   ├── csjn_casos_recursos.csv    ← disposición/admisibilidad/causa/vía (deriver)
│   │   ├── csjn_casos_dictamen.csv    ← uso del dictamen de la Procuración (deriver)
│   │   ├── csjn_casos_inconstitucionalidad.csv ← normas declaradas inconstitucionales (deriver)
│   │   └── csjn_casos_arbitrariedad.csv ← fallos que aplican la doctrina de la arbitrariedad (deriver)
│   ├── validacion/                    ← resultados de κ, adjudicaciones y superficies
│   ├── externos/                      ← lo que codifica SJ, con sello propio (_manifest.csv): por fallo del corpus, la tabla de SJ desde 2006 y todos los fallos de cada acuerdo desde 2015; en oficina_estadisticas/, los tableros de la Oficina de Estadísticas; en acordadas/, las acordadas de la Corte desde 1863; en resoluciones/, las resoluciones administrativas desde 1996
│   ├── mapa/mapa_paginas.csv          ← mapa de páginas por tomo
│   ├── localizacion/fallos_localizados.csv ← localización de fallos
│   └── catalogo/                      ← catálogo + lookup de aparatos editoriales
├── corpus/                            ← .md fuente de los Tomos (sólo lectura)
└── archivo/                           ← versiones anteriores y material deprecado
```

## Pipeline: cadena y orquestador

El grafo de dependencias `consume → produce` y el orden topológico completo viven en **`MAPA.md`** (fuente única del DAG). En resumen, el orden de ejecución es:

```
corpus/*.md
    ↓
[1] construir_catalogo.py      → catalogo.csv, secciones_indices.csv
[2] detectar_paginas.py        → mapa_paginas.csv
[3] cruzar_catalogo_y_mapa.py  → fallos_localizados.csv
[4] parser.py                  → csjn_casos.csv (+ _textos, _votos, _zonas, _editorial)
[5] extraer_epilogos.py        → csjn_casos_epilogo.csv
    extraer_normas.py          → csjn_casos_normas.csv
[6] derivers (dependen de parser; materia, además, de normas y voces):
      derivar_partes.py        → csjn_casos_partes.csv
      extraer_voces.py         → csjn_casos_voces.csv
      derivar_materia.py       → csjn_casos_materia.csv
      derivar_recursos.py      → csjn_casos_recursos.csv   (importa los clasificadores)
      derivar_dictamen.py      → csjn_casos_dictamen.csv   (usa recursos)
      derivar_inconstitucionalidad.py → csjn_casos_inconstitucionalidad.csv   (usa recursos)
      derivar_arbitrariedad.py → csjn_casos_arbitrariedad.csv   (usa recursos, dictamen y voces)
[7] construir_bases.py         → csjn_base_por_caso.csv, csjn_base_por_juez.csv   (une los CSV anteriores)
[8] generar_manifiesto.py      → _manifest.json (sella, último paso)
```

Los **clasificadores** (`disposicion`, `admision`, `causa`, `via`) son librerías sin `__main__`: no producen CSV propio, los importa `derivar_recursos`. La etapa con I/O es el deriver; los clasificadores son su lógica.

El orquestador **`correr_pipeline.py`** (v1.12; v1.0 en H179) corre la cadena canónica en orden (`parser → epilogos → derivers → construir_bases → check_regresion → manifest → check_documentacion`) con `MAPA.md` como especificación, verificación de versiones en pre-flight, alerta de corpus-drift, assert de golden, verificación del sello y candado de documentación (`scripts/tests/check_documentacion.py`, que compara las cifras de README, CODEBOOK y MAPA con los datos). Desde la v1.3 (H237) la corrida normal no sella. Si el disco no coincide con el sello, muestra las diferencias y termina con código 4, con el manifest intacto. Sellan `--regolden` y `generar_manifiesto.py`, que desde la v1.10 se niega a sellar un archivo con fin de línea de Windows. Desde H238 el golden guarda todos los CSV (catorce desde H308, los cinco del parser y los nueve de los derivers; las dos bases no van al golden y las controla `check_bases.py`), y `check_regresion.py` (v2.6) los compara celda por celda. Corrido suelto, corre la cadena entera en una carpeta temporal. Desde la v1.9 (H265) el orquestador corre la cadena una sola vez por corrida y le pide a ese control que compare lo que acaba de producir en `output/parser/` (`--carpeta`). Desde la v1.10 (H276) los derivers que no dependen entre sí corren a la vez, y `--derivers-de-a-uno` los corre uno detrás del otro, como antes. Solo en `--solo-derivers`, donde el parser no se corre, el control sigue corriendo la cadena entera aparte. `--regolden` congela lo producido sin volver a correr la cadena cuando nada de lo que ella lee cambió desde la última corrida completa (lo comprueba con una huella sha256 de los tomos, `_meta/`, la localización, el mapa y los scripts de la cadena). Si algo cambió, la corre y dice qué cambió, y `--forzar-cadena` la corre siempre. Un cambio en un deriver, en un clasificador o en un vocabulario de materia frena la cadena con el diff a la vista, igual que un cambio del parser, y se congela con `--regolden` después de adjudicarlo. La etapa upstream (catálogo / páginas / cruce) queda fuera de la v1 del orquestador y se corre a mano cuando hay tomos nuevos. Los comandos exactos de las catorce etapas, en orden y desde la raíz, están en “Cómo reproducir el dataset”.

## Cómo reproducir el dataset

Estos pasos regeneran los dieciséis CSV de `output/parser/` a partir de los `.md` de `corpus/` y comprueban que salen iguales, byte a byte, a los publicados. Están probados sobre un clon limpio en Linux, con Python 3.13.18 y pandas 3.1.2 (H236). La cadena completa tarda cerca de dos minutos.

Todos los comandos se corren parados en la raíz del repositorio, que es la carpeta que contiene `corpus/`, `scripts/` y `output/`. Se corren en el orden en que están. Cada comando va en un solo renglón. Si en tu sistema el intérprete se llama `python3`, usá ese nombre en lugar de `python`.

**Los `.md` de `corpus/`.** No hace falta regenerarlos para reproducir el dataset, porque están en el repositorio. Salieron de los PDF de la *Colección de Fallos* con `scripts/auxiliares/pdf_to_md_v2.py` y PyMuPDF 1.27.2.3, un volumen por vez. El script lee la capa de texto de cada página, pone primero la columna izquierda en las páginas de dos columnas y no hace OCR. Con esa receta los cuatro volúmenes del tomo 329 salen iguales a los del repositorio (H261). Con PyMuPDF 1.28 o posterior cambian entre 205 y 247 renglones por volumen y en el tomo 329 tres fallos quedan sin localizar, por eso la versión está fija en `requirements.txt`. En Windows el script escribe con fin de línea de Windows, así que para comparar con el repositorio hay que pasar el `.md` a fin de línea Unix.

```
python scripts/auxiliares/pdf_to_md_v2.py LibroVol329.1.pdf LibroVol329.1.md
```

**Paso 1. Dependencias.** La cadena usa la librería estándar de Python y pandas.

```
pip install -r requirements.txt
```

**Paso 2. Catálogo.** Lee los índices de los tomos y arma la lista de fallos esperados.

```
python scripts/pipeline/construir_catalogo.py --input-dir corpus --output-catalogo output/catalogo/catalogo.csv --output-secciones output/catalogo/secciones_indices.csv --suplemento _meta/catalogo_suplemento_editorial.csv
```

**Paso 3. Mapa de páginas.** Necesita el catálogo del paso 2. Si el catálogo no está, sale con error y no escribe nada.

```
python scripts/pipeline/detectar_paginas.py corpus output/mapa/mapa_paginas.csv output/catalogo/catalogo.csv
```

**Paso 4. Cruce.** Ubica cada fallo del catálogo en el mapa de páginas.

```
python scripts/pipeline/cruzar_catalogo_y_mapa.py output/catalogo/catalogo.csv output/mapa/mapa_paginas.csv corpus output/localizacion/fallos_localizados.csv output/catalogo/secciones_indices.csv
```

**Paso 5. Parser.** Es el paso más largo, cerca de un minuto. Escribe `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_votos.csv`, `csjn_casos_zonas.csv` y `csjn_casos_editorial.csv`.

```
python scripts/pipeline/parser.py --localizados output/localizacion/fallos_localizados.csv --mapa output/mapa/mapa_paginas.csv --corpus corpus --output output/parser/csjn_casos.csv
```

**Paso 6. Epílogos.**

```
python scripts/pipeline/extraer_epilogos.py --zonas output/parser/csjn_casos_zonas.csv --casos output/parser/csjn_casos.csv --corpus-dir corpus --output output/parser/csjn_casos_epilogo.csv
```

**Paso 7. Partes.**

```
python scripts/pipeline/derivar_partes.py --casos output/parser/csjn_casos.csv --epilogo output/parser/csjn_casos_epilogo.csv --output output/parser/csjn_casos_partes.csv
```

**Paso 8. Normas y voces.** Son dos comandos.

```
python scripts/pipeline/extraer_normas.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --votos output/parser/csjn_casos_votos.csv --output output/parser/csjn_casos_normas.csv
```

```
python scripts/pipeline/extraer_voces.py --casos output/parser/csjn_casos.csv --output output/parser/csjn_casos_voces.csv
```

**Paso 9. Materia.** Usa los dos archivos del paso 8.

```
python scripts/pipeline/derivar_materia.py --input output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --normas output/parser/csjn_casos_normas.csv --voces output/parser/csjn_casos_voces.csv --output output/parser/csjn_casos_materia.csv --vocab-dir _meta/vocab_materia
```

**Paso 10. Recursos.**

```
python scripts/pipeline/derivar_recursos.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --epilogo output/parser/csjn_casos_epilogo.csv --out output/parser/csjn_casos_recursos.csv
```

**Paso 11. Dictamen, inconstitucionalidad y arbitrariedad.** Usan el archivo de recursos del paso 10. El tercero usa además el del dictamen, así que va después.

```
python scripts/pipeline/derivar_dictamen.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --output output/parser/csjn_casos_dictamen.csv
```

```
python scripts/pipeline/derivar_inconstitucionalidad.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --output output/parser/csjn_casos_inconstitucionalidad.csv
```

```
python scripts/pipeline/derivar_arbitrariedad.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --dictamen output/parser/csjn_casos_dictamen.csv --voces output/parser/csjn_casos_voces.csv --output output/parser/csjn_casos_arbitrariedad.csv
```

**Paso 12. Las dos bases listas para usar.** Une los archivos de los pasos anteriores en `csjn_base_por_caso.csv` y `csjn_base_por_juez.csv`.

```
python scripts/pipeline/construir_bases.py --carpeta output/parser
```

**Paso 13. Comprobación.** Calcula el sha256 de los dieciséis CSV recién generados y lo compara con el que guarda el sello publicado (`output/parser/_manifest.json`).

```
python -c "import hashlib,json;m=json.load(open('output/parser/_manifest.json',encoding='utf-8'))['outputs'];[print('IGUAL   ' if hashlib.sha256(open(v['path'],'rb').read()).hexdigest()==v['sha256'] else 'DISTINTO',k) for k,v in sorted(m.items())]"
```

Tiene que imprimir dieciséis renglones y los dieciséis tienen que empezar con `IGUAL`. Si alguno dice `DISTINTO`, la corrida no reprodujo el dataset.

**Paso 14. Verificación completa.** Compara contra el sello los 80 archivos que guarda. Son los 46 `.md` del corpus, los ocho vocabularios, las tres tablas de `_meta/jueces/` que lee el parser, las dos tablas de lecturas de `_meta/inconstitucionalidad/`, el suplemento del catálogo, los cuatro archivos intermedios de los pasos 2 a 4 y los dieciséis CSV.

```
python scripts/pipeline/generar_manifiesto.py --verify
```

Tiene que imprimir `[CLEAN] 80 artefactos coinciden con el manifiesto.` La huella de cada archivo es su sha256 y todas las etapas escriben con fin de línea Unix en cualquier sistema, así que el resultado no depende del disco. Está comprobado en un clon limpio de Linux, en el disco de Windows donde se hizo el sello y en el paquete de Dataverse (H237). Después de la corrida, `git status` no muestra archivos modificados.

Dos aclaraciones.

- Si un archivo quedó en el disco con fin de línea de Windows (por ejemplo, porque lo reescribió otra herramienta), `--verify` lo informa como distinto y avisa que trae fin de línea de Windows. `scripts/auxiliares/normalizar_fin_de_linea.py` lo deja igual al del repositorio. Sin `--convertir` solo lee.
- El orquestador `correr_pipeline.py` es la herramienta de mantenimiento del proyecto. Corre los pasos 5 a 12 y después el control de regresión, la verificación del sello y el candado de documentación. En un clon termina en `[CLEAN]` y no sella. Si el disco no coincide con el sello, muestra las diferencias y termina con código 4, sin tocar el manifest.

## Decisiones metodológicas relevantes

- **Tomos 335 y 336 excluidos** porque sus firmas de votos son imagen (hológrafas): el texto salió del OCR, pero Tesseract corrompe las firmas y no se pueden extraer los votos. Re-escanear el libro no los recupera, porque los ejemplares impresos también traen las firmas como imagen (verificado en H242). No es una limitación del pipeline. El orquestador detecta que esos `.md` no están en el dataset y lo avisa en cada corrida con una alerta de corpus-drift, sin frenar. Cómo quedan afuera: `detectar_paginas.py` saltea sus cuatro `.md`, así que el mapa de páginas no tiene filas de esos tomos; `construir_catalogo.py` sí los lee y lista 255 entradas del índice del 335 (en el 336 no encuentra índice, B099); el cruce marca esas 255 como `pagina_no_en_mapa` y el parser no genera filas. Los cuatro `.md` están en este repositorio y no van en el paquete de Dataverse. El texto de referencia es el punto 7 de CODEBOOK §11.
- **Etapas standalone + orquestador acotado**: cada script se puede invocar manualmente (trazabilidad por etapa); `correr_pipeline.py` cablea la cadena parser→derivers→sello sin tocar upstream.
- **Validación incremental**: snapshots antes de cada cambio, diff post-cambio, spot-check sobre casos recuperados. Un fix por vez. Golden + `check_regresion` + `_manifest.json` sellan el estado.
- **Versionado por `__version__`**: cada script canónico tiene versión interna. Minor sube en .01 por fix; major sube solo con cambio de arquitectura. Git versiona los archivos de datos (sin sufijos de versión en nombres de archivo).
- **Principio REE**: Robusto, Escalable, Elegante. No asumir, verificar con datos; nunca declarar limpio sin demostrarlo en disco.

## Licencias

- **Código** (los scripts y los workflows, en cualquier carpeta). Licencia MIT, en [`LICENSE`](LICENSE). Permite usar, copiar, modificar y redistribuir el código, también con fines comerciales, si se conserva el aviso de autoría y el texto de la licencia. Se entrega sin garantía. El texto va en inglés porque es la versión que rige.
- **Datos y documentación** (los CSV, las tablas y los documentos del proyecto). Licencia Creative Commons Atribución 4.0 Internacional (CC-BY 4.0), en [`LICENSE-DATA`](LICENSE-DATA), con la traducción oficial al español. Se pueden usar, modificar y redistribuir si se cita la fuente y se indica qué se cambió.

Estas licencias alcanzan lo que aporta el proyecto. El texto de las sentencias es documento público oficial. Los sumarios impresos en los tomos son obra de la Secretaría de Jurisprudencia de la Corte y pueden tener derechos propios. Están en `corpus/` para que el dataset se pueda reproducir y el proyecto no reclama autoría sobre ellos (CODEBOOK §13).

## Cómo contribuir

La [guía para contribuir](.github/CONTRIBUTING.md) explica cómo avisar de un error en los datos y cómo mandar un cambio. Rigen el [código de conducta](.github/CODE_OF_CONDUCT.md) y la [política de seguridad](.github/SECURITY.md).

## Referencias del proyecto a la tesis

El dataset producido alimenta los capítulos 3 y 4 de la tesis (análisis cuantitativo de patrones de mayoría, frecuencia de concurrencias y disidencias, evolución por composición de la Corte). Hipótesis cubiertas:

- **H3**: ausencia de incentivos institucionales para opinión unificada → promueve concurrencias y disidencias, impidiendo la formación de ratio decidendi unificada.
- **H4**: permanencia efectiva de secretarías letradas → memoria institucional acumulada en la burocracia.
- **H5**: autonomía relativa de la burocracia letrada respecto del cuerpo ministerial.

Para deuda técnica abierta del pipeline, ver el tablero `DEUDA_TECNICA.md` y el archivo de cada deuda en `deuda/`; las entradas cerradas están en `DEUDA_CERRADA.md`, con su índice al comienzo. Para historial de sesiones y hallazgos, ver `BITACORA.md`. Para la arquitectura del DAG y el orden de ejecución, ver `MAPA.md`.
