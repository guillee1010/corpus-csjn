# Hx — DEUDA, paso 2, unidad U4. Intentos descartados históricos

Sesión documental del proyecto corpus-csjn. El número H es el siguiente al último de la BITÁCORA. Abrí con `apertura-sesion-corpus` y cerrá con `cierre-sesion-corpus`.

## Prerrequisito (bloqueante)

H233 tiene que estar en `main` (carpeta `deuda/` y `scripts/auxiliares/generar_tablero_deuda.py`). Antes de empezar, `python scripts/auxiliares/generar_tablero_deuda.py --check` tiene que dar [CLEAN]. Si no, pará.

## Contexto

H233 dejó cada deuda abierta en `deuda/CODIGO.md`, con una sección fija "Intentos descartados", y un índice generado, `deuda/INTENTOS_DESCARTADOS.md`. Ese índice tiene hoy 3 intentos, cargados como muestra (B078, B080 y B086). Falta la pasada histórica, que es esta unidad.

H230 contó 125 líneas de la DEUDA, 253 de la BITÁCORA y 26 del CHANGELOG que hablan de algo descartado, revertido o con rollback, y solo 69, 54 y 7 de esas líneas llevan un código al lado.

Cinco cosas que H233 verificó y que cambian cómo se hace la pasada.

- La DEUDA ya no es un archivo. Sus líneas están repartidas entre la sección "Entrada" de los archivos de `deuda/` y `DEUDA_CERRADA.md`. La búsqueda va sobre esos dos lugares, más la BITÁCORA y el CHANGELOG.
- La BITÁCORA tiene un tramo repetido. El bloque que empieza en la línea 8157 repite al del comienzo (4.137 líneas seguidas idénticas, 57 sesiones con el título dos veces). Cada relato se cuenta y se cita una sola vez. Es probable que el 253 de H230 esté inflado por eso.
- La BITÁCORA no tiene bloque para varias sesiones, entre ellas H175 a H198. Para esas, el relato está en los resúmenes de sesión de `DEUDA_CERRADA.md`.
- B077, B078 y B079 nombraban dos bugs cada uno. La tabla para resolver una cita vieja está en `deuda/README.md`.
- Algunas deudas se fundieron en otra (B006 en B028 y B017 en B126, por ejemplo). El tablero las lista al final, en "Códigos y nombres que ahora están dentro de otra deuda". Si una línea cita un código fundido, el intento va al archivo de la deuda de destino.

## Reglas

- Es una sesión documental. No se toca `scripts/pipeline/` ni `output/parser/`. No hay entrada de CHANGELOG.
- Los cambios van directo a `main`, sin rama.
- La BITÁCORA y el CHANGELOG solo reciben texto nuevo. Antes de commitear corré `python scripts/tests/check_append_only_docs.py`, `python scripts/tests/check_allowlist_paths.py` y `python scripts/auxiliares/generar_tablero_deuda.py --check`.
- No copies el relato. Cada intento es una fila con la sesión, qué se probó, por qué se descartó y dónde está contado (documento y sesión, nunca número de línea).
- Un intento es una fila, aunque lo nombren varias líneas en varios documentos.
- Los intentos de una deuda abierta van en la sección "Intentos descartados" de su archivo. Los de una deuda cerrada van en `deuda/INTENTOS_DE_CERRADAS.md`. La convención está en `deuda/README.md`.
- No cambies el estado de ninguna deuda en esta sesión. Si la pasada muestra que una deuda está mal clasificada, lo anotás y me lo decís.

## U4.1 — Búsqueda reproducible (corte)

Un script de solo lectura que liste las líneas que hablan de algo descartado, revertido o con rollback (H230 buscó descartado, revertido, rollback, muerto, fallido, no rinde y parecidos), sin contar dos veces el tramo repetido de la BITÁCORA. Para cada línea, el documento, la sesión, el código que tiene al lado (en la misma línea, o el de la entrada o el bloque que la contiene) y un recorte del texto. Salida en CSV. Preguntame dónde va el script antes de crearlo.

Mostrame los conteos contra los de H230 y frená.

## U4.2 — Las que tienen código (corte bloqueante)

Para cada intento, la fila propuesta y su destino (el archivo de la deuda o `deuda/INTENTOS_DE_CERRADAS.md`). Tabla completa en un archivo y corte bloqueante.

## U4.3 — Las que no tienen código

Me las listás con la sesión y el contexto, para que yo las asigne. Si alguna no es de ninguna deuda, me lo decís y decidimos dónde va.

## U4.4 — Carga

Con un script que lea la tabla aprobada y escriba las filas en su lugar. Después el generador, y `--check` en [CLEAN].

## Entregables

El script de búsqueda, la tabla de intentos, la lista de los que no tienen código y el índice generado.

## Forma de trabajo

- Castellano rioplatense y lenguaje llano. Cada código del proyecto (B193, M68 y parecidos) va con una explicación mínima de qué es.
- Lo que requiere una decisión mía no lo tomás. Me das las opciones y frenás.
- Separá lo verificado de lo reconstruido. Ningún "validado" ni "limpio" sin el dato corrido a la vista.
- Si al trabajar ves algo nuevo, lo anotás en el informe y no lo abrís.
- Lo que tengo que hacer yo va paso a paso, en comandos de PowerShell que empiecen con `cd C:\Users\guill\Proyectos\corpus-csjn`, aclarando qué ya está hecho.
- No leas la BITÁCORA entera. Buscá por patrón y leé el bloque.
