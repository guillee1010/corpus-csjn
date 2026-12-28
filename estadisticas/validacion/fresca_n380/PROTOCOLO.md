# Validación ciega de M20 y M19 con una muestra fresca

Registrado el 27/12/2026 21:37 (hora de Buenos Aires), antes de codificar y antes de abrir cualquier salida del programa sobre estos fallos.

## Objetivo
M20 es la validación de disposición, reenvío y parte ganadora. M19 es el estudio del error de medición del dataset. Los dos se midieron hasta ahora sobre la codificación de 300 fallos (el frame M20), que también se usó para ajustar el programa. Esta muestra es nueva y no se usa para ajustar nada.

## Muestra
- Marco: los 5.737 fallos (tipo_entrada = fallo) de output/parser/csjn_casos.csv en main e82c821 (parser 55.1), menos la unión del frame M20 (300) y del Marco A de muestra_clave_v18.15 (308 casos, 303 de ellos hoy son fallos). Quedan 5.434.
- Muestreo simple al azar, n = 380, semilla 20261228, random.Random(semilla).sample sobre los ids ordenados, Python 3.13. Script sortear.py. Lista en muestra_n380_semilla20261228.csv (sha256 43c887c7f8c5523c7d267b319abe0cd212f94ae5848513ed892818ffdb27fa7a). Huella del marco sha256 bf62243e8f3c9758bf476824fb47763b87752ff5db4a7040ed4d7b09ee917cd1.
- Por qué 380: el 53,7% de los fallos son revisiones de fondo según el agregado del programa, así que se esperan unos 200 de fondo, suficientes para un κ de disposición con un margen de más o menos 0,07.
- No se excluyen los 1.724 fallos que aparecen en otras lecturas del repo. Se marcan y el error se informa con ellos y sin ellos.

## Texto que se lee
Por cada fallo, el .md crudo del tomo entre linea_inicio y linea_fin_real (0-based, inclusive), con 8 líneas antes y 25 después de contexto (paquetes.py). Es el único uso de una salida del programa, la localización. Huella de los 380 paquetes concatenados sha256 134d7a01624050248520aa0ec1aeb81767604dbf9000a4e5bb733e4e3d37eec7.

## Codificación
- Codificador: un modelo de lenguaje, como segundo codificador automatizado. Modelo y versión: los agrega Guillermo.
- Ciego: no se abren csjn_casos_recursos.csv, las columnas de clasificación de csjn_casos.csv (outcome, is_merit_decision, queja_resultado, etc.) ni los resultados por caso de M20. Antes de empezar se vieron los κ agregados de M20 en DEUDA_TECNICA.md, ningún valor por fallo.
- Consigna fija para todos los lotes (CONSIGNA.md), con las definiciones de scripts/validacion/CODEBOOK_M20.md y de CODEBOOK.md 20.3. Se codifica en 10 lotes de 38 en paralelo, cada uno con la misma consigna y sin acceso a nada más que sus paquetes.
- Variables: es_originaria, es_revision_fondo, disposicion, verbo literal, reenvia (solo en revisiones de fondo, como en M20), recurrente, multi_recurso, parte_ganadora (leída en forma independiente del verbo), confianza y notas.

## Comparación (recién después de cerrar los 380)
- κ de Cohen y acuerdo por variable, IC por bootstrap (5.000 réplicas, semilla 42), contra output/parser/csjn_casos_recursos.csv de e82c821.
- es_revision_fondo con la definición vigente del dataset (originaria que decide la demanda = si) y, aparte, con la del gold M20 (toda originaria = no).
- parte_ganadora colapsada a binario como en el dataset (parcial y reenvio_sin_resultado cuentan como gana).
- Cada desacuerdo se relee y se clasifica como error del programa, error del codificador o diferencia de criterio. La relectura no cambia el código ciego, que queda guardado tal cual.

## Riesgos que se declaran
- El programa se escribió con ayuda de un modelo de lenguaje parecido, así que sus errores y los del codificador pueden coincidir y el acuerdo puede salir inflado.
- No hay lectura humana en esta muestra. Una submuestra leída a mano queda como paso opcional.
- Valores raros (nulidad, modifica) no se pueden validar con este n.
