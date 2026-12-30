# Las resoluciones administrativas de la Corte Suprema

Las resoluciones administrativas que publica el sitio de la Corte, de octubre de 1996 a diciembre de 2026. Es el listado con el resumen de cada una. El texto completo está en los PDF del sitio.

## Origen

La página de [resoluciones](https://www.csjn.gov.ar/decisiones/resoluciones) del sitio de la Corte Suprema. Los datos son los que declara el sitio. Es información pública y acá solo cambia el formato. La bajada es del 29 de diciembre de 2026 y trae las 102.722 que el sitio declaraba ese día. Los PDF no están en el repositorio. Cada fila tiene el enlace al suyo.

## Universo

Son las resoluciones administrativas y nada más (personal, contrataciones, partidas, vehículos, feriados, convenios). No son los fallos, que están en `output/parser`, ni las acordadas, que están en `output/externos/acordadas`. Son tres universos distintos y no se suman.

## Qué hay

- `csjn_resoluciones.csv` tiene una fila por resolución. Pesa 29 MB y tiene 102.722 filas, así que GitHub no la muestra en pantalla y hay que bajarla.
- `csjn_resoluciones_anios.csv` tiene una fila por año, con cuántas resoluciones hay y cuántos números faltan.

## Columnas de `csjn_resoluciones.csv`

| Columna | Qué trae |
|---|---|
| `id` | El número de descarga del sitio |
| `fecha`, `anio` | La fecha que declara el sitio (AAAA-MM-DD) y su año |
| `numero` | El número de la resolución. Vacío en 9, que el sitio carga sin número o con otra cosa en su lugar |
| `numero_sitio` | El número tal como lo carga el sitio, por ejemplo `1514/04` |
| `resumen` | El del sitio, sin las etiquetas de los enlaces. Falta en 4.789 |
| `expediente` | El del sitio. Falta en 176 |
| `tema_1` a `tema_4` | El tema que le asigna el sitio, de lo general a lo particular. Por ejemplo, Asuntos Administrativos, Personal, Licencias, Con goce de haberes |
| `enlace` | El PDF en el sitio de la Corte |

## Columnas de `csjn_resoluciones_anios.csv`

| Columna | Qué trae |
|---|---|
| `anio`, `n_resoluciones` | El año y cuántas resoluciones hay |
| `n_con_numero`, `numeros_distintos` | Cuántas tienen número y cuántos números distintos hay |
| `ultimo_numero` | El número más alto del año, sin contar los mal cargados |
| `numeros_fuera_de_serie` | Los mal cargados, muy por encima del resto (uno en 2008 y otro en 2011) |
| `numeros_que_faltan` | Los números entre 1 y el último que no aparecen |
| `primera_fecha`, `ultima_fecha` | La primera y la última fecha del año |

## Qué falta

- **Resoluciones que el sitio no tiene en su listado.** La Corte las numera de corrido en cada año y por eso se ve cuáles no están. En 2004 faltan 2.045 de 2.637. Faltan también 390 en 2005, 181 en 2006, 160 en 2007 y 32 en 2008. Desde 2009 faltan 14, 10 de ellas en 2024. En 1996 faltan 1.514, porque el sitio empieza el 1 de octubre.
- **El resumen de 4.789.** Son de 2005 a 2008, salvo una de 2003. De 2005 a 2007 falta en más de la mitad de cada año.

## Cuidado al contar

- **Hay números repetidos.** Son 148 números, en 306 filas, sobre todo de 2004 a 2009. Algunas son la misma resolución cargada dos veces y otras son resoluciones distintas con el mismo número. No se revisaron una por una. Para identificar una fila hay que usar `id`.
- **El tema es el que carga el sitio y no siempre corresponde.** Entre las licencias anteriores a 2005, por ejemplo, hay contratos y prórrogas de contratos.
- **El resumen rara vez trae la duración de una licencia.** Desde 2005 menos del 2 % de los resúmenes de licencias dice una fecha o un plazo.
- **Una persona puede estar escrita de varias formas.** No hay una columna que la identifique.

## Actualizar

```
python scripts/validacion/descargar_resoluciones_csjn.py
python scripts/analisis/tabla_resoluciones_csjn.py
```

El primero deja un archivo por año en `scripts/diagnostico/csjn_resoluciones/`, fuera del repositorio. El segundo arma esta carpeta.
