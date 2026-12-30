# Cómo contribuir a corpus-csjn

Gracias por el interés. Este repositorio contiene el código y los datos de un dataset de fallos de la Corte Suprema de Justicia de la Nación (Fallos 329 a 349). Se puede contribuir sin saber programar. Leer un fallo en el tomo y avisar que un dato está mal es uno de los aportes más útiles.

Quien participa acepta el [código de conducta](CODE_OF_CONDUCT.md).

## Avisar de un error en los datos

Abrí un [issue](https://github.com/guillee1010/corpus-csjn/issues/new/choose) con estos datos.

- El fallo, por tomo y página (Fallos 343:536) o por `caso_id_canonico` (`343_p536`).
- La variable y el valor que trae el dataset. Los nombres están en el [CODEBOOK](../CODEBOOK.md).
- El valor que esperabas y en qué te basás. Si lo leíste en el tomo, la página.
- La versión que usaste, sea la de Dataverse o el commit de GitHub.

Antes de abrirlo conviene mirar las limitaciones conocidas (CODEBOOK, sección 11) y el tablero de problemas abiertos ([DEUDA_TECNICA.md](../DEUDA_TECNICA.md)). Si el error ya figura ahí, un caso nuevo igual sirve.

Para la [consulta en línea](https://corpus-csjn.streamlit.app/) hay dos plantillas de issue propias, una para errores y otra para sugerencias.

## Proponer una mejora

Si se trata de una variable nueva, de otra forma de codificar o de un cambio grande en el código, abrí primero un issue y contá para qué pregunta de investigación sirve. Así se conversa antes de que inviertas tiempo en programarlo.

## Mandar un cambio (pull request)

1. Hacé un fork y una rama a partir de `main`.
2. Instalá las dependencias con `pip install -r requirements.txt`. El README explica cómo reproducir el dataset paso a paso y [MAPA.md](../MAPA.md) muestra qué script produce cada archivo.
3. Hacé un solo arreglo por pull request.
4. Corré los controles desde la raíz del repositorio y pegá el resultado en el pull request.

```
python scripts/tests/correr_candados.py --sin regresion
```

5. Si tocaste el parser, un deriver, un clasificador o un vocabulario, corré también la regresión. Rehace la cadena completa y compara el resultado con la versión congelada.

```
python scripts/tests/correr_candados.py --solo regresion
```

Un cambio en el parser modifica datos, por lo que es esperable que la regresión muestre diferencias. El pull request tiene que decir cuántos fallos cambian y mostrar algunos leídos en el tomo, tanto los que se corrigen como los que podrían empeorar. Sin esa medición el cambio no se integra.

### Qué no hay que tocar

- Los CSV de `output/parser/`. Los genera la cadena y una corrección hecha a mano se pierde en la corrida siguiente.
- El sello (`output/parser/_manifest.json`) y la versión congelada (`scripts/tests/golden/`). Se rehacen al integrar el cambio.
- Los `.md` de `corpus/`, que son el texto fuente de los tomos.
- `DEUDA_TECNICA.md`, que se genera a partir de los archivos de `deuda/`.

### Qué no se acepta

- Datos personales que no provengan de una fuente oficial y pública. Lo que la Corte publica en los tomos de Fallos o en su sitio se puede incluir, con el enlace a la fuente. Los nombres de quienes cargan los registros en sjconsulta no se incluyen, porque son datos internos del sistema y no parte de lo que la Corte publica como decisión.
- Claves, tokens o contraseñas.
- Material de terceros sin permiso para publicarlo.

## Licencia de los aportes

Al mandar un aporte aceptás que se publique con las licencias del proyecto. El código va con licencia [MIT](../LICENSE). Los datos y la documentación van con licencia [Creative Commons Atribución 4.0 Internacional](../LICENSE-DATA). Conservás la autoría de lo que aportás, que queda a tu nombre en el historial del repositorio.

## Cómo citar

Si usás el dataset en un trabajo, citalo con la referencia que figura en el [README](../README.md#dataset-publicado).
