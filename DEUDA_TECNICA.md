# Deuda técnica

<!-- GENERADO por scripts/auxiliares/generar_tablero_deuda.py. No editar a mano: el próximo generado lo pisa. -->

Tablero de la deuda abierta del proyecto corpus-csjn. Este archivo se genera. Cada deuda abierta vive en `deuda/CODIGO.md` y su estado está en un solo lugar, el encabezado de ese archivo. Para cambiar algo se edita el archivo de la deuda y se corre `python scripts/auxiliares/generar_tablero_deuda.py`.

- Deuda abierta: 141 archivos en `deuda/` (78 abiertas, 8 diseñadas, 36 parciales, 7 en validación, 12 diferidas).
- Sin verificar: 14 de esas llevan la nota de que nadie las re-midió desde la sesión indicada.
- Deuda cerrada: `DEUDA_CERRADA.md`, con su índice al comienzo. Se busca por el código.
- Decisiones pendientes del operador: `deuda/DECISIONES.md`.
- Intentos descartados, revertidos o con rollback: `deuda/INTENTOS_DESCARTADOS.md` (generado).

## Convención

Copia de `deuda/README.md`, que es donde se edita.

Esta carpeta tiene un archivo por cada deuda abierta del proyecto (bugs con código B, mejoras y cuestiones de método con código M, y los códigos viejos A, VIS y HM). El archivo se llama como el código, por ejemplo `deuda/B171.md`. Rige desde la sesión H233.

### Regla principal

El estado de una deuda está en un solo lugar, el encabezado de su archivo. El tablero (`DEUDA_TECNICA.md`) y el índice de intentos descartados (`deuda/INTENTOS_DESCARTADOS.md`) los escribe `scripts/auxiliares/generar_tablero_deuda.py` leyendo los archivos de esta carpeta. No se editan a mano.

Una sesión lee el tablero y el archivo de la deuda que va a tocar. No hace falta leer nada más de la deuda.

### El encabezado

Va al comienzo del archivo, entre dos líneas `---`, con una línea por campo. Todos los campos son obligatorios, aunque algunos pueden quedar vacíos.

| Campo | Qué lleva |
|---|---|
| `codigo` | El código. Coincide con el nombre del archivo. |
| `titulo` | Qué es la deuda, sin palabras de estado (nada de CERRADO, PARCIAL o NUEVO). |
| `estado` | Uno de cinco valores, explicados abajo. |
| `componente` | Uno de estos: parser, derivers, catalogo, mapa, cruzador, validacion, orquestador, herramientas, documentacion, publicacion, metodologia. |
| `variables` | Lista de las columnas de los CSV que toca, con el nombre que tienen en `_meta/documentacion/variables.csv`. Puede quedar vacía. |
| `toca_tesis` | si o no. |
| `bloquea_republicar` | si o no. |
| `magnitud` | La cifra, con su unidad. Si nunca se midió, "sin medir". |
| `magnitud_parser` | Versión del parser sobre la que se midió. |
| `magnitud_sesion` | Sesión en que se midió. |
| `sesiones` | Lista de las sesiones que la trabajaron o la nombran en su texto. |
| `decision_pendiente` | El número de la decisión del operador que la frena (D11, por ejemplo), tal como figura en `deuda/DECISIONES.md`. Si hay una decisión pendiente que todavía no tiene número, "sin número". |
| `sin_verificar_desde` | Vacío si el estado se confirmó. Si la deuda queda abierta por dudosa, la última sesión en que alguien la miró. |
| `alias` | Lista de otros nombres con que se la cita: códigos fundidos en ella y nombres viejos sin código. |

Los valores de `estado`:

- `abierta`. El problema está registrado y no tiene arreglo diseñado.
- `diseñada`. Hay un arreglo diseñado y no está aplicado.
- `parcial`. Una parte está arreglada y aplicada, y queda un resto abierto en este mismo archivo.
- `en_validacion`. El arreglo está aplicado y falta validarlo.
- `diferida`. Se decidió no trabajarla por ahora. El motivo está en el archivo.

Cerrada y descartada no son estados de esta carpeta. Una deuda cerrada o descartada sale de acá y pasa a `DEUDA_CERRADA.md`.

Una cifra se escribe con la versión del parser y la sesión en que se midió. Antes de usarla, se reproduce sobre los CSV vigentes.

### Las secciones del archivo

Después del encabezado cada archivo tiene, en este orden:

1. Una nota del triage de H233, en los archivos migrados ese día. Dice con qué evidencia quedó el estado y qué se controló sobre el código o los datos.
2. `## Intentos descartados`. Una tabla con una fila por cada cosa que se probó y se descartó, se revirtió o terminó en rollback. Las columnas son la sesión, qué se probó, por qué se descartó y dónde está el relato completo. El relato se cita por documento y sesión (BITACORA H220-03, por ejemplo), nunca por número de línea. Si no hay ninguno, la sección dice "Ninguno registrado.".
3. `## Entrada`. El texto de la deuda. En los archivos migrados en H233 es la entrada que estaba en `DEUDA_TECNICA.md`, sin cambiar una letra, con su título viejo incluido. Si ese título o algún campo del texto dice otra cosa que el encabezado sobre el estado, vale el encabezado.
4. `## Entradas fundidas en H233` y `## Del tablero anterior`, solo en los archivos que recibieron texto de otra entrada o de una fila sin código del tablero viejo.

Los intentos descartados de una deuda que ya está cerrada no tienen archivo. Van a `deuda/INTENTOS_DE_CERRADAS.md`, con la misma tabla y una columna de código.

### Cómo se trabaja

- Deuda nueva. Se toma el código libre siguiente de su serie, se crea `deuda/CODIGO.md` con el encabezado completo y las secciones `## Intentos descartados` y `## Entrada`, y se corre el generador.
- Cambio de estado, de magnitud o de cualquier dato. Se edita el encabezado, se anota en `## Entrada` lo que haga falta con la sesión como procedencia, y se corre el generador.
- Cierre o descarte. `python scripts/auxiliares/generar_tablero_deuda.py cerrar CODIGO --sesion HNNN --motivo "..."` (con `--descarte` si se descarta). Muda el archivo a `DEUDA_CERRADA.md`, agrega su línea al índice, borra el archivo y corre un candado que demuestra que no se perdió nada.
- Fusión. Cuando una deuda resulta ser parte de otra, `python scripts/auxiliares/generar_tablero_deuda.py fundir ORIGEN DESTINO --sesion HNNN --motivo "..."`. Pasa el texto de la primera al final del archivo de la segunda, la suma a sus `alias` y borra el archivo, con un candado. El tablero lista al final los códigos y nombres que están dentro de otra deuda.
- Antes de commitear. `python scripts/auxiliares/generar_tablero_deuda.py --check` tiene que dar [CLEAN]. Falla si un encabezado no cumple esta convención o si el tablero commiteado no coincide con el que sale de los archivos.

### Códigos que cambiaron en H233

B077, B078 y B079 nombraban dos bugs cada uno. Conserva el número el que se registró primero.

| Código | Qué es | Cómo se lo cita en los documentos viejos |
|---|---|---|
| B077 | Fronteras de caso que absorben acordadas, discursos e índice (cerrada en H058 y H059) | B077 en H057 a H061 y en los comentarios de `parser.py` |
| B201 | Quiebres de línea con guion que rompen la detección de outcomes (aplicada en H066) | B077 en H066 a H068 y en el CHANGELOG de esas sesiones; "B077-nuevo" |
| B078 | Zonas editoriales en el zonificador, intento revertido (abierta, diferida) | B078 en H058 |
| B202 | `RE_ACORDADA_4` no captura "art. N de la acordada 4/2007" (aplicada en H066) | B078 en H066 a H068 y en el CHANGELOG de esas sesiones |
| B079 | Arquitectura editorial, subtipos de índice y parser separado (cerrada en H061) | B079 en H058 a H061 |
| B203 | `MERIT_OUTCOMES` incompleto en `classify_outcome` (cerrada en H067) | B079 en H066 a H068 y en el CHANGELOG de esas sesiones; "B079-nuevo" |

La BITÁCORA y el CHANGELOG no se tocaron. Una cita vieja de B077, B078 o B079 se resuelve con esta tabla, por la sesión en que está escrita.

Tres deudas no tenían código y lo recibieron en H233. M80 es la que el tablero llamaba "Frente B — materia". M81 es la "capa dictamen". M82 es "post-B010". El nombre viejo de cada una está en su campo `alias`.

### Dónde está la historia

- `DEUDA_CERRADA.md` tiene las entradas cerradas, con su índice al comienzo, los resúmenes de sesión que llevaba el encabezado de la DEUDA y, al final, las secciones que `DEUDA_TECNICA.md` tenía escritas a mano hasta H232 (estado del corpus, tablero viejo, mapeo de IDs históricos y resumen ejecutivo).
- `_meta/deuda/triage_h233.csv` tiene la tabla con que se decidió el destino y el estado de cada entrada en H233, con la evidencia de cada fila.
- `scripts/auxiliares/migrar_deuda_a_archivos.py verificar --origen-git 95667fa --nuevo-git 49f7b38` vuelve a probar que la migración no perdió un byte.

## Tablero

### Tocan la tesis (50)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B020](deuda/B020.md) | `detectar_fin_real` extiende al fallo siguiente | abierta | `wc_mayoria`, `texto_voto`, `wc_voto`, `n_jueces`, `posiciones` | 116 pares solapados; en 44 el anterior cuenta renglones del siguiente, en 26 se cuentan en los dos (v56.0, H271) |  |  |
| [B036](deuda/B036.md) | `extraer_textos_votos` incluye el header del voto | abierta | `wc_voto`, `texto_voto` | 3.802 de 3.808 votos con texto empiezan con su encabezado, unas 10 palabras de más por voto (v45.0, H233) | D23 |  |
| [B104](deuda/B104.md) | Encabezados de página (running-heads) inyectados mid-considerando rompen regex cross-token | abierta | `considerando_text`, `texto_voto`, `wc_voto`, `wc_mayoria` | 620 considerando_text y 574 texto_voto con una palabra partida por un encabezado; encabezados = 1,71 % de wc_mayoria (v56.0, H271) |  |  |
| [B105](deuda/B105.md) | `por_ello` capturado del considerando / feria / oficio en vez del dispositivo | parcial | `por_ello_text`, `outcome`, `disposicion`, `es_revision_fondo`, `is_merit_decision` | 1 fallo sin la decisión y 3 con considerandos de más; 3 que pierden lo decidido y 23 con un fragmento de la oración anterior (57.4, H313) |  |  |
| [B120](deuda/B120.md) | Merit-recall: precedencia/scope de la cascada pierde fondo en dispositivos mixtos | diseñada, sin verificar desde H123 | `is_merit_decision`, `outcome` | 3 de 3 testigos del n300; banco de 166 casos (H122) |  |  |
| [B126](deuda/B126.md) | Extractor de firma: nombres partidos por salto de línea se dropean según la posición del `por_ello` | abierta | `posiciones`, `n_jueces`, `voting_pattern` | sin medir |  |  |
| [B137](deuda/B137.md) | `clasificar_tipo_voto` marca D-por-fallback cuando los matchers A/B/C/E fallan el fraseo | abierta | `tipo_voto_sep`, `fragmenta_ratio` | D asignado por descarte en 63 filas, 56 votos y 50 fallos; 89 votos sin clasificar de 1.500 palabras o más (v45.0, H230) | D12 |  |
| [B139](deuda/B139.md) | FN de `disposicion()`: verbo de fondo con objeto MATERIAL, y «rechaza la demanda» en sede recursiva (art. 16 in fine ley 48) | diferida | `disposicion`, `es_revision_fondo` | 10 falsos negativos reales del gate, en 5 mecanismos, documentados sin guard (H176) |  |  |
| [B140](deuda/B140.md) | FP del gate: revoca-FORMAL en abstracto (sin juicio de mérito) y nulidad-de-concesión fuera de la ventana del guard | diferida | `es_revision_fondo` | 1 caso (ADC) como falso positivo conocido (H175) |  |  |
| [B142](deuda/B142.md) | Sesgo de mérito/outcome en dispositivos MIXTOS: la señal accesoria le gana al verbo dominante en AMBAS capas | abierta | `outcome`, `is_merit_decision`, `es_revision_fondo` | 14 de los 387 fallos numerados con outcome tomado de un punto accesorio (57.4, H313) |  |  |
| [B156](deuda/B156.md) | `is_full_bench` no es period-aware (semántica `==5` sobre bancos de 7/9) | en_validacion | `is_full_bench` | v46.1 contra v45.0: cambian 2.697 de 5.732 fallos (1.794 de 0 a 1, 876 de 1 a 0, 27 a vacío) (v46.1, H243) |  |  |
| [B166](deuda/B166.md) | Outcome leído del dispositivo de la DISIDENCIA (mayoría-vs-disidencia): el último performativo del bloque no es el del caso | parcial | `outcome`, `por_ello_text`, `disposicion` | (b1)-B: 7 casos; en 1 queda mal disposicion (57.4, H313) |  |  |
| [B171](deuda/B171.md) | Tipología de votos Tipo A: `RE_TIPO_A_REMISION_DICTAMEN` subcuenta remisiones al dictamen | abierta | `tipo_voto_sep`, `fragmenta_ratio` | 92 filas en 61 votos candidatos a tipo A no contados; a nivel mayoría, 1.136 fallos por fórmula (v45.0, H230) |  |  |
| [B179](deuda/B179.md) | Posición expresada dentro del voto común: la firma limpia oculta votos propios y disidencias | parcial | `posiciones` | 119 posiciones en 65 fallos; las disidencias ya cuentan como tales y quedan 41 votos concurrentes publicados como mayoría (v55.1, H257) |  |  |
| [B186](deuda/B186.md) | Documento ajeno dentro del bloque del caso (acordada anexada, fallo anidado o transcripto) con dispositivo y firma propios | parcial | `n_jueces`, `posiciones` | parser 47.4 y 47.5: 7 fallos anfitriones cortados por la nota (ii) recuperan firma, dispositivo y pie (330_p222 incluido); quedan las acordadas (i), los fallos transcriptos (iii) y 330_p2794 (v47.5, H244-23) |  |  |
| [B189](deuda/B189.md) | Firma espuria tomada del resolutivo (nombre del juez en el punto 1 de una excusación) | abierta | `n_jueces`, `posiciones`, `jueces`, `jueces_conocidos`, `n_titulares` | 1 caso (347_p520), publicado con 1 juez (v45.0, H233) |  |  |
| [B198](deuda/B198.md) | El tomo se contradice entre el header del voto y la firma del fallo: sin fuente de desempate | parcial | `posiciones` | parser 47.3: 14 posiciones en 10 fallos corregidas por tabla (13 de parcial y 329_p94); 15 desacuerdos header/firma declarados con su lectura (4 de la firma, 4 ambiguas, 4 de B186, 3 cruzadas donde manda la firma); desde 47.4 los 4 de B186 son 1 (329_p3568); quedan 330_p4399 y 330_p4936 (v47.3, H244) |  |  |
| [B204](deuda/B204.md) | Titular leído como firmante fuera de su período: conjuez con el nombre de un titular y abogado del epílogo | abierta | `jueces_conocidos`, `n_titulares`, `n_jueces` | 2 casos leídos (329_p1092, 348_p1553) (v45.0, H243) |  |  |
| [B217](deuda/B217.md) | El título “Dictámenes de la Procuración General”, en plural, no se reconoce y el dictamen se cuenta como texto de la Corte | en_validacion | `dictamen_presente`, `dictamen_text`, `wc_dictamen`, `wc_mayoria`, `word_count` | 94 fallos sin dictamen y 187.478 palabras del Procurador atribuidas a la Corte (v49.0, H250) |  |  |
| [B218](deuda/B218.md) | La parte resolutiva sin numerar se corta en el primer punto o a los seis renglones | en_validacion | `por_ello_text`, `reenvia`, `disposicion`, `es_revision_fondo`, `is_merit_decision`, `outcome`, `queja_resultado`, `es_queja`, `admisibilidad` | 2.247 textos cortados; 427 reenvíos perdidos; 24 fallos con el fondo mal marcado (v49.4, H250) |  |  |
| [B219](deuda/B219.md) | Reposiciones y nulidades del auto de concesión marcadas como revisión de fondo | abierta | `es_revision_fondo`, `disposicion` | al menos 15 fallos en el corpus (5 en la muestra fresca) (55.1, H264) |  |  |
| [B220](deuda/B220.md) | Deja sin efecto seguido solo de devuélvase no se cuenta como reenvío | abierta | `reenvia` | unos 59 fallos en el corpus (4 en la muestra fresca) (55.1, H264) |  |  |
| [B222](deuda/B222.md) | La regla del verbo da gana al recurrente cuando la Corte revoca y rechaza su demanda | abierta | `parte_ganadora` | 3 fallos seguros en el corpus (1 en la muestra fresca) (55.1, H264) |  |  |
| [B227](deuda/B227.md) | Votos que rechazan por el art. 280 quedan sin tipo cuando la cita viene cortada por un guion de fin de renglón | parcial | `tipo_voto_sep` | parser 57.3: entran a B 35 filas de 25 fallos; quedan 5 filas sin leer por la regla (v57.3, H307) |  |  |
| [B228](deuda/B228.md) | Votos que rechazan un agravio por el art. 280 y deciden los demás: el tipo de voto no tiene dónde decirlo | abierta | `tipo_voto_sep`, `fragmenta_ratio` | al menos 122 filas de 96 votos en 80 fallos; no incluye los que además rechazan todo (v57.3, H307) | D41 |  |
| [B230](deuda/B230.md) | La demanda decidida en un recurso, y una originaria rechazada por un defecto procesal | abierta | `disposicion`, `es_revision_fondo`, `parte_ganadora` | 6 de los 12 fallos no originarios con hace_lugar_demanda o rechaza_demanda, y 338_p927 (57.3, H312) |  |  |
| [HM-01](deuda/HM-01.md) | El gate de admisibilidad como aporte del corpus frente al SCDB (metodológico) | abierta |  | sin medir |  |  |
| [M19](deuda/M19.md) | Estudio de validación contra ground truth (error de medición del dataset) | parcial |  | muestra fresca n380 (parser 55.1): gate 0,910, disposición 0,932, reenvía 0,915; gold n300: gate 0,813 fuera de muestra (55.1, H264) |  |  |
| [M20](deuda/M20.md) | Validación M20 (disposición/recursos): contaminación dev/validación del gold n300 | parcial | `disposicion`, `reenvia`, `parte_ganadora` | muestra fresca n380: gate 0,910, disposición 0,932, reenvía 0,915, parte ganadora 0,982 (55.1, H264) |  |  |
| [M23](deuda/M23.md) | Vía del recurso, acceso mixto y salto de instancia | en_validacion | `via_recurso`, `via_fuente`, `es_queja`, `acceso_mixto` | 1.814 de 5.894 entradas sin vía; κ 0,933 contra sjconsulta (n 3.836) (v49.3, H250) |  |  |
| [M26](deuda/M26.md) | Refactor admisión/mérito: de-interleave de `outcome` en dos canales canónicos | parcial, sin verificar desde H142 | `admisibilidad`, `disposicion` | sin medir |  |  |
| [M27](deuda/M27.md) | Vocabulario canónico de `causa_inadmisibilidad` sobre la taxonomía de la Secretaría de Jurisprudencia | parcial | `admisibilidad`, `disposicion`, `es_revision_fondo`, `causa_inadmisibilidad`, `causa_fuente` | 9 de 840 rechazos en el residual (eran 484 de 1.136) y 3 que remiten al dictamen sin causa leída (eran 152) (v50.0, H250) |  |  |
| [M47](deuda/M47.md) | Períodos de jueces en `_meta/jueces/jueces_csjn.csv` (habilita validador de cardinalidad + full_bench period-aware) | parcial |  | 17 de 17 titulares con período y fuente; 0 de 93 conjueces (v45.0, H243) |  |  |
| [M48](deuda/M48.md) | Backlog headroom de derivers post-B147-1A (auditoría H191 Unidad B) | abierta | `materia` | sin medir |  |  |
| [M50](deuda/M50.md) | Semántica de `word_count`/`wc_mayoria`/`wc_voto`: la zona firma entra al conteo | abierta | `word_count`, `wc_mayoria`, `wc_voto` | sin medir | D18 |  |
| [M54](deuda/M54.md) | Auditoría firmas × vigencia de jueces: anomalías temporales como instrumento (publicación tardía / transcripciones / voto-fantasma del juez-parte) | abierta |  | sin medir |  |  |
| [M55](deuda/M55.md) | Invariante de quórum: `n_jueces` ∈ {0} ∪ [3, ∞) en todo `tipo_entrada=fallo` (detector de FP y errores silenciosos) | parcial | `n_jueces` | 2 fallos con menos de 3 jueces leídos (339_p270, 347_p520), ninguno con menos de 3 firmas impresas (v47.0, H244) |  |  |
| [M58](deuda/M58.md) | Canal DICTAMEN para materia: exportar `dictamen_text` (4ª columna de textos.csv) + tier dictamen en `derivar_materia` | en_validacion | `materia`, `dictamen_text` | sin medir |  |  |
| [M64](deuda/M64.md) | Mapeo Anuario→`materia` como CAPA DE REPORTE (`anuario_mapeo.csv` nunca formalizado) | abierta | `materia` | sin medir |  |  |
| [M65](deuda/M65.md) | Unificación RE_CALIFICADOR / RE_CALIFICADOR_FIRMA (radio por medir) | abierta | `posiciones` | radio sin medir (H216) |  |  |
| [M66](deuda/M66.md) | sjconsulta (base de sumarios de la Secretaría de Jurisprudencia) como SEGUNDO CODIFICADOR externo del corpus | parcial | `posiciones` | κ 0,987 [0,981; 0,993] en 10.359 posiciones de 2.492 fallos (56.0, H274) |  |  |
| [M67](deuda/M67.md) | `mayoria` = voto que ENCABEZA aunque tenga una sola firma: derivar el tamaño del bloque encabezante | abierta | `posiciones`, `voting_pattern` | 295 de 5.723 fallos con voto de cabeza sin mayoría absoluta (v47.2) (v47.2, H244) | D15 |  |
| [M68](deuda/M68.md) | Validador permanente header de voto/disidencia × `posiciones` | parcial | `posiciones` | 11 fallos en el candado por fallo y 20 filas en 14 fallos en el candado por juez (parser 47.3; eran 36 en 25) (v47.3, H244-22) |  |  |
| [M69](deuda/M69.md) | El κ de posiciones contra SJ no mide si el panel está completo | parcial |  | panel distinto en 10 de 2.492 fallos (v45.0, H235) |  |  |
| [M71](deuda/M71.md) | Control de palabras: la suma de `wc_voto` de los votos distintos de un fallo tiene que dar `wc_votos` | abierta | `wc_voto`, `wc_votos` | cierra en 2.194 de 2.201 fallos con votos separados (v47.13); no cierran 7, en la línea de base del candado (v47.2, H244) |  |  |
| [M80](deuda/M80.md) | Materia (y su proyección a la secretaría de origen) | parcial | `materia`, `materia_capa`, `materia_fuente` | 399 fallos sin materia de 5.737; 108 resuelven el fondo (v51.0, H251) | D17 |  |
| [M81](deuda/M81.md) | Capa dictamen: deriver del uso del dictamen (remite, conformidad, oído, sin dictamen) | en_validacion | `dictamen_dispositivo`, `uso_dictamen`, `resultado_vs_dictamen`, `dictamen_presente`, `dictamen_text` | 2.094 fallos que remiten al dictamen de 5.737; 96 % de acierto contra las dos fuentes de control (v49.2, H250) |  |  |
| [M82](deuda/M82.md) | Recalibrar is_originaria, inadmisible_280 y art. 4 sobre el considerando más preciso | parcial | `is_originaria` | 22 originarios solo en sjconsulta y 10 solo en el corpus, sobre 5.086 fallos; κ 0,971 (era 0,810) (v51.0, H251) |  |  |
| [M86](deuda/M86.md) | Voces de los sumarios impresos: archivo propio y uso en la materia | en_validacion | `voz`, `detalle`, `orden`, `materia`, `materia_capa`, `materia_fuente` | 12.293 voces de 5.375 fallos de 5.737 (v49.2, H250) |  |  |
| [M87](deuda/M87.md) | Declaración de inconstitucionalidad por fallo | parcial | `inconstitucionalidad`, `inconst_fuente`, `inconst_nivel`, `inconst_norma`, `inconst_frase` | 157 fallos en que la Corte declara o confirma la inconstitucionalidad de una norma (v55.1, H260) |  |  |

### Bloquean republicar y no tocan la tesis (2)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [M35](deuda/M35.md) | `csjn_editorial_indice_partes.csv`: output FÓSIL — demover | parcial |  | sin medir |  | sí |
| [M83](deuda/M83.md) | El README de Dataverse se publica con el número de versión anterior | abierta |  | 2 de 2 publicaciones (4.0 y 5.0) (v45.0, H239) |  | sí |

### El resto, por componente (89)

#### parser (43)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B015](deuda/B015.md) | `RE_APERTURA` variante "pegado en línea continua con cuerpo" | abierta, sin verificar desde registro (05/2026) |  | sin medir |  |  |
| [B018](deuda/B018.md) | Pista 1 `detectar_fin_real` con falso positivo en el bloque | parcial |  | sin medir |  |  |
| [B026](deuda/B026.md) | `V.` mayúsculas en tomos 329-330 (subtítulos editoriales viejos) | abierta | `case_name_cuerpo` | 792 fallos de 329 y 330 con case_name_cuerpo vacío; 326 con carátula NOMBRE V. NOMBRE (v56.0, H271) |  |  |
| [B027](deuda/B027.md) | `Autos y Vistos;` / `Autos y Vistos:` sin regex específica (V4/V5) | abierta, sin verificar desde registro (05/2026) | `case_name_cuerpo` | sin medir |  |  |
| [B028](deuda/B028.md) | `find_tribunal_origen` ventana excede el bloque | diseñada | `tribunal_origen` | sin medir |  |  |
| [B031](deuda/B031.md) | `linea_es_header_sumario` requiere MAYÚSCULAS en primeros 5 caracteres | abierta, sin verificar desde registro (05/2026) |  | sin medir |  |  |
| [B034](deuda/B034.md) | `RE_FECHA_LINEA` no cubre formatos con paréntesis o guiones | parcial | `date` | 3 fallos sin fecha en v47.12 (64 en v47.11, 61 recuperados; 67 recuperados antes en v47.2 por el ordinal 1º) (v47.12, H244) |  |  |
| [B035](deuda/B035.md) | Fecha sin marcador de apertura captura del dictamen | diseñada, sin verificar desde registro (05/2026) | `date` | sin medir |  |  |
| [B078](deuda/B078.md) | Zonas editoriales en zonificador | diferida |  | sin medir |  |  |
| [B089](deuda/B089.md) | Bloque incluye residuo del caso anterior (pre-carátula) | parcial |  | 793 casos con más de 300 palabras de residuo (v25, H184) |  |  |
| [B095](deuda/B095.md) | Token corto en refinar_inicio_por_titulo (ancla_catalogo residual) | parcial |  | 25 casos con ancla de catálogo; 4 con más de 100 palabras de residuo (v56.0, H271) |  |  |
| [B096](deuda/B096.md) | La nota del editor HOJA COMPLEMENTARIA queda dentro del epílogo o del último voto | abierta | `epilogo_text`, `texto_voto` | 31 epilogo_text y 2 texto_voto con la hoja complementaria (v56.0, H271) |  |  |
| [B098](deuda/B098.md) | Tomo 335: encabezados de voto fragmentados por OCR | diferida |  | sin medir |  |  |
| [B106](deuda/B106.md) | `case_name_cuerpo` vacío teniendo «Vistos los autos: "…"» presente en el cuerpo | abierta | `case_name_cuerpo` | 895 filas con case_name_cuerpo_fuente vacío (v45.0, H230) |  |  |
| [B110](deuda/B110.md) | `es_queja` sub-detectado (falsos negativos) | parcial | `es_queja` | quedan la cola de ancla débil (unos 11 casos) y la capa considerando, sin medir (v18.23, H108) |  |  |
| [B111](deuda/B111.md) | `tipo_cuestion_federal` sobre-usa `mixto` y pierde `arbitrariedad` | abierta | `tipo_cuestion_federal` | semilla de dos zonas con exhaustividad 84% y precisión cercana a 80% (H134) |  |  |
| [B123](deuda/B123.md) | `outcome=otro` residual (~483 post-skip): cola sin clasificar que merece escrutinio | abierta, sin verificar desde H132 | `outcome` | 350 filas con outcome otro (v45.0, H233) |  |  |
| [B132](deuda/B132.md) | `_SYN_Q` no cubre "recurso de queja" → admisión de queja perdida en `queja_resultado` | abierta, sin verificar desde H146 | `queja_resultado` | sin medir |  |  |
| [B144](deuda/B144.md) | Cascada de outcome matchea dentro de un APERCIBIMIENTO (caducidad anunciada ≠ caducidad dispuesta) | abierta | `outcome` | 1 testigo (330_p1525) (H181) |  |  |
| [B147](deuda/B147.md) | Bleed de frontera de caso: la cola de un fallo absorbe carátula/fallo del siguiente (o pierde uno sin fila) | parcial |  | quedan D3, D4 y D5 del plan de H199 (H201) |  |  |
| [B158](deuda/B158.md) | `firma_raw` truncada residual: fragmento final de firma wrapeada AUSENTE del texto (clase v27.0-espejo) | abierta | `firma_raw` | sin medir |  |  |
| [B160](deuda/B160.md) | Residuo del detector B148 (4 sub-clases nuevas) | abierta |  | sin medir |  |  |
| [B165](deuda/B165.md) | D1 residual: metadata perdida en 2 flips (carátula del juez-PARTE muerta por el guard firma + salto a «Vistos» sobre apertura) | diseñada |  | 2 casos (H200) |  |  |
| [B167](deuda/B167.md) | Wrap-FP de RE_POR_ELLO: «por ello» en minúscula a inicio de línea por corte del OCR (familia B159/B162, ahora sobre la variante madre) | abierta | `por_ello_text` | sin medir |  |  |
| [B173](deuda/B173.md) | 329_p2063 (Rojas c/ Liberty ART) MAL LOCALIZADO: el bloque publicado es ÍNTEGRAMENTE la cola de 329_p2062 (Rusillo); el caso propio no lo posee ningún bloque | diferida |  | 1 caso (329_p2063) (H217) |  |  |
| [B174](deuda/B174.md) | Gate `apertura_rel is None` (L4193) suprime `extraer_caratula_v1` en fallos donde la fórmula ritual SÍ está presente | abierta | `case_name_cuerpo` | 3 fallos (329_p988, 329_p1930, 346_p1241); 329_p4862, 331_p1592 y 334_p1193 resueltos por B209 en v47.1 (v47.1, H244) |  |  |
| [B176](deuda/B176.md) | `RE_CONECTOR_CARATULA_V`: FP de inicial media — « V. » matchea la inicial de un nombre («Joaquín V. González») | abierta | `case_name_cuerpo` | sin medir |  |  |
| [B183](deuda/B183.md) | Fragmento de calificador a inicio de línea, que hace rechazar la línea de firma como header de voto | abierta |  | 492 líneas (H222) |  |  |
| [B190](deuda/B190.md) | La zona `sumario` de `zonas.csv` no marca los sumarios impresos antes de la sentencia | abierta | `zona` | 1 testigo (344_p174) (H224) |  |  |
| [B197](deuda/B197.md) | Renglón de continuación de firma etiquetado como zona `sumario` de una línea | abierta | `zona` | 14 segmentos (H227) |  |  |
| [B200](deuda/B200.md) | 330_p563: el dispositivo de seis líneas justas, sin banner, se persiste cortado en «II.» y pierde el punto II | abierta | `por_ello_text` | 1 testigo (330_p563) (H232) |  |  |
| [B212](deuda/B212.md) | El fin de un fallo pasa a la carátula y los sumarios del caso siguiente cuando la pista es la apertura del siguiente | parcial | `linea_fin_real`, `tipo_cuestion_federal`, `norma` | parser 47.14: 35 entradas corregidas; quedan 11 (5 carátulas casi en minúsculas y 6 con un renglón de carátula de iniciales) (v47.11, H244) |  |  |
| [B214](deuda/B214.md) | El último voto se lleva texto ajeno cuando el pie o el caso siguiente no tienen un marcador que el parser lea | parcial | `texto_voto`, `wc_voto`, `wc_votos`, `wc_mayoria`, `word_count`, `epilogo_status`, `epilogo_text` | parser 56.0: el pie sale de 129 filas de voto en 86 fallos y de wc_mayoria en 301; quedan 2 pies dentro de un voto (329_p3027, 340_p1982), 18 fallos con texto que no es pie en la zona epílogo, 52 con algo después de la última firma y el falso epílogo de 340_p437 (v56.0, H267) |  |  |
| [B223](deuda/B223.md) | Texto de un voto o de otra resolución queda en zona firma cuando su comienzo no es un ancla | parcial |  | parser 56.1: quedan 29 fallos con 1.142 renglones en zona firma que no pueden ser de una firma (eran 71 fallos y 4.961 renglones en la v56.0) (v56.1, H275) |  |  |
| [B224](deuda/B224.md) | Una sentencia de otro tribunal transcripta en nota queda dentro de los votos (334_p1504) | abierta | `texto_voto`, `wc_voto`, `wc_votos`, `word_count` | 1 fallo: 27.052 palabras de la sentencia de la Corte Interamericana en el caso Bueno Alves dentro de los votos de Fayt y Argibay (v56.0, H267) |  |  |
| [B225](deuda/B225.md) | “Considerando que:” no se lee como comienzo del considerando y el texto arranca antes | abierta | `considerando_text` | 22 fallos de los tomos 340 a 348 con encabezados o carátula al comienzo de considerando_text (v56.1, H275) |  |  |
| [B226](deuda/B226.md) | El guion que cierra un inciso se une como si fuera un corte de palabra | abierta | `inconst_frase` | 11.854 guiones en medio del renglón seguidos de minúscula en los .md de corpus/ (casi todos en los tomos 337 a 349); en lo publicado, 2 frases de inconst_frase (338_p1084 y 347_p552) (v56.1, H273) |  |  |
| [M10](deuda/M10.md) | Zonificador: distinguir zonas de mayoría vs votos individuales | abierta |  | 10 fallos con el primer voto antes del dispositivo de la mayoría (v56.0, H271) |  |  |
| [M31](deuda/M31.md) | Zonificación de epílogo (y de zonas en general): delimitación heurística floja = deuda de escalabilidad/modularidad | abierta, sin verificar desde H155 |  | sin medir |  |  |
| [M40](deuda/M40.md) | Backlog de la auditoría REE H170: divergencias, robustez y elegancia del pipeline (D2-D6 / R2-R5 / E1-E2) | abierta |  | sin medir |  |  |
| [M44](deuda/M44.md) | Vista normalizada por línea para la Pasada 1 del zonificador (geometría preservada) | abierta |  | sin medir |  |  |
| [M53](deuda/M53.md) | Consistencia y legibilidad menores: `RUIDO_FIRMA` hardcodeado vs. jueces-como-dato + docstring de cabecera stale | parcial |  | sin medir |  |  |
| [M57](deuda/M57.md) | Zonas como fuente única de alcance para los extractores (consumidores pendientes de `_zonas_linea`) | abierta |  | sin medir |  |  |

#### derivers (14)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B146](deuda/B146.md) | Pie con parte pre-«por»: «Recurso interpuesto a favor de X por su defensor» pierde la parte (y el «por libre» de gram_v2 diferido) | abierta | `recurrente` | 5 casos leídos (H187) |  |  |
| [B175](deuda/B175.md) | `_RE_SOBRE`: `\b` roto por token pegado del índice («Federals/» sin espacio) — testigo 343_p1237 (Hug) | abierta |  | 1 testigo (343_p1237) (H219) |  |  |
| [B232](deuda/B232.md) | `parte_ganadora` tiene valor en fallos que no revisan el fondo | abierta | `parte_ganadora`, `es_revision_fondo` | 63 de 5.737 fallos (51 recurrente_gana y 12 recurrente_pierde) (57.4, H317) |  |  |
| [M29](deuda/M29.md) | Capa de partes (petitioner/respondent): derivar actor/demandado + tipificación | parcial | `recurrente`, `recurrente_rol`, `recurrido` | 942 filas sin_zona y 873 sin_marcador_recurso en partes_fuente (v56.0, H267) |  |  |
| [M32](deuda/M32.md) | Clasificador de TIPO SCDB (petitioner/respondent): del nombre a la categoría de Spaeth | abierta |  | sin medir |  |  |
| [M33](deuda/M33.md) | Derivación de rol por carátula (epílogo con nombre, sin rol) | diseñada | `recurrente_rol` | 2.190 recurrentes con nombre y sin rol (v45.0, H233) |  |  |
| [M34](deuda/M34.md) | Re-clasificar rol-only → `rol_sin_nombre` (corregir inflación de `recurrente_ok`) | diseñada | `recurrente` | unos 80 casos (H162) | D25 |  |
| [M59](deuda/M59.md) | `extraer_normas` como etapa canónica: sidecar caso × norma × ámbito (el hecho separado de su interpretación) | parcial |  | sin medir |  |  |
| [M60](deuda/M60.md) | `csjn_analisis`: reescritura contra el schema vigente, post-madurez del pipeline | diferida |  | sin medir |  |  |
| [M61](deuda/M61.md) | Digesto Jurídico Argentino (ley 26.939) como PRIOR externo del índice de normas + `priorizar_normas.py` | abierta |  | sin medir |  |  |
| [M90](deuda/M90.md) | Arbitrariedad de sentencia aplicada por la Corte | parcial | `arbitrariedad`, `arb_fuente`, `arb_senal`, `arb_frase` | 1.302 fallos con la doctrina aplicada; κ 0,792 contra la marca de la Secretaría (5.075 fallos) (v57.3, H308) |  |  |
| [M91](deuda/M91.md) | Columna para los fallos con resultados distintos según el recurso | abierta | `multi_recurso` | al menos 70 de 5.737 fallos (lectura de un modelo sobre la parte dispositiva) (v57.4, H316) |  |  |
| [M92](deuda/M92.md) | Sacar `outcome` de csjn_casos.csv pide otra vía para los scripts que lo leen | abierta | `outcome` | 1.858 de 5.737 fallos con un valor de outcome que entra en la regla de admisibilidad (v57.4, H316) |  |  |
| [M93](deuda/M93.md) | El sí y el no están escritos de tres formas en los CSV | abierta | `es_queja`, `is_originaria`, `is_merit_decision`, `is_full_bench`, `division_por_cuestiones`, `arbitrariedad`, `es_conocido`, `reenvia`, `multi_recurso`, `es_revision_fondo`, `acceso_mixto`, `multi_recurrente`, `dictamen_presente`, `fragmenta_ratio` | 14 columnas: 7 con 1 y 0, 5 con si y no, 2 con True y False (57.4, H317) |  |  |

#### catalogo (4)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B045](deuda/B045.md) | Frontera catalográfica mal puesta entre casos consecutivos | abierta |  | 5.152 de 5.668 fallos con arrastre etiquetado como residuo (H055) |  |  |
| [B099](deuda/B099.md) | Tomo 336: construir_catalogo no detecta índice editorial | diferida |  | sin medir |  |  |
| [B152](deuda/B152.md) | Colisión de página: dos fallos que arrancan en la misma página colapsan en una fila (Figueiredo c/ Malagoli) | abierta |  | 1 par de fallos (Figueiredo c/ Malagoli) (H189) | D27 |  |
| [B192](deuda/B192.md) | Fallos impresos que el catálogo no indexa, absorbidos por el bloque de otra entrada | abierta |  | 7 fallos leídos (H291) |  |  |

#### cruzador (1)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B012](deuda/B012.md) | Catálogo de localización con `linea_fin` extendido sobre próximo caso | abierta, sin verificar desde registro (05/2026) |  | sin medir |  |  |

#### validacion (4)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B130](deuda/B130.md) | Gold de `reenvía`: clase negativa ruidosa (codificación) → κ no reportable | abierta | `reenvia` | κ 0,778 con 74 casos, solo 6 negativos (v50.0, H250) |  |  |
| [M76](deuda/M76.md) | SJ registra siete fallos con una página distinta de la del corpus y el cruce los pierde | abierta |  | 7 fallos (H230) |  |  |
| [M84](deuda/M84.md) | Los scripts públicos de sjconsulta guardan datos de funcionarios en el cache local | parcial |  | 3 scripts; la copia que se publica ya sale limpia (H262) |  |  |
| [M85](deuda/M85.md) | El candado de documentación no ve un archivo de validación generado con un parser anterior | abierta |  | 4 archivos de output/validacion con 43 cifras citadas; 2 sin versión del parser en el archivo (v47.3, H244-22) |  |  |

#### orquestador (4)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [M24](deuda/M24.md) | `check_regresion` general: runner que englobe el harness del parser + el resto de checks deterministas | diferida |  | sin medir |  |  |
| [M30](deuda/M30.md) | Centralizar resolución de paths + orquestador de re-corrida downstream | abierta, sin verificar desde H153 |  | sin medir |  |  |
| [M38](deuda/M38.md) | Disparo de los gates de cierre: pre-commit vs paso del cierre | abierta |  | sin medir | D26 |  |
| [M62](deuda/M62.md) | Candados de ciclo como GATE del orquestador (el freno no puede depender de un script aparte) | parcial |  | sin medir |  |  |

#### herramientas (11)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [B041](deuda/B041.md) | Off-by-one entre auditor y `.md` | abierta, sin verificar desde registro (05/2026) |  | sin medir |  |  |
| [B042](deuda/B042.md) | Colisión de timestamp en `auditar_fallo.py` | diseñada |  | sin medir |  |  |
| [B047](deuda/B047.md) | Modelo de spans del auditor sin producción `epilogo` | abierta |  | sin medir |  |  |
| [B058](deuda/B058.md) | Pérdida de símbolo de grado (°) en numeración de considerandos | abierta | `considerando_text`, `por_ello_text`, `dictamen_text`, `texto_voto` | 1.251 caracteres U+001F en dos .md; 52 considerando_text, 17 por_ello_text, 66 dictamen_text y 41 texto_voto (v56.0, H271) |  |  |
| [M07](deuda/M07.md) | Reimplementación de heurísticas que la docstring del auditor prohíbe | abierta |  | sin medir |  |  |
| [M08](deuda/M08.md) | `_ordenar_y_validar` no implementa la validación que su nombre y docstring prometen | abierta |  | sin medir |  |  |
| [M45](deuda/M45.md) | Explorador v8: adjudicar poblaciones de gramática de zonas | parcial |  | sin medir |  |  |
| [M88](deuda/M88.md) | Acordadas manuscritas de la CSJN sin texto (1863–1965) | diferida |  | 1.595 acordadas sin .md (H277) |  |  |
| [M89](deuda/M89.md) | La consulta en línea y el explorador no leen los datos nuevos | abierta |  | de los 13 CSV de output/parser/, app.py lee 3 y exploradorv8.py lee 8; de output/externos/, las dos leen los históricos, las acordadas, las resoluciones y los informes de la Oficina de Estadísticas (H305) |  |  |
| [M94](deuda/M94.md) | La app de consulta carga las tablas enteras en memoria; pasar a consultas con DuckDB sobre los mismos CSV | abierta |  | pico de 658 a 707 MB con dos descargas a la vez (690 MB garantizados) (58.0, H319) |  |  |
| [M95](deuda/M95.md) | Repetir una búsqueda de Filtrar y descargar con una dirección | abierta |  | sin medir |  |  |

#### documentacion (5)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [M02](deuda/M02.md) | Reorganización del repo (continuación) | abierta, sin verificar desde H084 |  | sin medir |  |  |
| [M37](deuda/M37.md) | BITACORA atrasada respecto del código (H164–H165 sin documentar) | abierta |  | sin bloque de sesión en la BITÁCORA: H164, H165, H168 y H175 a H198 (H232) |  |  |
| [M41](deuda/M41.md) | Deriva del schema de directorios: salidas de diagnóstico fuera del árbol canónico | parcial |  | sin medir |  |  |
| [M63](deuda/M63.md) | `git status` como GATE del cierre (el árbol sucio sobrevivió a dos cierres) | diseñada, sin verificar desde H215 |  | sin medir |  |  |
| [M78](deuda/M78.md) | Discrepancias conocidas entre la documentación y los datos (candado `check_documentacion.py`) | abierta |  | 2 discrepancias conocidas y 25 variables con valor en los sumarios (v47.0, H244) | D22 |  |

#### metodologia (3)

| Código | Título | Estado | Variables | Magnitud | Decisión | Bloquea republicar |
|---|---|---|---|---|---|---|
| [M03](deuda/M03.md) | Refactor v18 — unidad operativa por línea | diferida |  | sin medir |  |  |
| [M18](deuda/M18.md) | Capa de anotación LLM para distinciones semánticas finas (futuro) | diferida |  | sin medir |  |  |
| [M56](deuda/M56.md) | Overlay curado en `_meta` para casos patológicos (overrides de valor y de frontera) | diferida |  | sin medir |  |  |

### Códigos y nombres que ahora están dentro de otra deuda (27)

Una deuda que se fundió en otra, o un nombre viejo sin código, se busca acá.

| Código o nombre viejo | Está en |
|---|---|
| B006 | [B028](deuda/B028.md) |
| B017 | [B126](deuda/B126.md) |
| B022 | [B020](deuda/B020.md) |
| B043 | [B018](deuda/B018.md) |
| B062 | [B189](deuda/B189.md) |
| B157 | [B186](deuda/B186.md) |
| B205 | [B189](deuda/B189.md) |
| B231 | [B105](deuda/B105.md) |
| M28 | [HM-01](deuda/HM-01.md) |
| VIS004 | [B104](deuda/B104.md) |
| calidad parse_parte — prefijo rol + inversión nombre | [M29](deuda/M29.md) |
| capa dictamen | [M81](deuda/M81.md) |
| Capa-fuente es_queja | [B110](deuda/B110.md) |
| colector de firma sin breaks de epílogo | [B160](deuda/B160.md) |
| csjn_analisis_v4 | [M60](deuda/M60.md) |
| declarationUncon | [M87](deuda/M87.md) |
| doctrina de la arbitrariedad | [M90](deuda/M90.md) |
| extractor epílogo — sin_zona en cierre por firma | [M29](deuda/M29.md) |
| Frente B | [M80](deuda/M80.md) |
| Frente B — materia | [M80](deuda/M80.md) |
| M35-④ | [M35](deuda/M35.md) |
| multi-recurrente — cola sin resolver | [M29](deuda/M29.md) |
| multi-recurrente — rol single-valued | [M29](deuda/M29.md) |
| parse_parte — frente consolidado | [M29](deuda/M29.md) |
| post-B010 | [M82](deuda/M82.md) |
| Referencia: taxonomía oficial CSJN (Anuario Estadístico 2025) | [M64](deuda/M64.md) |
| voces de los sumarios | [M86](deuda/M86.md) |
