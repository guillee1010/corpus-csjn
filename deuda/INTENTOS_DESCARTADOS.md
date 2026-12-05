# Intentos descartados

<!-- GENERADO por scripts/auxiliares/generar_tablero_deuda.py. No editar a mano: el próximo generado lo pisa. -->

Una línea por cada cosa que se probó y se descartó, se revirtió o terminó en rollback. Antes de proponer un arreglo, buscar acá la idea. La columna Relato dice dónde está contado completo. Este archivo se genera. Los intentos de una deuda abierta se anotan en la sección "Intentos descartados" de su archivo, y los de una deuda cerrada en `deuda/INTENTOS_DE_CERRADAS.md`.

Intentos registrados: 3.

| Código | Deuda | Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|---|---|
| [B078](B078.md) | abierta | H058 | Zonas `acordada`, `indice` y `discurso` en la Pasada 1 de `zonificar_bloque`, como red de seguridad para contenido editorial dentro de un bloque | Regresión. La marca `_en_editorial`, que no se desactiva, se prendía con un ACORDADAS suelto en sumarios temáticos y suprimía la firma; `sin_firma` subió de 34 a 74 | Entrada de este archivo; CHANGELOG, bloque "B077 cerrado: secciones editoriales detectadas y extraídas" |
| B080 | cerrada | H067 | Regex `RE_280_ABREVIADO` para las formas CPCCN y C.P.C.C.N. del art. 280 | Recuperaba un solo caso; se revirtió porque un caso no justifica una regex más | Entrada B080 en DEUDA_CERRADA.md; CHANGELOG, línea de B080 |
| B086 | cerrada | H072 | Tomar "Hágase saber" como fórmula dispositiva | La revisión manual mostró que es una providencia de mero trámite; el dispositivo real está dentro del considerando | BITACORA H072; entrada B086 en DEUDA_CERRADA.md |
