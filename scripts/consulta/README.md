# Consulta del corpus para terceros

Cinco tablas (H244-34): por juez, las posiciones (disidencia total y parcial, según su voto) y los fallos en que era titular y no firmó, con su intervalo de confianza del 95 %; por año, la unanimidad, cuántos jueces firman y la regla de mayoría (M67), para los fallos de los tomos 329 a 349 (2006–2026). Lee `csjn_casos.csv` y `_manifest.json` de la rama main en GitHub y muestra arriba el commit y la versión del parser que está leyendo.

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
