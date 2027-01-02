# Changelog

Registro de cambios del proyecto corpus-csjn: parser, auditor, cruzador y documentación.

## H318 (2027-01-02)

- `parser.py` 57.4→58.0 (MAJOR, cambia el esquema). **`csjn_casos_votos.csv` ya no trae `outcome`** y pasa de 21 a 20 columnas (D47). Era una copia de la de `csjn_casos.csv`, donde sigue. Las otras 20 columnas y los otros quince CSV no cambian.
- `CODEBOOK.md` 26.0→27.0. README, registro de variables y versiones históricas al día. La versión 6.0 de Dataverse todavía trae la columna.

## H317 (2027-01-02)

- **Dos CSV nuevos, listos para usar.** `csjn_base_por_caso.csv` (5.737 filas, 75 columnas) y `csjn_base_por_juez.csv` (28.169 filas, 84 columnas) unen los otros. Los catorce CSV no cambian.
- `construir_bases.py` 1.0, etapa nueva. Corre después de los derivers y antes del sello. Une y elige, no calcula nada.
- `scripts/tests/check_bases.py` 0.1, candado nuevo (`bases`): las dos bases iguales, celda por celda, a los archivos de donde salen. `correr_candados.py` 0.17→0.18, con 18 candados.
- `correr_pipeline.py` 1.11→1.12 y `generar_manifiesto.py` 1.20→1.21. El sello pasa de 78 a 80 artefactos. El golden sigue en catorce.
- `scripts/tests/test_construir_bases.py`, nuevo. `CODEBOOK.md` 25.2→26.0. El capítulo 3 decía 41 columnas de `csjn_casos.csv` y son 43.

## H314 (2027-01-01)

- `correr_candados.py` 0.16→0.17: el renglón de avance se reescribe en su lugar aunque la ventana cambie de tamaño mientras corre. `scripts/tests/test_avance_candados.py`, nuevo. Ningún CSV cambia.

## H313 (2027-01-01)

- `parser.py` 57.3→57.4 (B105): cuando la parte resolutiva tiene más de 40 renglones, `por_ello_text` empieza en la última fórmula que decide y no en la primera. Cambia en 5 fallos: 329_p4789, 331_p1622, 338_p1216, 343_p1457 y 344_p3636. Ningún otro fallo cambia en ninguno de los catorce CSV.
- `csjn_casos_recursos.csv`: 338_p1216 y 343_p1457 pasan de `no_fondo` a `revoca`, con fondo, `recurrente_gana` y `admite`. 331_p1622 pasa a `no_revision_procesal`, que sigue mal. `es_revision_fondo` e `is_merit_decision` van de 3.057 a 3.059.
- `csjn_casos.csv`: `outcome` cambia en 3 fallos. En 329_p4789 empeora, de `hace_lugar` a `rechaza` (B142); su `disposicion` sigue bien. `csjn_casos_normas.csv` suma 13 filas (15.187) y `csjn_casos_zonas.csv`, una (138.121). Cambian también `textos`, `votos`, `materia`, `dictamen` e `inconstitucionalidad`.
- `lecturas_inconstitucionalidad.csv`: salen las filas de 338_p1216 y 343_p1457, que la regla ya lee. `lecturas_tipo_de_norma.csv`: sale 343_p1457 y se actualiza 338_p1216.
- κ contra la Secretaría: `es_revision_fondo` 0,946→0,947; la regla sola de inconstitucionalidad, 0,762→0,771.
- `scripts/tests/test_parte_resolutiva_larga.py`, nuevo. `CODEBOOK.md` 25.0→25.1.

## H312 (2027-01-01)

- `csjn_casos_recursos.csv`: **cambian los valores de dos columnas.** En `disposicion`, `hace_lugar_demanda` (116) y `rechaza_demanda` (80) reemplazan a `no_revision_demanda` (B221, cerrada; D45). En `parte_ganadora`, las originarias que deciden el fondo dicen `actor_gana` (114) o `actor_pierde` (55).
- 21 ejecuciones originarias dejan de contar como fondo (D44): `es_revision_fondo` y `is_merit_decision` pasan de 3.078 a 3.057, también en `csjn_casos.csv` y `csjn_casos_votos.csv`. En `csjn_casos_dictamen.csv` cambia un valor de `resultado_vs_dictamen` (339_p1172). Los otros diez CSV no cambian.
- `clasificador_disposicion.py` 1.22→1.23, `derivar_recursos.py` 1.2→1.3, `derivar_inconstitucionalidad.py` 2.2→2.3 (misma salida) y `kappa_disposicion_via_sj.py` 0.6→0.7. `lecturas_inconstitucionalidad.csv`: sale la fila de 340_p76.
- κ recalculados: `es_revision_fondo` 0,859→0,866 contra el gold; `disposicion` 0,932→0,936 contra la Secretaría.
- `scripts/tests/test_originarias_demanda.py`, nuevo. `CODEBOOK.md` 24.2→25.0, con la comparación con la SCDB en las originarias.

## H311 (2026-12-31)

- `scripts/auxiliares/respaldar.py` 0.3→0.4: mientras corre muestra en la ventana la etapa, el porcentaje, los MB copiados, el tiempo que lleva y el que falta. El registro suma cuánto tardó. No toca el dataset. Nuevo `scripts/tests/test_respaldar.py`.

## H310 (2026-12-31)

- `generar_manifiesto.py` 1.19→1.20 (B229, cerrada): `--verify` falla también si el código declara un archivo que no está en el sello, o al revés. El sello suma `_meta/catalogo_suplemento_editorial.csv` (sección `tablas_catalogo`, schema 7) y la versión de `comunes.py`. Pasa de 77 a 78 artefactos. Los catorce CSV no cambian.
- `preparar_bundle_dataverse.py` 0.9→0.10 conoce la sección nueva. `_meta/dataverse/README.md`: corregida la cantidad de archivos de tres carpetas.
- `CODEBOOK.md` 24.1→24.2: §12 dice qué archivos cubre el sello.
- `scripts/auxiliares/sellar_externos.py` 0.1, nuevo, con su test, y `output/externos/_manifest.csv`: sello propio de los 244 CSV externos (sjconsulta, estadísticas, acordadas y resoluciones; D43). `correr_candados.py` 0.15→0.16 lo suma como candado `externos`, y son 17.

## H309 (2026-12-31)

- `scripts/validacion/cruce_anuario_acuerdos.py` 0.1, nuevo, con su test, y `output/validacion/cruce_anuario_acuerdos.csv`: los totales de la tabla de acuerdos contra los de la Oficina de Estadísticas en 2024, 2025 y los primeros semestres de 2025 y 2026. Los fallos difieren en 4 como máximo.
- `CODEBOOK.md` 24.0→24.1: §9.4 trae el cruce y precisa qué es `hijos`. Los CSV del dataset no cambian.

## H308 (2026-12-31)

- `csjn_casos_arbitrariedad.csv`, nuevo, el CSV número catorce: si la Corte deja sin efecto o revoca la sentencia por arbitraria (`arbitrariedad`, 1 en 1.302 fallos), dónde está dicho, qué señal lo mostró y la frase (M90, D42). Los otros trece no cambian.
- `derivar_arbitrariedad.py` 1.0, nuevo, con su test. `correr_pipeline.py` 1.10→1.11, `generar_manifiesto.py` 1.18→1.19 (77 artefactos), `check_regresion.py` 2.5→2.6 y `correr_candados.py` 0.14→0.15 lo suman.
- `scripts/validacion/kappa_arbitrariedad.py` 0.1 y `output/validacion/kappa_arbitrariedad.csv`, nuevos: κ 0,792 contra la marca de la Secretaría. `kappas_vigentes.py` 0.2→0.3.
- `CODEBOOK.md` 23.0→24.0.

## H307 (2026-12-30)

- `parser.py` 57.2→57.3: el tipo de voto B (rechazo por el art. 280) lee la cita aunque el tomo corte la palabra y pide que la parte resolutiva no admita nada, y su límite pasa de 250 a 300 palabras (B227). En `csjn_casos_votos.csv` cambia `tipo_voto_sep` en 52 filas de 38 fallos. Entran a B 35, salen 17 y B pasa de 837 a 855. `fragmenta_ratio` y los otros doce CSV no cambian.
- `output/validacion/votos_280_un_agravio.csv`, nueva: las 26 filas (20 fallos) de votos de hasta 300 palabras que aplican el 280 a un solo agravio y deciden los demás (B228).
- `scripts/tests/test_votos_280.py`, nuevo. `CODEBOOK.md` 22.9→23.0, con la descripción del valor `B`.

## H306 (2026-12-30)

- `scripts/consulta/vista_externos.py` 0.4→0.5: en Históricos arrancan elegidos los jueces que firman en el último año del período, y cada juez tiene un color fijo, sin repetir. Acordadas y Resoluciones abren en Por año y tema.
- `app.py` 0.11→0.12 y `exploradorv8.py` 0.10→0.12, que desde acá llevan el mismo número.

## H305 (2026-12-30)

- `scripts/consulta/estadisticas.py` y `vista_estadisticas.py` 0.1, nuevos, con `scripts/tests/test_estadisticas.py`: pestaña con las estadísticas oficiales de la Corte, en la consulta y en el explorador (M89).
- `_meta/oficina_estadisticas/`, nueva: `graficos.csv` (de dónde sale cada gráfico y su total oficial, 32 filas) y `nombres.csv` (nombres claros de secretarías, vías, materias y admisibilidad).
- `app.py` 0.10→0.11 y `exploradorv8.py` 0.9→0.10. `app.py` abre también archivos con tildes en el nombre.

## H304 (2026-12-30)

- `output/externos/acordadas/csjn_acordadas_temas.csv`, nueva: un tema por acordada (4.676 filas), según las palabras del resumen. El `LEEME.md` de la carpeta trae la tabla y el error medido (D40). Fuera del sello; los trece CSV no cambian.
- `scripts/analisis/tabla_temas_acordadas.py` 0.1, su test y `_meta/acordadas/temas.csv` (12 patrones), nuevos. `estadisticas/validacion/temas_acordadas/`, nueva: la muestra leída y la medida.
- `scripts/consulta/vista_temas.py` 0.1, nuevo; `externos.py` 0.2→0.3 y `vista_externos.py` 0.3→0.4: pestaña Por año y tema en Acordadas y en Resoluciones, en la consulta y en el explorador.
- `app.py` 0.9→0.10: suma ese módulo a los que se vuelven a cargar.

## H303 (2026-12-30)

- `scripts/consulta/app.py` 0.8→0.9 y `vista_externos.py` 0.2→0.3: Históricos abre en el gráfico por juez y año, con un deslizador para elegir el período. La tabla de los históricos se carga recién al abrir el buscador.
- `scripts/explorador/exploradorv8.py` 8.3→0.9 (beta): la versión pasa a contarse como la de la consulta pública. El archivo conserva su nombre.
- `app.py` vuelve a cargar los módulos propios cuando cambia su archivo. El servidor público los dejaba viejos en memoria y al publicar la 0.8 hubo que reiniciarlo a mano.

## H302 (2026-12-30)

- `output/externos/csjn_sjconsulta_votos.csv`, nueva: cómo votó cada juez en 16.374 fallos de 1983 a 2026, según la Secretaría de Jurisprudencia, con la cobertura por año en `csjn_sjconsulta_votos_anios.csv`. Fuera del sello; los trece CSV no cambian.
- `scripts/analisis/tabla_votos_sjconsulta.py` 0.1, su test y `_meta/jueces/jueces_sjconsulta.csv`, nuevos.
- `scripts/consulta/app.py` 0.7→0.8, `analisis.py` 0.4→0.5, `externos.py` y `vista_externos.py` 0.1→0.2: gráfico por año de unanimidad, votos concurrentes y disidencias en Votos y en Históricos, y gráfico por juez y año en Históricos.

## H301 (2026-12-30)

- `output/externos/acordadas/csjn_acordadas_manos.csv`, nueva: qué mano escribió cada una de las 897 acordadas manuscritas de 1940 a 1965 (41 manos, 16 asignaciones dudosas). El `LEEME.md` de la carpeta suma la tabla de las 19 manos con 10 acordadas o más (D39). Fuera del sello; los trece CSV no cambian.
- `_meta/acordadas/observaciones.csv` (43→48 filas) y `observacion` en `csjn_acordadas.csv`: cinco fechas del sitio que no coinciden con la escrita en la hoja. La columna `fecha` no cambia.
- `scripts/tests/test_manos_acordadas.py`, nuevo: la tabla de manos contra la de acordadas y contra el `LEEME.md`.

## H300 (2026-12-30)

- `scripts/consulta/app.py` 0.6→0.7: pestañas de históricos, acordadas y resoluciones, cada una con su dirección (M89). Lo anterior pasa a la pestaña Votos, con las mismas cifras.
- `scripts/consulta/externos.py` 0.1 (leer y buscar en esas tres tablas, sin Streamlit) y `scripts/consulta/vista_externos.py` 0.1, nuevos, con `scripts/tests/test_externos.py`.
- `scripts/consulta/requirements.txt` pide Streamlit 1.65 o posterior.
- `scripts/explorador/exploradorv8.py` v8.3: las mismas tres pestañas, con los mismos módulos. `scripts/tests/test_explorador.py`, nuevo.

## H299 (2026-12-30)

- `output/externos/acordadas/`: `csjn_acordadas.csv` suma siete observaciones (36→43), cinco resúmenes del sitio que no corresponden, una fecha mal cargada y un sello con otro número. `LEEME.md` dice cuánto se lee mal y qué texto falta. Los `.md` no cambian. Fuera del sello; los trece CSV no cambian.
- `estadisticas/validacion/ocr_acordadas/`, nueva: 30 páginas transcriptas y la medición de caracteres y palabras mal leídos.

## H296 (2026-12-29)

- `output/externos/resoluciones/`, nueva: `csjn_resoluciones.csv` (102.722 filas, 12 columnas), `csjn_resoluciones_anios.csv` (31 años) y `LEEME.md` (D38). Fuera del sello; los trece CSV no cambian.
- `scripts/analisis/tabla_resoluciones_csjn.py` 0.1→0.2: escribe lo que se publica en esa carpeta y lee los números cargados con el año (`1514/04`), que antes contaba como faltantes (255 filas).
- README de la raíz con la parte 5 de "Los datos". `.github/CONTRIBUTING.md` y la plantilla de pull request admiten lo que la Corte publica, también con nombres.

## H295 (2026-12-29)

- `output/externos/acordadas/`, nueva: `csjn_acordadas.csv` (4.694 filas, 12 columnas), los 3.099 `.md` de las acordadas que se pudieron leer y `LEEME.md` (D37). Fuera del sello; los trece CSV no cambian.
- `scripts/analisis/tabla_acordadas_csjn.py` 0.1 y su test, nuevos. `_meta/acordadas/observaciones.csv`, nueva: qué son los números repetidos y qué PDF del sitio no corresponden (36 filas).

## H294 (2026-12-29)

- `output/externos/oficina_estadisticas/`, nueva: 220 tablas de nueve informes de la Oficina de Estadísticas de la CSJN (anuarios 2024 y 2025, primeros semestres de 2025 y 2026, IWECS), con un índice por informe, `informes.csv` y `LEEME.md` (D36). Fuera del sello; los trece CSV no cambian.
- `scripts/auxiliares/descargar_oficina_estadisticas.py` 0.1 y su test, nuevos. Lee los tableros sin navegador. Reemplaza a `estadisticas/export_tableau_playwright.py` (H083), que dejó de andar. `requirements.txt` suma `requests`, solo para esa bajada.
- README de la raíz con la parte 3 de "Los datos".

## H290 (2026-12-29)

- `output/externos/csjn_sjconsulta_acuerdos_fallos.csv` (115.290 filas, 34 columnas) y `csjn_sjconsulta_acuerdos_fechas.csv` (570 filas), nuevos: todos los fallos de cada fecha del calendario de acuerdos de sjconsulta, del 03/02/2015 al 22/12/2026, publicados en la colección de Fallos o no, sin la carátula del expediente (D35). Fuera del sello; los trece CSV no cambian. `CODEBOOK.md` 22.4→22.5 (§9.4).

## H286 (2026-12-28)

- `output/externos/csjn_sjconsulta_fallos_historico.csv` (35.523→85.903 filas) y `csjn_sjconsulta_cobertura_historico.csv` (35→143 años): el histórico de sjconsulta sin datos de funcionarios va de 1863 a 2005. Fuera del sello; los trece CSV no cambian.
- `tabla_fallos_sjconsulta.py` 0.6→0.7: `anio` sale también cuando la fecha es solo el año. Estaba vacío en 22.868 de las filas ya publicadas. `CODEBOOK.md` 22.3→22.4 (§9.3).

## H280 (2026-12-28)

- Prueba de Kraken 7.3 sobre las acordadas manuscritas, en `estadisticas/validacion/kraken_acordadas/` (README, referencia de 108 renglones, resultados, `medir_kraken.py` 0.1 y `a_page_xml.py` 0.1). Fuera de la cadena: no cambia ningún CSV, el sello ni `corpus/`.
- El mejor modelo público (Araucanía XIX NKFD) erra el 35,3 % de los caracteres y el 76,5 % de las palabras; Manu McFrench 41,2 % y McCATMuS 43,7 %. Un ajuste con 72 renglones no mejora en conjunto (41,2 % contra 42,9 %).
- Un modelo ajustado a una sola mano (la principal de 1958, 10 páginas) erra el 7,2 % de los caracteres y el 27,8 % de las palabras en 3 páginas de esa mano que no vio, contra 19,5 % y 58,5 % sin ajustar; en otras manos empeora. En `mano_1958/`.
- Deuda nueva M88 (acordadas manuscritas sin texto), diferida. `scripts/auxiliares/README.md` remite a la prueba.

## H279 (2026-12-28)

- `correr_candados.py` 0.13→0.14. Cada candado muestra, además de los segundos, el porcentaje que lleva y cuánto le falta, y al final del renglón el porcentaje y lo que falta de toda la corrida. Las estimaciones salen de lo que tardó cada candado la última vez que dio PASS en ese disco (`output/_tmp_tiempos_candados/tiempos.json`, local e ignorado por git). En la regresión se corrigen con el segundo en que llegó a cada paso. La primera corrida, sin tiempos guardados, muestra los segundos y el porcentaje de pasos de la regresión. Mismos comandos, mismo orden y mismo criterio de PASS.
- Medido y descartado: correr los quince candados rápidos mientras corre la regresión. Con cuatro núcleos se pelean el procesador con ella y la corrida entera tarda lo mismo (82,1 s contra 81,7 s y 82,7 s contra 79,1 s). Quedan uno detrás del otro.
- README con la versión nueva.

## H278 (2026-12-28)

- Los derivers que leen cada fallo por separado reparten los fallos entre los núcleos: `derivar_recursos.py` 1.1→1.2, `derivar_dictamen.py` 1.2→1.3, `derivar_inconstitucionalidad.py` 2.1→2.2 y `derivar_materia.py` 6.2→6.3. `comunes.py` 1.0→1.1 suma `repartir()`. Los trece CSV y lo que imprimen salen iguales. Cada uno tiene `--procesos N`; `--procesos 1` los lee como antes.
- En el clon de trabajo (cuatro núcleos): la regresión pasa de 74,6 s a 53,4 s y el orquestador de 83 s a 59 s.
- Tests nuevos de `repartir()` en `test_comunes.py`. README y MAPA al día; el sello cambia solo en las versiones.

## H277 (2026-12-28)

- Acordadas de la CSJN a `.md`. `scripts/auxiliares/medir_acordadas.py` 0.1 y `scripts/auxiliares/convertir_acordadas.py` 0.2, nuevos, de uso manual y fuera de la cadena. No cambia ningún CSV, el sello ni `corpus/`.
- Medición de las 4.694 acordadas (1863–2026): 3.839 escaneos sin texto, 402 escaneos con OCR, 351 con texto propio y 102 sin texto ni imagen.
- Conversión en el disco del operador: 3.099 con `.md` (35 con calidad baja) y 1.595 manuscritas sin `.md`, 0 errores. Los `.md` quedan en `scripts/diagnostico/acordadas/md/`, que git ignora.
- `scripts/auxiliares/README.md` suma las dos herramientas.

## H276 (2026-12-28)

- `parser.py` 57.1→57.2 (mejora 4 de la auditoría del 27/12): los 46 archivos de tomo se procesan en varios procesos a la vez, tantos como núcleos tenga la máquina. `--procesos N` fija la cantidad y `--procesos 1` los procesa uno detrás del otro, como antes. Los cinco CSV del parser salen iguales byte por byte. En el clon de trabajo (cuatro núcleos), el parser pasa de 104 s a 33 s y la cadena completa de unos 160 s a 97 s.
- `scripts/tests/test_parser_en_paralelo.py`, nuevo: tres tomos chicos en paralelo contra uno detrás del otro, y un error dentro de un proceso vuelve sin colgar la corrida.
- CODEBOOK 22.2→22.3, README y MAPA con la versión nueva. El sello cambia solo en la versión del parser.
- Adenda: `correr_candados.py` 0.11→0.12. El avance de la regresión vuelve a contar los tomos del parser, que en paralelo los escribe con otro formato (el porcentaje quedaba en 0 % hasta los derivers). El renglón de avance se corta al ancho de la ventana.
- Adenda: `correr_pipeline.py` 1.9→1.10 y `check_regresion.py` 2.4→2.5. Los derivers que no dependen entre sí corren a la vez (`correr_derivers`); las dependencias salen de los comandos de `etapas_cadena()`. Los trece CSV iguales byte por byte. La regresión pasa de 94 s a 71 s y el orquestador de 106 s a 83 s en el clon de trabajo. `--derivers-de-a-uno` los corre como antes. `correr_candados.py` 0.13 cuenta los derivers terminados. Test nuevo `test_derivers_en_paralelo.py`.

## H269 (2026-12-28)

- Los κ contra sjconsulta leen la tabla publicada `output/externos/csjn_sjconsulta_fallos.csv` y se repiten desde un clon. Dan las mismas cuentas y el mismo κ que el cache; cambian los intervalos en el cuarto decimal y la inconstitucionalidad tiene n 5.244 (era 5.245).
- `sjconsulta_publicada.py` 0.1 y `comparar_fuentes_sjconsulta.py` 0.1, nuevos. `kappa_sjconsulta.py` 0.5→0.6, `kappa_sjconsulta_posiciones.py` 0.4→0.5, `kappa_disposicion_via_sj.py` 0.4→0.5, `kappa_inconstitucionalidad.py` 0.3→0.4, `kappas_vigentes.py` 0.1→0.2. El cache sigue con `--cache` o `--sj`.
- `CODEBOOK.md` 21.2→21.3 (§9.1). README y README de Dataverse al día. Los trece CSV no cambian.
- Adenda: los cinco κ contra sjconsulta toman kappa de `comunes.py` (`kappa_sjconsulta.py` 0.7, `kappa_sjconsulta_posiciones.py` 0.6, `kappa_disposicion_via_sj.py` 0.6, `kappa_inconstitucionalidad.py` 0.5, `kappa_via_sjconsulta.py` 0.5) y se recalculan con el parser 56.2, con los mismos números. La versión del CODEBOOK de este cambio es la 21.5 (21.4→21.5), porque H275 y H273 tomaron la 21.3 y la 21.4.
- Adenda: `comparar_fuentes_sjconsulta.py` 0.1→0.2 corre en Windows (hijos con `PYTHONUTF8=1`) y retoma después de un corte.
- Adenda: con H270 en main, la versión del CODEBOOK de este cambio es la 22.1 (22.0→22.1).

## H270 (2026-12-28)

- `parser.py` 56.0→57.0: columna nueva `date_iso` al final de `csjn_casos.csv` (43 columnas), la fecha de `date` en AAAA-MM-DD. Valor en 5.734 de los 5.737 fallos; vacía en los 3 sin fecha (B034) y en las 157 entradas que no son fallo. `date` no cambia.
- Las otras 42 columnas de `csjn_casos.csv` y los otros doce CSV, idénticos. Golden y sello al día.
- `CODEBOOK.md` 21.1→22.0 (§2, §3 y límite conocido 6). README y tablas de `_meta/documentacion/` al día. B034 suma la causa de sus 3 fechas vacías.
## H272 (2026-12-28)

- `MAPA.md` nombra `_meta/jueces/correcciones_posiciones.csv` entre los insumos de `parser.py`. El encabezado de `kappa_confiabilidad.py` da el comando vigente. `scripts/auxiliares/README.md`, nuevo, con las herramientas de uso manual de esa carpeta. Sin cambio de datos.
- Los cuatro tests de `scripts/tests` que no cargaban (M75, D20 opción a) andan de nuevo: rutas a `scripts/pipeline`, las dos pruebas de `pagina_fin` del catálogo, las del cruce reescritas contra `cruzar()` vigente y el clasificador importado de `parser.py`. Ninguna etapa cambia.
- Diecisiete archivos de prueba de `scripts/diagnostico/` (H109 a H196) y los dos κ viejos de `output/validacion/` salen del repositorio y pasan a `archivo/` en el disco del operador. Deuda nueva B227 (rechazos por el 280 sin tipo B, 38 votos). Sin cambio de datos.
- `parser.py` 57.0→57.1, `construir_catalogo.py` 1.06→1.07 y `detectar_paginas.py` 1.03→1.04: sale código sin uso (dos imports y una regla del parser, dos regex del catálogo, una función de páginas). Los trece CSV, el catálogo, el mapa y la localización salen iguales byte por byte. Re-sello con las versiones nuevas. `CODEBOOK.md` 22.1→22.2.

## H275 (2026-12-28)

- `parser.py` 56.0→56.1 (B223): los renglones del título de un voto no se anclan como firma. Eran 860 títulos en 736 fallos, y en 43 el texto entero del voto quedaba en zona firma. Sale la guarda `_pegada_a_titulo` de la v56.0.
- `csjn_casos_zonas.csv`: 138.971→138.120 filas; 4.853 renglones pasan de firma a voto_separado en 736 fallos. Los otros doce CSV, sin cambio.
- `CODEBOOK.md` 21.2→21.3: zona `firma` y límite conocido 7. README y tablas de `_meta/documentacion/` al día.
- Deuda: B223 parcial con la causa corregida, nueva B225 ("Considerando que:" no se lee como comienzo del considerando, 22 fallos).

## H273 (2026-12-28)

- `scripts/pipeline/comunes.py` 1.0, nuevo (mejora 9 de la auditoría del 27/12): `unir_cortes`, `kappa` y `wilson`, una sola versión de cada una, con `scripts/tests/test_comunes.py` (14 tests). `unir_cortes` une guion o guion blando, espacio y minúscula, y no pega "decreto-ley", "-II- La", "ex- Banco" ni el número de página del encabezado. `kappa` devuelve `(kappa, acuerdo, n)` con nombre y `None` cuando el κ no está definido (una sola categoría).
- `parser.py` 56.1→56.2, `clasificador_causa.py` 0.9→0.10, `clasificador_disposicion.py` 1.21→1.22, `derivar_materia.py` 6.1→6.2 y `derivar_dictamen.py` 1.1→1.2 unen las palabras cortadas con `unir_cortes`. `derivar_inconstitucionalidad.py` 2.0→2.1: la regla de leyes provinciales de hasta cuatro cifras no lee la ley de un decreto-ley.
- `csjn_casos_recursos.csv`: 339_p658 `causa_inadmisibilidad` de `INADMISIBLE_REMITE_DICTAMEN` a `FALTA_SENTENCIA_DEFINITIVA`. `csjn_casos_inconstitucionalidad.csv`: `inconst_frase` de 332_p2250 y 338_p724 recupera "decretos-leyes" y "decreto-ley". Los otros once CSV, sin cambio. Golden y sello nuevos.
- `kappa_confiabilidad.py` 0.3, `analizar_validacion_M20.py` 1.1, `estadisticas/validacion/analizar_validacion.py` 1.2, `scripts/consulta/app.py` 0.6 y `analisis.py` 0.4 toman `kappa` y `wilson` de `comunes.py`. Mismos números; `analizar_validacion` escribe "no definido" donde escribía nan.
- `CODEBOOK.md` 21.3→21.4 (cifras de `causa_inadmisibilidad` y versión del parser). README y MAPA al día. Deuda nueva B226.
- `derivar_dictamen.py` 1.0→1.1 (mejora 6 de la auditoría del 27/12): `usar()` limpia el considerando una sola vez y lo pasa limpio a `leer_considerandos`, `oraciones` y `palabras_propias`. De 26,4 s a unos 20 s en el clon de trabajo. `csjn_casos_dictamen.csv` byte por byte igual; el sello cambia solo en la versión.

## H266 (2026-12-28)

- `output/externos/csjn_sjconsulta_fallos.csv` y `csjn_sjconsulta_fallos_historico.csv`: `analisis_fecha_carga` y `analisis_fecha_modificacion` corregidas en 7.504 y 2.424 filas. Daban todas 1976 o 1970. Las demás columnas y los trece CSV no cambian.
- `tabla_fallos_sjconsulta.py` 0.4→0.5 lee esas fechas como las manda el sitio. `fechas_carga_sjconsulta.py` 0.1, nuevo, corrige las tablas ya publicadas. `CODEBOOK.md` 21.0→21.1 (§9.3).

## H267 (2026-12-28)

- `parser.py` 55.1→56.0 (B214, B155, B160): el pie editorial empieza donde termina la última firma. El primer renglón posterior que no puede ser de una firma abre la zona `epilogo`, diga lo que diga, si después no queda nada del fallo. `collect_firma_lines` frena en ese renglón. El último renglón de una firma partida es firma y no título de sumario.
- `csjn_casos.csv`: `word_count` baja en 388 fallos, `wc_mayoria` en 301, `wc_votos` en 87; `jueces_desconocidos` lleno de 153 a 58; 348_p1553 pasa de 5 a 4 jueces.
- `csjn_casos_votos.csv`: 28.170→28.169 filas; `texto_voto` y `wc_voto` en 129 filas de 86 fallos; `tipo_voto_sep` de D a indeterminado en 4.
- `csjn_casos_textos.csv`: `firma_raw` en 100 fallos. `csjn_casos_zonas.csv`: 138.855→138.971 filas, 511 fallos.
- `csjn_casos_epilogo.csv`: 393 fallos, sin_zona de 1.293 a 1.001. `csjn_casos_partes.csv`: 292 fallos cambian la fuente y hay 3 recurridos nuevos. `csjn_casos_normas.csv`: 15.177→15.174. `csjn_casos_recursos.csv`: 1 fallo.
- `CODEBOOK.md` 20.3→21.0: definición nueva de la zona `epilogo`, `firma_raw`, `jueces_desconocidos` y límite conocido 7. README y tablas de `_meta/documentacion/` al día.
- Deuda: B155 cerrada, B214 parcial, nuevas B223 y B224, D34.

## H265 (2026-12-27)

- `correr_pipeline.py` 1.8→1.9: la cadena corre una sola vez por corrida. El gate compara con el golden lo que la corrida acaba de escribir en `output/parser/`. En `--solo-derivers` sigue corriéndola aparte. `--regolden` congela lo producido sin correr la cadena si nada de lo que ella lee cambió desde la última corrida completa (huella sha256 en `output/_tmp_corrida_cadena/`, fuera de git). `--forzar-cadena`, nuevo.
- `check_regresion.py` 2.3→2.4: `--carpeta DIR` compara o congela una carpeta ya producida. `correr_candados.py` 0.9→0.10 toma la huella de `correr_pipeline.py`.
- Corrida completa de 258 s a 132 s en el clon de trabajo. Los trece CSV, el golden y el manifiesto no cambian.

## H263 (2026-12-27)

- `output/externos/csjn_sjconsulta_fallos_historico.csv` (35.523 filas, 1971 a 2005) y `csjn_sjconsulta_cobertura_historico.csv`, nuevos: el histórico de sjconsulta sin datos de funcionarios, de la corrida de H262. Fuera del sello; los trece CSV no cambian. Van a la lista de Dataverse. `CODEBOOK.md` 20.2→20.3 (§9.3).

## H262 (2026-12-27)

- `scripts/validacion/sjconsulta_sin_funcionarios.py` 0.6, nuevo (M84, D10): la copia del cache de sjconsulta sin la capa funcionarial ni las carátulas internas, con la prueba campo por campo de que no se pierde nada más. Test nuevo `scripts/tests/test_sjconsulta_sin_funcionarios.py`.
- `sjconsulta_sin_funcionarios.py` 0.7 a 0.9: `--medir-caratulas` y `--ejemplos`, qué traen las carátulas internas frente a la pública (H262-04). No cambia la copia ni la tabla.
- `tabla_fallos_sjconsulta.py` 0.2→0.4 (`sumar`, `terminar`, `unir_filas`; misma tabla) y `kappa_sjconsulta.py` 0.3→0.4 (`--salida`; mismo cálculo).
- `output/externos/csjn_sjconsulta_fallos.csv` (8.128 filas, 77 columnas, 2006 a 2026) y `csjn_sjconsulta_cobertura.csv`, nuevos (D29 ampliada). Fuera de la cadena y del sello; los trece CSV no cambian.
- `_meta/dataverse/archivos_publicacion.txt` suma los tres archivos de `output/externos/`; `preparar_bundle_dataverse.py` 0.8→0.9. `CODEBOOK.md` 20.1→20.2 (§9.3).

## H261 (2026-12-27)

- `scripts/auxiliares/pdf_to_md_v2.py`, nuevo en el repositorio y sin cambios respecto de la copia del 28/4/2026 que estaba en `archivo/`. Convierte los PDF de los tomos en los `.md` de `corpus/`.
- `requirements.txt`: PyMuPDF 1.27.2.3, fijo, solo para la conversión. El parser, los derivers y los trece CSV no cambian.
- `README.md`, `MAPA.md` y `CODEBOOK.md` 20.0→20.1 documentan la receta. `cifras_documentadas.csv` declara las tres versiones de PyMuPDF del CODEBOOK como no verificables (C97 a C99).

## H260 (2026-12-27)

- `derivar_inconstitucionalidad.py` 1.1→2.0: `csjn_casos_inconstitucionalidad.csv` pasa de 5.894 a 157 filas. Tiene solo los fallos en que la Corte declara (116) o confirma (38→41) la inconstitucionalidad de una norma. Salen `revoca` y `rechaza` (M87). Entran 331_p916, 332_p1914 y 334_p763. Los otros doce CSV no cambian.
- `lecturas_inconstitucionalidad.csv` 87→59 filas y `lecturas_tipo_de_norma.csv` 54→34. `kappa_inconstitucionalidad.py` 0.1→0.2, κ 0,908→0,898. `CODEBOOK.md` 19.0→20.0.

## H259 (2026-12-27)

- `derivar_inconstitucionalidad.py` 1.0→1.1: columna nueva `inconst_norma` (ley, decreto, resolución, ordenanza, convenio, constitución provincial, omisión), M87. `lecturas_tipo_de_norma.csv`, nuevo, 54 fallos leídos. Las demás columnas y los otros doce CSV no cambian.
- `CODEBOOK.md` 18.0→19.0: corrige la equivalencia con *declarationUncon* del SCDB. `generar_manifiesto.py` 1.17→1.18, 76 artefactos.

## H258 (2026-12-27)

- `derivar_inconstitucionalidad.py` 1.0, nuevo (M87). Escribe `csjn_casos_inconstitucionalidad.csv`, el CSV número trece: qué hace la Corte con la constitucionalidad de una norma, dónde lo dice, de quién es la norma y la frase. `declara` 116, `confirma` 38, `revoca` 81, `rechaza` 22. Los otros doce CSV no cambian.
- `_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv`, nuevo: 87 fallos leídos que la regla no lee bien.
- `correr_pipeline.py` 1.7→1.8, `generar_manifiesto.py` 1.16→1.17 (sección `tablas_lecturas`, 75 artefactos), `check_regresion.py` 2.2→2.3, `preparar_bundle_dataverse.py` 0.7→0.8.
- `kappa_inconstitucionalidad.py` 0.1, nuevo: κ 0,908 contra sjconsulta, 0,759 con la regla sola. `CODEBOOK.md` 17.1→18.0.

## H257 (2026-12-27)

- `parser.py` 55.0→55.1 (MINOR, mismo esquema y mismo código). `correcciones_posiciones.csv` suma 15 disidencias parciales (45→60) en los seis fallos que remiten a "Flagello" (331:1873), "votos concurrentes y disidencias" (B179).
- `unanime` 3.513→3.508, `disidencia` 1.146→1.151, `segun_su_voto` 767→766, `mixed` 311→312. Posiciones: `mayoria` 24.240→24.225, `en disidencia parcial` 275→290. `CODEBOOK.md` 17.0→17.1.
- `check_votos_embebidos.py` 0.2→0.3: avisa de esa frase en tomos nuevos. `votos_embebidos.csv` 99→119 posiciones.

## H256 (2026-12-27)

- `parser.py` 54.1→55.0 (MAJOR, mismo esquema). El juez que se remite a una disidencia dentro del voto común queda en disidencia aunque el fallo no diga "por mayoría", y en disidencia parcial si la frase lo limita a un punto (`_disidencias_por_remision`, B179). 3 posiciones cambian, en 332_p591 y 332_p2108: `mayoria` 24.243→24.240, `en disidencia parcial` 272→275. `voting_pattern`, sin cambio.
- `correcciones_posiciones.csv` 47→45: salen las seis de H255, que ahora resuelve la regla, y entran 332_p591 y 332_p370. `CODEBOOK.md` 16.1→17.0.

## H255 (2026-12-27)

- `parser.py` 54.0→54.1 (MINOR, mismo esquema y mismo código). `correcciones_posiciones.csv` suma 6 posiciones leídas en el tomo (41→47): disidencias dichas dentro del voto común en 329_p3207, 330_p4703, 331_p144 y 332_p2783 (B179).
- `unanime` 3.517→3.513, `disidencia` 1.142→1.146. Posiciones: `mayoria` 24.249→24.243, `en disidencia` 2.051→2.055, `en disidencia parcial` 270→272. `CODEBOOK.md` 16.0→16.1.

## H254 (2026-12-26)

- `parser.py` 53.0→54.0 (MAJOR, mismo schema). El dictamen de otra causa que el tomo imprime al pie ya no se traga el fallo (B161, cerrada): 6 fallos. 332_p1963 (Arriola) recupera cinco votos y pasa de `otro` a `hace_lugar`; 329_p3089 (Badaro), de `otro` a `revoca`; 334_p419, de `otro` a `nulidad`.
- Se leen "DISIDENCIA DEL LOS SEÑORES" (329_p2037) y "DISIDENCIA DE LOS DOCTORES" (329_p5741) (B168, cerrada). Una cita partida en dos renglones no es un título (348_p728; B170, cerrada).
- 11 posiciones recuperan su `texto_voto`. Fondo 3.075→3.078, `admite` 3.003→3.006, zonas 138.781→138.855, normas 15.177 (salen 21 filas y entran 21). Nadie cambia de posición. `CODEBOOK.md` 15.0→16.0.
- `validar_m68.py` 0.2→0.3 y `check_b198_posiciones.py`: leen también "DISIDENCIA DE LOS DOCTORES". `m71_baseline.csv` baja de 7 fallos a 4.

## H253 (2026-12-26)

- `parser.py` 52.0→53.0 (MAJOR, columna nueva). `division_por_cuestiones` al final de `csjn_casos.csv`: 1 si el voto común nombra a todos los que firman en dos considerandos o más. 5 fallos.
- `voting_pattern` pierde `por_mayoria`. Los seis fallos pasan a `disidencia` (4) y `mixed` (2). `correcciones_posiciones.csv` suma 18 filas.
- `output/validacion/division_por_cuestiones.csv`, nuevo: qué se votó en cada punto y quién se apartó. `check_votos_embebidos.py` 0.1→0.2. `m67_mayoria_absoluta.py` 0.2→0.3, la clase `por_cuestiones` sale de la columna. `CODEBOOK.md` 14.0→15.0.

## H252 (2026-12-26)

- `parser.py` 51.0→52.0 (MAJOR, mismo schema). En los fallos que todos firman sin aclaración y se resuelven "por mayoría", quien se remite a una disidencia en el voto común queda en disidencia; si no se sabe quién quedó afuera, `voting_pattern` lleva el valor nuevo `por_mayoria` (B025, cerrada). 16 fallos: 9 a `disidencia`, 1 a `segun_su_voto`, 6 a `por_mayoria`.
- `parser.py`: una lista de jueces citada en el texto ya no se toma como firma si hay otra después (B169, cerrada). 6 fallos; 329_p3148 pasa de unánime a `mixed`.
- `correcciones_posiciones.csv`: 9 filas más. Tres son excepciones de la regla (330_p1718, 330_p1947, 332_p1082) y seis son de 331_p2745, donde los jueces votan uno por uno y figuraba unánime.
- `output/validacion/votos_embebidos.csv` y `check_votos_embebidos.py` 0.1, nuevos: los votos dichos dentro del voto común, 99 posiciones en 59 fallos (B179).
- Unánimes 3.535→3.517. Votos 28.167→28.170. Cambian `csjn_casos.csv` (23 fallos), `csjn_casos_votos.csv` y `firma_raw` en 6 textos. `m67_mayoria_absoluta.csv` regenerado. `CODEBOOK.md` 13.0→14.0.

## H251 (2026-12-26)

- `parser.py` 50.0→51.0 (MAJOR, mismo schema). `is_originaria` suma una señal por la carátula y deja de marcar los fallos que deciden un recurso: 194 entran, 15 salen, 601→780 (M82). El dictamen impreso sin título se reconoce por su cierre: 27 fallos (B163, cerrada). `outcome` lee dos fórmulas más: 9 fallos (B216, cerrada).
- `clasificador_disposicion.py` 1.20→1.21: "deben continuar su trámite ante" es competencia (3 fallos), y la impugnación de una liquidación no es fondo.
- Ocho CSV cambian. `admisibilidad` en 190, `es_revision_fondo` en 36, normas 15.142→15.177, votos 28.165→28.167.
- `kappa_via_sjconsulta.py` 0.2→0.3, eje `is_originaria` (κ 0,971; antes 0,810). `acuerdo_rechazos.py` 1.3→1.4. `kappa_resultados_parte.csv` regenerado.
- `derivar_materia.py` 5.1→6.1 (MAJOR; D33) y `vocab_originarias.csv`, nuevo: las causas originarias llevan materia. 693 de 780. `materia_capa` pierde el valor `originaria`. Valor nuevo `procedimiento` en `materia`, 126 fallos que solo resuelven una cuestión del proceso; `materia_fuente` dice cuál. `generar_manifiesto.py` 1.15→1.16, 73 artefactos. `CODEBOOK.md` 12.0→13.0.

## H250 (2026-12-26)

- `parser.py` 49.4→50.0 y `clasificador_disposicion.py` 1.19→1.20 (MAJOR, mismo schema; B218). `por_ello_text` llega hasta la firma en todos los fallos; 2.247 textos estaban cortados. `reenvia` cambia en 434 fallos, 427 de no a sí. `disposicion` cambia en 67, `es_revision_fondo` en 24, `queja_resultado` en 100, `outcome` en 25. Normas 15.075→15.142. Sin cambio en materia, partes, voces ni epílogo.
- `clasificador_causa.py` 0.8→0.9 y `clasificador_admision.py` 0.3→0.4 (M27): correcciones salidas de leer los 638 rechazos que faltaban. `inadmite` 842→840. `CODEBOOK.md` 11.1→12.0.
- `scripts/validacion/lectura_rechazos_resto.csv`, nuevo, y `acuerdo_rechazos.py` 1.2→1.3. `kappa_resultados_parte.csv` regenerado: `reenvia` κ 0,457→0,778.
- `clasificador_causa.py` 0.7→0.8, `derivar_recursos.py` 1.0→1.1 y `parser.py` 49.3→49.4 (M27): 10 rechazos en que la Corte contesta la cuestión dejan de ser `inadmite`. 8 pasan a fondo (`confirma`, `recurrente_pierde`) y 2 a competencia. Cambian `csjn_casos_recursos.csv`, `is_merit_decision` en `csjn_casos.csv` y `csjn_casos_votos.csv`, y 2 filas de `csjn_casos_dictamen.csv`. `inadmite` baja de 852 a 842. Mejora dónde empieza la opinión del dictamen y se corrigen 2 causas. `CODEBOOK.md` 11.0→11.1.
- `clasificador_causa.py` 0.6→0.7 y `derivar_recursos.py` 0.9→1.0 (M27): cuando la Corte rechaza remitiendo al dictamen, la causa se lee en el dictamen. Cambian 141 fallos en `causa_inadmisibilidad`, solo en `csjn_casos_recursos.csv`; `INADMISIBLE_REMITE_DICTAMEN` baja de 152 a 11. Columna nueva `causa_fuente` (`fallo` 714, `dictamen` 138). `CODEBOOK.md` 10.0→11.0.
- `scripts/validacion/lectura_dictamenes_rechazo.csv`, nuevo, y `acuerdo_rechazos.py` 1.0→1.1: la lectura de los 152 dictámenes y de 86 más a ciegas.
- `clasificador_admision.py` 0.2→0.3, `clasificador_causa.py` 0.5→0.6 y `derivar_recursos.py` 0.8→0.9 (M27, cierra B134). Un rechazo cuenta como `inadmite` solo si lo rechazado es un recurso o una queja. Cambian 324 fallos en `admisibilidad`; `inadmite` baja de 1.136 a 852. 16 causas nuevas y el residual sin causa baja de 484 a 12. Solo cambia `csjn_casos_recursos.csv`. `CODEBOOK.md` 9.1→10.0.
- `scripts/validacion/lectura_rechazos_484.csv` y `acuerdo_rechazos.py`, nuevos: la lectura de los 484 y su acuerdo con el corpus.
- `derivar_materia.py` 5.0→5.1, `vocab_objeto.csv` y `vocab_terminos.csv` (M80): la carátula resuelve los empates y los términos jurídicos son el último recurso. Cambian 134 fallos, solo en `csjn_casos_materia.csv`; los sin materia bajan de 572 a 439. `generar_manifiesto.py` 1.14→1.15, 72 artefactos. `CODEBOOK.md` 9.0→9.1.
- `clasificador_via.py` 0.2→0.3 y `derivar_recursos.py` 0.7→0.8 (M23): columna `via_fuente`, de dónde sale cada vía. Ningún otro valor cambia. `CODEBOOK.md` 8.0→9.0.
- `clasificador_via.py` 0.1→0.2 y `derivar_recursos.py` 0.6→0.7 (M23, D24): la vía se completa con el epílogo, la carátula y la queja; valor nuevo `salto_de_instancia` (11). Cambian 356 fallos. Columna nueva `acceso_mixto` (110 quejas).
- `parser.py` 49.2→49.3 (M23): 11 fallos pasan a `es_queja = 1`. `correr_pipeline.py` 1.6→1.7.
- `scripts/validacion/kappa_via_sjconsulta.py`, nuevo: κ de vía (0,933) y queja (0,891) sobre archivos versionados. `kappa_resultados_parte.csv` regenerado. `CODEBOOK.md` 7.0→8.0.
- `extraer_voces.py` 1.0 y `csjn_casos_voces.csv` (M86), nuevos: 12.293 voces de los sumarios impresos, 5.375 fallos. El dataset pasa a doce CSV y el manifiesto a 71 artefactos.
- `derivar_materia.py` 4.3→5.0 y `vocab_voces.csv` (M86). Capa nueva `lectura_voz`. Cambian 296 fallos y los sin materia bajan de 830 a 572.
- `correr_pipeline.py` 1.5→1.6, `generar_manifiesto.py` 1.13→1.14, `check_regresion.py` 2.1→2.2: doce CSV. `CODEBOOK.md` 6.2→7.0.
- `derivar_materia.py` 4.2→4.3 y `vocab_objeto.csv` (M80). Indicadores de carátula aprendidos de la secretaría de sjconsulta. Cambian 253 fallos, solo en `csjn_casos_materia.csv`; los sin clasificar bajan de 1.030 a 830. `CODEBOOK.md` 6.1→6.2.
- `derivar_materia.py` 4.1→4.2 y `_meta/vocab_materia/` (M80). Correcciones medidas contra la secretaría de sjconsulta: 48 fallos a `salud`, 32 a `tributario`, 10 a `previsional` y 82 sin clasificar a `penal`. Cambian 173 fallos, solo en `csjn_casos_materia.csv`. `CODEBOOK.md` 6.0→6.1.
- `derivar_dictamen.py` v1.0 (nuevo) y `output/parser/csjn_casos_dictamen.csv` (nuevo, 5.894 filas, 4 columnas; M81, D11): qué dice el dispositivo sobre el dictamen, cómo lo usa la mayoría y si el resultado lo sigue. `correr_pipeline.py` 1.5, `check_regresion.py` 2.1 y `generar_manifiesto.py` 1.13 lo suman a la cadena, al golden y al sello, que pasa a 69 artefactos. Los otros diez CSV no cambian. `CODEBOOK.md` 5.22→6.0.
- `parser.py` v49.1→49.2 (mismo schema; B024, OK del operador después del PoC). `wc_mayoria` y `word_count` dejan de contar los sumarios del editor impresos antes de la sentencia: 3.941 entradas, mediana 706→436. Las cifras de extensión anteriores no sirven para comparar años. Ninguna otra columna cambia. `CODEBOOK.md` 5.21→5.22.
- `parser.py` v49.0→49.1 (mismo schema; B217, OK del operador después del PoC). Lee el título "Dictámenes de la Procuración General", en plural. 94 fallos recuperan su dictamen y dejan de contarlo como texto de la Corte. `causa_inadmisibilidad` cambia en 3, `materia` en 1, epílogo en 2; normas 14.832→15.075, ámbito dictamen. Sin cambio en votos, firmas, `outcome` ni disposición.
- `CODEBOOK.md` 5.20→5.21, README y README de Dataverse con las cifras al día; golden y `_manifest.json` regenerados.

## H249 (2026-12-26)

- `scripts/analisis/datos_sjconsulta_por_fallo.py` v0.1 (nuevo) y `output/externos/csjn_casos_sjconsulta.csv` (nuevo, 5.737 filas, 6 columnas; D29): lo que la Secretaría de Jurisprudencia carga de cada fallo. Fuera de la cadena y del sello; los diez CSV no cambian.
- `CODEBOOK.md` 5.19→5.20 (§9.2).
- `scripts/auxiliares/respaldar.py` v0.3 (nuevo): copia comprimida del proyecto en otro disco. No toca el dataset. La 0.2 comprime las descargas en zstd de ventana larga.

## H248 (2026-12-26)

- `parser.py` v48.0→49.0 y `clasificador_disposicion.py` 1.18→1.19 (MAJOR, mismo schema; B215, OK del operador después del PoC). `por_ello_text` trae todos los puntos de la parte resolutiva numerada (308 fallos). `outcome` cambia en 10 fallos e `is_merit_decision` en 17 (16 pasan a resolver el fondo).
- Derivados: `disposicion` 71 fallos (59 de `no_fondo` a `no_revision_procesal`), `reenvia` 15, `parte_ganadora` 11, `admisibilidad` 10; `is_originaria` 2, con su materia; normas 14.773→14.832, ámbito dispositivo. Zonas, editorial, epílogo y partes sin cambio.
- `kappa_disposicion_via_sj.csv` y su matriz recalculados en el disco del operador: disposición 0,916→0,928, fondo 0,919→0,939, vía 0,608→0,619. La cifra anterior era de la v45.0; sobre la v48.0 daban 0,925 y 0,933.
- `CODEBOOK.md` 5.18→5.19, README y README de Dataverse con las cifras al día; golden y `_manifest.json` regenerados. B215 cerrada, B216 nueva.

## H247 (2026-12-26)

- `parser.py` v47.15→48.0 (MAJOR, columna nueva en `csjn_casos_votos.csv`; B179 y D13 opción b, decisión del operador). `remision_en_texto` es la frase en que un juez se remite a su voto o disidencia dentro del voto común (67 filas). Las otras 20 columnas y los otros nueve CSV no cambian.
- `output/validacion/lectura_b179_h247.csv`, nueva: la lectura de los casos conocidos, fuera de la cadena.
- `CODEBOOK.md` 5.17→5.18, README, README de validación y registro de variables. D13 tomada, B215 nueva.

## H246 (2026-12-26)

- `parser.py` v47.14→47.15 (MINOR, mismo schema; B210 y D16 opción a, decisión del operador después del PoC). `texto_voto` se publica completo (antes, los primeros 5.000 caracteres). `_fin_ultimo_voto`, nueva: el último voto separado y `wc_votos` terminan donde empieza la zona `epilogo`; `wc_mayoria` deja afuera el epílogo en los fallos sin votos aparte. `RE_EPILOGO_MARKER`: "Causa:" exige la mayúscula. `extraer_epilogos.py` 0.4→0.5 con la misma regla.
- Los diez CSV son byte por byte iguales a los del PoC. Casos: `word_count` cambia en 4.337 fallos, `wc_votos` en 1.920 y `wc_mayoria` en 2.417. Votos: 1.341 filas dejan de estar cortadas y `tipo_voto_sep` cambia en 34. Normas 13.983→14.773 (806 altas y 16 bajas, ámbito voto). Zonas 138.762→138.761 y epílogo, solo 330_p5345. Textos, editorial, partes, materia y recursos sin cambio, y ninguna posición ni `outcome`. `csjn_casos_votos.csv` pasa de 13,8 a 27,3 MB.
- Los conteos de palabras no son comparables con los de versiones anteriores.
- `output/validacion/kappa_sjconsulta.csv`, `_matriz`, `_cobertura` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.15: solo cambian los encabezados. El κ queda igual (0,9891 [0,9837; 0,9935]).
- `CODEBOOK.md` 5.16→5.17 (definición de `word_count`, `wc_mayoria`, `wc_votos` y `texto_voto`; aviso sobre el límite de celda de Excel), README y README de Dataverse con las cifras al día; golden y `_manifest.json` regenerados. B210 cerrada, B214 nueva, constancia en M50, D16 tomada.

## H244 (2026-12-20)

- `parser.py` v46.1→47.0 (MAJOR, cambia el universo de fallos; mismo schema): B206, decisión del operador H244. En `procesar_archivo`, si el caso anterior del mismo archivo ya extendió su `linea_fin_real` hasta este caso, el título de este no se encuentra (ancla `catalogo` o `vistos`) y la línea siguiente a ese fin parece carátula (`_es_caratula_v2`), la delimitación se repite una vez arrancando en esa línea. Antes el fallo arrancaba en el encabezado de página, se quedaba con la firma del anterior y, si no tenía fallo impreso, contaba como fallo.
- Flip-set medido con un PoC antes de implementar (parser 46.1 sin tocar con `fallos_localizados.csv` corrido, brazo A byte-idéntico a `main`): 28 casos, 0 fuera. 9 entradas sin fallo impreso pasan a sumario (fallos 5.732 → 5.723; 7 `sumario_con_link` y 2 `sumario_editorial` más), 6 fallos reales leen su firma impresa, 331_p1468 queda sin firma y 12 pierden el final del fallo anterior. Filas: votos 28.080 → 28.050, zonas 138.597 → 138.546, epílogo 5.732 → 5.723, normas 13.959 → 13.962; editorial byte-idéntico. Los 10 CSV del parser 47.0 son byte-idénticos al brazo B del PoC.
- `scripts/validacion/medir_b206.py` v0.1 y `scripts/validacion/medir_b207.py` v0.1, nuevos (solo lectura). El primero mide los fallos cuya firma cae en el rango del anterior (16 con v46.1, 0 con v47.0; `--esperar` como candado). El segundo lista las entradas que no son fallo y traen "FALLO DE LA CORTE SUPREMA" y una firma impresa (B207).
- `_meta/jueces/is_full_bench_vacio.csv`: el motivo de 339_p270 pasa a B169 (prosa de la recusación leída como firma), no B206.
- `CODEBOOK.md` 5.1→5.2 (sin cambio de schema): cifras, §3, §11 ítems 13 y 17, ítem 20 nuevo (B207). `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. `_meta/documentacion/`: cuatro cifras nuevas en `cifras_documentadas.csv` y cinco menciones históricas en `versiones_historicas.csv`.
- Deuda: B206 parcial, B207 nueva, constancias en B169 y M55.
- `scripts/validacion/kappa_confiabilidad.py` v0.1→0.2 (H244-06, decisión del operador): cuenta solo las filas del gold que son `tipo_entrada = fallo` en el `csjn_casos.csv` vigente, la regla con que se sorteó la muestra de 300 (M19), e informa las que deja afuera; `--casos` nuevo. Con v47.0 quedan afuera 345_p154 y 346_p1241 (B206). `output/validacion/kappa_resultados_parte.csv` regenerado: n 298, parte 0,804 y reenvío 0,457. Con v46.1 la v0.2 reproduce el archivo publicado. El gold no cambia. CODEBOOK §9, README y README de Dataverse con las cifras nuevas.
- Documentación, sin cambio de código ni de datos (H244-08): `MAPA.md` nombra las entradas que faltaban (las dos tablas de `_meta/jueces/` que lee `parser.py`, la fe de erratas del catálogo, los vocabularios de materia, el corpus y `secciones_indices.csv` de `cruzar_catalogo_y_mapa.py`); el árbol del `README.md` lista todos los scripts de `scripts/validacion/`; `scripts/validacion/README.md` describe los que faltaban; el README de Dataverse cuenta 9 archivos en `output/validacion/`.
- `scripts/tests/correr_candados.py` v0.1, nuevo (H244-09, pedido del operador): corre los doce candados en orden con los mismos comandos de siempre y resume PASS o FAIL; `--solo`, `--sin` y `--lista`; lo que imprime cada uno y los CSV que escriben quedan en `output/_tmp_candados/`, que el `.gitignore` ya ignora. No cambia ningún candado.
- `scripts/explorador/` (H244-10, decisión del operador): quedan solo `exploradorv8.py` y el README. Salen del repositorio `explorador.py`, `exploradorv2.py` a `exploradorv7.py` y `patch_explorador_editorial.py`, que siguen en el historial (etiqueta `v6.0`). El README del explorador decía que la carpeta estaba ignorada por git y no lo estaba. Nada de la cadena ni de los candados los usaba.
- `scripts/tests/correr_candados.py` v0.1→0.2 (H244-11, pedido del operador): muestra el avance mientras corre. Cada candado muestra `[k/N]` y un reloj que avanza cada segundo. En `regresion` muestra además tomos del parser, derivers y comparación, como porcentaje de esos 52 pasos (cuenta pasos, no tiempo). Fuera de una consola escribe solo el resultado de cada candado. Mismos comandos y mismo criterio de PASS.
- `scripts/tests/correr_candados.py` v0.2→0.3 (H244-12): en el disco del operador la segunda corrida frenaba con `PermissionError` (WinError 5) al borrar `output/_tmp_candados/`. Ahora vacía la carpeta sin borrarla, reintenta cada archivo cinco veces y, si uno sigue abierto, lo nombra y sale con 2 sin correr nada. Mismos candados y mismo criterio de PASS.
- Arreglos sin cambio de datos tomados de una auditoría externa (H244-13, OK del operador): `construir_catalogo.py` v1.05→1.06 (un `--suplemento` dado que no existe frena; sin `--suplemento` usa el del repo, como antes); `generar_manifiesto.py` v1.10→1.11 (escribe `_manifest.json` con fin de línea Unix también en Windows); `gate_manifiesto.py` corre el verificador con el Python de la corrida y desde la raíz del repo; `auditar_fallo.py` 1.0.0→1.0.1 (ya no falla al arrancar); `extraer_caso.py` 2.3→2.4 (lee `causa_inadmisibilidad` de `csjn_casos_recursos.csv`). Los diez CSV y el catálogo, byte por byte iguales.
- Deuda: B208 nueva (diseñada), el parser saltea un tomo que falla y escribe un dataset parcial con código 0. El arreglo va con el próximo cambio del parser (H244-14).
- Deuda: B209 nueva (abierta), el inicio de cuatro fallos se ancla después de su propia apertura cuando la carátula impresa no coincide con el índice; salen sin fecha ni apertura (330_p69, 329_p4862, 331_p1592, 334_p1193). Medido y leído en el tomo, sin cambio de código ni de datos (H244-15).
- `parser.py` v47.0→47.1 (MINOR, mismo schema; H244-15, OK del operador): B208, un tomo que falta, está vacío o hace fallar `procesar_archivo` frena con `sys.exit` antes de escribir ningún CSV (antes se salteaba y el parser salía con código 0). B209, si entre el fin real del caso anterior y el ancla del inicio queda "FALLO/SENTENCIA DE LA CORTE SUPREMA" sin firma en el medio, el ancla fue `titulo` o `vistos` y la carátula encontrada nombra al caso, la delimitación se repite desde esa carátula.
- Flip-set medido con un PoC antes de implementar (brazo A byte por byte igual a main): 4 casos, 0 fuera. 330_p69, 329_p4862, 331_p1592 y 334_p1193 recuperan la apertura; 330_p69 y 329_p4862, la fecha; 334_p1193 pasa de `contencioso_administrativo` a `tributario`. `csjn_casos_zonas.csv` 138.546→138.562 filas. Los otros CSV sin cambio de filas.
- `CODEBOOK.md` 5.2→5.3 (sin cambio de schema) y `README.md`: versión del parser y cifras. `_meta/documentacion/versiones_historicas.csv`: menciones de la v47.0 que describen la V6 o cifras calculadas con ella. `_meta/dataverse/README.md` sigue siendo el texto de la V6 (M83).
- Deuda: B208 y B209 cerradas; residual de B209 a B034; B174 de 6 a 3; constancia en M83.
- Golden + `_manifest.json`: regolden hecho en el clon de trabajo (`correr_pipeline.py --consciente` y `--regolden`), en la misma PR.
- `parser.py` v47.1→47.2 (PATCH de datos, mismo schema; H244-16, OK del operador): B034 parcial, `RE_FECHA_EXTRACT` acepta el ordinal del día ("1º de", "1° de"). PoC antes de implementar: 67 fallos ganan `date`, ninguna otra columna cambia (también `date` en 349 filas de votos). Fallos sin fecha 133→66. Corrida consciente igual al brazo B del PoC; regolden y sello en la PR.
- `CODEBOOK.md` 5.3→5.4 (sin cambio de schema): `date` y §11 ítem 6; el ámbito `voto` de `csjn_casos_normas.csv` documenta el corte de 5.000 caracteres. `README.md`: versión del parser.
- Deuda: B034 parcial; B210 nueva (abierta), el corte de 5.000 caracteres de `texto_voto` le esconde a `extraer_normas` 828 filas del ámbito voto en 332 casos, medido sin cambiar nada.
- `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado sobre la v47.2 (H244-17, pedido del operador; estaba sobre la v43.3): 5.723 fallos, 295 con cabeza sin mayoría absoluta, 303 de 2.194 no unánimes (13,8 %). Sin cambio de script ni de dataset. Constancia y sensibilidad de D15 en M67.
- `output/validacion/adjudicacion_b179_h244.csv`, nueva (H244-18, pedido del operador; dato curado, sin cambio de datos ni de `posiciones`): B179 releído sobre la v47.2, los fallos decididos por cuestiones cuestión por cuestión, los `sin_determinar` leídos en el tomo y la columna de sjconsulta. 65 posiciones en 38 fallos, 21 con alguna disidencia en el texto. `CODEBOOK.md` 5.4→5.5 (§11 ítem 14), `scripts/validacion/README.md` y deuda B179.
- `adjudicacion_b179_h244.csv`: columnas `sj` y `sj_registra` completas con las filas de B179 del cruce M67 × sjconsulta del operador. SJ registra 7 de 20 posiciones juez por fallo.
- `scripts/analisis/m67_mayoria_absoluta.py` v0.1→0.2 (H244-19, pedido del operador): clase `por_cuestiones` para los seis fallos decididos por cuestiones de la adjudicación B179 H244 y columna `clase_firma`. `m67_mayoria_absoluta.csv` regenerado: unánimes 3.520→3.514, no unánimes 2.194→2.200, sin mayoría absoluta 303 (13,8 %). Sin cambio del dataset. Deuda: M67 (constancia) y B205 fundida en B189 (mismo caso, 347_p520).
- `output/validacion/lectura_b198_h244.csv`, nueva (H244-20, pedido del operador; dato curado, sin cambio de datos): las 24 filas de parcial contra no parcial de B198 leídas en el tomo. El header acierta en 13, la firma en 4, 4 ambiguas y 3 de B186. Deuda B198 y README de validación.
- `scripts/validacion/check_m71_palabras.py` v0.1, nuevo (H244-21, pedido del operador; solo lectura): candado M71, `word_count` = `wc_mayoria` + `wc_votos` y suma de `wc_voto` = `wc_votos`, con línea de base de 14 fallos en `output/validacion/m71_baseline.csv`. `scripts/tests/correr_candados.py` v0.3→0.4 lo suma como `m71` (13 candados). Deuda M71, README y README de validación.
- `parser.py` v47.2→47.3 (PATCH de datos, mismo schema; H244-22, D14 del operador): tabla `_meta/jueces/correcciones_posiciones.csv` con las posiciones que el tomo corrige contra la firma impresa (B198), 14 en 10 fallos, cada una leída en el tomo: las 13 de parcial contra no parcial donde acierta el header y 329_p94, Lorenzetti, "según su voto" en la firma bajo un header de disidencia con el dispositivo de Petracchi. Frena si una fila no encuentra su caso o la firma no dice lo que la tabla espera. PoC antes de implementar: cambian `posiciones` en 10 fallos y `posicion` en 14 filas de votos, ningún otro CSV ni `voting_pattern`. Corrida igual al brazo B del PoC; regolden y sello en la PR. `posicion`: según su voto 1.588→1.587, en disidencia 2.032→2.022, en disidencia parcial 238→249.
- `generar_manifiesto.py` 1.11→1.12 (formato 4→5): sección `tablas_jueces` con las tres tablas de `_meta/jueces/` que lee el parser; el sello pasa de 65 a 68 archivos. `preparar_bundle_dataverse.py` 0.7 las compara con la lista de publicación, que suma la tabla nueva.
- `cruce_sjconsulta.py` 0.8, `kappa_sjconsulta.py` 0.3 y `kappa_sjconsulta_posiciones.py` 0.3 (pedido del operador): el cruce y los κ contra sjconsulta deshacen la tabla y miden al parser, así la cifra publicada no cambia; `kappa_sjconsulta.py --dataset` escribe el κ de la salida corregida en archivos propios (`kappa_dataset_sjconsulta*.csv`).
- `scripts/validacion/check_b198_posiciones.py` v0.1, nuevo (solo lectura), y `output/validacion/b198_conocidas.csv` (dato curado, 15 filas): cada desacuerdo entre header del voto y firma tiene que estar corregido o declarado con su lectura. `correr_candados.py` 0.5 lo suma como b198 (14 candados).
- `output/validacion/m68_por_juez_baseline.csv` regenerada sobre la v47.3: 36→20 filas. `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado: solo 329_p94 cambia de 1 a 2 disidentes, misma clase.
- `CODEBOOK.md` 5.5→5.6 (sin cambio de schema), README, MAPA y README de Dataverse al día. Deuda: B198 parcial (D14 decidida), M68.
- `output/validacion/kappa_sjconsulta_cobertura.csv` regenerada en el disco del operador sobre la rama (H244-22): estaba sobre la v47.0 y la 47.2 movió 69 fallos de período por las fechas recuperadas. 2006-2014 233 de 3.116 (7,5 %), 2015-2021 1.496 de 1.751 (85,4 %); README, CODEBOOK y README de Dataverse al día. Los κ dan igual que los publicados. Deuda nueva M85: el candado `doc` no ve un archivo de validación hecho con un parser anterior.
- `parser.py` v47.3→47.4 (PATCH de datos, mismo schema; H244-23, B186, OK del operador): `_b186_mascaras`. Si un fallo termina en la nota "(*) Dicha(s) sentencia(s) dice(n) así" sin firmar antes y el índice lista el precedente como entrada propia, el anfitrión recupera su dispositivo, su firma (la primera con jueces en funciones a su fecha), sus votos y su pie, y el precedente los pierde; esos renglones quedan en la zona `residuo_caso_anterior` del precedente para que el epílogo no se los lleve. PoC antes de implementar: 12 entradas cambian en los diez CSV, ninguna fuera (anfitriones 329_p1928, 329_p4135, 329_p4176, 329_p4789, 329_p5151, 330_p2792; precedentes 329_p1930, 329_p4140, 329_p4178, 329_p4804, 329_p5157, 330_p2793). Fallos sin firma 9→3, `sin_dispositivo` 20→16, `is_full_bench` vacío 25→19; votos 28.050→28.087, zonas 138.562→138.585, normas 13.962→13.964; `posicion`: mayoría 24.192→24.220, en disidencia 2.022→2.024, en disidencia parcial 249→256.
- `scripts/validacion/medir_b206.py` v0.1→0.2: exime a los 6 precedentes que detecta la regla de B186 (los lee del mismo `_b186_mascaras`), con `--localizados` y `--mapa`. `correr_candados.py` v0.5→0.6: la descripción de m71 ya no fija el número de la línea de base. Líneas de base M68 (11→9), M68 por juez (20→15) y M71 (14→13) regeneradas; `b198_conocidas.csv` pierde las 3 filas de B186. `CODEBOOK.md` 5.6→5.7, README y cifras al día. Deuda: B186 parcial, constancia en B198.
- `parser.py` v47.4→47.5 (misma PR, H244-23): B186 suma 330_p222 a pedido del operador; si el fallo no tiene fecha antes de la nota, la regla toma la primera fecha del anfitrión después de la nota. 330_p222 pasa de `sumario_editorial` a fallo y 330_p224 pierde el pie y el tribunal del anfitrión; flip-set total 14 entradas. Contra main: fallos 5.723→5.724, sumarios editoriales 36→35, votos 28.050→28.092, zonas 138.562→138.592, `posicion` mayoría 24.192→24.224 y según su voto 1.587→1.588. Líneas de base M68 9→8 y M71 13→12; `medir_b206` exime 7 pares. Cifras de README, CODEBOOK y README de Dataverse al día.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.5 (H244-23): entra 329_p4176 (2.483→2.484 fallos, 10.322→10.327 posiciones), κ 0,9891 sin cambio, estricto 0,9848 con IC [0,9788; 0,9902], cobertura 2006-2014 3.116→3.117 fallos y 233→234 comparados. Cifras de README, CODEBOOK y README de Dataverse al día.
- Golden + `_manifest.json`: PENDIENTES de regolden en el disco del operador. sha esperados: casos 14d2f64cb711…, votos 11ff7cac290d…, textos 9044cb2fe8b5…, zonas 33c6d947e5dc…, epílogo e5c04f95227d…, partes af3d78e4e6cd…, normas b6398c76ead8…, materia a5ee80ade1a2…, recursos f89c1c9e3cf2…; editorial sin cambio.
- `parser.py` v47.5→47.6 (PATCH de datos, mismo schema; H244-24, pedido del operador sobre los tres fallos sin firma, OK del operador después del PoC). Regla A (B207): el fin del caso se busca después del fin real del anterior del mismo archivo, así un sumario que el anterior ya cubrió no se toma como comienzo del siguiente. Regla B (B206): si no se encontró el fin, la búsqueda se repite una vez con el encabezado de la página siguiente y solo se acepta la carátula del caso siguiente o la firma del propio. Regla C (B164): en `clasificar_tipo_entrada`, una entrada sin zona de firma ni de apertura es `sumario_editorial`.
- Flip-set igual al PoC, byte por byte en los diez CSV: 7 entradas. 329_p4243 y 331_p1468 recuperan su firma; 329_p324, 329_p326 y 330_p1759 pasan de `sumario_editorial` a fallo; 347_p109 (artículo editorial) pasa de fallo a `sumario_editorial`; 347_p1376 solo cambia su fin. Contra main: fallos 5.724→5.726, sumarios editoriales 35→33, fallos sin firma 3→0, votos 28.092→28.117, zonas 138.592→138.629, normas 13.964→13.966; `posicion` mayoría 24.224→24.248 y según su voto 1.588→1.589. Líneas de base M68, M68 por juez y M71 sin cambio.
- `_meta/jueces/is_full_bench_vacio.csv`: sale la fila de 331_p1468 (motivo firma ajena), que ya lee su firma. Cambian solo su `is_full_bench` (vacío→0) y `titulares_ausentes` (Argibay); `is_full_bench` vacío 19→16.
- `scripts/validacion/check_b164_editorial.py` v0.1, nuevo (pedido del operador): lista las entradas que la regla C manda a `sumario_editorial` y frena si alguna no está en `output/validacion/b164_editoriales_leidas.csv` (nuevo, con 347_p109 y su lectura). `scripts/tests/correr_candados.py` v0.6→0.7: candado `b164` (15 candados).
- `CODEBOOK.md` 5.7→5.8 (sin cambio de schema), `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. `_meta/documentacion/versiones_historicas.csv`: la mención de la v47.5 en la historia del CODEBOOK. `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado sobre la v47.6. Golden y `_manifest.json` regenerados en la PR.
- Deuda: B164 cerrada; B207 parcial (4 arregladas, quedan 11 `sumario_editorial`); constancia en B206 (331_p1468 con su firma; 9 fallos con una firma huérfana después, sin leer).
- `parser.py` v47.6→47.7 (PATCH de datos, mismo schema; H244-25, pedido del operador): los patrones de `_meta/jueces/jueces_csjn.csv` se buscan sobre el texto con la coma del OCR después de una inicial mayúscula cambiada por punto (`_PatronJuez`, en todos los usos de la tabla; el cambio no altera el largo, así que las posiciones valen para el texto original). PoC de dos opciones: la variante puntual de Zaffaroni en la tabla y la regla general dan los diez CSV idénticos; cambia solo 329_p324 (Zaffaroni, 4→5 jueces, `titulares_ausentes` Petracchi y Fayt). En los 19 tomos hay 4 renglones con el patrón; los otros tres están en sumarios o en el índice y no cambian nada. Votos 28.117→28.118, mayoría 24.248→24.249. CODEBOOK 5.8→5.9; cifras al día.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.7 (H244-25, 15 PASS): κ 0,9891 [0,9839; 0,9938] y estricto 0,9848 [0,9788; 0,9902] sin cambio (2.484 fallos, 10.327 posiciones). Cambia la cobertura: 2006-2014 3.117→3.121 fallos, sin fecha o anteriores 80→78, total 5.724→5.726. Copiados de su diff, no recalculados acá. Cifras de README, CODEBOOK y README de Dataverse al día.
- `parser.py` v47.7→47.8 (PATCH de datos, mismo schema; H244-26, B207, OK del operador después del PoC): regla D, `_b207_regla_d`. Si la pista del fin fue `sumario_siguiente` o `marcador_apertura_siguiente` y el bloque no tiene su FALLO DE LA CORTE SUPREMA, el fin pasa a la firma del FALLO DE LA CORTE que viene después, salvo que la carátula del caso siguiente aparezca antes; sigue por los votos y disidencias impresos después de esa firma.
- Flip-set igual al PoC, byte por byte en los diez CSV: 11 entradas pasan de `sumario_editorial` a fallo (330_p1643, 330_p5292, 339_p1353, 339_p1380, 340_p232, 340_p538, 340_p793, 341_p892, 344_p1211, 344_p2115, 344_p325). Fallos 5.726→5.737, sumarios editoriales 33→22, votos 28.118→28.165, zonas 138.629→138.786, normas 13.966→13.984; `posicion` mayoría 24.249→24.294 y en disidencia 2.024→2.026; `is_full_bench` 1 2.461→2.464. Líneas de base M68, M68 por juez y M71 sin cambio. Firmas huérfanas de `medir_b206` 19→9.
- `CODEBOOK.md` 5.9→5.10 (sin cambio de schema), `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado. Golden y `_manifest.json` regenerados en la PR. Deuda: B207 cerrada; constancia en B206 (9 firmas huérfanas sin leer y el bloque de 330_p5294, que empieza dentro del final de 330_p5292).
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.8 (H244-26, 15 PASS): entran al cruce 7 de los 11 fallos nuevos (2.484→2.491 fallos, 10.327→10.356 posiciones, todas coinciden con SJ). κ 0,9891 [0,9837; 0,9935] y estricto 0,9848 [0,9785; 0,9903]. Cobertura total 5.726→5.737; comparado 2.485→2.492. Copiados de su diff, no recalculados acá. Cifras de README, CODEBOOK y README de Dataverse al día.
- `parser.py` v47.8→47.9 (PATCH de datos, mismo schema; H244-27, B206 y B196, OK del operador después del PoC). Regla E: después de B019, si el bloque termina en una firma, sigue por los votos y disidencias impresos después (`_b206_seguir_votos`, el mismo tramo que usa la regla D, ahora en funciones del módulo). Regla F: si la primera línea útil después del fin del caso anterior dice el nombre del índice con las mismas palabras, el caso empieza ahí (`_b206_mismo_nombre`), salvo que el índice dé dos causas en la página.
- Flip-set igual al PoC, byte por byte en los diez CSV: 17 entradas. Regla E, 8 fallos ganan su voto o disidencia (329_p5210, 338_p1060, 342_p1426, 343_p1646, 344_p1030, 345_p849, 345_p1205, 347_p1891). Regla F, 329_p3221 y 330_p5294 empiezan en su carátula, y además 331_p427, 333_p935, 341_p1768 y 329_p4339; 346_p969 pasa de `sumario_editorial` a `sumario_con_link`; 329_p3917 y 333_p1789 solo cambian `status_localizacion`. Fallos sin cambio (5.737); `n_disidencias` +7 y `n_votos_svoto` +2 en la suma; zonas 138.786→138.835; normas 13.984→13.985. `medir_b206` 0 y 0.
- `CODEBOOK.md` 5.10→5.11 (sin cambio de schema), `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. Golden y `_manifest.json` regenerados en la PR. Deuda: B206 y B196 cerradas.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.9 (H244-27, 15 PASS): solo cambian la fecha y la versión del parser en los encabezados. El κ queda igual al de la 47.8, porque ninguna entrada cambia `posiciones` ni `voting_pattern`. Copiados de su diff.
- `parser.py` v47.9→47.10 (PATCH de datos, mismo schema; H244-28, carátula partida por el orden de la página, opción 2 del operador después del PoC). Regla G: si el bloque no tiene su FALLO DE LA CORTE SUPREMA y entre el fin del caso anterior y el comienzo hay exactamente una apertura, el caso empieza en ella, subiendo por los renglones de la carátula y las voces (`_b206_empieza_en_mayusculas`). El tramo de la página siguiente entre el considerando y la fecha (la otra parte de la carátula y el sumario) queda en la zona `sumario` y fuera del considerando (`_b206_tramo_sumario_partido`); la fecha se busca hasta 40 renglones después de la apertura, solo en estos casos.
- Flip-set igual al PoC, byte por byte en los diez CSV: exactamente 329_p2733, 329_p4815 y 330_p1854. Los tres recuperan la apertura (`apertura_tipo` fallo, `status_localizacion` ok); 329_p2733 y 329_p4815 recuperan el considerando 1 (`wc_considerando` 324→451 y 300→471) y 329_p4815 gana la ley 23.898. Ninguna fecha cambia. Fallos sin cambio (5.737), zonas 138.835→138.845, normas 13.985→13.986. `CODEBOOK.md` 5.11→5.12, `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. Golden y `_manifest.json` regenerados en la PR.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.10 (H244-28, 15 PASS): solo cambian la fecha y la versión del parser en los encabezados. El κ queda igual al de la 47.9 (0,9891 [0,9837; 0,9935]), porque ninguna entrada cambia `posiciones` ni `voting_pattern`. Copiados de su diff.
- `parser.py` v47.10→47.11 (PATCH de datos, mismo schema; H244-29, B090, opción 2 del operador después del PoC). Tier 5 en `resolver_dispositivo` (`_cand_t5`), solo si los tiers 1 a 4 no dieron dispositivo: lee "Por lo tanto" al inicio del renglón y "se resuelve", "declárase", "se declara", "devuélvanse", "corresponde dejar sin efecto", "fíjase" y "estese" en cualquier parte, con la firma validada como en los demás tiers. El patrón `caducidad` del dispositivo acepta "perención" y no toma el aviso "evitar que se declare la caducidad".
- Flip-set igual al PoC, byte por byte en los diez CSV: exactamente los 15 fallos `sin_dispositivo` (15 → 0). Quedan competencia 3, caducidad 2, `hace_lugar` 1, `desestima` 1 y otro 8; ningún otro `outcome` cambia. `csjn_casos_recursos.csv` se mueve en 8 de ellos. 344_p997 pierde `tipo_cuestion_federal` arbitrariedad y la ley 21.499, que venían de los sumarios del caso siguiente (B212). Zonas 138.845→138.859, normas 13.986→13.985. `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado: 343_p720 pasa a mérito. `CODEBOOK.md` 5.12→5.13, `README.md` y `_meta/dataverse/README.md`: versión del parser y cifras. Golden y `_manifest.json` regenerados en la PR. Deuda: B090 cerrada; B211 (dispositivo numerado leído hasta su primer punto, 343_p473) y B212 (fin del fallo que pasa a los sumarios del siguiente, 344_p997) nuevas.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.11 (H244-29, 15 PASS): solo cambian la fecha y la versión del parser en los encabezados. El κ queda igual (0,9891 [0,9837; 0,9935]), porque ninguna entrada cambia `posiciones` ni `voting_pattern`. Copiados de su diff.
- `parser.py` v47.11→47.12 (PATCH de datos, mismo schema; H244-30, B034, las tres reglas del operador después del PoC). Si la fecha no está en los 10 renglones que siguen a la primera apertura, se busca en los 10 que siguen a cada apertura posterior del bloque (la primera suele ser la voz "SENTENCIA DE LA CORTE SUPREMA" de un sumario); si sigue sin fecha, hasta 40 renglones después de la última apertura. `RE_FECHA_EXTRACT` acepta "Buenos Aires,5" sin espacio.
- Flip-set igual al PoC, byte por byte en los diez CSV: de los 64 fallos sin fecha, 61 la ganan (50 por la apertura real, 9 por la ventana y 2 por la coma); 340_p169 cambia la fecha del dictamen (16 de octubre de 2015) por la suya (14 de marzo de 2017) y su `is_full_bench` pasa de vacío a 1. Solo cambian `date` (también en `csjn_casos_votos.csv`) y ese `is_full_bench`. `estadisticas/resultados/m67_mayoria_absoluta.csv` regenerado: solo cambia `anio`. `CODEBOOK.md` 5.13→5.14 (y el texto de `date`: las entradas que no son fallo son 157), `README.md`: versión del parser. Golden y `_manifest.json` regenerados en la PR. Deuda: B034 sigue parcial con 3 (342_p235 con el día en letras, 329_p1303 y 329_p1930 sin apertura).
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.12 (H244-30, 15 PASS): el κ queda igual (0,9891 [0,9837; 0,9935]). Cambia la cobertura por período, porque los fallos que ganan fecha dejan el grupo `sin_fecha_o_anterior` (78→17; 2015-2021 1.760→1.791, 2022-2026 776→806). Copiados de su diff; README, CODEBOOK y `_meta/dataverse/README.md` actualizan esas cifras de cobertura.
- `parser.py` v47.12→47.13 (PATCH de datos, mismo schema de los diez CSV; H244-31, B188, opción 1 del operador después del PoC). Columna nueva `patron_encabezado` en `_meta/jueces/jueces_csjn.csv` con variantes de nombre que el parser lee solo en el encabezado del voto (`JUECES_ENCABEZADO` en `detectar_juez_en_voto_header` y `_jueces_en_texto`): "Carlos Rosenkrantz", "Carlos F. Rosenkrantz", "Ricardo L. Lorenzetti", "Elena Highton de Nolasco" sin la I. y "Higthon", "Raúl E. Zaffaroni", "Carmen Argibay" y "Carmen. M. Argibay", y nueve conjueces sin el segundo nombre. La firma, el zonificador y los cortes siguen con la tabla de siempre.
- Flip-set igual al PoC, byte por byte en los diez CSV: 20 fallos. `csjn_casos_votos.csv`, 39 filas (20 votos ganan `texto_voto`, 12 filas suman el co-firmante en `voto_firmantes`, 7 votos dejan de llevarse el texto del voto siguiente); `csjn_casos_normas.csv`, 5 fallos en ámbito voto (13.985 → 13.987 filas). Casos, textos, zonas, epílogo, partes, materia, recursos y editorial idénticos. `CODEBOOK.md` 5.14→5.15, README, MAPA y cifras; línea de base de M71 12 → 7; golden y `_manifest.json` regenerados. B188 cerrada.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.13 (H244-31, 15 PASS): solo cambian los encabezados (fecha de la corrida y versión del parser). El κ queda igual (0,9891 [0,9837; 0,9935]) y la cobertura también.
- `parser.py` v47.13→47.14 (PATCH de datos, mismo schema; H244-32, B211, B212 y B213, las tres reglas del operador después del PoC, B213 leído en el tomo antes de implementar). B211: `_b211_extender_numerado` lee los puntos de un dispositivo numerado cortado en un punto 1 que no decide nada, hasta la firma. B212: `_RETRO_VENTANA_B` 25 → 60, la etapa B de `retroceder_frontera` encuentra la carátula del caso siguiente en mayúsculas y minúsculas. B213: `classify_outcome` enmascara "resultando inoficioso que dictamine el señor Procurador General" (`RE_B213_INOFICIOSO_DICTAMEN`).
- Flip-set igual a la unión de los tres PoC, byte por byte en los diez CSV: 89 entradas. `outcome` cambia en 55 (B211, 30 fallos del tomo 343 que salían otro o inadmisible por acordada 4; B213, 26 que salían abstracto; 343_p536 en los dos). B212 corta 35 entradas antes de la carátula del siguiente (fin 28 a 53 renglones antes; el epílogo deja el texto del caso siguiente; zonas 138.859 → 138.762). Recursos cambia en 28 fallos y materia en 1 (343_p389, originaria). `CODEBOOK.md` 5.15→5.16, README y cifras; golden y `_manifest.json` regenerados; M67 regenerada. B211 y B213 cerradas, B212 parcial con 11.
- `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv` regenerados en el disco del operador sobre la rama con la 47.14 (H244-32, 15 PASS): solo cambian los encabezados (fecha de la corrida y versión del parser). El κ queda igual (0,9891 [0,9837; 0,9935]) y la cobertura también.
- `scripts/consulta/app.py` v0.1 nuevo (H244-33, pedido del operador): consulta para terceros en Streamlit, versión chica. Una tabla, la disidencia por juez con su IC 95 % de Wilson, sobre los fallos de `csjn_casos.csv` de la rama main en GitHub; muestra el commit y la versión del parser que lee. No toca la cadena ni los CSV. `scripts/consulta/requirements.txt` (streamlit, pandas) y `README.md` con los pasos para publicarla cerrada y abrirla después.
- `scripts/consulta/app.py` v0.1→0.2 (H244-34, pedido del operador): la tabla por juez suma disidencia parcial y según su voto con su IC 95 % y la columna solo mayoría; tabla nueva de unanimidad por año y del período desde `voting_pattern` (unánimes con IC, con disidencia, con voto propio, con las dos). La pantalla dice qué cuenta cada categoría, que abstención y excusación no se distinguen, que faltan 2012 y 2013 (tomos 335 y 336) y que el período arranca en 2006.
- `scripts/consulta/app.py` 0.2, mismo ciclo (H244-34, pedidos del operador): tres tablas más. Titulares que no firman por juez, desde `titulares_ausentes`, con IC 95 % (no distingue abstención, excusación, licencia ni recusación, y lo dice). Integración por año: cuántos jueces firman, tribunal completo y con conjuez. Regla de mayoría por año, desde la clase de `estadisticas/resultados/m67_mayoria_absoluta.csv` (M67).
- `scripts/consulta/app.py` 0.2→0.3 y `scripts/consulta/analisis.py` 0.1 nuevo (H244-35, pedido del operador): herramienta de análisis en pestañas. Series por juez y año o por integración (disidencia total y parcial, según su voto, firma de la cabeza en fallos divididos, no firma siendo titular, con n y porcentajes); comparación de integraciones; margen entre jueces en funciones y votos exigidos (la regla la elige quien consulta) con unanimidad, disenso y votos separados por margen; acuerdo entre pares de titulares (mismo lado de la decisión, no fundamentos); tamaño del voto que encabeza (M67); conjueces. Filtros por año, integración, materia, vía, queja y mérito; descarga de cada recorte. Lee también `csjn_casos_materia.csv` y `csjn_casos_recursos.csv`.
- `scripts/consulta/analisis.py` 0.1→0.2 (H244-35, observación del operador sobre las filas "sin dato"): las cuentas por juez dejan fuera los 6 fallos desde 2006 con `is_full_bench` vacío, cuya firma el parser lee mal y tiene deuda abierta (329_p1092 y 348_p1553, B204; 329_p2063, B206; 329_p3148, B186; 339_p270, B169; 347_p520, B205). La pantalla los nombra y explica que un juez recién jurado suele no firmar los fallos que ya circulaban.
- `scripts/consulta/app.py` 0.3 y `analisis.py` 0.2→0.3 (H244-35, pedido del operador): casilla "Excluir fallos con deuda abierta", marcada por defecto, que saca de todas las pestañas los fallos con un error conocido del parser: `_meta/jueces/is_full_bench_vacio.csv`, las líneas de base de M68 y M71 en `output/validacion/` y los dos de B204. Con 2006–2026 son 18 fallos; la pantalla los lista con su deuda y vuelven al desmarcar.
- `scripts/consulta/app.py` 0.3→0.4 (H244-36, pedido del operador antes de abrir la app): aviso de versión en prueba arriba y link "reportá un error" a un issue nuevo con la plantilla `.github/ISSUE_TEMPLATE/error_consulta.md` (fallo, pestaña, filtros, cifra que parece mal y versión).
- `scripts/consulta/app.py` 0.4, mismo ciclo (H244-36, pedido del operador): la app se presenta como beta en el título y el aviso, con dos links, reportar un error y dejar una sugerencia; plantilla nueva `.github/ISSUE_TEMPLATE/sugerencia_consulta.md`. README: la línea del árbol pasa a app v0.4.
- README.md y `scripts/consulta/README.md` (H244-37): dirección de la consulta en línea, <https://corpus-csjn.streamlit.app/>, creada por el operador en Streamlit Community Cloud.
- `scripts/consulta/app.py` 0.4, mismo ciclo (H244-37, pedido del operador): el título y la pestaña del navegador muestran la versión de la app (`__version__`, hoy 0.4) antes de "(beta)".
- `scripts/consulta/app.py` 0.4→0.5 (H244-38, pedido del operador): arriba, la fuente con links al repo de GitHub y al dataset de Harvard Dataverse (doi:10.7910/DVN/TJTVKW); la línea ya no dice que la V6 es la citable, porque está en revisión, y aclara que la app lee el repo, que va por delante del dataset publicado. Aviso de años reescrito sin dos puntos entre oraciones.

## H243 (2026-12-20)

- `_meta/jueces/jueces_csjn.csv` (M47): `periodo_desde` y `periodo_hasta` de los 17 titulares y columna nueva `periodo_fuente`, con la fuente y la cita de cada fecha. Con la v45.0 los cinco CSV del parser salen byte-idénticos (corrida en el clon de trabajo).
- `parser.py` v45.0→46.0 (MAJOR, cambia la semántica de `is_full_bench` y el schema de `csjn_casos.csv`): B156, decisión del operador D30. `is_full_bench` = firman todos los titulares en funciones a la fecha del fallo (un juez cuenta desde el primer acuerdo posterior a su juramento; los fallos sin fecha toman la integración de sus vecinos del tomo; vacío si no se sabe, si firma un titular fuera de su período o si el caso está en `_meta/jueces/is_full_bench_vacio.csv`, tabla nueva con 9 precedentes transcriptos de B186). Columna nueva `titulares_ausentes` al final de `csjn_casos.csv`. Se calcula en `asignar_full_bench`, una pasada final que también actualiza la copia de `csjn_casos_votos.csv`.
- Flip-set contra v45.0 (corrida en el clon de trabajo, brazo A byte-idéntico al publicado): `csjn_casos.csv` 2.684 celdas de `is_full_bench` (1.794 de 0 a 1, 876 de 1 a 0, 14 a vacío) más la columna nueva (3.255 filas con valor); `csjn_casos_votos.csv` 13.886 filas, solo `is_full_bench`; textos, zonas, editorial, epílogo, partes, normas, materia y recursos byte-idénticos (`check_regresion.py`).
- `CODEBOOK.md` 4.3→5.0 (cambio de schema): `is_full_bench`, `titulares_ausentes`, límite 17. `README.md` (versión del parser y del sello). `_meta/documentacion/`: `titulares_ausentes` en `variables.csv`, C17 y C17b en `cifras_documentadas.csv`, seis menciones históricas en `versiones_historicas.csv` (entre ellas el encabezado del README de Dataverse, que describe la versión 4.0 publicada y se actualiza al republicar).
- Deuda: B156 en validación; M47 parcial; D30 tomada; constancias en B035, B158 y B186; B204 nueva.
- Golden + `_manifest.json`: PENDIENTES de regolden en el disco del operador. sha esperados: casos 8bed67c192dd…, votos 0fe94d57b9eb…; los otros ocho sin cambio.
- `scripts/validacion/validar_full_bench_sjconsulta.py` v0.1, nuevo (solo lectura, pedido del operador antes del merge): cruza `is_full_bench` y `titulares_ausentes` con los votos de sjconsulta (`fallos_sjconsulta.csv` del cache local; letra A por ministro, bloques de abstención, ministros fuera de período, recusaciones y excusaciones). Con un `csjn_casos.csv` de v45.0 calcula los valores de v46.0 en memoria con `asignar_full_bench` (en el clon, 0 diferencias contra la corrida v46.0 en las 5.894 filas). Test nuevo `scripts/tests/test_validar_full_bench_sjconsulta.py` (datos sintéticos).
- Corrección tras el cruce con sjconsulta que corrió el operador (H243-06): `parser.py` 46.0 deja `is_full_bench` vacío también cuando no se leyó ninguna firma (`n_jueces` 0, 8 fallos que daban los 7 titulares ausentes). Cifras finales contra v45.0: `csjn_casos.csv` 2.692 celdas de `is_full_bench` (1.794 de 0 a 1, 876 de 1 a 0, 22 a vacío) y `titulares_ausentes` con valor en 3.247 filas; `csjn_casos_votos.csv` sin cambio respecto de lo anterior. sha esperados que reemplazan a los de arriba: casos f2ac37b47ea9…, votos 0fe94d57b9eb…. `validar_full_bench_sjconsulta.py` 0.1→0.2 (en [4] un 0 se mostraba como vacío). CODEBOOK 5.0 actualizado en el mismo ciclo. B205 nueva; constancia en M66 (la letra A es el titular que no firma: 2.256 de 2.310).
- `parser.py` 46.0→46.1 dentro del mismo ciclo, porque la corrección de arriba toca el script y la 46.0 nunca se selló: la versión que se publica es la 46.1 (CODEBOOK y README dicen 46.1). Los sha esperados no cambian.
- Revisión completa contra sjconsulta (H243-09, pedido del operador antes de publicar la versión 6.0 de Dataverse): `_meta/jueces/is_full_bench_vacio.csv` suma 5 fallos cuya firma leída es de otro fallo o del dispositivo (329_p2063, 331_p1468, 339_p270, 345_p599 por B206 nueva; 347_p520 por B205). Sin cambio de código: `parser.py` sigue en 46.1. Cambian solo `is_full_bench` y `titulares_ausentes` de esos 5 en `csjn_casos.csv` y 8 filas de `is_full_bench` en `csjn_casos_votos.csv`; los otros ocho CSV byte-idénticos. Contra v45.0: 2.697 fallos (1.794 de 0 a 1, 876 de 1 a 0, 27 a vacío). sha esperados: casos 741cf4b12e49…, votos fa942385cd95…. CODEBOOK 5.0→5.1 y README de Dataverse con las cifras nuevas. Constancias en B156, B205, M55 y M66 (letras por ministro contra posiciones; la disidencia parcial es D). Golden y sello: regolden del operador después del merge.

## H238 (2026-12-06)

- `scripts/tests/check_regresion.py` v2.0 (antes sin versión; M36, decisión D19 opción a): el golden pasa de cinco a diez CSV. El control corre el parser y los cinco derivers en una carpeta temporal, estos sobre la salida temporal del parser, y compara contra el golden los diez CSV de `output/parser/` (los cinco del parser y epílogo, partes, normas, materia y recursos). Los comandos ya no están escritos en el control: los toma de `correr_pipeline.etapas_cadena()`. Un CSV que falta en el golden pasa a ser una falla con código 1 (antes se salteaba con `[skip]`), y `--make-golden` no copia nada si la corrida no generó los diez. Tarda unos 17 s más (los derivers, medidos en un clon de Linux).
- `check_regresion.py` v2.0 (M62, punto a): cuando a un CSV le cambia el encabezado, las columnas se emparejan por nombre. Las que ya existían se comparan celda por celda, con el total de celdas distintas, y las nuevas y las quitadas se informan aparte. Hasta acá la comparación se cortaba en “HEADER cambiado”. El CSV sigue en `[FAIL]`.
- `correr_pipeline.py` v1.3→1.4: `etapas_cadena(out_dir)` es la única lista de comandos del parser y de los cinco derivers, y la usan el orquestador y el control. El invariante golden == producción se afirma sobre los diez CSV. `--regolden` exige los diez en producción y comprueba que `--make-golden` refrescó los diez. El aviso del código 4 deja de mandar a sellar a mano un cambio de deriver. La lógica del sello (D2, H237) no cambia, y `--plan` imprime los mismos comandos que la v1.3.
- Test nuevo: `scripts/tests/test_check_regresion_columnas.py` (9 comprobaciones sobre la comparación por columnas y sobre la lista de CSV del control).
- `README.md` y `MAPA.md`: versiones nuevas y el alcance del golden.
- Sin cambios en parser, derivers, los diez CSV ni manifest. El golden de los cinco derivers lo genera el operador con `--regolden` después del merge; hasta entonces el control en `main` informa `[GOLDEN INCOMPLETO]` y termina con código 1.
- `scripts/tests/golden/`: golden extendido por el operador con `correr_pipeline.py --regolden` en su disco, después del merge. Entran `csjn_casos_epilogo.csv`, `csjn_casos_partes.csv`, `csjn_casos_normas.csv`, `csjn_casos_materia.csv` y `csjn_casos_recursos.csv`, byte a byte iguales a los de `output/parser/` (sha256 `a52eaa608fe5`, `8e06125a0710`, `f432251cdc37`, `6bffc214c8f6` y `80a2dff6fa1d`). Los cinco del parser no cambian. El manifest no se volvió a sellar (`[CLEAN] 65`). El control da `[CLEAN]` en los diez en el disco del operador y en un clon limpio de Linux. M36 cerrada.

## H237 (2026-12-05)

- `construir_catalogo.py` v1.04→1.05, `detectar_paginas.py` v1.02→1.03 y `cruzar_catalogo_y_mapa.py` v1.0→1.1 (M70, decisión D1): los diez escritores de CSV fijan el fin de línea Unix (`lineterminator="\n"`) y los dos logs se abren con `newline="\n"`, así que las tres etapas escriben igual en cualquier sistema, como ya hacía el parser. Regenerados en un clon limpio de Linux con los comandos del README, los ocho CSV versionados (`catalogo.csv`, `secciones_indices.csv`, `mapa_paginas.csv`, `mapa_paginas_filtradas.csv`, `mapa_paginas_resumen.csv`, `fallos_localizados.csv`, `fallos_localizados_huerfanos.csv` y `fallos_localizados_resumen.csv`) salen byte a byte iguales a los del repo.
- Los dos logs versionados (`mapa_paginas_log.txt` y `fallos_localizados_log.txt`) guardan las rutas relativas a la raíz del repo y con `/`, en lugar de la ruta tal como se pasó por argumento. Cambian 11 líneas (5 y 6), solo en la barra de las rutas. Salen idénticos corriendo desde la raíz, desde `scripts/pipeline` y con rutas absolutas.
- `generar_manifiesto.py` v1.9→1.10: candado de fin de línea. Antes de sellar revisa los 65 archivos que se sellan; si alguno trae fin de línea de Windows (CR LF) no sella, nombra el archivo y su sección y sale con código 3. Solo lee. `--verify` avisa cuando el archivo que no coincide trae fin de línea de Windows. El formato del manifest sigue en 4 y la huella sigue siendo el sha256 del archivo.
- `correr_pipeline.py` v1.2→1.3 (decisión D2, opción b): la corrida normal y `--solo-derivers` ya no sellan. Si `--verify` falla, muestran las diferencias y terminan con código 4, con el manifest intacto. Hasta 1.2 volvían a sellar y terminaban en 0, con lo que un clon pisaba el sello publicado. `--regolden` sigue sellando y aborta si el candado impide el sello.
- `scripts/auxiliares/normalizar_fin_de_linea.py` v0.1, nuevo: lista los archivos versionados que en el disco tienen fin de línea de Windows y, con `--convertir`, reescribe los que tienen el mismo contenido que el repositorio, con la comprobación de antes y de después. Sin `--convertir` solo lee.
- Tests nuevos: `test_fin_de_linea_etapas_iniciales.py` (23 comprobaciones; corre las tres etapas sobre el corpus y compara contra los archivos versionados) y `test_candado_fin_de_linea.py` (9 comprobaciones; una marca de Windows en cada una de las cuatro secciones del manifest).
- `README.md`, `_meta/dataverse/README.md`, `MAPA.md`, `scripts/pipeline/README.md` y `CODEBOOK.md` 4.1→4.2 (§12, dos apartados nuevos sobre el fin de línea de los archivos sellados y sobre lo que el manifest dice del código, decisión D3 opción a). `_meta/documentacion/versiones_historicas.csv`, tres filas.
- Sin cambios en parser, derivers, los diez CSV, los archivos intermedios, golden ni manifest. Sin regolden. El manifest sigue siendo el de H236 (generador 1.9, con 49 huellas calculadas con fin de línea de Windows) hasta que el operador convierta su disco y vuelva a sellar; M70 sigue abierta hasta entonces.
- Manifest vuelto a sellar por el operador con `generar_manifiesto.py` 1.10, después de convertir su disco con `normalizar_fin_de_linea.py` (53 archivos, mismo contenido). Cambian las 49 huellas y los 49 tamaños que estaban calculados con fin de línea de Windows, y las versiones declaradas de las tres etapas iniciales; los diez CSV tienen las mismas huellas. `--verify` da [CLEAN] 65 en el disco del operador, en un clon limpio de Linux y en el paquete de Dataverse. M70 cerrada. `README.md` y `_meta/dataverse/README.md` suman el paso 12, la verificación completa.

## H236 (2026-12-05)

- `detectar_paginas.py` v1.01→1.02: el catálogo pasa a ser obligatorio. Si la ruta del catálogo no existe o el archivo no trae filas, el script sale con código 1, explica el orden (primero `construir_catalogo.py`) y no escribe ningún archivo. Hasta 1.01 seguía sin la interpolación B116, terminaba con código 0 y el mapa salía con 46.936 filas en lugar de 46.980. Con el catálogo presente la salida de 1.02 es byte a byte la de 1.01 (`mapa_paginas.csv` y sus cinco archivos hermanos, más la salida de consola).
- `requirements.txt`, nuevo, en la raíz: pandas para la cadena; numpy y openpyxl para `scripts/validacion/`. `check_allowlist_paths.py` 1.5→1.6 (`ROOT_FILES_OK` lo suma). `preparar_bundle_dataverse.py` 0.5→0.6 (lo copia a `dataverse/requirements.txt`) y `_meta/dataverse/archivos_publicacion.txt` lo lista (96→97 archivos).
- `README.md`: sección nueva “Cómo reproducir el dataset”, con el comando exacto de las nueve etapas, todos desde la raíz, y una comprobación de los diez CSV contra el sello. `_meta/dataverse/README.md`: “Reproducing the dataset” reescrita con los mismos comandos; ya no dice que cada etapa corre con rutas por defecto.
- `MAPA.md`, `CODEBOOK.md` §12 y `scripts/pipeline/README.md`: el catálogo deja de figurar como opcional para `detectar_paginas.py` y el orden catálogo, mapa, cruce queda fijo. `CODEBOOK.md` 4.0→4.1: §11 punto 7 describe cómo quedan afuera los tomos 335 y 336 (texto de referencia, al que remite el README).
- Sin cambios en parser, derivers, outputs canónicos, golden ni manifest. Sin regolden. El manifest sigue declarando `detectar_paginas.py` 1.01 hasta el próximo sello.

## H231 (2026-12-05)

- `scripts/tests/check_documentacion.py` v0.2, nuevo (solo lectura): candado que compara README, CODEBOOK, MAPA y el README de Dataverse con los CSV canónicos. Siete chequeos: tablas y cifras en línea del CODEBOOK (vía `actualizar_codebook.py`), variables declaradas, documentadas y con su tipo, versiones de scripts, copias denormalizadas, cifras declaradas, cobertura de cifras sin declarar y valores fuera de universo. Sobre v45.0: 305 cifras declaradas, 286 coinciden, 19 discrepancias conocidas más una de tipo (M78), 0 cifras sin declarar.
- `_meta/documentacion/`, nuevo: `variables.csv` (114 columnas con archivo de origen y universo), `cifras_documentadas.csv` (143 filas; dice dónde está cada cifra, no la guarda) y `versiones_historicas.csv` (21 menciones de versiones viejas que son históricas a propósito).
- `correr_pipeline.py` 1.1→1.2 (MINOR): (1) el candado corre después del manifest; en `--regolden` un fallo frena la corrida con el golden y el sello ya hechos, en la corrida normal solo informa; (2) el corpus-drift pasa de abort a alerta, al inicio y al final de la corrida; `--ignorar-corpus-drift` queda sin efecto.
- `scripts/auxiliares/actualizar_codebook.py` 0.1→0.2: las cifras en línea del diccionario se miden en el archivo de la sección donde está documentada la variable, o en el de origen si la columna es una copia; antes, en el primer archivo por orden alfabético que tuviera la columna. Sobre v45.0 el resultado no cambia (`--check` CLEAN).
- `README.md` y `MAPA.md`: versión del orquestador (1.2) y descripción del corpus-drift como alerta y del candado. Sin cambios en las cifras: las discrepancias quedan registradas en M78.
- `DEUDA_TECNICA.md`: M78 nuevo.
- Sin cambios en parser, derivers, outputs canónicos, golden ni manifest. Sin regolden.

## H229 (2026-11-23)

- `parser.py` v44.1→45.0 (MAJOR, cambia el schema de `csjn_casos_votos.csv`): B193, votos firmados por varios jueces, opción C por decisión del operador. `detectar_votos_disidencias` registra un marcador por cada juez nombrado en el header lógico del voto (`_header_logico`, `jueces_en_voto_header`); `extraer_textos_votos` da el mismo texto a todos los firmantes; columna nueva `voto_firmantes` al final (jueces del header en el orden impreso, " | "; vacía sin `texto_voto`).
- `extraer_normas.py` v1.1→1.2: el ámbito `voto` cuenta cada voto una vez por (caso, `voto_firmantes`). Exige votos.csv de parser ≥ 45.0.
- `validar_m68.py` v0.1→0.2: modo `--por-juez` (rótulo del `texto_voto` contra `posicion`, fila por fila). Línea de base nueva `output/validacion/m68_por_juez_baseline.csv`, 36 filas en 25 fallos.
- Flip-set sellado contra v44.1, 0 celdas fuera del set: `csjn_casos_votos.csv` 28.080 filas, 19→20 columnas, 950 filas en 761 fallos ganan `texto_voto`, `wc_voto`, `tipo_voto_sep` y `fragmenta_ratio`, 2 filas cambian `posicion`; `csjn_casos.csv` 2 celdas de `posiciones` (330_p4399 Highton de Nolasco, 344_p2441 Lorenzetti), leídas en el tomo; `csjn_casos_normas.csv` 1 celda (329_p5157); textos, zonas, editorial, epílogo, partes, materia y recursos byte-idénticos.
- Posiciones propias sin texto 1004→57. `voto_firmantes`: 3808 filas, 2860 votos distintos.
- Candados: M68 por fallo 11 = 11, M55 5 = 5, sin altas.
- `CODEBOOK.md` 3.2→4.0 (cambio de schema): `voto_firmantes`, `texto_voto` (recorte a 5000 caracteres, que no estaba documentado), `wc_voto`, `wc_votos`, `tipo_voto_sep`, límites 12 y 18. README y README de Dataverse.
- `DEUDA_TECNICA.md`: B193 cerrado; B198 y M71 nuevos; constancias en B188, M68 y M67 (decisión del operador sobre el disidente parcial).
- Golden + `_manifest.json`: PENDIENTES de regolden en disco local del operador (`correr_pipeline.py --consciente --ignorar-corpus-drift` y después `--regolden`); sha esperados: casos fc9b06a3ed05…, textos 00f42ea1dba9… (sin cambio), votos f88f9eaddc25…, zonas c3d7d6d7e055… (sin cambio), editorial 30a6da652e3a… (sin cambio), normas f432251cdc37….
- Regolden HECHO por el operador en disco local (2026-11-23): los 6 sha reproducidos, golden == producción, `_manifest.json` re-sellado con 65 artefactos [CLEAN]; M68 por fallo 11 PASS, M68 por juez 36 PASS, M55 5.

## H228 (2026-11-22)

- `_meta/jueces/jueces_csjn.csv`: 92 → 110 filas (11 commits de dato). Raya en el apellido de García Mansilla (B194); forma apellido-nombre para Tyden, Sánchez, Borinsky, Alcalá, Andalaf Casiello y Rabbi-Baldi (B187); variantes de Petrone y Poclava Lafuente; variantes de nombre tomadas de erratas o formas únicas del tomo, cada una con su testigo: "Carlos Maqueda" (anclada a la raya), "Lorenzett." (B182), "Rosatti Horacio" (única aparición), "Borinski"; 18 conjueces nuevos, tres de ellos (Bertuzzi, Bruglia, Medina) con el patrón anclado a la raya.
- `parser.py` v44.0→44.1 (MINOR): `_RE_FIRMANTE_INTERCALADO` en `parse_firma`, el calificador no se asigna al juez anterior si en medio hay un firmante que la tabla no lee (B195); `RE_CALIFICADOR_FIRMA` lee "(su voto)" a secas (B185). Las dos son guardas con flip-set vacío sobre la tabla nueva.
- Flip-set sellado 29 fallos, 0 fuera del set (12 brazos de `parser.main()` real, uno por grupo de la tabla); 343_p1457 idéntico. Adjudicación leída en el tomo y contrastada con sjconsulta (31 fallos, 0 contradicciones).
- Corrida en el clon (sin regolden): `csjn_casos.csv` 5894 filas, 140 celdas en 29 fallos; `csjn_casos_votos.csv` 28.044→28.080; `csjn_casos_zonas.csv` 138.591→138.597; `csjn_casos_textos.csv` 3 celdas `firma_raw`; `csjn_casos_editorial.csv` byte-idéntico. vp fallos 3529/1125/765/305/8 → 3529/1124/764/307/8. Derivados: `csjn_casos_normas.csv` 13.958→13.959; epílogo, partes, materia y recursos idénticos.
- Candados: M68 13→11, M55 9→5, sin altas.
- Golden + `_manifest.json`: PENDIENTES de regolden en disco local del operador (`correr_pipeline.py --consciente` / `--regolden`); sha esperados: casos d2f86f697086…, textos 00f42ea1dba9…, votos a88a87184f5b…, zonas c3d7d6d7e055…, editorial 30a6da652e3a…, normas e5a02f34cf86….
- Documentación H228: `CODEBOOK.md` 3.2 (cifras sobre v44.1, límite 19 reescrito); `README.md` y `_meta/dataverse/README.md`; DEUDA (B182, B185, B187, B194 y B195 cerrados; constancias en B179, B188, M68 y M69); BITACORA H228.

## H227 (2026-11-22)

- `parser.py` v43.3→44.0 (N3 de la auditoría FABLE-03, MAJOR, cambia el universo de fallos): `clasificar_tipo_entrada` recibe `nombres_indice`; la nota "(*) Sentencia del … Ver …" deja de ser señal suficiente de `sumario_con_link` cuando el bloque trae un fallo impreso propio de la entrada (`_fallo_propio_en_bloque`: apertura + firma + carátula del fallo que coincide con una del índice, `_caratula_fallo_impreso`). Flip-set sellado 29 (14 fallos de la propia entrada, 15 de una de dos carátulas), 0 fuera del set; los 4 fallos sin fila en el catálogo (346_p542, 347_p1763, 345_p204) quedan como estaban.
- Corrida en el clon (sin regolden): `csjn_casos.csv` 5894 filas, `tipo_entrada` fallo 5703→5732, sumario_con_link 157→128; `csjn_casos_votos.csv` 27.938→28.044; `csjn_casos_textos.csv` y `csjn_casos_zonas.csv` (138.062→138.591 segmentos) solo esas 29 entradas; `csjn_casos_editorial.csv` byte-idéntico. Derivados, solo esas 29: epílogo 5703→5732, normas 13.911→13.958 (19 casos), partes, materia y recursos (28) recalculados.
- Golden + `_manifest.json`: PENDIENTES de regolden en disco local del operador (`correr_pipeline.py --consciente` / `--regolden`).
- Documentación H227: `CODEBOOK.md` 3.1 (cifras sobre v44.0, notas de `is_full_bench`, votos conjuntos, κ sobre intersección de jueces, límites 16-19); `README.md` y `_meta/dataverse/README.md` al día con v44.0; DEUDA (B191 cerrado, B192-B197 y M69 nuevos); BITACORA H227.
- `scripts/auxiliares/actualizar_codebook.py` v0.1 (nuevo): recalcula desde `output/parser/` las cifras tabulares del CODEBOOK (tabla de archivos, tablas de §8, cifras en línea del diccionario, versión del parser); `--check` sale con 1 si no coinciden. Va en el cierre de todo ciclo que cambie outputs, después del regolden. `CODEBOOK.md` 3.1: barrido de cifras en prosa que el script no cubre (`tribunal_origen`, `is_originaria`, `es_queja`, `apertura_tipo`, `is_merit_decision`, invariante de inadmisibilidad, `materia`, normas, `tipo_voto_sep`).

## H226 (2026-11-22)

- `parser.py` v43.1→43.2 (U2, B184): `detectar_votos_disidencias` pasa el header acumulado por `_unhyphenate` antes de `detectar_juez_en_voto_header`. 2 casos (344_p1444, 342_p2344); flip-set sellado 2, 0 fuera del set.
- `parser.py` v43.2→43.3 (U3, B180 (b), MINOR por decisión del operador): `_subir_posiciones_desde_headers` sube SOLO jueces sin calificador a la posición del marcador de header, con cuatro guardas (header posterior al dispositivo, juez en la firma, texto no vacío, ningún otro panel firmado entre dispositivo y header); el marcador conserva "disidencia parcial"; regla de `voting_pattern` extraída a `_voting_pattern_de_jueces` (parse_firma + paso nuevo); predicado de panel extraído a `_parsea_panel` (panel_cprima + guarda 4, no-op demostrado). 11 posiciones en 10 fallos; flip-set sellado 11/10, 0 fuera del set.
- `scripts/validacion/validar_m68.py` v0.1 (nuevo, M68): invariante header × `posiciones` sobre canónicos, con `--baseline`; baseline `output/validacion/m68_pool_baseline.csv` (13 fallos en v43.3, los 13 con ticket).
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta); 10 celdas `posiciones` + 7 `voting_pattern` (U3). vp fallos 3513/758/1120/304/8 → 3507/762/1121/305/8.
- `output/parser/csjn_casos_votos.csv`: 27.938 filas (sin delta); 8 celdas (U2) + 11 `posicion` y 26 `voting_pattern` (U3). Conteos de `posicion`: mayoría 24.107→24.096, según su voto 1571→1579, en disidencia 2023→2026, parcial 237.
- `csjn_casos_textos.csv`, `csjn_casos_zonas.csv`, `csjn_casos_editorial.csv`: byte-idénticos. Derivados: sin medir en el clon (se adjudican en el regolden).
- `CODEBOOK.md`: fuente de `posicion`/`posiciones` (firma completada por el header desde v43.3) y conteos v43.3.
- Golden + `_manifest.json`: PENDIENTES de regolden en disco local del operador (`correr_pipeline.py --consciente` / `--regolden`); sha de los CSV del clon v43.3: casos 727b507d4584…, votos a0b045517ed1…, textos 887826273b1f…, zonas 491721775bd2…, editorial 30a6da652e3a….

## H225 (2026-11-22)

- `parser.py` v42.3→43.0 (U1, B177, MAJOR, vocabulario de `posicion`): `parse_firma` lee el grupo 2 de `RE_CALIFICADOR_FIRMA` y publica "en disidencia parcial"; `has_disid` pasa a `startswith("en disidencia")`. 237 posiciones en 152 fallos; `voting_pattern` y `n_disidencias` sin movimiento. Solo vía firma; headers para B180 (b).
- `parser.py` v43.0→43.1 (U2, B178): "por su voto" → "según su voto" en `parse_firma`. 8 posiciones en 5 fallos; `voting_pattern` sin movimiento.
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta); 157 celdas `posiciones` (152 U1 + 5 U2). vp sin cambio (3513 / 758 / 1120 / 304 / 8).
- `output/parser/csjn_casos_votos.csv`: 27.938 filas (sin delta); 245 celdas `posicion` (237 U1 + 8 U2). Conteos: mayoría 24.107, según su voto 1563→1571, en disidencia 2260→2023, en disidencia parcial 0→237.
- `csjn_casos_textos.csv`, `csjn_casos_zonas.csv`, `csjn_casos_editorial.csv` y los 5 derivados: byte-idénticos.
- Golden + `_manifest.json`: re-sellados en disco local del operador (v43.1; casos sha f3b470ffc570…, votos 62d5292ff197…), invariante golden==producción [CLEAN], manifest [CLEAN] 65.
- `CODEBOOK.md`: vocabulario de `posiciones` y tabla de `posicion` (la tabla vigente estaba desactualizada respecto de v42.3).
- `scripts/diagnostico/H225/` (gitignoreado, entregado como archivos): `harness_ab.py` (de H223, sin cambios), `superficie_u1_b177.py`, `superficie_u2_b178.py`, `parche_u1.py`, `parche_u2.py`, superficies y flip-sets CSV, `INFORME_H225.md`.

## H223 (2026-11-21)

- `parser.py` v42.1→42.2 (U1, B019): `_es_continuacion_firma(lines, k)` aplicado una vez en `procesar_archivo` sobre el fin de `detectar_fin_real` (un renglón, sin pasar el techo); techo extraído verbatim a `_limite_adelante_fin_real`. 40 casos: `linea_fin_real` +1; `n_jueces` +1 en 38; `voting_pattern` 338_p1060 unanime→segun_su_voto; `is_full_bench` en 16 (aritmética). 0 fuera del set.
- `parser.py` v42.2→42.3 (U2, B181): `RE_CALIFICADOR_FIRMA` admite `(su|mi)` y puntuación antes del cierre; `_normalizar_ventana_calificador` (`_unhyphenate` + borrado de U+00AD pegado) solo sobre la ventana del calificador de `parse_firma`. 12 casos: `posiciones` 12, `voting_pattern` 5 (329_p500, 329_p928, 331_p866, 334_p35, 343_p1800). 0 fuera del set. `firma_raw` sin cambio.
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta); 52 filas movidas (40 U1 + 12 U2). vp unánime 3519→3513, según su voto 755→758, disidencia 1117→1120.
- `output/parser/csjn_casos_votos.csv`: 27.900 → 27.938 filas (+38, U1).
- `output/parser/csjn_casos_textos.csv`: 38 `firma_raw` (U1). `csjn_casos_zonas.csv`: 40 casos (U1). `csjn_casos_editorial.csv`: sin cambio.
- Golden + `_manifest.json`: re-sello pendiente en disco local del operador (`correr_pipeline.py --consciente` / `--regolden`); los derivers se re-corren en esa corrida.
- `scripts/diagnostico/H223/` (gitignoreado, entregado como archivos): `harness_ab.py`, `superficie_u1_b019.py`, `superficie_u2_b181.py`, `parche_u1.py`, `parche_u2.py` (descartado), `parche_u2b.py`, flip-sets, baselines, `informe_u1.md`, `informe_u2.md`, `adjudicacion_u{1,2}.csv`.

## H219 (2026-07-27)

- `parser.py` v42.0→42.1: `extraer_caratula_v1` cierra por CLASE PAR de la comilla de apertura + guard de captura no vacía + fallback `_extraer_caratula_v1_legado` (comportamiento viejo verbatim) + `_acotar_primera_causa` gateada (acumulados → causa líder). 73 casos (58 reparaciones + 15 Z).
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta); 73 celdas `case_name_cuerpo` + 15 `case_name_cuerpo_fuente` (fallback→v1 ×9, vacio→v1 ×6). Conteo fuente: 3821/1151/922.
- `output/parser/csjn_casos_{materia,normas,partes}.csv`: re-derivados (la concatenación carátula gana contenido, ⊆73): materia 77,7% · partes recurrente_ok 3899 (+62 vía carátula) · normas carátula 396 pares.
- `scripts/tests/golden/csjn_casos.csv` + `output/parser/_manifest.json`: re-sellados (casos sha 59f2c479…; los otros 4 CSV byte-idénticos al sello H218).

## H218 (2026-07-26)

- `parser.py` v41.0 → **v42.0** (MAJOR): elimina el fallback `or case_name_cuerpo_legacy` de `case_name_cuerpo`; agrega la columna `case_name_cuerpo_fuente` ∈ {v1, fallback, vacio}. Schema de `csjn_casos.csv` 39 → 40 columnas.
- `output/parser/csjn_casos.csv`: 5894 filas, 40 columnas. `case_name_cuerpo` vaciada en 1160 (rama fallback real). 0 diffs en las otras 38 columnas viejas.
- `output/parser/csjn_casos_normas.csv`: 13.926 → 13.908 filas (−18 pares, todos `ambito=caratula`).
- `output/parser/csjn_casos_materia.csv`: 87 filas cambian (61 reparaciones, 4 costos declarados). Cobertura 78,5% → 77,5%.
- `output/parser/csjn_casos_partes.csv`: 1 fila (347_p357 pierde `recurrente`).
- `textos` / `votos` / `zonas` / `editorial` / `epilogo` / `recursos`: byte-idénticos.
- Clave n300 byte-idéntica; blind vigente.

## H217 (2026-07-26)

- parser.py: v39.0 -> v41.0 (dos MAJOR). v40.0: dedup por NOMBRE en parse_firma (B168; flags desde lista final). v41.0: peek de wrap en headers de voto/disidencia (B168-E; helper _hdr_tipo_wrap en colector, detectar_votos y zonificador; residual 329_p5741 documentado).
- output/parser/csjn_casos.csv: 5894 filas; flips {329_p2063} (n_jueces 4->2, n_titulares, jueces) + {20 clase E} (n_disidencias +1; wc_mayoria/wc_votos en 11).
- output/parser/csjn_casos_votos.csv: 27.902 -> 27.900 (-2 filas dup de 2063); texto_voto re-particionado en los 20 (disidencias recuperadas).
- output/parser/csjn_casos_zonas.csv: 138.036 -> 138.048 (+12, splits voto_separado en los 20).
- output/parser/csjn_casos_normas.csv: 13.926 pares; ripple adjudicado 8 casos = {2063} + 7 de los 20.
- csjn_casos_textos.csv y csjn_casos_editorial.csv: byte-idénticos (blind por construcción).
- DEUDA_TECNICA.md: B173 nueva (329_p2063 mal localizado — bloque = cola de Rusillo/329_p2062; parking); B168 cerrado salvo 5741.

## H216 (2026-07-26)

- `parser.py` v38.0→v39.0 (MAJOR): RE_VOTO_HDR/RE_DISID_HDR ensanchadas (orden verbal-primero, «Voto Concurrente», femenino Vicepresidenta/Presidenta, OCR «de el», «Ampliación de Fundamentos» lado voto; clase E wrap fuera por diseño) + RE_CALIFICADOR_FIRMA local + rama calificador ampliación→«según su voto» en parse_firma. 40 casos + 1 costo aceptado (343_p1457, testigo B166(d)).
- `_meta/jueces/jueces_csjn.csv`: +1 fila (Antelo, conjuez, extracto 345_p869). 2 casos afectados.
- `output/parser/csjn_casos.csv`: 5894 filas (flips ⊆ 42: nsv/nd/n_jueces/posiciones/voting_pattern; decisión solo 1457).
- `output/parser/csjn_casos_votos.csv`: 27.916→27.902 (−16 dup +2 Antelo).
- `output/parser/csjn_casos_{textos,zonas}.csv`: cambios ⊆ flip-set; editorial byte-idéntico.
- Golden re-congelado (4 CSV) · manifest re-sellado [CLEAN] 65 · blind n300 byte-idéntica.


## H211 (2026-07-15)

- `parser.py`: v37.0→**v38.0** (MAJOR de schema de textos.csv, M58 paso 1) — exporta `dictamen_text` como 4ª columna de texto (join de `lineas_dictamen`, convención de `extraer_considerando`, sin des-guionado); clave en dict del caso + stub; columna al final. 3.434 casos con texto (== `dictamen_presente`, cruce exacto). Los otros 4 CSV byte-idénticos (candados C1/C2/C3 post-hoc PASS; ver BITACORA por los incidentes de orden).
- `extraer_normas.py`: v1.0→**v1.1** (M58 paso 2 / M59 paso 2 parcial) — 5º ámbito `dictamen` (exige parser ≥38.0), al final de AMBITOS; subset sin dictamen byte-idéntico al sellado H209/H211 (candado N1 PASS).
- `derivar_materia.py`: v4.0→**v4.1** (MINOR, M58 paso 2) — tier `lectura_dictamen` (`clasificar_dictamen`): solo residuo sin_ancla, canales norma+kw, gates norma-fuerte / kw≥2 / empate→None; `materia_fuente` con procedencia `dictamen:*`. Ejecuta la reserva M49.
- `output/parser/csjn_casos_textos.csv`: 5.894 filas (+1 columna); sha `dc724eeb…`→`35dbbdda…`; **62,39 MB (aviso GitHub >50 MB — git-lfs a decidir)**.
- `output/parser/csjn_casos_normas.csv`: 7.696→**13.902** filas (+6.206 ámbito dictamen; 2.056 normas distintas); sha `8e838c49…`→`a046095d…`.
- `output/parser/csjn_casos_materia.csv`: 5.894 filas (sin delta de filas); **77 altas** sin_ancla→lectura_dictamen (candado M1: 0 clasificados tocados, conflicto 57 intacto); cobertura 77,0%→**78,5%**; sha `607793de…`→`92630d63…`. Muestra 25 adjudicada por el operador: 24 TP / 1 FP (329_p5108, canal norma, documentado sin parche).
- Golden de textos re-congelado; `_manifest.json` re-sellado **[CLEAN] 65** (dos re-sellos: post paso 1 y post paso 2).
- Corrección de constancia git: commit `15e415f` (paso 2 parcial) tiene mensaje falso — declara v4.1/candados/muestra que no habían ocurrido; detalle y remedio en BITACORA H211, incidente (c). Nuevas entradas DEUDA: M61 (Digesto DJA como prior) y M62 (candados como gate del orquestador).

## H210 (2026-07-15)

- `derivar_materia.py` v3.3→**4.0** (MAJOR, M49): rename semántico de `materia_capa` — `capa1`→`lectura_tribunal` · `capa1_refinado`→`lectura_tribunal_refinada` · `capa2`→`lectura_texto` · `pendiente_capa2`→`sin_clasificar`; terminales (originaria/sui_generis/residual/no_aplica) y `materia_fuente` intactos; `MAPEO_M49` como contrato importable (lo consume `verificar_m49.py`, scratch H210/); nomenclatura interna TIER 1/3 → router de partes / motor de co-ocurrencia (solo comentarios).
- `output/parser/csjn_casos_materia.csv`: 5894 filas (sin delta); SOLO la columna `materia_capa` cambia, mapeada 1:1 (candado `verificar_m49` [OK]: cross-tab exacta, 0 pares fuera); sha `89eb50fe…`→`607793de53ed…`.
- Resto de la cadena byte-idéntico (parser v37.0 sin cambio); `_manifest.json` re-sellado **[CLEAN] 65**.
- Retroactivo (Tarea 0, ver BITACORA H209/H210): backlog git H207–H209 commiteado y pusheado en esta sesión — incluye `parser.py` v37.0 (H207), `extraer_normas.py` v1.0 + `csjn_casos_normas.csv` (H209).

## H209 (2026-07-15)

- `extraer_normas.py`: v0.2→v1.0 — promoción a etapa canónica (`scripts/pipeline/`); 4 ámbitos (caratula, considerando, dispositivo, voto); emite `csjn_casos_normas.csv`.
- `derivar_materia.py`: v3.2→v3.3 — refactor byte-idéntico; consume sidecar de normas (`ambito=considerando`) en lugar de correr RE_LEY. 0 casos afectados (candado sha idéntico).
- `correr_pipeline.py`: v1.0→v1.1 — etapa extraer_normas en la secuencia de derivers, antes de materia.
- `generar_manifiesto.py`: v1.8→v1.9 — sella 10 CSV canónicos (9→10).
- `MAPA.md`: DAG + orden topológico + tabla de dependencias actualizados (M59).
- `output/parser/csjn_casos_normas.csv`: NUEVO — [VERIFICAR n filas].
- `output/parser/csjn_casos_materia.csv`: re-derivado byte-idéntico (0 delta).
- `output/parser/_manifest.json`: re-sellado [CLEAN] 65.


## H207 (2026-07-14)

- `parser.py` v36.0→**37.0** (MAJOR): peek de wrap en las perf-variantes del RESOLUTOR — `_barrer` computa `cola_wrap = bloque[k+1].strip()` (espejo verbatim del zonificador) y la pasa a `es_candidato`; los 4 `_cand_*` +1 parámetro (t2/t4 lo ignoran; estructural/t3b lo forwardean a `detectar_apertura_dispositivo`). Cierra el residual H194. Flip-set sellado 4 = 4 TP (344_p575, 340_p1940, 347_p2160 texto-coincidente + 344_p2779 recuperación sin_dispositivo→desestima). Espec `scripts/diagnostico/H207/poc_b166_b1a_peek.py` v0.2.
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta); 5 celdas cambian ⊆{4} (wc_considerando ×4 + outcome 2779).
- `output/parser/csjn_casos_textos.csv`: 5894 filas (sin delta); por_ello_text/considerando_text cambian SOLO en {4}.
- `output/parser/csjn_casos_votos.csv`: 27.916 filas (identidad intacta); denormalizado outcome en 4 filas de 344_p2779.
- `output/parser/csjn_casos_zonas.csv` y `csjn_casos_editorial.csv`: byte-idénticos.
- `output/parser/csjn_casos_recursos.csv`: re-derivado (consume el pe nuevo de 2779) — sha 433006ff0f68….
- Golden re-congelado; `_manifest.json` re-sellado [CLEAN] 64 (casos 19028de5412d… / textos dc724eebd435… / votos b64f241085fe…).

## H205 (2026-07-14)

- `parser.py`: v35.0 → **v36.0** (MAJOR) — B166 (c) fix: consumidor `panel_cprima` (panel por evidencia de zonas, predicado verbatim PoC H204) cableado antes de collect(pick+1)/A001; sin candidata → comportamiento v35.0 verbatim. 34 casos afectados (31 TP + 3 costos B169).
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta) — columnas de panel en {34}.
- `output/parser/csjn_casos_textos.csv`: 5894 filas (sin delta) — firma_raw en {34}.
- `output/parser/csjn_casos_votos.csv`: 27.850 → **27.916** filas (+66).
- `output/parser/csjn_casos_zonas.csv` / `csjn_casos_editorial.csv` / `csjn_casos_recursos.csv`: byte-idénticos.
- `output/parser/_manifest.json`: re-sellado [CLEAN] 64 (v36.0).
- `scripts/tests/golden/`: re-congelado (casos/textos/votos).
- `scripts/diagnostico/H205/`: `poc_b166_c_replica.py` v0.1 · `adjudicar_h205.py` v0.1 (nuevos, no canónicos).

## H203 (2026-07-13)

- `parser.py` v34.0→35.0 (MAJOR): nueva variante T1 incondicional `en_orden_expuesto` en RE_DISPOSITIVO_VARIANTES (B166 fix parcial, componente vocabulario). Flip-set corpus-wide: 1 caso (344_p1102).
- `output/parser/csjn_casos.csv`: 5894 filas; 11 columnas de 344_p1102 (outcome hace_lugar, vp mixed, panel 5, is_merit 1).
- `output/parser/csjn_casos_textos.csv`: 5894 filas; por_ello_text/firma_raw/considerando_text de 344_p1102 (considerando descontaminado −95 wc).
- `output/parser/csjn_casos_votos.csv`: 27.846→27.850 (+4, panel de 344_p1102).
- `output/parser/csjn_casos_zonas.csv`: 137.988→137.990 (+2, dispositivos de mayoría y voto Rosatti en 344_p1102).
- `output/parser/csjn_casos_recursos.csv`: re-derivado (universo mérito 2969→2970).
- Golden re-congelado + `_manifest.json` re-sellado [CLEAN] 64. Gate M55: pool 45.


## H202 (2026-07-12)

- `_meta/jueces/jueces_csjn.csv`: 87→91 (B154-bis: +4 conjueces saga art. 110 con alternación invertida; ensanches invertidos García Lema/Méndez/Montesi/Leal de Ibarra). Ciclo de DATO — parser v34.0 sin cambio de código.
- `scripts/validacion/check_m55_quorum.py`: nuevo, v0.1 (M55 invariante de quórum; baseline en output/validacion/).
- `output/parser/csjn_casos.csv`: 5894 filas; panel/voting_pattern flipean en {342_p1847, 344_p2752, 344_p3070}; 0 flips outcome.
- `output/parser/csjn_casos_votos.csv`: 27.846 filas (+12).
- `output/parser/csjn_casos_zonas.csv`: 137.988 segmentos (+9: 3 TP testigos + 3 FP letrado-Rivera(h) con constancia).
- `output/parser/csjn_casos_textos.csv`: firma_raw reconstruido en los 3 testigos; clave n300 byte-idéntica.

## H201 — B147/D2: guard-con-fallback en Pista 1 de detectar_fin_real (parser v34.0, MAJOR) (2026-07-12)

- `scripts/pipeline/parser.py` 33.0→34.0: Pista 1 de `detectar_fin_real` prefiere el primer match del token CON forma de carátula (`_es_caratula_v2` ∧ no-firma incondicional) y hace fallback al primer match a secas si ningún candidato tiene forma (comportamiento v33.0 intacto en ese caso). Flip-set 50 casos, 50/50 TP-o-mejora; B018 comp. 2 cerrado en ambos lados.
- `output/parser/csjn_casos.csv`: 5894 filas (50 con linea_fin_real/status y metadata derivada actualizadas; 333_p1442 sumario_editorial→fallo).
- `output/parser/csjn_casos_votos.csv`: 27.818→27.834 filas (+16: paneles recuperados en 5 casos).
- `output/parser/csjn_casos_zonas.csv`: 137.905→137.979 segmentos (+74).
- `output/parser/csjn_casos_textos.csv`: 6 filas (considerando/por_ello/firma_raw destapados).
- Sidecars re-derivados sin cambio de versión: epilogo/partes/materia/recursos (partes recurrente_ok 3885→3897; mérito 90,6%).
- Golden re-congelado; `_manifest.json` re-sellado [CLEAN] 64, procedencia v34.0.

## H200 (2026-07-12)

- `scripts/pipeline/parser.py` v32.1→**33.0** (MAJOR, B147/D1): guards de forma en los tiers exact/prefix de `refinar_inicio_por_titulo` — `_es_caratula_v2` (caps-ratio ∨ conector c//s//V.) + rechazo de firma; fall-through a 5b/T4/vistos/catalogo sin cambio. Flip-set 93 casos (espec = `poc_b147_d1_v03.py` VERBATIM).
- `output/parser/csjn_casos.csv`: 5894 filas (sin delta) — `linea_inicio` en 93 casos; 2 flips de outcome adjudicados TP (329_p4815 otro→rechaza; 345_p715 →sumario_editorial).
- `output/parser/csjn_casos_zonas.csv`: 137.979→**137.905** (−74, merges de segmentos en el flip-set).
- `output/parser/csjn_casos_textos.csv`: 13 casos (considerando/por_ello descontaminados).
- `output/parser/csjn_casos_votos.csv`: 27.818 (identidad intacta; denormalizadas en 44 casos del set).
- Derivers re-corridos (epilogo/partes/materia/recursos, sin cambio de versión); golden congelado; `_manifest.json` re-sellado [CLEAN] 64; `scripts/validacion/M20_clave_parser_n300.csv` regenerada (1 caso ⊆ flip-set, adjudicado).

## H198 (2026-07-12)

- `parser.py`: v32.0→32.1 (MINOR, M52) — prefiltro de literales obligatorios para JUECES_CONOCIDOS (helper `hay_juez_conocido`, literales derivados del árbol de parseo del mismo CSV; 6 sitios de existencia pura reemplazados, 3 de extracción intactos). Salida byte-idéntica verificada por triple vía (sha 5/5, gate [CLEAN], invariante c); etapa parser ~208→107,8 s.
- Outputs canónicos, golden y manifest: sin cambio (sha del sello H197 intactos).
- Housekeeping: `parser_v27.1_bak.py` movido de `scripts/pipeline/` a `archivo/`; scratch H195/ unificado en `scripts/diagnostico/H196/`.

## H197 (2026-07-12)

- `parser.py` v31.0→32.0 (MAJOR, B162): `{en_consecuencia, atento_a}` movidas de `RE_DISPOSITIVO_VARIANTES` a `RE_DISPOSITIVO_VARIANTES_ZONIF_PERF` — perf-gated (RE_PERF en cola+wrap) SOLO en el zonificador (`detectar_apertura_dispositivo` +kwarg `zonif=False`, único call-site `zonif=True`); resolutor incondicional. 423 casos con zonas descontaminadas; 0 flips de decisión. Absorbe M53(b): header del módulo reescrito (estaba en «v17 beta»).
- `output/parser/csjn_casos.csv`: 5894 filas — word_count/wc_mayoria corregidos en 17 casos (bleed excluido vía residuo).
- `output/parser/csjn_casos_votos.csv`: 27.818 filas — solo wc_mayoria denormalizada en los mismos 17.
- `output/parser/csjn_casos_zonas.csv`: 138.078→137.979 (−99; merge de segmentos dispositivo espurios).
- `csjn_casos_textos.csv` / `csjn_casos_editorial.csv` / `csjn_casos_recursos.csv`: byte-idénticos.
- golden re-congelado + `_manifest.json` re-sellado [CLEAN] 64.

## H196 (2026-07-12)

- `parser.py` 30.0 → 31.0 (MAJOR): `RE_DICT_HDR` pasa de prefijo-abierto a forma-título laxa (B159 clase B). Mata 15 FP narrativos corpus-wide (wrap OCR + re.I); 7 casos descontaminados, 0 flips de outcome, radio fin_real vacío (medido). re.I se conserva (títulos en versalitas-OCR de 336.1).
- `output/parser/csjn_casos_zonas.csv`: 138.037 → 138.078 segmentos (+41).
- `csjn_casos.csv` / `csjn_casos_textos.csv` / `csjn_casos_votos.csv`: mismas filas (5894 / 5894 / 27.818), celdas cambiadas ⊆ {334_p109, 337_p166, 337_p1006, 339_p662, 340_p691, 344_p1952, 344_p2123}.
- Golden re-congelado + `_manifest.json` re-sellado, `--verify` [CLEAN] 64.
- PoCs de la unidad: `scripts/diagnostico/H196/` (poc_b159_superficie v0.1, poc_b159_flipset v0.2 + baselines + extractos de los 7 testigos).
- Housekeeping: `parser_v30.0_bak.py` → `archivo/`.

## H194 (2026-07-12)

- `parser.py` v29.0→**v30.0** (B149 fix A, MAJOR): (A1) herencia del ancla del resolutor — relabel cuerpo→dispositivo desde `por_ello_idx` hasta la primera zona de cierre, guard de alcance zona=='cuerpo' (25 casos; los 7 zona=dictamen → B159, excluidos por diseño); (A2) `RE_DISPOSITIVO_VARIANTES_PERF` — 2 anclas T1 condicionales-a-performativo (`en_virtud_perf` = B067 resucitada perf-gated, 16 TP; `que_de_conf_perf`, 1 TP), `detectar_apertura_dispositivo` +1 arg opcional `cola_wrap`, peek de wrap solo en el zonificador. «Por lo tanto» descartada con constancia. 41 casos de zonas + 3 de outcome/is_merit afectados.
- `output/parser/csjn_casos_zonas.csv`: 137999→**138037** filas (Δ+38; +46 tramos dispositivo en 41 casos).
- `output/parser/csjn_casos.csv`: 3 casos recuperan outcome (341_p739 otro + is_merit 0→1 · 344_p776 competencia · 348_p443 rechaza); sin_dispositivo 27→24; mérito 2967→2968.
- `output/parser/csjn_casos_textos.csv`: 3 filas (considerando/por_ello de los mismos 3). Candado blind [CLEAN].
- `output/parser/csjn_casos_votos.csv`: denormalización de outcome/is_merit en las filas de los 3 casos (identidad intacta, 27818).
- `output/parser/csjn_casos_recursos.csv`: re-derivado (ripple del outcome nuevo). materia/epilogo/partes byte-idénticos.
- Golden re-congelado + `_manifest.json` re-sellado [CLEAN] 64.
- Diagnóstico (no pipeline): `scripts/diagnostico/H194/` — `poc_b148_clasificar_d.py` v0.2, `poc_b149_anclas.py` v0.1, `diff_zonas_b149.py` v0.1, baselines/postfix; `scripts/diagnostico/H192/poc_b148_cardinalidad.py` v0.1→v0.2 (doble vista).

## H193 (2026-07-12)

- `parser.py` v28.0→v29.0: B148 fix A — guards en `linea_es_firma_de_juez` (RE_ATRIBUCION_SUMARIO + _firma_nucleo con juez-sobrevive + _firma_residuo_es_prosa). Flip-set sellado 3799 líneas / 1303 casos; espec = poc_b148_flipset v0.3 verbatim.
- `output/parser/csjn_casos.csv`: 5894 filas (94 casos con wc_* descontaminados; 0 flips de decisión).
- `output/parser/csjn_casos_zonas.csv`: 137999 filas (−649; 552 casos re-zonificados, todos ⊆ flipset).
- `output/parser/csjn_casos_textos.csv`: 2 filas (considerando 340_p204/340_p345 descontaminados).
- `output/parser/csjn_casos_votos.csv`: 27818 filas (Δ 0; solo wc_mayoria denormalizado).
- Derivers re-derivados y re-sellados (epilogo/partes/materia); recursos byte-idéntico. Manifest [CLEAN] 64.

## H192 (2026-07-12)

- `_meta/jueces/jueces_csjn.csv`: 74→87 entradas — B154 CERRADO: +13 conjueces (Müller, Aranguren B.E., Irurzun, Lozano, Boldú, Sánchez A.G., Barreiro, Sotelo de Andreau, Bejas, Candisano Mera, Llorens, Moltini, González R.L.) + 2 ensanches (Leal de Ibarra inicial «M.»; Tazza OCR «Alejando»). Ciclo de DATO: parser v28.0 sin cambio de código.
- `output/parser/csjn_casos.csv`: 5894 filas (sin Δ de filas) — n_jueces/jueces/conocidos/desconocidos/posiciones en 24 casos; 1 flip voting_pattern TP (344_p1557 → mixed).
- `output/parser/csjn_casos_votos.csv`: 27818 filas (+45).
- `output/parser/csjn_casos_zonas.csv`: 138648 filas (+10; 7 casos — 2 TP + 5 FP clase-B148 con constancia, daño canónico cero).
- `output/parser/csjn_casos_textos.csv`: byte-idéntico a H191 (candado blind intacto por construcción).
- Golden re-congelado + `_manifest.json` re-sellado [CLEAN] 64.
- `scripts/diagnostico/H192/`: diff_casos_b154.py · diff_zonas_b154.py (diff alineado por caso_id, reusable en ciclos MAJOR) · poc_b148_cardinalidad.py v0.1 · dump_b148_tramos.py v0.1 (scratch de sesión, no canónico).

## H191 (2026-07-11)

- `scripts/pipeline/parser.py` v27.1→**v28.0** (MAJOR): (i) `JUECES_CONOCIDOS` externalizado a dato — loader `_cargar_jueces_conocidos()` desde `_meta/jueces/jueces_csjn.csv`, fail-fast; (ii) columna `jueces_desconocidos` re-conectada (muerta por construcción desde su creación). 35 casos con panel corregido (+48 jueces, 0 pérdidas) + ripple de frontera TP (firma_raw recuperada en 5 casos).
- `_meta/jueces/jueces_csjn.csv` **NUEVO** (74 entradas: 56 migradas verbatim + 18 nuevas + 2 ensanches; `periodo_*` reservadas → M47). Entra a provenance del manifest.
- `output/parser/csjn_casos.csv` — 5894 filas (columnas jueces/n_jueces/posiciones/n_titulares/voting_pattern/is_full_bench en 35 casos; jueces_desconocidos ahora viva).
- `output/parser/csjn_casos_votos.csv` — 27773 filas (+61).
- `output/parser/csjn_casos_zonas.csv` — 138638 segmentos (+10, re-zonificación por firmas reconocidas).
- `output/parser/csjn_casos_textos.csv` — firma_raw recuperada en 329_p1303/1305/2830/3221/3235.
- Sidecars re-derivados sin cambio de métrica (partes 3886, materia 77,0%, recursos gate 2967).

## H190 (2026-07-11)

- `parser.py` v26.1→**27.1**: B147-1A — `retroceder_frontera` sobre los fines de Pistas 1/3/4 de `detectar_fin_real` (etapas A/B, guards firma-versales/header-voto/nombre-propio/continuación-de-wrap; +1 arg opcional `tokens_nombre_propio`, 1 call-site). ~1830 casos mueven `linea_fin_real`; votos/outcome/is_merit sin cambio. v27.0 intermedio FRENADO en consciente (fragmento de firma wrapeada) — nunca llegó a golden.
- `output/parser/csjn_casos.csv` — 5894 filas (sin Δ de cardinalidad; `linea_fin_real`/`wc_*` movidos).
- `output/parser/csjn_casos_zonas.csv` — 138628 segmentos (Δ −1847).
- `output/parser/csjn_casos_votos.csv` — 27724 filas (sin cambio).
- Sidecars epilogo/partes re-derivados; manifest re-sellado [CLEAN].

## H189 (2026-07-11)

- `construir_catalogo.py`: v1.01→v1.04. B151: `RE_ANCLA_DEG` (2ª pasada de rescate de anclas degradadas por OCR; 10 rescates corpus-wide, 2 páginas recuperadas). M46: merge de `_meta/catalogo_suplemento_editorial.csv` (omisiones del índice oficial); v1.04 = path robusto + aviso obligatorio.
- `_meta/catalogo_suplemento_editorial.csv`: NUEVO — fe de erratas curada del índice (Lombardi 333:1966, Mercante 349:43).
- `output/catalogo/catalogo.csv`: 6145→6149 filas.
- `output/parser/csjn_casos.csv`: 5890→5894 filas (+329_p1484, +329_p2965, +333_p1966, +349_p43; descontaminados 329_p1480/329_p2218/329_p2221/333_p1959/349_p40; flip adjudicado 2221 procedente→desestima).
- `output/parser/csjn_casos_votos.csv`: →27724 filas.
- Golden + `_manifest.json`: re-sellados ×2, [CLEAN].

## H187 (2026-07-11)

- `derivar_partes.py` v0.17→v0.18 (B145): `RE_MARK_REC` = gramática v2 de RE_PIE_START (verbos ensanchados + «y fundado» + `por[:\s]`) + guard «contra» pre-verbo (superficie corpus-wide 1 línea = FP 340_p437). «Por libre» diferido → B146.
- `output/parser/csjn_casos_partes.csv`: 5890 filas, 52 cambian (34 GANA + 8 fuente + 10 movidos, 0 pierde). recurrente_ok 3848→3882; mérito 90,3%.
- `output/parser/_manifest.json`: re-sellado [CLEAN] 64.

## H185 (2026-07-05)

- `extraer_epilogos.py` 0.3→0.4: RE_PIE_START = unión escalera v2 (parser 26.1, verbatim) + rama local «Nombre de la/el»; cae re.I global. +4 pies genuinos, 0 perdidos, 0 movidos (PoC adjudicado 5/5 por lectura).
- `output/parser/csjn_casos_epilogo.csv`: 5697 filas (ok 4377→4381, via_firma 100→104).
- `output/parser/csjn_casos_partes.csv`: 5890 filas re-derivadas (recurrente_ok 3848 sin cambio → B145).
- `output/parser/_manifest.json`: re-sellado [CLEAN] 64.

## H184 (2026-07-05)

- `parser.py` 25.0 → **26.0**: `RE_EPILOGO_MARKER` nueva (escalera v2 de poc_b117_superficie v0.2, unión verbatim de 6 cuerpos) reemplaza a `RE_DATOS_PARTES` SOLO en el sitio del epilogo_marker; `RE_DATOS_PARTES` intacta (A001). MAJOR.
- `parser.py` 26.0 → **26.1**: rama `Causa` anclada `(?i:^Causa\s*:)` (mata 103 markers narrativa «causa …(Fallos:» fuera del universo F1); FP residual aceptado 340_p437 (→ M44).
- `output/parser/csjn_casos_zonas.csv` — 140459 segmentos (−992): único CSV del parser que cambia; 728 casos con borde de epílogo corregido, 470.005 wc de cuerpo recuperados.
- `output/parser/csjn_casos_epilogo.csv` — ok 4377 / sin_zona 1320 (via_firma 100); `csjn_casos_partes.csv` — recurrente_ok 3848.
- casos/textos/votos/editorial byte-idénticos; materia/recursos hash-idénticos (0 flips, 0 ripple).
- golden re-congelado + `_manifest.json` re-sellado [CLEAN] 64.


## H181 (2026-07-05)

- `parser.py` v24.0→v24.1: B135(c) — señal 6 compuesta en `es_originaria` (forma invertida en `RE_CN_DEMANDA_ESTADO` + `_ventana_resulta` + pelada-con-guards sobre el Resulta). +6 is_originaria, +5 is_merit vía gate.
- `parser.py` v24.1→v25.0: M21 Fase 3 — skip de `RE_PAGE_HEADER` en el chunk de `_barrer` sin contar presupuesto. 547 pe extendidos/limpiados; +18 is_merit; +1 is_originaria; +2 votos (332_p663).
- `clasificador_disposicion.py` v1.15→v1.16: `condenar\s+al?\b` en `RE_FONDO_EXTRA_GRANT` (contracción «al»; testigo Equística 348_p1686). +1 is_merit.
- `clasificador_disposicion.py` v1.16→v1.17: B139(b) — guard sentencia-sustitutiva (S1 art16∧ley48 ∨ S2 concesión∧rechaza-demanda) sobre disp=no_revision_demanda. +6 is_merit.
- `clasificador_disposicion.py` v1.17→v1.18: B143-ext — deja-sin-efecto-todo-lo-actuado (anclas grant_remand_implicito/deja_sin_efecto). Evita 1 FP (Pereyra 348_p1352).
- `output/parser/csjn_casos.csv`: 63 filas modificadas (orig 589→596, merit 2935→2965). `csjn_casos_votos.csv`: 27697→27699 (+2), 214 filas modificadas. `csjn_casos_textos.csv`: 547 pe. Derivers re-derivados (recursos en cada ciclo; materia con las orig nuevas). Golden re-congelado ×3 (adjudicación previa en cada ciclo); manifest [CLEAN] 64.
- `scripts/validacion/M20_clave_parser_n300.csv`: regenerada con clf v1.18 (desviación consciente H178; re-validación = M43).


## H179 (2026-07-05)

- `scripts/pipeline/correr_pipeline.py`: NUEVO (v1.0, M42) — orquestador de la cadena canónica (parser → epilogos → partes → materia → recursos → check_regresion → manifest) con DAG de MAPA.md como spec. Fail-fast, versiones pre-flight + pin `--esperar`, frescura post-etapa, gate de corpus-drift, assert golden==producción (sha256), sello condicional del manifest. Modos `--plan` / `--solo-derivers` / `--consciente` / `--regolden`. Validado reproduciendo el sello H178 en 0 cambios.
- `MAPA.md`: sección «Cómo correr la cadena» (apunta al orquestador); cierre actualizado (mapa y orquestador se mueven juntos).
- Outputs canónicos, golden y `_manifest.json`: SIN CAMBIOS.

## H178 (2026-07-05)

- `parser.py` v23.2→v24.0: is_merit derivado del gate del clasificador (fuente única, patrón B136 corpus-wide); retiro de MERIT_OUTCOMES y del branch originaria; GATEKEEP_OUTCOMES removido (muerto). 227 casos flipean (151 1→0 + 76 0→1).
- `output/parser/csjn_casos.csv`: 5890 filas; is_merit 3010→2935; 227 filas tocadas (solo is_merit_decision).
- `output/parser/csjn_casos_votos.csv`: 27697 filas; 1078 tocadas (is_merit denormalizado) + 6 flips tipo_voto_sep.
- `M20_clave_parser_n300.csv`: 8 filas — candado byte-idéntico retirado con D1 (re-validación: M43).
- Derivers (epilogo/partes/materia/recursos): re-corridos, byte-idénticos.
- `_manifest.json`: re-sellado, 5 CSV del parser en v24.0.

## H177 (2026-07-05)

- `clasificador_disposicion.py`: v1.14→v1.15 — guard B143 en `es_revision_fondo` (nulidad de actuaciones = procesal; excepción sustitutiva con absolución, testigo 330_p399). 15 casos gate si→no. + fix docstring L6 (path build_m20).
- `output/parser/csjn_casos_recursos.csv`: re-derivado — es_revision_fondo=si 2950→2935 (−15). 5890 filas (sin cambio).
- `output/parser/_manifest.json`: re-sellado, [CLEAN] 64.
- (housekeeping) commit retroactivo de H176 que estaba pendiente en working tree (golden + casos/votos de los gemelos San Juan).

## H176 (2026-07-04)

- `clasificador_disposicion.py` v1.13→**v1.14**: `_DEM_FONDO` gana «impugnación» (B136/B139; gemelos San Juan 330_p1927/330_p2478, leídos = mérito real). disposicion() intacta: 0 diffs/5697; clave gold n300 byte-idéntica.
- `output/parser/csjn_casos.csv`: 5890 filas; is_merit 3008→3010 (2 flips exactos).
- `output/parser/csjn_casos_votos.csv`: 27697 filas; is_merit_decision denormalizado en 13 filas de los 2 casos.
- `output/parser/csjn_casos_recursos.csv`: 5890 filas; es_revision_fondo=si 2948→2950. Divergencia M39: 216 sin cambio.
- Golden re-congelado (--make-golden, diff adjudicado 2+13 filas) + `_manifest.json` re-sellado [CLEAN] 64.

## H175 (2026-07-04)

- `clasificador_disposicion.py` v1.11 → v1.12 (B138): guard lista-positiva `RE_RECHAZA_ACCESO` en `es_revision_fondo` — el fallback `RE_RECHAZA_REC` con objeto inequívoco de acceso (queja / recurso de hecho / recurso de queja / reposición) deja de contar como fondo. 11 casos (gate si→no). Verbo intacto (0 diffs corpus).
- `clasificador_disposicion.py` v1.12 → v1.13 (B140b): alternativa nueva en `RE_NULIDAD_CONCESION` — «nulidad (parcial) de resolución/decisión/auto … conced… … recurso» sin exigir «extraordinario». 10 casos: verbo nulidad→nulidad_concesion, parte→no_aplica, gate→no, admisibilidad admite→sin_marcador(9)/inadmite(1).
- `output/parser/csjn_casos_recursos.csv`: 5890 filas (sin delta de filas). es_revision_fondo=si 2969→2948; nulidad_concesion 31→41; admite 2896→2886; CUESTION_ABSTRACTA 92→93.
- Divergencia M39: 219→216 (11+1 convergen; 9 invisibles de B140b expuestos = residuo lado parser, paso 3).
- `scripts/validacion/M20_clave_parser_n300.csv`: regenerada con clf v1.13, byte-idéntica (blind 0,930 intacto).
- `scripts/diagnostico/H175/`: poc_b138_flips.py, poc_b140b_flips.py (verificadores bimodales), backups (clasificador v1.12 PRE, clave n300 PRE).


## H174 (2026-07-03)

- `parser.py` v23.1→v23.2: B141 — guard de falso terminador en el chunk de `_barrer` (inicial anonimizada / numeral romano a fin de línea) + peek de firma anti-contaminación. 13 `por_ello` extendidos, is_merit +2 (3006→3008), pick de 334_p1047 sanado (regla P + considerando). + Fix infra: stdout/stderr `errors="replace"` (crash cp1252 bajo redirección, latente en todas las versiones).
- `clasificador_disposicion.py` v1.10→v1.11: guard `RE_FONDO_IN_LIMINE` en `es_de_fondo` (acople de B141; 0 flips pre-fix; evita 1 FP en 330_p3777).
- `output/parser/`: casos/textos/votos cambian (13 casos + denormalización de 2 flips); zonas/editorial byte-idénticos. Recursos re-derivado (v0.6/disp v1.11); materia re-derivada (considerando de 1047).
- Golden re-sellado (`--make-golden`, [CLEAN] 5/5); `_manifest.json` re-sellado ([CLEAN] 64).
- DEUDA: B141 CERRADO (causa raíz re-atribuida al parser); B142 NUEVO (sesgo bicapa en dispositivos mixtos); M42 NUEVO (orquestador); notas M21/M39/post-B010.

## H172 (2026-07-02)

- `parser.py` v23.0→v23.1: B135 (a)+(b) — `es_originaria` gana 5ª señal `competencia originaria` pelada con 4 guards por-match (local/apelada/precedente/provincial W=120) + mask de `RE_RUNNING_HEAD` ANTES de `_unhyphenate` (el banner intercalado partía la señal y el des-guionado la unía al número de página). Las 4 señales previas y el criterio-amplio, intactos. Ensanche de `RE_ART_117_CN` medido y RECHAZADO (0 TP/1 FP). Recall acotado y medido; sin cambio de schema ni semántica. Sub-causa (c) señal compuesta, PENDIENTE.
- `output/parser/csjn_casos.csv`: v23.1, sha `b8a21dcd1169`. is_originaria 546→589 (+43); is_merit 3003→3006 (ripple bidireccional vía `es_de_fondo`/B136: +6 rechaza-de-fondo / −3); tribunal_origen_status → originaria en los 43. Cambios confinados a los 43 IDs × {is_originaria, is_merit_decision, tribunal_origen_status} (verificado fila-a-fila vs golden).
- `output/parser/csjn_casos_votos.csv`: v23.1, sha `8f771848b38a` (denormalización de is_originaria/is_merit sobre los 43).
- `output/parser/csjn_casos_recursos.csv`: re-derivado v0.6, sha `6a03a70fcea6` (disposición de fondo 2862/48,6%).
- `scripts/tests/golden/`: golden re-congelado (5 CSV del parser; `csjn_casos` sha `b8a21dcd1169`). Diff consciente vs golden previo = solo los 43 originarias.
- `_manifest.json`: re-sellado (v23.1/v0.6), `--verify [CLEAN] 64`.
- `scripts/diagnostico/H172/poc_b135_flips.py`: NUEVO v0.1→v0.3 — PoC read-only del flip-set corpus-wide bajo las condiciones exactas del fix (importa detectores reales del parser; anclas A1-A6). Flip-set final 43 = 39 TP + 4 FP-F5 aceptados (0,07%).
- `scripts/diagnostico/H172/verificar_b135_post.py`: NUEVO v0.1→v0.2 — gate de salida del cableado (P1-P4: cardinalidad, flip-set, FP-fuera, diff fila-a-fila vs golden con descomposición del ripple). v0.1 rediseñada tras la 1ª corrida (P4 asumía ripple solo-ascendente; es bidireccional).
- Divergencia M39 234→219 (`consistencia_merito` v0.3): paso 1 del orden lockeado EJECUTADO; M1-real-del-parser = 0.
- (Nota housekeeping → DEUDA M41: extracciones de diagnóstico en `diagnostico/_extraidos/HXX/` fuera de schema; migración a destino canónico + wiring de `check_allowlist_paths` = primer ítem H173.)

## H169 (2026-07-01)

- `clasificador_disposicion.py` v1.09→v1.10: detector nuevo `es_de_fondo(considerando, por_ello)` (fondo de la demanda en instancia originaria); `es_revision_fondo` gana param `considerando` y deja de hardcodear «no» para la originaria.
- `parser.py` v22.0→v23.0: `is_merit` de la originaria vía `es_de_fondo`. 133 originarias-de-fondo entran a mérito.
- `derivar_recursos.py` v0.5→v0.6: call-site de `es_revision_fondo` pasa `considerando`.
- `output/parser/csjn_casos.csv`: is_merit 2870→3003 (+133).
- `output/parser/csjn_casos_recursos.csv`: es_revision_fondo 2816→2949 (+133).
- `output/parser/csjn_casos_votos.csv`: denormalización is_merit (+662 filas afectadas) + cascade `clasificar_tipo_voto` en 13 votos (`indeterminado→D`, flag → B137).
- `_manifest.json`: re-sellado (v23.0/v1.10/v0.6), `--verify [CLEAN] 64`.

## H167 (2026-06-28)

- `generar_manifiesto.py`: v1.7→v1.8 — `csjn_editorial_indice_partes.csv` (fósil) fuera de `OUTPUTS`. Canónicos 10→9.
- `output/parser/_manifest.json`: re-sellado, 9 outputs (`--verify [CLEAN] 64 artefactos`).
- `output/parser/csjn_editorial_indice_partes.csv`: demovido a `archivo/fosiles/` (productor muerto

## H165 (2026-06-26)

- `derivar_partes.py`: v0.15 → v0.17. Pasada final `_strip_articulo_inicial`: quita el artículo gramatical en minúscula del nombre de la parte (preserva mayúscula = nombre propio; excluye el wrapper letrado-por-parte). Aditivo puro, 1591 celdas (1172 recurrente + 419 recurrido), 0-regresión a nivel celda.
- `output/parser/csjn_casos_partes.csv`: sha `8b5eb721…` → `8c46013f…` (5890 filas, sin delta de filas).
- `output/parser/_manifest.json`: re-sellado (output canónico + `__version__` de `derivar_partes` cambiaron).


## H163 (2026-06-25)

- `derivar_partes.py`: v0.14→v0.15 — cruce NOMBRE-desde-índice anclado a `c/` para rol-conocido-sin-nombre (+42 nombres). Regex puro, 100% derivado del corpus. (v0.16 capa de adjudicación manual construida y REVERTIDA: el override pisaba el regex y no escala.)
- `output/parser/csjn_casos_partes.csv`: sha `8b5eb721…` v0.15 (`recurrente_ok` 3845→3846, calidad no conteo).
- `tests/gold/partes_gold_nombre.csv`: NUEVO — gold de 72 nombres (42 regex-OK + 30 regex-NO), fuera del pipeline.

## H162 (2026-06-24)

- `derivar_partes.py` v0.13 → v0.14: handler de inversión en `parse_parte`
  ("(art)(parte)? ROL[,] NOMBRE [cola]"). 146 recurrente + 4 recurrido recuperados,
  2 correcciones de representación, 1 apoderado resuelto. Restringido a recuperación de
  nombre (rol-only cae a v0.13). 0 PIERDE, 0 cambio de métrica.
- `output/parser/csjn_casos_partes.csv`: 5890 filas (sin delta), sha f2894294 (v0.14).
- `output/parser/_manifest.json`: regenerado (--verify [CLEAN] 65).

## H161 (2026-06-24)

- `derivar_partes.py` v0.11→v0.12: `re.split` posicional → `maxsplit=` keyword (deuda #4, fix Py3.14). CSV byte-idéntico.
- `extraer_epilogos.py` v0.2→v0.3: fallback `sin_zona` para `fin_por_firma_actual` (pie tras firma) + deshifen soft-only migrada (deuda #3). +89 epílogos.
- `derivar_partes.py` v0.12→v0.13: terminadores `RE_MARK_REC`/`RE_MARK_NOMBRE` anclados a inicio de línea (colisión nombre-vs-footer "Norma"/"Tribunal"/"Profesional"). +6 nombres, +14 correcciones, 0 regresión.
- `output/parser/csjn_casos_epilogo.csv`: 5697 filas, v0.3 (sin_zona 1352→1263).
- `output/parser/csjn_casos_partes.csv`: 5890 filas, v0.13 (mérito recurrente_ok 2637→2664).
- `output/parser/_manifest.json`: re-sellado, `[CLEAN] 65`.

## H160 (2026-06-24)

- `derivar_partes.py`: v0.7 → v0.11. Bumps separados por capa.
  - v0.8 — capa de MARCADORES: terminador `Traslados?` plural + cierre `RE_MARK_TRA` con `\bRecurso\b` en lookahead + head TRA plural. Recurrido +62 recuperados, 0 perdidos.
  - v0.9 — Capa 0 DESHIFENIZACIÓN del epílogo (`_deshifenar`, soft-hyphen-only, chokepoint en `derivar_de_epilogo`). 420 nombres limpios, 0 regresión. STOPGAP (migrar a `extraer_epilogos.py`).
  - v0.10 — Capa 2 PARSEO: esquema de rol del letrado (`mp_fiscal`/`mp_defensa`/`penal`/`por_derecho_propio`/representado), fix indicador `Dr.` (`Dr(?:es)?\.`), Defensor del Pueblo = institución. Cierra el frente consolidado `parse_parte`. `mp_fiscal` 0→81, `mp_defensa` 0→16, `por_derecho_propio` 10→44, `solo_letrado` 47→9.
  - v0.11 — capa CARÁTULA: `rol_causa` (token actora/demandada elige X/Y de "deducido por la actora EN LA CAUSA X c/ Y", recupera 66 nombres, 0 swaps) + name-match letrado↔carátula "X c/ Y" + fallback `solo_letrado`→carátula. `NAME_RECOVERED` 43→106.
- `output/parser/csjn_casos_partes.csv`: 5890 filas (regenerado; recurrente/recurrente_rol/recurrido enriquecidos por la capa de partes Capa 2 + carátula).


## H159 (2026-06-23)

- `derivar_partes.py`: v0.6 → v0.7. BUG1 (`RE_REPDE` "por sí" precedence) + BUG2 ("(" colgado) + ruteo rol-pelado → `caratula:rol_sin_nombre`. 36 casos corregidos, 0 regresión.
- `output/parser/csjn_casos_partes.csv`: regenerado v0.7 (5890 filas; 16 misatribuciones de recurrente corregidas, cobertura −1 por ruteo `344_p2669`).
- `scripts/diagnostico/diff_partes_v06_v07.py`: nuevo — harness de no-regresión de la capa de parseo.

## H156 (2026-06-23)

- `derivar_partes.py`: v0.4→v0.5. PASO 4 de la cascada — fallback recurrente desde `case_name_cuerpo` (carátula del fallo) cuando falla el epílogo (sin_marcador_recurso) o no hay zona (sin_zona). Aditivo puro, 0 regresión sobre los 3641 (verificado por diff). Buckets nuevos `caratula:recurso` / `caratula:rol_sin_nombre`.
- `output/parser/csjn_casos_partes.csv`: 5890 filas. recurrente_ok 3641→3749 (+108 nombre vía carátula); caratula_rol_sin_nombre 61. Cobertura mérito 88,4%→90,5%.
- `output/parser/_manifest.json`: re-sellado [CLEAN] 65 (hash csjn_casos_partes.csv → `ef91f17fc71c…`).


## H155 (2026-06-22)

- `scripts/pipeline/derivar_partes.py` v0.2→v0.3: fallback `^Nombre del recurrente:` (formato viejo, Eje B). recurrente_ok 3633→3641 (+8), epilogo_sin_marcador 712→704. Aditivo, 0 regresión.
- `output/parser/csjn_casos_partes.csv`: recurrente_ok 3641 (+8).
- `scripts/pipeline/derivar_partes.py` v0.3→v0.4: `_reporte` agrega cobertura sobre universo de mérito (`is_merit_decision`). Reporte-only, CSV sin cambios.
- `scripts/diagnostico/seleccionar_muestra_zona.py`: NUEVO (PoC muestra de zona).

## H154 (2026-06-22)

- `scripts/pipeline/extraer_epilogos.py` v0.2: NUEVO. Extrae la zona `epilogo` (`csjn_casos_zonas.csv` + `corpus/*.md`, offset H055) → `csjn_casos_epilogo.csv`; 5697 fallos 1:1 con `epilogo_status`.
- `scripts/pipeline/derivar_partes.py` v0.2: NUEVO. Deriva recurrente/recurrido + rol procesal del epílogo → `csjn_casos_partes.csv`; recurrente_ok 3633 (63,8% fallos / 84% epílogos).
- `scripts/pipeline/generar_manifiesto.py` v1.6→v1.7: +2 scripts a PIPELINE_SCRIPTS, +2 CSV a OUTPUTS (8→10 canónicos).
- `output/parser/csjn_casos_epilogo.csv`: NUEVO, 5697 filas.
- `output/parser/csjn_casos_partes.csv`: NUEVO, 5890 filas.
- Parser v22.0 intacto; `check_regresion` [CLEAN]; manifest `--verify [CLEAN] 65`.


## H153 (2026-06-21)

- `clasificador_disposicion.py`: v1.08 → v1.09. `parte_ganadora_regla` mapea `modifica → gana` (elimina el valor `parcial`; SCDB binario, no-reformatio-in-pejus). `disposicion()` sin cambio.
- `output/parser/csjn_casos_recursos.csv`: `parte_ganadora` binario {recurrente_gana 2335 / recurrente_pierde 537 / no_aplica 3018}, 0 `parcial` (3 celdas). Re-derivado.
- `output/parser/_manifest.json`: re-sellado, `--verify [CLEAN] 63`.
- `CODEBOOK.md`: v1.3 → v2.0 (schema real M26: 8 CSV, crosswalk SCDB, tabla κ, `outcome` legacy).

# H152 (2026-06-21)

- `clasificador_causa.py`: v0.3→v0.5. v0.4: rama remite-dictamen anclada al DISPOSITIVO (`RE_REMITE_DICT_DISP` + verbo desestima/inadmisible, guard `∉ _DISP_FONDO`, gateada en `dictamen_presente`) — la variante "de conformidad con lo dictaminado por el Procurador" vive en el por_ello, no en el considerando; +5. v0.5: INTERPOSICION_INCORRECTA reordenado al final real de la cola (post remite-dictamen, antes de SIN_CAUSAL); a v0.4 había quedado antes del residual al insertarse la rama remite-dictamen(disp), rompiendo su contrato "solo drena SIN_CAUSAL". Reorden empíricamente nulo (INTERPOSICION sigue en 2, sin overlap). Docstring (cascada + frase M27) sincronizado.
- `output/parser/csjn_casos_recursos.csv`: 5890 filas (sin cambio); +5 celdas `causa_inadmisibilidad` SIN_CAUSAL→INADMISIBLE_REMITE_DICTAMEN (v0.4), 0 por el reorden. Re-derivado; manifest re-sellado `--verify [CLEAN] 63`.

## H150 (2026-06-20)

- `clasificador_causa.py`: v0.1→v0.3. Detector §1.2.2 INTERPOSICION_INCORRECTA al final de la cola (solo drena SIN_CAUSAL). +2 casos (`329_p1538`, `340_p1068`). 0 FP, 0 regresión.
- `output/parser/csjn_casos_recursos.csv`: 5890 filas (sin cambio); 2 celdas `causa_inadmisibilidad` SIN_CAUSAL→INTERPOSICION_INCORRECTA.

## [H148] — 2026-06-19 — M26 paso 3: re-cableo de causa_inadmisibilidad + B133

### Changed
- **`causa_inadmisibilidad` re-cableada del parser al deriver.** Ahora se deriva en
  `clasificador_causa.py` (nuevo) con gate `admisibilidad=="inadmite"` en vez de `outcome`.
  Detectores textuales nuevos (caducidad/desistimiento/abstracta) anclados al tratado de la
  Secretaría de Jurisprudencia; cola H092 verbatim. Invariante: `causa ≠ "" ⟺ inadmite`.
- **`clasificador_admision` v0.2 (B133):** la mootness pura (`outcome=abstracto` sin verbo de
  mérito) ahora deviene `inadmite` (antes caía a `sin_marcador`/`admite`). +87 inadmite.

### Removed
- **`parser.py` (v22.0):** removida la columna `causa_inadmisibilidad` de `csjn_casos.csv`
  (schema 41→40 columnas) y toda su lógica. `csjn_casos_votos.csv` sin cambios (no la
  denormalizaba). Las regex 280/Acordada-4 quedan (las usa `classify_outcome`).

### Notes
- Re-golden consciente de `csjn_casos.csv` (cambio de schema intencional).
- Manifest re-sellado: 64 artefactos (+`clasificador_causa.py`).
- Pendiente a κ-admisibilidad: 8 contradicciones `admite ∩ causa` + `339_p676`.
```

## H146 (2026-06-18)

- `scripts/pipeline/clasificador_admision.py` v0.1 (NUEVO): canal de admisibilidad, eje puro `{admite, inadmite, no_aplica, sin_marcador}`, vía transversal. Object-aware `RE_ADMITE_REX_TXT`.
- `scripts/pipeline/derivar_recursos.py` v0.3→v0.4: agrega columna `admisibilidad`. Aditivo puro (0 diffs en columnas existentes).
- `output/parser/csjn_casos_recursos.csv`: +1 columna `admisibilidad` (5890 filas, sin cambio de filas). Dist: admite 2896 / sin_marcador 1450 / inadmite 1020 / no_aplica 524.
- `output/parser/_manifest.json`: re-sellado.

## H145 (2026-06-18)

- `clasificador_disposicion.py` v1.07→v1.08: + `es_revision_fondo(disp, por_ello, is_originaria)` (gate con guards competencia/inoficioso B119 + lookahead B129). `disposicion()` sin cambio.
- `derivar_recursos.py` v0.2→v0.3: rewiring — `es_revision_fondo` derivado de `caseDisposition`+guards, ya no la copia perezosa de `is_merit_decision`.
- `output/parser/csjn_casos_recursos.csv`: `es_revision_fondo` 234 celdas (gate κ 0,933→0,946; is_merit 2870→2816).

## H143 (2026-06-17)

- `clasificador_disposicion.py`: v1.06→v1.07 — pre-cascada `RE_NULIDAD_CONCESION` (B131, verbatim del parser L470). nulidad/deja del auto de concesión = procedimiento, no fondo.
- `output/parser/csjn_casos_recursos.csv`: 5890 filas — nulidad_concesion 31 (nuevo); nulidad 88→66; deja_sin_efecto 1361→1353; fondo leída 2892→2862.

## H139 (2026-06-16)

- `parser.py` v21.0→v21.01: `RE_RUNNING_HEAD` case-sensitive (sacado `re.I`). NO-OP (disposición 0/5890). Precondición para limpiar el banner del considerando (materia).
- `clasificador_disposicion.py` v1.05→v1.06: idem `RE_RUNNING_HEAD` case-sensitive, sincronizado (fuente única con el parser).
- `scripts/diagnostico/kappa_confiabilidad.py` v1.0 (NUEVO): Cohen's κ(parser↔gold) + IC bootstrap por variable.
- `output/validacion/kappa_resultados.csv` (NUEVO): κ de 5 variables del gold M20 n=300 (gate 0,933 / vía 0,941 / disposición 0,912 / parte 0,653 / reenvía 0,408).
- Outputs canónicos: sin cambios (case-sensitive NO-OP; κ no toca la cadena). Manifest `[CLEAN] 63`.

## H138 — 2026-06-16

### Changed
- `parser.py` v20.01 → **v21.0**: M21 Fase 2 (masking de `RE_RUNNING_HEAD` en `_barrer`). Corrido en disco; recuperación PARCIAL — el `por_ello_text` persiste del crudo, Gate A sigue en 467, 5 CSV [CLEAN] vs golden (no-op sobre output persistido). Persistir-al-sidecar pendiente.
- `clasificador_disposicion.py` v1.04 → **v1.05**: enmascara el running-head en `norm()` antes de clasificar. `por_ello_cortado` 18→0, +6 fondo, 0 regresiones (B127/banner cerrado en capa-deriver).
- `generar_manifiesto.py` v1.4 → **v1.5**: sella `derivar_recursos.py` (script) + `secciones_indices.csv` (input) + `csjn_casos_recursos.csv` (output). `--verify [CLEAN] 63 artefactos` (eran 61).
- `derivar_recursos.py` v0.2: re-corrido con disp v1.05 → `csjn_casos_recursos.csv` regenerado.

### Notes
- M24 NUEVO (deuda): runner de regresión general que englobe `check_regresion` + manifest + accuracy-gold + unit tests. No implementado (scope nuevo).

## H135 (2026-06-16)

**Merge `refactor/m20-disposicion` → main** (FF `a2ac106..622bfa6`, parser v20.01). main pasa a ser la línea principal con M20 + capa-deriver. Harness post-merge sobre main: [CLEAN] 5/5.

- `scripts/diagnostico/extraer_caso.py`: v2.1 → v2.3. B128 — lee `considerando_text`/`por_ello_text` del sidecar `csjn_casos_textos.csv` por join (post-H113); revive `--md`/`--blind`/glob/sanity-check. Default de display cambiado a crudo + perillas `--norm`/`--deshifen`/`--colapso`. Diagnóstico, no toca la cadena ni el golden.
- `scripts/pipeline/derivar_recursos.py`: v0.1 → v0.2 (persistencia tardía de H132). Agrega vía recursiva (`via_recurso`/`multi_recurso`) vía `clasificador_via`; lee considerando además del dispositivo. Capa-deriver, fuera de la cadena del parser y del manifest.
- `scripts/pipeline/clasificador_via.py`: v0.1, untracked → trackeado (persistencia tardía de H132). Vía recursiva fuente-única, primacía del ordinario; vía 0,956 vs gold n=136.
- `output/parser/csjn_casos_recursos.csv`: regenerado con `derivar_recursos` v0.2 → 5891 filas, +2 columnas de vía. NO canónico, NO sellado en el manifest.
- `scripts/diagnostico/H120/{build_m20.py, validar_H120.py, M20_clave_parser_n300.csv}`: regen tras el renombre `sin_disposicion_legible`→`no_fondo` (clasificador_disposicion v1.02).
- `.gitignore`: `diagnostico/_extraidos/` (output de `extraer_caso --out`).

**Parser v20.01 sin cambios** — la cadena no se tocó; los 5 CSV canónicos siguen [CLEAN] vs golden; manifest no re-sellado.


## H132 (2026-06-15)

- `clasificador_disposicion.py`: v1.01→v1.02. Renombre de la etiqueta `sin_disposicion_legible`→`no_fondo` (cosmético; 1860 casos, accuracy sin cambio).
- `clasificador_via.py`: sin cambios (per saltum prototipado y revertido; queda en v0.1).
- Parser v20.0 sin cambios; outputs canónicos, golden y manifest sin tocar.

## H131 (2026-06-15)

- `parser.py` v20.0 → **v20.01**: B019 CERRADO. El fallback `firma_actual` de `detectar_fin_real` extiende la firma wrapeada en >1 línea del OCR (helper `extender_firma`): avanza por `linea_es_firma_de_juez`, frena en el epílogo, tolera 1 vacía, respeta `limite_adelante`. No altera el pick bidireccional B045/H069. **24 casos `firma_actual` afectados.**
- `output/parser/csjn_casos.csv`: 5890 filas (24 casos con `linea_fin_real +1` + columnas de firma; full benches restituidos).
- `output/parser/csjn_casos_votos.csv`: 27640 → **27697 filas (+57)**; 23 casos recuperan jueces wrapeados.
- `output/parser/csjn_casos_textos.csv`: `firma_raw` completa en los 24 casos.
- `output/parser/csjn_casos_zonas.csv`: zona `firma` extendida (`n_lineas 1→2`) en los 24 casos.
- Golden re-sellado + `output/parser/_manifest.json` regenerado (`--verify` [CLEAN] 8/8).


## H130 — 2026-06-15 — B124 CERRADO (parser v20.0)

### `scripts/pipeline/parser.py` — v19.0 → v20.0 (MAJOR)
- **B124 CERRADO.** Regla P en `_barrer`: devuelve el PRIMER candidato performativo-con-firma; fallback al primer-con-firma (= comportamiento v19) si ninguno lo es.
- `RE_PERF v2` = `se <verbo>` (clítico opc., v1) | `(el Tribunal|esta Corte|la Corte) resuelve` | `resuelve:` — extiende v1 a los performativos de mayoría sin `se`, auditados en disco (`audit_resuelve_sin_se.py`, 5890: "el Tribunal resuelve" 300 + "resuelve:" 23; `OTRO_RESUELVE`/`ESTA_CORTE`/`LA_CORTE`/`RESUELVE_UP` = 0 → sin over-match de instancia inferior).
- MAJOR: cambia el pick del dispositivo → afecta `outcome`/`por_ello_text` y derivados denormalizados en `csjn_casos_votos` (outcome/is_merit/is_originaria/tipo_voto_sep); considerando/firma/zonas/editorial sin cambio de lógica.

### Outputs (re-sellados v20.0)
- `csjn_casos.csv` (5890), `csjn_casos_textos.csv` (5890), `csjn_casos_votos.csv` (27640), `csjn_casos_zonas.csv` (141451), `csjn_casos_editorial.csv` (152).
- Deltas vs v19.0: outcome +121 recup (otro→real) / 29 real→real / 0 regresiones a otro; es_queja +8 recup / 2 FP-fix / 1 FN; votos net +1.
- `csjn_editorial_indice_partes.csv` (v1.0) y `csjn_casos_materia.csv` (v3.2) intactos. Manifest `--verify` [CLEAN] 61 artefactos.

### Scripts diagnóstico nuevos (`scripts/diagnostico/H130/`)
- `audit_resuelve_sin_se.py` (universo resuelve-sin-se), `scan_concurrencia.py` (check de pick-de-concurrencia, `RE_VOTO_HEAD v2`), `outcome_delta_P.py` (A/B golden vs v20.0).

## H126 (2026-06-14)

- `parser.py`: skip de líneas vacías en el presupuesto del chunk de `_barrer` (B122/B118, M21 Fase 1). No mueve `por_ello_idx` ni la ventana de firma. v18.26→v19.0 (MAJOR).
- `output/parser/csjn_casos.csv`: outcome 50 flips (competencia 877→910, otro 528→483) + acoplados (is_merit 10, es_queja 4, queja_resultado 6, causa_inadmisibilidad 2).
- `output/parser/csjn_casos_textos.csv`: `por_ello_text` 537 celdas (todo extensión, 0 pérdida; 487 recuperan la cola de la disposición).
- `output/parser/csjn_casos_votos.csv`: outcome 246 + is_merit 44 (denormalizados; identidad del voto intacta).
- `scripts/tests/check_regresion.py`: + `csv.field_size_limit(2**31-1)` (infra; el sidecar textos supera el default de 131072).
- Golden re-congelado + `_manifest.json` re-sellado v19.0.

### H121 (2026-06-13)

- `parser.py` v18.25→v18.26: capa disposición M20 (B119 PASO 2). 4 detectores pre-cascada en `classify_outcome` (`RE_DISP_NULIDAD_CONCESION`/`_CAUTELAR`/`_COMPETENCIA`/`_INOFICIOSO`) → labels no-merit `nulidad_concesion`/`cautelar`/`competencia`/`abstracto`; `cautelar`+`nulidad_concesion` agregados a `OUTCOMES_NO_FALLBACK_280`. + #1 (`is_merit and not is_originaria`) + #2 (`_unhyphenate` en cuerpo de `es_originaria`). Gate M20 0,907→0,953 (FP 19→5, 0 FN nuevos).
- `output/parser/csjn_casos.csv`: 5890 filas (re-golden consciente; cambian outcome/is_merit_decision/is_originaria/tribunal_origen_status/causa_inadmisibilidad).
- `output/parser/csjn_casos_votos.csv`: 27639 filas (propagación de is_originaria/is_merit a votos).
- `scripts/tests/golden/`: re-sellado (5 CSV).
- `output/parser/_manifest.json`: re-sellado, v18.26, [CLEAN] 61 artefactos.
- `output/parser/csjn_casos_materia.csv`: 5890 filas, regenerada (`derivar_materia.py` v3.2, sin cambio de código) por consistencia con los flips de `is_originaria` de #2 (capa1 2474→2307, originaria 546; SHA `6fb50b703bb9`→`8703f49ff1e4`).


## H118 (2026-06-06)

- `generar_manifiesto.py`: 1.3→1.4, schema 3→4. Sección nueva `vocabularios` (5 CSV de `_meta/vocab_materia/` que lee `derivar_materia`, con digest). `--verify` [CLEAN] 61. No toca outputs.

## H115 (2026-06-04)

- `derivar_materia.py` v3.1→v3.2: motor de co-ocurrencia (Tier 3). `desambiguar_co_ocurrencia` con ámbito por señal; desempata `conflicto_capa2` y rescata `sin_ancla` antes del trigger CA. Relabel `pendiente_capa3`→`originaria`. Cobertura sobre universo clasificable.
- `_meta/vocab_materia/vocab_coocurrencia.csv`: NUEVO. 6 reglas (A,B)→materia.
- `_meta/vocab_materia/vocab_objeto.csv`: +6 anclas familia→civil_comercial.
- `_meta/vocab_materia/indice_normas.csv`: +11.723 (Propiedad Intelectual)→civil_comercial.
- `output/parser/csjn_casos_materia.csv`: cobertura 75,3%→77,3% (+104 clasificados). Conflictos 83→64.

## [derivar_materia v3.1] — H114
### Added
- Router Tier 1 de relación de partes → contencioso_administrativo (apoyado en is_originaria del parser para originaria).
- Refinamiento capa1: override CA→tributario por autoridad fiscal; nuevo valor materia_capa='capa1_refinado'.
- Anclas: normas 24051/24767/23548/21499/10397; keywords tributario provincial; parte rentas prov/CABA.
### Changed
- Cobertura materia 60,7% → 69,0%. Tributario 145 → 349.
### Notes
- capa1 puro sin cambios (refinamiento marcado aparte y contable).

## materia (sidecar csjn_casos_materia.csv)

- `materia`: rama fina sustantiva. Valores: laboral, previsional, penal, civil_comercial, contencioso_administrativo, electoral (capa 1); + tributario, penal_tributario, penal_cambiario, cambiario, consumo, ambiental, lesa_humanidad, constitucional, salud (capa 2). Vacío si no resuelto.
- `materia_capa`: capa1 (tribunal_origen) | capa2 (vocabularios) | pendiente_capa2 | pendiente_capa3 (originaria) | sui_generis | residual | no_aplica (sumarios).
- `materia_fuente`: regla/ancla que resolvió (auditable). En pendiente_capa2: sin_ancla | provincia:... | conflicto_capa2:...
- Derivado por `derivar_materia.py` leyendo `_meta/vocab_materia/` (4 vocabularios autorados). Join 1:1 con csjn_casos.csv por caso_id_canonico. tributario = capa 2 (sube por CNACAF, no derivable de tribunal_origen).

## H112 (2026-06-03)

- `scripts/pipeline/derivar_materia.py`: NUEVO v1.0 — deriva `materia` capa 1 (tribunal→fuero) como sidecar.
- `output/parser/csjn_casos_materia.csv`: NUEVO — 5890 filas, keyed por `caso_id_canonico` (materia/materia_capa/materia_fuente). Cobertura capa1 2474/5697 fallos (43,4%).
- `output/parser/_manifest.json`: regenerado (fixup H111 — parser 18.24, sha256 post-B114 + LF).

## H111 (2026-06-03)

- `parser.py` v18.23→v18.24: `find_tribunal_origen` v11→v12 + helper `_parece_caratula` — une el nombre del tribunal cortado por el fin de línea del OCR (B114). 1129 celdas `tribunal_origen` recuperadas, 0 violaciones de invariante.
- `parser.py`: `lineterminator="\n"` en los 4 `DictWriter` — escritura CSV en LF determinística (antes CRLF por default, chocaba con el golden LF normalizado por git → FAIL espurio).
- `output/parser/csjn_casos.csv`: 5890 filas, 1129 celdas `tribunal_origen` mod.
- `output/parser/{votos,zonas,editorial}.csv`: contenido sin cambio (re-escritos en LF).
- `scripts/tests/golden/`: re-sellado consciente (B114 + LF).

## H110 (2026-06-03)

- `detectar_paginas.py` v1.0→v1.01: interpola headers de páginas-apertura-de-sección (B116) — guiado por catálogo + anclado al banner + región file-local. +44 headers sintéticos en 331-334.
- `output/mapa/mapa_paginas.csv`: 46936→46980 (+44). Nuevos sidecar: `mapa_paginas_inferidas.csv` (44), `mapa_paginas_sin_banner.csv` (0).
- `output/localizacion/fallos_localizados.csv`: `pagina_no_en_mapa` 299→255 (44 de 331-334 localizados; 335 intacto).
- `output/parser/csjn_casos.csv`: 84 casos modificados (21/tomo en 331-334; resto byte-idéntico). votos +24, zonas +397, editorial +1.
- golden re-sellado (estado combinado B115+B116; salda la deuda de re-sello de H109); check_regresion [CLEAN] 4/4.

## H109 (2026-06-03)

- `construir_catalogo.py` v1.0→1.01: B115 — Validación 1 de `extender_inicio_indice_nombres` acepta el header de subsección «Por nombre del actor/demandado» antes de la «A» (antes exigía línea en blanco y recortaba el inicio del índice en tomos 331-334); + `RE_SUBSECCION_NOMBRES` y filtro anti-polución en `parsear_indice_nombres`.
- `output/catalogo/catalogo.csv`: 5862→6145 ids (+28 B115 en 331-334, +255 tomo 335 incorporado).
- `output/parser/csjn_casos.csv`: 5862→5890 filas (+28). Swallow Massuh/Arriola (332:1960/1963) resuelto.

## H108 (2026-06-03)

- `parser.py` v18.22→v18.23: capa-fuente es_queja por carátula (RE_CARAT_QUEJA + guard de cita; classify_queja recibe caratula_text). es_queja 2056→2281 (+225); queja_resultado sin_clasificar 38→263.
- `output/parser/csjn_casos.csv`: 5862 filas (sin cambio de filas; columna es_queja). golden sha256 904bfde→e7e59ca.
- votos / zonas / editorial: sin cambios (byte-idénticos).

## H107 (2026-06-02)

- `parser.py` v18.21→18.22: B110 parcial — pluralización de `RE_ES_QUEJA`, `_SYN_Q` y `QUEJA_RESULTADO_PATTERNS` (`\bqueja\b`→`\bquejas?\b`, etc.). Captura las quejas multi-recurrente. 63 casos afectados.
- `output/parser/csjn_casos.csv`: 5862 filas; `es_queja` 1993→2056 (+63), `queja_resultado` ~+59 celdas pobladas. 1 FP residual conocido (329_p1703). Cambio aditivo (0 flips 1→0).
- Golden re-sellado (casos 904bfdedeadc; votos/zonas/editorial sin cambio).

## [parser 18.21] — 2026-06-02 (H106)

### Fixed
- **B109** — Sobre-trigger de `inadmisible_280`/`inadmisible_acordada_4` en el `outcome` de quejas desestimadas. Cuando el dispositivo desestima la vía (queja / presentación directa / recurso) y el considerando motiva con art. 280 CPCCN o Acordada 4/2007, el verbo dispositivo ahora manda: `outcome=desestima` y el 280/ac4 se registra en `causa_inadmisibilidad`. Antes el 280/ac4 del considerando sobreescribía el outcome. 246 casos corregidos (`inadmisible_280`/`ac4` → `desestima`).

### Changed
- `classify_outcome`: `desestima` agregado a `OUTCOMES_NO_FALLBACK_280` (el dispositivo ya resolvió, no lo pisa el fallback 280/ac4 del considerando).
- `clasificar_causa_inadmisibilidad`: detección textual de art. 280 / Acordada 4 al inicio del bloque gate-genérico (reusa las regex de `classify_outcome`). Preserva la causal que antes se derivaba del `outcome` vía `OUTCOME_A_CAUSA`.

### Counts (v18.20 → v18.21)
- `outcome`: `desestima` 547 → 793 (+246); `inadmisible_280` 240 → 38 (−202); `inadmisible_acordada_4` 50 → 6 (−44). Conservación exacta.
- `causa_inadmisibilidad`: sin cambio neto. `causa != ""` = 1056; `ART_280` = 240; `ACORDADA_4_2007` = 50 (idénticos a v18.20). Los 246 casos preservan su causal.

### Validation
- A/B sobre texto completo (M15) con parsers reales v18.20 ↔ v18.21 sobre 20 `.md` extraídos: 20/20 correctos.
- `check_regresion`: [FAIL] solo en `csjn_casos.csv` + `csjn_casos_votos.csv` (246 celdas + espejo denormalizado), `csjn_casos_zonas.csv` / `csjn_casos_editorial.csv` [CLEAN]. Re-golden consciente; golden sellado.
- golden sha256: casos `f79679fe2ba1`, votos `5f5bc5171fe2`, zonas `5f4949c93a88`, editorial `e8fa2ccf1e8e`.

### Notes
- Pendiente del batch M19: actualizar CODEBOOK con conteos de outcome v18.21, regenerar `_manifest.json`, republicar Dataverse.
- Cola del refactor M20 (outcome → disposición + parte, unidad parte×recurso): casos mixtos 342_p1017, 331_p530.


## [parser v18.20] — 2026-06-02 (H105)

### Fixed
- **B113** — la forma en infinitivo «Declarar abstracta/o la cuestión/pretensión» caía a `outcome=otro` en vez de `abstracto` (12 casos, antes enmascarados como `originaria` hasta H104). Nueva alternativa `\bdeclarar\s+abstract[oa]\b` en zona fallback de la cascada de dispositivo (no se extendió el pattern alto, para no robar dispositivos mixtos como 329_p753/344_p3070). 12 `otro`→`abstracto`; los 12 arrastran `causa_inadmisibilidad` ""→`CUESTION_ABSTRACTA`. `is_merit_decision` sin cambio. `csjn_casos_votos.csv` espeja el outcome por denormalización. Re-golden consciente.

### Counts
- `otro` 541→529 · `abstracto` 89→101.

## H104 (2026-06-02)

- `parser.py` v18.17→18.18: B108 decline-gap — alternativa `no es de la competencia originaria` al pattern de competencia. 16 casos `otro`→`competencia`.
- `parser.py` v18.18→18.19: B112 — deprecado `outcome=originaria` (category error: tipo de proceso, no disposición). Removido el pattern estructural enumeración-I; aceptación de competencia originaria → `competencia`. 165 `originaria`→0 redistribuidos a su disposición real.
- `output/parser/csjn_casos.csv`: `originaria` 165→0, `competencia` 765→863, `otro` 530→541, `rechaza` 237→267, `hace_lugar` 1340→1355, `desestima` 543→547; `is_merit_decision`/`tipo_voto` de ~22 casos actualizados.

## H103 (2026-06-02)

- `parser.py` v18.15→18.16: B107 — guards de negación y excepción de incompetencia en `classify_outcome`. 29 casos `outcome` reclasificados.
- `parser.py` v18.16→18.17: B108 core — competencia originaria (declina) rescatada de `otro`. 157 casos `outcome` (`otro`→`competencia`).
- `output/parser/csjn_casos.csv` (golden): otro 688→530, competencia 603→765. Productivo + manifiesto pendientes del batch M19.
- `scripts/diagnostico/analizar_validacion.py` v1.0→1.1: fix del conteo estructural (excluye AMBIGUO, suma `0` a errores). Tooling M19, no toca pipeline.

## H096 (2026-05-31)

- `parser.py`: v18.14→v18.15. Guard `RE_CAUSA_DEPOSITO_EXCL` en el bloque DEPOSITO de `clasificar_causa_inadmisibilidad` (B103). 2 casos afectados.
- `output/parser/csjn_casos.csv`: 5862 filas (cardinalidad sin cambio); 2 celdas `causa_inadmisibilidad` DEPOSITO_PREVIO→INADMISIBLE_SIN_CAUSAL_EXPLICITA (330_p1025, 343_p166).

## H095 (2026-05-30)

- `parser.py` v18.13→18.14: causal nueva `RESOLUCION_NO_RECURRIBLE` en `clasificar_causa_inadmisibilidad` (irrecurribilidad de las decisiones propias de la Corte, Fallos 316:1706). `RE_CAUSA_NO_RECURRIBLE` + `RE_CAUSA_NO_RECURRIBLE_EXCL`, anclada al fundamento del considerando, chequeada última en el bloque gate-genérico. 12 casos afectados.
- `output/parser/csjn_casos.csv`: 5862 filas (12 celdas `causa_inadmisibilidad`: SIN_CAUSAL→RESOLUCION_NO_RECURRIBLE). Votos/zonas/editorial sin cambios.


## H095 (2026-05-30)

- `parser.py` v18.13→18.14: causal nueva `RESOLUCION_NO_RECURRIBLE` en `clasificar_causa_inadmisibilidad` (irrecurribilidad de las decisiones propias de la Corte, Fallos 316:1706). `RE_CAUSA_NO_RECURRIBLE` + `RE_CAUSA_NO_RECURRIBLE_EXCL`, anclada al fundamento del considerando, chequeada última en el bloque gate-genérico. 12 casos afectados.
- `output/parser/csjn_casos.csv`: 5862 filas (12 celdas `causa_inadmisibilidad`: SIN_CAUSAL→RESOLUCION_NO_RECURRIBLE). Votos/zonas/editorial sin cambios.

## H094 (2026-05-30)

- `parser.py` v18.12→18.13: las 4 causales de cola (SENTENCIA_DEFINITIVA, FUNDAMENTACION_AUTONOMA, DEPOSITO_PREVIO, FUERA_DE_TERMINO) solo se emiten con `outcome in OUTCOMES_GATE_GENERICO`. Fix FP en outcome `otro` (B101, 334_p419).
- `output/parser/csjn_casos.csv`: 5862 filas, 1 celda (334_p419 `causa_inadmisibilidad`: FALTA_SENTENCIA_DEFINITIVA → ""). Golden re-congelado.
- `scripts/diagnostico/extraer_caso.py` v1.01→v2.0: resuelve volumen por `source_file` + rango de líneas (B102, fix volumen equivocado en tomos partidos). Diagnóstico, no toca outputs.
- `scripts/diagnostico/H094/poc_cola_gate.py`: nuevo.

## H093 (2026-05-30)

- `parser.py`: v18.11→18.12. Nuevo `RE_CAUSA_FUERA_TERMINO_EXCL_DISP` (excluye FUERA cuando el dispositivo desestima una reposición/revocatoria/aclaratoria). Fix FP B100.
- `output/parser/csjn_casos.csv`: 2 casos `FUERA_DE_TERMINO`→`INADMISIBLE_SIN_CAUSAL_EXPLICITA` (329_p5138, 329_p5316). 5862 filas (sin cambio de cardinalidad).
- `scripts/diagnostico/extraer_caso.py`: nuevo (extractor de casos, herramienta canónica de diagnóstico).
- `scripts/diagnostico/H093/poc_excl_reposicion.py`: nuevo (PoC del fix).
- golden re-congelado (csjn_casos.csv sha256 c171b3c2690d).

## H092 (2026-05-30)

- `parser.py` v18.10→v18.11: campo nuevo `causa_inadmisibilidad` (gate de admisibilidad, aditivo; vocabulario controlado de la Corte). Función `clasificar_causa_inadmisibilidad` + detectores anclados de cola + residual bipartido (remite_dictamen / sin_causal_explicita). Rename `MERIT_OUTCOMES`→`OUTCOMES_NO_FALLBACK_280` en `classify_outcome` (cosmético, sin cambio de valores).
- `output/parser/csjn_casos.csv`: +1 columna `causa_inadmisibilidad` tras `outcome` (5862 filas, sin cambio de conteo). votos/zonas/editorial sin cambio. Re-golden consciente de `casos`.
- `scripts/diagnostico/H092/`: `sub_gate.py` (PoC), `check_columna.py` (validador column-aware).

## H091 (2026-05-30)

- `parser.py` v18.09→v18.10: cierre de M13. Bucle de votos/disidencias extraído a `detectar_votos_disidencias()` y refinamiento de status a `refinar_status_localizacion()`. `procesar_archivo` 513→458 líneas, orquestador puro. Extracción pura, 0 casos afectados (check_regresion [CLEAN] 4/4, 0-delta).
- `output/parser/_manifest.json`: registra parser v18.10 (sha256 de los CSV sin cambios).

## H090 (2026-05-30)

- `parser.py` v18.08→18.09: unificar el fallback 280/ac4 en `classify_outcome` como sede única (R2, dedup). El bloque inline de `procesar_archivo` (caso `sin_dispositivo`) colapsa a una línea. Refactor behavior-preserving — check_regresion [CLEAN] 4/4, outputs 0-delta. Commit d0ced2b.
- `output/parser/_manifest.json`: regenerado, registra parser 18.09 (sha256 de los CSV sin cambios).
- `scripts/diagnostico/H090/extraer_por_outcome.py`: nuevo extractor de diagnóstico (no toca el pipeline).
- Outputs canónicos: sin cambios (5862 / 27463 / 140956 / 151 / 11445).

## H088 (2026-05-30)

- `generar_manifiesto.py`: v1.0→1.1, `schema_version` 2→3. Nueva capa `corpus` derivada de `source_file` (46 `.md`, sha256+n_bytes por archivo + digest rolled-up); fail-loud si falta una fuente declarada; `entrada_artefacto()` generalizada a raíz del repo; `--verify` extendido al corpus. No toca CSV.
- `output/parser/_manifest.json`: schema 3 — corpus (46) + inputs (3) + outputs (5). Sin delta en los CSV canónicos.

## H087 (2026-05-30)

- `scripts/pipeline/generar_manifiesto.py`: nuevo, v1.0. Manifiesto de procedencia
  de tres capas (git commit + dirty; `__version__` de los 5 scripts vía ast;
  sha256 + filas + bytes de 3 intermedios + 5 outputs). Standalone + modo `--verify`.
- `output/parser/_manifest.json`: artefacto nuevo. No modifica ningún CSV.
- `parser.py`: sin cambios (sigue v18.07). check_regresion [CLEAN] 4/4.

## H086 (2026-05-30)

- `parser.py` v18.06→18.07: cascada de dispositivo Tier 1→2→3→3b→4 colapsada a motor `_barrer()` único + 4 detectores `_cand_*` + 5 llamadas configuradas (R5/M13). `_T2_PATS`/`_T3B_ARG_RE`/`_RE_ASI` a nivel de módulo. `resolver_dispositivo` 223→63 líneas; archivo −47. Sin cambio de comportamiento: check_regresion [CLEAN].
- `output/parser/*.csv`: sin cambios (0 delta, idénticos al golden).

## H085 (2026-05-30)

- `parser.py` v18.05→18.06: cascada de dispositivo Tier 1→4 extraída de `procesar_archivo` a `resolver_dispositivo()`. Refactor de extracción pura, 0 cambios de comportamiento. `procesar_archivo` 757→543 líneas. check_regresion [CLEAN], 4/4 CSV idénticos al golden.
- Outputs canónicos: sin cambios (0 delta vs golden).

## H079 (2026-05-27)

- `parser.py` v18.03→v18.04: outcome `deja_sin_efecto` nuevo (87 casos de "otro"). Procedente regex expandido a zona fallback: "se declara formalmente/parcialmente procedente" + "procedente el recurso" en aposición (56 casos de "otro", 7 de inadmisible_280). otro 893→757. 0 regresiones en revoca/confirma.
- `output/parser/csjn_casos.csv`: 5862 filas (143 outcomes reclasificados).

## H078 (2026-05-26)

- `parser.py` v18.02→v18.03: tres columnas nuevas aditivas en csjn_casos.csv.
  - `es_queja` (0/1): 1993/5669 (35.2%). Sinónimos: queja / recurso de hecho / presentación directa.
  - `queja_resultado`: 12 categorías, cobertura 98.2%.
  - `tipo_cuestion_federal`: arbitrariedad (882) / cuestion_federal (1291) / mixto (670). Detección primaria en sumario editorial, fallback considerando_text. 50.1% detectados.
- `output/parser/csjn_casos.csv` — 5862 filas (estable, +3 columnas).


## H077 (2026-05-26)

- `parser.py` v18.02: classify_outcome v14. Outcome "rechaza" nuevo (216 casos).
  Fallbacks infinitivo (confirmar, desestimar, hacer lugar, declarar procedente)
  + plurales/pronombres + normalización whitespace OCR. "otro" 1562→893 (−669).
  inadmisible_280 267→245 (merit outcomes skip Paso 3). 0 regresiones.
- `output/parser/csjn_casos.csv`: 5862 filas (outcome redistribuido).

## H076 (2026-05-26)

- `parser.py` v18.01: Tier 4 en refinar_inicio_por_titulo — ventana ampliada (100) con guardas (texto corriente, stoplist+segundo token, trim≤50%, fullname+inverted para todos). ancla_catalogo 75→64. `segundo_token_de_caratula()` nueva. __version__ + print versión en diagnóstico.
- `parser_editorial.py`, `construir_catalogo.py`, `cruzar_catalogo_y_mapa.py`, `detectar_paginas.py`: __version__ agregado (M11).
- `output/parser/csjn_casos.csv`: 5862 filas (11 casos con status_localizacion cambiado).
- `output/parser/csjn_casos_zonas.csv`: 140956 segmentos (−99).

## H075 (2026-05-25)

- `parser.py`: B095 Pista 5 H1 — prefix match como fallback en refinar_inicio_por_titulo. 6 casos, ancla_catalogo -6.
- `parser.py`: B095 Pista 5b — fullname + inverted matching para token <4 chars. Helpers `_build_fullname_variants`, `_build_flexible_pattern`. 41 casos, ancla_catalogo -41. Total ancla_catalogo 122→75.
- `output/parser/csjn_casos.csv` — 5862 filas (=). Votos 27463 (-2, mejora). Zonas 141055 (-137).

## H074 (2026-05-25)

- `parser.py`: B094 — guarda firma en Pista 1 forward (`linea_es_firma_de_juez` + raya). 2 sin_firma recuperados.
- `parser.py`: B089 — `_strip_accents` en `refinar_inicio_por_titulo` + B074 `_li_for_dfr`. Guarda cola bloque (<5 líneas). ancla_catalogo 428→123, votos +28.
- `output/parser/csjn_casos.csv`: 5862 filas. Votos 27465. sin_firma 16. sin_dispositivo 25.


## H073 (2026-05-25)

- `parser.py`: B091 — fallback `\brevocar\b` en OUTCOME_PATTERNS_DISPOSITIVO (posición pre-catch-all). classify_outcome v13. revoca +151.
- `parser.py`: B093 — `primer_token_de_caratula` reescrita con búsqueda profunda de tokens no-genéricos + `_STOPLIST_PISTA1` sincronizada en Pista 1. sin_firma −14, sin_dispositivo −11, votos +73.
- `output/parser/csjn_casos.csv`: 5862 filas (sin cambio). revoca 208→359, sin_firma 31→17, sin_dispositivo 35→24.
- `output/parser/csjn_casos_votos.csv`: 27382→27455 (+73).
- `output/parser/csjn_casos_zonas.csv`: 141938→141859 (−79).
- `output/parser/csjn_casos_editorial.csv`: 150→151 (+1).
- Nuevo: `scripts/auditoria/extraer_sin_firma.py`.


## H072 (2026-05-25)

- `parser.py`: B085 Tier 3b — búsqueda sin exclusión dictamen ni rango. sin_dispositivo 50→40.
- `parser.py`: B086 Tier 4 "tribunal resuelve" agregado. sin_dispositivo 40→35.
- `parser.py`: B087 guard unanime wcM≤4 → segun_su_voto. 5 casos.
- `parser.py`: B088 reorden Pistas detectar_fin_real — editorial antes de sumario. 330_p2849 110k→7448 wc.
- `output/parser/csjn_casos.csv`: 5862 casos, 35 sin_dispositivo, 150 editorial.
- `output/parser/csjn_casos_votos.csv`: 27382 filas.
- `output/parser/csjn_casos_zonas.csv`: 141938 segmentos.

## H071 (2026-05-25)

### Cambiado
- `parser.py` B083: `extraer_considerando` excluye `lineas_residuo` de `_lineas_no_cons`. 617 wcC limpiados, 2 is_originaria FP corregidos, wcC>wcM 161→0.
- `parser.py` B084: Tier 4 dispositivo "así se resuelve" (último recurso). 7 sin_dispositivo→otro.
- `output/parser/csjn_casos.csv`: 5862 filas (sin_dispositivo 57→50).

### Diagnóstico (sin patch)
- Barrido bottom-up: 685 casos problemáticos catalogados en problematicos_h071.csv.
- 4 bugs nuevos: B085 (7 "Por ello" perdidos), B086 (8 fórmulas alternativas), B087 (4 unanime→svoto), B088 (330_p2849 monstruo).

## H070 (2026-05-25)

- `parser.py`: B082 fix — excluir líneas >= inicio_votos_indiv del
  considerando (3 líneas). 19 outcomes corregidos (inadmisible_280
  contaminado → outcome correcto), 66 wc_considerando limpiados.
- `output/parser/csjn_casos.csv`: 5862 filas (sin cambio de conteo;
  19 outcomes y 66 wc_considerando actualizados).

## H069 (2026-05-25)

- `parser.py`: fallback firma_actual en `detectar_fin_real` cambia de
  backward-first a bidireccional closest-to-lfc (strict less-than).
  33 casos cambian, 0 regresiones. votos +5, sin_firma -1, unanime -3.
- `output/parser/csjn_casos.csv`: 5862 filas (sin cambio en count).
- `output/parser/csjn_casos_votos.csv`: 27341 filas (+5).
- `output/parser/csjn_casos_zonas.csv`: 142505 segmentos (+535).

## H067 (2026-05-24)

- `parser.py`: B077+B078 (H066) validados post re-run. otro -123 redistribuido. ac4 40→52, 280 278→296.
- `parser.py`: B079 — MERIT_OUTCOMES ampliado con competencia, abstracto, originaria, desistimiento. 5 casos movidos de 280. classify_outcome v12b.
- `parser.py`: B080 (RE_280_ABREVIADO) testeado (+1 caso) y revertido por REE.
- `output/parser/csjn_casos.csv`: 5862 filas (sin cambio). Outcomes actualizados.
- `output/parser/csjn_casos_votos.csv`: 27336 filas (sin cambio).
- `output/diag/corpus_inadmisible_280.md`: 291 bloques extraídos.
- `output/diag/corpus_inadmisible_acordada_4.md`: 52 bloques extraídos.


## H066 (2026-05-24)

- `parser.py`: B077 — `_unhyphenate()` normaliza quiebres tipográficos en
  por_ello_text y considerando_text antes de classify_outcome. 85
  dispositivos corregidos, 229 outcomes finales afectados (simulación).
- `parser.py`: B078 — RE_ACORDADA_4_DIRECTA + año corto + `(?!\d)` guard +
  plural `arts.`. classify_outcome v11→v12. 1 FN recuperado (333_p1235).
- Outputs no regenerados (pendiente re-run).


## H065 (2026-05-24)

- `parser.py`: fix regex `art[íi]?culo?` → `(?:art\.?|art[íi]culo)` en
  RE_280_CONSIDERANDO, RE_280_LIBRE, RE_ART_117_CN. RE_ACORDADA_4 reescrito
  (cualquier art. del reglamento). Nuevo RE_ACORDADA_4_REGLAMENTO.
  classify_outcome v11 con merit guard. inadmisible_280: 41→278.
  inadmisible_acordada_4: 0→40. is_originaria: 462→478.
- `output/parser/csjn_casos.csv`: 5862 filas (outcomes cambiados, conteos estables).
- `output/parser/csjn_casos_votos.csv`: 27336 filas (sin cambio estructural).

## H064 (2026-05-24)

- `parser.py` (M09): constraint de zona en loop de votos — `lineas_excluir`
  reemplaza `lineas_dictamen`. ~500K líneas protegidas, 0 regresiones.
- `parser.py` (B010): RE_CONSIDERANDO `Considerando\s*[:.]\s*$` con
  `.search()` + guarda `por_ello_idx`. 1188 wc_considerando mejorados,
  62 is_originaria corregidos, 2 outcomes mejorados, 0 regresiones.
- `output/parser/csjn_casos.csv` — 5862 filas (sin cambio en conteo).
- `output/parser/csjn_casos_votos.csv` — 27336 filas.
- `output/parser/csjn_casos_zonas.csv` — 142030 segmentos (+60).

## H063 — 2026-05-24

### Fixed
- **B032 cerrado:** `RE_VOTO_HDR` y `RE_DISID_HDR` — agregado `|l[ao]s?`
  al grupo de artículos (L160, L165). +13 votos, +3 disidencias detectados
  (Argibay, tomos 329–332). Corrección de `n_votos_svoto`/`n_disidencias`
  en 16 casos. 0 regresiones.

### Added
- `scripts/auditoria/medir_voto_hdr.py`: medición de delta RE_VOTO_HDR
  viejo vs nuevo sobre corpus completo.
- `scripts/auditoria/verificar_considerando_dictamen.py`: validación de
  seguridad para fix B010 (RE_CONSIDERANDO con `.search()`).

### Métricas

| Métrica | H059 | H063 | Delta |
|---|---|---|---|
| casos | 5862 | 5862 | = |
| votos | 27336 | 27336 | = |
| segmentos | 141970 | 141970 | = |
| editorial | 135 | 135 | = |
| sin_firma | 34 | 34 | = |
| n_votos_svoto (Σ) | — | +13 | fix B032 |
| n_disidencias (Σ) | — | +3 | fix B032 |

## H061 — 2026-05-23

### Agregado
- `scripts/pipeline/parser_editorial.py`: nuevo módulo con
  `clasificar_editorial()` — detecta subtipos editoriales por
  títulos-mojón y openers (migrado de PoC H060).
- Columna `subtipo` en `csjn_casos_editorial.csv` (reemplaza `seccion`).
  135 secciones: 46 indice_general, 45 indice_partes,
  20 indice_legislacion, 18 indice_materias, 5 acordadas, 1 discurso.
- `output/catalogo/catalogo.csv` y `secciones_indices.csv`: catálogo
  regenerado desde cero (5862 filas, idéntico al archivado v14).

### Cambiado
- parser.py: `from parser_editorial import clasificar_editorial`
  reemplaza llamada a `extraer_secciones_editoriales()`.
- parser.py: −111 líneas (3051 → 2940).
- Outputs de catálogo y localizados sin sufijos de versión en nombre
  de archivo (git versiona).

### Eliminado
- parser.py: `extraer_secciones_editoriales()`,
  `_tipo_zona_editorial()`, `RE_EDITORIAL_ACORDADA`,
  `RE_EDITORIAL_DISCURSO`, `RE_EDITORIAL_INDICE` — migrados/reemplazados
  por `parser_editorial.py`.
- parser.py: `lineas_editorial` (dead code en 4 ubicaciones — siempre
  set vacío, el zonificador nunca produce zonas acordada/indice/discurso).
- Retenidos `RE_EDITORIAL_ANY` + `_es_marcador_editorial()` (Pista 4
  de `detectar_fin_real` — intocable).

### H059 — 2026-05-23
- Fix editorial: `acordada` eliminada como tipo en `_tipo_zona_editorial()`.
  67 FP (subsecciones del índice) remapeados a `"indice"`.
  Editorial: 182→53 secciones (49 indice, 4 discurso).
- Auditoría sin_dispositivo: 56/57 legítimos, 1 recuperable (331_p1013).
- 0 regresiones en casos/votos/zonas/sin_firma.

# Changelog

Registro de cambios del proyecto corpus-csjn: parser, auditor, cruzador y documentación.

## H063 — 2026-05-24

### Fixed
- **B032 cerrado:** `RE_VOTO_HDR` y `RE_DISID_HDR` — agregado `|l[ao]s?`
  al grupo de artículos (L160, L165). +13 votos, +3 disidencias detectados
  (Argibay, tomos 329–332). Corrección de `n_votos_svoto`/`n_disidencias`
  en 16 casos. 0 regresiones.

### Added
- `scripts/auditoria/medir_voto_hdr.py`: medición de delta RE_VOTO_HDR
  viejo vs nuevo sobre corpus completo.
- `scripts/auditoria/verificar_considerando_dictamen.py`: validación de
  seguridad para fix B010 (RE_CONSIDERANDO con `.search()`).

### Métricas

| Métrica | H059 | H063 | Delta |
|---|---|---|---|
| casos | 5862 | 5862 | = |
| votos | 27336 | 27336 | = |
| segmentos | 141970 | 141970 | = |
| editorial | 135 | 135 | = |
| sin_firma | 34 | 34 | = |
| n_votos_svoto (Σ) | — | +13 | fix B032 |
| n_disidencias (Σ) | — | +3 | fix B032 |

## H061 — 2026-05-23

### Agregado
- `scripts/pipeline/parser_editorial.py`: nuevo módulo con
  `clasificar_editorial()` — detecta subtipos editoriales por
  títulos-mojón y openers (migrado de PoC H060).
- Columna `subtipo` en `csjn_casos_editorial.csv` (reemplaza `seccion`).
  135 secciones: 46 indice_general, 45 indice_partes,
  20 indice_legislacion, 18 indice_materias, 5 acordadas, 1 discurso.
- `output/catalogo/catalogo.csv` y `secciones_indices.csv`: catálogo
  regenerado desde cero (5862 filas, idéntico al archivado v14).

### Cambiado
- parser.py: `from parser_editorial import clasificar_editorial`
  reemplaza llamada a `extraer_secciones_editoriales()`.
- parser.py: −111 líneas (3051 → 2940).
- Outputs de catálogo y localizados sin sufijos de versión en nombre
  de archivo (git versiona).

### Eliminado
- parser.py: `extraer_secciones_editoriales()`,
  `_tipo_zona_editorial()`, `RE_EDITORIAL_ACORDADA`,
  `RE_EDITORIAL_DISCURSO`, `RE_EDITORIAL_INDICE` — migrados/reemplazados
  por `parser_editorial.py`.
- parser.py: `lineas_editorial` (dead code en 4 ubicaciones — siempre
  set vacío, el zonificador nunca produce zonas acordada/indice/discurso).
- Retenidos `RE_EDITORIAL_ANY` + `_es_marcador_editorial()` (Pista 4
  de `detectar_fin_real` — intocable).

### H059 — 2026-05-23
- Fix editorial: `acordada` eliminada como tipo en `_tipo_zona_editorial()`.
  67 FP (subsecciones del índice) remapeados a `"indice"`.
  Editorial: 182→53 secciones (49 indice, 4 discurso).
- Auditoría sin_dispositivo: 56/57 legítimos, 1 recuperable (331_p1013).
- 0 regresiones en casos/votos/zonas/sin_firma.

## H058 — 2026-05-22

### B077 cerrado: secciones editoriales detectadas y extraídas

- **Nueva Pista `editorial_siguiente`** en `detectar_fin_real`:
  corta el último caso de cada archivo antes de acordadas/índices/
  discursos. Regex `RE_EDITORIAL_ANY` (excluye `ACORDADAS` standalone
  por FP en sumarios temáticos, caso testigo 339_p933).
- **Nuevo output canónico:** `csjn_casos_editorial.csv` — 182
  secciones editoriales en 46 archivos. Función
  `extraer_secciones_editoriales()` independiente del parser.
- **Regex nuevos:** `RE_EDITORIAL_ACORDADA`, `RE_EDITORIAL_DISCURSO`,
  `RE_EDITORIAL_INDICE`, `RE_EDITORIAL_ANY` + helpers
  `_es_marcador_editorial()`, `_tipo_zona_editorial()`.
- **Explorador editorial:** `patch_explorador_editorial.py`
  (standalone Streamlit, visualiza secciones editoriales por tomo).
- **Revertido:** zonas editoriales en zonificador (B078, regresión
  sin_firma 34→74 por `ACORDADAS` en sumarios temáticos).

### Métricas

| Métrica | H057 | H058 | Delta |
|---|---|---|---|
| casos | 5862 | 5862 | = |
| votos | 27335 | 27336 | +1 |
| segmentos | 142615 | 141970 | -645 |
| editorial | — | 182 | nuevo |
| sin_firma | 34 | 34 | = |
| sin_dispositivo | 97 | 57 | -40 |


## H057 (2026-05-21)

### Fixed
- **B076:** Firma espuria en sumarios. Flag `_en_sumario` en Pasada 1
  de `zonificar_bloque()` suprime `firma_linea` dentro de zonas sumario.
  -256887 wc firma, +226902 wc sumario, +32192 wc cuerpo.
  Segmentos: 147781 → 142615 (-5166). sin_firma: 35 → 34.
  520 casos afectados (tomos 329-342).

### Added
- **B077:** Registrado en DEUDA_TECNICA. Fronteras de caso absorben
  secciones editoriales (acordadas, discursos, índices) al final de tomos.

## H056 (2026-05-21)

### parser.py
- **Pasada 3b** (`zonificar_bloque()`): nuevo post-pass que revierte
  `residuo_caso_anterior` → `cuerpo` cuando el bloque no tiene
  ninguna zona en `{apertura, cuerpo, dictamen, sumario}`. Fix para
  37 fallos per curiam cuyo cuerpo argumentativo quedaba enterrado en
  residuo. +24,582 wc recuperados.
- **RE_DATOS_PARTES**: removido `Ministerio` del patrón regex.
  Eliminaba falsos epilogos en texto argumentativo ("Ministerio de
  Economía...", "ministerio legis..."). -171 segmentos. Los epilogos
  legítimos ("Ministerio Público: Dra. Monti") se mantienen porque
  otros marcadores previos (Recurso, Profesionales) ya abren la zona.

### exploradorv4.py → exploradorv5.py
- Columnas `Epi` (wc epilogo) y `Res` (wc residuo) en tabla, con
  flag `⚠` para outliers (E >500 wc, R >300 wc).
- Checkboxes de filtro `⚠ Epilogo > 500 wc` y `⚠ Residuo > 300 wc`.
- Presets de zona: `📎 Epilogo`, `🗑️ Residuo`, `✒️ Firma`.
- Función `compute_zona_wc()` para agregar wc por zona por caso.

### Métricas post-H056
| Métrica          | H055      | H056      | Delta   |
|------------------|----------:|----------:|--------:|
| Casos            |     5862  |     5862  |       0 |
| Votos            |    27335  |    27335  |       0 |
| Segmentos zonas  |   147952  |   147781  |   -171  |
| sin_firma        |       35  |       35  |       0 |


## H055 — 2026-05-21

### Agregado
- Zona `residuo_caso_anterior` en `zonificar_bloque()`: Pasada 3
  post-propagación reclasifica todo intersticio antes de la primera
  zona semántica. Lógica equivalente al `catch_all_inicio` del visor
  (líneas 313-325), portada al parser como dato estructural.
- `lineas_residuo` en `procesar_archivo()`: derivado de `_zonas_linea`,
  excluido de `lineas_mayoria` (ambas ramas: con/sin votos
  individuales). Impacto: `word_count` y `wc_mayoria` excluyen
  residuo; `wc_votos` y `wc_dictamen` sin cambio.
- `scripts/explorador/exploradorv4.py`: explorador Streamlit con
  zonas reales del parser (colores por zona, toggles
  mostrar/ocultar, resumen de zonas por caso, presets "Todas"/"Solo
  fallo").
- `scripts/auditoria/H055/poc_h055_residuo.py`: PoC diagnóstico
  de residuo inicial.
- `scripts/auditoria/H055/diagnostico_epilogo.py`: frecuencia de
  marcadores de epílogo en el corpus.
- `scripts/auditoria/H055/poc_causa_fix.py`: PoC impacto de
  restringir `^Causa` en `RE_DATOS_PARTES`.
- `scripts/auditoria/H055/extraer_epilogos_muestra.py`: extractor
  de epilogos + residuos para inspección visual.

### Cambiado
- `RE_DATOS_PARTES`: `Causa` → `Causa\s*:` (requiere dos puntos).
  Elimina falsos epilogos donde "causa" al inicio de línea
  argumentativa disparaba zona epilogo dentro de votos y cuerpo.
- Docstring de `zonificar_bloque()` actualizado: lista
  `residuo_caso_anterior` entre zonas posibles, documenta Pasada 3
  y la exclusión del word_count.

### Métricas

| Métrica                    |       Pre |      Post |      Delta |
|----------------------------|----------:|----------:|-----------:|
| Casos                      |      5862 |      5862 |          0 |
| Votos                      |     27335 |     27335 |          0 |
| sin_firma                  |        35 |        35 |          0 |
| Segmentos zonas            |    149512 |    147952 |      −1560 |
| WC total corpus (fallos)   | 12327080  | 11271324  | −1055756   |
| Epilogo total (wc)         |  1826369  |  1213887  |  −612482   |
| Fallos con residuo reclas. |         — |      5152 |      (91%) |
| Segmentos residuo          |         — |      7677 |          — |
| Casos con epilogo reducido |         — |       871 |          — |

Trayectoria sin_firma (sin cambio):
813→782→503→481→449→438→425→422→406→148→114→113→76→74→69→38→35.

## H053 — 2026-05-21

### Agregado
- `extraer_segmentos()` en parser.py: extrae segmentos contiguos de
  zonas con fronteras y word count.
- `csjn_casos_zonas.csv`: tercer output canónico del parser
  (149512 segmentos, schema: caso_id_canonico, tomo, zona, segmento,
  linea_ini, linea_fin, n_lineas, wc).
- Argumento `--output-zonas` en parser.py.
- `procesar_archivo()` retorna 4-tupla (casos, votos, zonas,
  desconocidos).

### Cambiado
- Búsqueda de fecha Caso (b): excluye líneas con zona "dictamen"
  (guarda defensiva, 0 impacto empírico).
- Eliminada NOTA de mejora futura en parser.py (implementada).

### Diagnóstico (sin patch)
- Firma zonificada: 15 discrepantes analizados. 10 irrecuperables
  (sin_dispositivo), 3 falsos positivos del zonificador (headers de
  sumario), 2 genuinamente complejos (ROI insuficiente: 35→33).
  Piso sin_firma ~17 confirmado.


## H052 — 2026-05-22

### Integración dictamen zonificado (Refacción C Paso 3)

**`zonificar_bloque()` enriquecido:**
- Retorna `(list[str], list[tuple])` en vez de `set(zonas)`.
  La lista por línea es la fuente canónica de fronteras de zona.
- Guarda dictamen: dentro de zona dictamen, solo `apertura` y `fecha`
  (sin apertura futura) cierran la zona. Suprime ~486 falsos positivos
  de dispositivo/firma del Procurador.
- Anclas nuevas: `RE_VISTOS` ("Vistos los autos"), `RE_REMISION`
  ("–Del dictamen/precedente...").

**`lineas_dictamen` derivado de zonas:**
- Reemplaza el loop `en_dictamen` (v12-v17) que tenía un bug: el
  `continue` dentro de `en_dictamen` saltaba la detección de votos y
  dispositivo. Si el dictamen no cerraba bien, todo el bloque quedaba
  como dictamen, inflando `wc_dictamen` y deflactando `wc_mayoria`.
- Afectaba ~3254 casos. Corregido.

**3 nuevos `sumario_editorial`:** 340_p232, 340_p538, 344_p325.
Detectados por las anclas RE_VISTOS/RE_REMISION.

**Métricas post-H052:**
- Corpus: 5862 casos (5668 fallos + 34 sumario_editorial + 160 sumario_con_link).
- sin_firma: 35 (era 38). Trayectoria: ...→69→38→35.
- Votos: 27335 (sin cambio).
- wc_dictamen: corregido en 3254 casos.



## H051 — 2026-05-21

### Refacción C: Zonificador de bloques (Paso 1 + Paso 2)

**Nuevo:** función `zonificar_bloque()` integrada en `parser.py`.
  Clasifica cada línea del bloque en zonas: sumario, dictamen, apertura,
  cuerpo, dispositivo, firma, voto_separado, epilogo, header_pagina.
  Algoritmo de 3 pasadas (headers → anclas → propagación).
  Concordancia con parser actual: firma 99.7%, dispositivo 99.6%.

**Nuevo:** `tipo_entrada="sumario_editorial"` para bloques sin zona de
  cuerpo, dispositivo ni firma. 31 casos reclasificados, 0 regresiones.

**Validación:** catálogo exhaustivo confirmado (0 fallos no catalogados
  en corpus, validado contra 5855 aperturas).

### Métricas

| Métrica | Pre-H051 | Post-H051 |
|---|---|---|
| sin_firma | 69 | 38 |
| tipo_entrada=fallo | 5702 | 5671 |
| tipo_entrada=sumario_editorial | 0 | 31 |
| tipo_entrada=sumario_con_link | 160 | 160 |
| Votos | 27335 | 27335 |
| Cobertura firma (fallos) | 98.8% | 99.3% |
| Regresiones | — | 0 |

Trayectoria sin_firma: ...→76→74→69→**38**.

### Scripts de auditoría (scripts/auditoria/H051/)

- `poc_diagnostico_firma_h051.py` — diagnóstico modos de falla
- `poc_zonificador_h051.py` — zonificador standalone con reportes
- `poc_sumario_editorial_h051.py` — validación pre-patch
- `conteo_aperturas_h051.py` — conteo RE_APERTURA vs catálogo
- `aperturas_huerfanas_h051.py` — clasificación de aperturas huérfanas
- `patch_zonificador_h051.py` — script de integración del patch



### B072: 15 conjueces en JUECES_CONOCIDOS (commit `bfad045`)

- 15 entradas nuevas en JUECES_CONOCIDOS y `_RE_FIRMA_COMPLETA`:
  García Lema, Rabbi-Baldi Cabanillas, Méndez, Montesi, Cossio,
  Pérez Petit, Romano, Petra Fernández, Chausovsky, Schiffrin,
  Aguilar, Pérez Tognola, Corcuera, Andalaf Casiello, Fernández Gómez.
- 21 mejoras, 1 regresión aceptada (346_p610).
- sin_firma: 76 → 74. Votos: 27303 → 27325.

### B073: cerrado sin fix

- 451 lfr_cambio de B070 verificados: 0 problemas.

### Clasificación sin_firma

- 74 sin_firma clasificados en 4 categorías.
- Texto del corpus extraído para inspección manual.

### B074: investigado, no committeado

- Guarda posicional en firma_actual: 13 mejoras pero 7 regresiones.
- Causa de regresiones no identificada. Queda abierto.


### H047 (2026-05-20)

- **fix(A001):** fallback `buscar_firma_inversa()` en `procesar_archivo`.
  Cuando el flujo normal no encuentra firma (`por_ello_idx=None` o
  `collect_firma_lines` vacío), busca desde el final del bloque hacia
  atrás con guardas: zona de fallo obligatoria, span ≥ 20 líneas,
  filtro zona post-firma (`RE_DATOS_PARTES`), retroceso ≤ 80 líneas.
  Funciones nuevas en parser.py: `buscar_firma_inversa()`,
  `_encontrar_zona_fallo()`, `RE_DATOS_PARTES`.
  34 mejoras, 0 regresiones. sin_firma: 148 → 114.
  Votos: 26959 → 27098. Cobertura firma: 97.4% → 98.0%.

- **fix(A001b):** `_encontrar_zona_fallo()` usa PRIMERA apertura en
  vez de última. Evita envenenamiento cuando el bloque arrastra
  residuo del caso siguiente con su propio "FALLO DE LA CORTE SUPREMA".
  Fecha/considerando/vistos restringidos a primera mitad del bloque.
  1 mejora (329_p317), 0 regresiones. sin_firma: 114 → 113.
  Votos: 27098 → 27103.

- **auditoria:** poc_a001_v1.py, poc_a001b_v1.py, diff_a001.py.
  Auditoría visual 80 casos (seed 420): 0 discrepancias.

### H046 (2026-05-20)

- **fix(B069):** eliminada búsqueda hacia atrás de Pista 1 en
  `detectar_fin_real()`. Pista 1 buscaba `primer_token_siguiente`
  desde `lfc` hasta `li+5` (bloque entero). Tokens genéricos
  (ANSES, Banco, Fisco, Provincia) y apellidos comunes (Oyarbide,
  Carmen, González) matcheaban en cuerpo argumentativo, Vistos los
  autos y firmas de jueces, truncando centenares de líneas y
  perdiendo firma + dispositivo. Fix: mantener solo búsqueda hacia
  adelante (`lfc+1` → `limite_adelante`). 277 mejoras, 4 regresiones
  aceptadas. sin_firma: 406 → 148. Cobertura firma: 92.9% → 97.4%.
  Votos: 25603 → 26959.

- **bat:** agregado `correr_parser.bat` para ejecución rápida del
  pipeline.



## H044 (2026-05-19)

### Fix
- **B067:** Tier 3 dispositivo retry sin techo. Cuando Tier 1+2 no
  encuentran dispositivo dentro del techo de `inicio_votos_indiv`,
  Tier 3 repite la búsqueda sin techo sobre todo el bloque.
  17 mejoras, 0 regresiones. sin_firma: 422 → 406 (-16).

### Invalidado
- **B066:** los ~85 "headers reales" con "juez/jueza" del inventario
  H043 eran citas jurisprudenciales wrapeadas por OCR al inicio de
  línea (42/42 validados como citas, 0 headers reales). No requiere
  fix.

### Hallazgos
- 12% del corpus (669 casos) tiene votos-antes-de-dispositivo: variante
  estructural donde los votos individuales se redactan antes del "Por
  ello" colectivo y la firma de la mayoría.
- `firma_end` pre-computado funciona como delimitador de zona (92.6%
  cobertura, p50=7 líneas del dispositivo).
- Opción D (reordenamiento del pipeline) invalidada empíricamente por
  la variante votos-antes-de-dispositivo.


## [H042] - 2026-05-18
### Fixed
- **B055 firma truncada/contaminada** (`collect_firma_lines`): eliminado
  `max_lines=40`; guarda de continuación por texto acumulado
  (`_RE_FIRMA_COMPLETA` regex de apellidos + calificador + punto);
  tolerancia a 1 línea vacía intercalada. 1262 mejoras, 0 regresiones
  reales. Commit `e258f66`.
### Added
- Constante `_RE_FIRMA_COMPLETA` en parser.py (regex de apellidos
  conocidos para detección de firma completa).
### Documented
- B061 (RE_DISID_HDR multi-línea), B062 (juez en dispositivo),
  B063 (conjueces faltantes), B064 (Otero encoding), B065 (validación
  firma↔votos).

### 2026-05-18 — H040: guardas de exclusión en Pista 2 de detectar_fin_real
**Fix:** en `detectar_fin_real`, Pista 2 usaba `linea_es_header_sumario`
directamente para detectar el inicio del sumario del caso siguiente.
La función matcheaba falsos positivos en la zona de firma: líneas como
"ARGIBAY (en disidencia)." pasan porque empiezan con ≥5 mayúsculas y
terminan en punto. Fix: nueva función `linea_es_header_sumario_guardado`
que excluye firmas (`linea_es_firma_de_juez`), calificadores
(`RE_CALIFICADOR`), headers de página (`RE_PAGE_HEADER`), marcadores de
apertura (`RE_APERTURA`, `RE_DICT_HDR`, "DICTAMEN") y headers de
voto/disidencia (`RE_HEADER_VOTO_DISIDENCIA`) antes de aceptar el match.
**Diagnóstico previo:** comparación cuantitativa de `linea_es_header_sumario`
(parser) vs `es_header_sumario_auditoria` (auditor) sobre 1.239.055 líneas
en la zona Pista 2: 124 falsos positivos del parser (38 firma-related),
10.740 matches reales compartidos. Scripts en `scripts/diagnostico/`.
**Impacto:** 32 casos recuperados (sin_firma 481 → 449). 0 regresiones.
Cobertura firma: 91.6% → 92.1%. 169 casos con n_jueces corregido,
55 con voting_pattern enriquecido (unanime → disidencia/segun_su_voto).
**Líneas modificadas:** `parser.py`, nueva función
`linea_es_header_sumario_guardado` (~línea 1151, 20 líneas) + 2 líneas
en `detectar_fin_real` Pista 2 (~líneas 1292-1295).

### 2026-05-18 — H039: 5 variantes de dispositivo nuevas
**Fix:** agregar 5 variantes a `RE_DISPOSITIVO_VARIANTES` en `parser.py`:
`por_lo_expresado`, `por_las_razones`, `por_las_consideraciones`,
`oido_el`, `que_por_ello`. Son fórmulas institucionales de apertura del
dispositivo no cubiertas por las variantes originales. Detectadas mediante
diagnóstico de los 249 casos sin_dispositivo+con_apertura, clasificados
en 77 B1a (formato no reconocido) y 172 B1b (truncamiento).
**Impacto:** 22 casos recuperados (sin_firma 503 → 481). 0 regresiones.
Cobertura firma: 91,2% → 91,6%.
**Líneas modificadas:** `parser.py`, lista `RE_DISPOSITIVO_VARIANTES`
(~línea 90). 6 líneas agregadas (5 variantes + comentario).
**Variantes evaluadas y descartadas (falsos positivos en forward):**
- `en_las_condiciones`: 40 regresiones outcome (frase argumentativa común).
- `por_lo_tanto`: 17 regresiones outcome.
- `en_atencion`: 17 regresiones outcome.
- `que_de_conformidad`: 3 regresiones outcome, 0 mejoras.
**Reversa desde votos testeada con 9 variantes:** 193 cambios outcome
(peor que forward). Confirma hallazgo H038.


### 2026-05-18 — H038: Fix B059 forward con validación de firma

**Fix:** en la búsqueda de dispositivo post-apertura, buscar el primer
match de `detectar_apertura_dispositivo` que tenga `linea_es_firma_de_juez`
en las 40 líneas siguientes. Si ningún match tiene firma, usa el primero
como fallback (comportamiento pre-fix, sin regresión). Resuelve falsos
positivos donde variantes débiles ("en consecuencia", "de conformidad",
"por lo expuesto") matcheaban texto argumental antes del dispositivo real.

**Impacto:** 279 casos recuperados (sin_firma 782 → 503). 0 regresiones.
Cobertura firma: 86.3% → 91.2%.

**Líneas modificadas:** `parser.py`, bloque de búsqueda de dispositivo
(~línea 1662). 18 líneas reemplazan 8.

**Estrategias evaluadas y descartadas:**
- Reversa pura: 278 mejoras, 86 regresiones (dispositivos de votos/resoluciones secundarias).
- Reversa desde inicio_votos_indiv: 146 mejoras, 8 regresiones.
- Reversa desde votos + firma: 147 mejoras, 7 regresiones.
- Forward + firma (elegida): 280 mejoras, 0 regresiones.

### 2026-05-18 — H036: Backstop dictamen con RE_APERTURA

**Fix:** en el loop de detección de dictamen de `procesar_archivo`, si
`en_dictamen=True` y la línea matchea `RE_APERTURA` ("FALLO/SENTENCIA
DE LA CORTE SUPREMA"), cerrar el dictamen sin consumir la línea. Evita
que dictámenes largos (donde `len(prev) >= 80` impide el cierre por
fecha) consuman el cuerpo del fallo, el dispositivo y la firma.

**Impacto:** 31 casos recuperados (sin_firma 813 → 782). 0 regresiones.
6 cambios neutros (5 B059 expuestos + 1 corrección de dispositivo).
Cobertura firma: 85.7% → 86.3%.

**Líneas modificadas:** `parser.py`, bloque `elif en_dictamen:` (~línea
1601). 7 líneas de código agregadas.

### Fix B013 — Búsqueda anclada de dispositivo (2026-05-18, H035)

- Detección de dispositivo movida fuera del loop principal a pasada
  separada con cascada: apertura_rel → dictamen_end+1 → 0.
- Techo en inicio_votos_indiv solo cuando votos son post-apertura.
- 302 casos con dispositivo prematuro resueltos.
- n_jueces=1 baja de 114 a 21; n_jueces 5-7 sube +162 casos.

---
## 2026-05-17 — visor_auditoria.py + auditar_fallo v1.0.0
- `scripts/visor/visor_auditoria.py`: nuevo script de visualización
  compacta de outputs de `auditar_fallo.py`. Agrupa spans por tipo,
  silencia headers embebidos y `catch_all_inicio` por posición.
  Opciones completas: `--solo`, `--excluir`, `--incluir`, `--tomo`,
  `--pagina`, `--con-alertas`, `--formato` (md/txt/csv), `--preview`,
  `--resumen`, `--stats`, `--stdout`, `--output`.
  Output default: `output/visor/<nombre>_vista.md`.
- `scripts/auditoria/auditar_fallo.py`: `__version__ = "1.0.0"`.
  Encabezado MD ahora incluye `Versión` y `Seed` (cuando aplica).
- `.gitignore`: agrega `archivo/auditoria/` y `output/visor/`.
- Reorganización: outputs viejos de `output/auditoria/auditar_fallo/`
  movidos a `archivo/auditoria/auditar_fallo/`.
---

## 2026-05-16 — Fix B049 Var-A: concatenar carátula partida en `detectar_caratula` (H028)

Fix en `scripts/auditoria/auditar_fallo.py`. `detectar_caratula` retrocedía
una sola línea desde el primer header de sumario; en casos de carátula partida
por salto de página devolvía solo la segunda mitad. Fix en Estrategia 1 y
Estrategia 2: si la candidata no tiene `c/`, `s/` ni `|` y no termina en
punto, busca la línea anterior y concatena con manejo de silabación. Guardia:
la línea anterior no debe ser mes calendario solo, no debe empezar con `V.`,
no debe terminar en punto ni empezar en minúscula. Validado con seed 15052026,
n=80: 7 mejoras, 0 regresiones. Var-B (340_p1551) pendiente. No afecta corpus
productivo. Detalle en BITACORA H028.

## 2026-05-16 — Documentación H027: refinamiento post-Fase A continuación

Tres commits de documentación:
- `GRAMATICA_DEL_FALLO.md`: refinamiento post-Fase A continuación (paralelo
  borde superior ↔ epílogo, HN3 → HN3').
- `BITACORA.md`: append H027 — lectura completa del auditor + mapeo
  producción × auditor (Fase B).
- `DEUDA_TECNICA.md`: B049 mecanismo refinado, B050/B051 nuevos, M07/M08
  nuevos, conteos del resumen ejecutivo actualizados.

## 2026-05-16 — Documentación H025: reflexión arquitectónica + revert

Commits de documentación sobre páginas compartidas y `detectar_fin_real`:
- `GRAMATICA_DEL_FALLO.md`: propuesta arquitectónica de parser por gramática
  del fallo + diálogo entre vecinos.
- `BITACORA.md`: H025 — reflexión arquitectónica, dos manifestaciones de B045.
- `DEUDA_TECNICA.md`: B045 refinado con manifestaciones A/B, B046 nuevo,
  B018 nota, M01 ampliada.
- `PIPELINE.md`: H025 — 4 fricciones nuevas/ampliadas.
- Intento fallido de verificación empírica B046 en 346_p1205 (commiteado,
  revertido y documentado honestamente al cierre).

---

## 2026-05-15 — Documentación H022-H024: verificación mecanismos B022/B025/B044/B045

Commits de documentación sobre verificación de bugs contra `.md` crudo:
- `DEUDA_TECNICA.md`: B045 nuevo (causa raíz arquitectónica), B044 nuevo,
  B022 y B025 con estado `confirmado_mecanismo`. B018 causa raíz refinada,
  B022 variante 2, B043 nuevo.
- `BITACORA.md`: H022 spot-check 7 testigos + H023 verificación contra
  `parser.py` (M3 refutado, M2 confirmado) + H024 verificación M5/M4/M1
  + 346_p1205, hallazgo arquitectónico B045.

## 2026-05-15 — feat(auditoria): --seed y wrapper tabular para auditar_fallo

- `feat`: agregar `--seed` a `auditar_fallo.py` para muestreo reproducible.
- `feat`: wrapper `tabular_senales_lote` para análisis en lote.
- `docs`: H021 — infraestructura auditoría persistencia. H020 — flag M05 +
  plan auditoría. `DEUDA_TECNICA.md`: reescritura canónica B001-B042 + M01-M08.

---

## 2026-05-14 — Inventario y limpieza del repositorio (Fase 1 y 2)

Reorganización documental en varias fases:
- Rescate de análisis a rama viva, archivado de scripts históricos.
- READMEs de `scripts/` y subdirectorios.
- Deduplicación de entradas en BITACORA.
- Untrack de prompts de continuación (scaffolding personal, no producto).
- Rediagnóstico §4.6.b contra CSV vivo; descarte de herramienta paralela
  (`auditoria_4_6_b_prefix.py` archivado, `diagnostico_4_6_b_cluster.py`
  eliminado). Convención: `scripts/diagnostico/` para diagnósticos
  cuantitativos sobre CSVs; diagnóstico fino del corpus vía
  `scripts/auditoria/auditar_fallo.py`.

---

## 2026-05-09 — fix(parser) + fix(cruzador): RE_APERTURA y bug pg_fin+1

Dos fixes con impacto en corpus productivo:
- `fix(cruzador)`: resuelto bug `pg_fin+1` (§3.6.a) en
  `cruzar_catalogo_y_mapa.py`. Output regenerado.
- `fix(parser)`: `RE_APERTURA` tolerante a doble espacio + hallazgo hojas
  complementarias tomos 331-334.
- `fix(cruzador)`: §3.6.e Fase 1 — resolver `pagina_fin_no_en_mapa` por
  hojas complementarias.
- Docs: PIPELINE cerrado §3 y §4; HALLAZGOS reorganizado.
- BITACORA: sesiones 2026-05-09 nocturna (validación H018 random-80 + F012)
  y 2026-05-10 (refinación de hallazgos).

## 2026-05-08 — feat(auditoria): auditar_fallo.py v1

- `auditar_fallo.py` v1: módulo de auditoría manual del corpus CSJN.
- Fix paths default + corrida random 50. F007 nuevo. Estrategia
  auditor→parser (H015).
- Docs: H014/H015, H016 (punto ciego del auditor), H017 (diseño detector
  amputación inferior), H018 (diseño detector borde inferior, implementación
  pospuesta, F010/F011 nuevos).

---

## 2026-05-03 — Fix 1: V1 como fuente primaria de `case_name_cuerpo`

- Cobertura `case_name_cuerpo` sube de 48.3 % a 84.1 %, 0 regresiones.
- Fix 1 commiteado en CSV productivo. Snapshots movidos a
  `archivo/snapshots_ad_hoc/`. Detalle en
  `docs/analisis_forense_pipeline.md` §XX-XXI.

---

## 2026-05-02 — Reorganización estructural del proyecto + re-corrida pipeline

- Reorganización estructural de directorios.
- Re-corrida pipeline post-migración: 5.819 fallos, 21.876 votos
  (genera `csjn_casos_votos.csv`). Validación funcional OK.
- `.gitattributes`: forzar LF en `.py/.md/.csv/.txt`, CRLF en `.ps1`.
- Actualización de paths en `scripts/pipeline/` (15 reemplazos, sin
  cambios de lógica de runtime).

---

## 2026-05-01 — v17 beta (descartada) + fix catálogo

- `construir_catalogo_v15.py`: fix detección inicio de índice de nombres
  en tomos modernos.
- v17 beta v1 conservado; v17 beta v2 descartada (rollback protocol
  documentado en CHANGELOG anterior). Scripts diagnósticos movidos a
  `scripts/diagnosticos/`.

---

## 2026-04-30 — v16 fix1 + merge v17 + outputs pipeline

- Fix 1 en `construir_catalogo.py` (sacar `-1` en línea 341): resuelve
  página compartida. Output: `csjn_casos_v16_fix1.csv` con 175 mejoras
  `sin_firma→firma`.
- Merge branch `v17`.
- Changelog reconstruido v1-v17 (`docs/changelog_parser.md`).

---

## Versiones anteriores del parser (v10-v16)

Ver `docs/changelog_parser.md` y historial de git (`git log --oneline`).

## H053 — 2026-05-21

### Agregado
- `extraer_segmentos()` en parser.py: extrae segmentos contiguos de
  zonas con fronteras y word count.
- `csjn_casos_zonas.csv`: tercer output canónico del parser
  (149512 segmentos, schema: caso_id_canonico, tomo, zona, segmento,
  linea_ini, linea_fin, n_lineas, wc).
- Argumento `--output-zonas` en parser.py.
- `procesar_archivo()` retorna 4-tupla (casos, votos, zonas,
  desconocidos).

### Cambiado
- Búsqueda de fecha Caso (b): excluye líneas con zona "dictamen"
  (guarda defensiva, 0 impacto empírico).
- Eliminada NOTA de mejora futura en parser.py (implementada).

### Diagnóstico (sin patch)
- Firma zonificada: 15 discrepantes analizados. 10 irrecuperables
  (sin_dispositivo), 3 falsos positivos del zonificador (headers de
  sumario), 2 genuinamente complejos (ROI insuficiente: 35→33).
  Piso sin_firma ~17 confirmado.

## H059 — 2026-05-23

### Cambiado
- `RE_EDITORIAL_ACORDADA`: eliminada rama `ACORDADAS\s*$` (FP en
  subsecciones del índice).
- `_tipo_zona_editorial()`: `RE_EDITORIAL_ACORDADA` ahora devuelve
  `"indice"` en vez de `"acordada"`. Las 67 secciones clasificadas
  como acordada eran todas FP — subsecciones del índice que listaban
  acordadas del tomo. Se fusionan con los índices adyacentes.
- `csjn_casos_editorial.csv`: 182→53 secciones (49 indice,
  4 discurso, 0 acordada).
- `procesar_archivo()` retorna 5-tupla (casos, votos, zonas,
  editorial, desconocidos) — sin cambios respecto a H058.

### Diagnóstico (sin patch)
- Auditoría sin_dispositivo: 56/57 legítimos, 1 recuperable
  (`331_p1013`, "Por ello" mid-line en considerando). No prioritario.
- Propuesta `parser_editorial.py` como módulo separado evaluada
  para H060 (B079 ampliado).

## H058 — 2026-05-22

### B077 cerrado: secciones editoriales detectadas y extraídas

- **Nueva Pista `editorial_siguiente`** en `detectar_fin_real`:
  corta el último caso de cada archivo antes de acordadas/índices/
  discursos. Regex `RE_EDITORIAL_ANY` (excluye `ACORDADAS` standalone
  por FP en sumarios temáticos, caso testigo 339_p933).
- **Nuevo output canónico:** `csjn_casos_editorial.csv` — 182
  secciones editoriales en 46 archivos. Función
  `extraer_secciones_editoriales()` independiente del parser.
- **Regex nuevos:** `RE_EDITORIAL_ACORDADA`, `RE_EDITORIAL_DISCURSO`,
  `RE_EDITORIAL_INDICE`, `RE_EDITORIAL_ANY` + helpers
  `_es_marcador_editorial()`, `_tipo_zona_editorial()`.
- **Explorador editorial:** `patch_explorador_editorial.py`
  (standalone Streamlit, visualiza secciones editoriales por tomo).
- **Revertido:** zonas editoriales en zonificador (B078, regresión
  sin_firma 34→74 por `ACORDADAS` en sumarios temáticos).

### Métricas

| Métrica | H057 | H058 | Delta |
|---|---|---|---|
| casos | 5862 | 5862 | = |
| votos | 27335 | 27336 | +1 |
| segmentos | 142615 | 141970 | -645 |
| editorial | — | 182 | nuevo |
| sin_firma | 34 | 34 | = |
| sin_dispositivo | 97 | 57 | -40 |


## H057 (2026-05-21)

### Fixed
- **B076:** Firma espuria en sumarios. Flag `_en_sumario` en Pasada 1
  de `zonificar_bloque()` suprime `firma_linea` dentro de zonas sumario.
  -256887 wc firma, +226902 wc sumario, +32192 wc cuerpo.
  Segmentos: 147781 → 142615 (-5166). sin_firma: 35 → 34.
  520 casos afectados (tomos 329-342).

### Added
- **B077:** Registrado en DEUDA_TECNICA. Fronteras de caso absorben
  secciones editoriales (acordadas, discursos, índices) al final de tomos.

## H056 (2026-05-21)

### parser.py
- **Pasada 3b** (`zonificar_bloque()`): nuevo post-pass que revierte
  `residuo_caso_anterior` → `cuerpo` cuando el bloque no tiene
  ninguna zona en `{apertura, cuerpo, dictamen, sumario}`. Fix para
  37 fallos per curiam cuyo cuerpo argumentativo quedaba enterrado en
  residuo. +24,582 wc recuperados.
- **RE_DATOS_PARTES**: removido `Ministerio` del patrón regex.
  Eliminaba falsos epilogos en texto argumentativo ("Ministerio de
  Economía...", "ministerio legis..."). -171 segmentos. Los epilogos
  legítimos ("Ministerio Público: Dra. Monti") se mantienen porque
  otros marcadores previos (Recurso, Profesionales) ya abren la zona.

### exploradorv4.py → exploradorv5.py
- Columnas `Epi` (wc epilogo) y `Res` (wc residuo) en tabla, con
  flag `⚠` para outliers (E >500 wc, R >300 wc).
- Checkboxes de filtro `⚠ Epilogo > 500 wc` y `⚠ Residuo > 300 wc`.
- Presets de zona: `📎 Epilogo`, `🗑️ Residuo`, `✒️ Firma`.
- Función `compute_zona_wc()` para agregar wc por zona por caso.

### Métricas post-H056
| Métrica          | H055      | H056      | Delta   |
|------------------|----------:|----------:|--------:|
| Casos            |     5862  |     5862  |       0 |
| Votos            |    27335  |    27335  |       0 |
| Segmentos zonas  |   147952  |   147781  |   -171  |
| sin_firma        |       35  |       35  |       0 |


## H055 — 2026-05-21

### Agregado
- Zona `residuo_caso_anterior` en `zonificar_bloque()`: Pasada 3
  post-propagación reclasifica todo intersticio antes de la primera
  zona semántica. Lógica equivalente al `catch_all_inicio` del visor
  (líneas 313-325), portada al parser como dato estructural.
- `lineas_residuo` en `procesar_archivo()`: derivado de `_zonas_linea`,
  excluido de `lineas_mayoria` (ambas ramas: con/sin votos
  individuales). Impacto: `word_count` y `wc_mayoria` excluyen
  residuo; `wc_votos` y `wc_dictamen` sin cambio.
- `scripts/explorador/exploradorv4.py`: explorador Streamlit con
  zonas reales del parser (colores por zona, toggles
  mostrar/ocultar, resumen de zonas por caso, presets "Todas"/"Solo
  fallo").
- `scripts/auditoria/H055/poc_h055_residuo.py`: PoC diagnóstico
  de residuo inicial.
- `scripts/auditoria/H055/diagnostico_epilogo.py`: frecuencia de
  marcadores de epílogo en el corpus.
- `scripts/auditoria/H055/poc_causa_fix.py`: PoC impacto de
  restringir `^Causa` en `RE_DATOS_PARTES`.
- `scripts/auditoria/H055/extraer_epilogos_muestra.py`: extractor
  de epilogos + residuos para inspección visual.

### Cambiado
- `RE_DATOS_PARTES`: `Causa` → `Causa\s*:` (requiere dos puntos).
  Elimina falsos epilogos donde "causa" al inicio de línea
  argumentativa disparaba zona epilogo dentro de votos y cuerpo.
- Docstring de `zonificar_bloque()` actualizado: lista
  `residuo_caso_anterior` entre zonas posibles, documenta Pasada 3
  y la exclusión del word_count.

### Métricas

| Métrica                    |       Pre |      Post |      Delta |
|----------------------------|----------:|----------:|-----------:|
| Casos                      |      5862 |      5862 |          0 |
| Votos                      |     27335 |     27335 |          0 |
| sin_firma                  |        35 |        35 |          0 |
| Segmentos zonas            |    149512 |    147952 |      −1560 |
| WC total corpus (fallos)   | 12327080  | 11271324  | −1055756   |
| Epilogo total (wc)         |  1826369  |  1213887  |  −612482   |
| Fallos con residuo reclas. |         — |      5152 |      (91%) |
| Segmentos residuo          |         — |      7677 |          — |
| Casos con epilogo reducido |         — |       871 |          — |

Trayectoria sin_firma (sin cambio):
813→782→503→481→449→438→425→422→406→148→114→113→76→74→69→38→35.

## H053 — 2026-05-21

### Agregado
- `extraer_segmentos()` en parser.py: extrae segmentos contiguos de
  zonas con fronteras y word count.
- `csjn_casos_zonas.csv`: tercer output canónico del parser
  (149512 segmentos, schema: caso_id_canonico, tomo, zona, segmento,
  linea_ini, linea_fin, n_lineas, wc).
- Argumento `--output-zonas` en parser.py.
- `procesar_archivo()` retorna 4-tupla (casos, votos, zonas,
  desconocidos).

### Cambiado
- Búsqueda de fecha Caso (b): excluye líneas con zona "dictamen"
  (guarda defensiva, 0 impacto empírico).
- Eliminada NOTA de mejora futura en parser.py (implementada).

### Diagnóstico (sin patch)
- Firma zonificada: 15 discrepantes analizados. 10 irrecuperables
  (sin_dispositivo), 3 falsos positivos del zonificador (headers de
  sumario), 2 genuinamente complejos (ROI insuficiente: 35→33).
  Piso sin_firma ~17 confirmado.


## H052 — 2026-05-22

### Integración dictamen zonificado (Refacción C Paso 3)

**`zonificar_bloque()` enriquecido:**
- Retorna `(list[str], list[tuple])` en vez de `set(zonas)`.
  La lista por línea es la fuente canónica de fronteras de zona.
- Guarda dictamen: dentro de zona dictamen, solo `apertura` y `fecha`
  (sin apertura futura) cierran la zona. Suprime ~486 falsos positivos
  de dispositivo/firma del Procurador.
- Anclas nuevas: `RE_VISTOS` ("Vistos los autos"), `RE_REMISION`
  ("–Del dictamen/precedente...").

**`lineas_dictamen` derivado de zonas:**
- Reemplaza el loop `en_dictamen` (v12-v17) que tenía un bug: el
  `continue` dentro de `en_dictamen` saltaba la detección de votos y
  dispositivo. Si el dictamen no cerraba bien, todo el bloque quedaba
  como dictamen, inflando `wc_dictamen` y deflactando `wc_mayoria`.
- Afectaba ~3254 casos. Corregido.

**3 nuevos `sumario_editorial`:** 340_p232, 340_p538, 344_p325.
Detectados por las anclas RE_VISTOS/RE_REMISION.

**Métricas post-H052:**
- Corpus: 5862 casos (5668 fallos + 34 sumario_editorial + 160 sumario_con_link).
- sin_firma: 35 (era 38). Trayectoria: ...→69→38→35.
- Votos: 27335 (sin cambio).
- wc_dictamen: corregido en 3254 casos.



## H051 — 2026-05-21

### Refacción C: Zonificador de bloques (Paso 1 + Paso 2)

**Nuevo:** función `zonificar_bloque()` integrada en `parser.py`.
  Clasifica cada línea del bloque en zonas: sumario, dictamen, apertura,
  cuerpo, dispositivo, firma, voto_separado, epilogo, header_pagina.
  Algoritmo de 3 pasadas (headers → anclas → propagación).
  Concordancia con parser actual: firma 99.7%, dispositivo 99.6%.

**Nuevo:** `tipo_entrada="sumario_editorial"` para bloques sin zona de
  cuerpo, dispositivo ni firma. 31 casos reclasificados, 0 regresiones.

**Validación:** catálogo exhaustivo confirmado (0 fallos no catalogados
  en corpus, validado contra 5855 aperturas).

### Métricas

| Métrica | Pre-H051 | Post-H051 |
|---|---|---|
| sin_firma | 69 | 38 |
| tipo_entrada=fallo | 5702 | 5671 |
| tipo_entrada=sumario_editorial | 0 | 31 |
| tipo_entrada=sumario_con_link | 160 | 160 |
| Votos | 27335 | 27335 |
| Cobertura firma (fallos) | 98.8% | 99.3% |
| Regresiones | — | 0 |

Trayectoria sin_firma: ...→76→74→69→**38**.

### Scripts de auditoría (scripts/auditoria/H051/)

- `poc_diagnostico_firma_h051.py` — diagnóstico modos de falla
- `poc_zonificador_h051.py` — zonificador standalone con reportes
- `poc_sumario_editorial_h051.py` — validación pre-patch
- `conteo_aperturas_h051.py` — conteo RE_APERTURA vs catálogo
- `aperturas_huerfanas_h051.py` — clasificación de aperturas huérfanas
- `patch_zonificador_h051.py` — script de integración del patch



### B072: 15 conjueces en JUECES_CONOCIDOS (commit `bfad045`)

- 15 entradas nuevas en JUECES_CONOCIDOS y `_RE_FIRMA_COMPLETA`:
  García Lema, Rabbi-Baldi Cabanillas, Méndez, Montesi, Cossio,
  Pérez Petit, Romano, Petra Fernández, Chausovsky, Schiffrin,
  Aguilar, Pérez Tognola, Corcuera, Andalaf Casiello, Fernández Gómez.
- 21 mejoras, 1 regresión aceptada (346_p610).
- sin_firma: 76 → 74. Votos: 27303 → 27325.

### B073: cerrado sin fix

- 451 lfr_cambio de B070 verificados: 0 problemas.

### Clasificación sin_firma

- 74 sin_firma clasificados en 4 categorías.
- Texto del corpus extraído para inspección manual.

### B074: investigado, no committeado

- Guarda posicional en firma_actual: 13 mejoras pero 7 regresiones.
- Causa de regresiones no identificada. Queda abierto.


### H047 (2026-05-20)

- **fix(A001):** fallback `buscar_firma_inversa()` en `procesar_archivo`.
  Cuando el flujo normal no encuentra firma (`por_ello_idx=None` o
  `collect_firma_lines` vacío), busca desde el final del bloque hacia
  atrás con guardas: zona de fallo obligatoria, span ≥ 20 líneas,
  filtro zona post-firma (`RE_DATOS_PARTES`), retroceso ≤ 80 líneas.
  Funciones nuevas en parser.py: `buscar_firma_inversa()`,
  `_encontrar_zona_fallo()`, `RE_DATOS_PARTES`.
  34 mejoras, 0 regresiones. sin_firma: 148 → 114.
  Votos: 26959 → 27098. Cobertura firma: 97.4% → 98.0%.

- **fix(A001b):** `_encontrar_zona_fallo()` usa PRIMERA apertura en
  vez de última. Evita envenenamiento cuando el bloque arrastra
  residuo del caso siguiente con su propio "FALLO DE LA CORTE SUPREMA".
  Fecha/considerando/vistos restringidos a primera mitad del bloque.
  1 mejora (329_p317), 0 regresiones. sin_firma: 114 → 113.
  Votos: 27098 → 27103.

- **auditoria:** poc_a001_v1.py, poc_a001b_v1.py, diff_a001.py.
  Auditoría visual 80 casos (seed 420): 0 discrepancias.

### H046 (2026-05-20)

- **fix(B069):** eliminada búsqueda hacia atrás de Pista 1 en
  `detectar_fin_real()`. Pista 1 buscaba `primer_token_siguiente`
  desde `lfc` hasta `li+5` (bloque entero). Tokens genéricos
  (ANSES, Banco, Fisco, Provincia) y apellidos comunes (Oyarbide,
  Carmen, González) matcheaban en cuerpo argumentativo, Vistos los
  autos y firmas de jueces, truncando centenares de líneas y
  perdiendo firma + dispositivo. Fix: mantener solo búsqueda hacia
  adelante (`lfc+1` → `limite_adelante`). 277 mejoras, 4 regresiones
  aceptadas. sin_firma: 406 → 148. Cobertura firma: 92.9% → 97.4%.
  Votos: 25603 → 26959.

- **bat:** agregado `correr_parser.bat` para ejecución rápida del
  pipeline.



## H044 (2026-05-19)

### Fix
- **B067:** Tier 3 dispositivo retry sin techo. Cuando Tier 1+2 no
  encuentran dispositivo dentro del techo de `inicio_votos_indiv`,
  Tier 3 repite la búsqueda sin techo sobre todo el bloque.
  17 mejoras, 0 regresiones. sin_firma: 422 → 406 (-16).

### Invalidado
- **B066:** los ~85 "headers reales" con "juez/jueza" del inventario
  H043 eran citas jurisprudenciales wrapeadas por OCR al inicio de
  línea (42/42 validados como citas, 0 headers reales). No requiere
  fix.

### Hallazgos
- 12% del corpus (669 casos) tiene votos-antes-de-dispositivo: variante
  estructural donde los votos individuales se redactan antes del "Por
  ello" colectivo y la firma de la mayoría.
- `firma_end` pre-computado funciona como delimitador de zona (92.6%
  cobertura, p50=7 líneas del dispositivo).
- Opción D (reordenamiento del pipeline) invalidada empíricamente por
  la variante votos-antes-de-dispositivo.


## [H042] - 2026-05-18
### Fixed
- **B055 firma truncada/contaminada** (`collect_firma_lines`): eliminado
  `max_lines=40`; guarda de continuación por texto acumulado
  (`_RE_FIRMA_COMPLETA` regex de apellidos + calificador + punto);
  tolerancia a 1 línea vacía intercalada. 1262 mejoras, 0 regresiones
  reales. Commit `e258f66`.
### Added
- Constante `_RE_FIRMA_COMPLETA` en parser.py (regex de apellidos
  conocidos para detección de firma completa).
### Documented
- B061 (RE_DISID_HDR multi-línea), B062 (juez en dispositivo),
  B063 (conjueces faltantes), B064 (Otero encoding), B065 (validación
  firma↔votos).

### 2026-05-18 — H040: guardas de exclusión en Pista 2 de detectar_fin_real
**Fix:** en `detectar_fin_real`, Pista 2 usaba `linea_es_header_sumario`
directamente para detectar el inicio del sumario del caso siguiente.
La función matcheaba falsos positivos en la zona de firma: líneas como
"ARGIBAY (en disidencia)." pasan porque empiezan con ≥5 mayúsculas y
terminan en punto. Fix: nueva función `linea_es_header_sumario_guardado`
que excluye firmas (`linea_es_firma_de_juez`), calificadores
(`RE_CALIFICADOR`), headers de página (`RE_PAGE_HEADER`), marcadores de
apertura (`RE_APERTURA`, `RE_DICT_HDR`, "DICTAMEN") y headers de
voto/disidencia (`RE_HEADER_VOTO_DISIDENCIA`) antes de aceptar el match.
**Diagnóstico previo:** comparación cuantitativa de `linea_es_header_sumario`
(parser) vs `es_header_sumario_auditoria` (auditor) sobre 1.239.055 líneas
en la zona Pista 2: 124 falsos positivos del parser (38 firma-related),
10.740 matches reales compartidos. Scripts en `scripts/diagnostico/`.
**Impacto:** 32 casos recuperados (sin_firma 481 → 449). 0 regresiones.
Cobertura firma: 91.6% → 92.1%. 169 casos con n_jueces corregido,
55 con voting_pattern enriquecido (unanime → disidencia/segun_su_voto).
**Líneas modificadas:** `parser.py`, nueva función
`linea_es_header_sumario_guardado` (~línea 1151, 20 líneas) + 2 líneas
en `detectar_fin_real` Pista 2 (~líneas 1292-1295).

### 2026-05-18 — H039: 5 variantes de dispositivo nuevas
**Fix:** agregar 5 variantes a `RE_DISPOSITIVO_VARIANTES` en `parser.py`:
`por_lo_expresado`, `por_las_razones`, `por_las_consideraciones`,
`oido_el`, `que_por_ello`. Son fórmulas institucionales de apertura del
dispositivo no cubiertas por las variantes originales. Detectadas mediante
diagnóstico de los 249 casos sin_dispositivo+con_apertura, clasificados
en 77 B1a (formato no reconocido) y 172 B1b (truncamiento).
**Impacto:** 22 casos recuperados (sin_firma 503 → 481). 0 regresiones.
Cobertura firma: 91,2% → 91,6%.
**Líneas modificadas:** `parser.py`, lista `RE_DISPOSITIVO_VARIANTES`
(~línea 90). 6 líneas agregadas (5 variantes + comentario).
**Variantes evaluadas y descartadas (falsos positivos en forward):**
- `en_las_condiciones`: 40 regresiones outcome (frase argumentativa común).
- `por_lo_tanto`: 17 regresiones outcome.
- `en_atencion`: 17 regresiones outcome.
- `que_de_conformidad`: 3 regresiones outcome, 0 mejoras.
**Reversa desde votos testeada con 9 variantes:** 193 cambios outcome
(peor que forward). Confirma hallazgo H038.


### 2026-05-18 — H038: Fix B059 forward con validación de firma

**Fix:** en la búsqueda de dispositivo post-apertura, buscar el primer
match de `detectar_apertura_dispositivo` que tenga `linea_es_firma_de_juez`
en las 40 líneas siguientes. Si ningún match tiene firma, usa el primero
como fallback (comportamiento pre-fix, sin regresión). Resuelve falsos
positivos donde variantes débiles ("en consecuencia", "de conformidad",
"por lo expuesto") matcheaban texto argumental antes del dispositivo real.

**Impacto:** 279 casos recuperados (sin_firma 782 → 503). 0 regresiones.
Cobertura firma: 86.3% → 91.2%.

**Líneas modificadas:** `parser.py`, bloque de búsqueda de dispositivo
(~línea 1662). 18 líneas reemplazan 8.

**Estrategias evaluadas y descartadas:**
- Reversa pura: 278 mejoras, 86 regresiones (dispositivos de votos/resoluciones secundarias).
- Reversa desde inicio_votos_indiv: 146 mejoras, 8 regresiones.
- Reversa desde votos + firma: 147 mejoras, 7 regresiones.
- Forward + firma (elegida): 280 mejoras, 0 regresiones.

### 2026-05-18 — H036: Backstop dictamen con RE_APERTURA

**Fix:** en el loop de detección de dictamen de `procesar_archivo`, si
`en_dictamen=True` y la línea matchea `RE_APERTURA` ("FALLO/SENTENCIA
DE LA CORTE SUPREMA"), cerrar el dictamen sin consumir la línea. Evita
que dictámenes largos (donde `len(prev) >= 80` impide el cierre por
fecha) consuman el cuerpo del fallo, el dispositivo y la firma.

**Impacto:** 31 casos recuperados (sin_firma 813 → 782). 0 regresiones.
6 cambios neutros (5 B059 expuestos + 1 corrección de dispositivo).
Cobertura firma: 85.7% → 86.3%.

**Líneas modificadas:** `parser.py`, bloque `elif en_dictamen:` (~línea
1601). 7 líneas de código agregadas.

### Fix B013 — Búsqueda anclada de dispositivo (2026-05-18, H035)

- Detección de dispositivo movida fuera del loop principal a pasada
  separada con cascada: apertura_rel → dictamen_end+1 → 0.
- Techo en inicio_votos_indiv solo cuando votos son post-apertura.
- 302 casos con dispositivo prematuro resueltos.
- n_jueces=1 baja de 114 a 21; n_jueces 5-7 sube +162 casos.

---
## 2026-05-17 — visor_auditoria.py + auditar_fallo v1.0.0
- `scripts/visor/visor_auditoria.py`: nuevo script de visualización
  compacta de outputs de `auditar_fallo.py`. Agrupa spans por tipo,
  silencia headers embebidos y `catch_all_inicio` por posición.
  Opciones completas: `--solo`, `--excluir`, `--incluir`, `--tomo`,
  `--pagina`, `--con-alertas`, `--formato` (md/txt/csv), `--preview`,
  `--resumen`, `--stats`, `--stdout`, `--output`.
  Output default: `output/visor/<nombre>_vista.md`.
- `scripts/auditoria/auditar_fallo.py`: `__version__ = "1.0.0"`.
  Encabezado MD ahora incluye `Versión` y `Seed` (cuando aplica).
- `.gitignore`: agrega `archivo/auditoria/` y `output/visor/`.
- Reorganización: outputs viejos de `output/auditoria/auditar_fallo/`
  movidos a `archivo/auditoria/auditar_fallo/`.
---

## 2026-05-16 — Fix B049 Var-A: concatenar carátula partida en `detectar_caratula` (H028)

Fix en `scripts/auditoria/auditar_fallo.py`. `detectar_caratula` retrocedía
una sola línea desde el primer header de sumario; en casos de carátula partida
por salto de página devolvía solo la segunda mitad. Fix en Estrategia 1 y
Estrategia 2: si la candidata no tiene `c/`, `s/` ni `|` y no termina en
punto, busca la línea anterior y concatena con manejo de silabación. Guardia:
la línea anterior no debe ser mes calendario solo, no debe empezar con `V.`,
no debe terminar en punto ni empezar en minúscula. Validado con seed 15052026,
n=80: 7 mejoras, 0 regresiones. Var-B (340_p1551) pendiente. No afecta corpus
productivo. Detalle en BITACORA H028.

## 2026-05-16 — Documentación H027: refinamiento post-Fase A continuación

Tres commits de documentación:
- `GRAMATICA_DEL_FALLO.md`: refinamiento post-Fase A continuación (paralelo
  borde superior ↔ epílogo, HN3 → HN3').
- `BITACORA.md`: append H027 — lectura completa del auditor + mapeo
  producción × auditor (Fase B).
- `DEUDA_TECNICA.md`: B049 mecanismo refinado, B050/B051 nuevos, M07/M08
  nuevos, conteos del resumen ejecutivo actualizados.

## 2026-05-16 — Documentación H025: reflexión arquitectónica + revert

Commits de documentación sobre páginas compartidas y `detectar_fin_real`:
- `GRAMATICA_DEL_FALLO.md`: propuesta arquitectónica de parser por gramática
  del fallo + diálogo entre vecinos.
- `BITACORA.md`: H025 — reflexión arquitectónica, dos manifestaciones de B045.
- `DEUDA_TECNICA.md`: B045 refinado con manifestaciones A/B, B046 nuevo,
  B018 nota, M01 ampliada.
- `PIPELINE.md`: H025 — 4 fricciones nuevas/ampliadas.
- Intento fallido de verificación empírica B046 en 346_p1205 (commiteado,
  revertido y documentado honestamente al cierre).

---

## 2026-05-15 — Documentación H022-H024: verificación mecanismos B022/B025/B044/B045

Commits de documentación sobre verificación de bugs contra `.md` crudo:
- `DEUDA_TECNICA.md`: B045 nuevo (causa raíz arquitectónica), B044 nuevo,
  B022 y B025 con estado `confirmado_mecanismo`. B018 causa raíz refinada,
  B022 variante 2, B043 nuevo.
- `BITACORA.md`: H022 spot-check 7 testigos + H023 verificación contra
  `parser.py` (M3 refutado, M2 confirmado) + H024 verificación M5/M4/M1
  + 346_p1205, hallazgo arquitectónico B045.

## 2026-05-15 — feat(auditoria): --seed y wrapper tabular para auditar_fallo

- `feat`: agregar `--seed` a `auditar_fallo.py` para muestreo reproducible.
- `feat`: wrapper `tabular_senales_lote` para análisis en lote.
- `docs`: H021 — infraestructura auditoría persistencia. H020 — flag M05 +
  plan auditoría. `DEUDA_TECNICA.md`: reescritura canónica B001-B042 + M01-M08.

---

## 2026-05-14 — Inventario y limpieza del repositorio (Fase 1 y 2)

Reorganización documental en varias fases:
- Rescate de análisis a rama viva, archivado de scripts históricos.
- READMEs de `scripts/` y subdirectorios.
- Deduplicación de entradas en BITACORA.
- Untrack de prompts de continuación (scaffolding personal, no producto).
- Rediagnóstico §4.6.b contra CSV vivo; descarte de herramienta paralela
  (`auditoria_4_6_b_prefix.py` archivado, `diagnostico_4_6_b_cluster.py`
  eliminado). Convención: `scripts/diagnostico/` para diagnósticos
  cuantitativos sobre CSVs; diagnóstico fino del corpus vía
  `scripts/auditoria/auditar_fallo.py`.

---

## 2026-05-09 — fix(parser) + fix(cruzador): RE_APERTURA y bug pg_fin+1

Dos fixes con impacto en corpus productivo:
- `fix(cruzador)`: resuelto bug `pg_fin+1` (§3.6.a) en
  `cruzar_catalogo_y_mapa.py`. Output regenerado.
- `fix(parser)`: `RE_APERTURA` tolerante a doble espacio + hallazgo hojas
  complementarias tomos 331-334.
- `fix(cruzador)`: §3.6.e Fase 1 — resolver `pagina_fin_no_en_mapa` por
  hojas complementarias.
- Docs: PIPELINE cerrado §3 y §4; HALLAZGOS reorganizado.
- BITACORA: sesiones 2026-05-09 nocturna (validación H018 random-80 + F012)
  y 2026-05-10 (refinación de hallazgos).

## 2026-05-08 — feat(auditoria): auditar_fallo.py v1

- `auditar_fallo.py` v1: módulo de auditoría manual del corpus CSJN.
- Fix paths default + corrida random 50. F007 nuevo. Estrategia
  auditor→parser (H015).
- Docs: H014/H015, H016 (punto ciego del auditor), H017 (diseño detector
  amputación inferior), H018 (diseño detector borde inferior, implementación
  pospuesta, F010/F011 nuevos).

---

## 2026-05-03 — Fix 1: V1 como fuente primaria de `case_name_cuerpo`

- Cobertura `case_name_cuerpo` sube de 48.3 % a 84.1 %, 0 regresiones.
- Fix 1 commiteado en CSV productivo. Snapshots movidos a
  `archivo/snapshots_ad_hoc/`. Detalle en
  `docs/analisis_forense_pipeline.md` §XX-XXI.

---

## 2026-05-02 — Reorganización estructural del proyecto + re-corrida pipeline

- Reorganización estructural de directorios.
- Re-corrida pipeline post-migración: 5.819 fallos, 21.876 votos
  (genera `csjn_casos_votos.csv`). Validación funcional OK.
- `.gitattributes`: forzar LF en `.py/.md/.csv/.txt`, CRLF en `.ps1`.
- Actualización de paths en `scripts/pipeline/` (15 reemplazos, sin
  cambios de lógica de runtime).

---

## 2026-05-01 — v17 beta (descartada) + fix catálogo

- `construir_catalogo_v15.py`: fix detección inicio de índice de nombres
  en tomos modernos.
- v17 beta v1 conservado; v17 beta v2 descartada (rollback protocol
  documentado en CHANGELOG anterior). Scripts diagnósticos movidos a
  `scripts/diagnosticos/`.

---

## 2026-04-30 — v16 fix1 + merge v17 + outputs pipeline

- Fix 1 en `construir_catalogo.py` (sacar `-1` en línea 341): resuelve
  página compartida. Output: `csjn_casos_v16_fix1.csv` con 175 mejoras
  `sin_firma→firma`.
- Merge branch `v17`.
- Changelog reconstruido v1-v17 (`docs/changelog_parser.md`).

---

## Versiones anteriores del parser (v10-v16)

Ver `docs/changelog_parser.md` y historial de git (`git log --oneline`).

## H053 — 2026-05-21

### Agregado
- `extraer_segmentos()` en parser.py: extrae segmentos contiguos de
  zonas con fronteras y word count.
- `csjn_casos_zonas.csv`: tercer output canónico del parser
  (149512 segmentos, schema: caso_id_canonico, tomo, zona, segmento,
  linea_ini, linea_fin, n_lineas, wc).
- Argumento `--output-zonas` en parser.py.
- `procesar_archivo()` retorna 4-tupla (casos, votos, zonas,
  desconocidos).

### Cambiado
- Búsqueda de fecha Caso (b): excluye líneas con zona "dictamen"
  (guarda defensiva, 0 impacto empírico).
- Eliminada NOTA de mejora futura en parser.py (implementada).

### Diagnóstico (sin patch)
- Firma zonificada: 15 discrepantes analizados. 10 irrecuperables
  (sin_dispositivo), 3 falsos positivos del zonificador (headers de
  sumario), 2 genuinamente complejos (ROI insuficiente: 35→33).
  Piso sin_firma ~17 confirmado.
## H153 (2026-06-21)

- clasificador_disposicion.py: v1.08 -> v1.09. parte_ganadora_regla: modifica -> recurrente_gana; eliminado el valor parcial (fuera de SCDB partyWinning, binario petitioner-centric). No toca disposicion() ni regex; firma intacta.
- output/parser/csjn_casos_recursos.csv: 5890 filas. parte_ganadora: 3 celdas parcial -> recurrente_gana (329_p2864 / 331_p1282 / 331_p1890); eje binario {gana 2335, pierde 537, no_aplica 3018}. kappa-parte 0,784 sin cambio. Manifest [CLEAN] 63.
- CODEBOOK.md: v1.3 -> v2.0. Reescritura a schema real: 8 CSV, parser v22.0, ejes M26, tabla kappa, crosswalk SCDB, invariante. parte_ganadora binario; gaps petitioner/respondent y declarationUncon; 335-336 exclusion temporal.
