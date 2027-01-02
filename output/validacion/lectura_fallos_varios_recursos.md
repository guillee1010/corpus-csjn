# Lectura de fallos con varios recursos

Tabla: `lectura_fallos_varios_recursos.csv`. Tiene 382 fallos, los 366 con `multi_recurso = si` y 16 sin la marca, con su clasificación en la columna `lectura` y la parte dispositiva al lado.

## Límites

- La leyó un modelo de lenguaje y no una persona.
- Se leyó solo la parte dispositiva.
- Los 16 fallos sin la marca son un piso. Puede haber más.

## Qué da la lectura

| `lectura` | Con marca | Sin marca |
|---|---|---|
| `un_recurso_o_ninguno_en_el_dispositivo` | 126 | 0 |
| `igual` (varios recursos, mismo resultado) | 176 | 0 |
| `varios_admitidos_revoca_y_confirma_en_parte` (sin decir a quién le toca) | 10 | 0 |
| `distinto_uno_prospera_otro_rechazado` | 37 | 13 |
| `distinto_uno_prospera_otro_desierto_o_desistido` | 10 | 1 |
| `distinto_uno_decidido_otro_inoficioso` | 7 | 2 |

Con resultados distintos según el recurso quedan al menos 70 de los 5.737 fallos (las tres filas `distinto_`, con marca y sin marca).

Las demás columnas son copia del dataset del parser v57.4. En `por_ello_text` algunas filas difieren de `csjn_casos_textos.csv` solo en espacios y guiones de corte de renglón.

La citan M91 (`deuda/M91.md`) y D53 (`deuda/DECISIONES.md`). El CODEBOOK no cita sus cifras.
