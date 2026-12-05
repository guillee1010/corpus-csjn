# Deuda técnica abierta: convención

Esta carpeta tiene un archivo por cada deuda abierta del proyecto (bugs con código B, mejoras y cuestiones de método con código M, y los códigos viejos A, VIS y HM). El archivo se llama como el código, por ejemplo `deuda/B171.md`. Rige desde la sesión H233.

## Regla principal

El estado de una deuda está en un solo lugar, el encabezado de su archivo. El tablero (`DEUDA_TECNICA.md`) y el índice de intentos descartados (`deuda/INTENTOS_DESCARTADOS.md`) los escribe `scripts/auxiliares/generar_tablero_deuda.py` leyendo los archivos de esta carpeta. No se editan a mano.

Una sesión lee el tablero y el archivo de la deuda que va a tocar. No hace falta leer nada más de la deuda.

## El encabezado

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

## Las secciones del archivo

Después del encabezado cada archivo tiene, en este orden:

1. Una nota del triage de H233, en los archivos migrados ese día. Dice con qué evidencia quedó el estado y qué se controló sobre el código o los datos.
2. `## Intentos descartados`. Una tabla con una fila por cada cosa que se probó y se descartó, se revirtió o terminó en rollback. Las columnas son la sesión, qué se probó, por qué se descartó y dónde está el relato completo. El relato se cita por documento y sesión (BITACORA H220-03, por ejemplo), nunca por número de línea. Si no hay ninguno, la sección dice "Ninguno registrado.".
3. `## Entrada`. El texto de la deuda. En los archivos migrados en H233 es la entrada que estaba en `DEUDA_TECNICA.md`, sin cambiar una letra, con su título viejo incluido. Si ese título o algún campo del texto dice otra cosa que el encabezado sobre el estado, vale el encabezado.
4. `## Entradas fundidas en H233` y `## Del tablero anterior`, solo en los archivos que recibieron texto de otra entrada o de una fila sin código del tablero viejo.

Los intentos descartados de una deuda que ya está cerrada no tienen archivo. Van a `deuda/INTENTOS_DE_CERRADAS.md`, con la misma tabla y una columna de código.

## Cómo se trabaja

- Deuda nueva. Se toma el código libre siguiente de su serie, se crea `deuda/CODIGO.md` con el encabezado completo y las secciones `## Intentos descartados` y `## Entrada`, y se corre el generador.
- Cambio de estado, de magnitud o de cualquier dato. Se edita el encabezado, se anota en `## Entrada` lo que haga falta con la sesión como procedencia, y se corre el generador.
- Cierre o descarte. `python scripts/auxiliares/generar_tablero_deuda.py cerrar CODIGO --sesion HNNN --motivo "..."` (con `--descarte` si se descarta). Muda el archivo a `DEUDA_CERRADA.md`, agrega su línea al índice, borra el archivo y corre un candado que demuestra que no se perdió nada.
- Fusión. Cuando una deuda resulta ser parte de otra, `python scripts/auxiliares/generar_tablero_deuda.py fundir ORIGEN DESTINO --sesion HNNN --motivo "..."`. Pasa el texto de la primera al final del archivo de la segunda, la suma a sus `alias` y borra el archivo, con un candado. El tablero lista al final los códigos y nombres que están dentro de otra deuda.
- Antes de commitear. `python scripts/auxiliares/generar_tablero_deuda.py --check` tiene que dar [CLEAN]. Falla si un encabezado no cumple esta convención o si el tablero commiteado no coincide con el que sale de los archivos.

## Códigos que cambiaron en H233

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

## Dónde está la historia

- `DEUDA_CERRADA.md` tiene las entradas cerradas, con su índice al comienzo, los resúmenes de sesión que llevaba el encabezado de la DEUDA y, al final, las secciones que `DEUDA_TECNICA.md` tenía escritas a mano hasta H232 (estado del corpus, tablero viejo, mapeo de IDs históricos y resumen ejecutivo).
- `_meta/deuda/triage_h233.csv` tiene la tabla con que se decidió el destino y el estado de cada entrada en H233, con la evidencia de cada fila.
- `scripts/auxiliares/migrar_deuda_a_archivos.py verificar --origen-git 95667fa --nuevo-git 49f7b38` vuelve a probar que la migración no perdió un byte.
