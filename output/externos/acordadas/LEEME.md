# Las acordadas de la Corte Suprema

Las acordadas que publica el sitio de la Corte, de 1863 a 2026. Hay una tabla con todas y el texto de las que se pudieron leer.

## Origen

La página de [acordadas](https://www.csjn.gov.ar/decisiones/acordadas) del sitio de la Corte Suprema. Los datos de la tabla son los que declara el sitio y el texto sale de los PDF que publica. Es información pública y acá solo cambia el formato. La bajada es del 27 de diciembre de 2026 y trae las 4.694 que el sitio declaraba ese día. Los PDF no están en el repositorio. Cada fila tiene el enlace al suyo.

## Universo

Son las acordadas y nada más. No son los fallos, que están en `output/parser`, ni las resoluciones administrativas. Son tres universos distintos y no se suman.

## Qué hay

- `csjn_acordadas.csv` tiene una fila por documento del sitio. Son 4.694 documentos y 4.676 acordadas, porque algunas tienen sus anexos o una segunda versión en un archivo aparte.
- `csjn_acordadas_manos.csv` dice qué mano escribió cada manuscrita de 1940 a 1965. Tiene 897 filas con `id`, `anio`, `numero`, `fecha`, `mano` y `dudosa` (1 si la mano no es segura).
- `csjn_acordadas_temas.csv` dice el tema de cada una de las 4.676 acordadas, con `id`, `anio`, `numero` y `tema`. **No es un dato de la Corte.**
- `md/` tiene el texto de 3.099, un archivo por documento. El nombre es el `id` de la tabla. Para llegar a una acordada se la busca en la tabla por `anio` y `numero` y se abre `md/<id>.md`.

## Columnas

| Columna | Qué trae |
|---|---|
| `id` | El número de descarga del sitio. Es el nombre del `.md` |
| `fecha` | La que declara el sitio (AAAA-MM-DD) |
| `anio`, `numero` | El año y el número de la acordada |
| `resumen` | El del sitio, sin las etiquetas de los enlaces. Está en todas |
| `expediente` | El del sitio. Falta en 2.974 |
| `parte` | `acordada` (4.676), `anexo` (15), `otra_version` (2) o `duplicado` (1) |
| `tiene_md` | 1 si el texto está en `md/`, 0 si no |
| `metodo` | Cómo se leyó el PDF. `texto_pdf` si traía el texto, `ocr` si es una imagen |
| `confianza_ocr` | La confianza media del OCR, de 0 a 100. Vacía si no hubo OCR. En las que tienen texto, menos de 65 es calidad baja (35 casos) |
| `enlace` | El PDF en el sitio de la Corte |
| `observacion` | Lo que se vio al revisar los números y los archivos repetidos, las fechas y los resúmenes (48 filas) |

Para contar acordadas hay que quedarse con las filas en que `parte` es `acordada`.

## Qué falta

- **El texto de 1.595.** Son manuscritas, de 1863 a 1965, y el OCR no las lee. Están en la tabla con su resumen y su enlace.
- **Parte del texto de algunas copias desvaídas.** El OCR saltea renglones enteros y `confianza_ocr` no lo muestra. La 47/1972 tiene 77,5 de confianza y 17 palabras, y la hoja está llena. Hay 19 `.md` leídos con OCR con menos de 60 palabras. Se miraron 9 contra el PDF y a las 9 les falta la mayor parte. Las pérdidas parciales no están contadas.
- **Seis filas llevan a un PDF que no es el suyo.** Es un error del sitio. Son las acordadas 144 y 145 de 1899, 247 y 248 de 1909 y 251 y 252 de 1910. `observacion` dice qué trae el PDF. Se encontraron porque dos acordadas compartían el archivo. Entre las que tienen texto no se encontró ninguna otra, comparando el mes y el año y el resumen con los del sitio. Las manuscritas no se revisaron.
- **Cinco resúmenes del sitio no corresponden a su acordada.** Son los de la 23/1965 y los de la 15, 16, 17 y 18 de 1967. `observacion` dice de qué trata cada una.

## Quién escribió las manuscritas de 1940 a 1965

Las 897 acordadas manuscritas de esos años se agruparon por letra, mirando la primera página de cada una. Hay 41 manos, numeradas de la que más escribió a la que menos. Las 19 de la tabla tienen 10 acordadas o más y suman 843. Las otras 22 suman 54. La mano de cada acordada está en `csjn_acordadas_manos.csv`, con las 16 dudosas marcadas.

La tabla dice entre qué fechas aparece cada letra. No dice quién era la persona, qué cargo tenía ni cuándo entró o se fue. Que una letra deje de aparecer no prueba que la persona se haya ido.

| Mano | Primera | Última | Acordadas | Mayor silencio, en años |
|---|---|---|---|---|
| 1 | 10/1955 | 09/1959 | 166 | 0,2 |
| 2 | 12/1948 | 03/1965 | 111 | 1,9 |
| 3 | 12/1959 | 11/1963 | 110 | 0,3 |
| 4 | 04/1940 | 12/1948 | 71 | 1,1 |
| 5 | 10/1960 | 02/1965 | 67 | 0,9 |
| 6 | 06/1949 | 09/1954 | 60 | 0,6 |
| 7 | 06/1945 | 02/1952 | 35 | 2,3 |
| 8 | 12/1944 | 01/1949 | 30 | 1,2 |
| 9 | 06/1952 | 08/1955 | 26 | 2,2 |
| 10 | 10/1940 | 12/1949 | 25 | 2,9 |
| 11 | 03/1942 | 02/1958 | 22 | 4,6 |
| 12 | 03/1949 | 10/1950 | 21 | 0,7 |
| 13 | 02/1954 | 05/1960 | 18 | 4,3 |
| 14 | 08/1945 | 12/1947 | 17 | 0,8 |
| 15 | 07/1949 | 03/1950 | 17 | 0,2 |
| 16 | 11/1950 | 06/1952 | 16 | 0,6 |
| 17 | 02/1940 | 09/1943 | 11 | 1,4 |
| 18 | 12/1952 | 04/1953 | 10 | 0,2 |
| 19 | 06/1956 | 09/1957 | 10 | 0,6 |

Las fechas son las del sitio y, como el silencio, no cuentan las dudosas. El silencio es el tiempo más largo entre dos acordadas seguidas de la misma mano. Las manos 16 y 18 se parecen mucho y pueden ser la misma.

## El tema

El sitio no carga el tema. Lo pone un programa que busca palabras en el resumen, con los patrones de `_meta/acordadas/temas.csv`. Se prueban en orden y gana el primero que coincide, así que cada acordada está en un solo tema aunque trate de dos cosas. En las cinco cuyo resumen no corresponde se usó `observacion`.

| Tema | Acordadas |
|---|---|
| Personal, cargos y obra social | 1.381 |
| Feria y días inhábiles | 941 |
| Sueldos, presupuesto y montos | 548 |
| Organización de los tribunales | 533 |
| Reglamentos y trámite | 423 |
| Conjueces y subrogancias | 325 |
| Honores y adhesiones | 239 |
| Presidencia de la Corte y otros poderes | 136 |
| Otros | 150 |

Otros junta las de asunto suelto y las que el resumen no permite ubicar, como las que solo dicen que modifican otra acordada.

En una muestra de 200 al azar, el tema coincidió con el de la lectura en 171 (85,5 %, entre 80,0 y 89,7). La lectura la hizo un modelo, Claude, y no una persona. Después se corrigieron siete reglas. El detalle está en `estadisticas/validacion/temas_acordadas/`.

## Cuidado con el texto

El texto es el que leyó el OCR, sin corregir.

**Cuánto se lee mal.** Se midió en 30 páginas sorteadas por década, unas 6.600 palabras a máquina, contra una transcripción hecha mirando la imagen y sin ver el OCR. La transcripción la hizo un modelo, Claude, y no una persona. El operador dio una lectura general a cinco. En el texto a máquina, con cada década pesada por sus páginas, está mal el 2,4 % de los caracteres (entre 1,3 y 3,7) y el 6,7 % de las palabras (entre 4,6 y 9,0), contando tildes y puntuación. Al buscar una palabra de cuatro letras o más, el 3,0 % no aparece (entre 1,6 y 4,8).

| Década | Páginas | Caracteres mal | Palabras mal | No aparecen al buscar |
|---|---|---|---|---|
| 1960 | 4 | 3,1 % | 12,2 % | 6,0 % |
| 1970 | 5 | 2,6 % | 11,1 % | 5,8 % |
| 1980 | 5 | 4,3 % | 7,6 % | 2,5 % |
| 1990 | 5 | 4,3 % | 9,7 % | 6,1 % |
| 2000 | 4 | 0,9 % | 3,4 % | 0,2 % |
| 2010 | 4 | 1,0 % | 2,2 % | 1,1 % |
| 2020 | 3 | 0,8 % | 4,6 % | 0,9 % |

Son pocas páginas por década y cada fila es orientativa. El método y los datos están en `estadisticas/validacion/ocr_acordadas/`.

- **Los ordinales están mal en todas las leídas con OCR.** El modelo no escribe nunca el signo º y pone otro carácter. "Art. 3º" puede quedar como "art. 39", que parece un artículo válido.
- **Lo escrito a mano no sirve.** De 40 números, días y notas a mano salieron bien 2.
- **Los sellos con el nombre de quien firma y el membrete en cursiva tampoco.** Tienen mal el 88 % y el 56 % de las palabras.

Antes se habían comparado 30 documentos al azar con su PDF, repartidos por década, en el comienzo de la primera página y el final de la última.

- El texto a máquina se lee bien en casi todos. Los cuadros y las listas de nombres salen con errores.
- **El número y el día suelen estar escritos a mano y el OCR los lee mal.** El número salió bien en 11 de los 30 y algunos errores parecen un número válido. Hay que usar el número y la fecha de la tabla, o los del encabezado de cada `.md`, que son los del sitio.
- **Las firmas no sirven para saber quién firmó**, salvo en las que tienen firma digital o texto propio. Hasta 1990 los ministros suelen estar nombrados en el primer párrafo. Desde los años noventa y hasta la firma digital, para saber quién firmó hay que ver el PDF.
- Las fechas son las que carga el sitio. Nueve están mal y lo dice `observacion`. En las manuscritas se controlaron pocas.

## Actualizar

```
python scripts/auxiliares/descargar_acordadas.py
python scripts/auxiliares/convertir_acordadas.py --tessdata CARPETA
python scripts/analisis/tabla_acordadas_csjn.py
python scripts/analisis/tabla_temas_acordadas.py
```

Los dos primeros dejan los PDF y los `.md` en `scripts/diagnostico/acordadas/`, fuera del repositorio. El cuarto arma `csjn_acordadas_temas.csv` y el tercero el resto de la carpeta, salvo `csjn_acordadas_manos.csv`, que se hizo leyendo los PDF y no sale de ningún script. `parte` y `observacion` salen de `_meta/acordadas/observaciones.csv`.
