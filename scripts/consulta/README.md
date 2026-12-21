# Consulta del corpus para terceros

En línea, en beta: <https://corpus-csjn.streamlit.app/>

Herramienta de análisis (H244-35) de los fallos de los tomos 329 a 349 (2006–2026), en pestañas, con filtros por año, integración, materia, vía, queja y decisión de mérito, y descarga de cada recorte:

- **Por juez y año:** disidencia total y parcial, según su voto, firma de la cabeza en fallos divididos y no firma siendo titular, con conteos y porcentajes, por año o por integración, con gráfico.
- **Comparar integraciones:** unanimidad, disenso, voto propio, mayoría absoluta, tribunal completo y mérito por composición de la Corte.
- **Regla de mayoría y margen:** jueces en funciones menos votos exigidos (la regla la elige quien consulta) y qué pasa con la unanimidad, el disenso y los votos separados en cada margen; clase del voto que encabeza por año (M67).
- **Acuerdo entre pares:** en qué proporción de los fallos firmados por dos titulares quedan del mismo lado de la decisión (no mide fundamentos).
- **Tamaño de la mayoría:** cuántos firman el voto que encabeza en los fallos no unánimes.
- **Conjueces:** cuándo y con cuántos titulares en funciones firman.
- **Resumen:** las tablas agregadas de la versión anterior.

Lee `csjn_casos.csv`, `csjn_casos_materia.csv`, `csjn_casos_recursos.csv`, `_manifest.json` y `estadisticas/resultados/m67_mayoria_absoluta.csv` de la rama main en GitHub y muestra arriba el commit y la versión del parser que está leyendo. Los cálculos están en `analisis.py`, sin Streamlit.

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
