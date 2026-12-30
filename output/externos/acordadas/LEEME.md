# Las acordadas de la Corte Suprema

Las acordadas que publica el sitio de la Corte, de 1863 a 2026. Hay una tabla con todas y el texto de las que se pudieron leer.

## Origen

La página de [acordadas](https://www.csjn.gov.ar/decisiones/acordadas) del sitio de la Corte Suprema. Los datos de la tabla son los que declara el sitio y el texto sale de los PDF que publica. Es información pública y acá solo cambia el formato. La bajada es del 27 de diciembre de 2026 y trae las 4.694 que el sitio declaraba ese día. Los PDF no están en el repositorio. Cada fila tiene el enlace al suyo.

## Universo

Son las acordadas y nada más. No son los fallos, que están en `output/parser`, ni las resoluciones administrativas. Son tres universos distintos y no se suman.

## Qué hay

- `csjn_acordadas.csv` tiene una fila por documento del sitio. Son 4.694 documentos y 4.676 acordadas, porque algunas tienen sus anexos o una segunda versión en un archivo aparte.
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
| `observacion` | Lo que se vio al revisar los números y los archivos repetidos, las fechas y los resúmenes (43 filas) |

Para contar acordadas hay que quedarse con las filas en que `parte` es `acordada`.

## Qué falta

- **El texto de 1.595.** Son manuscritas, de 1863 a 1965, y el OCR no las lee. Están en la tabla con su resumen y su enlace.
- **Parte del texto de algunas copias desvaídas.** El OCR saltea renglones enteros y `confianza_ocr` no lo muestra. La 47/1972 tiene 77,5 de confianza y 17 palabras, y la hoja está llena. Hay 19 `.md` leídos con OCR con menos de 60 palabras. Se miraron 9 contra el PDF y a las 9 les falta la mayor parte. Las pérdidas parciales no están contadas.
- **Seis filas llevan a un PDF que no es el suyo.** Es un error del sitio. Son las acordadas 144 y 145 de 1899, 247 y 248 de 1909 y 251 y 252 de 1910. `observacion` dice qué trae el PDF. Se encontraron porque dos acordadas compartían el archivo. Entre las que tienen texto no se encontró ninguna otra, comparando el mes y el año y el resumen con los del sitio. Las manuscritas no se revisaron.
- **Cinco resúmenes del sitio no corresponden a su acordada.** Son los de la 23/1965 y los de la 15, 16, 17 y 18 de 1967. `observacion` dice de qué trata cada una.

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
- Las fechas son las que carga el sitio. Cuatro están mal y lo dice `observacion`.

## Actualizar

```
python scripts/auxiliares/descargar_acordadas.py
python scripts/auxiliares/convertir_acordadas.py --tessdata CARPETA
python scripts/analisis/tabla_acordadas_csjn.py
```

Los dos primeros dejan los PDF y los `.md` en `scripts/diagnostico/acordadas/`, fuera del repositorio. El tercero arma esta carpeta. `parte` y `observacion` salen de `_meta/acordadas/observaciones.csv`.
