# Consulta del corpus para terceros

En línea, en beta: <https://corpus-csjn.streamlit.app/>

Tiene seis pestañas. Votos y Filtrar y descargar muestran los mismos fallos. Las demás son conjuntos distintos y no se suman. Cada una tiene su dirección, por ejemplo <https://corpus-csjn.streamlit.app/?ver=Acordadas>, y se carga recién cuando se la abre.

| Pestaña | Qué hay | Cómo se busca |
|---|---|---|
| Votos | Los fallos de los tomos 329 a 349 (2006–2026), con el análisis de cómo vota cada juez | Con los filtros de la barra lateral |
| Filtrar y descargar | Las bases por caso (una fila por fallo) y por juez (una fila por voto) | Con los criterios de la barra lateral |
| Históricos | Los sumarios y fallos de 1863 a 2005 que carga la Secretaría de Jurisprudencia. Una fila no es un fallo. En otras dos pestañas, los votos que carga la Secretaría | Por año, tomo, página y palabras de la carátula o de las voces |
| Acordadas | Las acordadas de 1863 a 2026, con el PDF y el texto cuando se pudo leer. En otra pestaña, cuántas hay por año y por tema | Por año, número y palabras del resumen |
| Resoluciones | Las resoluciones administrativas de 1996 a 2026, con el PDF. En otra pestaña, cuántas hay por año y por tema | Por año, número, tema, subtema y palabras del resumen |
| Estadísticas | Los informes oficiales de la Oficina de Estadísticas de la Corte, de 2014 a 2026, con cinco gráficos y todas las tablas | Por informe y palabras del gráfico |

En Históricos, Acordadas y Resoluciones la búsqueda no distingue mayúsculas ni tildes y encuentra las filas que tienen todas las palabras. Se ven hasta 1.000 filas, lo más reciente primero, y la descarga trae el recorte entero con las columnas que se ven. Las columnas que no se ven están en los CSV de `output/externos/`.

En los históricos, 46.028 enlaces del CSV llevan a una página que solo tiene escrita la dirección del PDF del tomo. La app arma esa dirección. El CSV queda como lo entrega el sitio.

## Filtrar y descargar

Se elige la base, por caso o por juez, y los criterios. En la base por juez los del juez van primero. Dentro de un criterio los valores se suman y entre criterios se cruzan. Un criterio sin elegir no filtra. Los criterios elegidos son de cada base y no pasan de una a otra. La pantalla dice cuántas filas quedan (en la base por juez, cuántas filas de voto y en cuántos fallos), las grafica por año, muestra hasta 1.000 y deja bajar el recorte.

- **Los criterios** están en `criterios.csv`, con tres columnas (`columna`, `nombre`, `base`). `caso` vale en las dos bases y `juez` solo en la base por juez. Para sumar uno se agrega una fila. `anio` e `integracion` no son columnas de la base y los calcula `filtrar.py`.
- **Los valores** van como están en el CSV, con un nombre en castellano al lado, en los filtros y en la tabla. El nombre va primero. Al lado de cada uno está además la cantidad de filas de la base entera. Los nombres están en `_meta/consulta/nombres.csv` (`columna`, `como_viene`, `nombre`). Un valor sin fila se muestra como viene y el test falla. `juez`, `anio` e `integracion` no llevan filas, porque sus valores ya se leen solos.
- **La descarga** trae todas las columnas de la base. Con la base entera la pantalla pone un enlace al archivo en GitHub. Con un recorte, el CSV se arma recién al apretar el botón, leyendo el archivo fila por fila y de a una descarga por vez.
- **Los fallos con deuda abierta** del parser no se excluyen, y la pantalla dice cuántos hay en el recorte. Votos los excluye por defecto.

## Estadísticas

Los informes de la Oficina de Estadísticas de la Corte. Cuentan todo lo que la Corte resuelve y no los fallos publicados.

- **Cinco gráficos:** ingresados y resueltos por año (2014 a 2025), por secretaría, por vía de acceso, recursos por materia y recursos admisibles e inadmisibles. Los cuatro últimos comparan 2024 con 2025 o el primer semestre de 2025 con el de 2026.
- **Todas las tablas:** el índice de los 230 gráficos de los nueve informes, para abrir y descargar los 220 que traen datos, como los carga la Oficina.

De qué archivo, columna y fila sale cada gráfico está en `_meta/oficina_estadisticas/graficos.csv`, con el total oficial con el que tiene que cerrar, que el test comprueba. Los nombres claros de secretarías, vías y materias están en `nombres.csv`, en la misma carpeta. Para sumar un año se agregan sus filas en esas dos tablas y el período en `vista_estadisticas.py`.

## Los votos en Históricos

La Secretaría de Jurisprudencia carga en sjconsulta cómo votó cada juez. Con eso hay dos pestañas, y un deslizador para elegir el período, de 1990 a 2026. Históricos abre en la primera.

- **Por juez y año:** el mismo gráfico que tiene Votos. Donde faltan años la línea se corta.
- **Unanimidad y disidencias:** qué parte de los fallos de cada año es unánime, tiene voto concurrente, disidencia o las dos cosas.

Salen de `output/externos/csjn_sjconsulta_votos.csv`. Antes de 1990 la Secretaría cargó los votos de muy pocos fallos, que están en el CSV y no en la pantalla. En 1990 y de 2012 a 2016 el listado del sitio trae los de menos de la mitad. La pantalla los marca con un asterisco. Esos años van más apagados en el gráfico de unanimidad y no están en las líneas de cada juez. La serie no se une con la de Votos, porque son fuentes distintas.

## Por año y tema, en Acordadas y en Resoluciones

Un gráfico por año, de todas o de un tema, otro por tema y la tabla de los dos, con el período a elección.

- **Acordadas:** el tema lo pone un programa por las palabras del resumen y se lee de `csjn_acordadas_temas.csv`. La pantalla dice cuánto coincide con una lectura.
- **Resoluciones:** el tema es el que carga el sitio. Los números que faltan van en gris. Los nueve temas más frecuentes tienen su barra y los demás van juntos en una. La tabla los trae todos.

## La pestaña Votos

Herramienta de análisis (H244-35), en pestañas, con filtros por año, integración, materia, vía, queja y decisión de mérito, y descarga de cada recorte:

- **Por juez y año:** disidencia total y parcial, según su voto, firma de la cabeza en fallos divididos y no firma siendo titular, con conteos y porcentajes, por año o por integración, con gráfico.
- **Unanimidad y disidencias:** qué parte de los fallos de cada año es unánime, tiene voto concurrente, disidencia o las dos cosas, con gráfico.
- **Comparar integraciones:** unanimidad, disenso, voto propio, mayoría absoluta, tribunal completo y mérito por composición de la Corte.
- **Regla de mayoría y margen:** jueces en funciones menos votos exigidos (la regla la elige quien consulta) y qué pasa con la unanimidad, el disenso y los votos separados en cada margen; clase del voto que encabeza por año (M67).
- **Acuerdo entre pares:** en qué proporción de los fallos firmados por dos titulares quedan del mismo lado de la decisión (no mide fundamentos).
- **Tamaño de la mayoría:** cuántos firman el voto que encabeza en los fallos no unánimes.
- **Conjueces:** cuándo y con cuántos titulares en funciones firman.
- **Resumen:** las tablas agregadas de la versión anterior.

Lee `csjn_casos.csv`, `csjn_casos_materia.csv`, `csjn_casos_recursos.csv`, `_manifest.json` y `estadisticas/resultados/m67_mayoria_absoluta.csv`, y muestra la versión del parser que está leyendo.

## Los archivos

- `app.py` arma la página y las seis pestañas. Lee la rama main en GitHub y muestra arriba el commit.
- `analisis.py` tiene los cálculos de Votos, sin Streamlit.
- `filtrar.py` recorta las bases y arma el CSV, sin Streamlit. `vista_filtrar.py` dibuja la pestaña `criterios.csv` es la tabla de criterios y `_meta/consulta/nombres.csv`, la de los nombres de los valores.
- `externos.py` lee y busca en las tablas de históricos, acordadas y resoluciones, sin Streamlit.
- `vista_temas.py` dibuja Por año y tema.
- `estadisticas.py` lee los informes oficiales, sin Streamlit, y `vista_estadisticas.py` los dibuja.
- `vista_externos.py` dibuja esas tres pestañas. Recibe la función que abre los archivos, así que sirve también para el explorador.

Streamlit Cloud actualiza los archivos después de cada cambio en main y vuelve a correr `app.py`, pero deja en memoria los otros módulos. `recargar_modulos()` los vuelve a cargar cuando cambió su archivo. Un módulo nuevo de esta carpeta tiene que sumarse a la lista `MODULOS`.

La app necesita Streamlit 1.65 o posterior, la primera versión en que una pestaña puede tener su dirección.

### La memoria

Streamlit publica un límite de 2,7 GB por app y garantiza 690 MB. Cargar una tabla pide varias veces lo que pesa y lo que sobra quedaba retenido en el proceso. Desde la versión 0.16, `soltar_memoria()` lo devuelve al sistema al final de cada pantalla.

| Caso | Versión 0.15 | Versión 0.16 |
|---|---|---|
| Una persona, al terminar de recorrer las seis pestañas | 486 a 591 MB | 429 a 501 MB |
| Una persona, pico | 522 a 626 MB | 511 a 588 MB |
| Dos personas bajando a la vez 24.425 filas de la base por juez, pico | 630 a 703 MB | 544 a 602 MB |

Las cifras se midieron el 2/1/2027 en una copia en Linux y no en el servidor público, donde el efecto no está medido. Son la memoria residente del proceso en seis corridas por caso, en dos tandas, leyendo los archivos de GitHub.

Devolver la memoria depende de `malloc_trim`, una función de Linux con glibc. En Windows y en Mac no existe, y ahí la app sigue sin error y devuelve solo la parte de pyarrow, la librería con que pandas guarda los textos. Se probó DuckDB y se descartó. Las cifras están en la entrada M94 de `DEUDA_CERRADA.md`.

Es otra herramienta que `scripts/explorador`, que sirve para auditar el corte de fallos y firmas.

## Correrla en la computadora

```
pip install -r scripts/consulta/requirements.txt
streamlit run scripts/consulta/app.py
```

Para leer un clon local en vez de GitHub, definir `CORPUS_CSJN_LOCAL` con la raíz del repo.

## Publicarla cerrada y abrirla después

1. En Streamlit Community Cloud, con la cuenta de GitHub del repo, crear la app desde `guillee1010/corpus-csjn`, rama `main`, archivo `scripts/consulta/app.py`.
2. En la configuración de la app, dejarla privada e invitar por correo a quienes la prueban.
3. Para abrirla, cambiar el acceso a público. No hace falta tocar el código ni volver a desplegar.

El repo es público, así que cerrar la app no oculta los CSV.

## Errores y sugerencias

La app es una beta. Arriba muestra dos links a un issue nuevo del repo: reportar un error (plantilla `.github/ISSUE_TEMPLATE/error_consulta.md`, que pide el fallo, la pestaña, los filtros, la cifra que parece mal y la versión) y dejar una sugerencia (plantilla `sugerencia_consulta.md`, que pide qué ver o filtrar y para qué pregunta). Hace falta una cuenta de GitHub.
