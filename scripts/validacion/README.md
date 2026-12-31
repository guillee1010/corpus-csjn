# scripts/validacion/

Subsistema de **validación de confiabilidad** del pipeline. No es forense de sesión:
es esencial y reproducible — produce la tabla de κ que reporta la calidad del dataset.
*(Promovido desde `scripts/diagnostico/kappa/` — ver nota de paths al final.)*

## Scripts

### `kappa_confiabilidad.py` *(leído)*
κ de Cohen entre la predicción del parser y el gold humano, **por variable**.
No es κ de doble codificación (esa validaría la reproducibilidad del codebook con una
2.ª codificación; esto mide parser ↔ gold).

- IC 95% por bootstrap (default 5.000 réplicas, seed 42); lectura Landis-Koch.
- Normaliza a NA: `{"", "-", "revisar"}` y valores puramente numéricos.
- Variables evaluadas: `es_revision_fondo`, `via_recurso`, `disposicion`,
  `parte_ganadora`, `reenvia` (la lista `VARIABLES` se edita en el head del script;
  para sumar `cuestion_federal`/`dictamen`/`materia` hay que agregar la fuente en `SOURCES`).
- CLI: `--gold <xlsx|csv> --recursos <csv> [--casos <csv>] [--out <csv>] [--boot N]`.
- Desde v0.2 (H244) cuenta solo las filas del gold que son `tipo_entrada = fallo` en `--casos`
  (por defecto `output/parser/csjn_casos.csv`) e informa las que deja afuera. El gold no se modifica.

```powershell
python scripts\validacion\kappa_confiabilidad.py `
  --gold scripts\validacion\golds\planilla_M20_57GOLD_parte_limpia.xlsx `
  --recursos output\parser\csjn_casos_recursos.csv `
  --out output\validacion\kappa_resultados_parte.csv
```

### `cruce_sjconsulta.py` *(H221, M66)*
Cruce de la posición de cada juez titular entre el corpus y sjconsulta (base de sumarios de la
Secretaría de Jurisprudencia), como segundo codificador externo. Lee `output/parser/csjn_casos.csv`
(read-only) y escribe en el cache local (JSON limpios por mes + `posiciones_AAAA.csv`).

- Baja los sumarios por mes desde sjconsulta (pausa 1,5 s); reusa el cache; si un mes falla, reintenta por quincenas.
- v0.3: guarda también la capa funcionarial (código de usuario, nombre, cargo y fechas de carga/modificación por sumario, análisis y elemento cargado), sin CUIL ni mail; cache `sj_AAAAMM_v03.json`. Uso analítico; anonimizar en toda exposición.
- Reintentos: mes → quincenas → semanas, y hasta 3 intentos por página.
- Excluye fallos con CONJUECES en SJ. Diferencias de definición conocidas en M67.
- v0.5 (H235, M72): los nombres de jueces se comparan con `norm_juez` (guion, raya y semirraya como espacio; SJ escribe GARCIA-MANSILLA). `colisiones_pagina` cuenta los fallos de SJ por tomo y página, con la definición de `unir_sjconsulta.py`. `posiciones_AAAA.csv` sigue guardando todas las filas; la exclusión de las páginas con más de un fallo de SJ la hacen los scripts de κ.
- CLI: `AAAA [--cache DIR]` (default `scripts/diagnostico/sjconsulta/`, gitignoreado).

```powershell
foreach ($y in 2016..2026) { python scripts\validacion\cruce_sjconsulta.py $y *> scripts\diagnostico\sjconsulta\log_$y.txt }
```

### `descargar_sjconsulta.py` *(H241, M66)*
Descarga nueva de sjconsulta con el **registro entero**, a una carpeta propia
(`scripts/diagnostico/sjconsulta_v04/`, gitignoreada; la crea el script). No toca el cache `v03` ni lo reemplaza
todavía: los scripts de κ y de análisis siguen leyendo el `v03`.

- Reusa la descarga de `cruce_sjconsulta.py` (v0.7: `descargar` y `cargar_mes` aceptan un limpiador por página, un
  sufijo, una carpeta y `indent`; sin esos argumentos hacen lo mismo que antes). Retoma solo: no vuelve a pedir un mes
  que ya tiene su `sj_AAAAMM_crudo.json`.
- v0.5 (H281): mientras rescata un mes día por día muestra un renglón por día (`03/2005 día 25 de 31: total declarado 23 ·
  descargados 21 · faltan 2`). Antes no imprimía nada hasta terminar el mes. No cambia qué pide, qué guarda ni qué anota.
- v0.4 (H245): `2004 1863` va de lo más nuevo a lo más viejo; el mes que el sitio no entrega se rescata día por día, con
  lo perdido en `faltantes.csv`; un tramo incompleto es un error; los años sin día ni mes se piden una sola vez
  (`sj_AAAA00_crudo.json`); frena ante un rechazo o tres períodos seguidos sin bajar.
- v0.2 (decisión del operador, 8/12/2026): guarda el registro tal como lo manda el sitio, completo, incluida la capa
  funcionarial (código, apellido, nombre, cargo, estado y fechas de quien cargó cada elemento). El sitio puede cambiar
  o cerrarse, y un dato que no se tomó ya no se recupera.
- No guarda el CUIL (`nombreUsuario`), el mail ni los datos de la cuenta de cada empleado (`intentos`, `tieneToken`),
  la misma minimización de la v0.3 de `cruce_sjconsulta.py`.
- **La carpeta es solo local**, como la del `v03`: tiene nombres de empleados; no se versiona ni se publica. Para lo
  que salga de ahí están `aplanar` (vista ordenada de un registro, sin datos de personas, con los nombres de campo de
  la v0.3 más los nuevos) y `sin_personas` (copia de un registro sin la capa funcionarial).
- Cada registro es `{"id_sumario", "an_origen", "crudo"}`. `an_origen` (cámara de origen y objeto del juicio) se
  resuelve al bajar, porque el sitio manda el expediente completo una sola vez por respuesta.
- Al terminar corre un chequeo, mes por mes, que imprime y guarda en `chequeo_v04.txt` solo cantidades y nombres de
  campos: lo que no tiene que estar (CUIL, mail, cuenta), cobertura, y comparación con el cache `v03`.
- v0.3: el chequeo A2 cuenta solo los valores con forma de dirección de mail. La descarga completa (29.713 sumarios,
  250 meses) dio 5.138 valores con arroba y ninguno era un mail: el catálogo viejo de materias escribe sus temas con
  una arroba adelante. `--inventario` lista los campos de la carpeta (nombres, tipos y cantidades, sin valores) en
  `inventario_v04.txt`.
- Tabla por fallo: `scripts/analisis/tabla_fallos_sjconsulta.py` v0.7 lee esa carpeta y escribe en ella
  `fallos_sjconsulta.csv`, una fila por fallo de sjconsulta, sin datos de personas ni texto de sumarios, y
  `resumen_fallos_sjconsulta.txt`. Los sumarios sin análisis (1.958, casi todos de 2006) se agrupan por documento y
  expediente. Trae los votos de las dos maneras en que el sitio los codifica: por bloques (completos desde 2017) y
  por ministro (`votosSumario` y `expedienteSumario.votos`, 2006 a 2011). La equivalencia de los tipos por ministro
  con las categorías del corpus no está medida. `expediente_fuero` es el prefijo del expediente, no el tribunal de
  origen. La v0.1 midió la llave con `paginaFallo`: no agrega ningún par (M76 sigue igual).
- Tests con registros sintéticos: `scripts/tests/test_descargar_sjconsulta.py` y `test_tabla_fallos_sjconsulta.py`.

```powershell
python scripts\validacion\descargar_sjconsulta.py 2006 2026
python scripts\validacion\descargar_sjconsulta.py --solo-chequeo
python scripts\validacion\descargar_sjconsulta.py --inventario
python scripts\analisis\tabla_fallos_sjconsulta.py
```

### `sjconsulta_sin_funcionarios.py` *(M84, D10 b)*
Arma aparte la versión del cache de sjconsulta sin la capa funcionarial y prueba que no se pierde nada más. No toca las
carpetas que lee ni hace pedidos al sitio. Escribe lo publicable en `scripts/diagnostico/sjconsulta_publicable/` y los
controles en `scripts/diagnostico/sjconsulta_revision/`, las dos gitignoreadas.

- Lee las descargas de registro entero (`sjconsulta_v04/` y `sjconsulta_historico/`, las que existan) y el cache `v03`.
- En los crudos saca lo que saca `sin_personas` y las carátulas internas (`caratulaLex`, `caratula`, `caratulaFallo`;
  D28). En el `v03` saca la clave `funcionarial`. Las carátulas públicas (`autos`, `caratulaWeb`) quedan.
- En `sjconsulta_publicable/`: `fallos_sjconsulta.csv` (la tabla por fallo de `tabla_fallos_sjconsulta.py` con todas
  las carpetas de crudos, desde 2006, `--desde-anio`) y `fallos_sjconsulta_historico.csv` (lo anterior o sin año),
  `cobertura_por_anio.csv` y `cobertura_por_anio_historico.csv` (por año: filas, sumarios y cuántas filas traen cada
  columna), `v03/` limpio con su `casos_sjconsulta.csv` y `kappa_limpio/`. Con `--copiar-crudos`, también la copia
  limpia de los crudos, que pesa casi lo mismo que los originales. La tabla y la cobertura desde 2006 son las que se
  publican en `output/externos/` (`csjn_sjconsulta_fallos.csv` y `csjn_sjconsulta_cobertura.csv`, D29, H262). El histórico, de 1863 a 2005, va en `csjn_sjconsulta_fallos_historico.csv` y `csjn_sjconsulta_cobertura_historico.csv` (H263 y H286).
- En `sjconsulta_revision/`: `informe_sin_funcionarios.txt`, `diferencias_original_limpia.csv` (cada valor que difiere
  entre la tabla original y la limpia; lo de funcionarios descripto, sin su valor), `sumarios_repetidos.csv` (los
  sumarios que están en más de un archivo y dónde) y `_parcial/`.
- Controles: una comparación independiente de `sin_personas` cuenta por ruta lo que falta en la copia y avisa si sale
  algo que no es de funcionarios; cuenta en la copia las claves con nombre de dato de persona y los valores con forma de
  mail o CUIL; compara `aplanar`, la tabla por fallo, `casos_sjconsulta.csv` y las salidas de `kappa_sjconsulta.py`
  con el original y con la copia. Sale con 1 si algo no da igual.
- v0.2 y v0.3: muestra el avance (mes, archivo, porcentaje de los MB y tiempo que falta); graba un resultado por
  archivo en `_parcial/` y una corrida nueva retoma desde ahí, así que un corte pierde a lo sumo el archivo en curso;
  al leer saltea los PDF de los fallos en base64 (`documentoSumario.pdf`, H249), que ningún control ni la tabla usan,
  y dice cuántos fueron y cuánto pesaban (con `--copiar-crudos` los lee enteros). Nunca escribe, mueve ni borra en las
  carpetas que lee; si el destino está dentro de una, frena.
- v0.4 a v0.6: dice campo por campo qué difiere entre la tabla original y la limpia (una diferencia que es solo de la
  capa funcionarial no cuenta como pérdida); parte la tabla y la cobertura en desde 2006 y el histórico; ubica los
  sumarios repetidos entre archivos. `--sin-kappa` saltea las corridas de `unir_sjconsulta.py` y del κ.
- v0.7 a v0.9: `--medir-caratulas` cuenta, por ruta, cómo son las carátulas internas frente a la pública del objeto que
  las contiene (vacía, igual, igual salvo puntuación, distinta con más, menos o las mismas iniciales) y escribe
  `caratulas_internas.csv` en la carpeta de revisión, sin textos. `--ejemplos N` muestra N pares solo en pantalla.
- v0.10 (H282): un sumario que está en más de un archivo cuenta una sola vez en la tabla y en la cobertura, la primera.
- v0.11 (H283): una carpeta temporal vacía que Windows no deja borrar ya no corta la corrida. Si adentro queda un archivo de otra corrida, no hace los controles 5 y 6 y el resultado es REVISAR.
  Compara cada repetición con la primera (columna `iguales` de `sumarios_repetidos.csv`) y controla que la tabla sume los
  sumarios distintos; si no cierra, el resultado es REVISAR.
- Test con registros sintéticos: `scripts/tests/test_sjconsulta_sin_funcionarios.py`.

```powershell
python scripts\validacion\sjconsulta_sin_funcionarios.py
```

### `votos_sjconsulta.py` *(M66, B098, B099)*
Votos por juez de los tomos 335 y 336, cuyas firmas son imágenes, tomados del análisis de cada fallo en sjconsulta.
Escribe en `scripts/diagnostico/sjconsulta_335_336/`, gitignoreada y **solo local**. No toca los CSV canónicos.

- `--plan` (sin conexión) dice qué se va a pedir. `--prueba` pide 5 fallos con dos controles conocidos. `--bajar` pide
  los que falten y retoma. `--tabla` (sin conexión) arma la tabla, la cobertura contra el índice impreso y una muestra
  de 20 fallos para leer contra la firma.
- Usa las exclusiones de datos personales y el candado de `descargar_sjconsulta.py`.
- Frena si el sitio rechaza, pide un captcha o deja de contestar 3 fallos seguidos.
- Estos votos no entran en el κ contra sjconsulta: es la misma fuente.
- `votos_tomo_335_336.py` contrasta esa tabla con lo que el tomo tiene escrito (encabezados de voto, atribuciones al pie
  de los sumarios y notas). No se conecta al sitio ni corrige; deja `contraste_tomo.csv` y `contraste_tomo.txt`.

### `descargar_acuerdos_sjconsulta.py` *(H284, H287)*
Baja el listado de fallos de cada acuerdo de la Corte desde la consulta de acuerdos de sjconsulta, que empieza el
03/02/2015. Cada acuerdo trae todos los fallos firmados ese día, los publicados en la colección de Fallos y los que no
(remisiones, inadmisibles, competencias). Escribe en `scripts/diagnostico/sjconsulta_acuerdos/`, gitignoreada y **solo
local**: un archivo por acuerdo (`ac_AAAAMMDD_crudo.json`) con el registro de cada fallo tal como lo manda el sitio. No
toca los CSV canónicos.

- Pide lo mismo que el calendario al navegarlo: la lista de fechas, el acuerdo de cada día y su listado de a 10 fallos.
- No pide la búsqueda libre de Fallos completos ni el PDF del acuerdo ("Descargar Acuerdo"): las dos pasan por la
  verificación reCAPTCHA del sitio y el script no la saltea. Tampoco pide el análisis ni el PDF de cada fallo.
- Va del acuerdo más nuevo al más viejo y retoma solo. Un acuerdo se graba únicamente si llegaron todos los fallos que
  el sitio declara; el que no se pudo bajar queda en `faltantes.csv` y se reintenta en la corrida siguiente.
- Si el sitio tiene un fallo dañado y da error 5xx en toda página que lo incluya, lo esquiva, baja los demás y anota el
  hueco en `incompletos.json`, que también sale en el chequeo. `--rehacer dd/mm/aaaa` vuelve a pedir ese acuerdo.
- Muestra el avance dentro de cada acuerdo (fallos y porcentaje), avisa si está reintentando y deja un renglón por
  acuerdo terminado.
- Frena si el sitio rechaza, contesta una página en lugar del listado o no entrega 3 acuerdos seguidos.
- `--chequeo` (sin conexión) cuenta lo que hay: acuerdos y fallos por año, cuántos fallos traen dato en cada campo y los
  valores de los campos de pocas categorías. Deja `chequeo_acuerdos.txt`.
- Usa las exclusiones de datos personales de `descargar_sjconsulta.py`.
- Test con un sitio de mentira: `scripts/tests/test_descargar_acuerdos_sjconsulta.py`.
- Tabla en CSV: `scripts/analisis/tabla_acuerdos_sjconsulta.py` v0.2 (H288, H289) lee esa carpeta y escribe en ella
  `acuerdos_sjconsulta_fallos.csv` (un fallo por fila, con los 30 campos del sitio sin sacar ninguno, más fecha, tomo,
  página, la llave del corpus y `en_corpus`), `acuerdos_sjconsulta_fechas.csv` (una fila por fecha del calendario) y
  `tabla_acuerdos_informe.txt` (columnas con dato, columnas que no varían y el cruce con el corpus tomo por tomo).
  Muestra el avance y tarda segundos. `id_analisis` es el mismo identificador que `id_analisis_sj` de la tabla de
  sumarios. Test: `scripts/tests/test_tabla_acuerdos_sjconsulta.py`.
- Versión publicable (v0.2): `acuerdos_sjconsulta_fallos_publicable.csv` es la misma tabla sin `caratula` (la del
  expediente, que trae nombres completos en casos que la Corte publica con iniciales; D28), sin `cabecilla` ni
  `html_relevancia`. Quedan `caratula_fallo` (la de publicación), `alias` y el número de expediente. El script no
  publica nada: llevarla a `output/externos/` es una decisión del operador.
- Publicadas en H290 (D35), copiadas sin cambios desde la carpeta local: `acuerdos_sjconsulta_fallos_publicable.csv` es
  `output/externos/csjn_sjconsulta_acuerdos_fallos.csv` y `acuerdos_sjconsulta_fechas.csv` es
  `output/externos/csjn_sjconsulta_acuerdos_fechas.csv` (CODEBOOK §9.4). Para actualizarlas se corre la descarga, la
  tabla y se copian de nuevo.

```powershell
python scripts\validacion\descargar_acuerdos_sjconsulta.py
python scripts\validacion\descargar_acuerdos_sjconsulta.py 2026 2024
python scripts\validacion\descargar_acuerdos_sjconsulta.py --chequeo
python scripts\analisis\tabla_acuerdos_sjconsulta.py
```

### `descargar_resoluciones_csjn.py` *(H285)*
Baja el listado de resoluciones de la Corte desde `www.csjn.gov.ar/decisiones/resoluciones` (resoluciones
administrativas: contrataciones, pagos, personal, convenios). Medido el 28/12/2026: 102.722, de 1996 a 2026. Escribe en
`scripts/diagnostico/csjn_resoluciones/`, gitignoreada y **solo local**: un archivo por año (`res_AAAA_crudo.json`) con
el registro de cada resolución tal como lo manda el sitio. No toca los CSV canónicos.

- Pide lo mismo que la página al pasar de hoja, de a 20, con el filtro de fechas de la búsqueda avanzada, un año por
  vez. La página no tiene captcha. Cada pedido lleva el token que trae la página (`X-CSRF-TOKEN`).
- No baja los PDF (`documentos/descargar?ID=<docId>`, más de cien mil archivos): es una decisión aparte.
- Va del año más nuevo al más viejo y retoma solo. Un año se graba únicamente si llegaron todas las resoluciones que el
  sitio declara; el que no se pudo bajar queda en `faltantes.csv`. Sin años en el comando, baja hasta que lo bajado suma
  el total del sitio. `--rehacer AAAA` vuelve a pedir un año (el año en curso sigue sumando resoluciones).
- Muestra el avance dentro de cada año y un renglón por año terminado, con el porcentaje del total del sitio.
- Frena si el sitio rechaza, si la página ya no trae el token o si no entrega 3 años seguidos.
- `--chequeo` (sin conexión) cuenta lo que hay: resoluciones por año, campos con dato, tipo de documento y temas. Deja
  `chequeo_resoluciones.txt`.
- La carpeta de la descarga no se versiona. Lo que se publica está en `output/externos/resoluciones/` (H296, D38).
- Test con un sitio de mentira: `scripts/tests/test_descargar_resoluciones_csjn.py`.
- Tabla en CSV: `scripts/analisis/tabla_resoluciones_csjn.py` v0.2 (H296) escribe en
  `output/externos/resoluciones/` la tabla que se publica (`csjn_resoluciones.csv`) y la de años
  (`csjn_resoluciones_anios.csv`, con los números de resolución que el sitio no tiene). En la carpeta de la descarga deja
  `resoluciones_csjn.csv` (sin sacar ningún campo) y `tabla_resoluciones_informe.txt`. Test: `scripts/tests/test_tabla_resoluciones_csjn.py`.

```powershell
python scripts\validacion\descargar_resoluciones_csjn.py
python scripts\validacion\descargar_resoluciones_csjn.py 2026 2020
python scripts\validacion\descargar_resoluciones_csjn.py --chequeo
python scripts\analisis\tabla_resoluciones_csjn.py
```

### `kappa_sjconsulta.py` *(H221, M66)*
Hace auditable la validación externa de votos. Recalcula desde el cache de `cruce_sjconsulta.py`
(importa su lógica, no la duplica) los pares juez×fallo y escribe en `output/validacion/`:
`kappa_sjconsulta.csv` (acuerdo y κ por año y total, IC 95% por bootstrap por fallo),
`kappa_sjconsulta_matriz.csv` (matriz SJ × corpus) y `sjconsulta_manifest.csv` (sha256 y registros
de cada archivo del cache). Los tres son agregados o hashes, sin datos personales, y se versionan.

v0.2 (H235, M72 y M69): deja afuera las páginas con más de un fallo de SJ (la regla de `kappa_disposicion_via_sj.py`)
y compara los nombres con `norm_juez`. La columna `conjuntos_distintos` de la v0.1 se separa en `sin_posiciones_corpus`
(entradas del corpus sin posiciones, que no son fallos comparados) y `panel_distinto`; se suman `panel_igual`, el κ
estricto (`*_estricto`, el juez que está en una sola fuente cuenta como desacuerdo) y `misma_pagina_excluidos`.
Escribe además `kappa_sjconsulta_cobertura.csv`: los fallos del corpus por período de su fecha y por qué quedan dentro
o fuera de la comparación (comparado, SJ sin votos, conjueces, misma página, corpus sin posiciones, sin par en SJ).

v0.4 (M84): `--salida DIR` escribe los cuatro archivos en otra carpeta y no pisa los de `output/validacion/`.

v0.5 (H274): anota en `kappa_huellas.csv` la huella de los datos que usó (`kappas_vigentes.py`).

v0.7 (H269): el κ sale de `scripts/pipeline/comunes.py`, como en los otros scripts de κ contra sjconsulta; mismos números.

v0.6 (H269, mejora 10 de la auditoría del 27/12): por defecto lee la tabla publicada
`output/externos/csjn_sjconsulta_fallos.csv` (con `sjconsulta_publicada.py`), así el κ se repite desde un clon. El cache
sigue con `--cache DIR`; solo en ese modo se reescribe `sjconsulta_manifest.csv`, que describe el cache. Con la tabla, su
sha256 va en el encabezado. El encabezado dice también la versión del parser. Con el parser de cada publicación anterior
(v47.15 para este archivo) la tabla da las mismas cuentas y el mismo κ; los intervalos cambian en el cuarto decimal
porque el bootstrap toma los fallos en otro orden, y en la cobertura un fallo de 2006-2014 pasa de `sj_sin_votos` a
`sin_par_en_sj`.

v0.3 (H244-22, B198, pedido del operador): mide al parser. Antes de comparar deshace las correcciones de
`_meta/jueces/correcciones_posiciones.csv` con `cruce_sjconsulta.posiciones_del_parser()` (que usan también el cruce y
`kappa_sjconsulta_posiciones.py`), así la cifra publicada no cambia con la tabla. Con `--dataset` compara la salida
corregida y escribe `kappa_dataset_sjconsulta*.csv`, otra cifra con su propio nombre; no toca los archivos del parser.

```powershell
python scripts\validacion\kappa_sjconsulta.py
```

### `superficie_b177.py` *(H221, B177)*
Por caso: marcas de disidencia parcial en la firma y en headers dentro del rango de líneas del fallo, contra lo
que publica `posiciones`. Salida `output/validacion/superficie_b177.csv`.

### `output/validacion/adjudicacion_sjconsulta_h221.csv` *(dato curado, H221)*
Una fila por discrepancia corpus × sjconsulta adjudicada: clase (B177, B179, B019…), quién tiene razón,
si se leyó con texto y la evidencia con número de línea. Cada fila leída se verifica con
`scripts/diagnostico/extraer_caso.py <caso_id>`.

### `superficie_b179.py` *(H224, B179)*
Fórmulas con que un juez deja a salvo su posición dentro del voto común (remisión a su voto o disidencia
en un precedente, "por mayoría" en el por_ello, mayoría con nombres, escisión del conjunto decisorio),
sobre `considerando_text` y `por_ello_text` des-guionados. Una fila por match, con los jueces de
`posiciones` nombrados en la ventana. Salida `output/validacion/superficie_b179.csv`. Es un piso.

### `output/validacion/adjudicacion_b179_h224.csv` *(dato curado, H224)*
Una fila por juez en cada fallo de la superficie B179 v0.6: clase (RV, RD, RA, VC, RS, PUB, FP_*), efecto
en el resultado (disiente si el por_ello dice "por mayoría"; concurre; sin_determinar) y evidencia.

### `output/validacion/adjudicacion_b179_h244.csv` *(dato curado, H244)*
Relectura de la anterior sobre la v47.2. Una fila por juez y, en los fallos decididos por cuestiones, por juez y cuestión: tipo
(`disidencia_en_texto`, `voto_propio_en_texto`, `decision_por_cuestiones`, `sin_determinar`, `no_b179` con su motivo), efecto
(disiente, disiente_en_parte, concurre, sin_determinar), mayoría de la cuestión, `posicion_publicada`, línea del tomo en base 0
(como `linea_inicio`), texto, lo que registra sjconsulta donde se tiene y la clase de H224. No cambia `posiciones`.

### `output/validacion/lectura_b179_h247.csv` *(dato curado, H247)*
Una fila por juez, 78 en 47 fallos, con la posición que surge de comparar lo que el fallo ordena con lo que el juez resolvía en el precedente.
`coincide` (si, no, en_parte, no_se_sabe, no_corresponde), `lectura` (qué se leyó) y `motivo`. Las 7 filas sin posición son frases leídas que
no lo son. No la lee ningún script. Corrige a `adjudicacion_b179_h244.csv` donde difieren.

### `output/validacion/votos_embebidos.csv` *(dato curado, H252)*
El inventario de los votos dichos dentro del voto común: una fila por juez, 99 en 59 fallos. Junta las dos tablas anteriores con lo que
apareció al leer toda oración del voto común que nombra a un firmante. `forma` (`remision`, `por_cuestiones`, `por_punto`, `funda_aparte`, `deja_a_salvo`,
`uno_por_uno`), `punto`, `frase`, `posicion_en_texto` (la leída), `coincide`, `posicion_publicada`, `por_mayoria`, `motivo` y `sesion`.
`check_votos_embebidos.py` avisa si el dataset trae una remisión que no está en la tabla, un fallo unánime que se resuelve "por
mayoría" o uno dividido por cuestiones sin anotar. Correrlo al sumar un tomo.

### `output/validacion/division_por_cuestiones.csv` *(dato curado, H253)*
Una fila por fallo y cuestión: qué se vota, quiénes deciden, quiénes se apartan, la fórmula que usa la Corte si la hay y una nota. Son los
cinco fallos con `division_por_cuestiones` = 1 y dos parecidos con 0 (332_p1671 y 331_p2745). La fórmula "escindir el conjunto decisorio"
está en tres y cita como antecedentes Fallos 319:3085, 322:1100 y 324:1411, anteriores al corpus.

### `output/validacion/votos_280_un_agravio.csv` *(dato curado, H307)*
Los votos de hasta 300 palabras que rechazan un agravio por el art. 280 y deciden los demás, una fila por juez, 26 en 20 fallos (B228).
`rechaza_por_280`, `decide`, `fundamento` y `resuelve`, leídos en `texto_voto`. No son del tipo B. `test_votos_280.py` avisa si aparece
uno que no está en la tabla. Correrlo al sumar un tomo.

### `output/validacion/lectura_b198_h244.csv` *(dato curado, H244)*
Las 24 filas de clase `parcial` del candado M68 por juez (header de disidencia parcial contra firma sin "parcial", o al revés),
leídas en el tomo. Por fila: header y su línea, calificador de la firma y su línea (base 0), `posicion_publicada`, quién tiene
razón (`header`, `firma`, `ambiguo`, `B186`), la posición que da la lectura y lo leído en el dispositivo. No cambia `posiciones`.
Desde la v47.3 (D14, H244-22) las 13 del header están en `_meta/jueces/correcciones_posiciones.csv`, junto con 329_p94.

### `output/validacion/b198_conocidas.csv` *(dato curado, H244-22)*
Los desacuerdos entre header del voto y firma que se publican como están impresos, uno por juez, con clase (`parcial` o
`cruzada`), decisión (`manda_la_firma`, `ambiguo`, `b186`) y lo leído. Los corregidos van en
`_meta/jueces/correcciones_posiciones.csv`. Los dos los lee el candado `check_b198_posiciones.py`.

### `output/validacion/b164_editoriales_leidas.csv` *(dato curado, H244-24)*
Las entradas que el parser pasa a `sumario_editorial` porque su bloque no tiene firma ni apertura de la Corte (regla C de
parser 47.6), cada una leída en el tomo, con lo leído. Hoy solo 347_p109, un artículo editorial. La lee el candado
`check_b164_editorial.py`.

### `validar_full_bench_sjconsulta.py` *(H243, B156)*
Compara `is_full_bench` y `titulares_ausentes` de `csjn_casos.csv` con la integración que codifica la
Secretaría de Jurisprudencia. Lee `fallos_sjconsulta.csv` del cache local (la tabla por fallo de
`scripts/analisis/tabla_fallos_sjconsulta.py`, sin datos de personas). No cambia nada del repo; deja su
informe, `validar_full_bench_sjconsulta.txt`, en la carpeta del cache. CLI: `[--cache <carpeta>] [--casos <csv>]`.

### Candados y mediciones *(solo lectura)*
`scripts/tests/correr_candados.py` corre estos cinco junto con los de `scripts/tests/` y el tablero de la deuda, con estos mismos argumentos.

| Script | Qué controla | Uso en los candados del ciclo |
|---|---|---|
| `check_m55_quorum.py` *(H201, M55)* | Fallos con `n_jueces` 1 o 2, que no pueden existir (quórum mínimo 3). | `--casos output/parser/csjn_casos.csv --out <csv> --esperar-filas 5894` |
| `validar_m68.py` *(H226, M68)* | Fallos con encabezado de voto o disidencia que no se refleja en `posiciones`; con `--por-juez`, juez por juez. | `--baseline output/validacion/m68_pool_baseline.csv --out <csv>` · `--por-juez --baseline output/validacion/m68_por_juez_baseline.csv --out <csv>` |
| `check_m71_palabras.py` *(H244, M71)* | Que `word_count` = `wc_mayoria` + `wc_votos` en todos los fallos y que la suma de `wc_voto` (una fila por `voto_firmantes`) dé `wc_votos`. Frena si aparece un fallo nuevo que no cierra o uno que suma de más. | `--baseline output/validacion/m71_baseline.csv --out <csv>` |
| `check_b198_posiciones.py` *(H244, B198)* | Que cada desacuerdo entre header del voto y firma (parcial contra no parcial, voto contra disidencia; la comparación de `validar_m68.py --por-juez`) esté en la tabla de correcciones o en `b198_conocidas.csv`. Frena y lista los que no tienen lectura; avisa si una conocida ya no está en desacuerdo. | `--out <csv>` |
| `check_b164_editorial.py` *(H244, B164)* | Que cada entrada que el parser pasa a `sumario_editorial` por no tener firma ni apertura de la Corte (regla C, parser 47.6) esté leída en el tomo y anotada en `output/validacion/b164_editoriales_leidas.csv`; frena con la lista de las que no. | `--out <csv>` |
| `medir_b206.py` *(H244, B206)* | Fallos que leen la firma del fallo anterior del mismo tomo. | `--outputs output/parser --corpus corpus --out <csv> --esperar 0` |
| `medir_b207.py` *(H244, B207)* | Entradas clasificadas como sumario que traen un fallo impreso; la lista se adjudica leyendo el tomo. | `--outputs output/parser --corpus corpus --out <csv>` |

### Resto del subsistema *(rol; internals sin leer — verificar)*
| Archivo | Rol (aproximado) |
|---|---|
| `build_m20.py` | Construye la planilla M20 (insumo de codificación a mano). |
| `validar_H120.py` | Regenera el gold `__rebuild` (su `OUT`). |
| `analizar_validacion_M20.py` | Análisis de la validación M20. |
| `CODEBOOK_M20.md` | Codebook de la codificación M20. |
| `M20_clave_parser_n300.csv` | Clave del parser para el n=300. |
| `textos_n300.csv` | Textos del n=300 para codificación blind. |
| `golds/` | Golds de validación: `…_57GOLD_parte_limpia` (binario, parte limpia) y `…codificar-56` (original 3-valores). `__rebuild` es derivado/regenerable. |

## Notas

- **Working files gitignoreados** que viven acá pero **no** se trackean:
  `reenvia_42.md` y `_extraidos_reenvia/`.
- **Paths:** `build_m20.py` y `validar_H120.py` hardcodean `HERE / <gold>`; con el move a
  `scripts/validacion/` hay que ajustarlos a `HERE / "golds" / <gold>`.
  `kappa_confiabilidad.py` no se ve afectado (usa `--gold`).

### `kappa_disposicion_via_sj.py` *(H224, M66)*
κ de Cohen con IC 95% bootstrap de `disposicion`, `via_recurso` y `es_queja` (`csjn_casos_recursos.csv`)
contra `sentido` y `tipo_recurso` de sjconsulta. Desde la v0.5 (H269) lee la tabla publicada; `--sj` sigue leyendo
`casos_sjconsulta.csv` del cache local. Con el parser 49.0 las dos fuentes dan los dos archivos idénticos. Las tablas de
equivalencia están al principio del script y son decisión del operador.
Salidas `output/validacion/kappa_disposicion_via_sj.csv` y `kappa_disposicion_via_sj_matriz.csv` (o `--salida`), con la
versión del parser y la fuente en la primera línea.

### `kappa_inconstitucionalidad.py` *(H258, M87)*
κ de `inconstitucionalidad` contra la marca de SJ. Desde la v0.4 (H269) lee la tabla publicada; `--sj` sigue leyendo
`casos_sjconsulta.csv` del cache. Con las dos fuentes da el mismo κ y las mismas cuentas, con un fallo menos en la tabla
(5.244 contra 5.245), una página que en el cache tomaba la marca del grupo de sumarios sin análisis.

### `cruce_anuario_acuerdos.py` *(H309)*
Totales de la tabla de acuerdos contra los de la Oficina de Estadísticas, en 2024, 2025 y los primeros semestres de 2025 y
2026. Siete medidas: fechas de acuerdo, fallos, decisiones, casos, inadmisibles, previsionales e inconstitucionalidad.

- Escribe `output/validacion/cruce_anuario_acuerdos.csv`, con las dos cantidades, la diferencia y el archivo de la Oficina.
- Frena si la fila que busca en un archivo de la Oficina no aparece justo una vez. Un informe nuevo se suma en `PERIODOS` y
  `FUENTES`.
- Lo que el cruce no dice está en el encabezado del script y en el CODEBOOK §9.4.

```powershell
python scripts\validacion\cruce_anuario_acuerdos.py
```

### `sjconsulta_publicada.py` *(H269)*
Lectura de `output/externos/csjn_sjconsulta_fallos.csv` para los κ: los fallos de SJ (filas `fallo`), los fallos de SJ
por página (se cuentan solo esas filas, como en el cache; la columna `fallos_sj_misma_pagina` de la tabla cuenta también
los sumarios sin análisis) y una fila por página con las columnas de `casos_sjconsulta.csv`. No escribe nada.

### `comparar_fuentes_sjconsulta.py` *(H269)*
Corre los κ contra SJ con el cache y con la tabla publicada en `output/_tmp_comparar_sjconsulta/` (ignorada por git) y lista lo que difiere, sin contar
los intervalos. No toca `output/validacion/`. Necesita el cache v03 y su `casos_sjconsulta.csv`, así que se corre en el
disco del operador. Muestra el avance paso por paso. Desde la v0.2 los scripts hijos corren con `PYTHONUTF8=1`, porque en
Windows su salida a un caño iba en cp1252, que no tiene "κ", y se caían; y si la corrida se corta, la siguiente saltea
los pasos ya hechos (`--de-nuevo` corre todo).

```powershell
python scripts\validacion\comparar_fuentes_sjconsulta.py
```

### `kappa_sjconsulta_posiciones.py` *(H224, M66)*
κ de posiciones juez × fallo contra SJ recomputado sobre el `csjn_casos.csv` vigente. Hasta la v0.3 leía
`posiciones_AAAA.csv` del cache; desde la v0.5 (H269) lee la tabla publicada, con las reglas de `kappa_sjconsulta.py`, y
el brazo A sale de `csjn_casos.csv` en el commit de H221 (8185ef7), comprobado con las 194 filas de cambios publicadas con
la v47.14 y con el brazo A de H235 (2.478 fallos, κ 0,9598). Reusa `pos_sj`/`cat_corpus`/`norm` y `kappa`/`boot`.
Brazo A (posiciones guardadas en H221) reproducía `kappa_sjconsulta.csv` de H221 (2480 fallos, 10.281 posiciones, κ 0,9598).
v0.2 (H235): aplica a los dos brazos las reglas de `kappa_sjconsulta.py` v0.2 (lee `fallos_sj_misma_pagina` de
`casos_sjconsulta.csv`); la columna del brazo B en el archivo de cambios pasa de `corpus_v433` a `corpus_vigente`,
con la versión del parser en el renglón de comentario.
Salidas `output/validacion/kappa_sjconsulta_posiciones.csv` y `kappa_sjconsulta_posiciones_cambios.csv`.

### `acuerdo_rechazos.py` *(H250, M27)*
Compara `admisibilidad` y `causa_inadmisibilidad` con `lectura_rechazos_484.csv`, la lectura de los 484 rechazos
que no tenían causa, y muestra el sentido que cargó la Corte en sjconsulta para cada valor. El acuerdo con la
lectura mide ajuste y no generalización, porque las reglas se escribieron con ella a la vista. Desde la 1.1 mide también
la causa leída en el dictamen contra `lectura_dictamenes_rechazo.csv` (152 rechazos que remiten al dictamen y 86
dictámenes de otros fallos leídos a ciegas, en tres muestras). Desde la 1.3 mide los 638 que faltaba leer
(`lectura_rechazos_resto.csv`). No escribe archivos.
