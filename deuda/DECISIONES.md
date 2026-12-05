<!-- H233:agregado:inicio -->
# Decisiones pendientes del operador

Este archivo se edita a mano. Hasta H232 era una sección de `DEUDA_TECNICA.md` y pasó acá en H233, sin cambios. El campo `decision_pendiente` del encabezado de cada deuda cita el número de la decisión (D11, por ejemplo), y `generar_tablero_deuda.py` controla que ese número exista en esta lista. Cuando una decisión se toma, se anota acá con la sesión y se vacía el campo en la deuda.
<!-- H233:agregado:fin -->

## Decisiones pendientes del operador

Las decisiones D1 a D21 de la auditoría H230 (informe `Auditoria H230 corpus-csjn.docx`, Parte III) son del operador y ninguna está tomada. Ordenadas de las que condicionan la republicación a las de la tesis y las de mantenimiento.

- D1. Cómo se sella el dataset (M70). a, hash sobre contenido normalizado a fin de línea Unix (cambia el schema del manifiesto). b, las tres etapas iniciales escriben con fin de línea Unix y se sella desde un clon limpio. c, dejarlo y documentar en el README de Dataverse que los tres CSV de localización tampoco verifican.
- D2. Qué hace el orquestador cuando la verificación falla en un clon. a, dejarlo (re-sella y termina bien). b, un modo de reproducción que nunca sella y sale con error si algo difiere. c, sellar automáticamente solo si la corrida cambió algún canónico respecto del inicio, y frenar en los demás casos.
- D3. Qué dice el manifiesto sobre el código (commit siempre el anterior y `dirty` siempre verdadero). a, aceptarlo y explicarlo en el CODEBOOK. b, sumar el hash de cada script de la cadena. c, sumar la lista de archivos sucios al sellar.
- D4. La nota de versión del README. a, restituirla hasta que se republique. b, no restituirla y republicar primero.
- D5. Cómo se reporta el κ de posiciones (M69). a, cuatro renglones (cobertura por período, acuerdo de panel 99,6%, κ sobre los jueces presentes 0,989 y κ estricto 0,984). b, el número actual más la frase corregida sobre los conjuntos distintos. En los dos casos, decir que los 63 fallos con conjueces quedan afuera.
- D6. Dos reglas del cruce de posiciones contra sjconsulta (M72). Páginas con más de una sentencia de SJ, a dejarlas afuera (salen 16 fallos), b elegir la sentencia por fecha y carátula, c dejarlo y corregir CODEBOOK §9.1. Apellidos con guion, a quitar el guion al normalizar, b dejarlo y anotarlo como límite.
- D7. Instrucciones de reproducción (M73, B199). a, escribir los comandos exactos de las siete etapas y fijar el orden catálogo, mapa, cruce en los tres documentos. b, sumar al paquete de Dataverse lo que el orquestador necesita (`check_regresion.py` y el golden) y dejar un solo comando. En ambos casos, decir la versión de Python y que hace falta pandas.
- D8. `extraer_caso.py` (M74). a, sacarlo del `.gitignore` y versionarlo. b, quitar las referencias de los documentos que se publican.
- D9. Tomos 335 y 336 en la documentación. a, unificar el texto y dejar el mecanismo como está. b, además pasar la exclusión a un archivo de datos (M51) y decidir si `catalogo.csv` se publica con las 255 filas del 335. H231, decisión del operador sobre el mecanismo: el corpus-drift pasa de abort a alerta (`correr_pipeline.py` v1.2), sin lista de exclusiones en un archivo de datos, porque dejar escrita la falta le pareció incorrecto. Siguen abiertos el texto de la documentación y `catalogo.csv`.
- D10. El script público que guarda datos de funcionarios en el cache local (`cruce_sjconsulta.py`). a, dejarlo. b, separar esa captura en un script que no se publique.
- D11. Remisiones al dictamen (B171). a, construir la capa dictamen como deriver con el n300 como gold de partida. b, codificar a mano un universo acotado. c, usar solo el n300 como estimación.
- D12. `fragmenta_ratio` en los votos sin clasificar (B137). a, dejarlo vacío cuando el tipo es indeterminado (cambia el dato, pide un ciclo). b, no tocar el dato y advertirlo en el CODEBOOK junto con la definición de los tipos A a E.
- D13. B179, posiciones dichas dentro del voto común. a, recodificarlas como voto propio o disidencia con el criterio de SJ. b, una columna aparte que no toque `posiciones`. c, documentarlo como límite y usar la adjudicación de los 38 fallos.
- D14. B198, encabezado "parcial" contra firma y erratas del tomo. a, que el encabezado pise a la firma. b, mantener la regla y sumar una tabla de correcciones manuales para las erratas probadas. c, dejarlo.
- D15. M67, definiciones abiertas (b) y (c). (b) tribunal como jueces que firman o jueces en funciones. (c) si B179 entra en la clasificación. Además, regenerar y commitear `m67_mayoria_absoluta.csv` sobre la v45.0.
- D16. Texto completo de los votos (`texto_voto` publica el 42% de las palabras). a, publicar el texto entero en la misma columna. b, un archivo aparte, una fila por voto distinto. c, dejarlo si la tesis no analiza contenido.
- D17. Materia. a, publicar el κ contra el n300 con la cautela de que el gold pudo usarse para ajustar. b, revisar antes la corrección de contencioso administrativo a tributario. c, codificar una muestra nueva solo para materia.
- D18. Las palabras de la firma en los conteos (M50). a, excluir la zona firma de `word_count` y `wc_mayoria` (cambia todos los conteos). b, publicar una columna con las palabras de la firma. c, dejarlo y documentarlo.
- D19. Golden para los derivers (M36). a, extender el golden a los cinco CSV. b, un candado más liviano, sha256 de los cinco contra el último sello.
- D20. Tests unitarios (M75). a, arreglar las rutas y los nueve tests viejos. b, borrarlos y apoyarse en el golden y los candados.
- D21. Arquitectura de la BITACORA y la DEUDA (M77). Cinco opciones en el Frente 6 del informe. Lo mínimo es que el estado de cada bug esté en un solo lugar y que el tablero sea completo. H232 y H233, decisión del operador para la DEUDA: lo cerrado se archiva en `DEUDA_CERRADA.md` (H232) y lo abierto pasa a un archivo por deuda en `deuda/`, con el tablero generado (H233); M77 quedó cerrada. Sigue abierta la parte de la BITACORA.
- D22 (H231, M78). Base de las cifras del README y campos con valor en los sumarios. Para las 18 cifras del README medidas sobre entradas: a, pasarlas a la base de fallos; b, dejarlas y nombrar la base en el texto. Para las 25 variables analíticas que traen valor en los 162 sumarios: a, dejarlas vacías en los sumarios (ciclo de parser y derivers con regolden); b, mantener los valores y documentar la convención en el CODEBOOK §11.13. Además, corregir en el CODEBOOK el tipo de `dictamen_presente`, el κ de `reenvia` de §8 y la descripción de `admisibilidad = no_aplica`.


