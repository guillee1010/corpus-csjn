# Tableros de la Oficina de Estadísticas de la CSJN

Los informes estadísticos de la Corte Suprema, en CSV. Son 220 tablas de nueve informes, una por cada gráfico que trae datos.

## Origen

La Oficina de Estadísticas publica cada informe en PDF y como tablero de Tableau Public (https://www.csjn.gov.ar/transparencia/datos-estadisticos). No ofrece los datos en formato abierto y tiene desactivado el botón de descarga del tablero. Los números de estos CSV son datos públicos que el tablero manda al navegador de cualquiera que lo abre. `scripts/auxiliares/descargar_oficina_estadisticas.py` hace los mismos pedidos que la página, guarda la respuesta y la pasa a tabla. No se tomó nada que el tablero no mande al abrirlo.

## Universo

Estos datos cuentan **todo lo que ingresa a la Corte y todo lo que la Corte resuelve**. No son los fallos publicados en la *Colección de Fallos*, que es el universo del corpus, ni lo que carga la Secretaría de Jurisprudencia en sjconsulta. Sirven para comparar con los fallos de cada acuerdo (`output/externos/csjn_sjconsulta_acuerdos_fallos.csv`) y no con los trece CSV del corpus.

Cada tablero tiene su base y sus definiciones. Caso, fallo y decisión no son lo mismo. En 2024 la Corte dictó 12.521 fallos y resolvió 19.056 casos.

## Qué hay

- `informes.csv` tiene una fila por informe, con el título, la dirección del tablero, la fecha en que la Oficina lo publicó por última vez, la revisión, la fecha de bajada y cuántas tablas trae.
- Hay una carpeta por informe. En cada una, `_indice.csv` tiene una fila por gráfico y dice en qué pantalla está, cuál es su archivo, cuántas filas tiene y cómo se llaman sus columnas. Conviene empezar por ahí.
- Los demás CSV se llaman como la pantalla y la hoja del tablero, separadas por dos guiones bajos.

Los dos informes semestrales son un solo tablero cada uno, con una pestaña de ingresos y otra de resueltos. Cada pestaña tiene su carpeta.

## Qué es una fila

Una fila es una marca del gráfico, o sea una barra, un punto o una celda. Por ejemplo, la cantidad de casos resueltos de una materia. No es un expediente.

- Las columnas que terminan en `-alias` traen lo que muestra el gráfico y las que terminan en `-value` traen el valor de la base. Casi siempre coinciden.
- `REC(...)` es un recuento, `RECDIST(...)` un recuento de valores distintos, `SUMA(...)` una suma, `AÑO(...)`, `MES(...)` y `SEMANA(...)` la parte de una fecha y `AGR(...)` un cálculo que hizo la Oficina. Si un gráfico usa dos veces el mismo campo, la segunda columna lleva además el nombre interno de Tableau. Las que dicen `pcto` son porcentajes del total, en tanto por uno.
- Las filas con `Todo` o `%all%` son **totales**. Hay que sacarlas antes de sumar.
- `%null%` es un valor vacío de la base y `%many-values%` quiere decir que hay más de uno.
- La columna `panel` está solo en los gráficos hechos de dos paneles superpuestos. Muchas veces el segundo repite los casos del primero para dibujar un rótulo, así que no hay que sumar los dos.
- Una celda vacía es algo que ese panel no trae.

Los nombres de las columnas, los errores de tipeo y los formatos quedan como los carga la Oficina. Cambian de un informe a otro, y lo mismo pasa con los nombres de las secretarías y las materias.

## Qué falta

En cinco pantallas Tableau manda solo el dibujo y no los números. Son diez gráficos, que figuran en los índices con estado `imagen` y no tienen CSV.

- Duraciones totales y duración por secretarías, en los casos resueltos de 2025 y de 2024. El informe en PDF trae los promedios y las medianas.
- El mapa de los ingresos de 2025 según el organismo de origen. La tabla por jurisdicción de la pantalla siguiente sí tiene CSV.

Las pantallas con estado `sin_graficos` son portadas y definiciones.

## Controles

- Los totales de los anuarios de 2024 y 2025, del primer semestre de 2025 y del IWECS coinciden con los que se leyeron en los PDF. El primer semestre de 2026 no tiene PDF.
- Las 57 tablas de casos resueltos de 2025 que se habían bajado en mayo de 2026 (H083) se compararon fila por fila con estas y ninguna cifra cambió, aunque la Oficina volvió a publicar el tablero el 22/12/2026. En cuatro hay datos de más, en tres porque ahora sale el segundo panel y en una porque trae una columna de porcentaje.

## Actualizar

```
pip install requests
python scripts/auxiliares/descargar_oficina_estadisticas.py
```

Pide solo los tableros que la Oficina volvió a publicar. Las respuestas originales quedan en `scripts/diagnostico/oficina_estadisticas/`, fuera del repositorio, con una carpeta por publicación.
