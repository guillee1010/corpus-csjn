# Cuánto se lee mal en los `.md` de las acordadas (H298)

Mide los caracteres y las palabras mal leídos en los 2.749 `.md` de acordadas que pasaron por OCR. `confianza_ocr` es lo que declara Tesseract, que no es lo mismo. No cambia ningún CSV del corpus, el sello ni `corpus/`.

## Muestra

- 30 páginas de 30 acordadas distintas, sorteadas por década con la semilla 20261230 (4, 5, 5, 5, 4, 4 y 3, de los sesenta a los veinte). `sortear_paginas.py` las vuelve a sacar y `muestra.csv` trae también tres reservas por década, que no se usaron.
- Quedan afuera las 30 acordadas de H295-03, las que traían el texto en el PDF y la 155224, cuyo `.md` se había visto al abrir la sesión.

## Referencia

- `referencia/`, un archivo por página. **La transcripción la hizo un modelo, Claude, y no una persona.** La hizo mirando la imagen y sin ver el `.md`. El control del operador fue una lectura general de cinco páginas sorteadas con la misma semilla (87655, 155085, 154337, 161195 y 153723), no letra por letra.
- Conserva la grafía, los renglones y los errores de tipeo del original. Las marcas están explicadas en `medir_ocr_acordadas.py`.
- Después de ver el OCR no se cambió ninguna palabra. Se agregó la marca `L|` a los renglones con el membrete en cursiva, para contarlos aparte. Con el membrete adentro, los caracteres mal leídos del texto a máquina son 2,98 % en vez de 2,43 %.

## Medida

`medir_kraken.py` (H280) lee imágenes renglón por renglón con Kraken y acá hay que comparar textos ya leídos. `medir_ocr_acordadas.py` 0.1 toma sus dos criterios, estricto y flexible, y separa el texto a máquina, lo escrito a mano, los cuadros, el membrete y los sellos de firma.

Un renglón bien leído y puesto en otro lugar de la página cuenta como error en esas medidas. Por eso `sin_orden.csv` cuenta, sin mirar el orden, las palabras de cuatro letras o más, los números y los ordinales que no aparecen.

## Resultados

Cada década pesa según sus páginas (`paginas_por_decada.csv`). Entre paréntesis, el intervalo del 95 % volviendo a sortear páginas dentro de cada década.

| Texto a máquina | |
|---|---|
| Caracteres mal, estricto | 2,4 % (1,3–3,7) |
| Palabras mal, estricto | 6,7 % (4,6–9,0) |
| Palabras mal, flexible | 4,2 % (2,1–6,7) |
| Palabras de cuatro letras o más que no aparecen | 3,0 % (1,6–4,8) |

Las cifras que siguen son de la muestra, sin pesar por década.

| Otros | Palabras mal, estricto |
|---|---|
| Cuadros (una sola página) | 11,4 % |
| Membrete en cursiva | 55,9 % |
| Sellos de firma | 88,0 % |

- A mano, 2 de 40 números, días y notas salieron bien.
- De 230 números a máquina no aparecen 21 (9,1 %).
- Los 40 ordinales de la muestra están mal. En los 2.749 `.md` con OCR no hay ningún signo º, ° ni ª.
- La confianza del OCR de cada acordada y el error medido en su página van para lados opuestos, pero poco (Spearman −0,36).

El detalle por década, por página y por palabra está en `resultados/`.

## Límites

- Son entre 3 y 5 páginas por década, así que las cifras de cada una son orientativas.
- La muestra no tomó ninguna hoja a la que el OCR le hubiera salteado casi todo el texto, y las hay. De los 19 `.md` con OCR y menos de 60 palabras se miraron 9 contra el PDF y a las 9 les falta la mayor parte. Las pérdidas parciales no están contadas.

## Control de fechas y resúmenes

`controlar_fechas.py` 0.1 compara el mes, el año y el resumen del sitio con los del texto, en las 3.099 que tienen `.md`. Imprime listas para leer. Los casos encontrados están en `_meta/acordadas/observaciones.csv`.

## Uso

Con `rapidfuzz` instalado.

```
cd estadisticas/validacion/ocr_acordadas
python medir_ocr_acordadas.py referencia ../../../output/externos/acordadas/md muestra.csv paginas_por_decada.csv resultados
python controlar_fechas.py ../../..
```
