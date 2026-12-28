# Kraken sobre las acordadas manuscritas (H280)

Prueba de lectura de manuscritos con Kraken 7.3 sobre las acordadas manuscritas de la CSJN, las
1.595 que `convertir_acordadas.py` deja sin `.md` (1863–1965, H277). Solo mide: no cambia ningún
CSV, el sello ni `corpus/`.

## Material

- Muestra: las 21 manuscritas de `acordadas_muestra.zip` (H277), 29 páginas. Imágenes de 1 bit,
  de unos 1.100 × 1.750 px para hojas de unos 40 × 61 cm, o sea unos 70 dpi reales.
- Renglones: el modelo de segmentación que trae Kraken (`blla.mlmodel`). Los separa bien; en
  1863 las notas al margen se pegan al renglón de al lado, y esos renglones quedan fuera de la
  referencia.
- Referencia: `referencia/`, 108 renglones (4.684 caracteres) de cinco páginas: 1863, 1877 (dos
  manos), 1907, 1937 y 1958. La clave es el número de renglón de la segmentación. Transcripción
  con la grafía del original (tildes como están, sin desarrollar abreviaturas) y sin revisar por
  una segunda persona.
- Modelos (Zenodo, todos para Kraken):

| Modelo | Registro | Entrenado con | sha256 |
|---|---|---|---|
| `McCATMuS_nfd_nofix_V1.mlmodel` | 10.5281/zenodo.13788177 | manuscritos, impresos y textos a máquina, siglos XVI–XXI, varios idiomas | dfb911ba…0244 |
| `HTR-Araucania_XIX_NKFD.mlmodel` | 10.5281/zenodo.7075075 | manuscritos chilenos en castellano, 1850–1881 (CC BY-NC-SA) | a6ad4c36…679b |
| `HTR-United-Manu_McFrench.mlmodel` | 10.5281/zenodo.6657809 | manuscritos franceses, siglos XVII–XX, con unas 100 páginas de cartas en castellano del XIX | 882f3a1c…5ded |

Los modelos no van en el repositorio.

## Medida

`medir_kraken.py` lee los renglones de la referencia con cada modelo y calcula la proporción de
caracteres errados (CER) y de palabras erradas (WER). Estricto: NFC, espacios simples, sin el
guión de corte al final del renglón. Flexible: además minúsculas, sin tildes y sin puntuación.

    python medir_kraken.py <imagenes> <segmentacion> referencia <salida> modelo1.mlmodel ...

## Resultados

| Modelo | CER | WER | CER flexible | WER flexible |
|---|---|---|---|---|
| Araucanía XIX NKFD | 35,3 % | 76,5 % | 32,9 % | 71,9 % |
| Manu McFrench | 41,2 % | 79,5 % | 38,8 % | 76,4 % |
| McCATMuS | 43,7 % | 85,9 % | 41,4 % | 82,5 % |

Araucanía es el mejor en las cinco páginas. Por página va de 18,8 % (1958) a 59,4 % (1863).
Detalle en `resumen.csv`; la lectura de cada renglón, en `renglones_*.csv`.

## Ajuste chico

Araucanía ajustado con `ketos train` (semilla 42) sobre los 72 renglones de 1877, 1907 y 1958, y
medido en los 28 de 1863 y 1937, que no vio (`a_page_xml.py` arma el PAGE XML). En conjunto, 41,2 %
contra 42,9 % del modelo sin ajustar: 1863 baja de 59,4 % a 23,2 % y 1937 sube de 32,7 % a 52,3 %.
`ketos test` da lo mismo (58,6 % y 57,0 % de caracteres acertados). La exactitud de validación que
muestra `ketos train` (0,874) no coincide con `ketos test` y no se usa. Detalle en
`ajuste_chico_resumen.csv`.

## Un modelo para una sola mano

La mano principal de las acordadas de marzo a julio de 1958 (letra caligráfica inclinada; 14
acordadas: 155948, 155951 a 155954, 155956, 155957, 155961 a 155966 y 155970). Otras dos manos
escriben ese año (155949 y 155950, y 155972).

- Ajuste: 10 páginas, 215 renglones (`mano_1958/ajuste/`). Araucanía XIX NKFD ajustado con
  `ketos train` (semilla 42), con 155964 como validación para elegir la vuelta; la elegida es la 27
  (sha256 del modelo cd50641c…63d2). El modelo no va al repositorio.
- Medida: 3 páginas de la misma mano que el ajuste no vio, 58 renglones (`mano_1958/medir/`).

| Modelo | CER | WER |
|---|---|---|
| Araucanía XIX NKFD sin ajustar | 19,5 % | 58,5 % |
| Araucanía ajustado a la mano | 7,2 % | 27,8 % |

El modelo ajustado sirve solo para esa mano. En la otra mano de 1958 (155950, `mano_1958/otra_mano/`)
erra el 36,5 % contra 19,7 % sin ajustar, y en la referencia de las cinco manos el 51,7 % contra
35,3 %. Detalle en `mano_1958/resumen.csv`.
