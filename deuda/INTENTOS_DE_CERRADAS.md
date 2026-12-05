# Intentos descartados de deudas cerradas

Una deuda cerrada no tiene archivo en esta carpeta, así que sus intentos descartados se anotan acá, con el código en la primera columna. `generar_tablero_deuda.py` los suma al índice general (`deuda/INTENTOS_DESCARTADOS.md`) y controla que cada código sea un título de `DEUDA_CERRADA.md`. Este archivo se edita a mano.

## Intentos descartados

| Código | Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|---|
| B080 | H067 | Regex `RE_280_ABREVIADO` para las formas CPCCN y C.P.C.C.N. del art. 280 | Recuperaba un solo caso; se revirtió porque un caso no justifica una regex más | Entrada B080 en DEUDA_CERRADA.md; CHANGELOG, línea de B080 |
| B086 | H072 | Tomar "Hágase saber" como fórmula dispositiva | La revisión manual mostró que es una providencia de mero trámite; el dispositivo real está dentro del considerando | BITACORA H072; entrada B086 en DEUDA_CERRADA.md |
