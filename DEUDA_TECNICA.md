# Deuda Técnica

Lista canónica de bugs del pipeline corpus-csjn y de la herramienta auditora
(`scripts/auditoria/auditar_fallo.py`). Una entrada por bug. Las entradas con
referencia §X.Y apuntan a `archivo/docs/PIPELINE_v1.md` (deprecado H062) para
contexto histórico del diagnóstico original; el estado vivo de cada bug está
en este archivo.

**Última actualización:** 2026-12-05 (H231 — candado de documentación `scripts/tests/check_documentacion.py` v0.2 (solo lectura) con tres tablas en `_meta/documentacion/` (variables con archivo de origen y universo, cifras declaradas, versiones históricas); `correr_pipeline.py` 1.1 → 1.2 (el candado corre después del manifest y frena en `--regolden`; el corpus-drift pasa de abort a alerta); `actualizar_codebook.py` 0.1 → 0.2. Parser, derivers y outputs canónicos sin cambios, sin regolden. M78 nuevo: 20 discrepancias conocidas (18 cifras del README medidas sobre entradas, tipo de `dictamen_presente`, κ de `reenvia` en CODEBOOK §8) y 25 variables con valor en los sumarios. Pendiente del operador: las decisiones de M78. // H229 — **Votos firmados por varios jueces: B193 CERRADO, opción C por decisión del operador. Pipeline TOCADO: `parser.py` v44.1 → v45.0 (MAJOR, columna nueva `voto_firmantes` en `csjn_casos_votos.csv`), `extraer_normas.py` v1.1 → v1.2, `validar_m68.py` v0.1 → v0.2 (candado por juez); regolden y re-sello del manifest HECHOS por el operador en disco local (los 6 sha esperados reproducidos, golden == producción, manifest 65 artefactos [CLEAN], M68 por fallo 11 PASS, M68 por juez 36 PASS, M55 5).** Superficie con grabadora sobre una corrida real de v44.1: 2885 headers de voto o disidencia, 792 con dos o más jueces de la tabla en 762 fallos, 957 co-firmantes sin marcador (las cifras de H227 sobre v43.3 se sostienen). 82 headers leídos en el tomo (muestra estratificada con semilla 229, 54, más todos los que no cerraban contra la firma al pie): ninguno nombra a un juez que no firma el voto. Flip-set sellado contra v44.1: 950 filas de votos en 761 fallos ganan `texto_voto`, `wc_voto`, `tipo_voto_sep` y `fragmenta_ratio`; 2 celdas de `posiciones` (330_p4399, 344_p2441); 0 celdas fuera del set; textos, zonas, editorial, epílogo, partes, materia y recursos idénticos; normas 1 celda (329_p5157). Posiciones propias sin texto 1004 → 57. M68 por fallo 11 = 11, M55 5 = 5; M68 por juez nace con línea de base 36 filas en 25 fallos. Decisión del operador sobre M67: «en disidencia parcial» queda como categoría propia y M67 se informa de las dos maneras (20 fallos dependen de la regla). Nuevos: B198 (contradicciones del tomo entre header y firma, con 330_p4399 nuevo) y M71 (control suma de votos distintos = `wc_votos`). **Próxima sesión, en este orden:** leer los 16 fallos de «parcial» contra «no parcial» (24 filas del candado por juez) y decidir si el header pisa a la firma; B188 (9 co-firmantes de headers conjuntos que la tabla no lee, más los 12 individuales); P4, B196; P5, B186; M70 antes de republicar en Dataverse.)

*Histórico de sesiones (H157 y anteriores, hasta H097): ver BITACORA.md. Esta línea registra solo la última sesión — reemplazar, no encadenar.*

> El detalle cronológico por sesión vive en `BITACORA.md` / `CHANGELOG.md`; este encabezado registra solo la sesión vigente. El estado ABIERTO de un vistazo está en el **Tablero de estado** (abajo). El cuerpo conserva las cerradas como referencia (se reabren: B045, familia B009, is_originaria/B010, etc.).

## Convención

**IDs:** los bugs activos y cerrados se numeran `B001..B0NN` correlativos,
agrupados por componente. La letra `H` no se usa para bugs porque se reserva
a las hipótesis de la tesis (H1-H5).

**Campos por entrada de bug activo:**

- **Componente:** catálogo / cruzador / parser / auditor.
- **Origen / fuente del diagnóstico:** dónde se identificó (XXI-letra del
  forense, F-N de BITACORA, sesión X, etc.).
- **Causa raíz:** mecanismo del bug en el código, cuando se conoce.
- **Diagnóstico / evidencia:** caso testigo, cuantificación, líneas exactas.
- **Estado de verificación:** uno de cuatro niveles —
  - `confirmado_cuantificado`: con números contra el CSV o el corpus.
  - `confirmado_caso_testigo`: con un `.md` auditado, sin cuantificación.
  - `hipotesis_no_verificada`: identificado leyendo código, sin medir.
  - `sospecha_cardinal`: número estimado pero sin verificar el mecanismo.
- **Validador propuesto:** script o método de verificación. Si requiere
  trabajo significativo, se anota como plan, no se codea aún.
- **Estado del fix:** no diseñado / diseñado / aplicado / aplicado y validado.
- **Referencias cruzadas:** §X.Y de PIPELINE.md cuando existe, equivalencias
  con otras letras (XXI-N, F-N), etc.

**Mapeo histórico de IDs viejos (A, B, C, D, Bug 1) al final del archivo.**

---

## Estado del corpus

- **Catálogo:** 6117 entradas (v15 + tomo 335).
- **Universo procesable:** 19 tomos (329-334, 337-349).
- **Output parser productivo:** 5894 casos en `output/parser/csjn_casos.csv`.
  Desglose por tipo_entrada: 5732 `fallo` + 34 `sumario_editorial` +
  128 `sumario_con_link`.
- **Cobertura sobre catálogo:** 6117 / 6117 = **100%** (todos en CSV).
  Catálogo validado contra corpus: 0 fallos no catalogados (H051).
  Cobertura de firma sobre fallos: 5798/5876 = **98.7%**.
- **Sin firma:** 78 casos (post-H079). 62 nuevos del tomo 335 por
  formato OCR fragmentado de encabezados de voto. Residual pre-335: 16.
  Trayectoria sin_firma: 813→...→16→78.
- **Votos:** 27774 filas (post-H079).
- **Arquitectura:** `zonificar_bloque()` integrado en parser.py (H051-H052,
  Refacción C). Retorna `(list[str], list[tuple])` con zonas por línea y
  anclas. `extraer_segmentos()` genera CSV zona-centered (H053).
  Uso actual: clasificación sumario_editorial + lineas_dictamen +
  CSV zona-centered canónico. Uso futuro: firma zonificada (descartado
  por ROI insuficiente, ver diagnóstico H053-B).
- **Zonas:** 146145 segmentos en `output/parser/csjn_casos_zonas.csv` (post-H079).
  Schema: caso_id_canonico, tomo, zona, segmento, linea_ini, linea_fin,
  n_lineas, wc.
- **Editorial:** 160 secciones en `output/parser/csjn_casos_editorial.csv`.
- **Jueces conocidos:** 56 entradas en JUECES_CONOCIDOS (28 titulares/previos +
  13 conjueces B063 + 15 conjueces B072).
- **Fixes aplicados:**
  - Sprint 2026-05-09: §3.6.a `pg_fin+1`, §3.6.e Fase 1, §4.6.j
    `RE_APERTURA` doble espacio, Fix 1 (V1 → `case_name_cuerpo`).
  - H035: búsqueda anclada de dispositivo (B013, 302 prematuros).
  - H036: backstop dictamen con RE_APERTURA (31 casos).
  - H038: forward con validación de firma (B059, 279 casos).
  - H039: 5 variantes dispositivo nuevas (22 casos).
  - H040: guardas exclusión Pista 2 en detectar_fin_real (32 casos).
  - H041: Tier 2 mid-line dispositivo search (11 casos).
  - H042: fix B055 firma truncada/contaminada (1262 mejoras calidad).
  - H043: B063 conjueces + fix cosmético desconocidos (40 mejoras, +55 votos).
  - H044: B067 Tier 3 dispositivo retry sin techo (17 mejoras, sin_firma 422→406).
  - H045: visor explorador + PoC firma independiente v2 (diagnóstico, sin fix aplicado).
  - H046: B069 cerrado — eliminada búsqueda atrás Pista 1 (277 mejoras, sin_firma 406→148).
  - H047: A001 cerrado — fallback firma inversa (34 mejoras, sin_firma 148→114).
    A001b — _encontrar_zona_fallo primera apertura (1 mejora, sin_firma 114→113).
  - H048: B070+B071 cerrados — Pista 1 forward: validación texto corriente +
    normalización tildes (37 mejoras, sin_firma 113→76, votos 27103→27303).
  - H049: B072 cerrado — 15 conjueces en JUECES_CONOCIDOS + _RE_FIRMA_COMPLETA
    (21 mejoras, 1 regresión aceptada 346_p610, sin_firma 76→74, votos 27303→27325).
    B073 cerrado sin fix (451 lfr_cambio verificados, 0 problemas).
  - H050: B074 cerrado — guard posicional título en detectar_fin_real
    (5 mejoras + 2 correcciones, sin_firma 74→69, votos 27325→27335).
    B075 anotado (Hornos "Roberto Enrique", 1 caso, no fixeado).
  - H051: Refacción C Paso 1+2 — zonificador integrado en parser.py
    (3 pasadas: headers, anclas, propagación). 31 sumarios editoriales
    reclasificados, sin_firma 69→38, 0 regresiones. Catálogo validado
    contra corpus (5855 aperturas, 0 huérfanos genuinos).
  - H052: Refacción C Paso 3 — dictamen zonificado. zonificar_bloque()
    retorna (list, anclas). Guarda dictamen: solo apertura/fecha cierran
    zona dictamen (~486 falsos dispositivo suprimidos). lineas_dictamen
    derivado de zonas, eliminado loop en_dictamen (fix bug continue que
    inflaba wc_dictamen en 3254 casos). Anclas RE_VISTOS + RE_REMISION:
    3 sumarios editoriales nuevos. sin_firma 38→35, 0 regresiones.
  - H053: CSV zona-centered canónico — `extraer_segmentos()` integrada
    en parser.py, `csjn_casos_zonas.csv` como tercer output (149512
    segmentos). Guarda defensiva fecha/dictamen en Caso (b) (0 impacto).
    Diagnóstico firma zonificada: 15 discrepantes (10 sin_dispositivo
    irrecuperables, 3 falsos positivos zonificador, 2 complejos).
    Piso irrecuperable ~17 confirmado. sin_firma sin cambio (35).
  - H054: B065 parcialmente validado (n_jueces↔n_votos: 0 discrepancias).
    B061 desvinculado de B066. Diagnóstico, sin fix aplicado.
  - H055: zona `residuo_caso_anterior` (Pasada 3 en zonificador).
    word_count/wc_mayoria excluyen residuo (−1,055,756 wc, 8.6% del corpus).
    5152 fallos afectados. Fix Causa→Causa\s*: en RE_DATOS_PARTES (−612K wc
    de falsos epilogos). Segmentos 149512→147952. 0 regresiones.
  - H056: explorador v4.1. Pasada 3b revert residuo FP (37 per curiam).
    L2 Ministerio en RE_DATOS_PARTES (−171 epilogos falsos). B076: flag
    `_en_sumario` suprime firma espuria en sumarios. sin_firma 35→34.
    Segmentos 147952→142615.
  - H057: documentación (BITACORA, CHANGELOG, DEUDA_TECNICA).
  - H058: B077 cerrado — nueva pista `editorial_siguiente` en
    `detectar_fin_real`. 4to CSV canónico `csjn_casos_editorial.csv`
    (182 secciones). −645 segmentos (142615→141970), +1 voto (27335→27336).
  - H059: fix editorial — `acordada` eliminada como tipo en
    `_tipo_zona_editorial` (67 FP remapeados a `"indice"`).
    Editorial 182→53 (49 indice, 4 discurso). Auditoría sin_dispositivo:
    56/57 legítimos, 1 recuperable (`331_p1013`, mid-line). 0 regresiones.

---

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
- D21. Arquitectura de la BITACORA y la DEUDA (M77). Cinco opciones en el Frente 6 del informe. Lo mínimo es que el estado de cada bug esté en un solo lugar y que el tablero sea completo.
- D22 (H231, M78). Base de las cifras del README y campos con valor en los sumarios. Para las 18 cifras del README medidas sobre entradas: a, pasarlas a la base de fallos; b, dejarlas y nombrar la base en el texto. Para las 25 variables analíticas que traen valor en los 162 sumarios: a, dejarlas vacías en los sumarios (ciclo de parser y derivers con regolden); b, mantener los valores y documentar la convención en el CODEBOOK §11.13. Además, corregir en el CODEBOOK el tipo de `dictamen_presente`, el κ de `reenvia` de §8 y la descripción de `admisibilidad = no_aplica`.


## Tablero de estado (radar activo)

Vista compacta de lo ABIERTO / en radar. La entrada completa de cada ítem abierto está más abajo
por su ID. Lo cerrado está en `DEUDA_CERRADA.md`, con su línea en el Índice de deuda cerrada de este
archivo, y se busca por el código.

**Parser (abierto):**

| ID | Qué | Estado |
|----|-----|--------|
| B104 | running-heads mid-considerando rompen regex cross-token | abierto |
| B105 | `por_ello` capturado de considerando/feria/oficio en vez del dispositivo | abierto |
| B106 | `case_name_cuerpo` vacío teniendo «Vistos los autos:» presente | abierto; H230, v45.0: 895 filas con `case_name_cuerpo_fuente` vacío (922 en H219), o 2.056 con `case_name_cuerpo` vacío contando las 1.161 de fuente `fallback` |
| B110 | `es_queja` capa-fuente (carátula hecha; tail débil + considerando abiertos) | parcial (H107) |
| B111 | `tipo_cuestion_federal` sobre-usa `mixto` / pierde `arbitrariedad` | abierto; diagnosticado H134 (señal distribuida 3 zonas; seed dos-zonas recall 84% / prec ~80%; codebook art.14; campo pide weak-supervision) |
| B119 | `is_merit` sobre-incluye NO-fondo (capa disposición) | CERRADO H121: gate 0,907→0,953; FP 19→5; capa disposición pre-cascada (competencia/cautelar/nulidad_concesion/inoficioso) + #1 originaria + #2 des-hifenado. **κ in-sample recomputado limpio H140: 0,813 (pre-B119) vs 0,933 (post)** |
| B136 | `is_merit` excluye originaria DE FONDO (premisa SCDB falsa: SCDB la INCLUYE) | **CERRADO H169** — la premisa H165 (guard #1, 1 palanca) era FALSA: el eje vive en 2 capas (parser `is_merit` + deriver `es_revision_fondo`) y la originaria usa verbos hacer_lugar/rechazar, no confirma/revoca. Fix = detector `es_de_fondo` en `clasificador_disposicion.py` v1.10, importado por parser (v23.0) + usado por `es_revision_fondo` (v0.6) → ejes consistentes. **133 de-fondo** (89 grant + 44 reject); `is_merit` 2870→3003, `es_revision_fondo` 2816→2949; 0 no-orig tocadas; `[CLEAN]`; commit `10f2c5c`. Cascade tipo_voto → 13 votos (→ **B137**). Pendiente: κ ciego → Dataverse |
| B137 | `clasificar_tipo_voto` marca D-por-fallback (`is_merit AND wc>=2500`) cuando los matchers A/B/C/E fallan el fraseo | **NUEVO H169** — confirmado_caso_testigo: error SILENCIOSO corpus-wide (2870 apelados + 133 orig). B136 lo destapó en 13 votos de fondo-originarias (`indeterminado→D`). 2 dudosos: 333_p1088 Argibay («coincide con los resultandos de la disidencia»), 343_p1944 Rosenkrantz («al que cabe remitir»). Audit REPROGRAMADO (H170 se dedicó a la auditoría REE/D1 → M39; el universo del audit ahora depende del fix de M39 porque `is_merit` define la superficie del fallback). **H178: audit DESBLOQUEADO — paso 3 cerrado, universo del fallback definido (is_merit unificado = 2935); dato de referencia: los flips D-por-fallback del paso 3 fueron 6 reales sobre cota 15+2** |
| B117 | zona `epilogo` absorbe la cola del considerando (testigo 329_p595) | **CERRADO H184** (parser 26.1, `RE_EPILOGO_MARKER`). H230: en 329_p595 el epílogo ocupa las líneas 874 a 884, después de dispositivo y firma, y ya no absorbe el cuerpo |
| B118 | `por_ello`/dispositivo truncado por running-head de página (pierde el verbo de fondo) | CERRADO H126: subsumido por el skip de `_barrer` (M21 Fase 1, parser v19.0) |
| B124 | `_barrer` ancla el PRIMER "Por ello" (argumental) en vez del dispositivo de fondo | CERRADO H130: regla P (`RE_PERF v2`, primer performativo-con-firma), parser v20.0; +121 recup / 0 regresiones a otro / `scan_concurrencia` 0 |
| B126 | extractor de firma dropea nombres partidos por salto de línea del OCR (testigo 332_p663 Salas) | abierto — **testigo SANADO colateralmente H181** (M21 F3 movió el pick de 332_p663 al performativo real → panel 4→6, +2 votos; revierte la exposición de H130); el frente corpus-wide (scan de firmas partidas) sigue pendiente |
| B129 | falso inoficioso: `result\w+ inoficioso` (dictamen PGN) marca revocación como `abstracto`/`is_merit=0` (testigo 334_p1272) | **CERRADO H145** — lookahead `(?![^.]{0,40}(?:dictamin\|procurador))` en el guard `RE_DISP_INOFICIOSO` de `es_revision_fondo` (clasificador_disposicion v1.08); absorbido por el rewiring M26; corpus 24 asides conservados / 22 mootness fuera; gate 0,946 |
| B131 | `nulidad del auto de concesión` puede clasificarse como fondo (OBJ de `clasificador_disposicion` incluye `auto`) | **CERRADO H143** (commit `a890d92`): pre-cascada `RE_NULIDAD_CONCESION` (VERBATIM del parser L470, B119) en `clasificador_disposicion` v1.06→v1.07; 31 casos → `nulidad_concesion`, 30 salen de fondo (2892→2862); gold n300: 4/4 tocados `es_revision_fondo=no` → 0 regresión; κ-gate del de-interleave latente +0,019 (0,887→0,906). `parte_ganadora` de los 30: `recurrente_gana`→`no_aplica` (correcto). Detector reusado, no reinventado |
| B133 | `clasificador_admision` sub-marcaba la mootness: de 148 `abstracto` solo 5 eran `inadmite`; los ~96 puros (disp=no_fondo) caían a `sin_marcador`/`admite` | **CERRADO H148** — `outcome=="abstracto" ∧ disposicion∉fondo → inadmite` (clasificador_admision v0.1→v0.2), insertado tras la originaria (originaria-mootness quedan `no_aplica`); aditivo verificado en disco: 87 `sin_marcador→inadmite`, todos abstracto, 0 colaterales; `inadmite` 1020→1107. Acoplado al re-cableo de causa (mismo pass del deriver). Habilita CUESTION_ABSTRACTA vía detector textual sobre el gate corregido |
| B134 | originarias con `outcome=desestima` leak a `inadmite`: el gate REX (paso 2) precede a `is_originaria→no_aplica` (paso 4) en clasificador_admision | **NUEVO H149** — confirmado_cuantificado (14 en inadmite (H230, v45.0; H149 midió 13), 11 en cajón SIN_CAUSAL (H149, sin re-medir); queja vacío, es_queja=0, outcome=desestima → entran por gate REX). Doctrinal: originaria (art.117) sin gate de admisibilidad → debe ser `no_aplica`. Fix: validar is_originaria (9 limpios + 2 contradictorios via=REX: 331_p1432/348_p439), luego reordenar precedencia; NO flipear a ciegas. Conecta M27 + cajón SIN_CAUSAL |
| B144 | cascada de outcome matchea DENTRO de un apercibimiento («bajo apercibimiento de declarar la caducidad» → outcome=caducidad; lo dispuesto es un diferimiento) | **NUEVO H181** — confirmado_caso_testigo (330_p1525, destapado por M21 F3); eje legacy, NO toca mérito (gate=no correcto, verificado); guard de apercibimiento pendiente |
| B138 | `RE_RECHAZA_REC` sobre-dispara en denegatoria de acceso pura (queja/recurso de hecho) → `es_revision_fondo=si` + `recurrente_pierde` espurios | **CERRADO H175** — guard lista-POSITIVA en `es_revision_fondo` (v1.12): 11 FP corregidos (9 quejas + hecho + reposición); ordinarios y REX quedan si; 4 FP residuales documentados; Minaglia 330_p3801 = fondo real (→B142) |
| B139 | FN de `disposicion()`: verbo de fondo con objeto MATERIAL («confirmar el reajuste») + «rechaza la demanda» en sede recursiva (art. 16 in fine ley 48) | **RE-ESTRATIFICADO Y DIFERIDO H176** — 59 brutos re-corridos post-B141/B138/B140b; 17 lecturas adjudicadas; FN reales del gate = 10 (5 mecanismos), documentados-sin-guard (heterogeneidad probada por lectura; guard tocaría `disposicion()` lockeada). Superficie es_de_fondo (1927) CERRADA vía v1.14 (+«impugnación», gemelo 2478). Sub-causa (b) diferida con diseño (señal art.16 textual ∧ ¬originaria; 8 lecturas pendientes). **(b) CERRADO H181** — guard v1.17 sentencia-sustitutiva (S1 art16∧ley48 ∨ S2 concesión∧rechaza-demanda), 8 lecturas adjudicadas → flip-set corpus-wide 6=6TP/0 extras/0 pérdidas; is_merit +6 (2941→2947). **B139 COMPLETO** (a: 10 FN documentados-sin-guard · b: cerrado) |
| B140 | FP del gate: revoca-FORMAL en abstracto (doctrina «sin perjuicio de revocar…no importa abrir juicio») + nulidad-de-concesión fuera de la ventana del guard B131 | **(b) CERRADO H175** — ensanche `RE_NULIDAD_CONCESION` (v1.13): 10 flips de verbo nulidad→nulidad_concesion, ripple adjudicado (parte, gate, admisibilidad). **(a) resuelto-sin-guard**: cardinalidad 1 (ADC), documentado como FP conocido |
| B177 | `parse_firma` descarta "parcial": la disidencia parcial se publica como "en disidencia" | **CERRADO H225** — parser v43.0 (MAJOR), valor nuevo "en disidencia parcial", superficie en disco 237 posiciones / 152 fallos, flip-set sellado, 0 en `voting_pattern`, 0 fuera del set. Histórico: **NUEVO H221** — confirmado_cuantificado vía sjconsulta (12 posiciones en 11 fallos, 2017+2019); decisión de schema antes del fix. **H222 (FABLE-01)**: el fix exige además cambiar `has_disid` (L1406); consumidores leídos |
| B178 | "por su voto" sin normalizar: dos etiquetas para la misma posición en `posiciones` | **CERRADO H225** — parser v43.1, "por su voto" → "según su voto", 8 posiciones / 5 fallos, flip-set sellado, 0 en `voting_pattern`. Histórico: **NUEVO H221** — 5 líneas en csjn_casos.csv; fix trivial, con ciclo. **H222**: 5 fallos, 8 posiciones, listados |
| B019 | off-by-one de firma multilínea (el último juez partido de línea se pierde) | **CERRADO H223** — parser v42.2, superficie en disco 40 (= sandbox), flip-set sellado 40, 0 fuera del set; `n_jueces` +1 en 38 |
| B179 | posición expresada DENTRO del voto común (remisión a votos o disidencias propias, "por mayoría") invisible para la firma | **MEDIDO H224** — superficie v0.6 53 fallos; adjudicados 56 posiciones / 38 fallos, todas publicadas "mayoria"; 16 fallos con disidencia en el resultado oculta (piso). Fix no diseñado; decisión de codificación pendiente del operador |
| B180 | calificador fuera de la línea de firma (partido a la línea siguiente u omitido en la firma impresa con header de disidencia) | **CERRADO H226** — (a) absorbida por B181 (H223); (b) parser v43.3, cuatro guardas medidas, flip-set sellado 11 jueces / 10 casos, 0 fuera del set |
| B181 | calificador deforme que `RE_CALIFICADOR_FIRMA` no lee (guion de corte, guion blando, "mi voto", puntuación interna) | **CERRADO H223** — parser v42.3, superficie en disco 12 (no 10), flip-set sellado 12, 0 fuera del set, `voting_pattern` corregido en 5 |
| B182 | apellido de juez truncado por OCR en la firma ("Lorenzett.") | **CERRADO H228** — variante de dato `lorenzett(?:i|\.)`, 1 fallo (343_p1762), 0 fuera del set; sjconsulta confirma la firma |
| B183 | fragmento de calificador a inicio de línea ("disidencia) — CARMEN M. ARGIBAY.") rechazado como firma | **NUEVO H222** — 492 líneas en corpus; daño latente para M57 |
| B184 | `detectar_juez_en_voto_header` no deshifena el header de dos líneas | **CERRADO H226** — parser v43.2, superficie corpus-wide 2 (344_p1444, 342_p2344), flip-set sellado 2, 0 fuera del set |
| B185 | calificador "(SU VOTO)" sin "según" ni "por" en la firma, invisible para `RE_CALIFICADOR_FIRMA` | **CERRADO H228** — parser v44.1, `RE_CALIFICADOR_FIRMA` lee "(su voto)" a secas; 8 ventanas, 2 formas, flip-set vacío (ya curados por B180 (b)) |
| B186 | documento ajeno dentro del bloque del caso (acordada anexada, fallo anidado o transcripto) con dispositivo y firma propios | **NUEVO H226** — 6 casos leídos; 2 con panel publicado INCORRECTO (330_p224, 329_p3568); frenado para B180 (b) por la guarda 4 |
| B187 | firmas con conjueces en orden apellido-nombre (tomo 348) que ningún patrón de `jueces_csjn.csv` lee | **CERRADO H228** — dato, forma apellido-nombre para 6 conjueces y "Rosatti Horacio" (única aparición); 5 fallos más 348_p708 (panel 1 → 4) |
| B188 | `detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla | **NUEVO H226** — 15 headers sin juez en 13 casos (5 variantes de titulares + 8 conjueces + FP B170); invisibles para B180 (b) |
| B190 | la zona `sumario` de `zonas.csv` no marca los sumarios impresos antes de la sentencia | **NUEVO H224** — testigo 344_p174; afecta a todo consumidor que quiera los sumarios del tomo |
| B189 | firma espuria tomada del resolutivo (nombre del juez en el punto 1 de una excusación) | **NUEVO H226** — 347_p520; la firma real (3 jueces, 1 según su voto) no se publica |
| B191 | fallo impreso completo clasificado `sumario_con_link` por una nota al pie ajena | **CERRADO H227** — parser v44.0 (MAJOR, PR #5), flip-set 29 (fallos 5703→5732), 0 fuera del set; corrida local con sha iguales al clon |
| B192 | fallos impresos que el catálogo no indexa, absorbidos por otra entrada | **NUEVO H227** — 6 leídos (346_p542, 347_p1763, 345_p204 ×3, dentro de 345_p386 ×1); ciclo de catálogo |
| B193 | header de voto conjunto: el marcador guarda un solo juez | **CERRADO H229** (parser v45.0, columna `voto_firmantes`, opción C del operador). Antes, **NUEVO H227** con 792 headers y 956 co-firmantes sin `texto_voto` en 761 fallos. H230: `voto_firmantes` está en las 3.808 filas con texto |
| B194 | apellido compuesto con raya ("García—Mansilla") que la tabla no lee | **CERRADO H228** — dato, el patrón admite raya; flip-set 4, García Mansilla entra al panel y gana `texto_voto` en 2 |
| B195 | calificador atribuido al juez anterior a un firmante no reconocido | **CERRADO H228** — los 3 se curan por dato (el firmante intercalado pasa a leerse); guarda en `parse_firma` v44.1 con flip-set vacío para el próximo firmante fuera de la tabla |
| B196 | voto o disidencia fuera del bloque, detrás de la firma | **NUEVO H227** — 7 fallos / 8 headers leídos; generaliza el residual de B019 |
| B197 | continuación de firma como zona `sumario` de una línea | **NUEVO H227** — 14 segmentos (efecto lateral de B019) |
| B199 | `detectar_paginas.py` sin catálogo pierde 44 encabezados y sale con código 0 | **NUEVO H230** — 46.936 filas en lugar de 46.980, sin aviso |
| B200 | 330_p563: el dispositivo de seis líneas justas se persiste cortado en «II.» (presupuesto del chunk de `_barrer`, sin banner) | **NUEVO H232** — salió de M21 y B141; un solo testigo, cardinalidad no medida |
| M72 | el validador de posiciones contra SJ compara 16 fallos contra dos sentencias de la misma página y no empareja apellidos con guion | **NUEVO H230** — del validador, no del pipeline; decisión D6 |
| M73 | las tres etapas iniciales no corren desde la raíz y no se documenta versión de Python ni librerías | **NUEVO H230** — decisión D7 |
| M74 | `extraer_caso.py` citado como herramienta de verificación en tres documentos y git lo ignora | **NUEVO H230** — decisión D8 |
| M75 | los cuatro `test_*.py` de `scripts/tests` no cargan | **NUEVO H230** — decisión D20; relacionada con M24 |
| M76 | SJ registra siete fallos con página distinta de la del corpus y el cruce los pierde | **NUEVO H230** — 329:3922, 331:1479, 333:1771, 333:2262, 334:769, 334:1064 y 342:1632 |
| M77 | el tablero no es completo y B077, B078 y B079 nombran dos bugs cada uno | **NUEVO H230** — 142 entradas sin marca fuera del tablero; decisión D21 |
| M79 | `archivar_deuda_cerrada.py` sin modo incremental: cerrar una entrada suelta se hace a mano y sin candado | **NUEVO H232** — el candado de la mudanza de H232 solo cubre esa mudanza |
| M70 | el manifest sella el corpus con fin de línea de Windows y el repo lo guarda con fin de línea Unix | **NUEVO H228** — `gate_manifiesto.py --verify` [CLEAN] en el disco del operador y [FAIL] en un clon; sin diseñar |
| M69 | κ de posiciones contra SJ sobre la intersección de jueces | **NUEVO H227** — 212 de 2480 fallos con conjuntos distintos; constancia en CODEBOOK 3.1 |
| M68 | validador permanente header de voto/disidencia × `posiciones` | **CON SCRIPT H226** — `validar_m68.py` v0.1, candado con `--baseline`; pool 26 → 20 (v43.1) → 13 (v43.3) → 11 (H228, salen 339_p323 y 348_p728), todos adjudicados a clases documentadas; modo `--por-juez` desde H229 (v0.2), 36 filas en 25 fallos |

**Catálogo / cruzador (abierto):**

| ID | Qué | Estado |
|----|-----|--------|
| B009 | `pagina_no_en_mapa` 331-334 (Fase 2) | en validación |
| B011 | bug catalográfico `344_p344` (caso aislado) | abierto |
| B045 | frontera catalográfica mal puesta entre casos consecutivos | abierto |
| B012 | localización con `linea_fin` extendido sobre el próximo caso | abierto |

**Frentes / features / infra:**

| ID | Qué | Estado |
|----|-----|--------|
| Frente B — materia | capas 1-2-3 HECHAS (v3.2); held-out capa 2 (H116) + GOLD H117 (era **codificación IA**, menos casos) — exactitud\|emite 81,3% (capa1 82,5% / capa2 66,1%); CA silver 68,8% confirmado; finas medidas: salud/previsional/penal altas, **constitucional 0/0**, consumo 33% precisión. **GOLD HUMANO n=300 codificado en H119** (label dominante a mano) → es el gold de referencia; validar `derivar_materia` contra este | medido; refinamientos pendientes |
| csjn_casos_textos | separar texto pesado (desbloquea materia capa 2) | pendiente, PRIORITARIO |
| M20 | refactor `outcome`→disposición+parte (molde SCDB, unidad parte×recurso) | **VALIDADO H120** (n=300 completo): disposición 0,857 (confirma tesis), reenvía 0,773 (cruce valida codebook: deja_sin_efecto reenvía 71% vs revoca 44%), parte_ganadora 0,788, **certiorari criollo queja 95% vs concedido 68%**. Falta: `derivar_recursos.py` + re-golden + merge. **NUEVO campo:** vía ordinario/extraordinario (interactúa con dictamen). **H165:** el golden se armó sobre el universo que EXCLUYE originaria-de-fondo (guard #1 de B119, premisa SCDB falsa → **B136**); ampliar `is_merit` a las 167 originarias-de-fondo (153 con Estado) obliga a re-codificar partyWinning para ellas + re-κ |
| capa dictamen | `derivar_dictamen.py` (uso del dictamen PGN: remite/conformidad/oido/sin_dictamen) | gold ciego construido (H119); deriver no diseñado. **Caveat de alcance:** generaliza solo al vértice publicado (censura ~90%). Lectura teórica (Schelling inverso, sala de admisibilidad) → BITACORA/campo, no pipeline |
| M19 | kappa / doble codificación + sección reliability del CODEBOOK | titular n=300 hecho; **κ(parser↔gold) cerrado H139** (5 vars, IC bootstrap, `kappa_confiabilidad.py` v1.0); **gate limpio H140 (0,813 [0,741–0,873] held-out de facto, vs 0,933 in-sample)**; doble-codificación + sección CODEBOOK + muestra fresca gate (M20-b) pendientes |
| M25 | `parte_ganadora`: detector real del texto (hoy derivada de disposición, techo 0,889) | **DESCARTADO H158 (lockeado)** — historial previo, vigente hasta H157: diseñado H140; banco 15 casos (8 parcial + 7 inversiones de rol). **Gold listo H151** (`parcial`→binario SCDB, bycatch blanqueado, `planilla_M20_57GOLD_parte_limpia.xlsx`, 134 fondo / 110 gana / 24 pierde); κ recomputado **H151: 0,784** [.632–.908] (n=134, acuerdo 0,933, sustancial; sube de 0,653 por el colapso de parcial; techo = 7 inversiones de rol). **Output binarizado H153** (`clasificador_disposicion` v1.09, `modifica→gana`, `parcial` fuera del OUTPUT, `recursos.csv` {2335/537/3018}, κ 0,784 sin cambio). **DESBLOQUEADO H156** — M29 ya deriva `recurrente_rol` (el insumo que pedía la entrada de M25); el detector de las 7 inversiones de rol puede construirse. MATIZ: rol poblado solo en ~1276/3749 (penal 466 / demandada 369 / actora 343 / etc; sin_rol 2473) → refina partyWinning donde hay rol, medir cuántas inversiones caen en cobertura antes de prometer el salto de κ. Detector de texto pendiente. **H157:** validado gate A (eyeball) + fix de rol masculino (v0.6) → **rol procesal usable sobre mérito 32,1%→38,0% (+169)**; las 7 inversiones del gold tienen partes nombradas (no caen en los defectos del eyeball) → el detector puede construirse ya. Insumo: `csjn_casos_partes.csv` v0.6 + `recursos.csv` (parte_ganadora) + gold `planilla_M20_57GOLD_parte_limpia.xlsx`. **H158 — DESCARTADO y LOCKEADO:** probadas las dos rutas determinísticas (cruce rol; marcador de disposición), ambas over-firean; la señal de inversión es de mérito, no patrón → detector inviable. Sin cambios canónicos. No reabrir sin evidencia nueva. |
| M26 | refactor admisión/mérito: de-interleave de `outcome` en dos canales canónicos (`admision` + `disposicion` multiclass + eje coarse fondo/procedimiento/originaria) | **DISEÑADO H141 + Fase 1 A/B CERRADA H142** (175/153 reproducido en disco; doctrina admisión/mérito LOCKED; canal admisión = `queja_resultado`+`procedente`/`admisible`; perillas grant_remand/originaria con sensibilidad +16/+22/+32); Fase 2 = cirugía parser [próxima]; reabre κ + republica Dataverse; handoff `PROMPT_H143_cirugia_parser.md`. **Paso 3 (H147) scopeado:** `outcome`→legacy congelada; gate swap; detectores caducidad 13/13 + desistimiento 10/10; abstracto=admisibilidad (no relocaliza); causa al deriver. **Paso 3 (H148) IMPLEMENTADO + CERRADO:** `clasificador_causa.py` NUEVO (gate=inadmite); parser v22.0 sin columna causa; B133 cerrado; detectores caducidad 13/13 + desistimiento 10/10 + abstracta (guard disposicion∉fondo); A/B 134 deltas; invariante causa⟺inadmite (1107); manifest 64. **Pendiente paso 4:** re-golden full + recomputar todos los κ + camelCase + republicar Dataverse. **Paso 4 (H149) PARCIAL:** κ v22.0 recomputado (in-sample, sellado); `admisibilidad`=SÍNTESIS (sin κ independiente, confiabilidad compositiva); κ-causa diferido; **camelCase DESCARTADO**; cadena sin cambios (manifest 64). Sigue → M27 (PROMPT_H150) |
| M27 | vocabulario canónico de `causa_inadmisibilidad` sobre el tratado de la Secretaría de Jurisprudencia (`documento__37_.md`) | **ABIERTO H147** — mapeo verificado (8 causas ✓; 5 gaps: interposición incorrecta / tribunal superior de la causa / relación directa / CF oportuna / salto de instancia); ~95/429 del cajón SIN_CAUSAL recuperables; valida polisemia caducidad (§2.6.1/§2.6.2); un detector por causal con disciplina holding-vs-antecedente, commit separado. **Próximo H150 (idea Guillermo):** parsear el tratado como 2do corpus → `causal → [casos_id] → fraseo` = gold EXTERNO case-level (supervisión a distancia, las citas de la Secretaría son las etiquetas); handoff PROMPT_H150 |
| M35 | `csjn_editorial_indice_partes.csv` = output **FÓSIL** (productor muerto H061; manifest L115 mal atribuido a `parser_editorial`) — demover | **APLICADO H167 (①②③ de 4)** — ① fuera del set canónico: `generar_manifiesto.py` v1.7→v1.8, `OUTPUTS` 10→9, `--verify [CLEAN] 64`, `check_regresion [CLEAN]` 5890; ② preservado **trackeado** en `archivo/fosiles/` (insumo B115/M32); ③ redundancia **reproducida en disco** (crosscheck EXTRA-vs-`catalogo` v.H167): 478/478 EXTRA + **358/358 SOSPECHOSOS** en catalogo con `nombres_indice`, 0 fuera. Productor-muerto confirmado (grep: único writer `H061/crosscheck`). **④ PENDIENTE H168:** de-publicar de Dataverse (doi:10.7910/DVN/TJTVKW) + subir manifest v1.8 — a mano, irreversible; publicado quedó atrás (10 outputs). Registro: el commit no fue `git mv` (fósil untracked, ya relocado de antes 23/5); `scripts/auditoria/` gitignored → crosscheck one-shot, no commiteado |
| M35-④ | de-publicar el fósil de Dataverse + subir `_manifest.json` v1.8 (publicado sella 10 outputs, repo 9) | **ABIERTO H167 — BUNDLE con B136 (decisión H167).** NO publicar M35 solo: sería una versión MAYOR cosmética que B136 supersede de inmediato (B136 cambia `is_merit` → re-golden + re-κ → también republica). Dataverse **espera a B136** y se publica UNA vez con M35+B136. Checklist M35 (a aplicar en esa publicación): draft → borrar `csjn_editorial_indice_partes.csv` → manifest v1.8 → version note → publish mayor. La v.actual con el fósil queda inmutable = red de recupero |
| M36 | harness de regresión cubre solo los 5 CSV del parser; los derivers **SIN golden** | **NUEVO H166** — confirmado. **Actualizado H167:** tras M35 son **4** derivers sin red (partes/materia/recursos/epilogo); el `indice` fósil salió del set canónico. Extender golden a los 4 derivers o englobar en M24 |
| M29 | capa de partes (petitioner/respondent): recurrente/recurrido + rol del epílogo editorial | **capa 1 (epílogo) CERRADA H154** — `extraer_epilogos.py` v0.2 + `derivar_partes.py` v0.2. **PASO 4 (carátula) CERRADO H156** — `derivar_partes.py` v0.5: fallback desde `case_name_cuerpo` cuando falla el epílogo, aditivo puro, 0 regresión (diff 169 filas). **recurrente_ok 3641→3749** (+108 nombre vía carátula) + `caratula_rol_sin_nombre` 61; **cobertura mérito 88,4%→90,5%** (91,8% nombre-o-rol). Manifest [CLEAN] 65. Hallazgo: DOS ejes — Eje B recurrente/recurrido (=petitioner) ≠ Eje A actor/demandado. **Pendiente: validar 91,8% (eyeball) + capa-cuerpo tail (~235 mérito, carátula plana, ver B-tail) + frente 3 arrastre de zona (~103)**. Desbloquea M25 (rol disponible). **H157:** eyeball (gate A, 30 casos) → **parte 96,7% correcto** + 91,8% conteo confirmado real; **fix de rol masculino v0.6** (rol +242, 191 nombres limpiados, 0 regresión). `recurrente_ok 3749→3745`, `caratula_rol_sin_nombre 61→65`. Tail (~235) y frente parse_parte (ticket consolidado) siguen pendientes. **H160 — Capa 2 (parseo) CERRADA + capa CARÁTULA nueva (`derivar_partes` v0.7→v0.11):** frente `parse_parte` CERRADO (ver fila propia: MP `mp_fiscal`/`mp_defensa`, representado, penal, `por_derecho_propio`, fix `Dr.`). **Capa carátula — recuperación de NOMBRE del `rol_sin_nombre`:** `rol_causa` (el token actora/demandada del marcador "deducido por la actora EN LA CAUSA X c/ Y" elige el lado de la causa: actora→X izq, demandada→Y der; sigue Eje B, la causa solo provee el nombre del lado ya señalado) **recupera 66 nombres** (41 actora + 25 demandada, **0 swaps** validados contra el lado de `c/`) + name-match letrado↔carátula normal "X c/ Y" (≥2 tokens apellido+nombre → `por_derecho_propio`, p.ej. Szelagowski/Gil Domínguez, 2) + fallback `solo_letrado`→`derivar_de_caratula` (PASO 4 también cuando el epílogo solo nombra al letrado, preservando el recurrido del traslado). **`NAME_RECOVERED` 43→106, `solo_letrado` 47→9** (los 9 residuales = letrado de parte no nombrada ni en epílogo ni en carátula, sentinel correcto). Capa 0 deshifenización soft-hyphen (3079 epílogos afectados, 420 nombres limpios). Validado vs 10 fallos enteros extraídos (Szelagowski/Gil Domínguez→pdp, Torre/Benegas/Laitán→actora con nombre, Zubiri/Castellucci, 329_p1541→Torres/penal). **H161 — recupero del pie perdido (`extraer_epilogos` v0.3 + `derivar_partes` v0.13, filas propias):** fallback `sin_zona` + fix colisión terminador-Norma → **cobertura mérito `recurrente_ok` 91,9%→92,8% (2637→2664, +27)**; overall 3806→3845. Distribución de fuente (3836 con nombre): epílogo 3690 (`recurso` 2618 + `+traslado` 1072 + `nombre_recurrente` 8) · carátula 125 · carátula_vía_letrado 13. **H162 — handler de INVERSIÓN (`derivar_partes` v0.14, ver fila parse_parte L184):** 146 recurrente + 4 recurrido + 2 correcciones; `recurrente_ok` 3845; sha `f2894294…`. **H163 — cruce NOMBRE-desde-índice (`derivar_partes` v0.15):** `_partes_desde_indice`+`_refinar_nombre_desde_caratula` cruzan `case_name_indice` "X c/ Y" anclado a `c/` para los rol-conocido-sin-nombre → **42 nombres** (eyeball 42/42); `recurrente_ok` 3845→3846 (calidad, no conteo); sha `8b5eb721…` v0.15, `[CLEAN] 65`. **Capa de adjudicación manual v0.16 CONSTRUIDA y REVERTIDA** (override pisa el regex y tapa los fallos; no escala a 60k). **Gold congelado fuera del pipeline:** `partes_gold_nombre.csv` (72: 42 `caratula_c/`/regex-OK + 27 `pipe_editorial` + 3 `cuerpo_caption`/regex-NO); cobertura regex-vs-gold **42/72**. **Pendiente H164:** ¿`csjn_editorial_indice_partes.csv` conserva el `c/` que el índice colapsado perdió? → cruce vs gold (27 `pipe`) + caption del cuerpo (3) → medir, no parchear. |
| post-B010 | recalibrar `is_originaria` / `inadmisible_280` / art. 4 sobre el considerando más preciso | pendiente (ver **B135**, cuantificado; **+3 candidatos FN H174:** 329_p3403, 330_p4526, 338_p699 — Autos y Vistos originarios flaggeados 0; 338_p699 recuperaría el mérito solo con el flip, EXTRA_GRANT ya matchea) |
| B135 | `is_originaria` SUBDETECTA (señal de demanda originaria disponible pero no usada en el gate) | **(a)+(b) CERRADO H172** — cableado a parser v23.1 (mask RE_RUNNING_HEAD antes de _unhyphenate + 5ª señal «competencia originaria» pelada con 4 guards por-match local/apelada/precedente/provincial W=120). Flip-set 43 (PoC poc_b135_flips v0.1→v0.3, anclas A1-A6 [OK]) = 39 TP + 4 FP-F5 aceptados 0,07% (349_p163/347_p2146/347_p2286/334_p1842). is_originaria 546→589; ripple is_merit 3003→3006 (+6/−3, B136). Divergencia M39 234→219, M1-parser=0. Ensanche art.117 RECHAZADO (0TP/1FP). M1 15→14 (337_p901=Duarte FP-CIDH). **(c) señal compuesta PENDIENTE** (case_name+corroboración+ausencia recurso; precisión case_name-solo ≈11% H156). Paso 1 de M39 EJECUTADO. **H178 (paso 3): 3 originarias no capturadas (329_p3403, 344_p3476, 348_p473) quedaron is_merit=0 como costo documentado — (c) las recupera de punto único vía la rama originaria del gate, lo que le sube el ROI**. **(c) CERRADO H181** — señal 6 compuesta (case_name ensanchado-invertida ∧ pelada-con-guards sobre ventana Resulta, parser v24.1); flip-set 6=6TP/0FP; orig 589→595, merit +5 vía gate (+1 Equística vía v1.16). Corrección H178: los «3 autorreparables» eran 2+1 espurio (348_p473 = fila fantasma → B045). **B135 COMPLETO** |
| M32 | clasificador de TIPO SCDB (petitioner/respondent): mapear el NOMBRE del recurrente (M29) a la taxonomía categórica de Spaeth (~200-300 clases: Estado federal / provincial / empresa / particular / imputado / agencia) | **NUEVO H156** — capa nueva, NO fix. M29 da nombre + rol procesal; el TIPO no está en el texto (es conocimiento del mundo) → requiere clasificación inteligente, NO regex. Complicaciones: misma entidad mil grafías (AFIP/DGI), ambigüedad real, cola larga (empresas/personas). Opciones: (1) diccionario+reglas (determinístico, auditable, techo bajo); (2) LLM (cubre cola larga, ROMPE determinismo REE/Dataverse); (3) **híbrido rec.** (80% determinístico + residuo a modelo con revisión, salidas congeladas + κ). Llena el gap "petitioner/respondent prospectivo" del CODEBOOK §10. Va DESPUÉS de M25. Antes: verificar la lista exacta de códigos del codebook de Spaeth para fijar el crosswalk. **NOTA H157 (vínculo con `materia` v3.2):** M32 y `materia` son el MISMO tipo de problema (clasificación semántica, no extracción de patrón → híbrido determinístico+clasificador, gold nuevo, validación REE con discusión del no-determinismo) — conviene encararlos con el mismo molde arquitectónico. **Decisión de taxonomía PENDIENTE (M32):** ¿adoptar la taxonomía de Spaeth tal cual (crosswalk 1:1, comparabilidad directa con SCDB) o una adaptada al sistema argentino (Estado nacional/provincial/municipal / ente autárquico / empresa / particular / imputado…; más fiel, rompe comparabilidad)? Misma tensión comparable-vs-fiel que el camelCase descartado. No resolver hasta llegar a M32. **NOTA H159 (flag adyacente `parte_anonimizada`):** en casos de menores la parte va anonimizada a iniciales punteadas ("E. G. P. B.", "M. V. C.", "K. A. M."). Detectable por patrón (nombre = puras iniciales punteadas) → flag derivado barato: un anonimizado es SIEMPRE `particular` para M32 (no entidad-tipo) y NUNCA hay que intentar entity-linking entre casos. Además marca la clase familia/menores. Aditivo, capa de partes. |
| parse_parte — frente consolidado | `parse_parte` tira partes recuperables en 3 patrones afines: (a) "la defensa de X", (b) "apoderado/a de X" / "a favor de X" / "en ejercicio de la defensa de X", (c) Ministerio Público (Fiscal/Defensor/Procurador/Asesor Gral. = funcionario-parte) | **NUEVO H156 / RE-MEDIDO H157 (magnitud 6×).** El ticket original estimaba "~4 carátulas" (Careaga/Ibañez/Berraz/Benítez) — el conteo en disco da **24** "la defensa de X" en `recurrente` (tomos 329-347), no 4. Frente (c)/(b) descubierto vía los `solo_letrado` (idea Guillermo: ¿abogado apelando honorarios?): de **47 solo_letrado (31 mérito)**, honorarios per se es raro (1/47 dice "honorario", ~2 "causa propia"), pero el desglose en disco da **~23 Ministerio Público** (funcionario = parte institucional; debería ser nombre + rol `penal`/MP, hoy sentinel) + **~9-12 parte nombrada recuperable** (`apoderado de X`/`a favor de X` literal en el clause, se tira) + ~13 letrado genuinamente pelado (acá sentinel correcto). **(a) y (b)/(c) son el MISMO patrón sin resolver** → una sola extensión a `parse_parte` (`la defensa de | apoderado/a de | a favor de | en ejercicio de la defensa de → parte X`; MP → nombre + `penal`) liquida ambos. **Frente consolidado ~30-40 casos** (~24 carátulas + ~9-23 solo_letrado), no "~4". **Consecuencia en cobertura:** los 31 solo_letrado de mérito se cuentan hoy dentro del 91,8% nombre-o-rol porque `recurrente_rol="solo_letrado"`≠vacío, pero es sentinel, no rol procesal usable → cobertura estricta **nombre-o-rol-real = 90,7%** (2604/2870), y parte del gap es recuperable (miss de extracción, no ausencia). **Decisión de taxonomía PENDIENTE (no es regex):** rol del MP — ¿`penal` o un rol propio `ministerio_publico`/`fiscal`? Conecta con M25 (inversiones) y M32 (tipo SCDB del petitioner) → no apurar. TOCA función compartida con el epílogo (los 3749) → su propia verificación de no-regresión. Scope a fijar con la data del eyeball (A) junta (decisión H157: eyeball primero). Bajo ROI individual, pero consolidado y con decisión de schema embebida. **ACTUALIZACIÓN H157 (post-eyeball):** el eyeball destapó que el frente MÁS grande no era ninguno de (a)/(b)/(c) sino el **rol masculino** (`RE_ROL`/`RE_CARATULA_SOLO_ROL`/`RE_CORTE` feminine-only, 227 casos) → **CERRADO H157** (`derivar_partes.py` v0.6, alternancia masc + `_ROL_CANON`, 0 regresión, +169 rol usable mérito; cierra de paso 13 falsos-positivos penal). **SIGUE ABIERTO el resto del frente:** (a) la-defensa-de [24] · (b)/(c) apoderado-de/a-favor-de/MP [~30] · + **NUEVOS de H157:** **RE_REPDE over-fire en "por sí y en representación de"** (`343_p1758`, ÚNICA misatribución de los 30 — devuelve al representado, tira al que recurre por sí; fix: si hay "por sí", el principal es quien recurre por sí) · **"(" colgado en `RE_MARK_NOMBRE`** (formato viejo, ~8: `329_p1514`/`329_p6002`) · **over-capture de recurrido en `RE_MARK_TRA`** (`348_p1334`: el traslado se come la línea "Recurso de queja interpuesto por…" siguiente; terminador débil) · **rol penal no detectado en "defensor oficial de X"** del nombre_recurrente/carátula (`330_p4476`/`330_p487`). Todos tocan `parse_parte`/regex compartidas → una sola no-regresión sobre los 3745. **PARCIAL CERRADO H159 (`derivar_partes` v0.7):** BUG1 (`RE_REPDE` "por sí" precedence — el principal es quien recurre por sí, no el representado) + BUG2 ("(" colgado, strip en `_trim_nombre`) cerrados; ruteo del head rol-pelado ("el actor") a `caratula:rol_sin_nombre`. 36 cambios sobre baseline v0.6, 0 regresión, 16 misatribuciones corregidas (14/16 menores), validado por `diff_partes_v06_v07.py` [CLEAN]; `343_p1758` (ANTONIO) recuperado vía carátula. **SIGUEN ABIERTOS:** terminador (→ v0.8, fila propia) y (a) la-defensa-de / (b) apoderado-a-favor / (c) MP — estos tres con **decisión de taxonomía pendiente** (rol MP `penal` vs propio; conecta M32), NO regex. **CERRADO H160 (`derivar_partes` v0.10, Capa 2 parseo):** los tres patrones resueltos en `parse_parte`, validado contra 10 fallos enteros extraídos + diff. (a)/(b) la-defensa-de / apoderado-de / en-ejercicio-de-la-defensa / a-cargo-de-la-defensa / abogado-del-condenado → **parte X** (penal si imputado, vacío si civil). (c) **MP con rol ADJUDICADO con Guillermo:** `mp_fiscal` (fiscal/fiscalía/Procurador Fiscal·General — acusa, MPF) y `mp_defensa` (defensor público/oficial/general · asesor de menores·incapaces·pobres·ausentes — defiende, MPD) → el **funcionario es la parte**; defensor DE imputado nombrado → imputado/`penal` (NO MPD). Resuelta la tensión `penal` vs propio: tokens propios `mp_fiscal`/`mp_defensa` (más legibles, conectan M32). + fix indicador `Dr.` (`Dres?\.`→`Dr(?:es)?\.`, 228 "Dr." singular que no entraban) + `por_derecho_propio`/`con su propio patrocinio`/`en causa propia` + Defensor del Pueblo = institución-parte (no defensa penal). **Bug intra-sesión cerrado:** over-fire `mp_defensa` cuando el imputado se nombra ("a cargo de la defensa de Justo Santiago Torres" → MPD en vez de Torres/penal, `329_p1541`); patrón "de la defensa de X" le gana a `RE_DEFENSA_MP`. Distribución final: `mp_fiscal` 0→81, `mp_defensa` 0→16, `por_derecho_propio` 10→44, `solo_letrado` 47→9. |
| multi-recurrente — rol single-valued | `recurrente_rol` guarda SOLO el rol del recurrente primario (leftmost); en multi, el resto se pierde | **NUEVO H157 (obs. Guillermo).** Cuando recurren DOS partes de lados opuestos (p.ej. `333_p2136` "Fargosi, **actor en autos**… y por la ANSeS, **demandada**"), el leftmost toma "actora" y descarta que la demandada también apeló. `multi_recurrente` lo flaguea (155 casos), pero el rol queda parcial. **Impacto M25:** un multi con roles mixtos (actor + demandada apelaron) es AMBIGUO para partyWinning → M25 debe tratarlo aparte (skip/flag), no asumir el rol primario. **Decisión de diseño PENDIENTE:** (a) mantener rol=primario + flag, documentar convención (actual); (b) `recurrente_rol` multi-valuado ("actora\|demandada"). No apurar — conecta con M25 y el value-set. **Gap colateral de `RE_MULTI`:** no flaguea "; y la X" sin "por" (`332_p674` "IVE… y la Empresa Constructora INDECO" quedó multi=no); el flag agarra "y por X" pero no "y la X". **MEDIDO H157:** la señal "y el/la X" da 68 candidatos, pero 27 son co-letrado ("y el Dr/Dra") + 14 tras representación/apoderado + varios nombre de institución ("y la Familia") → residuo silencioso REAL **~10-15**, NO separable por regex de co-letrado/institución/nombre-compuesto. **NO naive-fixear `RE_MULTI`** (flaguearía co-letrados como co-partes = FP en el flag, peor que el residuo). Dejar conservador (alta precisión); el residuo silencioso ~10-15 es límite conocido documentado. Separar co-parte de co-letrado necesita entender, no matchear (misma raíz que la dificultad de partyWinning en multi). **Gap 2º NUEVO H187 (B145 colateral):** `RE_MULTI` evalúa solo el CLAUSE capturado; cuando la señal plural vive en la LÍNEA del marcador («Recursos extraordinarios interpuestos por:») queda fuera de la evaluación → 341_p1727 flipeó multi si→no pese a pie multi genuino («a) Comisión… b) Estado Nacional…»). Candidato barato: evaluar RE_MULTI también sobre el match completo (m.group(0)), no solo group(1); dimensionar antes (cuántos marcadores plurales con clause sin «y por»). |
| terminador over-capture (Traslados plural / línea siguiente) | `RE_MARK_REC`/`RE_MARK_TRA` no frenan ante "Traslado**s**" plural ni cierran el traslado → se comen la línea siguiente | **NUEVO H157.** `RE_MARK_REC` termina en `\bTraslado\b` (singular) → ante "Traslados contestados" (plural) no frena y over-captura la cola del traslado (`340_p1775` Milagro Sala: el rol se leyó de la cola, penal→querellante en v0.6, ninguno limpio). También `348_p1334`: `RE_MARK_TRA` se comió la línea "Recurso de queja interpuesto por el Fisco…" siguiente. Fix: terminador `\bTraslados?\b` + cierre del traslado en la línea. Toca el recurrido/over-capture, no el recurrente con nombre. Bajo volumen, pero ensucia rol cuando dispara. **→ TARGET v0.8 (H159):** terminador `\bTraslados?\b` + cierre del traslado en línea. Medido en disco (H159): de 47 over-capture en `RE_MARK_TRA` + 64 con "Traslados" en el clause de `RE_MARK_REC`, la **corrupción REAL son ~3** (`348_p1334`, `330_p298`, `345_p549`); el resto es cosmético — `parse_parte` recupera el nombre al recortar en el primer marcador de rol. Los "corruptos" restantes de `RE_MARK_REC` (~8) son **multi-recurrente** ("; y por X"), no terminador → fila de arriba (decisión pendiente). **CERRADO H161 (`derivar_partes` v0.13) — 2º defecto del terminador (colisión nombre-vs-footer):** los terminadores del lookahead (`\bTraslados?\b|\bTribunal\b|\bProfesional|\bNorma\b`) estaban SIN anclar → matcheaban dentro del clause del recurrente cuando una parte se llamaba "Norma X" (nombre de pila) o contenía "Tribunal"/"Profesional" ("Superior **Tribunal** de Justicia", "Consejo **Profesional** de…"), truncando a vacío/parcial. Fix: anclar a inicio de línea (`^Traslados?\b|^Tribunal(?:es)?\b|^Profesional|^Normas?\b`) — el footer editorial SIEMPRE arranca línea; bonus: `^Tribunal(?:es)?` agarra el plural "Tribunales que intervinieron". **+6 nombres recuperados** (`329_p4524`/`332_p2146`/`333_p68`/`334_p223`/`346_p193` ya rotos en baseline + `346_p811` destapado por el fallback de B) **+14 correcciones** (de-trunca / de-basura `.Tribunal` / abogado→parte: `329_p2614` Coriolano→Lourtau, `331_p2449` Gavernet→Lima/penal). Validado: diff v0.12→v0.13 = 6 GANA, **0 PIERDE**, 14 CAMBIA (todas mejoras), 0 regresión sobre los 3806. NOTA: `recurrente_ok` no sube (los Norma ya contaban como ok con captura vacía) → mejora de CALIDAD, no de conteo. |
| extractor epílogo — `sin_zona` en cierre por firma | `extraer_epilogos.py` deja `sin_zona` fallos que SÍ tienen pie editorial, cuando el caso cierra `fin_por_firma_actual`: el pie va DESPUÉS de la firma y cae fuera de la ventana `[linea_inicio, linea_fin]` | **NUEVO H159 — confirmado_cuantificado.** Señal limpia: de los cerrados `fin_por_firma_actual`, **100/113 (88%) caen `sin_zona`** vs ~24% base; ANTONIO `343_p1758` es el testigo (firma 11893, pie 11894–11910, dentro de `linea_fin_real` 11910 pero fuera de `linea_fin`). El borde OSDE/ANTONIO está limpio (`343_p1752` OSDE = `ok`). **Residual real = 30 huérfanos de mérito** (de los 100: 15 recuperados por carátula como ANTONIO + 19 `rol_sin_nombre` + 30 sin recurrente; su `case_name_cuerpo` es Eje A "Apellido c/ X", el PASO 4 no dispara → el pie es su ÚNICA fuente, p.ej. `344_p2669` tiene "E. G. P. B." solo en el epílogo perdido). Es una tajada nítida del body-search (~206). **OJO `linea_fin_real` no sirve de cota** (a veces < `linea_fin`): ventana robusta = firma → `linea_inicio` del caso siguiente. **Estado del fix:** diseñado, NO implementado — toca `extraer_epilogos.py` (no subido aún). Bump propio. **NOTA H160 (2º frente del extractor):** la DESHIFENIZACIÓN del epílogo vive HOY en `derivar_partes` (Capa 0, `_deshifenar`, soft-hyphen-only U+00AD) como **STOPGAP** — el fix de producción es 1 línea soft-only en `extraer_epilogos.py` con la MISMA regla, NO el `parser._unhyphenate` de prosa (que une el guión REGULAR separador de entidad y corrompe "Estado Nacional- Ministerio"→"NacionalMinisterio"). Migrar cuando se prefiera limpiar en la fuente; mientras, el deriver lo cubre. **CERRADO H161 (`extraer_epilogos.py` v0.3):** fallback `sin_zona` para `fin_por_firma_actual` — `_pie_desde_firma` escanea el pie desde `linea_fin_real` (=fin de la última zona `firma`, validado en los 30) hasta `linea_inicio` del caso siguiente, con guard al footer (`^Tribunal(es)?`/`^Profesional`), saltando artefactos de página (`RE_PAGE`). **+89 epílogos recuperados** (sin_zona 1352→1263); de los 30 huérfanos de mérito, **27 recuperan recurrente** (2 negativos correctos: `337_p45` sin pie / `348_p473` originaria Eje-A; 1 bloqueado por colisión "Norma" → resuelto por `derivar_partes` v0.13). **Convención validada vs zonas.csv:** la zona `epilogo` real arranca firma+1 (72,6%) / firma+4 con artefacto (8,3%) → el ancla+`RE_PAGE` la replica. **Deshifen migrada (deuda #3):** `_deshifenar` soft-only (U+00AD) ahora en el extractor, idempotente con el de `derivar_partes` (que queda de defensa); preserva el guión-separador de entidad. `csjn_casos_epilogo.csv` regenerado (sha `56eae57f…` v0.3), manifest re-sellado. |
| `RE_MARK_REC` — marcador `por:` (dos puntos) | el ancla del marcador exige `…por\s+` → el formato viejo "interpuesto **por:** X" (sin espacio antes de `:`) no matchea | **NUEVO H161 — confirmado_caso_testigo.** `337_p948` ("Fisco Nacional (AFIP-DGI)") tiene el pie recuperado por el fallback de B pero `parse_parte` cae a `sin_marcador_recurso` porque `RE_MARK_REC` pide `por\s+` y "por:" no calza. Toca la gramática compartida (`RE_MARK_REC`, los 3845). **Estado del fix:** no diseñado (candidato: `por[:\s]\s*`). Dimensionar corpus-wide antes (¿cuántos "interpuesto por:" hay?). Bump propio de `derivar_partes`. Bajo ROI individual; +1 confirmado, magnitud real sin medir. |
| calidad `parse_parte` — prefijo rol + inversión nombre | el general path de `parse_parte` (a) no stripea el artículo+rol pegado ("la demandada Ciccone S.A.", rol duplicado en `recurrente_rol`) y (b) corta en `RE_CORTE` ANTES del nombre cuando el rol precede ("por la parte actora, NOMBRE" → "la") | **NUEVO H161 — confirmado_cuantificado.** Medido en C (v0.12): **54 recurrentes (38 mérito)** con prefijo artículo+rol pegado, 53/54 de epílogo. Testigos de B: `344_p1030`→`"la"` (corta en "parte actora" antes de "Gisela Denisa Romero"), `344_p220`→rol `penal` espurio (de `RE_PENAL` sobre el "Fiscal" del REPRESENTANTE, no de la parte "Provincia del Chaco"), `347_p905` nombre MP sucio. Afecta `epilogo:recurso` corpus-wide. **NO uniforme** (algunos tienen nombre tras el rol, otros van sin nombre tras "la actora"→representación) → no es strip a ciegas. Toca la función compartida (los 3690 de epílogo) → su propia no-regresión. **Estado del fix:** no diseñado. Conecta con M32 (limpieza de nombre para el entity-typing). Bump propio. **CERRADO (a)+(b) H162 (`derivar_partes` v0.14) — handler de INVERSIÓN:** `RE_INVERSION` ancla "(art)(parte)? ROL", toma el rol procesal del prefijo y el nombre de lo que sigue, recortado por `RE_CORTE_INV` (superset de `RE_CORTE`: + representaci\w+/representant/apoderad/conjuntamente/"con la representación"/PDP). Si tras el rol va letrado/apoderado, recursa a `parse_parte` (`344_p1835`→"la Municipalidad de Puán"). Rol PROCESAL (decisión H162, 9 PDP triple-validados). RESTRINGIDO a recuperación de nombre (rol-only cae a v0.13). Validado: baseline v0.13 byte-idéntico (`54fe7e27`), **146 recurrente + 4 recurrido + 2 correcciones de representación** (`330_p1034`/`346_p491`), **0 PIERDE, 0 cambio de métrica**. `csjn_casos_partes.csv` sha `f2894294…` v0.14. **SIGUEN ABIERTOS (bumps propios de esta fila):** **bump 2 — penal-falso** (`344_p220`: `RE_PENAL` sobre el "Fiscal" del REPRESENTANTE marca penal espurio a "Provincia del Chaco"; guard: penal solo si no viene únicamente del representante; **RE-MEDIDO H163: 17 casos** —entidades públicas marcadas `penal` por el cargo "Fiscal de Estado/Procurador/Fiscal de Cámara" del representante, no de la parte—, no 1 como estimó H162; una heurística a ciegas regresaría 376 penales correctos —imputado+defensor oficial—, así que el guard tiene que distinguir cargo-del-representante de imputado-nombrado) · **bump 3 — MP office-title garbled** (4 casos `331_p53`/`339_p1453`/`345_p1363`/`347_p905`: `_strip_titulo`/`_letrado_name` sacan solo el primer token del cargo) · **bump 4 — nombre-en-clause no extraído (NUEVO H163, confirmado_cuantificado):** 6 recurrentes con rol pelado + nombre EN el clause que `parse_parte` no saca (la cola lo traba): `342_p583`→"Gardebled Hnos. S.A.", `342_p899`→"Valtellina Sud América S.A.", `342_p1434`→"Equity Group Consultores SRL", `344_p2383`→"María Lucila Colombo", `329_p4140`→"ENCOTeSA", `347_p917`→"Almada Benítez". El handler de inversión debería recortarlos y no lo hace. Pre-existentes (idénticos al golden v0.14, 0 regresión); los destapó la verificación de completitud de H163 (la detección estricta de target —rol pelado a secas— no los veía). Toca la función compartida → su no-regresión. **Estado del fix:** no diseñado. + 4 casos del mismo barrido necesitan carátula (`330_p4459`/`332_p2068`/`333_p1325`/`339_p1302`) → caen en el cruce editorial-index de H164 si se afloja el gating a "empieza con rol pelado". |
| rol por carátula — epílogo con nombre, sin rol (M33) | el rol procesal del recurrente vive en la carátula ("…deducido por la actora en la causa X c/ Y"), pero el paso 4 solo corre si falta el marcador del epílogo; cuando el nombre vino del epílogo sin rol, nunca leemos el rol de la carátula | **NUEVO H162 — confirmado_cuantificado.** De los 2138 `(sin rol)`: **531 con rol leíble directo de la carátula** (frase "la actora"/"la demandada" en `case_name_cuerpo`), 573 con marcador de carátula sin rol legible, 1034 sin marcador. Consistencia: **~415 caen del lado correcto del `c/`**, 61 discrepan, 31 ambiguos. Reusa `RE_MARK_CARATULA`+`_rol`+`_nombre_desde_causa`. **Guard obligatorio:** asignar rol SOLO si el recurrente del epílogo cae del lado del `c/` que da el rol; si discrepa → dejar `(sin rol)`. Impacto: +~415 roles (rol-cobertura de recurrente_ok ~44%→~55%). **Estado del fix:** diseñado, no aplicado. Bump propio (→ entrada **M33**). |
| inflación rol-only → `rol_sin_nombre` (M34) | ~80 casos "la actora, representada por la Dra. X" (parte sin nombre, solo el letrado) cuentan como `recurrente_ok` con nombre "la actora" | **NUEVO H162 — confirmado_cuantificado.** El handler de inversión (bump 1) ya los detecta y vacía, pero quedan como recurrente_ok con nombre vacío en vez de `rol_sin_nombre`. **Mérito-con-nombre honesto ≈ 90,7% (2604/2870)** vs 92,8% reportado (consistente con la cota estricta ya anotada en la fila "frente consolidado"). Re-clasificar mueve recurrente_ok ~−80 y mérito ~−57. Fix: en `derivar_de_epilogo`, si `parse_parte`→("", rol) setear fuente `epilogo:rol_sin_nombre`; en `_registrar` contar fuente endswith "rol_sin_nombre" en el bucket rol_sin_nombre. **Estado del fix:** diseñado, no aplicado. **Mueve canónico → requiere OK explícito.** Bump propio (→ entrada **M34**). |
| multi-recurrente — cola sin resolver (preexistente) | clauses multi-parte con representaciones encadenadas no se segmentan; la cola queda dentro del nombre | **NUEVO H162 — confirmado_caso_testigo.** Testigos `332_p1488` ("Carlos Ernesto Romero y el Dr. César José Torelli, ambos por su propio derecho"), `341_p1619` (Estado Nacional + ENARGAS + Distribuidora, multi-apoderado). NO lo toca el handler de inversión (no arrancan con "el/la ROL"). Afín a la fila "multi-recurrente — rol single-valued". **Estado del fix:** no diseñado. Fuera de scope de B. |
| M39 | eje de mérito BICAPA divergente: `is_merit` ⟺ `es_revision_fondo` — **234→219 mismatches** tras paso 1 (H172) | **NUEVO H170 (entrada madre de D1); PASO 1 EJECUTADO H172.** Desglose original: M1 15 (→B135) · M2A 98 (gate ok) · M2B 18 (MIXTO: →B139 + outcome) · M2C 13 (4 originarias + B139b) · M3 44 (gate ok) · M4 24 asides B129 + 3 (→B140 ×2 + variante) · M5 19 (→B138). ORDEN LOCKEADO: **B135 (✓ H172)** → guards del gate (B138/B139/B140) → extender B136 corpus-wide. Post-B135: divergencia 219, M1 convergió (14 salieron; el «1» residual es ruido de la regex amplia del diagnóstico sin guards, no del parser). **PASO 2 SUSTANCIALMENTE EJECUTADO H175** (B138 ✓ v1.12 · B140b ✓ v1.13 · B140a documentado-sin-guard): divergencia 219→208→**216** (los 9 de B140b EXPUESTOS = residuo lado parser, se absorben en paso 3). Próximo: B139 (re-estratificar post-B141), luego paso 3. **H176: B139 re-estratificado/adjudicado/diferido + v1.14 (impugnación): is_merit 3010 · gate=si 2950 · divergencia 216 sin cambio (flip bicapa simétrico). ~7 aciertos-del-gate nuevos adjudicados = insumo directo del paso 3. **H178: PASO 3 EJECUTADO Y CERRADO — is_merit derivado del gate (parser v24.0, fuente única); divergencia 0 POR CONSTRUCCIÓN; D1 RETIRADO (límite: coincide-en-error → B142/M43). M39 CERRADA**|
| M40 | backlog auditoría REE H170: D2 (INOFICIOSO divergido) · D3 (_FONDO 4 copias, 1 divergente) · D4 (280/ac4 duplicada, dedup antes de post-B010) · D5 (normalización asimétrica — RE-JERARQUIZADO: condición previa de M39 paso 1) · D6 (doble gramática pie sin test de contrato) · R2 (=audit B137) · R3 (writers upstream sin lineterminator → CRLF) · R4 (columnas sin REQUIRED en derivar_recursos) · R5 (merge sin assert) · E1 (changelogs inline ~9k) · E2 (fuente CRLF) | **NUEVO H170** — confirmado_caso_testigo (líneas citadas en BITACORA H170). Triage por ROI pendiente; D5 sube por M39/B135(b) |
| M66 | sjconsulta como segundo codificador externo (votos, secretaría, sentido, citas posteriores) | **NUEVO H221** — votos 2006-2026: 10171/10281 posiciones (98,9%), κ 0,960 [0,950; 0,969] reproducible (`kappa_sjconsulta.py`); 2016-2026 censo (cobertura completa salvo 05/2023), 2006-2015 codificación parcial de SJ; secretaría solo desde ~2015 |
| M67 | `mayoria` = voto que encabeza aunque tenga una sola firma: derivar el tamaño del bloque encabezante | **NUEVO H221** — medido: 295/5732 fallos con voto de cabeza sin mayoría absoluta (H230, v45.0; H221 daba 298/5703); entre los no unánimes, 303/2194 = 13,8% sin mayoría absoluta; sensible al tamaño del tribunal |

**Integración de materia capa 1 (pendiente):**

| Ítem | Qué | Estado |
|------|-----|--------|
| CODEBOOK | documentar `materia` / `materia_capa` / `materia_fuente` (tributario = capa 2) | pendiente |
| csjn_analisis_v4 | left-join del sidecar por `caso_id_canonico` | pendiente |

**Sui generis / terminales:** 8 `sui_generis` (Jurado de Enjuiciamiento + Consejo de la Magistratura) sin label, pendientes de lectura (cuestión federal / disposición) antes de taxonomía.

**Cola larga sin triar:** las secciones `Deuda ACTIVA — Parser/Auditor` (B014–B099, M0x, VIS, A0x) tienen entradas viejas SIN marcador de estado — dormidas/superadas en su mayoría. Requieren un pase de triage de LECTURA para confirmar estado; NO están en este tablero hasta triarlas (escalón 2 del reordenamiento de DEUDA).


<!-- H232:indice:inicio -->
## Índice de deuda cerrada

Las entradas cerradas de este archivo se mudaron sin cambios a `DEUDA_CERRADA.md` en la sesión H232. Esta lista tiene una línea por entrada mudada, con el título tal como figura allá y la sesión de cierre. Buscando el código en este archivo se ve que la entrada existe, que está cerrada y dónde leerla. Cuando un bug se cierra, su entrada se muda y se agrega su línea acá.

**Entradas mudadas (96)**

- B001 — Bug `pg_fin + 1` del cruzador · cierre 2026-05-09 · DEUDA_CERRADA.md
- B002 — `fallo_cruza_archivos` calibración (efecto colateral §3.6.a) · cierre 2026-05-09 · DEUDA_CERRADA.md
- B003 — Hojas complementarias tomos 331-334 (Fase 1) · cierre 2026-05-09 · DEUDA_CERRADA.md
- B004 — Último fallo del tomo arrastra aparato editorial · cierre 2/5/2026 · DEUDA_CERRADA.md
- B005 — `RE_APERTURA` estricto doble espacio (parcial) · cierre 2026-05-09 · DEUDA_CERRADA.md
- B007 — `ok_sin_marcador_apertura` reclasificado (descriptivo) · descarte: reclasificado como fenómeno editorial, no es bug del pipeline · DEUDA_CERRADA.md
- B008 — Fix 1: V1 como fuente primaria de `case_name_cuerpo` · cierre commit 2adda06 · DEUDA_CERRADA.md
- B013 — Bug XII: cascada del dispositivo por falso positivo · cierre H035 y H038 · DEUDA_CERRADA.md
- B029 — `collect_firma_lines` con `max_lines=40` (resuelto por B055) · cierre H062 · DEUDA_CERRADA.md
- B030 — `detectar_fin_real` excluye solo primeras 5 líneas (= B018) · cierre H062 · DEUDA_CERRADA.md
- B039 — Tomos antiguos sin `marcador_apertura_siguiente` (descriptivo) · cierre H062 · DEUDA_CERRADA.md
- B046 — Casos desaparecidos por bloque vacío en cruzador (no manifestado) · cierre H062 · DEUDA_CERRADA.md
- B060 — Pista 2 de `detectar_fin_real` matchea firmas como sumarios · cierre H040 · DEUDA_CERRADA.md
- B100 — `FUERA_DE_TERMINO` falso positivo en reposiciones contra resolución de la Corte — CERRADO H093 · cierre H093 · DEUDA_CERRADA.md
- B101 — `FALTA_SENTENCIA_DEFINITIVA` falso positivo en outcome `otro` (match en dictamen/antecedente, no holding) — CERRADO H094 · cierre H094 · DEUDA_CERRADA.md
- B102 — `extraer_caso.py` ancla en el volumen equivocado en tomos con volúmenes solapados — CERRADO H094 · cierre H094 · DEUDA_CERRADA.md
- B103 — `DEPOSITO_PREVIO` falso positivo en revocatorias contra una resolución previa de la Corte — CERRADO H096 · cierre H096 · DEUDA_CERRADA.md
- B107 — Cascada de `outcome` mal-clasifica negación y «excepción de incompetencia» — CERRADO H103 · cierre H103 · DEUDA_CERRADA.md
- B108 — `competencia` (incompetencia originaria) cae a `outcome=otro` — CERRADO H104 · cierre H104 · DEUDA_CERRADA.md
- B109 — Sobre-trigger `inadmisible_280` / `inadmisible_acordada_4` en outcome de quejas desestimadas — CERRADO H106 · cierre H106 · DEUDA_CERRADA.md
- B112 — `outcome=originaria` era category error (tipo de proceso, no disposición) — CERRADO H104 · cierre H104 · DEUDA_CERRADA.md
- B113 — `Declarar abstracta` (infinitivo) cae a `otro` en vez de `abstracto` — CERRADO H105 · cierre H105 · DEUDA_CERRADA.md
- B114 — `tribunal_origen` fragmentado por OCR (corte de línea / running-head) y no normalizado — CERRADO H111 · cierre H111 · DEUDA_CERRADA.md
- B115 — Merge de fallos por hueco en índice de partes (familia B009) — CERRADO H109 · cierre H109 · DEUDA_CERRADA.md
- B116 — `pagina_no_en_mapa`: páginas-apertura-de-sección sin header en el mapa (familia B009, lado cuerpo) — CERRADO H110 · cierre H110 · DEUDA_CERRADA.md
- B117 — Zona `epilogo` absorbe la cola del considerando (cuerpo) a mitad del bloque — CERRADO H184 · cierre H184 · DEUDA_CERRADA.md
- B118 — `por_ello`/dispositivo truncado por running-head de página (pierde la disposición de fondo) — CERRADO H126 · cierre H126 · DEUDA_CERRADA.md
- B119 — `is_merit` sobre-incluye NO-fondo (capa disposición) — CERRADO H121 · cierre H121 · DEUDA_CERRADA.md
- B010 — `RE_CONSIDERANDO` restrictivo + `.match()` con anclaje `^...$` — CERRADO H064 · cierre H064 · DEUDA_CERRADA.md
- B136 — `is_merit` excluye originaria DE FONDO (premisa SCDB falsa) — golden/eje partyWinning afectados — CERRADO H169 · cierre H169 · DEUDA_CERRADA.md
- B138 — `RE_RECHAZA_REC` sobre-dispara en la denegatoria de acceso pura → `es_revision_fondo=si` espurio — CERRADO H175 · cierre H175 · DEUDA_CERRADA.md
- B141 — Falso terminador de oración en el chunk de `_barrer`: inicial anonimizada / numeral romano a fin de línea truncaba el dispositivo — CERRADO H174 · cierre H174 · DEUDA_CERRADA.md
- B143 — FP latente del gate: «nulidad de todo lo actuado» (nulidad DE ACTUACIONES) cuenta como fondo vía el alt window-free de DISP — CERRADO H177 · EXTENDIDO v1.18 H181 · cierre H177 · DEUDA_CERRADA.md
- B019 — `detectar_fin_real` off-by-one en firmas multilínea — CERRADO H223 · cierre H223 · DEUDA_CERRADA.md
- B032 — `RE_VOTO_HDR` requiere "Señor[es]" / "Vicepresidente" / etc. — CERRADO H063 · cierre H063 · DEUDA_CERRADA.md
- M01 — Re-recorrer parser y actualizar PIPELINE.md — CERRADO H062 · cierre H062 · DEUDA_CERRADA.md
- M05 — Verificación caso-a-caso de identidad de los 32 oks de XXI-v — CERRADO H062 · cierre H062 · DEUDA_CERRADA.md
- M09 — Detección sin constraint de zona (deuda arquitectónica) — APLICADO H064 · cierre H064 · DEUDA_CERRADA.md
- M16 — Refacción del explorador Streamlit para auditoría a ojo — CERRADO H186 · cierre H186 · DEUDA_CERRADA.md
- B063 — Conjueces faltantes en JUECES_CONOCIDOS ✓ CERRADO · cierre H043 · DEUDA_CERRADA.md
- B064 — LUIS CÉSAR OTERO no matchea pese a estar en JUECES_CONOCIDOS ✓ CERRADO · cierre H043 · DEUDA_CERRADA.md
- B066 — RE_VOTO_HDR/RE_DISID_HDR: "juez/jueza" requiere filtro posicional — INVALIDADO · cierre H044 · DEUDA_CERRADA.md
- B067 — Tier 3: dispositivo retry sin techo ✓ CERRADO · cierre H044 · DEUDA_CERRADA.md
- B068 — Moliné O'Connor en JUECES_CONOCIDOS — CANCELADO · cierre H045 · DEUDA_CERRADA.md
- B077 — Quiebres de línea con guión rompen detección de outcomes — APLICADO H066 · cierre H066 · DEUDA_CERRADA.md
- B078 — RE_ACORDADA_4 no captura "art. N de la acordada 4/2007" — APLICADO H066 · cierre H066 · DEUDA_CERRADA.md
- B079 — MERIT_OUTCOMES incompleto en classify_outcome — CERRADO H067 · cierre H067 · DEUDA_CERRADA.md
- B083 — considerando_text incluye residuo_caso_anterior — CERRADO H071 · cierre H071 · DEUDA_CERRADA.md
- B084 — Tier 4 dispositivo "así se resuelve" — CERRADO H071 · cierre H071 · DEUDA_CERRADA.md
- B085 — 7 "Por ello" genuinos no detectados por Tier 1/2/3 — CERRADO H072 · cierre H072 · DEUDA_CERRADA.md
- B087 — 4 unanime que deberían ser segun_su_voto (wcM≤4) — CERRADO H072 · cierre H072 · DEUDA_CERRADA.md
- B088 — 330_p2849 linea_fin_real desbordada al índice editorial (110k wc) — CERRADO H072 · cierre H072 · DEUDA_CERRADA.md
- B091 — classify_outcome no detecta "revoca" en textos con "tribunal resuelve" — CERRADO H073 · cierre H073 · DEUDA_CERRADA.md
- B093 — Pista 1 falsa carátula por token genérico en citas del cuerpo — CERRADO H073 · cierre H073 · DEUDA_CERRADA.md
- B094 — Pista 1 forward matchea firma de juez como carátula del siguiente — CERRADO H074 · cierre H074 · DEUDA_CERRADA.md
- M11 — Versionar scripts canónicos con __version__ — CERRADO H076 · cierre H076 · DEUDA_CERRADA.md
- M12 — Harness de regresión del parser (red para refactor) — APLICADO H084 · cierre H084 · DEUDA_CERRADA.md
- M13 — Descomposición de procesar_archivo (función monstruo) — CERRADO H091 · cierre H091 · DEUDA_CERRADA.md
- M14 — Manifiesto de procedencia del pipeline (trazabilidad) — IMPLEMENTADO H087 · cierre H087 · DEUDA_CERRADA.md
- B122 — Zonificador: dispositivo cortado/ausente, carátula faltante, contaminación entre fallos — CERRADO H126 (dispositivo truncado) · cierre H126 · DEUDA_CERRADA.md
- B145 — `RE_MARK_REC` de derivar_partes sin tolerancia «y fundado»: gramática v1 gemela de la reemplazada en extraer_epilogos — CERRADO H187 · cierre H187 · DEUDA_CERRADA.md
- M21 — Recuperación del `por_ello` truncado: skip en `_barrer` (F1) + masking del banner (F2) + skip de RE_PAGE_HEADER (F3) — CERRADA H181 (F1 H126 · F2 H138, cerrada H232 · F3 H181) · cierre H181 · DEUDA_CERRADA.md
- B124 — `por_ello` mislocalizado: `_barrer` ancla el PRIMER "Por ello", no el del dispositivo — CERRADO H130 · cierre H130 · DEUDA_CERRADA.md
- B127 — Dispositivo bifásico (admisibilidad + fondo) — CERRADO H139 (premisa refutada: `search` es global) · cierre H139 · DEUDA_CERRADA.md
- B128 — `extraer_caso.py` stale post-H113: lee `considerando_text`/`por_ello_text` de `csjn_casos.csv`, que ya no los tiene — CERRADO H135 · cierre H135 · DEUDA_CERRADA.md
- M25 — `parte_ganadora`: detector real del texto en vez de derivarla de la disposición — DESCARTADO H158 (lockeado) · cierre H158 · DEUDA_CERRADA.md
- B129 — Falso inoficioso: `result\w+ inoficioso` (dictamen PGN) clasifica revocación como `abstracto` — CERRADO H145 · cierre H145 · DEUDA_CERRADA.md
- B131 — `nulidad del auto de concesión` puede clasificarse como fondo — CERRADO H143 · cierre H143 · DEUDA_CERRADA.md
- B133 — `clasificador_admision` sub-marca la cuestión abstracta (mootness) como NO inadmite — CERRADO H148 · cierre H148 · DEUDA_CERRADA.md
- B135 — `is_originaria` SUBDETECTA: señal de demanda originaria disponible pero no usada en el gate — CERRADO COMPLETO H181 ((a)+(b) H172 · (c) H181) · cierre H181 · DEUDA_CERRADA.md
- M39 — Eje de mérito bicapa divergente: `is_merit` ⟺ `es_revision_fondo` (234 mismatches, taxonomía M1-M5 cerrada) — CERRADA H178 (paso 3 ejecutado; divergencia 0; D1 retirado) · cierre H178 · DEUDA_CERRADA.md
- M42 — Orquestador del pipeline: script único que corra la cadena completa en orden — CERRADO H179 · cierre H179 · DEUDA_CERRADA.md
- M43 — Paquete de re-validación pre-Dataverse: re-κ ciego n300 + κ de es_de_fondo — CERRADA POR REEMPLAZO H224 · cierre H224 · DEUDA_CERRADA.md
- B148 — Detector de firma sobre-extiende: cuerpo/dictamen/cabeza denso en nombres etiquetado como `firma` — CERRADO H193 · cierre H193 · DEUDA_CERRADA.md
- B149 — Detector de dispositivo se pierde «Que por lo expuesto… se hace lugar/resuelve» — CERRADO H194 (fix A, parser v30.0) · cierre H194 · DEUDA_CERRADA.md
- B151 — Ancla del índice de nombres degradada por OCR: entradas pegadas → fallos fantasma + polución de `nombres_indice` — CERRADO H189 · cierre H189 · DEUDA_CERRADA.md
- M46 — Suplemento editorial del catálogo: fe de erratas curada para fallos que el índice oficial omite — IMPLEMENTADO H189 · cierre H189 · DEUDA_CERRADA.md
- B153 — Conjueces no reconocidos en la firma: paneles subcontados — CERRADO H191 · cierre H191 · DEUDA_CERRADA.md
- B154 — Conjueces/variantes residuales destapados por el ciclo H191 (Müller, Leal-«M.», candidatos del top de desconocidos) — CERRADO H192 · cierre H192 · DEUDA_CERRADA.md
- B159 — Zona `dictamen` sin cierre engulle el fallo entero — CERRADO H196 (clase B; clase A escindida → B161) · cierre H196 · DEUDA_CERRADA.md
- M49 — Legibilidad de las capas de materia: rename semántico de `materia_capa` — APLICADO H210 · cierre H210 · DEUDA_CERRADA.md
- B162 — Variantes T1 FP-narrativas ({en_consecuencia, atento_a}) sobre-extienden `dispositivo` — CERRADO H197 · cierre H197 · DEUDA_CERRADA.md
- B172 — `find_case_name` (fallback de `case_name_cuerpo`) sin guards de forma: devuelve citas y fragmentos del dictamen — CERRADO H218 · cierre H218 · DEUDA_CERRADA.md
- B177 — `parse_firma` descarta el "parcial" del calificador: la disidencia parcial se publica como "en disidencia" — CERRADO H225 · cierre H225 · DEUDA_CERRADA.md
- B178 — Calificador "por su voto" publicado sin normalizar: dos etiquetas para la misma posición en `posiciones` — CERRADO H225 · cierre H225 · DEUDA_CERRADA.md
- B180 — Calificador fuera de la línea de firma — CERRADO H226 · cierre H226 · DEUDA_CERRADA.md
- B181 — Calificador deforme que `RE_CALIFICADOR_FIRMA` no lee, y el juez con calificador se publica como mayoría — CERRADO H223 · cierre H223 · DEUDA_CERRADA.md
- B182 — Apellido de juez truncado por OCR en la firma, y el juez desaparece del panel — CERRADO H228 · cierre H228 · DEUDA_CERRADA.md
- B184 — `detectar_juez_en_voto_header` no deshifena el header de dos líneas — CERRADO H226 · cierre H226 · DEUDA_CERRADA.md
- B185 — Calificador "(SU VOTO)" sin "según" ni "por" en la firma, invisible para `RE_CALIFICADOR_FIRMA` — CERRADO H228 · cierre H228 · DEUDA_CERRADA.md
- B187 — Firmas con conjueces en orden apellido-nombre (tomo 348) que ningún patrón de `jueces_csjn.csv` lee — CERRADO H228 · cierre H228 · DEUDA_CERRADA.md
- B191 — Fallo impreso completo clasificado como `sumario_con_link` por una nota al pie ajena — CERRADO H227 · cierre H227 · DEUDA_CERRADA.md
- B193 — Header de voto conjunto: el marcador guarda un solo juez y los co-firmantes quedan sin `texto_voto` — CERRADO H229 · cierre H229 · DEUDA_CERRADA.md
- B194 — Apellido compuesto impreso con raya ("García—Mansilla") que el patrón de la tabla no lee — CERRADO H228 · cierre H228 · DEUDA_CERRADA.md
- B195 — Calificador atribuido al juez anterior cuando entre ambos hay un firmante no reconocido — CERRADO H228 · cierre H228 · DEUDA_CERRADA.md
- M52 — Performance del parser: prefiltro para JUECES_CONOCIDOS (~55% del runtime en juego) — CERRADO H198 · cierre H198 · DEUDA_CERRADA.md

**Resúmenes de sesión del encabezado y Constancia H184, mudados (37)**

Los resúmenes de sesión que estaban encadenados en el encabezado, y la Constancia H184 (encabezado histórico), están en `DEUDA_CERRADA.md`, sección propia, en el orden en que estaban.

- H228 · resumen de sesión del encabezado (2026-11-22) · DEUDA_CERRADA.md
- H224 · resumen de sesión del encabezado (2026-11-22) · DEUDA_CERRADA.md
- H226 · resumen de sesión del encabezado (2026-11-22) · DEUDA_CERRADA.md
- H225 · resumen de sesión del encabezado (2026-11-22) · DEUDA_CERRADA.md
- H223 · resumen de sesión del encabezado (2026-11-21) · DEUDA_CERRADA.md
- H222 · resumen de sesión del encabezado (2026-11-21) · DEUDA_CERRADA.md
- H221 · resumen de sesión del encabezado (2026-11-21) · DEUDA_CERRADA.md
- H220 · resumen de sesión del encabezado (2026-07-29) · DEUDA_CERRADA.md
- H219 · resumen de sesión del encabezado (2026-07-27) · DEUDA_CERRADA.md
- H218 · resumen de sesión del encabezado (2026-07-26) · DEUDA_CERRADA.md
- H217 · resumen de sesión del encabezado (2026-07-26) · DEUDA_CERRADA.md
- H216 · resumen de sesión del encabezado (2026-07-26) · DEUDA_CERRADA.md
- H214 · resumen de sesión del encabezado (2026-07-25) · DEUDA_CERRADA.md
- H212 · resumen de sesión del encabezado (2026-07-15) · DEUDA_CERRADA.md
- H211 · resumen de sesión del encabezado (2026-07-15) · DEUDA_CERRADA.md
- H210 · resumen de sesión del encabezado (2026-07-15) · DEUDA_CERRADA.md
- H207 · resumen de sesión del encabezado (2026-07-14) · DEUDA_CERRADA.md
- H206 · resumen de sesión del encabezado (2026-07-14) · DEUDA_CERRADA.md
- H205 · resumen de sesión del encabezado (2026-07-14) · DEUDA_CERRADA.md
- H204 · resumen de sesión del encabezado (2026-07-13) · DEUDA_CERRADA.md
- H203 · resumen de sesión del encabezado (2026-07-13) · DEUDA_CERRADA.md
- H202 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H201 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H200 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H199 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H198 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H197 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H196 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H193 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H192 · resumen de sesión del encabezado (2026-07-12) · DEUDA_CERRADA.md
- H191 · resumen de sesión del encabezado (2026-07-11) · DEUDA_CERRADA.md
- H190 · resumen de sesión del encabezado (2026-07-11) · DEUDA_CERRADA.md
- H189 · resumen de sesión del encabezado (2026-07-11) · DEUDA_CERRADA.md
- H188 · resumen de sesión del encabezado (2026-07-11) · DEUDA_CERRADA.md
- H187 · resumen de sesión del encabezado (2026-07-11) · DEUDA_CERRADA.md
- H186 · resumen de sesión del encabezado (2026-07-06) · DEUDA_CERRADA.md
- H184 · Constancia del encabezado histórico · DEUDA_CERRADA.md
<!-- H232:indice:fin -->

## Deuda CERRADA

Bugs resueltos en commit con validación. Quedan documentados acá para
trazabilidad histórica; el diagnóstico técnico vive en PIPELINE.md.

### B006 — `apertura_idx + len(bloque)` aritmético (efecto evaporado post-§3.6.a)

**Componente:** parser.
**Estado:** bug aritmético sobrevive en código pero daño efectivo plausible
es ~0 post-fix B001. La cota superior bajó de 3.863 a 3.682 casos
potenciales. Re-evaluado 2026-05-09 como prioridad baja (cosmético).
**Referencias:** PIPELINE §4.6.a. XXI-k del forense. Sin ID histórico.

### B104 — Encabezados de página (running-heads) inyectados mid-considerando rompen regex cross-token

**Componente:** parser (datos: `considerando_text` con running-heads embebidos) / cualquier regex que cruce tokens.
**Origen / fuente del diagnóstico:** H095, diseño de `RESOLUCION_NO_RECURRIBLE`. `329_p5316` enuncia la doctrina pero NO es detectado porque el OCR insertó el encabezado de página en medio de una palabra: «no son suscepti**5317 DE JUSTICIA DE LA NACION 329**bles de recurso». Su hermano `329_p5138` (OCR limpio) sí entra.
**Causa raíz:** el texto digitalizado conserva los running-heads de página («NNNN DE JUSTICIA DE LA NACION TTT», «TTT NNNN FALLOS DE LA CORTE SUPREMA») embebidos en el flujo del considerando, a veces partiendo una palabra. `_unhyphenate` une quiebres con guión pero no remueve estos encabezados. Cualquier regex que dependa de adyacencia de tokens (no solo RNR) puede fallar en silencio sobre los casos afectados.
**Diagnóstico / evidencia:** caso testigo `329_p5316` (FN de RNR confirmado contra el `.md`). Los running-heads son visibles a lo largo de muchos `considerando_text`. Universo total sin cuantificar.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** strip de running-heads en la normalización del considerando (regex `\d+\s+DE JUSTICIA DE LA NACION\s+\d+` y `\d+\s+\d+\s+FALLOS DE LA CORTE SUPREMA`, ambas orientaciones), con A/B sobre TODAS las columnas para medir efectos cascada (afecta a todas las detecciones, no solo RNR) antes de aplicar. Mejora general de calidad de datos, no RNR-específica.
**Estado del fix:** no diseñado. NO se forzó en H095: meterlo a la regex de RNR sería frágil; el fix correcto es de normalización, transversal, con su propia validación.
**Referencias cruzadas:** H095. RESOLUCION_NO_RECURRIBLE. M15. Sin ID histórico.

### B105 — `por_ello` capturado del considerando / feria / oficio en vez del dispositivo

**Componente:** parser (`resolver_dispositivo` / cascada de tiers).
**Origen / fuente del diagnóstico:** H098 (codificación ciega del Marco A, M19).
**Causa raíz:** en ciertos fallos el campo `por_ello` no contiene el dispositivo sino un párrafo de considerando, una habilitación de feria, una orden procesal de oficio o una remisión a precedentes sin verbo resolutivo. La cascada no aísla el dispositivo real y emite texto no-dispositivo.
**Diagnóstico / evidencia:** 9 casos testigo, todos `cod_outcome=AMBIGUO` en la codificación porque el `por_ello` extraído no tiene verbo dispositivo: 332_p2625 (Lalo/YPF, remisión a precedentes), 334_p1081 (D.J.B., considerando de nulidades), 334_p941 (Cía. Gral. de Gas, considerando), 343_p412 y 343_p580 (habilitación de feria), 344_p2393 (Gatica, considerando), 345_p583 (GCBA c/ EN, considerando de cosa juzgada), 347_p412 (Carrizo, orden de oficio), 348_p405 (Cepas Argentinas, considerando).
**Estado de verificación:** `confirmado_cuantificado` (sobre el Marco A). Evidencia del titular H100: `outcome=otro` precision 14,8% (23/27 falso-residual: el humano les asignó categoría definida); el frente A es un componente de esa fuga. Caso testigo nuevo desde el suplemento H100: **343_p595** (La Meridional c/ Delta) — `por_ello` capturó solo el punto 1 (habilitación de feria); el dispositivo real (punto 2: «declarar parcialmente procedente el recurso extraordinario y dejar sin efecto») quedó afuera → parser `outcome=otro`, semántica `procedente`.
**Validador propuesto:** traer el dispositivo real con `extraer_caso.py`, comparar contra el `por_ello` del CSV, medir incidencia sobre el corpus. Posible heurística: si el `por_ello` no contiene verbo resolutivo conocido (o solo «habilitar días y horas»), reintentar la cascada al siguiente bloque resolutivo o marcar `sin_dispositivo`.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H098, H100. M19. B083/B084/B085/B086 (cascada de dispositivo). B108 (parte de la fuga a `otro`). Sin ID histórico.

### B106 — `case_name_cuerpo` vacío teniendo «Vistos los autos: "…"» presente en el cuerpo

**Componente:** parser (extractor de carátula del cuerpo).
**Origen / fuente del diagnóstico:** H098 (codificación ciega del Marco A, M19).
**Causa raíz:** el extractor deja `case_name_cuerpo` vacío en fallos que SÍ traen el caption «Vistos los autos: "…"» en el cuerpo. No es residuo (B089) ni token genérico (B043/B093): es una falla de extracción de un caption presente.
**Diagnóstico / evidencia:** casos testigo (H098, ambos `cod_caratula_ok=0`): 332_p2797 (caption «Autolatina Argentina S.A. TF 13892-I c/ Dirección General Impositiva») — vigente; 346_p1241 (caption «C., J.M. c/ Swiss Medical s/ ley de discapacidad») — reclasificado H219: pertenece al pool del gate L4193 (`apertura_rel is None`: V1 ni corre) → B174, no a este bug.
**Estado de verificación:** `confirmado_cuantificado` (H214, re-medido H219) — `case_name_cuerpo` vacío en **895 de 5894 filas** en la v45.0 (H230; 922 en H219 y 928 antes; el fix del frente C, parser v42.1, cerró la sub-clase Z_rama_vacio: 6 recuperados — 329_p4944, 330_p3248 Mazzeo, 331_p530, 332_p2159, 334_p214, 340_p1236 Gimbutas). Ramas vigentes por la columna `case_name_cuerpo_fuente` (H218/H219): v1 **3838** · fallback **1161** · vacío **895**.
**Cota ACOTADA (H215) — las 928 no son un bloque homogéneo y B106 no puede reclamarlas todas:** `word_count = 0` en **191** (no hay texto que parsear) · `apertura_tipo` vacío en **236** (`apertura_rel is None`: ni V1 ni el fallback llegaron a correr — no fallaron, no se ejecutaron; sub-clase con ticket propio: B174, pool 6 donde V1 dispararía) · `tipo_entrada` de sumario en **191** (34 `sumario_editorial` + 157 `sumario_con_link`, que no son fallos y correctamente no traen autos completos) · `case_name_indice` vacío en **0** (la carátula está en las 928). La cardinalidad real de B106 —vacío CON «Vistos los autos» presente y apertura localizada— es sustancialmente menor y hay que calcularla con la intersección exacta, no restando a ojo (los conjuntos de arriba se solapan).
**Validador propuesto:** grep de «Vistos los autos» en el bloque de los casos con `case_name_cuerpo` vacío, separando los `apertura_rel is None`. Revisar por qué el caption presente no se captura (¿formato del tomo, ruido OCR en el delimitador?).
**Estado del fix:** no diseñado para el residuo (sub-clase Z_rama_vacio CERRADA por el fix del frente C, parser v42.1).
**Referencias cruzadas:** H098. M19. B014/B093/B094 (carátula), B089/B096 (residuo), B174 (gate L4193). H219. Sin ID histórico.

### B110 — `es_queja` sub-detectado (falsos negativos) — PARCIAL H107 (sub-causa PLURAL cerrada; capa-fuente abierta)

**Componente:** parser (detección de recurso de hecho / queja, `classify_queja` + `RE_ES_QUEJA` + `QUEJA_RESULTADO_PATTERNS`, ~líneas 686-746).
**Origen / fuente del diagnóstico:** H100 (titular M19); causa raíz re-diagnosticada en H107.
**Causa raíz (re-diagnosticada H107 — NO es única, son tres mecanismos):** `classify_queja` clasifica mirando SOLO `por_ello_text` (el dispositivo). Los 20 FN del Marco A fallan por causas distintas: (1) **carátula/encabezado** — la queja se nombra en el `case_name` («recurso de hecho deducido por…», «s/ recurso de queja»), que `classify_queja` no mira: 12/20; (2) **considerando** — la queja se nombra en el considerando, no en el `por_ello`: 9/20 (solapan con (1)); (3) **plural** — `\bqueja\b` no matchea «quejas»: 330_p2445, 338_p40, 348_p1378. La sub-causa «soft-hyphen» (`que­ ja`) que se sospechó en H107 NO existe: `_unhyphenate` ya une el corte. Dos FN sin señal visible en el CSV (truncado): 329_p1487, 348_p1717.
**Diagnóstico / evidencia:** 20 FN (cod=1, parser=0) en el Marco A: 329_p1487, 329_p4094, 329_p4717, 329_p5789, 330_p1907, 330_p238, 330_p2445, 330_p4632, 330_p5010, 330_p5197, 332_p2625, 337_p329, 337_p373, 338_p40, 343_p412, 344_p2393, 345_p583, 348_p1378, 348_p1717, 348_p92. Sobre el corpus entero, el plural solo sangraba 63 quejas multi-recurrente (no 3): las que el dispositivo resuelve en plural («se hace lugar a las quejas», «se desestiman las quejas»).
**Estado de verificación:** `confirmado_cuantificado` (Marco A + corpus entero, A/B sobre el `classify_queja` real + check_regresion).
**Fix aplicado (H107 — sub-causa PLURAL):** pluralización estricta (solo número, sin cobertura nueva): `RE_ES_QUEJA` `\bqueja\b`→`\bquejas?\b`, `\brecurso de hecho\b`→`\brecursos?\s+de\s+hecho\b`, `\bpresentaci[oó]n directa\b`→`\bpresentaci[oó]n(?:es)?\s+directas?\b`; `_SYN_Q` idem; en `QUEJA_RESULTADO_PATTERNS` `la\s+`→`la[s]?\s+`, `hace\s+`→`hace[n]?\s+`, `agr[ée]guese\s+`→`agr[ée]guese[n]?\s+`, `esta?\s+`→`esta?s?\s+`. Parser v18.21→18.22. `es_queja` 1993→2056 (+63, puramente aditivo: 0 flips 1→0), ~59 celdas de `queja_resultado` pobladas (57 de los flips —hace_lugar 31/desestima 9/procedente 8/admisible 7/suspendida 1/abstracta 1, 3 sin label— + 2 toques en casos ya-queja consistentes con `outcome`: 332_p2441 desestima→hace_lugar mixto multi-parte, 343_p637 ''→hace_lugar). check_regresion [FAIL] solo casos (es_queja+queja_resultado); votos [CLEAN] byte-idéntico a H106 (el patch no toca `outcome`); zonas/editorial [CLEAN]; re-golden consciente (casos 904bfdedeadc, votos 5f5bc5171fe2). M15 al revés: PoC sobre `por_ello` truncado a 300 = 60, parser real sobre `.md` = 63 (3 escondidos por el truncado, p. ej. 330_p3055).
**FP residual conocido (aceptado, sin guard):** 329_p1703 — «las quejas de las partes resultan inhábiles» en un juicio de expropiación (`outcome=otro`, `queja_resultado` vacío): «quejas» = agravios (sustantivo común), no recurso de hecho. 1/63 → precisión del flip 98,4% (> 96,9% global). Sin guard por decisión REE: «inhábil» es ancla ruidosa (de 40 apariciones en `por_ello`, ~38 son «días inhábiles»/feria —tanda del tomo 343—, 1 sola es queja-agravio) y «queja…inhábil» es hapax=1 en el corpus → un guard sería overfitting a un caso. Aprendizaje de diseño: el discriminador recurso-vs-agravio NO es léxico sino estructural (la queja-recurso es OBJETO de un verbo de admisibilidad; la queja-agravio es SUJETO de un verbo de mérito) → se resuelve en la capa-fuente con contexto completo, no con un parche.
**Capa-fuente (PENDIENTE, prepara M20):** ampliar la fuente de `es_queja` más allá del `por_ello` a (a) carátula/encabezado con fórmula ritual («recurso de hecho deducid», «s/ recurso de queja», «s/ queja por…») y (b) considerando con ANCLA fuerte («dio origen a la presente queja», «la queja en examen»), NO mera aparición de la palabra. Universo de flip dimensionado (H107): ~219 casos por fórmula ritual de carátula, ~316 por considerando truncado → cambio MASIVO (tipo B112), NO atómico: rompe golden grande, re-titular, validar precisión sobre muestra de los flips (riesgo: residuo_caso_anterior y menciones de queja como antecedente). Frente propio, diseño por capas ordenadas por limpieza de señal (igual que materia). Consolida la «vía de acceso» antes del refactor M20 (que la lleva a nivel parte×recurso).
**Estado del fix:** PARCIAL (plural aplicado H107; capa-fuente no diseñada en detalle).
**Referencias cruzadas:** H100, H107. M19. M20 (vía de acceso a nivel parte). B105 (frente A, solapa con varios FN de carátula). B104 (OCR mid-palabra, descartado como sub-causa acá). Sin ID histórico.

### B111 — `tipo_cuestion_federal` sobre-usa `mixto` y pierde `arbitrariedad`

**Componente:** parser (clasificador `tipo_cuestion_federal`).
**Origen / fuente del diagnóstico:** H100 (titular M19).
**Causa raíz:** el clasificador sobre-asigna `mixto` (precision 38%) donde el agravio es simple (casi siempre arbitrariedad) y pierde `arbitrariedad` cuando no aparece la palabra (recall 65%). Además emite `tipo_cf` fuera de REX/queja (debería ser null en originaria/ordinario; ej. 329_p4150, `cuestion_federal` sobre una acción declarativa originaria, del suplemento).
**Diagnóstico / evidencia:** precision `mixto` 38,1%, recall `arbitrariedad` 65,5% (Marco A); 13 casos parser=`mixto` / cod=simple. **Cuantificado H120** (gold humano completo n=300, 3-way arbitrariedad/cuestion_federal/ninguna): accuracy 0,676 (n=136); **recall `arbitrariedad` 50%** — el parser etiqueta **15 arbitrariedades reales como `mixto`** y 9 como `cuestion_federal`. Confirma el sobre-disparo de `mixto` a costa de `arbitrariedad`.
**Estado de verificación:** `confirmado_cuantificado` (Marco A; ratificado y cuantificado H120).
**Validador propuesto:** los scans de keyword ya se descartaron en M19 (falsos +/−); lectura sustantiva. Gate de `tipo_cf` a REX/queja.
**Estado del fix:** no diseñado en código; **dirección estructural definida H134** (descomposición pretoriana, ver abajo). El campo NO se cierra con regex — pide ML/weak-supervision.

**Diagnóstico estructural ampliado (H134):**
- **Root cause del sobre-disparo de `mixto`** (cuantificado en disco): `classify_cuestion_federal` aplica una regla de co-ocurrencia `has_arb AND has_cf → mixto`; en el fallback sobre el considerando, `has_arb` dispara con `\barbitrariedad\b` pelado y `has_cf` con `ley 48` pelado, **ambos casi ubicuos en REX** → `mixto` = "menciona las dos palabras". Conteos: `mixto` 677 (parser) vs **1** (gold humano n=300, que usó "mixto" una sola vez) vs 230 con voz literal "Sentencias arbitrarias" de la Secretaría. De los 677, solo ~27% tienen marcador fuerte de ambos lados.
- **La señal de arbitrariedad está DISTRIBUIDA en tres zonas** (hallazgo central): (1) **sumario editorial** = voz de la Secretaría de Jurisprudencia, taxonomía verbatim, precisa pero **~24% recall** (sub-cuenta); (2) **considerando** = palabra suelta "arbitrar", sobre-dispara; (3) **dictamen** = donde vive la causal cuando la Corte remite ("comparte y hace suyos los términos del dictamen"). Verificado: de 38 misses gold-arbitrariedad, 29 NO tienen "arbitrar" en el considerando; de 28 misses-sin-`arbitrar`, **21 con `cod_dictamen=remite`** y 23 con considerando <400 chars. Ninguna zona es completa → es el caso empírico de weak supervision.
- **Taxonomía de causales** (voz de la Secretaría, verbatim, leaf tras "RECURSO EXTRAORDINARIO: Requisitos propios. Cuestiones no federales. Sentencias arbitrarias. Procedencia del recurso. _<LEAF causal>_"): Defectos en la consideración de extremos conducentes (55), Falta de fundamentación suficiente (48), Excesos u omisiones en el pronunciamiento (39), Defectos en la fundamentación normativa (38), Exceso ritual manifiesto (22), Apartamiento de constancias de la causa (18), Contradicción (12), Valoración de circunstancias de hecho y prueba (7). **Gravedad institucional = flag ORTOGONAL, no es causal.**
- **Seed de dos zonas** (`harvestear_sumarios.py` v0.1 → `sumarios_arbitrariedad.csv`, 1560 filas voz + dictamen): clasificador de 8-9 causales que sirven en ambas zonas. Cobertura de causal: voz sola 462 → voz+dictamen ~931 (+469 que recupera el dictamen). **Recall vs gold-arbitrariedad-en-CSV (n=45): 18/45 (voz) → 38/45 (84%, voz+dictamen).** Quedan ~7 sin señal (343_p1233, 339_p1530, 346_p646, 342_p1358, 339_p824, 349_p280, 347_p1215). **Precisión muestreada ~80%** (10 recuperados leídos: 8 con causal predicada de la sentencia, 2 discurso reportado de parte). **El gate de discurso reportado descarta solo 10 casos / 0 cambio de recall → el FP NO es discurso reportado sino marcador ancho ("carece de fundamentación", "contradicción") en contexto legítimo = TECHO de la regex.**
- **Codebook de CF anclado en art. 14 Ley 48** (descomposición pretoriana = el fix de fondo): **inc. 1 + inc. 3 = CF simple** (validez/inteligencia de norma o cláusula federal, desestimada), **inc. 2 = CF compleja** (ley/autoridad provincial vs CN, prelación art. 31); **arbitrariedad = doctrina pretoriana ORTOGONAL** (flag aparte, NO un tipo de CF); **mixto genuino** = voz de CF Y voz de arbitrariedad coexistiendo. "ley 48" = 21% del corpus (23% de arbitrariedad pura) → NO discrimina; art. 15 / "relación directa" = boilerplate de admisibilidad, no ancla de tipo. art.14-inciso = alta precisión / baja cobertura.
- **Retractación honesta:** el "85% over-fire" que se afirmó al principio de H134 se corrigió — solo 230/1560 tienen voz literal "Sentencias arbitrarias", pero la voz SUB-CUENTA: 11/45 gold-arb con voz literal, y **14 gold-arb ni siquiera fueron taggeados por el parser (FN)**.
**Fix de fondo propuesto (no aplicado):** descomponer `tipo_cuestion_federal` en (eje CF art.14: simple/compleja/ninguna) + (flag arbitrariedad ortogonal, alimentado por las 3 zonas) + (flag gravedad institucional). Costo: re-golden (recodificar el gold de CF con el codebook art.14 como paso cero). `causal_arbitrariedad` como módulo deriver (patrón disposición/vía) o vía weak supervision (Snorkel: voz = LF alta precisión, dictamen = LF alto recall, considerando = LF ruidosa; conserva trazabilidad determinística para la defendibilidad de la tesis).
**Referencias cruzadas:** H100. M19. H119/H120 (gold). **H134** (diagnóstico estructural + seed dos-zonas + codebook art.14 + B128). Sin ID histórico.

---

### B120 — Merit-recall: precedencia/scope de la cascada pierde fondo en dispositivos mixtos

**Componente:** parser (`classify_outcome`, orden de `OUTCOME_PATTERNS_DISPOSITIVO`).
**Origen / fuente del diagnóstico:** H121 (los 3 FN "de detector" del gate M20, tras separar los 6 de zona).
**Causa raíz:** `confirmado_caso_testigo`. La cascada matchea por ORDEN de patrón, no por posición en el texto. En dispositivos mixtos un verbo de rechazo/secundario le gana al de fondo: (a) `desestima` está en posición 2 y `rechazar`(inf) en 14, mientras `deja_sin_efecto` está en 26 y `hacer lugar`(inf) en 20; (b) sub-issue de scope: el patrón `desestima` («se desestima…») dispara sobre «se desestima la **demanda**» — que es MÉRITO (rechazo del reclamo de fondo), no gate de la vía. Ya anotado en el comentario B109 de `classify_outcome` como diferido al "refactor etapa/disposición+parte (M20)".
**Diagnóstico / evidencia:** 3 testigos (n300): `330_p4592` → `rechaza` (rechazar-inf le gana a hacer-lugar + dejar sin efecto la sentencia); `338_p40` → `desestima` (se desestima la demanda tapa deja sin efecto la sentencia apelada); `344_p3394` → `desestima` (se desestima la queja tapa procedente + confirma la sentencia — el mixto queja+REX). **Banco cuantificado corpus-wide (H122):** la corrida de `derivar_recursos` sobre 5890 dejó **166 casos no-merit con verbo de disposición** (gate=no pero el `por_ello` dispone) — candidatos directos a gate-FN. B120 se diseña mirando esos 166, no adivinando.
**Estado de verificación:** `confirmado_caso_testigo` (3/3, n300) + banco corpus-wide 166 (H122).
**Validador propuesto:** guard de precedencia-mérito pre-cascada (verbo de mérito gobernando «la sentencia apelada/recurrida/impugnada» o «procedente el recurso extraordinario»), PUESTO DESPUÉS de los detectores de disposición B119. FP-safety n300: 119 gold=sí (recupera los 3 FN), 7 gold=no — pero los 7 son 4 ya-capturados por B119 + 3 ya-FP → **0 FP nuevos en n300**. Proyectaría gate 0,953→0,963 (FN 9→6).
**Estado del fix:** **diseñado, NO aplicado.** Riesgo: el guard es ANCHO (matchea 126/300), y el gold solo cubre 300/5890 → superficie de regresión corpus-wide no validable con el gold actual. A diferencia de B119 (anclas angostas), un cambio de precedencia ancho puede meter FP en los otros 5590. Plan: aplicar como arco propio con revisión del diff de `check_regresion` corpus-wide antes de re-goldear.
**Referencias cruzadas:** H121. B119 (los detectores de disposición deben correr ANTES). Comentario B109 en `classify_outcome` (diferimiento original a M20). Sin ID histórico.

### Capa-fuente `es_queja` — tail débil y capa considerando DIFERIDOS (H108)

**Componente:** parser (`classify_queja`).
**Hecho (H108):** capa-fuente por carátula implementada (parser v18.23). `classify_queja(por_ello_text, caratula_text="")` detecta la vía en la carátula (`RE_CARAT_QUEJA` = `recursos?\s+de\s+hecho\s+(?:deducidos?|interpuestos?)\s+por` + `RE_CARAT_CITA` como guard de cita), además del `por_ello`. Solo ancla fuerte. es_queja 2056→2281 (+225, 0 flips 1→0); queja_resultado sin_clasificar 38→263. Precisión de flip 222/225 = 98,7% (7 fallos leídos: 4 TP de tercero + 3 FP downstream de B115).
**Diferido:** (1) tail de ancla débil (~11 casos carátula-ritual sin la fórmula fuerte); (2) capa considerando (quejas nombradas solo en el considerando — sigue abierta desde B110).
**Estado del fix:** parcial (ancla fuerte hecha; tail + considerando diferidos).
**Referencias cruzadas:** H108. B110 (capa-fuente abierta). B115 (los 3 FP). Sin ID histórico.

### Frente B — `materia` (y su proyección a `secretaría` de origen)

**Componente:** variable NUEVA de salida (taxonomía + extracción multicapa). Frente de feature, NO un bug. Históricamente postergado (H082; CSV de referencia del Anuario con secretaría/materia en H083).
**Norte / modelo:** SCDB (Supreme Court Database). Su variable `issue` (260 valores) anidada en `issueArea` (14 áreas grandes) es el molde directo: taxonomía de DOS niveles, materia gruesa + submateria, con reglas de scope por valor documentadas. Las party variables del SCDB (petitioner/respondent) validan usar las partes como señal secundaria. Su separación case-centered / justice-centered ya está replicada acá (casos/votos). OJO: el SCDB CODIFICA A MANO con reglas — da el molde del PRODUCTO (qué variables, qué valores, qué reglas) y el estándar de reliability, NO el método de extracción automática del OCR. Refs: `scdb.la.psu.edu/online-codebook`, `/online-codebook/issue/`, codebook PDF.
**Diseño accionable (por capas, ordenado por limpieza de señal):**
- **Capa 1 (alta precisión, barata) — IMPLEMENTADA H112:** `tribunal_origen` → fuero → materia, lookup de reglas ordenadas sobre la columna limpia (post-B114). Vive en `scripts/pipeline/derivar_materia.py` v1.0 (módulo de derivación standalone, NO en el parser — mismo criterio REE que `generar_manifiesto.py`: lookup determinístico sobre output ya escrito, re-corrible por capa sin reparsear). Escribe el sidecar **`output/parser/csjn_casos_materia.csv`** keyed por `caso_id_canonico` (cols: materia / materia_capa / materia_fuente; LF; join 1:1 con casos, 5890 filas, 0 huérfanos). **Cobertura (sobre 5697 fallos): capa1 2474 (43,4%)** — civil_comercial 746, contencioso_administrativo 618, penal 414, laboral 374, previsional 292, electoral 30. Reglas para fuero nacional/federal especializado (del Trabajo→laboral; Seguridad Social→previsional; Contencioso Administrativo→CA; Casación Penal/Criminal y Correccional/Penal Económico→penal; en lo Civil/Comercial/Civil y Comercial Federal→civil-comercial; Electoral→electoral). Decisión de diseño: `status==originaria` **corta a capa 3 ANTES** de las reglas (capa 3 es dueña de la originaria; en art. 117 el `tribunal_origen` suele ser citado, no apelado) — 0 originaria reclamados por capa 1. Verificado reproducible en máquina del usuario (idéntico al de referencia).
- **Capa 2 (provinciales + SIN_TRIBUNAL) — PENDIENTE, bloqueada por `csjn_casos_textos`:** `pendiente_capa2` = **2732 (48,0%)** de los fallos (provincial/federal-regional + `SIN_TRIBUNAL` sin_marcador). El tribunal NO desambigua → señal secundaria = normas citadas en el considerando (24.241→previsional, LCT/20.744→laboral, 11.683→tributario, Cód. Penal→penal) u objeto/partes. **Bloqueada:** el considerando está truncado a 2000 en el CSV → leer normas exige `csjn_casos_textos` primero (orden H111-01). **Hallazgo H112 (advertencia SCDB confirmada):** `tributario` = 0 en capa 1 — los tributarios suben por la Cámara Cont. Adm. Federal y caen en `contencioso_administrativo`; `tributario` NO es derivable de tribunal, es materia de capa 2 por norma (11.683 / aduanero), y capa 2 podrá RECLASIFICAR un subconjunto de `contencioso_administrativo`→`tributario`. **Estrategia H112 (capa 1 como set de entrenamiento):** los 2474 de capa 1 tienen materia GROUND TRUTH (determinística del fuero nacional especializado, sede CABA). Minar sobre sus considerandos COMPLETOS (vía `csjn_casos_textos`) los patrones distintivos por materia —normas, partes, keywords de carátula— da un léxico norma/partes→materia DATA-DRIVEN y validado sobre etiquetas reales, que clasifica los provinciales/SIN_TRIBUNAL; combinar con el vocab controlado a mano (las normas obvias). Caveat de transferencia: el lenguaje del fuero nacional puede diferir del provincial (estilos de redacción) → validar que los patrones transfieren.
- **Capa 3 (originaria) — PENDIENTE:** `pendiente_capa3` = **477 (8,4%) = originaria exacto** (capa 1 corta antes, ver arriba). Materia propia (competencia entre Estados, CA federal); regla aparte. `outcome=competencia` (863) ya captura parte del eje.
- **Casos terminales H112:** `sui_generis` = 8 (Jurado de Enjuiciamiento + Consejo de la Magistratura, nación y provincias) → categoría TERMINAL agrupada, SIN label de materia por ahora (decisión del usuario: agrupar no daña; **pendiente de lectura** caso por caso —si hubo cuestión federal / cómo se decidió— antes de darles taxonomía). `residual` = 6: tribunales arbitrales (Bolsa de Comercio, Obras Públicas), 1 typo OCR (`Superior Tribual`), 1 anáfora (`Sala D de la referida Cámara`) — NO es hueco de clasificación. `no_aplica` = 193 (sumarios).
**Observación H112 (validez del corpus, material de tesis):** el 43,4% de capa 1 es el fuero nacional/federal especializado con sede en CABA (CNAT, Civil, Comercial, CNACAF, Casación Penal, Fed. Seg. Social, Nac. Electoral). Su distribución de materia NO replica el ingreso/egreso del Anuario (donde previsional/laboral/penal dominan por volumen de causas repetitivas + 280 masivo): en el corpus publicado civil_comercial (746) y penal (414) superan a laboral (374), con previsional (292) abajo pese a ser de los de mayor ingreso. NO es anomalía: la publicación de tomos es un set CURADO por relevancia (elimina repetidos, remisiones, 280 en masa) → la distribución refleja la DOCTRINA de la Corte (+ la provincial que llega), no el docket. Refuerza el encuadre del corpus como equivalente del SCDB (decisiones con doctrina, no cert denials). El contraste docket-vs-publicado es contrastable contra el CSV del Anuario H083 (ingreso por materia) y es en sí un hallazgo.
**Validación:** taxonomía controlada PRIMERO (vocabulario de materias del derecho argentino, antes de extraer); luego `cod_materia` sobre los n=300 ya codificados (M19) y precision/recall por valor, igual que el titular.
**Proyección a secretaría (terreno del usuario, conocimiento de insider):** materia → secretaría de origen en la CSJN. Dos alertas que el corpus impone: (1) la estructura de secretarías CAMBIÓ en el período (tomos 329–349 ≈ 2006–2025) → la inferencia debe ser TEMPORAL (qué secretaría tenía esa materia en ese año); (2) los provinciales multi-materia son punto ciego también para la secretaría, no solo para la materia.
**Estado:** Capa 1 IMPLEMENTADA (H112). Capas 2 y 3 + validación PENDIENTES. **Integración de capa 1:** (1) `generar_manifiesto.py` v1.1→**1.2** — `csjn_casos_materia.csv` sumado como 6º output + `derivar_materia.py` en la cadena; `--verify` [CLEAN] **55** (HECHO H112). (2) CODEBOOK — documentar `materia` / `materia_capa` / `materia_fuente` (con la nota de que `tributario` es capa 2). PENDIENTE. (3) `csjn_analisis_v4.py` — left-join por `caso_id_canonico` cuando se use materia. PENDIENTE.
**Referencias cruzadas:** H082, H083, H105, H111, **H112**. B114 (pre-requisito, CERRADO). `csjn_casos_textos` (bloquea capa 2). M19 (validación `cod_materia` sobre n=300, una vez estable el set). SCDB. is_originaria / tribunal_origen_status.

#### Avance H113–H115 (capa 2 desbloqueada + Tier 1 + Tier 3)

`csjn_casos_textos` ya disponible (considerando completo); capa 2 desbloqueada. Progresión de `derivar_materia.py`: v1.0 (H112, capa1) → v2.0 (capa2 vocabularios: norma/keyword/parte) → v2.1 (H113, capa objeto) → v3.0 (H114, Tier 1 router de partes→CA) → v3.1 (H114, refinamiento capa1: override CA→tributario por autoridad fiscal) → **v3.2 (H115, Tier 3 co-ocurrencia)**.

- **Tier 3 — motor de co-ocurrencia (H115):** `_meta/vocab_materia/vocab_coocurrencia.csv` (reglas como DATO: signal_a/signal_b/excluye/materia/prioridad/ambito_a/ambito_b). Función `desambiguar_co_ocurrencia(caratula, considerando, vocab)`: una señal polisémica se vuelve ancla cuando co-ocurre con otra corroborante. Se llama (a) en la rama EMPATE antes de devolver `conflicto_capa2` (desempate) y (b) en `sin_ancla` ANTES del trigger Estado→CA. 6 reglas validadas: `tributario_disfrazado` (acc. declarativa EN CARÁTULA + tributo; GT mudo→spot-check ~95%; resolvió const/trib 8→0 y CA/trib 10→9), `corralito_emergencia`→CA (decretos 1570/01·214/02·1606/01 o ley 25.561 + PEN, ambos en carátula; GT 14/14 CA), `accion_civil`+accidente→laboral (GT 93%), `indemniz`+despido excl. empleo público→laboral (GT 90%), `danos`+tránsito excl. resp. estatal→civil (GT 89%), `salud_amparo` (entidad de salud LITIGANTE en carátula + amparo, excl. obra social actora cobrando aportes; GT mudo→spot-check 20/20).
- **Lección de diseño (REE):** la señal de materia vive en la **carátula** (litigante/objeto), no en el considerando completo. Buscar señales débiles (obra social, acción declarativa, alimentos) en el considerando entero contamina vía menciones al pasar y **citas de precedentes** (el considerando cita carátulas ajenas: «X c/ provincia s/ acción declarativa de inconst.»). Por eso `ambito` es POR SEÑAL: la señal-objeto se scopea a carátula; la señal corroborante (tributo) puede ir al considerando. Esto eliminó misfires reales (bazan→penal, spreafico→tasa de justicia, abarca→tarifas, kersich→agua, escribanos→previsional).
- **Familia→civil_comercial (decisión usuario H115):** anclas de objeto en `vocab_objeto.csv` (alimentos, restitución/reintegro de hijo, filiación/adopción/guarda, capacidad/insania/curatela, divorcio/visitas, sucesión; objeto-scoped, GT 83-100%). NO materia nueva: familia es secretaría civil y comercial. `tenencia` pelado descartado (se fuga a penal=tenencia de armas).
- **Relabel originaria:** `pendiente_capa3`→`originaria` (categoría TERMINAL, no «pendiente»; tiene secretaría propia, no es universo de derivación). Cobertura se reporta sobre **universo clasificable = fallos − originaria = 5220**, no sobre fallos. n=477, relabel 1:1.
- **Norma:** frente AGOTADO. Solo 11.723 (Propiedad Intelectual) añadida (GT 6/6 civil). 19.549 (58% CA), 24.065 (33%), 25.156 (mixto) no llegan al piso; ley 1.285 (organización judicial) es ruido ubicuo en el residual.
- **Cobertura H114→H115:** 75,3%→**77,3%** (+104 netos, TODOS auditados). Final: capa1 2315 + capa1_refinado 159 + capa2 1563 = 4037 / 5220. pendiente_capa2 1169 (sin_ancla 1104 + conflicto_capa2 65). Conflictos 83→64. Aditividad ESTRICTA: 0 casos capa1/capa1_refinado cambiaron.
- **Hallazgo honesto (anti-optimismo del prompt):** la meta ~92-94% NO es alcanzable con precisión. El residual (`sin_ancla` ~1100) es mayormente IRREDUCIBLE: amparos genéricos contra PEN, objetos puramente procesales (ordinario, incidente, casación, recurso) sin segunda señal corroborante. Clasificarlos sería ADIVINAR (viola REE). El motor de co-ocurrencia rescata lo que tiene doble señal limpia (~+2pp reales), no infla cobertura.

**Pendientes materia abiertos al cierre H115:**
- **Procedencia de la cadena de materia FUERA del manifiesto:** `derivar_materia.py` NO está entre los 5 scripts sellados; `csjn_casos_materia.csv` y `_meta/vocab_materia/*.csv` NO se hashean. Riesgo: cambios de materia/vocab no quedan en `_manifest.json`. Sumar al manifest: `derivar_materia.py` a la cadena de versiones, el sidecar a outputs, y `_meta/vocab_materia/` a inputs. Estado: no diseñado.
- **Fuga `is_originaria` en const/tributario:** algunos casos dicen «competencia originaria art. 116/117» en el considerando pero `tribunal_origen_status = sin_marcador` → el parser no los marcó originaria y caen al universo clasificable. Cardinalidad chica (~2-6, no cuantificada). Componente: parser. Estado: hipótesis no verificada. Relacionado con la deuda is_originaria post-B010.
- **Lever penal-objeto DIFERIDO:** anclas de objeto→penal evaluadas y descartadas por precisión: extradición (GT 86%), delitos nominados estafa/defraudación/hurto/robo/homicidio/lesiones/abuso (GT 87%), denuncia/averiguación pelada (GT 62%). Las dos primeras quedan por debajo del piso ~90-95% que sostienen salud/tributario/familia. ~62 candidatos en residual. Reabrir solo si se baja conscientemente el piso de precisión penal. Estado: evaluado, no aplicado.
- **Conflicto nuevo `332_p908`** («alonso s/ curatela», causa de competencia): la ancla `curatela`→civil empata con un kw penal preexistente (penal por el conflicto de fuero) → pasó de penal-confiado (H114) a `conflicto_capa2:civil_comercial/penal`. Es más honesto, no menos; efecto colateral aceptado de sumar anclas civiles de objeto.

#### Avance H116 — validación held-out de capa 2 + diseño de la proyección `secretaria`

**Validación held-out (capa 1 como silver-GT de capa 2).** Señales ORTOGONALES: capa1 clasifica por `tribunal_origen`, capa2 por carátula+considerando → capa2 no ve la señal de capa1, no hay leakage. Se corrió `clasificar_capa2` sobre los 2315 casos capa1 y se comparó contra su etiqueta de tribunal (harness ad-hoc `heldout.py`, NO canónico; MIDE, no muta — parser y `derivar_materia.py` v3.2 intactos).
- Cobertura capa2 (emite materia): 1383/2315 = **59,7%** [57,7–61,7]; se abstiene en ~40% (sin_ancla 848 + conflicto 84).
- Accuracy | emite (pred==tribunal): **75,8%** [73,5–78,0]; colapsando predicciones más finas que el tribunal (lesa_humanidad→penal, consumo/cambiario→civil): **78,4%** [76,1–80,5] (granularidad explica solo +2,6pp → el disenso es REAL, no artefacto de la vara gruesa).
- Precisión por valor (cuando capa2 se compromete): previsional 93,3%, civil_comercial 90,4%, laboral 90,1%, penal 87,6%, **CA 68,8%**. Recall: laboral 63,4, previsional 67,1, CA 42,3, civil 37,7, penal 34,1, electoral 0 (capa2 no tiene vía electoral).
- Lectura: capa2 es **alta precisión / bajo recall POR DISEÑO** (la abstención es la política REE de H115 — el residual `sin_ancla` es irreducible, forzarlo = adivinar).

**Dos fugas de precisión cuantificadas (candidatas a refinar, NO aplicadas):**
- **Sobre-ruteo Estado→CA:** 282 casos no-CA de capa1 terminaron etiquetados CA por el trigger genérico. Es el sumidero de precisión de CA (68,8%). Candidato #1 de refinamiento (exigir corroboración antes del genérico). Riesgo ALTO: roza originaria + refinamiento fiscal + co-ocurrencia → exige re-validación completa. Componente: `derivar_materia.py`. Estado: no diseñado. **CONFIRMADO H117 (gold):** CA precisión 68% (27/40) ≈ 68,8% silver — sumidero real. Además recall CA 42%: 10 originaria + 11 pendiente_capa2 codificados CA con parser mudo → la **abstención** (no solo el sobre-ruteo) pierde CA. Candidato #1, ahora con vara fina para validar el refinamiento.
- **`salud_amparo` desborda:** las 19 veces que predijo `salud` sobre capa1, las 19 estaban mal (18 civil, 1 CA). Misfire chico pero 100% en held-out → apretar la regla. Estado: no diseñado. **ACTUALIZADO H117 (gold):** la alarma era artefacto del held-out (capa1 NO contiene salud → toda predicción salud sobre capa1 cuenta mal por construcción). El gold mide **salud precisión 95% (19/20)** sobre datos reales → `salud_amparo` es net-sano en su territorio (capa2 provincial). DE-PRIORIZADO (el refinamiento solo evitaría el sobre-disparo sobre el subconjunto capa1, ganancia marginal).

**Frontera AFIP/DGI (NO es bug — ambigüedad real):** las confusiones previsional↔tributario (24) y previsional↔CA (25) son el límite verdadero: AFIP/DGI recauda impuestos Y aportes. Verificado con datos: aduana/ANA 48/67→tributario (NO seguridad social, corrige un recuerdo del usuario); AFIP 98/128→tributario + 8→previsional; DGI 111/170→tributario + 16→previsional. El silver-GT grueso no las adjudica; las resuelve solo el gold humano.

**Límite estructural del held-out:** la vara capa1 NO contiene tributario/consumo/salud/ambiental/cambiario/lesa_humanidad (materias EXCLUSIVAS de capa2) → el ejercicio valida el SOLAPAMIENTO, es CIEGO a las materias finas. Por eso el gold (`cod_materia` sobre los 300, ya planeado en este frente, ver arriba) es el ÚNICO modo de medirlas.

**M19 NO codifica materia (aclaración):** los 7 campos `cod_*` de `planilla_consolidada_MARCO_A_v18_15_n300.csv` son outcome/estructurales; no hay `cod_materia`. "Validar materia contra M19" NO existe como opción. El camino real: held-out (HECHO) + GOLD nuevo reusando la SRS de los 300.

**Diseño de la proyección `secretaria` (decisión usuario, refina/precisa el párrafo "Proyección a secretaría" de arriba):** el organigrama de secretarías es una **capa de agrupamiento administrativo MUTABLE**, no una ontología de temas (Nº5 suprimida→Consejo de la Magistratura; Consumo Ac.36/2015, Ambiental 8/2015, Penal Especial Ac.18-19/2024 POSTDATAN buena parte del corpus 2006–2026). Decisión: `materia` queda **sustantiva e intacta**; `secretaria` = variable DERIVADA (materia→secretaría actual vía organigrama), foto ACTUAL, NO time-indexed (la versión temporal del párrafo de arriba se descartó por costo, opción B rechazada). previsional ≡ Seguridad Social (solo naming). Mapeo: Nº1 civil_comercial · Nº2 previsional · Nº3 penal · Nº4 CA · Nº6 laboral+**salud** · Nº7 tributario+cambiario · Ambiental · Consumo · Penal Especial=lesa_humanidad · Originarios. Sin hogar (transversales): **constitucional→`transversal`** (todas las secretarías tratan lo constitucional; es competencia de la Corte, salvo arbitrariedad); **electoral→`fuero_externo` / PENDIENTE_VERIFICAR** (28/30 vienen de la Cámara Nacional Electoral, fuero especializado externo sin secretaría interna; el usuario chequea el ruteo interno). `secretaria` es DERIVADA, no observada — el corpus tiene `tribunal_origen` (inferior), no la secretaría interna de la Corte; documentarlo así en el CODEBOOK.

**FP detectado al pasar:** `Edenor S.A. / Provincia de Buenos Aires` clasificado `electoral` por `regla:electoral` (capa1) — huele a falso positivo de la regla; revisar al armar el gold. **CONFIRMADO H117 (gold):** es FP — el caso es `remoción de electroductos` (CA) y «electroductos»/«Edenor» dispara `regla:electoral`. Anclar la regla electoral a partido/CNE/comicios, no a la raíz «electr». Estado: no diseñado.

#### Avance H117 — GOLD de `materia` (codificación ciega)

Ejecutado el GOLD planeado (opción b): `cod_materia` a ciego por Claude (misma metodología que M19) sobre 406 casos = 300 SRS de M19 (Marco A) + 106 oversample por valor (Marco B, min(20,N), seed 20260531). Bundles ciegos = carátula + considerando + por_ello, **sin `tribunal_origen`** (señal de capa1 → evita circularidad). MIDE, no toca pipeline (`derivar_materia.py` v3.2, outputs intactos). Productos en `estadisticas/validacion/`: `muestrear_materia.py` (sampler), `muestra_clave_materia_v18.15.csv`, `cod_claude.csv`, `planilla_codificacion_materia_v18.15_CODIFICADA.csv`, `METRICAS_materia_v18.15.txt`, `HALLAZGOS_validacion_materia_v18.15.md`.

- **Titular Marco A (SRS → estimador del corpus de fallos):** cobertura 74,1% [68,0–79,4]; **exactitud|emite 81,3%** [74,7–86,5]; exactitud global 60,3% [53,7–66,5].
- **Por capa (unión):** capa1 (tribunal→fuero) 82,5% [75,0–88,2]; **capa2 (cascada) 66,1%** [57,2–74,0] → confirma capa2 como frente débil (−16pp).
- **Precisión / recall por valor (unión, AMBIGUO excluido):** previsional 95/100, salud 95/63, penal 94/50, laboral 89/84, tributario 87/62, electoral 80/86, civil_comercial 71/62, contencioso_administrativo 68/42, ambiental 65/85, consumo 33/83, lesa_humanidad 33/50, cambiario 25/100, constitucional 0/0.
- **AMBIGUO 104/406 (25,6%)**, fuera del denominador (igual que titular M19), concentrado en originaria/provincia con considerando de trámite y snippet corto. Útiles 302.

**Hallazgos nuevos (frentes; NO se tocó el pipeline):**
- **`constitucional` plano inservible (0/0):** valor transversal; parser=constitucional→cod tributario(3)/CA(2), cod=constitucional→parser CA(4)/electoral(2)/lesa(1). Coherente con la decisión `constitucional→transversal` de la proyección secretaría: como materia plana no funciona para ninguno de los dos coders. Repensar (flag aparte o derivación por sub-objeto). Estado: no diseñado.
- **`consumo` sobre-dispara (precisión 33%):** capa2 consumo→civil_comercial ×6, consumo→CA ×4. Recall alto (83%) pero muchos FP → apretar gatillos norma/keyword 24.240. Estado: no diseñado.
- **`cambiario` (25%) y `lesa_humanidad` (33%) sobre-aplicados** (n chico; revisar reglas/normas gatillo). Estado: no diseñado.
- **Frontera ambiental/penal en ley 24.051** (residuos peligrosos): parser ambiental por la norma, cod penal por competencia criminal — desacuerdo legítimo, fijar criterio en CODEBOOK. Estado: decisión pendiente.
- **Capa2 = frente débil** (66% vs 82,5% capa1): foco prioritario de mejora.

**Reconciliación con held-out (H116):** CA precisión gold 68% **confirma** el silver 68,8%. La alarma `salud_amparo` 19/19 queda **REFUTADA** (artefacto capa1-only; salud real 95%). El FP Edenor→electoral queda **confirmado**.

**Pendientes materia abiertos al cierre H117:**
- **Refinamiento fuga CA (candidato #1, ahora con vara fina):** el gold confirma sumidero 68% + recall 42% (sobre-ruteo Estado→CA + abstención originaria/pendiente_capa2). Refinar exigiendo corroboración y re-validar contra el gold. Estado: no diseñado.
- **Repensar `constitucional` / `consumo` / `cambiario` / `lesa_humanidad`** (ver hallazgos). Estado: no diseñado.
- **Test-retest Claude-vs-Claude** sobre los 50 `doble_cod` (ventana fresca) → confiabilidad intra-coder; **kappa humano opcional** si el usuario codifica los 50. Estado: pendiente.
- **`muestrear_validacion.py` → v1.2:** mergear `muestrear_materia.py` como modo materia (hoy standalone en `estadisticas/validacion/`, con la constante de paths a ajustar a `output/parser/`). Estado: candidato.
- **Reducir AMBIGUO** en originaria/provincia leyendo el considerando completo vía `extraer_caso` (sube n útil). Estado: opcional.
- (Vigentes: CODEBOOK materia; csjn_analisis_v4 left-join. ~~procedencia de la cadena de materia fuera del manifiesto~~ → CERRADO C1/H118.)

## Deuda EN VALIDACIÓN

### B009 — `pagina_no_en_mapa` tomos 331-334 (Fase 2 de §3.6.e)

**Componente:** cruzador (localizador).
**Origen / fuente del diagnóstico:** XXI-d del forense. BITACORA H001, H002.
Causa raíz confirmada en H029 (Fase E).
**Causa raíz:** los 43 casos tienen `status: pagina_no_en_mapa` y campos
`archivo` y `linea_inicio` vacíos en `fallos_localizados.csv`. El localizador
los detecta en el índice editorial del tomo pero no puede anclarlos en el
cuerpo del `.md` porque el marcador numérico de página no aparece como línea
standalone. Dos sub-causas verificadas:

- **Sub-causa 1 — hoja complementaria consume la página de inicio de
  sección mensual:** la página N es una hoja complementaria editorial
  (separador de mes: "MARZO", "ABRIL", etc.). En el `.md` esa página
  se renderiza como texto de la hoja complementaria + encabezado de mes
  sin el número N como línea sola. El caso que el índice editorial ubica
  en página N arranca en página N+1 con su título limpio. Verificado con
  `331_p379` (Marzo=379, cuerpo arranca en 380) y `331_p439` (Abril=439).

- **Sub-causa 2 — inicio de volumen sin marcador previo:** el primer caso
  del volumen arranca antes del primer marcador de página. El índice
  editorial lo ubica en página 7 (`331_p7`) pero el cuerpo del `.md`
  no tiene línea `7` standalone antes del título del caso.

**Análisis de saltos en `mapa_paginas.csv` (H029):** script sobre el mapa
detectó 86 saltos de página (diferencia > 1 entre consecutivos) en todo
el corpus (tomos 329-348). El patrón es universal, no exclusivo de 331-334.
Los 43 faltantes coinciden con saltos de esos tomos. Salto negativo aislado
en `LibroVol338.2.md` (de=1591 a=338, salto=-1253): causa probable OCR
defectuoso en una página, no sistemático.

**Diagnóstico / evidencia:** 43 casos. Distribución: tomo 331: 11,
tomo 332: 11, tomo 333: 11, tomo 334: 10. Casos paradigmáticos verificados:
`331_p7` (Boston Cía. de Seguros c/ Federal Express) — título limpio en
línea 57 del `.md`, antes de sumarios, dictamen y cuerpo. `331_p379`
(Villarreal c/ Fernández) — hoja complementaria "MARZO" consume página 379,
cuerpo arranca en 380.

**Magnitud:** 43/5.862 = 0,73%. Pérdida aceptable, no requiere fix urgente.

**Hallazgo estructural (H029):** el título del caso que aparece antes de los
sumarios es una señal más robusta que "Vistos los autos" para anclar el
inicio de cada fallo. `detectar_caratula` del auditor ya implementa esta
lógica con guardias y detectó correctamente estos títulos en las pruebas.
Portar esa lógica al parser (Fase F) resolvería también estos 43 casos.
Requiere muestras representativas de tomos viejos antes de implementar
(variaciones conocidas: `V.`, mayúsculas, sin separador `c/`/`s/`/`|`).

**Estado de verificación:** `confirmado_cuantificado` (43 casos
identificados, causa raíz verificada empíricamente en H029).
**Estado del fix:** **parcialmente resuelto (Fase F, H030).** `cargar_localizados`
(parser.py) ahora infiere archivo y linea_inicio estimados para los 43 casos
`pagina_no_en_mapa` usando vecinos del mismo tomo (docstring: "v18 Fase F: los
fallos con status='pagina_no_en_mapa' ya no se descartan automáticamente"). Los 43
casos se procesan con localización estimada. El diferencial catálogo-parser
(5862 vs 5819 = 43) ya no existe: el pipeline produce 5862 casos.
Residual: la localización estimada puede no ser exacta. La causa raíz
(marcador de página ausente del .md) sigue sin resolver a nivel de Etapa 1.
**Referencias cruzadas:** PIPELINE §3.6.c. XXI-d. BITACORA H001, H002,
H029, H030. ID histórico: era **Bug A** del documento del 2/5.

---

## Deuda ACTIVA — Catálogo (Etapa 2)

### B011 — Bug catalográfico `344_p344` (caso aislado)

**Componente:** catálogo.
**Origen / fuente del diagnóstico:** XXI-j del forense.
**Causa raíz:** dos entradas distintas del catálogo (`344_p1` con
`inicio_pag=51`, `344_p344` con `inicio_pag=53`) apuntan al mismo arranque
del corpus (caso ARAUJO).
**Diagnóstico / evidencia:** caso aislado. Verificable directamente en
`catalogo.csv` con filtro `tomo=344` y `caso in ('p1', 'p344')`.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** script de 5 líneas: `df_cat[df_cat['tomo']==344
& df_cat['caso'].isin(['p1','p344'])]` y verificar `inicio_pag`. Plan.
**Estado del fix:** no diseñado. Probablemente requiere mirar
`construir_catalogo.py` para entender por qué dos entradas distintas
matchean el mismo arranque.
**Referencias cruzadas:** XXI-j. Sin §X.Y en PIPELINE. Sin ID histórico.

### B045 — Frontera catalográfica mal puesta entre casos consecutivos

**Constancia H181 — fila FANTASMA 348_p473 (nueva evidencia de la familia, adjudicada en disco):** la fila `348_p473` (nombre de catálogo «Hotesur S.A. c/ Altman…») tiene rango [18027, 18040] **enteramente contenido** en el de `348_p461` (Estado Nacional c/ La Rioja, acción de lesividad, [17575, 18046]) — sus 14 líneas son la cola de 461 (dispositivo «Hacer lugar a la demanda de nulidad… contra la Provincia de La Rioja»), con `case_name_cuerpo` vacío y atributos derivados de texto AJENO. 461 está sano (orig=1, merit=1): **no hay mérito perdido; hay doble-conteo de un slice bajo id equivocado**. Gap 18047–18076 (entre el fin de 461 y el arranque de 474) = candidato a la ubicación del Hotesur real que el localizador no ancló. Destapada al evaluar la Ruta D de B135(c) (H181), que se descartó por esto. El fix es de localización/frontera (esta familia + B012), NO de detectores; mientras tanto 473 queda documentada como fila espuria conocida.

**Componente:** catálogo (etapa 2) o cruzador (etapa 3) — causa raíz
a nivel de quién decide las fronteras entre casos consecutivos.
**Origen / fuente del diagnóstico:** H024 (verificación de M1 y del
caso huérfano `346_p1205`). Identificado como causa raíz arquitectónica
común de B022, B025, B044.
**Causa raíz:** cuando una página del PDF contiene **final del caso N
+ inicio del caso N+1** (típico cuando el cierre del N termina al
medio de página y el N+1 arranca en la misma página), el catalogador
asigna la **página entera** al caso N+1. Resultado simultáneo:

- **Caso N queda truncado:** las últimas líneas de su cuerpo +
  dispositiva + firma + pie editorial caen fuera del bloque que el
  catálogo le asigna.
- **Caso N+1 hereda arrastre del caso N:** las primeras líneas de su
  bloque son contenido residual del N (= B022 en sus variantes
  V1a/V1b/V2/V2b según qué porción del N quedó incluida).

Los dos síntomas son **las dos caras del mismo bug**. B022 venía
documentando sólo la cara visible desde el parser (arrastre al inicio
del N+1). B045 documenta la cara del catálogo (frontera mal puesta)
y unifica el cuadro causal.

**Diagnóstico / evidencia:**
- **`343_p2243` (Salvatierra y Otros, H024).** Bloque del catálogo
  `LibroVol343-3.md` líneas 30534-31027. Truncado al medio del
  considerando 4° del Salvatierra. La dispositiva, firma y pie
  editorial del Salvatierra quedan en líneas absolutas 31028+
  (asignadas al caso siguiente del catálogo). Cara del N+1: el caso
  siguiente hereda esas ~30 líneas como arrastre.
- **`346_p1205` (Álvarez, H024).** Bloque del catálogo
  `LibroVol346-2.md` líneas 16883-16988. Truncado al medio del
  considerando 4° del Álvarez. Las ~34 líneas siguientes (16989-17022)
  contienen considerando 4° final + 5° + "Por ello, se declara
  procedente" + firma colegiada Rosatti/Rosenkrantz/Maqueda/Lorenzetti
  + pie editorial. El localizador confirma que el bloque siguiente
  (`346_p1208`, Frigorífico Paladini) arranca en 16989 según
  `fallos_localizados.csv` fila 5280. Es decir, el bloque del
  Paladini hereda esas 34 líneas como arrastre del Álvarez.

**Estado de verificación:** `confirmado_caso_testigo`. Dos testigos
verificados byte por byte (cara N: truncamiento al final) +
identificación de la otra cara (N+1: arrastre, ya documentada en
B022 con sus seis testigos). Causa raíz a nivel código (etapa
catálogo o cruzador) pendiente de diagnóstico — no se inspeccionó
`construir_catalogo.py` ni el cruzador en H024.

**Validador propuesto:**
1. Detector de "truncamiento al final" del auditor: para cada caso,
   verificar si las últimas líneas del bloque contienen una firma de
   juez completa + "Por ello"; si no, marcar truncamiento posible.
   Complementario del detector de borde superior (arrastre) ya
   pedido en B022. Plan.
2. Corrida cruzada sobre corpus completo: para cada par de bloques
   consecutivos (N, N+1), verificar si la línea inicial del bloque
   N+1 está dentro del rango natural del caso N (e.g., antes de un
   nuevo `RE_APERTURA` + carátula). Plan.

**Estado del fix:** mitigado a nivel de datos (H055, Camino C Paso 1).
La zona `residuo_caso_anterior` en el zonificador reclasifica el
intersticio pre-semántico (arrastre del caso N al inicio del N+1) y
lo excluye del word_count. 5152/5668 fallos afectados, 1,055,756 wc
excluidos. La causa raíz arquitectónica (frontera catalográfica)
sigue sin fix: el bloque del caso N+1 todavía contiene el arrastre
en el texto, pero queda etiquetado y excluido del análisis
cuantitativo. Fix raíz (Camino C Paso 2, revert del −1 en
catalogador/cruzador) evaluable en H056+.

**Severidad:** alta. B045 es **causa raíz arquitectónica común** de:
- **B022** (arrastre al inicio): se elimina por construcción si se
  fixea B045.
- **B025** (14-20 falsos `unanime`, re-medido H068): fallback de `detectar_fin_real`
  captura firma del previo arrastrado cuando la firma real fue
  truncada. Se elimina por construcción si se fixea B045.
- **B044** (span voto espurio): cuando B045 + B022 V2b arrastra un
  voto unipersonal entero. Se reduce su universo si se fixea B045
  (pero queda residual en escenarios sin truncamiento).
- **B018** (subset V1 del cluster, donde la mención del primer_token
  siguiente cae en el arrastre): se reduce el subset si se fixea
  B045.

Cuatro de los cinco mecanismos identificados por H022 tienen causa
raíz común en B045. El quinto (B018/M2) es el único independiente
(puede dispararse aún sin arrastre por el defecto de
`primer_token_de_caratula` en carátulas con sustantivos institucionales
genéricos, ver B043).

**Prioridad de fix:** máxima desde el punto de vista arquitectónico.
**Interacciones con otros bugs:** B022, B025, B044, B018 (cluster
V1), B043. Ver tabla arriba.
**Referencias cruzadas:** H024 (verificación de M1 y huérfano
`346_p1205`, identificación de B045 como causa raíz arquitectónica
común). B022 (cara N+1 del mismo bug). PIPELINE §X.Y a definir (no
hay sección documentada para esta lógica). Sin ID histórico.

**Refinamiento H025 (16/5/2026).** Inspección directa de
`construir_catalogo.py` y `cruzar_catalogo_y_mapa.py` (no realizada
en H024) identifica las líneas exactas y revela que B045 produce
**dos manifestaciones distintas** del mismo defecto arquitectónico,
no una única "frontera mal puesta" simétrica.

`construir_catalogo.py` línea 410 escribe
`pagina_fin_map[(tomo, pag)] = pags_ordenadas[i + 1]` sin restar uno.
Discordancia entre docstring (línea 57 y línea 381 prometen "− 1") y
código ya documentada en PIPELINE §2.5.a.

`cruzar_catalogo_y_mapa.py` línea 245 escribe
`out['linea_fin'] = linea_fin_header - 1`. La resta es correcta
cuando los casos no comparten página. Cuando dos casos comparten una
sola página física, el header de `pagina_inicio` del actual y el
header de `pagina_fin` (= `pagina_inicio` del siguiente) son la
misma línea X del `.md`. La operación produce `linea_fin = X − 1` y
`linea_inicio = X`, es decir bloque vacío o de longitud negativa.

Grep sobre el cruzador confirma ausencia de guarda: ninguna validación
de `linea_fin vs linea_inicio` entre líneas 175-281. Status escrito
en el caso degenerado: `'ok'`.

**Manifestación A — caso desaparecido (silenciosa).** Cuando dos casos
comparten página, el caso N recibe del cruzador un bloque vacío. El
parser, en `procesar_archivo` línea 1365-1367, hace
`if not bloque: continue` sin warning. La fila no aparece en
`csjn_casos.csv` o aparece con campos vacíos. Sub-diagnosticado en
H022/H024: no produce filas con error en el CSV, produce ausencia
de fila (invisible salvo comparación catálogo vs CSV). Tratamiento
separado como **B046**.

**Manifestación B — bloque con arrastre.** Cuando el cierre del N cae
físicamente dentro de la página de inicio del N+1 sin que sea
exactamente la misma página única, el bloque del N+1 hereda el cierre
del N como arrastre. Es la manifestación ya documentada en B045 con
los seis testigos vigentes (`343_p2243`, `346_p1205`, etc.) y la
responsable de B022, B025, B044.

**Observación lateral sobre redundancia +1/−1.** La coexistencia del
`pagina_fin` sin restar (catalogador) y el `linea_fin_header − 1`
(cruzador) constituye redundancia arquitectónica: dos etapas
implementando media operación cada una sin comunicación. Cuando los
casos están en páginas distintas, las dos mitades se complementan
correctamente. Cuando comparten página, se cancelan y producen
bloque vacío. Memoria de H022 indica que el `-1` fue removido
deliberadamente del catalogador para mejorar `sin_firma` aguas
abajo, pero la remoción se hizo sin verificar si otro script ya
asumía el `-1` previo. **Hipótesis fuerte de fix:** revertir uno de
los dos `-1` restaura coherencia. Pendiente de verificación contra
el código completo del pipeline antes de implementar (sesión
dedicada).

**Causa raíz a nivel código:** identificada en H025 (catalogador 410
+ cruzador 245). El estado "Causa raíz a nivel código (etapa catálogo
o cruzador) pendiente de diagnóstico" anotado en H024 queda
**superado** por esta inspección.

**Cuantificación H068 (2026-05-24).** Medición sobre CSV vivo:

- 97.0% de fallos (5499/5667) tienen `linea_fin_real > linea_fin`:
  el parser extiende más allá del catálogo en casi todos los casos.
  Extensión mediana: 11 líneas. p95: 27. Máximo: 199.
- 0 casos con `linea_fin_real == linea_fin` (coincidencia exacta nunca).
- 168 casos con `linea_fin_real < linea_fin` (parser cortó dentro del
  bloque: 90 firma_actual, 61 sumario_siguiente, 17 editorial_siguiente).
- 110 casos en fallback `firma_actual` (pistas 1-4 fallaron):
  72 unanime (→ B025), 15 segun_su_voto, 15 disidencia, 6 mixed, 2 sin_firma.

**Arrastre 280 (H068).** 15 casos clasificados `inadmisible_280` por
arrastre B045: el `considerando_text` empieza con el per curiam 280
del caso anterior (art. 280 + "Por ello, se desestima" + firma).
Discriminador limpio: RE_280 match antes de "Por ello" en
`considerando_text` → 15/15 arrastre, 0 FP sobre 276 genuinos 280.
POC B081 (guard posicional en `classify_outcome`) testeado: 15 cambios,
0 regresiones. **No aplicado** (REE: 15 casos no justifican guard extra).
Transiciones: 6 → desestima, 1 → mal_concedido, 8 → otro (por gaps
preexistentes en OUTCOME_PATTERNS_DISPOSITIVO).

**Opciones de fix discutidas (H068):**

- **Camino A (cruzador):** aumentar `linea_fin` en cruzador (+30 líneas
  cubriría 98.4%). Los bloques pasan a incluir arrastre del caso
  siguiente (manejable por `refinar_inicio_por_titulo`). Riesgo:
  efectos cascada no previstos aguas abajo.
- **Camino B (parser fallback):** invertir orden del fallback firma_actual
  (L1710-1715): buscar adelante primero, atrás después. Encuentra firma
  real en zona de extensión antes de tropezar con arrastrada. Riesgo:
  rompe fallos cortos cuya firma está en la misma página de inicio.
- **Camino C (semántica inter-caso):** que cada caso pase su `linea_fin_real`
  al siguiente como indicio. Riesgo: cascada de errores si un caso cierra
  mal.

Decisión H068: evaluar opciones con tests en sesión dedicada. El `-1` del
cruzador podría estar compensando en otras partes del parser (memoria de
intento previo revertido).

**Fix parcial aplicado H069 — bidireccional closest-to-lfc.**
Nuevo enfoque descartó Caminos A/B/C. El fallback `firma_actual` en
`detectar_fin_real` (L1709-1731) ahora busca en ambas direcciones y elige
la firma más cercana a `lfc`. Strict less-than: empate → backward gana.
Motivación: backward-first encontraba firma arrastrada del caso anterior
(lejos de lfc) e ignoraba la firma real en la zona de extensión (cerca de
lfc). POC sobre 112 firma_actual: 35 mejoras predichas (16 unanime +
19 votos truncados), 0 regresiones. Spot-check de 3 CAMBIO_REVISAR:
342_p1426 (FP cosmético de header), 341_p878 (voto Rosenkrantz recuperado),
344_p603 (disidencia Maqueda 701 lín recuperada). Re-run validado:
33 cambios (2 empates bloqueados), 0 fuera de firma_actual, 0 nuevos
sin_firma, 0 retracciones, 33/33 wc suben. Commit en parser.py.
Efecto colateral: 9 outcomes redistribuidos (3→otro) porque
classify_outcome corre sobre bloque completo incluyendo disidencia
extendida → ver B082.
**Estado del fix:** causa raíz arquitectónica (frontera catalográfica)
sigue sin fix. Fix parcial cubre el fallback firma_actual (110→77 casos
siguen en firma_actual, los 33 ahora con firma correcta). Los Caminos
A/B/C del cruzador/catalogador siguen disponibles para fix raíz futuro.

**Propuesta arquitectónica alternativa:** ver `docs/GRAMATICA_DEL_FALLO.md`.
Documento conceptual que propone un parser por gramática del fallo
más diálogo entre bloques vecinos, con resolución de B045 sin tocar
catálogo ni cruzador. Sin compromiso de implementación; insumo para
H026+.

**Evidencia empírica en escala (H026, corrida `--random 80`):**
La auditoría con `auditar_fallo.py --random 80` el 2026-05-16
confirma que B045 manifestación B (arrastre del caso N al inicio del
N+1) es el patrón dominante del corpus, no la excepción.

- 73 de 80 casos (91,2 %) están en `EST_SOLAPADO`: el catálogo del
  próximo caso empieza antes o en la línea declarada como fin del
  caso actual. Solo 7 (8,8 %) están en `EST_GAP_CON_RESIDUO`. Cero
  casos en `EST_CONTINUO`, `EST_HEADER_NORMAL` o
  `EST_GAP_SOLO_HEADERS`. El parser sistemáticamente extiende el
  bloque del caso N más allá de la frontera catalográfica del N+1.
- 62 de 80 casos (77,5 %) tienen catch_all al inicio del bloque
  (residuo arrastrado del caso anterior). Clasificación del catch_all
  inicial por primera línea:

  | Tipo            | Casos |    % | Diagnóstico                                                       |
  | --------------- | ----: | ---: | ----------------------------------------------------------------- |
  | `mitad_oracion` |    25 | 40,3 | `detectar_fin_real` corta dentro del cuerpo del considerando (B048 modo A) |
  | `epilogo`       |    16 | 25,8 | Bloque editorial post-firma sin span propio en auditor (B047)     |
  | `por_ello`      |    10 | 16,1 | `detectar_fin_real` corta antes del cierre dispositivo (B048 modo B) |
  | `caratula`      |     8 | 12,9 | Carátula del caso actual no detectada (B049)                      |
  | `otro`          |     3 |  4,8 | Fragmentos ambiguos                                               |

  La distribución muestra que B045 manifestación B es agregado de
  varios mecanismos distintos. Al menos dos modos de falla
  independientes de `detectar_fin_real` (corte a mitad de oración,
  corte antes del Por ello) explican el 56,4 % del catch_all inicial.
  El 25,8 % restante es estructural (falta del span epílogo). El
  12,9 % es bug del detector de carátula.

- 39 de 70 casos con catch_all (55,7 %) tienen catch_all al final del
  bloque (epílogo propio del caso). Estos son los casos donde
  `detectar_fin_real` cortó dentro de o muy cerca del cierre real, y
  el epílogo editorial cayó dentro del bloque pero sin span propio.
  Análisis de patrón sobre los 48 catch_all finales identificados:

  - **Epílogo propio (23 casos, 48 %):** componentes editoriales
    post-firma con orden interno estable (bloque de recurso +
    traslado + partes + tribunal de origen + tribunales
    intervinientes). Ver gramática en
    `docs/GRAMATICA_DEL_FALLO.md`.
  - **Continuación de firma (≈17 casos, 35 %):** apellido de juez
    cortado, queda como catch_all de 1-2 líneas. Esto es B045
    manifestación A operando: el detector
    `linea_es_continuacion_firma` ya existe pero solo se usa en el
    borde inferior, no se incorpora al span `firma`.
  - **Ruido benigno (≈8 casos, 15 %):** líneas vacías o fragmentos
    editoriales menores. Catch_all que no indica bug.

**Implicaciones para el roadmap de fix:**

1. B045 manifestación B no es resoluble por arreglo único. Tiene
   componentes separables que requieren fixes distintos: epílogo
   arrastrado (B047, ~26 % del problema), modos de falla del parser
   (B048 modos A y B, ~56 %), carátula no detectada del auditor
   (B049, ~13 %).
2. La promoción del auditor a parser de Forma 1, por sí sola, no
   resuelve la mayoría del problema. `detectar_fin_real` está
   importado del parser y se ejecuta igual de mal en el auditor. La
   diferencia es que el auditor expone el fallo (vía catch_all); el
   parser lo silencia.
3. El detector de borde superior + detector de epílogo, juntos,
   resuelven el componente "epílogo arrastrado" del N+1 sin tocar
   `detectar_fin_real` del N. El borde superior se construye
   implícitamente al extender el span `epilogo` del caso N hasta la
   carátula del N+1.

---

## Deuda ACTIVA — Cruzador (Etapa 3)

### B012 — Catálogo de localización con `linea_fin` extendido sobre próximo caso

**Componente:** cruzador (o etapa de localización aguas arriba).
**Origen / fuente del diagnóstico:** F011 (BITACORA sesión 2026-05-09,
línea 640).
**Causa raíz:** no diagnosticada. Caso paradigmático: 339_p1648 con
catálogo dice fin=26634, pero contenido real termina en 26599. Líneas
26605-26634 ya pertenecen al fallo 339_p1651 (sumarios + dictamen de
"Diez, Ernesto Osvaldo"). No es problema del detector de borde inferior
del auditor; es del proceso de localización/catalogación.
**Diagnóstico / evidencia:** caso testigo `339_p1648`. Magnitud
desconocida — no se midió todavía cuántos casos tienen `linea_fin`
extendido similar.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** script ad-hoc que para cada caso compare
`linea_fin` del catálogo de localización contra la primera línea del
caso siguiente. Si `linea_fin > linea_inicio_siguiente - margen`, flag.
Cuantificar magnitud antes de diseñar fix. Plan.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** F011. Sin §X.Y en PIPELINE. Sin ID histórico.
Probable relación con la dinámica de §3.6.a residual.

---

## Deuda ACTIVA — Parser (Etapa 4)

### B137 — `clasificar_tipo_voto` marca D-por-fallback cuando los matchers A/B/C/E fallan el fraseo

**Componente:** parser (`clasificar_tipo_voto`).
**Origen / fuente del diagnóstico:** H169 (destapado por el cascade de B136; los 13 votos de fondo-originarias reclasificados `indeterminado→D` obligaron a leer la función entera).
**Causa raíz:** `clasificar_tipo_voto` tiene DOS caminos al tipo D («concurrencia sustantiva independiente»): (1) `wc_voto >= 1500 AND es_estructura_autonoma` (`RE_CONSIDERANDO_NUMERADO_1` detecta «1°)»), independiente de is_merit; (2) fallback `if is_merit_decision and wc_voto >= 2500: return D`, para «OCR roto o voto que arranca con un considerando no numerado». El regex del camino 1 falla fraseos de OCR habituales («1 )» con espacio, «1º)» con ordinal º) → votos largos que SÍ son estructura autónoma no lo disparan y caen al camino 2. El camino 2 dispara **SILENCIOSAMENTE**: cualquier voto cuyo matcher A/B/C/E falle el fraseo (p. ej. C caza «considerandos N» numerados pero no «coincide con los **resultandos** de la disidencia» — sin número, resultandos≠considerandos) cae al fallback y se clasifica D por descarte, sin señal de que el matcher correcto no corrió.
**Diagnóstico / evidencia:** `confirmado_caso_testigo`. B136 (is_merit 0→1 en 133 originarias-de-fondo) activó el camino 2 en **13 votos** (12 casos): 329_p3806 (Zaffaroni), 330_p3908 (Maqueda), 333_p1088 (Maqueda + Argibay, 2 votos), 333_p2367 (Argibay), 337_p1346 (Highton), 343_p1944 (Rosenkrantz), 343_p2039 (Rosatti), 344_p809 / 344_p936 (Rosenkrantz), 345_p801 (Rosenkrantz), 347_p2044 (Rosenkrantz, Formosa), 347_p2242 (Rosenkrantz). Todos wc 2598–7640, todos fallaron el camino 1. En estos 13 la reclasificación a D parece CORRECTA (votos largos de razonamiento independiente que el bug de `is_merit=0` tenía subcontados como `indeterminado`), pero **2 son dudosos** por traer fórmula de adhesión/remisión que un matcher C/A/E debería haber cazado ANTES: 333_p1088 Argibay («coincide con los resultandos de la disidencia de Petracchi y Maqueda») y 343_p1944 Rosenkrantz («al que cabe remitir en este aspecto»). El riesgo NO son estos 13: es toda la superficie «D-por-camino-2» del corpus (2870 apelados is_merit=1 + 133 orig), donde el fallback puede estar absorbiendo votos C/A/E con el matcher fallado — subcontando concurrencias/remisiones e inflando D + `fragmenta_ratio`. Dato sensible para H3 (proliferación de votos concurrentes / fragmentación de la ratio).
**Estado de verificación:** `confirmado_caso_testigo` (13 votos en disco); magnitud corpus-wide `confirmado_cuantificado` desde H230 (v45.0, réplica exacta del clasificador, 3.808 de 3.808 filas): D asignado por descarte en 63 filas, 56 votos y 50 fallos; además hay 89 votos sin clasificar de 1.500 palabras o más.
**Validador propuesto:** `auditar_tipo_voto_D.py` (necesita `csjn_casos_votos.csv`): re-correr `clasificar_tipo_voto` con instrumentación de rama; contar D-camino-1 vs D-camino-2 sobre los 27697 votos; spot-check del conjunto camino-2 (¿concurrencias sustantivas genuinas o C/A/E con matcher fallado?). Según resultado: ampliar matchers C/A/E («resultandos», remisión a la mayoría, «1 )»/«1º)» en el regex de estructura para vaciar el camino 2) o endurecer el fallback; re-golden propio. Frente = H170.
**Nota de precisión (pre-existente, corpus-wide, no de B136):** el tipo D siempre setea `punto_divergencia="dispositivo"` — correcto para una disidencia, flojo para una concurrencia pura (que coincide en el dispositivo y diverge en fundamentos). Afecta a TODO voto tipo D; candidato a afinar junto con B137.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** destapado por **B136** (H169). Toca el cascade que también mueve `fragmenta_ratio` / `punto_divergencia` / `tipo_voto_sep` (dato de H3/H5). Sin ID histórico.

### B139 — FN de `disposicion()`: verbo de fondo con objeto MATERIAL, y «rechaza la demanda» en sede recursiva (art. 16 in fine ley 48) — (a) documentado-sin-guard H176 · (b) CERRADO H181 (guard sentencia-sustitutiva v1.17)

**Componente:** deriver (`clasificador_disposicion.py`), dos sub-causas del mismo síntoma (fondo real clasificado `no_fondo` / `no_revision_*`).
**Origen / fuente del diagnóstico:** H170 (D1, sub-audit M2B + testigo 331_p100 de M2C).
**Causa raíz:** (a) la ventana `W{0,55}`/OBJ exige objeto FORMAL («sentencia/pronunciamiento/fallo»); cuando el POR_ELLO nombra el objeto **material** — «confirmar **el reajuste de haberes**» (332_p731 Chimondeguy), «revocar **la declaración de inconstitucionalidad** del art. 25» (340_p411 Gualtieri) — el verbo de fondo real no matchea y el caso cae al fallback. (b) La regla «rechaza la demanda → `no_revision_demanda`» asume contexto originario; en sede de queja/REX con **sentencia sustitutiva** («se rechaza la demanda, art. 16, segunda parte, ley 48» — 331_p100 Superior Gobierno de Tucumán c/ Fisco Nacional) el rechazo de la demanda ES la decisión de mérito.
**Diagnóstico / evidencia:** `confirmado_cuantificado` (**CORPUS-WIDE, H171** — `cardinalidad_gate.py` v0.2). **Sub-causa (a): 59 candidatos brutos** (verbo pelado sin ventana W/OBJ; verbos: deja_sin_efecto 30 · nulidad 13 · revoca 8 · confirma 6 · modifica 2; 43 apel / 16 orig), estratificados en 4 clases a adjudicar caso a caso: (i) **FN de objeto material REAL** — 3 testigos leídos: 332_p731 Chimondeguy («el reajuste de haberes»), 340_p411 Gualtieri («la declaración de inconstitucionalidad»), **+ 330_p1927 (H171: «rechazar la impugnación… y, en consecuencia, confirmar el acto administrativo» de la DGI — mérito clarísimo, `confirma` de DISP no matchea porque «acto administrativo» ∉ OBJ → cae a `no_fondo`)**; (ii) *aciertos del clasificador* (objeto procesal: intimación, excusación, costas, honorarios, cautelar); (iii) ***`pe` truncado por OCR/banner*** — **329_p4634 CONFIRMADO contra fuente H171** (el `pe` de producción termina «se deja sin efecto la sen-» con banner interpolado; el `.md` sigue «-tencia apelada. Notifíquese…») → **estos casos salen del universo B139 y pertenecen a la familia M21/B122 del parser**; (iv) *ruido del verbo pelado de diagnóstico* (329_p1568 «seguro colectivo de invalidez», 332_p1957 narrativa de ley). **Sub-causa (b): 13/178 `no_revision_demanda`** con señal recursiva; la vía derivada (`via_recurso=rex` de recursos.csv) captura los 13, incluidos TODOS los que citan art. 16 ley 48 (5) → **la señal estructural resuelve (b) sola, PERO restringida a NO-originarias**: FP confirmado H171 en `331_p1262` (originaria OSPLAD c/ Catamarca de fondo; la única mención de «extraordinario» en todo el bloque es la cita de Fallos 324:2153, línea 693 — `via_recurso` leyó narrativa del considerando). Testigo 331_p100 (art. 16 in fine, sentencia sustitutiva) ya adjudicado en H170. Nota H171 (originarias del bucket a): 337_p813 es ACIERTO del gate (ruta grant-demanda de `es_de_fondo`); deja dos observaciones laterales — «invalidez» ∉ `RE_FONDO_EXTRA_GRANT` (gap teórico, no muerde mientras acompañe «hacer lugar a la demanda»; anotado en B136) y `parte_ganadora=no_aplica` en originaria ganada por la actora (= re-codificación pendiente de las 133, M19/M20).
**Validador propuesto:** ~~(a) contar verbos de fondo sin OBJ formal; (b) contar art. 16 / vía~~ **EJECUTADO H171** (`cardinalidad_gate.py` v0.2). Falta: adjudicar el estrato (i) vs (ii) del bucket (a) — los 59 traen snippet para triage rápido.
**Estado del fix:** **RESUELTO-POR-PARTES H176.** (i) Superficie `es_de_fondo` (originarias): CERRADA — v1.14 (+«impugnación» en `_DEM_FONDO`; gemelos San Juan 330_p1927/330_p2478 leídos = mérito real; flip-set exacto verificado bimodal; blind byte-idéntica; ver B136). (ii) Guard B139a apeladas: **DIFERIDO con fundamento** — 10 FN reales adjudicados por lectura con 5 mecanismos (objeto material ×6: 332_p731, 340_p411, 341_p1924 Blanco, 341_p1075 Bercun, 343_p28 laudo, [348_p1352 re-adjudicado a ACIERTO por criterio nulidad-de-actuaciones]; ventana W corta: 338_p234; OCR: 331_p2628; pronominal: 337_p1042; mixto ordinario/art.16/honorarios: 332_p2797). El mismo shape mecánico cubre FN y ~12 aciertos procesales (intimación/excusación/medida/providencia/acordada/cautelar) → discriminar exige semántica del sustantivo (lista positiva fiteada = overfitting) y toca `disposicion()` LOCKEADA (held-out completo); pronominal heterogéneo POR LECTURA (1042 fondo vs 1857/4094 competencia). Los 10 quedan documentados-sin-guard (estatus B138-residuales); candidato «laudo»→OBJ: cardinalidad 1 corpus-wide, anotado para el próximo bump de DISP (junto con docstring L6). Aciertos del gate adjudicados H176 (DIV = residuo lado parser → paso 3): 330_p1950, 330_p4396, 337_p1024, 339_p852, 344_p2513, 348_p83, 333_p1857. (iii) Sub-causa (b): DIFERIDA con diseño — guard estilo B138 (disp=no_revision_demanda ∧ señal art.16 TEXTUAL ∧ ¬originaria; NO la columna via sola: FP 330_p826/331_p1262); flip-set = 9 apeladas, solo 331_p100 leída → 8 lecturas pendientes, unidad propia. Extracciones H176 en `scripts/diagnostico/H176/`.
**Cierre H181 — sub-causa (b) IMPLEMENTADA y validada en disco (clasificador v1.16→v1.17), `confirmado_cuantificado`:** población re-medida EN SCRIPT sobre el sello v24.1 (`poblacion_b139b` v0.1: 181 no_revision_demanda · art16 7/2-orig · via=REX 14/5-orig · 9 apeladas == flip-set H176 reconciliado; el conteo previo por `python -c` OMITIÓ al testigo — lección ops: regex no-ASCII van en script). **Las 8 lecturas adjudicadas caso a caso (extractos en `scripts/diagnostico/H181/`, criterio confirmado por Guillermo): 6 TP** — 331_p100 (testigo), 337_p1174 (Rodríguez c/ Google), 343_p1259 (FADEEAC, TP-con-asterisco: ÚNICO REX y desestimado + art. 16 — la Corte dispone igual sobre la demanda, criterio del usuario), 344_p277, 348_p895 (Defensor del Pueblo), 332_p2559 (sustitutiva SIN cita del art. 16) — **+ 3 aciertos del gate** (330_p3160 Bussi/inoficioso, 331_p530 Cóspito/acceso, 332_p2237 incidental). **Guard v1.17, dirección INVERSA (fuerza `si`), verbo intacto:** `disp==no_revision_demanda` ∧ (S1 = art. 16 ∧ ley 48 en el pe [5/6; NO la columna via — FP 330_p826/331_p1262] ∨ S2 = concesión-de-recurso ∧ «rechaza la demanda» en el MISMO pe [agarra 2559]); ¬originaria por construcción (la rama originaria retorna antes). `poc_b139b_guard` v0.1: A0 round-trip 0 diffs/181 · flip-set corpus-wide EXACTAMENTE 6 · 0 extras · 0 pérdidas · S1 y S2 ambas necesarias. Ciclo: casos/votos SOLO is_merit_decision (6/28 filas), tipo_voto 0 flips, recursos único downstream movido; **is_merit 2941→2947**, div 0, manifest [CLEAN] 64. **NOTA de eje (abierta, no de esta unidad):** `disposicion` de los 6 QUEDA `no_revision_demanda` (eje de dispositivo, verbo intacto — patrón B119/B143) pese a que la Corte dispone sustitutivamente sobre la demanda; `parte_ganadora` derivada de esa disposicion puede quedar conocido-equivocada para las 6 sustitutivas (el recurrente gana en sustancia) — re-mirar en M19/M20/M25 junto con la re-codificación de las 133 originarias. Sub-causa (a) sigue documentada-sin-guard (10 FN, 5 mecanismos; candidato «laudo»→OBJ para el próximo bump de DISP).
**Referencias cruzadas:** M39 (M2B/M2C), B119/B131 (patrón guard), M19 (blind 0,930), `clasificador_via` (insumo para sub-causa b). H170, H181. Sin ID histórico.

### B140 — FP del gate: revoca-FORMAL en abstracto (sin juicio de mérito) y nulidad-de-concesión fuera de la ventana del guard — (b) CERRADO H175 · (a) resuelto-sin-guard H175

**Componente:** deriver (`clasificador_disposicion.py` / `es_revision_fondo`), dos mecanismos de FP con el mismo síntoma (`es_revision_fondo=si` espurio en casos no-de-fondo).
**Origen / fuente del diagnóstico:** H170 (D1, sub-audit M4_ABSTRACTO_OTRO). Corrección de atribución intra-sesión: el gap de ventana pertenece al guard de **B131** (`RE_NULIDAD_CONCESION`, cerrado H143), no a B133 como se rotuló provisoriamente.
**Causa raíz:** (a) **revoca-formal en abstracto**: doctrina «aun devenida abstracta la cuestión, revocar la apelada» con salvedad expresa de no abrir juicio («sin perjuicio de revocar… lo resuelto no importa abrir juicio») — el verbo `revoca` es real pero NO hay decisión de mérito; ningún guard existente lo cubre. Testigo: `329_p5261` (ADC, imagen religiosa). (b) **nulidad de concesión fuera de ventana**: «declarar la **nulidad** parcial **del auto** de fs. 8145/8149 en cuanto, en el punto II, **concedió** el recurso» — nulidad de concesión pura que `RE_NULIDAD_CONCESION` (guard B131) no captura porque «nulidad» y «concedió» quedan separados por la referencia intercalada al auto. Testigo: `343_p2098` (Paccagnini).
**Diagnóstico / evidencia:** `confirmado_cuantificado` (**CORPUS-WIDE, H171** — `cardinalidad_gate.py` v0.2). **Sub-causa (a):** población `outcome=abstracto ∧ disp∈fondo` = 50, de los cuales **27 con gate=si [OK ancla D1]** y 23 ya suprimidos por el guard `RE_DISP_INOFICIOSO`. Detector textual «sin perjuicio de revocar» / «no importa abrir juicio» corpus-wide (pe+co): 32 hits, pero **solo 3 FUERTES (salvedad en el `pe` dispositivo)**: `329_p5261` ADC (FP confirmado H170), **`340_p1973` adjudicado ACIERTO H171** (el considerando 7° invoca expresamente el art. 16, segunda parte, ley 48 «y decidir sobre el fondo de la cuestión sometida» — la salvedad refiere al asunto subyacente, no a la revisión; revoca real sobre legitimación colectiva) y **`329_p5115` PENDIENTE de decisión doctrinal** (remand de arbitrariedad puro: «sin abrir juicio sobre el fondo, se deja sin efecto la sentencia» + remisión al dictamen — ¿cuenta como revisión de fondo? posición Spaeth-compatible: *vacated & remanded* = disposición de mérito → si se adopta, **B140a se reduce a UN caso (ADC)** y conviene evaluar documentarlo como FP conocido en vez de guard). Los 29 hits en `co` son boilerplate débil (fórmula de arbitrariedad-por-demora / asides limitativos) — el guard candidato, si existe, solo debe mirar el `pe`. **Sub-causa (b): 10 CERRADO, 9 invisibles a D1** (los 9 con `outcome=nulidad ∧ gate=si`: ambas capas mal juntas; solo Paccagnini 343_p2098, outcome=abstracto, asomó en D1). **Fórmula única en los 9**: «se declara la nulidad de la resolución (de fs. X,) **por la que se concedió el recurso**» — el guard no matchea porque sus alt-2/alt-3 exigen «recurso **extraordinario**» y la conectiva «por la que se concedió» no está cubierta. Testigo `329_p120` leído H171 (Olivero y Rodríguez: nulidad de concesión por auto no fundado — vía pura, 0 fondo) + verificación mecánica: `RE_NULIDAD_CONCESION.search(norm(pe))` = False sobre el `pe` de producción. IDs: 329_p120, 329_p4279, 329_p5579, 331_p1906, 331_p2583, 332_p2813, 334_p1139, 339_p299, 343_p2098, 344_p1435. Los 10 inflan `is_merit`, `es_revision_fondo` y `parte_ganadora=recurrente_gana`.
**Validador propuesto:** ~~(a) outcome=abstracto ∧ disp∈fondo + detector; (b) nulidad+conce* sin guard~~ **EJECUTADO H171**; **decisión doctrinal de 329_p5115 TOMADA H172**. Adjudicación Spaeth-compatible: `329_p5115` (Civitarreale, doble conforme penal) es FONDO / gate ACIERTO — la cuestión federal (arbitrariedad por denegación de revisión) fue adjudicada en pleno a favor del recurrente; la salvedad «sin abrir juicio sobre el fondo» reserva el fondo penal subyacente al reenvío, no niega la revisión. *Vacated & remanded* = disposición de mérito, consistente con el 41% de `deja_sin_efecto` del corpus (M20) — la posición estricta colapsaría el eje entero, no solo B140a. En contraste, `329_p5261` (ADC) es *Munsingwear-style vacatur*: revocación profiláctica por mootness (imagen retirada) SIN adjudicación de nada (cons. 6° expreso: «no importa confirmar ni afirmar… impedida de emitir opinión»). **→ B140a cardinalidad real = 1 (solo ADC/329_p5261).** 340_p1973 y 329_p5115 son aciertos.
**Fix aplicado (H175, clasificador_disposicion v1.12→v1.13) — sub-causa (b):** alternativa NUEVA en `RE_NULIDAD_CONCESION` (se suma, no reemplaza): «nulidad (parcial) de la/del resolución(es)/decisión/auto … conced… … recurso» SIN exigir «extraordinario» — cubre la conectiva «por la que se concedió» (los 9) y la intercalada de 343_p2098. FLIP DE VERBO (la regex vive en la pre-cascada de `disposicion()`): los 10 → `nulidad_concesion` (31→41), `parte_ganadora` → `no_aplica`, gate → `no`. **Ripple NO PREDICHO adjudicado:** `admisibilidad` consume `disposicion` (firma de derivar_recursos) → los 10 salen de `admite` (donde estaban MAL: una concesión anulada no es admisión): 9→`sin_marcador` (coherentes por construcción con los 31 veteranos B131: dist final 40 sin_marcador + 1 inadmite) y 1→`inadmite`+CUESTION_ABSTRACTA (Paccagnini, outcome=abstracto). Lección: el contrato de ripple de un flip de verbo debe enumerar TODOS los ejes aguas abajo que consumen `disposicion` (parte, gate, admisibilidad, causa). Validación: PoC corpus-wide flip-set EXACTO = los 10 IDs, 0 hits extra; divergencia M39 208→216 y es CORRECTO (los 9 invisibles tienen is_merit=1 del parser — su COPIA de la regex, parser L470, NO se tocó, orden M39 lockeado — quedan expuestos como residuo para el paso 3; Paccagnini converge); gold n300: 0 de los 10 en la clave, `build_m20` con v1.13 regenera clave BYTE-IDÉNTICA (0 celdas diff/300) → blind 0,930 intacto por construcción; verificación bimodal en disco [OK]. Verificador: `scripts/diagnostico/H175/poc_b140b_flips.py`. **Sub-causa (a): resuelto-sin-guard** — cardinalidad 1 (ADC/329_p5261), documentado como FP conocido conforme la adjudicación H172; un guard para 1 unicum no paga. Menor: el docstring L6 del clasificador apunta al path viejo de build_m20 (`scripts/diagnostico/H120/`; hoy `scripts/validacion/`) — corregir en el próximo bump del módulo.
**Estado del fix:** (b) APLICADO H175 (v1.13) · (a) documentado-sin-guard. Candidatos originales: (a) **RESUELTO H172 — arbitrariedad-remand = fondo (Spaeth), universo = 1 caso (ADC). Tratamiento: documentar como FP conocido / corrección puntual de 1 caso, NO guard** (un guard `abstracto+revoca-formal` sobre 1 unicum no paga y arriesga FN; el criterio «sin perjuicio de/sin abrir juicio sobre el fondo» acompañando deja_sin_efecto NO niega mérito → a CODEBOOK). Alternativa si se prefiere guard: mirar SOLO el `pe`; si no, guard `abstracto+revoca-formal` en `es_revision_fondo` mirando SOLO el `pe`; (b) **cubrir la conectiva «(resolución|auto|decisión) … por (la|el) que se concedió el recurso» SIN exigir «extraordinario»** — ensanche del guard `RE_NULIDAD_CONCESION` o segunda pasada; los 9 comparten fórmula literal → fix quirúrgico de bajo riesgo, validar 0 regresiones sobre los matches actuales del guard. Verbo lockeado intacto en ambos.
**Referencias cruzadas:** M39 (M4_ABSTRACTO_OTRO), **B131** (el guard cuya ventana falla), B129 (familia aside; la variante «inoficioso…recursos de hecho» del lado parser queda anotada en M39), B133 (mootness — colindante, no causa), CODEBOOK (criterio «sin abrir juicio sobre el fondo» ≠ negación de mérito, H172). H170, H172. Sin ID histórico.

### B142 — Sesgo de mérito/outcome en dispositivos MIXTOS: la señal accesoria le gana al verbo dominante en AMBAS capas

**Componente:** `classify_outcome` (parser: detectores pre-cascada + orden del cascade) + guards de `es_de_fondo`/`es_revision_fondo` (clasificador_disposicion) — bicapa.
**Origen / fuente del diagnóstico:** H174 — los outcome-flips del diff de B141: al destapar dispositivos completos, los mixtos quedaron clasificados por la señal equivocada.
**Causa raíz:** en dispositivos con ≥2 puntos resolutivos, la clasificación se queda con la PRIMERA señal del cascade o con un detector pre-cascada, no con la disposición dominante: (i) 341_p1148 → outcome=`rechaza` («Rechazar la excepción», punto I) cuando la verdad es `hace_lugar` («Hacer lugar a la demanda», punto II); (ii) **334_p1047 (testigo bicapa)** → el detector pre-cascada `inoficioso` (punto II, REX) le gana al `revoca` de mérito (punto I, recurso ordinario) EN LAS DOS CAPAS: parser outcome=`abstracto`/is_merit=0, y en el deriver `disposicion()`=`revoca` pero `es_revision_fondo`=`no` (guard) → las capas COINCIDEN EN EL ERROR, invisible al instrumento de divergencia M39; (iii) 330_p4526 → `caducidad` (incidente de costas) cuando la verdad es `desistimiento` (extinción por desistimiento del derecho). Contracara: 329_p3894 el mismo mecanismo MEJORÓ el valor (hace_lugar→rechaza es lo correcto del mixto excepción+demanda).
**Diagnóstico / evidencia:** `confirmado_caso_testigo` — 334_p1047 (Metrovías, verificado en sandbox con módulos reales H174: `disposicion()`=revoca / gate=no); 341_p1148 y 330_p4526 evidencia del cascade. Es la clase M3_MIXTO de M39 trasladada al eje OUTCOME/disposición. **Evidencia nueva (H175, testigos B138 leídos contra el `.md`):** `330_p3801` (Minaglia, Fallos 330:3801) — dispositivo mixto de 3 puntos (mal concedido ×2 + rechaza EN EL FONDO el agravio de fundamentación del allanamiento, «bien concedido» expreso, art. 18 CN en 4 considerandos, disidencias Petracchi y Maqueda-Zaffaroni que revocan): el registro «se rechaza el REX» del pe esconde la adjudicación de mérito; `331_p2567` (Espejo Sola) mixto menor (un agravio extemporáneo + uno tratado en sustancia). Ambos quedan gate=si (correcto) tras el rediseño B138; documentan que el rechazo-de-REX puede ser mérito y que su discriminación exige señal de considerando — territorio de esta entrada.
**Cardinalidad:** NO medida. El universo (dispositivos con puntos resolutivos de familias contradictorias) exige PoC corpus-wide; los truncamientos de B141 lo SUBREPRESENTABAN — puede haber más mixtos ya visibles desde antes.
**Validador propuesto:** barrer `por_ello` con ≥2 matches de familias de verbos distintas (grant/reject/inoficioso/incidental); medir cuántos outcome salen de la señal no-dominante; taxonomizar (excepción-vs-demanda, mérito-vs-inoficioso, principal-vs-incidente) antes de diseñar regla de dominancia.
**Estado del fix:** no diseñado. Nota de diseño: cualquier fix debe tocar `classify_outcome` Y los guards del gate A LA VEZ (lección 1047: las dos capas comparten el sesgo, y el coincidir-en-error no aparece en la divergencia — límite del instrumento M39).
**Referencias cruzadas:** B141 (lo destapa), M39 (clase M3_MIXTO, eje hermano), B119 (detectores pre-cascada, origen del lever `inoficioso`), M20. H174. Sin ID histórico.

### B014 — `find_case_name` retrocede y captura citas del dictamen previo (fallback Fix 1)

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-a del forense. Sesión VIII
(2/5/2026), 6 casos auditados manualmente.
**Causa raíz:** `find_case_name` (parser.py línea 344,
`max_back=15, max_back_fallback=60`) retrocede desde `apertura_idx`. Cuando
el dictamen previo contiene citas doctrinales con `c/`, las captura como
carátula. También captura cierre del fallo anterior cuando hay página
compartida.
**Diagnóstico / evidencia:** 33% del corpus cae al fallback de Fix 1 (B008
cubre el 67% restante con V1). Casos testigos: 329_p9, 329_p117, 329_p147,
329_p171, 329_p184, 329_p218.
**Estado de verificación:** `confirmado_cuantificado` (33% del corpus =
~1.920 casos).
**Validador propuesto:** comparar `case_name_cuerpo` vs
`case_name_cuerpo_legacy` (columna shadow del Fix 1) en los casos donde V1
no acertó. Cuantificar cuántos del 33% tienen captura espuria de
dictamen previo. Plan.
**Estado del fix:** diseñado en sesión VIII: validar contra `primer_token`
del índice antes de aceptar candidato. Pase 1 con primer_token, pase 2
fallback al comportamiento actual. Backward compatible. No aplicado.
**Referencias cruzadas:** XXI-a (segunda mitad). PIPELINE §4.4.i menciona
Fix 1 pero no el fallback residual. Sin ID histórico.

### B015 — `RE_APERTURA` variante "pegado en línea continua con cuerpo"

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-g del forense (variante 2 de 3),
chat 28/4.
**Causa raíz:** `RE_APERTURA` requiere línea exacta. Cuando el marcador
`FALLO DE LA CORTE SUPREMA` aparece pegado en línea continua con el cuerpo
(sin salto de línea propio), el anclaje `^...$` no matchea.
**Diagnóstico / evidencia:** mencionado en chat 28/4. No cuantificado.
**Estado de verificación:** `hipotesis_no_verificada`.
**Validador propuesto:** grep en `markdowns_v2/*.md` con expresión que
matchee el marcador no aislado. Plan.
**Estado del fix:** no diseñado. Aclarar primero si "pegado" significa
"sin salto antes" o "sin salto después" o "embebido en línea de cuerpo".
**Referencias cruzadas:** XXI-g variante 2. Sin §X.Y en PIPELINE (B005
cubrió solo doble espacio). Sin ID histórico.

### B016 — `RE_APERTURA` variante "partido en dos líneas"

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-g del forense (variante 3 de 3),
mencionada por el usuario en sesión XXI. Caso testigo es el "caso 18" de
B005: `343_p646`.
**Causa raíz:** carátula del fallo en mayúsculas, tema en mayúsculas,
sumario editorial, header tipográfico de página, **luego** marcador
`FALLO DE LA CORTE SUPREMA` con doble espacio (línea 24641 de
`LibroVol343-1.md`). La cascada `detectar_fin_real` cortó el bloque en
línea 24618 (tomando el header de página como pista de fin) antes de
llegar al marcador.
**Diagnóstico / evidencia:** 1 caso confirmado (`343_p646`). No
cuantificado en otros tomos.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** revisar tomos modernos buscando estructura
"carátula → tema → sumario → header pág → marcador". Plan.
**Estado del fix:** no diseñado. Posible dirección: extender la cascada
`detectar_fin_real` para mirar más adelante antes de aceptar un corte
basado en header de página.
**Referencias cruzadas:** PIPELINE §4.6.j (mencionado como "caso 18" pero
no abierto como bug propio). XXI-g variante 3. Sin ID histórico.

### B017 — Firma multilínea partida por header de página intra-bloque cae a catch_all

**Componente:** parser.
**Origen / fuente del diagnóstico:** F012 (BITACORA sesión 2026-05-09,
líneas 771, 901). Diagnóstico mecánico cerrado en la misma sesión leyendo
`parser.py` línea 283.
**Causa raíz:** los 14 patrones de `JUECES_CONOCIDOS` exigen nombre+apellido
en la misma línea (ej. `r"carmen\s+m\.?\s*argibay"`). Cuando la firma se
parte por corte editorial entre nombre y apellido, la línea aislada con el
apellido suelto no matchea ningún patrón y cae al `catch_all 31`.
**Diagnóstico / evidencia:** caso testigo `333_p2410`, línea 20848:
"M. Argibay." cae al catch_all porque la línea anterior (20847, dentro
del span de firma) termina en "Carmen". El patrón completo
"Carmen ... Argibay" no existe en una línea sola y por eso no matchea.
Contribuye a `voting_pattern=sin_firma`.
**Estado de verificación:** `confirmado_caso_testigo`. Magnitud no
cuantificada.
**Validador propuesto:** extender `auditar_fallo.py` con detector
"apellido suelto post-Considerando". La función
`linea_es_continuacion_firma` del auditor (líneas 159-211) ya usa
`APELLIDOS_FIRMA_TITULARES` con apellidos sueltos y es directamente
reutilizable. Plan.
**Estado del fix:** diseñado conceptualmente — agregar reconocimiento de
apellido suelto como continuación de firma reutilizando
`linea_es_continuacion_firma` en `detectar_firma_mayoria` del segmentador.
Precondición pendiente: confirmar caso testigo en `.md` crudo (BITACORA
línea 923).
**Referencias cruzadas:** F012. Sin §X.Y en PIPELINE (línea 2834 reconoce
la deuda). Sin ID histórico.

### B018 — Pista 1 `detectar_fin_real` con falso positivo en el bloque

**Componente:** parser.
**Origen / fuente del diagnóstico:** F013 (BITACORA sesión 2026-05-09,
línea 897). Equivalente a XXI-m. H023 refina causa raíz y agrega
testigos.
**Causa raíz (refinada en H023):** la pista 1 de `detectar_fin_real`
(parser.py líneas 1189-1202) busca el `primer_token_siguiente` dentro
del bloque con `buscar_atras(es_caratula, lfc, li + 5)`. El defecto
tiene tres componentes acoplados:
1. **`primer_token_de_caratula` (parser.py 1138-1150) no excluye
   sustantivos institucionales genéricos.** La lista de exclusión
   cubre `otro/otros/sociedad/sucesión/empresa/compañía` pero no
   `provincia/estado/nación/ciudad/buenos/aires/banco/ministerio/
   municipalidad/...`. En carátulas como `PROVINCIA DEL NEUQUÉN c/...`
   o `PROVINCIA DE BUENOS AIRES c/...`, el primer token devuelto es
   un sustantivo común que aparece masivamente en otros fallos. Ver
   B043.
2. **El test `es_caratula` no verifica estructura.** Sólo testea
   presencia de la palabra con boundaries `\b...\b` case-insensitive.
   No exige `c/` cercano, mayúsculas, ni que la línea sea corta.
   Acepta cualquier mención en prosa.
3. **El orden de operaciones impide guardias espaciales.**
   `detectar_fin_real` corre antes de detectar el span del dictamen
   o de la firma, así que no puede rechazar matches que caigan
   dentro de esos spans del propio caso. Documentado como limitación
   en el fix propuesto original (DEUDA_TECNICA pre-H023).

**Variantes empíricas (H023):**
- **V1 — match en arrastre del caso anterior:** el bloque arranca con
  contenido del caso previo (B022), donde aparecen apellidos casuales
  que matchean el primer_token siguiente. Resultado: el parser corta
  el bloque casi al inicio. Testigo: `344_p3543`, primer_token =
  `Sánchez`, match contra "Carlos Sánchez Herrera" en lista de
  profesionales del caso arrastrado (Coihue c/ Provincia de Santa
  Cruz). Bloque truncado a ~30 líneas iniciales, residuo 77.78%.
- **V2 — match en cuerpo o dictamen del caso actual con token
  genérico:** el primer_token siguiente es un sustantivo institucional
  que aparece naturalmente en el propio dictamen o cuerpo del fallo
  actual. Testigo: `339_p1393`, primer_token = `Provincia` (caso
  siguiente: `PROVINCIA DEL NEUQUÉN c/...`), múltiples menciones de
  "provincia" en el dictamen del Procurador y la dispositiva del
  FALLO. El parser corta al medio del bloque, perdiendo el FALLO de
  la Corte entero. Residuo 0% engañoso (lo procesado está bien
  clasificado, pero se asignó intervalo corto).

**Diagnóstico / evidencia:** tres testigos confirmados:
- `330_p2739` (V0 original, F013): match dentro del cuerpo del
  dictamen previo.
- `344_p3543` (V1, H023): gap +133, residuo 77.78%.
- `339_p1393` (V2, H023): gap +84, residuo 0% engañoso.
H022 sube prevalencia esperada a ~570 casos proyectados sobre corpus
completo a partir del cluster `pista_fin=caratula_siguiente` +
`borde_alertas=caratula_siguiente_en_gap` (7/80 en muestra del
spot-check).
**Estado de verificación:** `confirmado_mecanismo` (causa raíz en
código + tres testigos cubriendo dos variantes claramente
caracterizadas). Subido desde `confirmado_caso_testigo` en H023.
**Validador propuesto:** script de auditoría que, para cada caso con
`pista=caratula_siguiente`, verifique (a) si el primer_token es un
sustantivo institucional (cluster V2), (b) si el match cae en el
arrastre del previo (cluster V1), (c) si el match cae dentro de un
span de dictamen detectado (cluster V0). Permite cuantificar prevalencia
por variante.
**Estado del fix:** rediseñado en H023. Matriz de opciones evaluadas:

| Opción | Riesgo | Facilidad | Tiempo | Robustez | Escalabilidad |
|---|---|---|---|---|---|
| A — engrosar lista exclusión en `primer_token_de_caratula` | medio-alto: en `PROVINCIA DE BUENOS AIRES c/...` todos los primeros tokens son genéricos | alta | 30 min | baja | pobre |
| B — endurecer test `es_caratula` (línea corta, `c/` cercano, mayúsculas) | medio: OCR puede partir carátulas reales | media | 2-3 hs | media-alta | buena |
| C — guard espacial sobre span de dictamen | bajo en daño, alto en intrusividad arquitectónica | baja (requiere reordenar pipeline) | 1-2 días | media (sólo V0/V2 con match dentro del dictamen) | buena para su scope |
| **D — validación cruzada con `proximo_header_pagina`** (rechazar matches lejos de la frontera del mapa) | bajo | alta | 1-2 hs | alta | muy buena |
| E — validación cruzada con segundo token de carátula | bajo | media | 3-4 hs | alta | buena |
| F — multi-strategy con voto | bajo en FP, medio en FN | baja-media | 1 día | muy alta | excelente |
| G — no-op, downstream filtra | cero al pipeline, alto en pérdida (~570 casos) | trivial | 30 min | baja a medio plazo | mala |

**Recomendación direccional H023:** orden D → B → E. D ataca raíz
(usa el mapa de páginas como anclaje estructural confiable, captura
todas las variantes), bajo costo. B y E como refuerzo si queda
residual. A descartada como solución principal (techo bajo por
carátulas con todos los tokens contaminados). C en cartera para
refactor más amplio. F sobreintensiva. G sólo si conviene postergar.
No aplicado.
**Interacciones con otros bugs:** alimentado por B022 (variante V1).
Fijar B022 reduce el subset V1. Acoplado a B043 (defecto de
`primer_token_de_caratula`).
**Referencias cruzadas:** F013. XXI-m. H022 §2 (mecanismo M2). H023
sección M2. PIPELINE §4.4.k (loop principal). Sin §X.Y en PIPELINE.md
para esta lógica de pista 1. Sin ID histórico.

**Nota H025 (16/5/2026).** Lectura dirigida de `detectar_fin_real`
(parser.py 1153-1234) confirma el acoplamiento ya documentado en
causa raíz componente 3 y en variante V1. H025 aporta foco inverso:
la pista 1 no sólo se dispara espuriamente cuando hay arrastre, sino
que **también puede inducir cortes prematuros en bloques sin arrastre**
cuando el `primer_token_siguiente` es un sustantivo institucional
genérico que aparece naturalmente en cuerpo o dictamen del caso
actual (variante V2). El defecto de `primer_token_de_caratula`
(B043) tiene entonces dos efectos colaterales sobre `detectar_fin_real`,
no uno. Sin testigos nuevos en H025: la nota es por completitud del
mapa arquitectónico, no por verificación empírica adicional.

**Nota H062 (auditoría).** Dos de los tres componentes de causa raíz están
sustancialmente mitigados por fixes posteriores:
- Componente 1 (búsqueda atrás): **eliminado por B069 (H046).**
- Componente 2 (test `es_caratula` sin estructura): la búsqueda forward
  ahora usa `_es_texto_corriente()` (B070, H048) + normalización tildes
  (B071) + guard posicional título (B074, H050).
- Componente 3 (orden de operaciones): sigue vigente pero impacto reducido.
La estimación de "~570 casos proyectados" (H022) es obsoleta. Re-medir
prevalencia residual antes de diseñar fix adicional (opción D pendiente).

**Re-medición H068 (2026-05-24).** 554 casos tienen `primer_token`
genérico no excluido (Banco 88, Provincia 81, Asociación 78, Estado 57,
Ministerio 41, etc.). De estos, 185 casos previos fueron cerrados por
Pista 1 con token genérico del caso siguiente. Sin embargo, no hay
señal medible de FP residual desde el CSV: solo 3 casos
`caratula_siguiente` tienen wc ≤ 100, y son legítimos (competencias).
B069 (eliminó búsqueda atrás) + B070 (`_es_texto_corriente`) absorben
la gran mayoría. Medición de FP concretos requiere .md o re-run con
logging. Ampliar la exclusion list en `primer_token_de_caratula` es una
línea de código pero necesita validación para no romper Pista 1 en casos
donde el token genérico es realmente el primer token legítimo.

**Comp. 2 CERRADO EN AMBOS LADOS — cabeza H200 (vía D1, parser v33.0) · FIN H201 (vía D2, parser v34.0):** los tiers exact/prefix de `refinar_inicio_por_titulo` exigen forma de carátula y no-firma (B147/D1), y la Pista 1 de `detectar_fin_real` prefiere el primer match CON forma con fallback al primer match a secas (B147/D2 — el `es_caratula` sin estructura que esta entrada documentó en su origen quedó reparado con el discriminador `_es_caratula_v2` en los dos lados; los previos truncados tipo 330_p1135 reparados, flip-set 50). De la matriz de fixes histórica, lo aplicado ≈ opción B (endurecer el test de forma) con el dato que le faltaba, más el fallback que la matriz no previó. Sigue abierto: comp. 1 (= **D3**, exclusión de tokens en `primer_token_de_caratula` con el dato del PoC — el flip-set D1 confirma los basura: «ello» matchea «Por ello» en 331_p427/583, «Autos»/«Unión»-vs-acrónimo en 333_p1401; **dato nuevo H201: «Autos» ancló de casualidad la carátula correcta en 334_p763 — la exclusión D3 debe re-medirse contra el layout v34.0, el token basura ya no rompe el fin pero sigue sin identificar**). **RESUCITADA H199 (patrón B067/H194: bug dormido por falta de discriminador, resucitado cuando llega el dato).** La «señal no medible desde el CSV» de H068 existía: vivía en la gramática de zonas (D-87 de H194, 30 FRONTERA_FPA + 2 MIXTA). Adjudicado por lectura sobre 7 `.md` que los DOS componentes operan en AMBOS lados de la frontera: comp. 2 (match sin verificación de estructura) también vive en `refinar_inicio_por_titulo` tier base (L2470-2478, sin guards — solo el Tier 4 los tiene), y comp. 1 (tokens institucionales no excluidos) alimenta ambos («Banco» 329_p2645, «Mendoza» 330_p1158/1135 — un solo token rompe cabeza del siguiente Y fin del previo, «Nuevo» re.I 329_p2179; top del flip-set: Restitución 12 / Banco 7 / Luis 6 / Asociación 6 / Aires 5 / Cámara 4 / Sala, Recurso, Autos, Civil…). Dimensión corpus-wide: `poc_b147_d_cabeza` v0.1 (E0 5894/5894), flip-set candidato 105 casos solo del lado CABEZA. El fix va partido: comp. 2 lado cabeza = **D1 (H200)**, comp. 2 lado fin = **D2**, comp. 1 = **D3** — plan completo en la entrada B147 (Adjudicación H199).

### B020 — `detectar_fin_real` extiende al fallo siguiente

**Componente:** parser.
**Origen / fuente del diagnóstico:** F002 (BITACORA sesión H014).
**Causa raíz:** no diagnosticada al nivel de mecanismo. Pista de la
cascada que extiende `linea_fin_real` más allá del fallo actual hacia
contenido del fallo siguiente.
**Diagnóstico / evidencia:** caso testigo Décima (`349_p40`), residuo 22%
en auditor: el bloque incluye Y.P.F. c/ Mercante entero.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** muestra mayor con `auditar_fallo.py --random 50`
filtrando por residuo >15%. Identificar cuántos casos tienen el mecanismo
"linea_fin_real extiende al siguiente". Plan.
**Estado del fix:** no diseñado. Severidad: alta. Probable relación con
B018 (mismo dominio: pistas de la cascada `detectar_fin_real`).
**Referencias cruzadas:** F002. Sin §X.Y en PIPELINE. Sin ID histórico.

### B021 — `detectar_fin_real` corta corto en último del tomo

**Componente:** parser.
**Origen / fuente del diagnóstico:** F003 (BITACORA sesión H014).
**Causa raíz:** no diagnosticada al nivel de mecanismo. La cascada corta
antes de incluir la segunda línea de la firma cuando es último del tomo.
**Diagnóstico / evidencia:** caso testigo Sivaslian (`349_p306`), pierde
segunda línea de firma. Status `ok_cortado_en_indice` (= fix de B004).
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** auditar los 19 casos con status
`ok_cortado_en_indice` (uno por tomo) y verificar si pierden segunda
línea de firma o algún elemento estructural. Plan.
**Estado del fix:** no diseñado. Probable relación con B019 (mismo
dominio: cascada `detectar_fin_real`).
**Referencias cruzadas:** F003. Sin §X.Y en PIPELINE. Sin ID histórico.

### B022 — Arrastre del fallo previo al inicio del bloque (sistemático)

**Componente:** parser (síntoma observado); causa raíz a nivel
catálogo (= B045). El arrastre al inicio del bloque siguiente es la
cara visible desde el parser del bug catalográfico de frontera
(B045).
**Origen / fuente del diagnóstico:** F004 (BITACORA sesión H014).
H023 amplía con testigos nuevos y caracterización de variantes.
H024 verifica byte por byte cuatro testigos cubriendo cuatro
variantes, identifica B045 como causa raíz arquitectónica común,
desdobla V1 en V1a/V1b, y agrega V2b.
**Causa raíz:** B045 ubica mal la frontera entre dos casos consecutivos
del catálogo. Cuando una página contiene final del caso N + inicio
del caso N+1, el catalogador asigna la página entera al caso N+1.
El bloque que llega al parser para N+1 inicia con contenido del
caso N. Cuatro variantes empíricas verificadas:

- **V1a (chica, ≤15 líneas):** firma + pie editorial del caso
  anterior. Sólo metadatos, sin cuerpo argumental.
- **V1b (grande, 15-30 líneas):** considerandos finales del cuerpo +
  dispositiva + firma + pie editorial + tribunal de origen del caso
  anterior. Sin matches espurios de regex estructural; daño por
  proximidad sobre `find_tribunal_origen` y `find_case_name`
  retroactivo.
- **V2 (grande, 30-50 líneas):** `FALLO DE LA CORTE SUPREMA` completo
  del caso anterior, con `Autos y Vistos`, dispositiva, firma. Dispara
  match espurio de RE_APERTURA (parser.py 57) que el parser usa como
  `apertura_rel` del caso, contaminando `fecha_str` y dejando el
  cuerpo real como catch_all.
- **V2b (~10 líneas):** voto unipersonal completo del previo (header
  `Voto del señor ministro doctor don X` + `Autos y Vistos:` +
  cuerpo del voto + firma simple). Dispara match espurio de
  RE_VOTO_HDR (parser.py 142). Cuando el parser carece de guardia
  espacial sobre `marcadores_votos` (= B044), el span voto resultante
  envuelve carátula + sumarios + dictamen + cuerpo del caso real.

**Diagnóstico / evidencia:** seis testigos verificados, cubriendo
las cuatro variantes:
- Sivaslian, Cerboni, Macri, Lavrentiev (V1a, muestra H014, F004).
- `330_p829` (**V1b**, gap +7, span 2 catch_all de 25 líneas,
  considerandos 3°-5° del ANSeS arrastrados + firma colegiada
  Lorenzetti/Fayt/Petracchi/Maqueda/Argibay + "Tribunal de origen:
  Cámara Federal de la Seguridad Social, Sala II"; spot-check H022
  + verificación H024). `find_tribunal_origen` (parser.py 383-412)
  captura sistemáticamente el tribunal del arrastre en lugar del
  real, contaminando el CSV de producción.
- `332_p913` (**V2**, solapado -22, residuo 86.05%; H023): bloque
  arrastra cierre de una resolución sobre competencia en Bahía Blanca
  antes de la carátula real `Deluca c/ ANSeS`. Identificado primero
  como mecanismo M3 en H022 y re-asignado a B022 en H023.
- `346_p1205` (**V2** + B045, H024): bloque arrastra fallo completo
  de 10/10/2023 sobre conflicto de competencia (Juzgado Federal Seg.
  Social n°4 vs Contencioso Administrativo n°20 CABA) antes de la
  carátula real `Álvarez c/ M° RREECI`. Identificado como M3 en H022
  y como huérfano en H023; H024 lo re-asigna a B022 V2 + B045.
- `332_p244` (**V2b** + B044, H024): bloque arrastra voto unipersonal
  de Petracchi sobre causa de competencia previa (Santa Fe vs Civil
  26 sobre quiebra), L3-L12 del bloque, antes de la carátula real
  `Fernández c/ Fed. Asoc. Católicas`. Dispara match espurio de
  RE_VOTO_HDR que produce span voto envolvente de 114 líneas (M5 de
  H022).
- `343_p2243` (**V1b** + B045 + fallback de `detectar_fin_real`,
  H024): bloque arrastra cierre del fallo Gente Grossa S.R.L. con
  firma colegiada en L8-9 (líneas absolutas 30541-30542). Combinado
  con truncamiento al final (B045), el fallback de
  `detectar_fin_real` parser.py 1225-1231 captura la firma del previo
  como firma del caso, produciendo `voting_pattern=unanime` espurio
  (M1 / B025).

**Estado de verificación:** `confirmado_mecanismo`. Causa raíz
identificada al nivel arquitectónico (B045) + cuatro variantes
caracterizadas + seis testigos. Magnitud agregada no cuantificada
(la muestra H022 sugiere alta prevalencia, ~88% de los casos con
borde inferior solapado podría tener algún grado de arrastre, pero
la mayoría son V1a chicos sin daño significativo).
**Validador propuesto:** corrida `--random 50` con detector de borde
**superior** del auditor (análogo al de borde inferior implementado
en H018). El detector debe cubrir las cuatro variantes. Idealmente
cruzar con `csjn_casos.csv` para medir contaminación de
`tribunal_origen` (proxy de V1b sistemático).
**Interacciones con otros bugs:**
- Causa raíz: **B045** (frontera catalográfica mal puesta). B022 es
  la cara visible del mismo bug.
- Alimenta **B018** (V1 introduce líneas del previo donde la pista 1
  de `detectar_fin_real` puede matchear contra menciones casuales del
  primer_token siguiente; confirmado H023 con `344_p3543`).
- Alimenta **B025** (V1b + B045 al final → fallback de firma captura
  la firma del previo; confirmado H024 con `343_p2243`).
- Alimenta **B044** (V2b → span voto espurio; confirmado H024 con
  `332_p244`).
- Fijar B045 elimina B022 por construcción.
**Estado del fix:** no diseñado a nivel B022. Fix correcto va a B045
(causa raíz). Si se aplica fix a B045 a nivel catálogo, B022 desaparece
en todas sus variantes.
**Referencias cruzadas:** F004. H022 §2 (mecanismos M3 refutado, M4
confirmado, M5 reformulado). H023 sección M3 (refutación y
re-asignación de `332_p913`). H024 (verificación cuatro testigos,
identificación de B045 como causa raíz). B045, B025, B044, B018, B043.
Sin §X.Y en PIPELINE. Sin ID histórico.

### B023 — Fin del dictamen pisa el FALLO DE LA CORTE

**Componente:** parser.
**Origen / fuente del diagnóstico:** F005 (BITACORA sesión H014).
**Causa raíz:** mismo patrón del bug interno del auditor (ya fixeado en
el auditor durante H014, sesión 8/5). Cuando el dictamen no termina con
"Buenos Aires, fecha." en línea propia, la heurística del parser
confunde la fecha del fallo con cierre del dictamen.
**Diagnóstico / evidencia:** detectado durante construcción del auditor
en H014. Cuantificación agregada no realizada.
**Estado de verificación:** `confirmado_caso_testigo` (al menos los casos
de la muestra inicial de H014).
**Validador propuesto:** el fix ya validado en el auditor es directamente
aplicable. Validar en muestra de N=10 antes de migrar.
**Estado del fix:** diseñado (mismo fix del auditor). Migración al parser
pendiente.
**Referencias cruzadas:** F005. Sin §X.Y en PIPELINE. Sin ID histórico.

### B024 — Sumarios editoriales no segmentados contaminan `wc_mayoria`

**Componente:** parser.
**Origen / fuente del diagnóstico:** F006 (BITACORA sesión H014).
Equivalente al motivo original de H013.
**Causa raíz:** el parser no separa sumarios editoriales del cuerpo del
fallo. Los sumarios quedan incluidos en `wc_mayoria` inflando el conteo.
**Diagnóstico / evidencia:** sistemático en casos auditados con sumarios
editoriales pre-fallo (caso Lavrentiev `349_p28` entre otros).
**Estado de verificación:** `confirmado_caso_testigo`. Magnitud agregada
no cuantificada.
**Validador propuesto:** el detector v17 de `sumario_con_link` (§4.4.g
PIPELINE) cubre 164 casos con link. Falta detector para sumarios sin link
(formato editorial más viejo). Diseñar detector de "sumario sin link"
análogo. Plan.
**Estado del fix:** parcialmente mitigado. H051 implementó el zonificador
que clasifica sumarios editoriales como zona propia (34 `sumario_editorial`
reclasificados). H055 implementó `residuo_caso_anterior` que excluye
arrastre del word_count (−1,055,756 wc). El impacto cuantitativo en
`wc_mayoria` está sustancialmente reducido. Residual: sumarios dentro del
bloque entre carátula y apertura del fallo que no son residuo del caso
anterior.
**Referencias cruzadas:** F006. H013. H051, H055. PIPELINE §4.4.g (cubre
solo sumarios con link). Sin ID histórico.

### B025 — Falsos `unanime` — re-medido H068 (414→72)

**Componente:** parser (síntoma); causa raíz a nivel catálogo (B045)
+ fallback de `detectar_fin_real` (parser.py 1225-1231).
**Origen / fuente del diagnóstico:** XXI-f del forense. Hipótesis
original sobre `parse_firma` (parser.py línea 449). H024 verifica
mecanismo contra `.md` crudo en caso testigo y refina causa raíz.
**Causa raíz (refinada H024):** composición de tres factores:

1. **B045 (frontera catalográfica mal puesta):** el catálogo trunca
   el caso N al final del bloque, antes de su dispositiva y firma.
   La firma real del caso queda en el bloque del caso N+1.
2. **B022 (arrastre del previo al inicio):** el bloque del caso N+1
   arrastra el cierre del caso N — incluyendo su firma colegiada.
   Tipicamente variante V1b.
3. **Fallback de `detectar_fin_real` (parser.py 1225-1231):** las
   pistas 1, 2, 3 fallan (no hay carátula siguiente dentro del bloque,
   no hay header de sumario en mitad inferior, no hay marcador de
   apertura después del fin dentro del rango limite_adelante). Cae
   a `buscar_atras(linea_es_firma_de_juez, lfc, li)`. Como la firma
   real del caso N+1 fue truncada por B045, no la encuentra al
   retroceder; encuentra primero la firma del caso N arrastrada en
   el inicio del bloque. Cierra ahí.

El caso resultante tiene:
- Cuerpo procesado: sólo las primeras líneas del bloque (= arrastre
  del previo).
- Firma capturada: la firma del caso anterior.
- `voting_pattern = unanime` espurio (porque la firma del previo
  suele ser colegiada plana sin disidencias ni votos).
- Cuerpo real del caso queda como catch_all (no procesado).

**Diagnóstico / evidencia:**
- **Cardinalidad:** 414 casos con `voting_pattern=unanime` en cruce
  del Bloque B (XXI, 3-4/5/2026). Estimación pre-fix §3.6.a. Post
  fix §3.6.a (B001 resuelto) el número puede haberse reducido —
  pendiente re-medición.
- **Caso testigo verificado (H024):** `343_p2243` (Salvatierra y Otros
  s/ Daño agravado). Bloque `LibroVol343-3.md` líneas 30534-31027
  (494 líneas, gap +485 — el más extremo de la muestra H022).
  Verificación con regex y lectura dirigida del código:
  - L8-L9 (= líneas absolutas 30541-30542) contienen firma colegiada
    Rosenkrantz/Maqueda/Lorenzetti/Rosatti del caso anterior "Gente
    Grossa S.R.L." sobre publicación satírica (= B022 V1b al inicio).
  - L17-L18 (= líneas absolutas 30549-30550) contienen carátula real
    del Salvatierra.
  - El bloque del catálogo cierra en línea 31027 al medio del
    considerando 4° del Salvatierra. No hay "Por ello", no hay
    dispositiva, no hay firma del Salvatierra dentro del bloque
    (= B045 al final).
  - `detectar_fin_real` cae al fallback en línea 1226 y captura la
    firma del Gente Grossa de L8-L9. Caso registrado con
    `voting_pattern=unanime` y firma "Rosenkrantz/Maqueda/Lorenzetti/
    Rosatti" en lugar de la firma real del Salvatierra (que está
    más allá de 31027, junto con la dispositiva).

**Estado de verificación:** `confirmado_mecanismo`. Sube desde
`sospecha_cardinal` (XXI-f). Mecanismo verificado byte por byte en
un caso testigo + causa raíz identificada en código + cardinalidad
estimada en 414 casos (pendiente re-medición post §3.6.a).
**Validador propuesto:**
1. Re-medir post §3.6.a contra CSV vivo del 14/5
   (`output/parser/csjn_casos.csv`). Filtrar
   `voting_pattern=unanime` + `wc_mayoria` muy bajo (proxy de cuerpo
   procesado mínimo, consistente con captura sólo del arrastre).
2. Sample dirigido de N=5 contra `.md` para verificar que los casos
   filtrados tienen B045 (truncamiento al final) + B022 (firma del
   previo al inicio). Plan.

**Estado del fix:** no diseñado. Acoplado a B045 (causa raíz). Si se
fixea B045 a nivel catálogo, B025 desaparece por construcción (el
fallback de `detectar_fin_real` no se activaría porque la firma real
del caso estaría dentro del bloque).
**Referencias cruzadas:** XXI-f. H022 §3.1 (mecanismo M1). H024
(verificación con `343_p2243` y refinamiento de causa raíz). B045
(causa raíz). B022 (mecanismo intermedio). Sin §X.Y en PIPELINE.
Sin ID histórico.

**Nota H062:** la cardinalidad 414 es dato pre-fix (sesión XXI, 3-4/5).
Desde entonces se aplicaron B001 (cruzador), B069 (Pista 1 atrás
eliminada), B074 (guard posicional), A001 (firma inversa), B055 (firma
truncada), H055 (residuo_caso_anterior). El número real post-fixes es
desconocido y probablemente mucho menor. Re-medición prioritaria.

**Re-medición H068 (2026-05-24).** Pool unanime = 3508.
`pista_fin = firma_actual` (mecanismo B025): **72 casos** (2.1% del pool,
era ~11.8%). Análisis por dos señales cruzadas:

- **Cat A (14, falsos seguros):** `status_localizacion` contiene
  `ancla_catalogo` + `considerando_text` empieza con header de tomo
  (arrastre puro, sin apertura ni considerando propio). Caso testigo
  `343_p2243` acá.
- **Cat B (6, ambiguos):** `ancla_catalogo` pero con "Considerando:"
  legítimo. Podrían ser per curiam cortos con firma_actual correcta.
  2 tienen `wc_mayoria = 7` (sospechoso pero texto coherente).
- **Cat C (9, prob. legítimos):** localización `ok`, considerando normal.
  Firma_actual fue fallback correcto.

Discriminadores: `ancla_catalogo` sobrerrepresentado 8x (65.5% en B025
vs 8.3% corpus). Tasa unanime corregida: 61.5-61.7% (vs 61.9% sin
corregir). Δ = 0.2-0.4pp.

Cardinalidad actualizada: **14-20 falsos** (piso cat A, techo A+B),
down from 414.

**Corrección parcial H069:** fix bidireccional en fallback firma_actual
(B045 H069) corrige 3 falsos unanime en el re-run: unanime→disidencia (1),
unanime→segun_su_voto (2). + 1 sin_firma→unanime. unanime: 3508→3505.
Cardinalidad residual estimada: **11-17 falsos** (los restantes cat A
que no cambiaron de vp porque el caso era genuinamente unanime con firma
arrastrada — firma diferente pero mismo patrón de votación).

### B026 — `V.` mayúsculas en tomos 329-330 (subtítulos editoriales viejos)

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-h del forense.
**Causa raíz:** el parser no tiene detector para el formato editorial
`NOMBRE V. NOMBRE` que aparece como subtítulo en tomos viejos antes de
`Autos y Vistos;` o `Autos y Vistos:`.
**Diagnóstico / evidencia:** ~1.211 nulos en tomos 329-330 (sesión IX).
Tipo de nulo no especificado en XXI (probable: `case_name_cuerpo` vacío
en el régimen 2008-2011).
**Estado de verificación:** `hipotesis_no_verificada` para el mecanismo.
La magnitud (1.211 nulos) es cuantificada, pero no se confirmó que estos
nulos sean efecto del formato `V.` mayúsculas y no de otro patrón.
**Validador propuesto:** filtrar tomos 329-330 por `case_name_cuerpo` vacío
y verificar manualmente en 5-10 casos si tienen el formato `NOMBRE V.
NOMBRE` antes de `Autos y Vistos`. Plan.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** XXI-h. Sin §X.Y en PIPELINE. Sin ID histórico.

### B027 — `Autos y Vistos;` / `Autos y Vistos:` sin regex específica (V4/V5)

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-i del forense.
**Causa raíz:** el parser actual no tiene regex específica para esos
marcadores fuera del fallback archivado en el bloque de XVII. Cuando un
fallo abre con `Autos y Vistos;` (sin carátula entre comillas), V1 no
captura y la lógica del parser cae a paths no diseñados.
**Diagnóstico / evidencia:** mencionado en XXI sin caso testigo concreto.
Magnitud desconocida.
**Estado de verificación:** `hipotesis_no_verificada`.
**Validador propuesto:** grep en `markdowns_v2/*.md` por `Autos y Vistos`
y cruzar con casos donde V1 no acertó. Cuantificar. Plan.
**Estado del fix:** no diseñado. Probable: agregar regex específica como
fuente adicional para V1 / `case_name_cuerpo`.
**Referencias cruzadas:** XXI-i. Sin §X.Y en PIPELINE. Sin ID histórico.

### B028 — `find_tribunal_origen` ventana excede el bloque

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-k del forense. Equivalente a
PIPELINE §4.6.a (B006 era el cerrado por daño efectivo ~0; este es el
mismo bug aritmético pero como entrada viva con prioridad baja).
**Causa raíz:** ver PIPELINE §4.6.a. Aritmética
`apertura_idx + len(bloque)` excede el bloque cuando `apertura_rel > 0`.
**Diagnóstico / evidencia:** ver PIPELINE §4.6.a.
**Estado de verificación:** `confirmado_cuantificado` (daño efectivo ~0
post §3.6.a).
**Validador propuesto:** ya cuantificado. No requiere validador adicional.
**Estado del fix:** diseñado (PIPELINE §4.6.a tiene el código corregido).
Prioridad baja (cosmético post §3.6.a). Aplicar como higiene del código.
**Referencias cruzadas:** PIPELINE §4.6.a. XXI-k.
**Nota:** redundante con B006. B006 documenta el cierre conceptual (daño
~0); B028 está acá como recordatorio de que el fix de higiene sigue
pendiente. Si se aplica el fix, ambos pasan a CERRADO. Si se decide no
aplicar, B028 puede mergearse con B006 en una próxima pasada del documento.

### B031 — `linea_es_header_sumario` requiere MAYÚSCULAS en primeros 5 caracteres

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-n del forense.
**Causa raíz:** `parser.py` línea 1077. Si el sumario empieza con
capitalización mixta (formato corpus moderno), no matchea.
**Diagnóstico / evidencia:** identificado leyendo código en XXI. Sin
medición.
**Estado de verificación:** `hipotesis_no_verificada`.
**Validador propuesto:** grep en `markdowns_v2/*.md` por headers de
sumario en capitalización mixta. Verificar si esos casos tienen
`is_sumario_con_link=False` cuando deberían tener `True`. Plan.
**Estado del fix:** no diseñado. Salida natural: relajar el match a
`re.IGNORECASE` o detectar mayúsculas en porción mayor del header.
**Referencias cruzadas:** XXI-n. Sin §X.Y en PIPELINE. Sin ID histórico.

### B033 — `cargar_localizados` no filtra `ultimo_del_tomo_sin_fin`

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-o del forense.
**Causa raíz:** `parser.py` línea 1735. Los casos con status
`ultimo_del_tomo_sin_fin` entran al loop con `linea_fin` vacía y el
bloque se extiende hasta el final del archivo, arrastrando todo el
aparato editorial e inflando word counts.
**Diagnóstico / evidencia:** XXI-o identifica el mecanismo leyendo código.
PIPELINE §4.6.g cubre el caso análogo con `fallo_cruza_archivos` (20 casos
post-fix con outlier máximo `wc_mayoria=105.559`). Probable que B033 sea
una variante del mismo síndrome.
**Estado de verificación:** `hipotesis_no_verificada` para el mecanismo
específico de `ultimo_del_tomo_sin_fin`. La magnitud y los casos
específicos no están listados.
**Validador propuesto:** identificar casos con
`status_localizacion=ultimo_del_tomo_sin_fin` en CSV y verificar
`word_count`. Comparar contra distribución del corpus. Plan.
**Estado del fix:** no diseñado. Salida natural análoga a la mitigación
de §4.6.g: filtrar este status antes de procesar.
**Nota H062:** en producción normal, `--corpus` siempre se pasa al cruzador,
por lo que `ultimo_del_tomo_sin_fin` nunca se asigna (se usa
`ok_cortado_en_indice` o `ultimo_del_tomo` con linea_fin válido). El riesgo
real es ~0. Degradado a nota/cosmético.
**Referencias cruzadas:** XXI-o. PIPELINE §4.6.g (dominio relacionado).
Sin ID histórico.

### B034 — `RE_FECHA_LINEA` no cubre formatos con paréntesis o guiones

**Componente:** parser.
**Origen / fuente del diagnóstico:** XXI-p del forense.
**Causa raíz:** `parser.py` líneas 58-59.
`RE_FECHA_LINEA = r"^Buenos Aires[,]?\s+\d{1,2}..."`. No cubre
`(Buenos Aires, 14 de marzo...)` o `Buenos Aires - 14 de...`.
**Diagnóstico / evidencia:** identificado leyendo código en XXI. Sin
medición. Caso testigo no proporcionado.
**Estado de verificación:** `hipotesis_no_verificada`.
**Validador propuesto:** grep en `markdowns_v2/*.md` por patrones de
fecha con paréntesis o guiones y cruzar con casos donde la columna
`date` está vacía. Plan.
**Estado del fix:** no diseñado. Salida natural: extender regex para
cubrir variantes.
**Referencias cruzadas:** XXI-p. Sin §X.Y en PIPELINE. Sin ID histórico.

### B035 — Fecha sin marcador de apertura captura del dictamen

**Componente:** parser.
**Origen / fuente del diagnóstico:** PIPELINE §4.6.c.
**Estado:** ya documentado en PIPELINE. La entrada acá apunta para
trazabilidad.
**Diagnóstico / evidencia:** ver PIPELINE §4.6.c. 35 casos potencialmente
afectados. Validación contra `.md` pendiente para 2-3 casos.
**Estado de verificación:** `confirmado_cuantificado` (35 casos como cota
superior).
**Validador propuesto:** ya identificado en PIPELINE — auditar 2-3 casos
con `apertura_tipo=''`, `tipo_entrada='fallo'`, `date != ''` contra `.md`.
**Estado del fix:** diseñado (PIPELINE §4.6.c). Cambio menor, requiere
reordenar flujo. No aplicado.
**Referencias cruzadas:** PIPELINE §4.6.c. Sin equivalente en XXI ni en
BITACORA. Sin ID histórico.

### B036 — `extraer_textos_votos` incluye el header del voto

**Componente:** parser.
**Origen / fuente del diagnóstico:** PIPELINE §4.6.d.
**Estado:** ya documentado en PIPELINE. Probable que sea decisión de
diseño intencional, no bug.
**Diagnóstico / evidencia:** ver PIPELINE §4.6.d. Inflado constante de
`wc_voto` por ~10 palabras (header del voto). No altera la clasificación
A/B/C/D/E en ningún caso plausible.
**Estado de verificación:** `confirmado_cuantificado` con efecto medido
nulo en clasificación.
**Validador propuesto:** no se requiere — el efecto ya está cuantificado
como no-impactante.
**Estado del fix:** decisión pendiente — confirmar si es intencional
(permite que `clasificar_tipo_voto` use info del header) y reescribir
comentario, o aplicar fix mínimo (cambiar `range(k_ini, k_fin)` a
`range(k_ini + 1, k_fin)`).
**Referencias cruzadas:** PIPELINE §4.6.d. Sin equivalente. Sin ID
histórico.

### B037 — `dictamen_presente == '0'` (string) en `sumario_con_link`

**Componente:** parser.
**Origen / fuente del diagnóstico:** PIPELINE §4.6.e.
**Estado:** ya documentado en PIPELINE. Inconsistencia de tipos en output.
**Diagnóstico / evidencia:** ver PIPELINE §4.6.e. 164 filas con
`dictamen_presente == '0'` (string) en lugar de booleano. Coincide
exactamente con `tipo_entrada == 'sumario_con_link'`.
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** ya identificado.
**Estado del fix:** no se aplica — reclasificado no-bug (H088).
**Nota H088 (reexaminado sobre el corpus actual):** `dictamen_presente=='0'`
son 193 filas = TODOS los sumarios (160 `sumario_con_link` + 33
`sumario_editorial`), no solo con_link como decía el diagnóstico viejo; y
NUNCA aparece en un fallo (los 5669 fallos tienen booleano limpio
`True`/`False`). El `'0'` es un centinela de "no aplica" para entradas que no
son fallos, perfectamente segregado por `tipo_entrada`. Forzarlo a `False`
perdería información (confundiría "no es un fallo" con "fallo sin dictamen").
NO es bug: a lo sumo incomodidad de tipos en una columna que el análisis
filtra por `tipo_entrada=='fallo'` igual. Fix NO recomendado.
**Referencias cruzadas:** PIPELINE §4.6.e. Sin equivalente. Sin ID
histórico.

### B038 — `fallo_cruza_archivos` produce bloques gigantescos (residual)

**Componente:** parser (efecto), cruzador (origen).
**Origen / fuente del diagnóstico:** PIPELINE §4.6.g. Re-evaluado
2026-05-09 (20 casos post-fix B001).
**Estado:** ya documentado en PIPELINE. Prioridad media. Mitigación
temporal: filtrar `status_localizacion in ('fallo_cruza_archivos',
'fallo_cruza_archivos_sin_marcador')` antes del análisis estadístico
(20/5.819 = 0,3% de cobertura).
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** ya identificado.
**Estado del fix:** dependiente de Etapa 3 (corregir asignación de
`linea_fin` para cruza_archivos). No aplicado.
**Referencias cruzadas:** PIPELINE §4.6.g. Sin equivalente en XXI ni en
BITACORA con ese nombre. Sin ID histórico.

### B043 — `primer_token_de_caratula` no excluye sustantivos institucionales genéricos

**Componente:** parser.
**Origen / fuente del diagnóstico:** H023 sección M2 (verificación de
B018 contra .md crudo).
**Causa raíz:** `primer_token_de_caratula` (parser.py líneas 1138-1150)
itera tokens de longitud ≥ 4 de la primera mitad de la carátula (lo
que está antes del `|` que separa actor de demandado) y devuelve el
primero que no esté en una lista de exclusión. La lista actual cubre
`otro/otros/sociedad/sucesion/sucesión/empresa/compania/compañia/
compañía` — pensada para evitar genéricos relacionados con tipos
societarios. No cubre sustantivos institucionales que aparecen
masivamente como cabeza de carátula en casos de competencia:
`provincia/estado/nación/nacional/ciudad/banco/ministerio/
municipalidad/universidad/superintendencia/dirección/administración/
instituto/secretaría/gobierno`. El token devuelto en esos casos es
una palabra de uso común que aparece naturalmente en el cuerpo de
casi cualquier fallo.
**Diagnóstico / evidencia:** testigo `339_p1393`, caso siguiente
`PROVINCIA DEL NEUQUÉN c/ VITAL SOJA S.A.`, primer_token devuelto =
`Provincia`. Cuatro apariciones de "provincia" en el bloque del caso
actual (dos en el dictamen, una en la dispositiva, una al inicio de
la carátula del siguiente). La pista 1 de `detectar_fin_real`
matchea contra una de las apariciones interiores. Esta es la causa
inmediata del comportamiento documentado en B018 V2.
**Caso patológico no resuelto por engrosar lista:** carátulas como
`PROVINCIA DE BUENOS AIRES c/ Y.P.F.` tienen **todos los primeros
tokens contaminados** (`PROVINCIA`, `BUENOS`, `AIRES`). Excluirlos
todos lleva el token a `Y.P.F.` si el regex lo acepta, o a cadena
vacía. Engrosar la lista de exclusión es paliativo, no solución.
**Estado de verificación:** `confirmado_mecanismo` (causa raíz en
código + un testigo claro `339_p1393` + caso patológico identificado).
**Validador propuesto:** script que recorra `csjn_casos.csv`,
calcule `primer_token_de_caratula` para cada caso, y cuente cuántas
veces el primer_token cae en la lista de sustantivos institucionales
genéricos. Sirve para acotar el universo de casos potencialmente
afectados por B018 V2.
**Estado del fix:** acoplado a B018. La opción A de la matriz de
fixes de B018 (engrosar lista de exclusión) ataca esto pero tiene
techo bajo. La opción D (validación cruzada con `proximo_header_pagina`)
hace que el defecto de B043 sea inocuo en la pista 1 sin necesidad de
arreglar `primer_token_de_caratula`. Por eso B043 no requiere fix
propio si se aplica D en B018. Si después se quiere usar `primer_token`
para otra cosa (ej. validación de carátula del caso actual), B043 sí
hay que fixarlo aparte.
**Referencias cruzadas:** H023 sección M2. Acoplado a B018 (alimenta
V2). Sin §X.Y en PIPELINE. Sin ID histórico.

### B044 — Apertura espuria de span voto sobre header de voto arrastrado del previo

**Componente:** parser.
**Origen / fuente del diagnóstico:** H022 §3.2 propuso B044 (mecanismo
M5). H024 verifica contra `.md` crudo, corrige etiología y refina
causa raíz.
**Causa raíz:** composición de dos defectos acoplados:

1. **B022 V2b al inicio del bloque:** el bloque arrastra del caso
   anterior un **voto unipersonal completo** (header
   `Voto del señor ministro doctor don X` + `Autos y Vistos:` +
   cuerpo del voto + firma simple), ~10 líneas. Variante caracterizada
   en H024 al verificar `332_p244`.
2. **Falta de guardia espacial en parser.py 1513-1552:** el loop
   principal de `procesar_archivo` arranca en `k=0` y recorre todo
   el bloque sin restringir a "después de la apertura del caso
   actual". `RE_VOTO_HDR` (parser.py 142) se evalúa sobre cada línea
   del bloque, incluyendo las que están antes de `apertura_rel` o
   antes de la carátula del caso. La protección de `en_dictamen`
   (1518-1529) sólo cubre matches dentro del dictamen detectado, no
   matches en el rango pre-apertura.

Cuando el header de voto arrastrado matchea `RE_VOTO_HDR`, el parser
lo agrega a `marcadores_votos` (línea 1543) como voto del caso
actual. Después, `extraer_textos_votos` (parser.py 559-582) toma el
rango desde el match espurio hasta el siguiente marcador, produciendo
un span voto que envuelve todo lo que hay en el medio: carátula +
sumarios + dictamen + cuerpo del caso + firma colegiada de la
mayoría.

**Diagnóstico / evidencia:** caso testigo verificado byte por byte
en H024:
- `332_p244` (Fernández c/ Fed. Asoc. Católicas). Bloque
  `LibroVol332.1.md` líneas 9536-9713 (178 líneas).
  - L3-L12 arrastre de voto unipersonal de Petracchi sobre causa de
    competencia previa (Santa Fe vs Civil 26 sobre quiebra). L3
    `"Voto del señor ministro"` + L4
    `"doctor don Enrique Santiago Petracchi"` + L12
    `"Enrique Santiago Petracchi."` (firma simple).
  - L13-L14 carátula real `ELVA GRACIELA FERNANDEZ c/ FEDERACION de
    ASOCIACIONES / CATOLICAS de EMPLEADAS ASOCIACION CIVIL`.
  - L62 apertura real del FALLO del Fernández.
  - L117 `"Voto de los señores ministros doctores"` (voto legítimo
    Petracchi-Zaffaroni "según su voto").
  - L166 `"Voto del señor ministro"` (voto legítimo Maqueda "según
    su voto").
  - Producción: `n_votos=3` (uno espurio L3 + dos legítimos L117/L166).
  - Span voto espurio resultante: L3 a L117 = 114 líneas (cuadra con
    cifra reportada por H022), envolviendo carátula + sumarios +
    dictamen del Procurador + cuerpo plenario del Fernández + firma
    colegiada de la mayoría.

**Etiología corregida respecto de H022:** H022 propuso que el match
espurio venía de "una sentencia per saltum vieja del propio caso".
Verificación contra `.md` muestra que es **arrastre del caso
anterior**, no per saltum del propio caso. El mecanismo subyacente
H022 acertó correctamente (`RE_VOTO_HDR` matchea header que no
pertenece al caso actual), pero la etiología debe leerse como
B022 V2b, no como per saltum.

**Estado de verificación:** `confirmado_mecanismo`. Causa raíz en
código + un testigo verificado byte por byte del `.md` y del CSV.
**Validador propuesto:** corrida sobre corpus completo del filtro
`invariante_disjuncion=False AND n_votos >= 1`. En la muestra H022
sólo `332_p244` cumple. Cuantificación esperada baja pero daño por
caso muy alto (span voto envuelve cuerpo entero del fallo y contamina
`wc_voto`, `voting_pattern`, conteos de jueces, etc.). Plan.
**Estado del fix:** no diseñado. Dos vías independientes:
- **Vía A (estructural, vía B045):** fijar la frontera catalográfica
  elimina el arrastre. Sin arrastre, sin header espurio. B044
  desaparece sin necesidad de tocar el loop de votos.
- **Vía B (guardia espacial en parser.py 1513-1552):** introducir
  `if k < apertura_rel: continue` (o equivalente con `idx_caratula`)
  antes de aplicar `RE_VOTO_HDR`/`RE_DISID_HDR`/`RE_DICT_HDR`. Cubre
  una familia de bugs análogos sobre otros detectores estructurales
  además de B044.

La vía A es estructuralmente preferible (cierra B022/B025/B044
simultáneamente). La vía B es complementaria (cubre matches espurios
de regex estructural en otros escenarios donde no haya arrastre).
**Interacciones con otros bugs:**
- **B045** (causa raíz arquitectónica): si se elimina el arrastre,
  desaparece B044.
- **B022 V2b** (mecanismo intermedio).
- **B040** (auditor): mismo mecanismo en el auditor. H022 §3.2 lo
  predijo correctamente. B044 lo extiende al parser.
**Referencias cruzadas:** H022 §3.2 (propuesta original, reformulada
H024). H023 (lección metodológica). H024 sección M5 (verificación y
corrección). B045, B022, B040. PIPELINE §4.4.k (loop principal).
Sin ID histórico.

---

### B048 — `detectar_fin_real` tiene dos modos de falla independientes

**Componente:** parser (`parser.py`) — función `detectar_fin_real` y
heurísticas relacionadas.
**Origen / fuente del diagnóstico:** H026 (auditoría `--random 80`
del 2026-05-16).
**Causa raíz:** `detectar_fin_real` falla sistemáticamente de dos
maneras distintas en la muestra:

- **Modo A — corta a mitad de oración del considerando.** La línea
  declarada como fin del fallo cae dentro del cuerpo del considerando,
  no en el cierre dispositivo ni en la firma. Aparece en 25 de 62
  catch_all iniciales (40,3 % de la muestra). Síntoma: el catch_all
  inicial del N+1 comienza con minúscula (continuación de oración).
  Hipótesis de causa raíz: pista de fin que matchea texto del cuerpo
  (falso positivo de `pista_fin`), o regex de cierre con anclaje
  demasiado laxo.

- **Modo B — corta antes del cierre dispositivo.** La línea declarada
  como fin cae antes del "Por ello" o equivalente. Aparece en 10 de
  62 catch_all iniciales (16,1 % de la muestra). Síntoma: el catch_all
  inicial del N+1 comienza con "Por ello", "Por lo expuesto" o "Por
  lo tanto". Hipótesis de causa raíz: `RE_CONSIDERANDO` o equivalente
  fallando en variantes léxicas del cierre dispositivo.

**Diagnóstico / evidencia:**

- 35 de 62 catch_all iniciales (56,4 %) en la muestra `--random 80`
  son modo A o modo B combinados. En más de la mitad del corpus
  `detectar_fin_real` corta sustancialmente antes del cierre real.
- Casos testigo modo A: `330_p4129`, `340_p658`, `329_p1501`,
  `330_p3758`, `348_p756`, `332_p274`, `347_p257`, `346_p537`,
  `332_p1346`, `330_p2574`, `347_p785`, `331_p2784`, entre otros.
- Casos testigo modo B: `329_p4577`, `329_p3890`, `330_p1564`,
  `330_p4129`, `340_p658`, `340_p1294`, `338_p1347`, `339_p490`,
  `343_p140`, `347_p614`, `331_p530`, `349_p28`.

**Estado de verificación:** `confirmado_cuantificado` (muestra n=80).
Causa raíz a diagnosticar para cada modo.

**Validador propuesto:** diagnóstico dirigido sobre 3-5 casos testigo
por modo, trazando línea por línea qué decide el corte en
`detectar_fin_real`. Una vez identificada la causa raíz, fix dirigido
+ re-corrida `--random 80` para validar la reducción del catch_all
inicial.

**Estado del fix:** no diseñado. Bloqueado por diagnóstico fino de
causa raíz.

**Interacciones con otros bugs:** B048 es subdiagnóstico técnico del
mecanismo de B045 manifestación B. Mientras B045 documenta el síntoma
arquitectónico (frontera mal puesta, arrastre observable), B048
identifica los modos específicos de falla del componente que produce
el síntoma. Pueden coexistir: B045 sigue siendo el cuadro causal
unificado; B048 detalla los modos del parser cuya corrección
contribuye a reducir B045. La corrección de B048 NO resuelve por sí
sola B045: queda el componente "epílogo arrastrado" (B047, 25,8 % de
la muestra) y el componente "carátula no detectada" (B049, 12,9 %).

**Referencias cruzadas:** B045 (síntoma arquitectónico), B047
(componente arquitectónico complementario), B049 (componente del
auditor complementario). BITACORA H026 sección "Fase D — análisis
empírico del catch_all". Sin ID histórico.

---

## Deuda ACTIVA — Auditor (`auditar_fallo.py`)

Bugs de la herramienta de diagnóstico. No afectan el corpus producido,
pero afectan la calidad de las auditorías que se usan para diagnosticar
bugs del pipeline.

### B040 — Auditor emite spans de fallos previos arrastrados

**Componente:** auditor.
**Origen / fuente del diagnóstico:** F007 (BITACORA sesión H014, línea 370).
**Causa raíz:** `detectar_votos_y_disidencias()` en `auditar_fallo.py` busca
matches de `RE_VOTO_HDR` y `RE_DISID_HDR` en TODO el bloque. Cuando el
bloque arrastra contenido del fallo previo (= B022, F004), los headers de
voto/disidencia del previo matchean y se emiten como spans del actual.
**Diagnóstico / evidencia:** 4 casos con disjunción rota en muestra de 50
(BITACORA línea 368).
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** corrida `--random 50` con detector de borde
superior (análogo al de borde inferior, no implementado todavía). Plan.
**Estado del fix:** no diseñado. Acoplado con B022 (mientras el parser
arrastre fallo previo, el auditor va a heredarlo).
**Referencias cruzadas:** F007. Sin ID histórico.

### B041 — Off-by-one entre auditor y `.md`

**Componente:** auditor.
**Origen / fuente del diagnóstico:** F008 (BITACORA sesión 2026-05-09,
línea 476).
**Causa raíz:** no diagnosticada al nivel de mecanismo. Posible bug en el
renderer absoluto/relativo del auditor o bug real en cálculo de offsets.
**Diagnóstico / evidencia:** caso testigo `339_p1648`. Span 17 del reporte
dice `firma (26598-26598)` con texto "Ricardo Luis Lorenzetti – Elena I.
Highton de Nolasco – Juan", pero la línea 26598 del `.md` real es
"mencionada localidad bonaerense." (la firma está en 26599-26600).
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** investigar en sesión separada. Mirar funciones
de conversión absoluta/relativa del renderer del auditor. Plan.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** F008. Sin ID histórico.

### B042 — Colisión de timestamp en `auditar_fallo.py`

**Componente:** auditor.
**Origen / fuente del diagnóstico:** F-AUDITOR-01 (BITACORA sesión
2026-05-09, línea 911).
**Causa raíz:** `auditar_fallo.py` línea 1694: `ts = datetime.now().strftime
("%Y-%m-%d_%H-%M-%S")` con resolución de segundos. `out_path.write_text
(md, encoding="utf-8")` sobreescribe sin avisar.
**Diagnóstico / evidencia:** tres llamadas seguidas el 9/5
(`333_p2420`, `330_p1854`, `330_p2746`) cayeron todas en `21-15-54`,
las dos primeras se perdieron. Hubo que reorrer las dos.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** trivial. Tres llamadas seguidas verifican el fix.
**Estado del fix:** diseñado y trivial (agregar microsegundos al timestamp,
o sufijo numérico cuando el archivo ya existe). No aplicado.
**Referencias cruzadas:** F-AUDITOR-01. Sin ID histórico.

---

### B047 — Modelo de spans del auditor sin producción `epilogo`

**Componente:** auditor (`auditar_fallo.py`) — modelo de spans
tipados.
**Origen / fuente del diagnóstico:** H026 (auditoría `--random 80`
del 2026-05-16 + lectura conceptual de la gramática del fallo).
**Causa raíz:** el modelo de spans tipados del auditor tiene 10 tipos
(carátula, sumario, dictamen, cuerpo_mayoria, voto, disidencia,
firma, sumario_con_link, header_pagina, catch_all). Falta una
producción para el bloque editorial post-firma que contiene:
componentes de partes y representación letrada, tribunal de origen,
tribunales intervinientes anteriores, eventualmente nota al pie con
link. Este bloque está editorialmente presente en la mayoría de los
casos del corpus pero, al no tener span propio, cae en `catch_all`
cuando queda dentro del bloque del caso correcto, o arrastra al
catch_all inicial del caso siguiente cuando `detectar_fin_real`
corta antes (acumulándose con B045 manifestación B y los modos de
falla de B048).

**Diagnóstico / evidencia:**

- 23 de 48 catch_all finales (48 %) de la muestra `--random 80` son
  epílogo propio puro: 4-10 líneas con orden interno estable. Ver
  gramática completa en `docs/GRAMATICA_DEL_FALLO.md` (sección "El
  epílogo: producción faltante").
- 16 de 62 catch_all iniciales (25,8 %) de la misma muestra son
  epílogo del caso anterior arrastrado al inicio del N+1. La
  combinación catch_all final + catch_all inicial cubre todos los
  destinos posibles del epílogo cuando no tiene span propio.
- Marcadores explícitos identificados (9): bloque_recurso,
  bloque_traslado, bloque_partes_alt, bloque_nombres_legacy,
  tribunal_origen, tribunales_intervinientes, profesionales, tercero,
  continuacion_firma. Detalle de regex en
  `docs/GRAMATICA_DEL_FALLO.md`.

**Fix esperado:** agregar `TIPO_EPILOGO = "epilogo"` al modelo, con
sub-spans opcionales tipados (`epilogo_recurso`, `epilogo_traslado`,
`epilogo_tribunal_origen`, etc.) o atributos del span. Implementar
`detectar_epilogo(bloque, headers_pagina, firma_fin)` análogo a
`detectar_borde_inferior`. Mover la lógica de extracción de tribunal
de origen y partes (hoy en `parser.py` líneas 365-444) a operar sobre
el span detectado en vez de búsqueda en todo el bloque.

**Estado de verificación:** `confirmado_cuantificado` (muestra n=80).
Pendiente verificación de persistencia editorial sobre el corpus
completo (M06): ¿el epílogo es estable entre tomos 329 y 349? ¿hay
drift editorial en marcadores?

**Estado del fix:** hallazgo de H026, no implementado. Bloqueado por
M06.

**Interacciones con otros bugs:** resuelve el 25,8 % del catch_all
inicial documentado en B045 manifestación B. Junto con un detector
de borde superior (provisto implícitamente al extender el span
`epilogo` del caso N hasta la carátula del N+1) cubre el componente
arquitectónico del problema. Los modos de falla del parser (B048) y
el detector de carátula (B049) son separables y requieren fix propio.

**Referencias cruzadas:** B045 (familia arquitectónica común,
contribuye a la cara de arrastre al N+1), B048 (modos de falla
complementarios del parser), B049 (carátula no detectada del N+1).
`docs/GRAMATICA_DEL_FALLO.md` sección "El epílogo: producción
faltante". BITACORA H026 sección "Fase D — análisis empírico del
catch_all". Sin ID histórico.

---

### B049 — Detector de carátula del auditor falla en carátulas partidas

**Componente:** auditor (`auditar_fallo.py`) — función
`detectar_caratula` (línea 499).
**Origen / fuente del diagnóstico:** H026 (auditoría `--random 80`
del 2026-05-16). Causa raíz refinada por lectura de código en H027.
Verificación empírica sobre 8 testigos y fix implementado en H028.
**Causa raíz:** `detectar_caratula` retrocede exactamente una línea
no-vacía no-header_pagina desde el primer header de sumario con `:`
(Estrategia 1, líneas 548-556) o devuelve la línea previa al primer
header de sumario (Estrategia 2, línea 571). No verifica si la línea
encontrada es una carátula completa ni si es continuación de la
línea anterior.

Dos variantes de falla identificadas en Fase D2 (H028):

- **Var-A (4 casos):** la carátula está partida en dos líneas por
  salto de página editorial. El catch_all absorbe la primera línea
  junto con el epílogo anterior; el detector retrocede una línea y
  encuentra solo la segunda mitad (sin `c/`, `s/` ni `|`).
  Casos auditados: 331_p1516, 344_p2665, 348_p751, 348_p1505.

- **Var-B (1 caso):** la carátula detectada es la firma del caso
  anterior al auditado — doble solapamiento hacia atrás.
  Caso: 340_p1551.

**Nota sobre IDs:** el auditor con `--pagina N` audita el caso que
*termina* en página N (`fin_extendido_pag_compartida`), no el que
empieza. Los IDs de H026 (331_p1519, 344_p2669, 348_p755, 348_p1511,
340_p1554, 343_p988, 348_p1352, 348_p1277) son del parser (caso
siguiente); los IDs auditados (caso anterior) son los listados arriba.
343_p987 y 348_p1351 no presentaron falla. 348_p1351 es
`sumario_con_link`, no aplica.

**Diagnóstico / evidencia:**

- 5/7 casos evaluables con carátula espuria (71 %).
- Verificación de código: Estrategia 1 retrocede una sola línea
  (auditar_fallo.py líneas 548-556). Sin verificación de formato
  ni concatenación con línea anterior.
- Señal disponible no usada: en Var-A la línea candidata no contiene
  `c/`, `s/` ni `|`. La línea anterior sí tiene la primera parte.

**Cruce con corpus productivo:** los 8 casos tienen `case_name_indice`
correcto en `csjn_casos.csv`. B049 es bug del auditor únicamente.
Corpus productivo sano.

**Fix implementado (H028, Var-A):** en Estrategia 1 y Estrategia 2,
si la candidata no tiene `c/`, `s/`, `|` y no termina en punto,
se busca la línea anterior y se concatenan con manejo de silabación.
Guardia sobre la línea anterior: no debe ser mes calendario solo
(`ENERO`...`DICIEMBRE`), no debe empezar con `V.` o `v.`, no debe
terminar en punto ni empezar en minúscula.
Validación: seed 15052026, n=80. 7 mejoras, 0 regresiones.

**Fix pendiente (Var-B):** requiere análisis separado. El ancla al
último header de página antes del dictamen/apertura reduce el rango
de búsqueda pero no resuelve si la firma del previo está dentro de
esa ventana.

**Estado de verificación:** `confirmado_cuantificado` (n=80 H026) +
`verificado_testigos` (8/8 Fase D2 H028).

**Estado del fix:** Var-A implementado y validado (commit H028).
Var-B pendiente de diagnóstico.

**Interacciones con otros bugs:** B049 es la cara dual interna de
B045 manifestación B. B045 corre hacia adelante (N se come parte
del N+1); B049 corre hacia atrás (detector de N+1 no encuentra ancla
y devuelve material del N como carátula). Separable de B048 y B047
en cuanto al fix, aunque los tres comparten origen estructural.

**Referencias cruzadas:** B045, B047, B048. BITACORA H026 Fase D +
H027 Fase A continuación + H028 Fase D2. Sin ID histórico.

### B050 — `detectar_firma_mayoria` puede absorber líneas del epílogo

**Componente:** auditor (`auditar_fallo.py`) — función
`detectar_firma_mayoria` (línea 835), línea 890 en particular.
**Origen / fuente del diagnóstico:** H027 (lectura de código + revisión
de `JUECES_CONOCIDOS` importado de `parser.py`).
**Causa raíz:** el loop de extensión del span de firma (líneas
876-893) acepta como continuación de firma cualquier línea que sea
(a) corta (≤100 chars) y (b) contenga un apellido de
`JUECES_CONOCIDOS`. Ese set tiene 29 patrones, varios con apellidos
comunes en castellano (Otero, Catania, Cavallo, Petrone, Hornos,
Riggi, Mahiques, Figueroa, etc.). Cuando el epílogo del fallo
contiene una línea corta que casualmente menciona un apellido del set
— frecuente en "Recurso de queja interpuesto por X, representado por
Dr. Y" o en "Tribunal de origen: ... — Dr. Z" — la línea se incorpora
al span de firma. El cuerpo de mayoría y la firma quedan correctos en
sus márgenes superiores, pero el span de firma se extiende
inválidamente sobre el epílogo, "comiéndoselo" hacia adelante.

**Diagnóstico / evidencia:** hipótesis no verificada empíricamente.
Surgida por lectura del detector + inspección del contenido de
`JUECES_CONOCIDOS`. Probabilidad alta por el cruce entre:
- 14 conjueces explícitos en `JUECES_CONOCIDOS`, varios con apellidos
  comunes.
- 9 marcadores del epílogo (documentados en
  `docs/GRAMATICA_DEL_FALLO.md`) que típicamente mencionan apellidos
  de letrados, conjueces previos, integrantes de tribunales de
  origen, etc.
- Loop de extensión sin guarda contra esta interacción.

**Validador propuesto:** sobre la corrida `--random 80` ya existente,
contar casos donde el span `firma` reportado por el auditor incluye
líneas que matchean al menos uno de los 9 marcadores del epílogo.
Esos son los casos con contaminación. Cuantificación esperada:
plausible que sea no despreciable (sin estimación numérica firme
hasta correrlo).

**Fix candidato (no diseñado):** en el loop de extensión, antes de
aceptar una línea como continuación de firma por la regla "corta +
contiene apellido conocido", descartar si la línea matchea alguno
de los marcadores del epílogo. Esto introduce dependencia entre dos
detectores que hoy son independientes (firma de mayoría vs epílogo);
es síntoma de que la solución correcta es **implementar primero la
producción `epilogo`** (B047) y entonces la firma extiende solo
hasta el inicio del epílogo, sin necesidad de guardas explícitas.

**Estado de verificación:** `hipotesis_no_verificada`.

**Estado del fix:** no diseñado. Acoplado con B047.

**Interacciones con otros bugs:** acoplamiento conceptual con B047
(producción `epilogo` faltante). Independiente de B045/B048/B049. La
contaminación opera dentro del bloque correcto del caso (no es
arrastre desde el vecino).

**Referencias cruzadas:** B047. BITACORA H027 Fase A continuación
(hallazgo HN4). Sin ID histórico.

### B051 — Último voto/disidencia extendido hasta el fin del bloque absorbe epílogo

**Componente:** auditor (`auditar_fallo.py`) — función
`detectar_votos_y_disidencias` (línea 791), lógica de cierre del
último span (línea 821).
**Origen / fuente del diagnóstico:** H027 (lectura de código).
**Causa raíz:** la función genera spans para cada voto o disidencia
detectado; el span termina en `inicios[i+1] - 1` para todos menos
el último, que termina en `len(bloque) - 1`. Cuando hay votos o
disidencias en el fallo, **el epílogo cae por construcción dentro del
span del último voto/disidencia**. El catch_all final no se dispara
porque el voto ya cubre la cola.

**Diagnóstico / evidencia:** hipótesis no verificada
cuantitativamente. Confirmada por lectura del código (la línea 821
es categórica: `k_fin = len(bloque) - 1`). Plausibilidad alta porque:
- Es el mecanismo por el que un caso con votos disidentes nunca
  produce catch_all final aunque tenga epílogo.
- Explica parcialmente por qué la muestra `--random 80` mostró que el
  catch_all final aparece solo en el 55,7 % de los casos: en los
  fallos con votos disidentes, el epílogo está oculto dentro del
  último voto, no en catch_all.

**Validador propuesto:** sobre `--random 80` o sobre el corpus
completo, partición de casos por (a) presencia de votos/disidencias,
(b) presencia de catch_all final. La hipótesis predice que los
casos con votos tienen catch_all final mucho menos frecuente que
los casos sin votos. Adicionalmente, inspección manual de 5-10
spans `voto` o `disidencia` de los más largos de la muestra para
confirmar que sus últimas líneas son contenido editorial post-firma
del voto (epílogo del caso), no contenido del razonamiento del
ministro.

**Fix candidato (no diseñado):** análogo a B050. La solución
estructural es implementar la producción `epilogo` (B047) y entonces
el último voto/disidencia termina antes del inicio del epílogo. Sin
B047, el fix requiere recortar el span del último voto hacia atrás
por marcadores del epílogo, introduciendo el mismo acoplamiento que
discute B050.

**Estado de verificación:** `confirmado_por_lectura_de_codigo`,
cuantificación pendiente.

**Estado del fix:** no diseñado. Acoplado con B047.

**Interacciones con otros bugs:** B051 explica por qué el catch_all
final está sub-representado en los casos con votos. Junto con B047
(modelo sin producción epílogo) y B050 (firma de mayoría se extiende
sobre epílogo), forma el cluster de **bugs del borde inferior
interno** del fallo. Los tres se resuelven naturalmente al
implementar la producción `epilogo` como span propio.

**Referencias cruzadas:** B047, B050. BITACORA H027 Fase A
continuación (hallazgo 8). Sin ID histórico.

---

## Deuda METODOLÓGICA

Pendientes que no son bugs concretos sino mejoras de proceso o
arquitectura. No usan ID `B0NN`.

### M02 — Reorganización del repo (continuación)

La Fase 2 del inventario del repo está abierta. Bloque scripts cerrado
(commits `e695e16`, `e3c53b2`). Bloque docs parcialmente avanzado en
sesión 14/5. Bloque snapshots pendiente (tres snapshots por procesar:
`snapshots/snapshot_2026-05-02_1559/`, `snapshots/snapshot_pre_reorg_2026-05-02_1843/`,
`archivo/snapshots_ad_hoc/pre_fix_xii_20260503_1308/`).

Una decisión ya tomada (XXI): `csjn_casos_pre_refactor_subloques.csv` y
su par de votos son byte-a-byte idénticos al productivo (MD5 confirmado).
Pueden archivarse cuando se llegue al bloque snapshots.

**Acción pendiente:** sesión dedicada al bloque snapshots de la Fase 2.
Después, Fase 3 (zona oscura) y Fase 4 (hallazgos laterales acumulados:
`.pytest_cache/` raíz, `scripts/pipeline/parser.py.bak` del 9/5).

### M03 — Refactor v18 — unidad operativa por línea

**Propuesta arquitectónica registrada en BITACORA H011 (2/5/2026).** La
arquitectura actual mezcla dos sistemas de coordenadas (página + línea).
Los clusters `pagina_no_en_mapa` y `pagina_fin_no_en_mapa` (82 casos
pre-fix) son errores de la traducción página↔línea, no de detección de
contenido. Refactorizar a "línea como unidad primaria" eliminaría
categóricamente dos clusters de bugs.

**Decisión:** mantener arquitectura actual para esta tesis. Considerar
para v18 si el proyecto continúa post-tesis. **No es trabajo para
v17.x.**

### M04 — Convención: snapshots cubren todo archivo modificable

**Lección de la sesión 2026-05-02 (BITACORA H012).** El snapshot inicial
solo cubrió archivos de raíz, no de `paginas/`. Cuando se aplicó el fix
Bug D al script de `paginas/`, el original quedó sobrescrito sin backup
explícito.

**Convención adoptada:** antes de modificar archivo X, copiar X al
snapshot del día sin asumir que el snapshot inicial cubre todo.

### M06 — Verificación de la gramática del epílogo sobre el corpus completo

**Origen:** H026 (corrida `--random 80` + síntesis de gramática del
epílogo).
**Pendiente:** la gramática del epílogo identificada en
`docs/GRAMATICA_DEL_FALLO.md` (sección "El epílogo: producción
faltante") está validada empíricamente sobre 80 casos. Antes de
implementar el detector de epílogo en el auditor (B047), verificar la
persistencia editorial sobre el corpus completo:

1. **Frecuencia de cada marcador por tomo.** Contar apariciones de los
   9 marcadores explícitos del epílogo en cada tomo (329-349).
   Identificar si hay marcadores nuevos en tomos no muestreados o
   marcadores que dejan de aparecer.
2. **Convivencia de convenciones editoriales.** "Nombre del
   actor/demandado:" vs "Recurso ... interpuesto por" vs "Parte
   actora:": ¿hay tomos donde una convención reemplaza a otra, o
   coexisten todas? Si hay drift, identificar el punto de transición.
3. **Casos sin epílogo.** ¿Cuántos casos del corpus efectivamente no
   tienen epílogo? Distinguir entre (a) casos cortos
   (`sumario_con_link`, casos de cuestiones de competencia con
   resolución de una línea) y (b) casos largos donde el epílogo
   debería estar y no está. Los segundos son candidatos a bug del
   parser.

**Método:** scripts diagnósticos en
`archivo/exploratorios/diagnostico/B047_epilogo/` (crear directorio
en H026 continuación). Salida: CSV con conteo por marcador por tomo,
más reporte cualitativo de hallazgos. **Ejecutar antes de implementar
el detector** para no descubrir variantes después del fix.

**Disciplina:** validar formato real de los CSVs con `csv.DictReader`
y nombres de columna; nunca con `Select-String` posicional. Esta es
la corrección de método del cierre honesto de H025.

### M07 — Reimplementación de heurísticas que la docstring del auditor prohíbe

**Origen:** H027 (lectura de código).
**Diagnóstico:** la docstring del módulo `auditar_fallo.py` (líneas
16-20) declara:

> CRÍTICO — relación con parser.py: Este script REUSA por importación
> los regex y helpers de parser.py. No reimplementa heurísticas. Si
> una heurística está rota en parser.py, acá va a estar igual de rota
> — y el catch-all lo va a delatar.

La lectura de Fase A continuación encuentra dos violaciones de esta
regla:

1. **`es_header_sumario_auditoria` (línea 607)** es una segunda
   implementación del detector de header de sumario. El comentario
   declara "más permisivo que `linea_es_header_sumario` del parser",
   y el parser importa `linea_es_header_sumario` pero el auditor no
   lo usa: implementa su propia versión.

2. **`detectar_dictamen` (línea 741)** "Replica la lógica del parser
   pero devuelve rango de líneas en vez de set de índices" (docstring
   de la función). Reusa `RE_DICT_HDR` por importación pero
   reimplementa el algoritmo de barrido del fin del dictamen.

**Consecuencia operativa:** si el parser cambia el algoritmo (no solo
los regex) de detección de sumarios o dictamen, el auditor diverge
silenciosamente. La auditoría deja de reflejar lo que el parser hace.

**Acción pendiente:** decidir política. Tres opciones, sin
recomendación previa:

1. Promover `es_header_sumario_auditoria` y la lógica de fin de
   dictamen a `parser.py` y reimportar desde el auditor.
2. Documentar explícitamente en las docstrings de ambas funciones del
   auditor que son **forks deliberados** (más permisivos en el caso
   del sumario, con ajuste de auditoría en el caso del dictamen) y
   relajar la declaración de la docstring del módulo.
3. Refactor: dividir las funciones del parser en (a) extracción de
   índices y (b) decisión de span, exportar ambas piezas, y que el
   auditor componga lo que necesite.

**Precondición:** ninguna. Trabajo independiente.

### M08 — `_ordenar_y_validar` no implementa la validación que su nombre y docstring prometen

**Origen:** H027 (lectura de código).
**Diagnóstico:** la función `_ordenar_y_validar` (línea 1176) tiene
docstring "Ordena por linea_ini y valida invariantes". El cuerpo de
la función solo ordena. No verifica las invariantes que
`segmentar_bloque` declara (líneas 974-979):

> INVARIANTES:
>   - Spans semánticos (TIPOS_SEMANTICOS) son disjuntos entre sí.
>   - header_pagina es transversal: puede caer adentro de cualquier
>     span semántico. Se emite como span propio, no se excluye de
>     los demás.
>   - Cobertura: toda línea del bloque pertenece a ≥1 span (catch_all
>     si nada más matchea).

Ninguna de las tres se verifica en runtime. Un span solapado con otro
del mismo tipo semántico, o una línea sin cobertura, o cualquier
violación pasaría silenciosamente. Si un detector futuro emite spans
inválidos por un bug propio, el auditor no avisa.

**Acción pendiente:** dos opciones:

1. **Implementar la validación.** Verificar disjunción de spans
   semánticos, cobertura total, y tipos válidos. Si una invariante
   falla, emitir alerta (en el modo `--stdout`) o agregar campo
   `alertas_invariantes` al resultado (en el modo API). Costo
   estimado: 20-30 líneas.
2. **Renombrar a `_ordenar`** y actualizar la docstring para reflejar
   lo que efectivamente hace. Costo: trivial.

La opción 1 es preferible si la salud del modelo de spans se considera
importante para validación cruzada con el parser; la opción 2 si se
asume que las invariantes están garantizadas estructuralmente por la
construcción de `segmentar_bloque` y no necesitan check en runtime.

**Precondición:** ninguna. Trabajo independiente.

---

### M10 — Zonificador: distinguir zonas de mayoría vs votos individuales

**Componente:** parser (zonificar_bloque).
**Origen / fuente del diagnóstico:** H070 (diagnóstico B082).
**Descripción:** el zonificador asigna las mismas etiquetas de zona
(`cuerpo`, `dispositivo`, `firma`) tanto a la mayoría como a los votos
individuales. Solo `voto_separado` (post voto_header) es específico.
El visor ya distingue mayoría/disidencia/concurrencia, pero lo hace
por posición (antes/después de inicio_votos_indiv), no por zona.
**Impacto:** B082 requirió un fix posicional (excluir >= inicio_votos_indiv)
en vez de usar zonas, porque las zonas no capturan la frontera.
Otros consumidores del zonificador (wc_mayoria, lineas_mayoria) también
usan posición y no zonas.
**Propuesta:** prefixar zonas post-inicio_votos_indiv como `voto_cuerpo`,
`voto_dispositivo`, `voto_firma`. O agregar una segunda capa (zona +
scope mayoría/individual).
**Precondición:** validar que inicio_votos_indiv es confiable en todos
los casos. En 64 casos, inicio_votos_indiv cae antes del dispositivo
de la mayoría — requiere diagnóstico.
**Estado:** no diseñado.
**Referencias cruzadas:** H070. B082. M09.

### M15 — Validar un patch del parser es A/B sobre texto idéntico, no contra la columna de producción

**Origen:** H093 (fix B100). Recalcular una función del parser sobre `csjn_casos.csv` NO reproduce producción para los casos cuyo match cae pasado el truncado a 2000 chars de `considerando_text`: la propia detección (p.ej. FUERA) falla sobre texto truncado aunque en producción (texto completo) acierte. Consecuencias observadas: (a) los conteos de cola sobre el CSV son PISO, no producción (H092 reportó 58, producción emitía 72 — los 14 delta); (b) leer un caso truncado puede **dar vuelta el veredicto** a ojo (341_p2027 parecía FP, es TP completo).
**Regla:** para medir el efecto de un patch del parser, correr A/B `old↔new` de la función sobre EL MISMO texto: el artefacto de truncado se cancela y queda solo el delta del patch. Nunca comparar patched-vs-columna-de-producción (mezcla el patch con el desfase truncado↔completo). La verificación de regresión cero final es el harness sobre texto completo (`check_regresion.py`), no el recálculo sobre el CSV. Para validar a ojo hits truncados, usar `scripts/diagnostico/extraer_caso.py` (texto completo desde el `.md`), nunca el snippet del CSV.
**Estado:** regla activa.
**Referencias cruzadas:** H092, H093. B100.

### M17 — Revalidar validaciones de cola previas sobre tomos con volúmenes solapados

**Origen:** H094 (B102). El bug de volumen equivocado de `extraer_caso.py` <v2.0 pudo contaminar validaciones a ojo de la cola hechas con la herramienta antes del fix, no solo la de H094. Si en H092/H093 (p.ej. FUERA_DE_TERMINO) se validó algún hit de un tomo partido (329, 334, 338, 343, 344, 345…) leyendo el volumen equivocado, el veredicto podría estar mal.
**Regla / acción:** revalidar con `extraer_caso.py` v2.0 (que ancla por `source_file`) cualquier hit de cola eyeballeado pre-v2.0 cuyo tomo tenga más de un volumen. No urgente: los conteos de producción no dependen de la herramienta; es saneamiento de la evidencia de validación.
**Estado:** parcialmente saneado (H095). Los 10 `FUERA_DE_TERMINO` (todos en tomos partidos) se revalidaron por chequeo de ancla única intra-tomo desde el CSV (no por re-extracción): los 10 tienen ancla de considerando única dentro del tomo → el glob+ancla pre-v2.0 resolvía el volumen correcto, sin contaminación B102. Los 12 «delta» de SENTENCIA_DEFINITIVA/FUNDAMENTACION ya se habían leído con v2.0 en H094, y los 44 VISIBLE se triaron con v2.0 en H095. Residual: cualquier hit de cola eyeballeado pre-v2.0 que no se haya re-tocado, si reapareciera.
**Referencias cruzadas:** H094. B102. M15. H095.

---

### M18 — Capa de anotación LLM para distinciones semánticas finas (futuro)

**Origen:** H095 (`RESOLUCION_NO_RECURRIBLE`). El regex captura robusto el hecho de superficie («la Corte invocó la irrecurribilidad de sus propias decisiones para rechazar este recurso») pero NO distingue holding de obiter, ni la causal-vehículo (recusación/competencia/depósito) del fundamento operativo. Esa distinción requiere comprensión lectora, no patrones.
**Regla / acción:** para N chico (p.ej. los 12 de RNR) la codificación fina se hace A MANO (más confiable que regex o LLM, y ya se hizo en H095). Para escala (otras causales, miles de casos), una capa de anotación LLM SEPARADA del pipeline determinista, con protocolo propio (muestreo, acuerdo inter-codificador, validación contra codificación manual); nunca mezclada en el pipeline de regex. La heterogeneidad misma —la Corte usa la doctrina a veces como holding, a veces como respaldo mientras decide el fondo— es además hallazgo para la tesis.
**Estado:** no diseñado, frente futuro.
**Referencias cruzadas:** H095. RESOLUCION_NO_RECURRIBLE. B104.

---

### M19 — Estudio de validación contra ground truth (error de medición del dataset)

**Origen:** H097 (publicación Dataverse v2.0). Surgió de la pregunta sobre la solidez estadística del pipeline para uso empírico. Hasta H096 lo verificado es REGRESIÓN (`check_regresion.py`: «no rompí lo que andaba»), distinto de EXACTITUD («qué fracción de las filas es correcta contra verdad de campo»). El error de medición del dataset hoy NO está cuantificado.
**Diagnóstico:** el pipeline es un censo determinístico, no una muestra → no hay error de muestreo; el error es SISTEMÁTICO (sesgo de extracción/clasificación), no aleatorio, y NO decrece con n (tener 5862 casos no compra precisión sobre el sesgo). Confiabilidad por capas: campos estructurales (caso_id/tomo/fecha/carátula) casi exactos; detección de votos/firmas intermedia (bordes conocidos: conjueces, sustitutos, outliers residuo→dispositivo/firma); clasificaciones semánticas (`outcome`, `causa_inadmisibilidad`, `tipo_cuestion_federal`) las más ruidosas. Residuales como incertidumbre visible: `outcome` "otro" 11.7%, `tipo_voto_sep` indeterminado 1330. Cobertura incompleta (faltan 335/336, parqueados B098/B099) → el marco poblacional es incompleto y hay que declararlo.
**Plan (H098):** muestra aleatoria n≈300–400 casos; codificación manual contra el `.md` con `scripts/diagnostico/extraer_caso.py`; exactitud por columna con IC; precisión/recall POR VALOR en las columnas de clasificación (un global "94%" puede esconder una categoría chica acertada al 40%); idealmente doble codificación (o codificación ciega en dos momentos) para inter-coder reliability — es lo que tiene el SCDB y lo que pedirá un evaluador. Salidas: sección "Reliability / known limitations" para el CODEBOOK con el encuadre completo (census determinístico, error sistemático no cuantificado, residuales, cobertura incompleta, validación) y, si la validación dispara correcciones, recalibrar el parser bajo la red M12. Si NO toca el parser, candidato a dataset v2.1 (cambio de metadatos/docs = versión menor en Dataverse).
**Estado (H098):** parte de campo EJECUTADA. Codificación ciega del Marco A (292 fallos; `sumario_con_link` fuera) en los 7 campos `cod_*` contra el bloque de cada caso → 8 `cod_marco_A_lote_NN.csv`, planilla mergeada `planilla_codificacion_v18_15_MARCO_A_codificado.csv`, `HALLAZGOS_validacion_Marco_A_v18_15.md`. Cruce 1-a-1 con los bundles, sin huecos. Reglas firmes: `outcome` por la cascada del parser como desempate en multi-verbo (semántica codificada y anotada donde choca con la cascada); `tipo_cuestion_federal` solo a REX/queja; `causa` solo a dismissals y leída del considerando; `caratula_ok` cnc vacío→1 / coincide→1 / fragmento-cita-expediente-caso distinto→0; `fecha_ok`=1 si la fecha de planilla está en el bloque. AMBIGUO donde el texto no decide (outcome 9, causa 31, fecha 11, tipo_cf 1, carátula 1, queja_res 7). Hallazgos → B105/B106/B107 nuevos; `caratula_ok=0` 48/292 (16,4%; grueso residuo, amplía B043/B089/B096); fecha vacía 11/292 (sobre todo tomos 344-349). Aprendizajes de método: el atajo mecánico de carátula/fecha solo sirve limpio en el tomo 329; los scans de keyword para `causa`/`tipo_cf` se descartaron (falsos positivos por citas/votos de minoría, falsos negativos por arbitrariedad sin la palabra).
**Estado (H100):** TITULAR EJECUTADO. `analizar_validacion.py` corrido sobre los 292 fallos ciegos vs la salida del parser; resultado por campo en el encabezado (es_queja 92,1%, outcome 86,6%, queja_resultado 84,0%, tipo_cf 71,7%, causa 47,1% ralo; carátula 83,5% fiel, fecha 100%). El Marco A se confirmó SRS de los 5669 fallos (réplica seed 20260531), así que es estimación del corpus de fallos. Cuatro modos de falla cuantificados → B108/B109/B110/B111. Las divergencias de outcome reproducen B105 (frente A) y B107 (cascada) desde casos del Marco A.
**Tooling del estudio — fixes pendientes (no tocan el parser de producción):** (1) `analizar_validacion.py`: el bloque estructural cuenta `N`/`NO` pero la codificación usa `1`/`0` → reporta 0 errores de carátula/fecha aunque haya 48 carátulas mal; alinear el encoding (la fidelidad real de carátula se calculó a mano, 83,5%). (2) `muestrear_validacion.py`: filtrar `tipo_entrada=='fallo'` antes del `sample` (hoy sortea sobre los 5862 y descarta los no-fallos que caen, dejando n<300 y un sorteo de tamaño aleatorio).
**Incidente metodológico (H100):** la completación del Marco A a 300 (8 fallos suplementarios sorteados seed 20260531 sobre el pool de 5377) se codificó NO-ciega — se consultó la salida del parser de los 8 antes de fijar los códigos. Viola el protocolo de ciego que sostiene la validez del estudio. Los 8 quedan inválidos; el titular vigente es **n=292** (ciego, prior). Completar a 300 limpio exige recodificar los 8 en ventana fresca con los `.md --blind` y SIN subir la clave ni `csjn_casos.csv`.
**Estado (H102):** TITULAR CERRADO sobre **n=300**. Los 8 suplementarios se recodificaron a CIEGO en H101 (supera la codificación no-ciega de H100) y se integraron acá: cruce con `clave_supl_8.csv` posterior a la codificación, 8/8 limpio, sin colisión con los 292, regla `ok_` reproduce los 292 con 0 discrepancias → `planilla_consolidada_MARCO_A_v18_15_n300.csv`. **El titular vigente pasa de n=292 a n=300:** es_queja 92,3% [88,8–94,8], outcome 86,6% [82,2–90,0] (291 eval), queja_resultado 84,3% [76,2–89,9] (108 eval), tipo_cf 70,8% [61,1–79,0] (96 eval), causa 50,0% [29,0–71,0] (18 eval, ralo); carátula 83,6% (250/299, recomputada a mano), fecha 100% (289/289). Deltas vs n=292 no significativos (IC solapados); el n=300 CONFIRMA B108–B111. Único error nuevo de outcome: 343_p595 (procedente vs otro, POR_ELLO truncado). Desempates de H101: 329_p4150 (rechaza) y 329_p4503 (confirma) coinciden con el parser; 341_p560 carátula_ok=0 real por truncado de `case_name_cuerpo`; AMBIGUO de 329_p4356 (causa) fuera del denominador. El fix de tooling (1) se reconfirma sobre n=300 (0 carátulas mal reportadas habiendo 49) y sigue pendiente.
**Pendiente del estudio:** doble codificación / inter-coder reliability; sección «Reliability / known limitations» del CODEBOOK con el titular **n=300**; los 2 fixes de tooling de validación (ver arriba); si las correcciones (B108–B111, B105–B107) se aplican, recalibrar el parser bajo la red M12. Si no toca el parser, candidato a dataset v2.1.
**Referencias cruzadas:** H097, H098, H100, H101, H102. B105, B106, B107, B108, B109, B110, B111. M18 (complementaria). M12 (red de regresión, para recalibraciones). CODEBOOK, nota de versión Dataverse.

### M20 — Validación M20 (disposición/recursos): contaminación dev/validación del gold n300

**Origen:** H121–H122 (validación de la capa disposición/recursos, continuación de M19).
**Causa raíz:** el gold n300 se usa a la vez como set de AJUSTE y de VALIDACIÓN para las mismas variables. Cada fix tuneado sobre el gold vuelve su accuracy *in-sample* (optimista). El n300 no puede cumplir ambos roles para una misma variable.
**Inventario (H122):**
- *Tuneado sobre n300 → in-sample:* gate (B119 chequeó FP-safety en n300); B120 y B122 lo serían (sus bancos son casos del propio gold).
- *Congelado pre-gold → blind limpio:* disposición / parte_ganadora / reenvía (regex H118, frozen antes de existir el gold). Son los números fuertes para citar.
- *Por verificar → RESUELTO H140:* **el único contaminado del set H139 es el gate.** materia limpia (`derivar_materia` v3.2: refinamientos diagnosticados pero **nunca aplicados**; mide contra `cod_materia` sin haberse calibrado contra él); cf/dictamen limpios (fix nunca aplicado); disposición/parte/reenvía congelados pre-gold; vía limpia (deriva de señales pre-gold, per saltum revertido en H132). El leakage de cortes B118 no se materializó (el skip M21 es mecánico, sin umbral).
**Plan:** (1) split dev/test del n300 (ej. 200 dev / 100 held-out) ANTES de B120/B122/B111 → fixes se tunean en dev y se validan en held-out limpio; (2) ledger de uso del gold por variable/caso; (3) en CODEBOOK/tesis liderar con números congelados-pre-gold y etiquetar los tuneados como dev-set.
**Estado:** gate RESUELTO H140 (κ honesto recomputado pre-B119, ver abajo). El bloqueo sigue vigente solo para fix FUTURO que tunee sobre el gold (B120, B122, B111).
**Revisión pendiente (H126):** a discutir el alcance y el origen del bloqueo (el usuario no lo dispuso conscientemente). Distinción clave: el bloqueo aplica solo a **fitear** thresholds/regex a las labels in-sample, NO a **validar** un detector ya congelado contra el gold como held-out (eso es legítimo). El skip de M21/H126 NO lo violó: es mecánico, sin umbral, validado por flips de outcome corpus-wide (no por exactitud vs gold). Tareas: (1) re-evaluar qué más se puede aprender/validar del gold sin contaminar (p.ej. `reenvía` M22, el escrutinio de B123); (2) decidir si el bloqueo sigue, se acota a "tuneo" explícito, o se levanta con el split dev/test pre-registrado.
**Resolución del gate (H140):** κ(gate) recomputado con la predicción PRE-B119 (`is_merit_decision` del `csjn_casos.csv` en commit `d856318`, blob de git + regla canónica `derivar_recursos` `is_merit=='1'→'si'`; sanity 0 mismatches/5890; harness `kappa_confiabilidad.py`). **κ(gate) limpio = 0,813 [0,741–0,873], acuerdo 0,907, "casi perfecto"** — held-out de facto. El acuerdo 0,907 reproduce exacto el número limpio del ledger H122; el κ POST 0,933 reproduce el harness oficial. Script `scripts/diagnostico/H140/kappa_gate_preB119.py`. **Reporte (a):** 0,813 como número honesto + ledger declarado.

**(b) DEUDA NUEVA — validación in-distribution del gate FINAL:** el 0,813 es el gate PRE-ajuste; el gate del pipeline FINAL (post-B119, el del dataset publicado) no tiene validación limpia sobre el n300 (fue su dev). Requiere **muestra fresca codificada a ciego (otros ~300, fuera del gold actual)** → conecta con M19 (ventana fresca). **Estado del fix:** diseñado (muestreo fresco), pendiente.

**Referencias cruzadas:** H121, H122, **H140**. M19 (estudio madre). B119 (in-sample → limpio H140), B120, B122, B111. Capa disposición/`derivar_recursos` (blind). `kappa_gate_preB119.py` (H140). Sin ID histórico.

---

## Mapeo histórico

Trazabilidad de IDs viejos del documento del 2026-05-02 a los IDs
canónicos actuales B0NN.

| ID histórico | ID actual | Estado |
|---|---|---|
| **Bug A** (`pagina_no_en_mapa`, 43 casos) | **B009** | En validación (cuantificado, sin fix) |
| **Bug B** (`fallo_cruza_archivos`, 20/27 casos) | **B002** | Cerrado 2026-05-09 (disuelto como efecto colateral de B001) |
| **Bug C** (`pagina_fin_no_en_mapa`, 39 casos) | **B003** | Cerrado 2026-05-09 (Fase 1 de §3.6.e). Fase 2 = B009 |
| **Bug D** (`ultimo_del_tomo`, 19 casos) | **B004** | Cerrado 2/5/2026 |
| **Bug 1** (Y.P.F. Tomo 349 truncamiento de índice) | (no entra) | Decisión XXI: editorial CSJN, no resoluble en código. Se espera publicación definitiva del Tomo 349. Anotado en CHANGELOG / nota de tesis |

**IDs históricos del forense XXI mapeados a B0NN:**

| Letra XXI | ID actual | Notas |
|---|---|---|
| XXI-a | B008 (cerrado) + B014 (residuo del fallback) | Fix 1 aplicado; el 33% que cae al fallback sigue como B014 |
| XXI-b | B002 (cerrado) | El "fix extendido" mencionado en XXI-b sigue como mitigación temporal en B038 |
| XXI-c | B013 | Bug XII, 234 casos |
| XXI-d | B009 | En validación |
| XXI-e | B001 (cerrado) | `pg_fin+1` |
| XXI-f | B025 | 414 falsos unánime, sospecha cardinal |
| XXI-g variante 1 | B005 (cerrado) | Doble espacio |
| XXI-g variante 2 | B015 | Pegado |
| XXI-g variante 3 | B016 | Partido en 2 líneas |
| XXI-h | B026 | V. mayúsculas tomos 329-330 |
| XXI-i | B027 | Autos y Vistos |
| XXI-j | B011 | `344_p344` |
| XXI-k | B006 (cerrado conceptual) + B028 (fix de higiene pendiente) | Aritmética `apertura_idx + len(bloque)` |
| XXI-l | B029 (cerrado H062) | `collect_firma_lines max_lines=40`, resuelto por B055 |
| XXI-m | B030 (cerrado H062, = B018) | Redundante con B018, búsqueda atrás eliminada B069 |
| XXI-n | B031 | `linea_es_header_sumario` mayúsculas |
| XXI-ñ | B032 (= F001) | `RE_VOTO_HDR` |
| XXI-o | B033 | `ultimo_del_tomo_sin_fin` |
| XXI-p | B034 | `RE_FECHA_LINEA` paréntesis/guiones |
| XXI-q | (descartado) | XXI mismo: no es bug, código muerto |
| XXI-r | (no entra) | Decisión "no fixear" sesión V |
| XXI-s | (no entra) | `jueces_desconocidos` vacío, intencional |
| XXI-t | B003 parcial | Hojas complementarias Fase 1 ✅, Fase 2 = B009 |
| XXI-u | (no entra) | Cubierto implícito por §2.5.e PIPELINE |
| XXI-v | M05 (cerrado H062) | No-resoluble, sin impacto operativo |

**IDs F-numerados de BITACORA mapeados a B0NN:**

| F-N | ID actual | Notas |
|---|---|---|
| F001 | B032 (= XXI-ñ) | `RE_VOTO_HDR` |
| F002 | B020 | `detectar_fin_real` extiende |
| F003 | B021 | `detectar_fin_real` corta corto |
| F004 | B022 | Arrastre del fallo previo |
| F005 | B023 | Fin del dictamen pisa FALLO |
| F006 | B024 | Sumarios editoriales |
| F007 | B040 | Spans del fallo previo (auditor) |
| F008 | B041 | Off-by-one auditor vs `.md` |
| F009 | (descartado) | Retractado en BITACORA línea 648 |
| F010 | B019 | Off-by-one firmas multilínea |
| F011 | B012 | Catálogo localización extendido |
| F012 | B017 | Firma partida → catch_all |
| F013 | B018 (= XXI-m) | Pista 1 falso positivo en dictamen |
| F-AUDITOR-01 | B042 | Colisión timestamp |
| F-AUDITOR-02 | (descartado) | Retractado en BITACORA línea 913 |

---

## Resumen ejecutivo

*Actualizado H080 (2026-05-28).*

**Estado de main (H080):** main revertido al baseline limpio pre-tomos 335/336
(`056c31e`): corpus ~5862, sin_firma 16, parser v18.05, detectar_paginas con
exclusión 335/336. Los tomos 335 y 336 quedan PARQUEADOS hasta conseguir los
tomos papel (B098/B099). La ruta de catálogo 336 (validada) queda como archivo
y en branch `tomos-335-336`, sin mergear. Los conteos del snapshot H079 cont.
abajo (corpus 6117, sin_firma 78) describen el estado parqueado, no main.

*Snapshot H079 cont. (referencia histórica, parqueado):*

- **Bugs cerrados:** ~39 (B001-B008, B013, B029, B030, B032, B039, B046,
  B055, B060, B063-B064, B066-B074, B076-B077, B079, A001,
  B077-nuevo, B078, B079-nuevo, B083, B084, B085, B087, B088).
  B086 fix parcial.
- **Bugs en validación:** 1 (B009 parcialmente resuelto por Fase F).
  B010 cerrado (H064).
- **Bugs activos del pipeline (catálogo + cruzador + parser):** ~30.
  Catálogo: B011, B045.
  Cruzador: B012.
  Parser: B014-B022, B023-B028, B031, B033-B038, B043-B044, B048,
  B053-B054, B082 (residual), B086 (residual), B089-B091, B098, B099.
  De ellos:
  - B098 (335 firma fragmentada): 62 sin_firma nuevos por OCR.
  - B099 (336 catálogo): construir_catalogo no detecta índice editorial.
  - B025 (falsos unánime): re-medido H068. 414→72 (14-20 falsos reales).
  - B018, B024: sustancialmente mitigados por fixes colaterales (H046-H055).
  - B028 (cosmético), B033 (cosmético), B036 (cosmético), B037 (cosmético).
  - ~5 hipotesis_no_verificada: B015, B026, B027, B031, B034.
  - B089 (residuo pre-carátula): 96% de bloques, prioridad pre-publicación.
  - B090 (Tier 5): diseñado, PoC pendiente.
  - B091 (classify_outcome revoca): 2 casos testigo.
- **Detectores (H079 cont., parser v18.05):**
  - outcome "otro": 712 (era 757, 4 minor outcomes: desierto 13,
    inadmisible 25, improcedente 21, caducidad 11).
  - deja_sin_efecto: 92. procedente: 780.
  - es_queja: 2055/5876 (35.0%). queja_resultado 98.2% cobertura.
  - tipo_cuestion_federal: 2949/5876 detectados (50.2%).
    cuestion_federal 1354, arbitrariedad 904, mixto 691, sin_dato 2927.
  - sin_dispositivo: 33. sin_firma: 78 (62 de tomo 335). ancla_catalogo: ~35.

**Próximo trabajo priorizado (orden sugerido, H080 — línea limpia, 335/336 parqueados):**

*335/336 quedan fuera de esta lista: parqueados pendiente tomos papel (B098/B099).*

*H084: hay red de regresión del parser (M12). Todo refactor del parser se gatea a que `scripts/tests/check_regresion.py` dé [CLEAN]. La refacción REE (frente A) es ahora trabajo seguro: candidatos M03 (unidad por línea), M07 (dedup parser↔auditor), M08, classify_outcome como gate+action (ítem 6), colapso de la cascada de tiers 1→4 en procesar_archivo (757 líneas).*

*H085: R1 aplicado — cascada extraída a `resolver_dispositivo()` (M13). procesar_archivo 757→543. Sucesor inmediato sugerido: colapso de los 5 tiers a barrido parametrizado (M13; ya NO es refactor puro). El manifiesto de trazabilidad de versión es M14, diferido a H086.*

*H086: R5 aplicado — cascada de dispositivo colapsada a `_barrer()` + 4 detectores `_cand_*` + 5 llamadas (M13; reescritura de lógica, no extracción pura). resolver_dispositivo 223→63; archivo 3650→3603; patrones a nivel de módulo. check_regresion [CLEAN], parser v18.07. M13 sigue EN PROGRESO (resta es_originaria + detector de sumarios). Candidatos inmediatos: M14 (manifiesto sidecar, diseñado), R2 (classify_outcome como gate+action, ojo con la lógica 280/ac4 duplicada), o frente D/B (cambio de comportamiento sobre código ya limpio).*

*H087: M14 implementado — manifiesto sidecar de procedencia del pipeline (`scripts/pipeline/generar_manifiesto.py` v1.0 → `output/parser/_manifest.json`). Tres capas: git commit+dirty (A, fija todo el código), versiones de los 5 scripts vía ast (B), sha256+filas+bytes de 3 intermedios + 5 outputs (C, DAG de datos). Standalone, no-hook (cubre el 5º CSV, re-corrible, no engrosa el parser); allow-list explícita; `--verify` como 2ª red de integridad. NO toca el parser → golden [CLEAN] por construcción, sin bump (parser sigue v18.07). M13 sigue EN PROGRESO (es_originaria + detector de sumarios). Candidatos inmediatos sin cambios: M13 cont. (habilita frente D), R2, frente D/B. Pendiente nuevo: digest del corpus crudo (LibroVol*.md).*

*H088: M14 ext — corpus crudo sellado en el manifiesto; cierra el último eslabón de trazabilidad de la cadena (el "Pendiente nuevo: digest del corpus crudo" de H087 queda CERRADO). Capa `corpus` DERIVADA de `source_file` (no glob, no lista a mano): 46 `.md`, sha256+n_bytes por archivo + `digest` rolled-up; fail-loud si una fuente declarada falta en disco; los parqueados 335/336 se excluyen solos y entran al desparquear sin tocar código ni conteos. `entrada_artefacto()` generalizada a raíz del repo. `generar_manifiesto.py` v1.0→1.1, schema 2→3. check_regresion [CLEAN] 4/4, --verify [CLEAN] 54, commit f8233ff. Frente datos relevado sin aplicar: B037 reclasificado no-bug (ver entrada); `is_originaria` descartada por marginal a la tesis (~1%, no toca H1–H5); `inadmisible_280` no apto para recalibración simple (ver ítem 3). M13 sigue EN PROGRESO. Candidatos inmediatos: M13 cont. (detector de sumarios), R2, frente B (materia).*

*H089: M13 cont. — detector de sumarios extraído de `procesar_archivo` a `clasificar_tipo_entrada(bloque, zonas_linea)` (refactor de extracción casi puro; única costura el reorden de `zonificar_bloque`, hoisteada arriba del detector). procesar_archivo −23 líneas. Equivalencia old↔new sobre 2009 bloques (0 discrepancias) → check_regresion [CLEAN] 4/4. parser v18.07→18.08. M13: detector HECHO; resta el bucle de votos/disidencias y el refinamiento de `status_localizacion`. Candidatos inmediatos: R2 (ítem 6), frente B/280 (cambio de comportamiento).*

*H090: R2 aplicado — dedup de la lógica 280/ac4 unificada en `classify_outcome` como sede única (ítem 6, mitad "dedup"). El inline `sin_dispositivo` de procesar_archivo colapsó a una línea. Refactor con red: equivalencia old↔new por triplicado (0/0/0) → check_regresion [CLEAN] 4/4 0-delta; parser v18.08→18.09, commit d0ced2b, manifiesto regenerado a 18.09. Diagnóstico de la frontera del 280 parcial relevado y cuantificado (70 casos, 28 'parcial' explícito; `art.280` polisémico) → alimenta el Frente 280 (ítem 3). M13 sigue EN PROGRESO (resta el bucle de votos/disidencias + `status_localizacion`). Candidatos inmediatos: M13 cont. (bucle de votos/status), Frente 280 (taxonomía del parcial, ítem 3), Frente B (materia, ítem 1).*

*H091: M13 CERRADO — extraídas las dos últimas piezas inline de `procesar_archivo`: el bucle de votos/disidencias → `detectar_votos_disidencias(bloque, lineas_excluir)` (movimiento puro, se descartó el `pass` muerto de H085) y el refinamiento de status → `refinar_status_localizacion(status_loc, apertura_rel, ancla_inicio)` (colapsa el `if/else` muerto, dos ramas con el mismo sufijo). `procesar_archivo` 513→458 líneas, ahora orquestador puro. Refactor con red sin re-golden: poc_votos (13×4 + 80k fuzz = 0), poc_status (105 exhaustivas = 0), check_regresion [CLEAN] 4/4 0-delta, manifiesto a 18.10 (sha256 sin cambios), --verify [CLEAN] 54. parser v18.09→18.10. **Con esto termina el desmonte de la función monstruo.** Candidatos inmediatos (ya sin refactor de extracción pendiente): Frente 280 (taxonomía del parcial, ítem 3, el más teed up), Frente B (materia, ítem 1), scoping por zonas (frente H089), B090 (Tier 5).*

*H092: Frente 280 / gate de admisibilidad — campo nuevo `causa_inadmisibilidad` (mitad de fondo del ítem 6, HECHA). Aditivo, vocabulario controlado de la Corte; 5 nativas (derivadas del outcome) + 4 de cola validadas (sent. definitiva 34, fuera de término 10, fundamentación autónoma 10, depósito previo 4) + residual bipartido (remite_dictamen 139, sin_causal 441); `otro` queda "" salvo causal explícita; no-gate 4633. Rename `MERIT_OUTCOMES`→`OUTCOMES_NO_FALLBACK_280` en classify_outcome (cosmético). PoC `scripts/diagnostico/H092/sub_gate.py` + check_columna. Re-golden consciente de casos (votos/zonas/editorial [OK]); parser v18.11; commit ee0a62d; --verify [CLEAN] 54. Pendiente: validar cola contra `.md` reales, candidatas de cola (salto de instancia, denegación REX, etc.) sin emitir, `causa_inadmisibilidad_parcial` (ítem 3) y reclasificación de is_merit, ambas diferidas. Candidatos inmediatos: validación de cola contra `.md` (recall), columna parcial-280, Frente B (materia, ítem 1).*

*H093: validación de la cola de `causa_inadmisibilidad` arrancada por FUERA_DE_TERMINO contra `.md` reales. Corrección importante: producción emitía 12 FUERA (no los 10 del piso del PoC de H092); el PoC lee `considerando_text` truncado a 2000 y no veía 2 hits cuyo `extempor` cae pasado el corte — son los «14 delta» de la cola que H092 reportó como «validadas» pero nunca eyeballeó. FUERA cerrado: 10 TP / 2 FP; los 2 FP (B100, 329_p5138/5316) son reposiciones contra resolución de la Corte. Fix `RE_CAUSA_FUERA_TERMINO_EXCL_DISP` anclado al por_ello, parser v18.12, 2 casos→SIN_CAUSAL, re-golden consciente, commit 7bcac83. Herramienta canónica nueva `scripts/diagnostico/extraer_caso.py`. Lecciones nuevas: M15 (A/B sobre texto idéntico; el truncado da vuelta veredictos), M16 (refacción del explorador). Pendiente inmediato: validar el resto de la cola (SENTENCIA_DEFINITIVA 44, FUNDAMENTACION 12, DEPOSITO 4 — los delta nunca eyeballeados; solo spot-check 348_p494 TP) con `extraer_caso.py`; posible causal RESOLUCION_NO_RECURRIBLE para las 26 reposiciones-desestimadas (hoy en SIN_CAUSAL); revisar la reposición hoy en DEPOSITO_PREVIO (posible mislabel); candidatas de cola (salto de instancia, etc.) aún sin emitir; columna parcial-280 (ítem 3); Frente B (materia, ítem 1).*

*H094: cierre de la cola «delta» de `causa_inadmisibilidad`. Triage de los 60 hits de cola: 12 delta (match pasado el truncado a 2000 del CSV) + 48 VISIBLE. Los 12 delta validados a mano contra `.md` reales = 11 TP / 1 FP. Bug de la herramienta de diagnóstico corregido en el camino (B102): `extraer_caso.py` <v2.0 leía el volumen equivocado en tomos partidos en volúmenes solapados (338.1/338.2) → fingió un «label fantasma» en 338_p830 (TP); fix v2.0 ancla por `source_file` + rango de líneas. Único FP (B101): 334_p419 (outcome `otro`, match en dictamen/antecedente, holding = nulidad); fix = las 4 causales de cola gateadas a `OUTCOMES_GATE_GENERICO`; A/B = 1 fila exacta, re-golden, [CLEAN], parser v18.13 (SENTENCIA_DEFINITIVA 44→43). M17 nueva (revalidar cola previa sobre tomos partidos, contaminable por el bug de la herramienta). Pendiente inmediato: los 48 hits VISIBLE de la cola sin triar; causal RESOLUCION_NO_RECURRIBLE para las 26 reposiciones-desestimadas (hoy en SIN_CAUSAL); revisar la reposición en DEPOSITO_PREVIO; candidatas de cola sin emitir; columna parcial-280 (ítem 3); Frente B (materia, ítem 1).*

*H095: causal nueva `RESOLUCION_NO_RECURRIBLE` emitida (irrecurribilidad de las decisiones propias de la Corte, Fallos 316:1706). Validados los 44 hits VISIBLE de la cola pendientes de H094 (SENTENCIA_DEFINITIVA 32/32 TP, FUNDAMENTACION 9/9 TP, DEPOSITO 1 TP + 2 FP → B103). Diseño: el ancla del dispositivo (por_ello, 29 candidatos) mal-etiquetaba ~80% (lo confirmó leer 16 `.md`); la causal se ancla en el FUNDAMENTO del considerando, chequeada ÚLTIMA en el bloque gate-genérico (por construcción no le roba a SD/FUND/DEPOSITO/FUERA) + guard de hace-lugar (excluye 344_p1904). Decisiones taxonómicas: recusación NO es gatekeeping (incidente → residual); depósito-mérito ya vive en DEPOSITO_PREVIO (lo residual es revocatoria-sobre-intimación → B103); competencia es eje materia (Frente B; `outcome=competencia` 603 ya la captura), no inadmisibilidad. PoC `scripts/diagnostico/H095/poc_resolucion_no_recurrible.py`; A/B = 12 SIN_CAUSAL→RNR; check_regresion [FAIL] solo esas 12 celdas, votos/zonas/editorial [OK]; re-golden consciente; parser v18.13→18.14 (RNR 0→12, SIN_CAUSAL 425→413, gate total sin cambio 1036). B103 ABIERTO (2 FP DEPOSITO), B104 NUEVO (running-heads OCR mid-palabra, miss de 329_p5316), M17 saneado para FUERA, M18 NUEVO (capa LLM para holding/obiter, futuro). Candidatos inmediatos: B103 (guard DEPOSITO), Frente B (materia/competencia, ítem 1), columna parcial-280 (ítem 3), candidatas de cola sin emitir.*

*H096: B103 CERRADO — guard EXCL en el bloque DEPOSITO de `clasificar_causa_inadmisibilidad`. Los 2 FP (330_p1025, 343_p166) son revocatorias/planteos contra una resolución ANTERIOR de la Corte: la frase del depósito describe el antecedente atacado, no un gate sobre el recurso presente. `RE_CAUSA_DEPOSITO_EXCL` anclado al considerando («la resolución de fs. X que desestimó … no haberse … el depósito»), sumado como `and not RE_CAUSA_DEPOSITO_EXCL.search(co)` a la condición DEPOSITO (mismo discriminador holding-vs-antecedente que B100/B101; de nivel considerando porque 343_p166 dice «planteo», no «revocatoria»). PoC `scripts/diagnostico/H096/poc_b103_guard_deposito.py`: A/B OLD↔NEW sobre texto idéntico = 2 flips exactos, universo de cambios ⊆ DEPOSITO del golden (el guard solo saca); capa anti-M15 reconstruye el bloque completo del `.md` y exige EXCL solo en los 2 FP (348_p805, TP truncado a 2000 en el CSV, da EXCL_full=False). Hallazgo metodológico: correr la función sobre el `considerando_text` del CSV no reproduce el golden para causales con ancla pasada el corte (329_p440 REMITE_DICTAMEN) → el A/B es OLD↔NEW sobre el mismo texto, el delta de conteos se deriva del golden. check_regresion [FAIL] solo esas 2 celdas (git diff: 2 filas, resto byte-idéntico), votos/zonas/editorial [OK]; re-golden consciente (csjn_casos sha256 8d6360599442); parser v18.14→18.15 (DEPOSITO_PREVIO 4→2, INADMISIBLE_SIN_CAUSAL_EXPLICITA 413→415, gate total sin cambio 1036). Pendiente: B104 (running-heads OCR mid-palabra), Frente B (materia/competencia, ítem 1), columna parcial-280 (ítem 3), candidatas de cola sin emitir.*

*H097: publicación del dataset v2.0 a Harvard Dataverse (en review). Subidos los 5 CSV del golden v18.15 + `CODEBOOK.md` v1.1 + `README.md` publicable + `_manifest.json` + scripts de pipeline y de mapa; limpieza del upload anterior (test/auditoría + los `.tab` del ingest tabular). NO toca pipeline ni outputs (parser v18.15, golden sin cambios). M19 NUEVO: estudio de validación contra ground truth para cuantificar el error de medición del dataset — diseñado, es el trabajo de H098 a pedido del usuario. **Próxima sesión (H098):** (1) M19 — muestra aleatoria n≈300–400, codificación manual con `extraer_caso.py`, exactitud + precisión/recall por columna con IC, doble codificación para inter-coder reliability; (2) RETOMAR los frentes abiertos de la lista de abajo: Frente B/materia (ítem 1), B090 Tier 5 (ítem 2), parcial-280 (ítem 3), sin_firma residual (ítem 4), B104 running-heads OCR. Pendientes de la publicación Dataverse (no de pipeline): confirmar si los CSV ingestaron — el `.tab` archivable no matchea el sha256 del manifiesto, la verificación va contra el «original format»; si ingestaron, aclararlo en el README publicable o bloquear el ingest; release note pública 1.x→2.0 y versión previamente publicada sin confirmar (pestaña Versions no leída).*

*H098: M19 — parte de campo EJECUTADA. Codificación ciega del Marco A (292 fallos) en los 7 campos `cod_*` contra el bloque de cada caso; cruce 1-a-1 con los bundles, sin huecos. Productos: 8 `cod_marco_A_lote_NN.csv` + planilla mergeada + `HALLAZGOS_validacion_Marco_A_v18_15.md`. `caratula_ok=0` 48/292 (16,4%), fecha vacía 11/292; AMBIGUO outcome 9 / causa 31 / fecha 11. Hallazgos → B105 (`por_ello`=considerando/feria/oficio en 9 casos), B106 (`case_name_cuerpo` vacío con «Vistos los autos» presente: Autolatina, Swiss Medical), B107 (cascada de outcome mal-buckea negación y excepción de incompetencia). NO toca pipeline ni outputs (parser v18.15). **Pendiente del estudio (próxima sesión):** correr `analizar_validacion.py` vs `csjn_casos.csv` para el TITULAR (exactitud global + IC de Wilson + precisión/recall por valor); doble codificación / inter-coder reliability; sección «Reliability / known limitations» del CODEBOOK; recalibrar bajo M12 si dispara correcciones. Frentes de pipeline siguen abiertos (ver lista): Frente B/materia (ítem 1), B090 Tier 5 (ítem 2), parcial-280 (ítem 3), sin_firma residual (ítem 4), B104 running-heads OCR.*

*H102: M19 — TITULAR CERRADO sobre n=300. Integrados los 8 suplementarios recodificados a CIEGO en H101 (supera la codificación no-ciega de H100; el titular vigente pasa de n=292 a n=300). Cruce 8/8 limpio, regla `ok_` reproduce los 292 con 0 discrepancias; deltas vs n=292 no significativos; el n=300 confirma B108–B111. Producto `planilla_consolidada_MARCO_A_v18_15_n300.csv`. NO toca pipeline ni outputs (parser v18.15). **Pendiente del estudio:** doble codificación / inter-coder reliability (kappa); sección «Reliability / known limitations» del CODEBOOK con el titular n=300; los 2 fixes de tooling de validación (`analizar_validacion.py` encoding 1/0, `muestrear_validacion.py` filtro `tipo_entrada=='fallo'`); recalibración bajo M12 si se aplican B105–B111. Frentes de pipeline abiertos sin cambios: Frente B/materia (ítem 1), B090 Tier 5 (ítem 2), parcial-280 (ítem 3), sin_firma residual (ítem 4), B104 running-heads OCR.*

*H108: capa-fuente `es_queja` IMPLEMENTADA (parser v18.22→18.23; +225 quejas detectadas por carátula —`RE_CARAT_QUEJA` ancla fuerte + guard de cita—; es_queja 2056→2281, queja_resultado sin_clasificar 38→263; precisión de flip 98,7% leyendo 7 fallos; golden re-sellado e7e59ca; 3 FP residuales —332_p1960/343_p1987/331_p856— downstream de B115). **Hallazgo grande: B115 NUEVO** — merge/caso-perdido por hueco en índice de partes (familia B009): ~70 fallos fundidos en la entrada indexada anterior (Arriola, Acosta perdidos como caso propio); root cause aguas arriba (catálogo/índice), parser inocente; set-diff catalogo vs casos 0/0; detector `apertura≥2` (103 → 71 merge real + 32 acumulación); fix no diseñado. CODEBOOK v1.3 local (no publicado), ya stale en es_queja. **Próximo: arco B115** (conseguir `csjn_editorial_indice_partes.csv` o el `.md` del índice, resolver el fork índice-parseo vs body-scan, dimensionar fino, diseñar fix; al cerrarlo caen los 3 FP de es_queja). Dataverse desactualizado (v18.15 publicado vs v18.23 actual). M19 sin cerrar (inter-coder kappa). Frentes abiertos sin cambios: Frente B/materia (ítem 1), B090 Tier 5 (ítem 2), parcial-280 (ítem 3), B104 running-heads OCR.*

*H109: **B115 CERRADO** — `construir_catalogo` v1.0→1.01 (recorte del inicio del bloque de índice de partes en 331-334; `RE_SUBSECCION_NOMBRES` + Validación 1 acepta header de subsección + filtro anti-polución). A/B sobre LibroVol332.3: 481→515 entradas, 1963 capturado, 0 pérdidas. Catálogo +283 ids (28 B115 [331:12/332:8/333:2/334:6] + 255 tomo 335); `csjn_casos` 5862→5890; swallow Massuh/Arriola roto. QA 28: 27 ok + 1 (Astiz 334_p1063) `sin_mapa`→B116. **B116 logueado** (lado cuerpo). Golden NO re-sellado (deuda → saldada en H110).*

*H110: **B116 CERRADO** — `detectar_paginas` v1.0→v1.01. Causa raíz (leída en `LibroVol334.3.md`): las páginas de apertura de sección suprimen el running-head superior; el cuerpo arranca con banner de mes/Acordadas. Fix: `interpolar_secciones` emite headers sintéticos guiados por catálogo + anclados al banner + región file-local; CSVs `mapa_paginas_inferidas.csv`/`_sin_banner.csv`; schema del mapa intacto. Validación: 44 inferidas [11×4], sin_banner=0; `pagina_no_en_mapa` 299→255 (44 a 0; 335 intacto 255); Astiz `ok`/`improcedente`; perímetro confinado a 331-334 (0 nuevos/0 desaparecidos/84 modificados=21/tomo, 0 fuera, 15 tomos byte-idénticos; bleed-through de vecinos corregido como bonus; editorial +1 en 331 = afloramiento de B115). Re-golden + **baseline re-sellado** (salda la deuda de H109) → check_regresion [CLEAN] 4/4. NO toca 343_p1987 (mis-scope del prompt: tomo 343 sin `pagina_no_en_mapa`; su FP de `es_queja` tiene otra causa, pendiente aparte) ni 335-336 (excluidos hasta fuente confiable). Frentes abiertos: Frente B/materia (ítem 1), B114 (tribunal_origen fragmentado), parcial-280 (ítem 3), B104 (running-heads OCR), 343_p1987 (FP es_queja, causa distinta), M19 inter-coder kappa, Dataverse desactualizado (v18.15 publicado vs actual), CODEBOOK v1.3 sin publicar.*

**Prioridad H212 — READ-ONLY, CERRADA SIN CONCLUSIÓN (parser v38.0 / `derivar_materia` v4.1 / manifest [CLEAN] 65 INTACTOS). La validación del operador de los baselines H208 NO se produjo: sigue PENDIENTE (tercera sesión que la difiere).** Hechos: baselines **recuperados** (estaban en `Downloads`, no en H208/) — muestra sha `590c5a7d11c4`, spot-check 35/35; reconstrucción desde transcript idéntica al byte. Instrumento `dump_gate_kw.py` v0.1 (7/7 rc=0 → `gate_kw_lectura.txt`, insumo listo para cuando la validación se haga). Mediciones: pool kw = **134 `kw(1)` / 4 `kw(2)`**; 77 altas = 44 norma + 29 kw+norma + 4 kw(2); los 22 kw adjudicados son todos `kw(1)`; `kw(1)` 16/22 con los veredictos sellados (penal 7/7 · cc 3/4 · tributario 0/2 · lesa 0/1; pool: penal 96 de 134); 64/134 con señal de contienda en el head (heurística). Decisiones del operador: `aduanero` **dual** (penal en lo delictivo / contencioso en el resto) con **duda declarada sobre si un regex puede dividirlo**; `penal_tributario` es penal Y tributario; `materia` clasifica el pleito y **NO es proxy de la secretaría** (indeducible del corpus; fuente = fieldwork en producción; sec. 6 = salud + laboral + DDHH); **temas y firmas dan información valiosa sin la secretaría**. **CANDIDATA: taxonomía del Anuario de Estadísticas de la CSJN** (temas que no calcan las secretarías). Candidatas para la próxima: **taxonomía del Anuario (decide el marco del frente materia)** · **validación del operador (PENDIENTE — insumo en `gate_kw_lectura.txt`)** · H213 relabel terminal · vocab_faltante (testigos 23.660/23.661/26.682→salud) · M59 paso 2 (ámbito caratula, ≤265) · M61 (DJA) · M62 · M51 · `materia_fuente` legible (residuo de M49; decisión pendiente) · B170 · B168 · B171 · B166 (b1)-B · M60 · infra git-lfs · **M43 ÚLTIMA**.

**Prioridad H211 — M58 APLICADO COMPLETO: parser v38.0 (dictamen_text, 3.434 casos) + extraer_normas v1.1 (ámbito dictamen, 6.206 pares) + derivar_materia v4.1 (tier lectura_dictamen, 77 altas, muestra 24/25 TP) — manifest [CLEAN] 65; cobertura materia 78,5%.** Incidentes de método documentados en BITACORA (3 violaciones de orden; commits b9ceb64 amendado y 15e415f con corrección de constancia) → M62. Candidatas para la próxima: **validación del operador de los baselines H208 (sigue PENDIENTE — decide si el pool kw ~138 se recupera)** · M59 paso 2 (ámbito caratula, flip-set ≤265) · **vocab_faltante (candidatas selladas con testigo: 23.660/23.661/26.682→salud, 26.396; al poblarlas, las altas 340_p1921/344_p3469 re-deciden — constancia en M58)** · M61 (DJA prior + priorizar_normas) · M62 · M51 (tercera evidencia) · B170 · B168 · B171 · B166 (b1)-B · M60 (espera madurez) · infra git-lfs (textos.csv 62 MB) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H210 — CIERRE RETROACTIVO H209 SELLADO EN DISCO (verificación completa: versiones · sha 89eb50fe · baselines 4 ámbitos · atadura v0.2↔v1.0 5973/1393/2643 · gap 265 replicado desde la definición del código · gate [CLEAN] 65; backlog git H207–H209 commiteado y pusheado — los «Commits: 2» de H208 nunca se habían ejecutado, corrección de constancia; parser v37.0 detectado FUERA del primer add y commiteado retroactivo antes del push) + M49 APLICADO (`derivar_materia` v4.0 MAJOR, candado cross-tab 1:1 PASÓ, sha materia 607793de…, manifest [CLEAN] 65 — detalle en la entrada M49).** Yapa no canónica: explorador v8.1→v8.2 (ID como LinkColumn `?caso=ID`, click abre solo ese caso; ticks intactos). Candidatas para la próxima: **M58 (dictamen_text + tier — PROMPT_H211 armado; MAJOR de schema de textos.csv, ciclo blind completo, EXIGE subir parser.py)** · M59 paso 2 (ámbito caratula, flip-set ≤265) · vocab_faltante (4 CSV de _meta/vocab_materia) · **M51 (unidad chica; segunda evidencia H210 del costo del flag)** · B170 · B168 · B171 · M60 (espera madurez) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H209 — M59 PASO 1 CERRADO (`extraer_normas` v1.0 canónico, 4 ámbitos → `csjn_casos_normas.csv` · `derivar_materia` v3.3 byte-idéntico, candado sha 89eb50fef37b PASÓ · `correr_pipeline` v1.1 · `generar_manifiesto` v1.9 · MAPA · manifest [CLEAN] 65, 10 CSV) + DECISIÓN TAXONÓMICA RESUELTA (dos ejes: terminal + `materia_subyacente`/JYC) + M49 RATIFICADO (rename `materia_capa`, esquema sellado en la entrada).** Parser v37.0 INTACTO; materia cobertura 77,0% / sin_ancla 1104 SIN CAMBIO (refactor puro). Ámbitos dispositivo/voto medidos por primera vez (161/78/145 · 1562/580/825), inertes. Sesión sin cierre en el momento (browser); documentación reconstruida el mismo día. Candidatas para la próxima: **M49 = unidad H210, ADJUDICADA (derivar_materia v3.3→v4.0 MAJOR, candado cross-tab 1:1, ciclo completo + explorador + grep análisis + tabla equivalencias CODEBOOK)** · M59 paso 2 (ámbito caratula, flip-set ≤265) · M58 (dictamen_text + tier — taxonomía resuelta, falta validación spot-check) · vocab_faltante (4 CSV de _meta/vocab_materia) · B170/B168 (cola técnica) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H208 — FRENTE MATERIA read-only triple (parser v37.0 y manifest [CLEAN] 64 INTACTOS): veredicto H115 corregido — pool sin_ancla DESCOMPUESTO (41% vocab_faltante · 22% competencia · 19% procesal_propio · 18% remisión) · canal dictamen con rinde 215/748 y ≈80% precisión (norma 13/13 TP, los 4 FP todos kw → diseño tiered) · extraer_normas v0.2 (1393 normas distintas / 2643 casos / gap carátula 265).** Instrumentos en H208/: `diagnostico_sin_ancla.py` v0.1 (E0 0/5894) · `diagnostico_dictamen.py` v0.2 (E1 0/3060; v0.1 frenó por contador no-verbatim, lección H207) · `extraer_normas.py` v0.2 (E2 0/5894) + baselines de adjudicación (`sin_ancla_muestra_adjudicada.csv`, `dictamen_spotcheck_adjudicado.csv` — **validación del operador PENDIENTE**). Candidatas para la próxima: **M59 paso 1 — promoción de extraer_normas a etapa canónica + refactor byte-idéntico de derivar_materia (la más REEL: candado sha 89eb50fef37b)** · **decisión taxonómica del operador** (bloquea ~40% del pool, redefine denominador — puede ir primero, es conversación no código) · **M58** (dictamen_text + tier, rinde medido) · M59 paso 2 (ámbito carátula, flip-set ≤265) · vocab_faltante (esperan los 4 CSV de _meta/vocab_materia — los VERIFICAR de triggers GCBA/ministerios/Estado-Provincial) · B170/B168 (cola técnica H207) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H207 — B166 (b1) sub-clase A CERRADA: fix peek de wrap en las perf-variantes del resolutor (parser v37.0, MAJOR), flip-set 4 = 4 TP, ciclo completo [CLEAN] 64.** Superficie → adjudicación (2779 por extracto) → fix → ciclo, todo en una sesión: casos/textos SOLO {4} · outcome solo 2779 (sin_dispositivo→desestima, recuperación) · zonas/editorial byte-idénticos · blind byte-idéntica · gate M55 pool 29 sin movimiento · recursos re-derivado (433006ff0f68…). Residual H194 cerrado. Regresiones vivas: `poc_b166_b1a_peek --esperar-version 37.0 --post-fix --out propio` (flip-set VACÍO · E0''=={4}) + radar `poc_b166_b_superficie --esperar-version 37.0 --out propio` (pool == 10 · t1 5646 · t2 13 · t3 10 · t3b 1 · t4 12 · none 21; desvío = FRENAR) + `check_m55_quorum --out propio` diffeado (pool 29) + las de H200-H205 **con pin ajustado a 37.0**. Candidatas para la próxima: **B170 superficie** (ivi-FP por cita wrapeada, barata, read-only — el FP daña recall de T1 hoy; el testigo 728 quedó adjudicado) · **B168 fix propio / opción C** (prerequisito cuantificado 1.243/807: adjudicar muestra de los 807 es el primer paso) · **FRENTE MATERIA** (insumo tesis; sin_ancla sigue en 1.104 — medido en la corrida H207 — → el diagnóstico arranca directo en muestreo estratificado) · B167 · M51 (unidad chica) · B166 (b1)-B queda enumerada (vocabulario no escala) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H206 — Sesión READ-ONLY triple (v36.0 sin cambio, canónicos intactos): B169 ADJUDICADA (clase pick = 3, costo sostenido, fix diferido; pool latente no-pick 1.243/807 cuantificado como prerequisito C/M57) · B166 (b) SELLADA (pool expuesto 13 = solo t3-post-techo; 4140 → (b2)/B161; 13/13 por extracto en sub-clases A/B/C; daño de decisión 4/5894) · B168 pool 13 reconfirmado · M57 registrada · B170 nueva (ivi-FP por cita wrapeada).** Instrumentos en H206/: `superficie_b169.py` v0.2 (E0t/E0c/E2 = 0) · `poc_b166_b_superficie.py` v0.1 (E0/Etier = 0/5703; re-corrible como radar del resolutor: pool ≠ 13 o distribución de tiers distinta = señal). Regresiones vivas H200-H205 sin cambio (nada tocado). Candidatas para la próxima: **B166 (b1) sub-clase A — peek de wrap en las perf-variantes del resolutor** (3 testigos coincidentes en valor → flips de texto sin flips de decisión esperados; superficie del peek ANTES, puede re-pickear) · B168 fix propio / opción C (breaks por fin de zona firma — con el prerequisito B169/B170 ya cuantificado) · B170 superficie (ivi-FP, barata) · B167 · M51 (unidad chica) · FRENTE MATERIA (insumo tesis, diagnóstico sin_ancla) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H205 — B166 (c) CERRADO: fix real panel-por-evidencia-de-zonas (parser v36.0, MAJOR), ciclo completo [CLEAN] 64.** Flip-set SELLADO 34 (31 TP + 3 costos → B169 nueva) · adjudicación keyed-by-caso [OK] · 4140 adjudicado por extracto (firma publicada = sentencia embebida en nota al pie, panel propio recuperado) · corrección de constancia a B168 (cura 2/14, el resto era dedup del contador H204) · gate M55 45→29 (alta única 339_p270 adjudicada) · sin_firma 12→8 · votos 27.916 (+66 exactos). Regresiones vivas: réplica `--esperar-version 36.0 --post-fix --out propio` (E0 0/5894 · flip-set VACÍO) + `check_m55_quorum --out propio` diffeado contra baseline (alta ≠ 270 = FRENAR) + las de H200-H203 **con pin ajustado a 36.0**. Candidatas para la próxima: **B166 (b) techo de votos en T3/T3b/T4** (el outcome de la clase sigue expuesto; testigo vigente 4140 nota-al-pie; el residuo quedó dimensionado por (c)) · **B169 superficie** (dimensionar la clase FP-prosa antes de discriminador) · B168 fix propio (pool 12+2063) · B167 · M51 (unidad chica, fatiga del flag reconfirmada H205) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H204 — Unidad B166 (c) ADJUDICADA (read-only, v35.0 sin cambio): gemelos C2 leídos (575 = residual-wrap en_virtud_perf con caso real; 441 = mecánica nueva firma-colectiva-post-voto, pick correcto) + regla panel-por-evidencia-de-zonas validada corpus-wide (5643/5687 = 99,2%) + flip-set candidato ≈41 dimensionado + destape B168 (voto tragado, pub_nj con duplicados, 14 casos).** Instrumentos en H204/: `poc_b166_c_regla` v0.2 (regla c′ post-apertura + panel vía collect desde zona_ini; baseline `poc_b166_c_regla_v02_out.csv`) · `query_firma_raw_clase_a` (clase A 14/14 adjudicada). Regresiones vivas: las de H200-H203 sin cambio (nada tocado). **Candidata ÚNICA para H205: fix real B166 (c)** — cablear el consumidor en el camino del panel (L4124-4144) + PoC-réplica A/B (patrón poc_b166_variante: parser importado, candado E0 0/5894, flip-set SELLADO vs el candidato ≈41; extras = FRENAR o adjudicar) + ciclo completo (consciente/blind/regolden/gate M55 — pool 45 debería bajar fuerte). Después: B166 (b) con el residuo que (c) deje · B167 · B168 · lote C2 restante ya casi absorbido por (c).

**Prioridad H203 — B166 fix parcial VOCABULARIO cerrado (parser v35.0, MAJOR): variante T1 `en_orden_expuesto`, flip-set {344_p1102} exacto, candado de decisión completo (hace_lugar · mixed · nj 5 · full bench).** Mecánica real adjudicada con código+extracto (headers-wrap y último-performativo MUERTAS): fórmula de cierre invisible al catálogo + T3 sin techo de votos + panel forward-only. Blind byte-idéntica · manifest [CLEAN] 64 (sha casos 457cdc863dbb…) · gate M55 pool 45. Regresiones vivas: `poc_b166_variante --esperar-version 35.0 --post-fix --out propio` (E0 0/5894 · flip-set VACÍO) + `check_m55_quorum --casos ... --out propio` diffeado contra baseline 48 (bajas {1847, 3070, 1102}, fila nueva = FRENAR) + las de H200-H202. Candidatas para la próxima: **lote C2 del pool M55 (16 casos nj=1∧hay-votos, gemelos 344_p441/344_p575 al frente — 441 SIN huella de zonas = mecánica a adjudicar por extracto, puede no ser la de 1102)** · B166 (b) techo-de-votos en T3/T3b/T4 (diseño no trivial: T3 existe justamente para buscar más allá del techo — flip-set propio obligatorio) · B166 (c) panel-por-evidencia-de-zonas (la firma_linea temprana del zonificador sin consumidor) · B167 (wrap-FP «por ello» minúscula, pool 76, discriminador candidato case-sensitivity con advertencia B159) · M51 (unidad chica) · D1b + B165 en tándem · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H202 — Tándem M55 + B154-bis CERRADOS (ciclo de dato, tabla 87→91, parser v34.0 sin cambio de código): instrumento de quórum con baseline sellado + gate estrenado (pool 48→46, bajas exactas {1847, 3070}, 0 altas).** Flip-set {1847 nj1→5 mixed · 2752 nj0→4 · 3070 nj1→5} + 3 FP zona-label letrado-Rivera(h) con constancia (daño canónico cero → pool B148/B155); votos 27.846 (+12) · zonas 137.988 (+9, contabilidad completa) · 0 flips decisión · blind byte-idéntica · manifest [CLEAN] 64 (sha casos 265883cb5cd0…). Regresiones vivas: `poc_b154bis_conjueces --esperar-version 34.0 --out propio` (E1 0/0/0 · E0 0 · flip-set VACÍO) + `check_m55_quorum --out propio` diffeado contra `output/validacion/m55_pool_baseline.csv` (fila nueva = FRENAR) + las de H200/H201. **DESTAPE: B166 (nuevo, grave)** — 1102 outcome=el dispositivo de la DISIDENCIA (corrección al candado H201; panel real 5/mixed/hace_lugar-revoca). Candidatas para la próxima: **B166 (mecánica a adjudicar: votos/zonas de 1102 → dimensionar clase; pariente residual multivoto H194)** · pool M55 restante 46 como tablero (338_p1060/B019 · 330_p3801/B149 · 348_p473 re-mirar constancia fantasma H181) · D1b + B165 en tándem (diseños sellados) · **M51 (corpus-drift como dato — operador fatigado del flag, unidad chica)** · D3 · B161 · M54 · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H201 — B147/D2 CERRADO (parser v34.0, MAJOR): guard-con-fallback en Pista 1 de detectar_fin_real; B018 comp. 2 cerrado en AMBOS lados.** Rechazo duro MUERTO con dato (v0.1, 6 extractos); fallback sellado (v0.2, E0 5894/5894 + E1 0); flip-set 50, 50/50 TP-o-mejora; decisión 21/22 TP + 1 regresión de metadata aceptada (1847 → B154-bis; 1442 recupera un FALLO entero: sumario_editorial→fallo, is_merit 0→1); votos 27.834 (+16) · zonas 137.979 (+74) · blind byte-idéntico · manifest [CLEAN] 64. Regresiones vivas: `poc_b147_d2_v02 --esperar-version 34.0 --out propio` (flip-set VACÍO) + `poc_b147_d1_v03` (ajustar pin a 34.0 si se corre; su E0 no consume linea_fin_real) + `poc_m52_literales`. Candidatas para la próxima (ruta del tramo sellada en PROMPT_H201): **D1b + B165 en tándem (H202, chicas, diseños candidatos sellados — D1b ahora también sana el residual 1259 de D2)** · D3 (re-medir contra layout v34.0, dato nuevo «Autos») · B161 (+1928, variante sentencia) · B155 · **B154-bis (conjueces saga art. 110, 5 nombres sellados + 54 causas gemelas — ciclo de dato chico, rinde potencial alto)** · M54 · **M55 (invariante quórum — instrumento barato, calza con B154-bis: la misma unidad mide el pool y limpia los 2 testigos)** · B163/B164 · M53(a) · frente nuevo Pista-3 (catalogo-previos 2731/570/1784, solapes +4/+11) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H200 — B147/D1 CERRADO (parser v33.0, MAJOR): guards de forma en los tiers exact/prefix de refinar_inicio_por_titulo; B018 comp.2-cabeza cerrado con él.** Flip-set 93 sellado (E0/E0'' 5894/5894, v0.2→v0.3), perímetro completo 0-fuera-de-set, 2 flips de decisión TP, 2 regresiones de metadata → B165; blind 1 caso ⊆ set; manifest [CLEAN] 64; zonas 137.905 (−74). Regresiones vivas: `poc_b147_d1_v03 --esperar-version 33.0` (E0'' mismatch = 93 exactos esperado; diffear contra `_baseline.csv`) + `poc_m52_literales` (5.4x). Candidatas para la próxima: **D2 (vista FIN, Pista 1 — repara previos truncados y limpia el costo-bleed de las caídas a catalogo)** · D1b (V-wrap, 6 casos, flip-set propio) · D3 (tokens B018-1, dato confirmado por el flip-set) · B165/D4 (juez-parte, diseño candidato fullname-del-caso exime guard firma) · B161 (notas al pie — sumó 330_p224 y 345_p715 como constancias) · B160 · dimensionar B163+B164 · M53(a) · M54 (auditoría vigencia, pool 9) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H219 — frente C, clase Z CERRADA (parser v42.1, [CLEAN] 7/7 + regolden + blind); B173 gap huérfano adjudicado.** Candidatas para la próxima: **validación del operador H208 (SÉPTIMA sesión diferida — mayor desbloqueador de materia)** · frente C restante (B 15 · F1 10 · S 6 · E 1 = 32) · B174 (pool latente L4193, 6 — superficie propia primero) · título-de-cabeza/Eje A (2578 sin medir) · B175/B176 (superficies baratas) · borrado de `case_name_cuerpo_legacy` (recién ahora que el frente C tiene la Z cerrada, sigue esperando el resto del frente) · M43 ÚLTIMA.

**Prioridad H199 — Sub-frente D de B147/M45 ADJUDICADO (diagnóstico, pipeline intocado): B018 resucitada; fix partido en D1-D5.** Mecanismo leído sobre 7 `.md`: falso-match-temprano del token en `refinar_inicio_por_titulo` (tier base sin guards) + el mismo token truncando el FIN del previo vía Pista 1; correcciones de constancia (329_p3444 = Melchiori, NO Mendoza; el Mendoza real = 330_p1158; 329_p4815 = interleave). Instrumento `poc_b147_d_cabeza` v0.1 E0 5894/5894, flip-set 105, muestra seed-199 adjudicada (guards de D1 dictados por los FP: firma-versales, carátula mixta, rubro-no-carátula). Micro-items H198 saldados (manifest re-sellado 32.1 sha idénticos · `_tmp/` purgado · commits constatados). Candidatas para la próxima: **D1 (fix cabeza, PoC v0.2 con guards → flip-set sellado → ciclo)** · D2 (vista FIN Pista 1) · D3 (exclusión de tokens B018-1, ciclo de dato) · B161 (notas al pie, diseño-primero) · B160 (GATE de lectura) · dimensionar B163+B164 · M53(a) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H198 — M52 CERRADO (parser v32.1, MINOR): prefiltro de literales obligatorios para JUECES_CONOCIDOS; refactor byte-idéntico (triple vía) y etapa parser ~2x (208→107,8 s).** Unión de alternación única muerta con dato (1.0x en negativos); equivalencia sellada en disco (E3: 0 mismatches / 2,2M líneas); regresión propia viva `poc_m52_literales`. Micro-items saldados: H195 unificado en H196/, bak v27.1 rescatado a archivo\, cierre H197 constatado. Candidatas para la próxima: **frontera B147/M45 sub-frente D** (30 FRONTERA_FPA + Mendoza 329_p3444 prioritaria; constancia 329_p4815) · **B161** (notas al pie, 6 casos, diseño-primero) · **B160** (GATE de lectura) · **dimensionar B163 + B164** (dos PoC read-only) · **M53(a)** (RUIDO_FIRMA-vs-dato, Gate 2 pendiente) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H197 — B162 CERRADO (parser v32.0): perf-gate zonificador-solo para {en_consecuencia, atento_a} + red A1; resolutor intacto (0 flips de decisión, verificado con perímetro completo).** Flip-set 423 casos E0 5703/5703; zonas 137.979 (−99); 17 casos wc descontaminados; regresión post-fix VACÍA; sello [CLEAN] 64. Candidatas para la próxima: **M52** (perf REEL, contrato byte-idéntico — abrir H198 con esto rinde en todas las sesiones siguientes) · **frontera B147/M45 sub-frente D** (30 FRONTERA_FPA + Mendoza 329_p3444 prioritaria; constancia nueva 329_p4815 pick en b0) · **B161** (notas al pie, 6 casos, diseño-primero) · **B160** (GATE de lectura) · **B164** (dimensionar, nuevo) · **B163** (dimensionar) · micro-items: decisión H195 housekeeping + `dir archivo\` · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H196 — B159 clase B CERRADO (parser v31.0): RE_DICT_HDR forma-título laxa; el «dictamen sin cierre» era un FP narrativo del detector.** Calibración 3804 matches / 0 pérdidas; flip-set 7/7 en contrato, 0 outcome, radio fin_real VACÍO medido; sello [CLEAN] 64; regresión propia viva (`poc_b159_flipset --esperar-version 31.0` → vacío). Candidatas para la próxima: **B162** (`en_consecuencia` perf-gate, playbook validado 2×, GATE de superficie primero — puede mover outcome vía el resolutor) · **frontera B147/M45 sub-frente D** (30 FRONTERA_FPA + **Mendoza 329_p3444 prioritaria por perfil**) · **B160** (GATE de lectura) · **B161** (notas al pie, 6 casos, diseño-primero) · **M52** (perf, contrato byte-idéntico) · micro-items: leer p1952 L923 (constancia B162) · B163 dimensionar · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H194 — B149 CERRADO (parser v30.0): el zonificador hereda la evidencia del resolutor + B067 resucitada perf-gated; residuo B148 adjudicado COMPLETO.** Flip-set A1 25/25 TP + A2 16+1 TP (testigo original 348_p443 recuperado, is_merit 2967→2968); diff alineado 41/41 dentro del contrato; sello [CLEAN] 64; baselines pre/post conservados. Candidatas para la próxima: **B159** (7 dictamen-sin-cierre: extraer y leer el no-cierre) · **frontera B147/M45 sub-frente D** (30 FRONTERA_FPA + **Mendoza 329_p3444 prioritaria por perfil** + 329_p2179) · **B160** (4 sub-clases del detector con GATE de lectura + colector, cruza con B155) · adjudicar los 46 post-dispositivo de la vista 2 · multivoto ~13 residual · M50 (evidencia masiva H193) · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H193 — B148 CERRADO (parser v29.0): guards del detector de firma, flip-set sellado 3799/1303, ciclo 100% TP, sello [CLEAN] 64.** Espec iterada en disco (v0.1→v0.3: los controles atraparon 521+71+5 firmas reales que el diseño H192 habría matado — clase FRENO v27.0 evitada ANTES del parser). Bonus: 2 fronteras reparadas de rebote; corrección: firma_raw 346_p965 = colector, no detector (→ B149). Residuo del pool 217/398→101/125. Candidata natural para la próxima: **leer los 8 casos no adjudicados del residuo (329_p4140, 339_p270, 339_p323, 348_p1751, 329_p4446, 331_p2363, 331_p364 + re-clasificar el D 87)** — esa evidencia diseña la unidad (protocolo: sin plan B pre-armado) · B149 con la evidencia nueva 346_p965 · encolados M50 (evidencia masiva nueva) / M51 · CODEBOOK/Dataverse espera M43 · **M43 ÚLTIMA**.

**Prioridad H192 — B154 CERRADO (ciclo de dato, tabla 74→87) + diagnóstico B148 COMPLETO con fix A diseñado.** Flip-set 24/+45/0 pérdidas, contrato 1 TP (344_p1557 voting_pattern); ripple +10 zonas = 2 TP + 5 FP-B148 con constancia. Diagnóstico B148: dos causas raíz exactas en código (RE_HEADER_VOTO_DISIDENCIA sin tolerancia a guión/paréntesis; linea_es_header_sumario deja _en_sumario inerte), pool 217/398, adjudicación 34 casos = 15 sumario-atribución + 9 cuerpo-denso + 5 no-B148, firma_raw desacoplado 5/6 (excepción 346_p965). Candidata única para la próxima: **implementar B148 fix A (PROMPT_H193 armado: PoC flip-set a nivel línea → fix v29.0 → ciclo MAJOR con blind a re-verificar)** · después el residuo del pool decide · encolados M50/M51 nuevos · **M43 ÚLTIMA**.

**Prioridad H191 — B153 CERRADO (parser v28.0): set de jueces externalizado a dato + columna jueces_desconocidos viva.** Flip-set 35/+48/0 pérdidas; contrato verificado (0 flips decisión; 2 voting_pattern TP); ripple de frontera recuperó firmas enteras (1303/1305/2830/3221/3235). Candidatos para la próxima: **B154** (Müller + Leal-«M.» + adjudicar Aranguren/Irurzun del top de desconocidos — ahora es UNA FILA de CSV + mini-ciclo) · auditoría derivers M48 como fuente de unidades de materia (sin_ancla 1102 = la bolsa más grande) · CODEBOOK/Dataverse N=5894 · B148 (insumo _clase_linea_frontera listo) · B152 · **M43 ÚLTIMA**.

**Prioridad H190 — B147-1A CERRADO (parser v27.1): retroceso de frontera fina, cardinalidad 1A corregida 51→1866.** Mecanismo re-adjudicado sobre 8 testigos `.md` (el modelo H188 era doble-erróneo: en Pista 1 la carátula NO se absorbe — cuelga el material pre-carátula del siguiente —; en Pistas 3/4 se absorbe carátula+sumario ENTERO por miss de token). Fix `retroceder_frontera` (etapas A/B, guards firma-versales/header-voto/nombre-propio/continuación-de-wrap, todo reuso de detectores existentes) sobre los fines de Pistas 1/3/4; editorial/firma_actual/fallback intactos. FRENO intermedio v27.0 adjudicado (fragmento de firma wrapeada «LORENZETTI.» fuera de `JUECES_CONOCIDOS` → votos −42; guard v27.1 lo cierra y repara 329_p4506 de rebote). Ciclo sellado + regresión propia del PoC = 0 recortes. Candidatos para la próxima: **CODEBOOK + Dataverse a N=5894** (sigue pendiente de H189, ahora con zonas/wc nuevos) · B148 (firma sobre-extendida — la maquinaria `_clase_linea_frontera` de H190 es insumo directo) · B149 · leer gap Hotesur 348:18047-18076 (M46) · B152 · B153 (con la evidencia nueva de 329_p4506) · frente 1C con los 3 candidatos flageados · residuo B089-B096 · M44 · B146 · **M43 (re-κ) ÚLTIMA**.

**Prioridad H189 — arco fantasmas CERRADO (B147-fase-2 + B151 + M46): los 4 ausentes recuperados, N=5894.** Adjudicación completa de los 46 candidatos (43 FP), causa raíz del ancla degradada leída y fixeada en `construir_catalogo` (v1.04), suplemento editorial operativo para omisiones del índice oficial. Colaterales reparados: Tedesco/Parques/Décima descontaminados (F002 cerrado), Bergés 2218 (1→6), Chabán 2221 (quimera resuelta). Candidatos para la próxima: **actualización CODEBOOK + Dataverse a N=5894** (los dos ciclos sellados tocan el dataset publicado) · leer el gap Hotesur 348:18047-18076 → si confirma, fila nueva del suplemento (M46) · B152 (Figueiredo, decisión de schema sub-página) · B153 (conjueces — relevante para el eje de votos) · fixes de frontera fina B147-1A / B148 / B149 (de a uno, cada uno MAJOR con su ciclo) · residuo B089-B096 · M44 · B146 · **M43 (re-κ) ÚLTIMA**.

**Prioridad H169 — B136 CERRADO (`is_merit` de la originaria de fondo).** El eje de mérito SCDB ya incluye las originarias que resuelven el fondo: detector `es_de_fondo` en `clasificador_disposicion.py` v1.10, reusado por `parser.py` v23.0 (`is_merit`) y `es_revision_fondo` v0.6 (deriver) → ejes consistentes. 133 de-fondo; `is_merit` 2870→3003, `es_revision_fondo` 2816→2949; `[CLEAN]`; `--verify [CLEAN] 64`; commit `10f2c5c`. **Teed up, en orden:** (a) **κ ciego nuevo de `es_de_fondo`** sobre muestra de originarias — pre-requisito para republicar Dataverse; (b) **M35-④ + Dataverse** (doi:10.7910/DVN/TJTVKW): de-publicar el fósil `csjn_editorial_indice_partes.csv` + subir manifest, desbloqueado por B136 pero esperando el κ; (c) **B137 / H170** — audit de `clasificar_tipo_voto` (error silencioso D-por-fallback corpus-wide; `auditar_tipo_voto_D.py`); (d) **2ª pasada de-fondo apelados** (~80 «hacer lugar a la demanda» hoy en `no_revision_demanda` + ruteo de negación «no hacer lugar»→reject); (e) lecturas doctrinales: par impugnación tributaria originaria (330_p2478/330_p1927), 3 intimaciones estructurales (330_p111/343_p1704/345_p1498) + 331_p1622 (por_ello roto); (f) FPs de `is_originaria` (330_p520/331_p2119/341_p536/343_p38/344_p2543/345_p61); (g) auditoría deshif global (regex del parser que no pasan por `_unhyphenate`/`norm`). 335-336 siguen excluidos.

**Prioridad H154 — M29 capa 1 (partes desde el epílogo) CERRADA.** El Eje B (recurrente/recurrido = petitioner SCDB) ya se deriva del epílogo editorial: `extraer_epilogos.py` v0.2 + `derivar_partes.py` v0.2 (NUEVOS, capa-deriver, parser intacto) → `csjn_casos_epilogo.csv` (5697 1:1) + `csjn_casos_partes.csv` (recurrente_ok **3633 = 63,8% fallos / 84% epílogos**, con rol). Manifest a 10 canónicos (v1.7), re-sello esperado [CLEAN] 65. **Teed up para H155, en orden:** (a) **frente 2 — formato viejo** (~365 epílogos `Nombre del actor:`/`Parte demandada:` que listan partes sin marcar el recurrente → 2ª gramática, la de mayor ganancia; primero verificar si traen marca de recurso más abajo que el flexible no agarra, o si solo listan partes); (b) **frente 3 — arrastre de zona** (~103, tocaría parser/re-golden, evaluar ROI, cf. B117); (c) **¿`epilogo`/`partes` en el CODEBOOK y refresh de Dataverse?** (decisión separada); (d) **B130/reenvia** (coding manual, pausado); (e) **M25 detector de texto** de las 7 inversiones de rol (ahora con el rol procesal disponible). El gold de M25 NO se tocó en M29 (decisión: no acumular incertidumbres). 335-336 siguen excluidos.

**Prioridad H152 — documentación de repo + higiene + leftover H148/H149 CERRADOS.** 6 READMEs por directorio colocados; κ promovido a `scripts/validacion/` (demo en disco idéntica, parte 0,784); `.gitignore` reescrito (intermedios conservados, forense/`docs` fuera del tracking). **Leftover H148/H149 SALDADO:** `clasificador_causa.py` v0.4→v0.5 (M27 `INTERPOSICION_INCORRECTA` §1.2.2 reordenado al final de la cola = solo drena SIN_CAUSAL + H151 recall-gap `remite-dictamen(disp)`), `recursos.csv` re-derivado, `_manifest.json` re-sellado `--verify [CLEAN] 63` (reorden empíricamente nulo, `INTERPOSICION` en 2). **Teed up para H153, en orden:** (a) **reescritura del CODEBOOK** (sigue v1.3/`outcome` legacy → ejes M26 como variables + crosswalk SCDB contra nombres en español + tabla κ desintercalada reemplazando accuracy M19 + bump de versión); (b) **refresh de Dataverse** (publicado pre-M26, `doi:10.7910/DVN/TJTVKW`); (c) **B130/reenvia** (codear 42 del universo de reversión leyendo `scripts/validacion/reenvia_42.md` → recomputar → reportable sobre ~113); (d) `auditar_fallo.py` carve-out (tool vs `validacion/`). 335-336 siguen excluidos.

**Prioridad H111 — B114 CERRADO (`tribunal_origen` normalizado).** El pre-requisito del Frente B/materia está saldado: `find_tribunal_origen` v12 recupera el nombre completo del tribunal (1129 celdas), el corte de línea del OCR ya no fragmenta el campo, y el lookup tribunal→fuero es viable (colapso a fuero demostrado en el PoC). De paso se saneó el harness: la escritura de CSV es LF determinística (`lineterminator="\n"`), el contrato de regresión vuelve a ser estable. **Próximo natural: Frente B/materia capa 1** — lookup tribunal→fuero→materia sobre la columna ya limpia; cerrar el vocabulario controlado de materias (validar contra Anuario H083) ANTES de extraer; medir cobertura; después capas 2 (provinciales/normas, el bolsón otro/provincial≈1348) y 3 (originaria). Otros candidatos sin cambio: parcial-280 (ítem 3); B104 (running-heads OCR mid-palabra); 343_p1987 (FP `es_queja`, causa propia); M19 inter-coder kappa + sección Reliability del CODEBOOK; sync CODEBOOK v1.3 + Dataverse (v18.15 publicado → v18.24 actual). 335-336 excluidos hasta fuente confiable.

**Prioridad H110 — arco B115/B116 CERRADO (familia B009 saldada en 331-334).** Tanto el lado-índice (B115, `construir_catalogo`) como el lado-cuerpo (B116, `detectar_paginas`) están cerrados; los 331-334 quedan localizados limpio y el baseline re-sellado. Candidatos para la próxima: Frente B/materia (ítem 1) con su pre-requisito B114 (tribunal_origen fragmentado por OCR); parcial-280 (ítem 3); B104 (running-heads OCR mid-palabra); diagnóstico de 343_p1987 (FP de `es_queja` con causa propia, no era B116); cierre de M19 (inter-coder kappa + sección Reliability del CODEBOOK); actualización del Dataverse (v18.15 publicado → actual) y publicación del CODEBOOK v1.3. 335-336 siguen excluidos hasta tener fuente confiable/legible.

1. **Variable `materia` (inferida desde tribunal_origen).** Normalizar
   tribunal_origen (limpiar OCR, unificar variantes provinciales), mapear a
   materia por keywords. ~1454 sin_marcador. Habilita análisis temático.
2. **B090 — Tier 5 dispositivo embebido.** 33 sin_dispositivo con firma. PoC pendiente.
3. **Recalibrar `is_originaria` (art.117) / `inadmisible_280` (art.280) / art.4.**
   Regexes dependían de considerando_text con editorial pre-B010; recalibrar
   contra texto limpio. Toca variables centrales de las hipótesis.
   **(H088, relevado):** `is_originaria` descartada por marginal a la tesis
   (166 `outcome=originaria`, ~1%; 58 con `is_originaria=0` quedan como testigos
   si alguna vez se retoma, pero no toca H1–H5). `inadmisible_280` SÍ toca H1
   (gestión del docket) pero la recalibración no es trivial: la mención de
   art.280 en el texto está contaminada (montos tipo `$ 277.280`, fojas, citas
   de Fallos t.280) y, sobre todo, hay casos de **280 parcial** —el 280 voltea
   algunas pretensiones y el caso sigue resolviéndose al fondo (`330_p2146`,
   `340_p1280`)—. Antes de recalibrar regex hay que decidir taxonómicamente si
   un 280 parcial cuenta como `inadmisible_280`. Es sesión de diseño, no patch.
   **(H090, frontera cuantificada):** los casos con `art.280` en el considerando
   pero outcome merit son **70** — 28 con 'parcial' explícito en el dispositivo
   ("se hace lugar parcialmente a la queja y al REF": concede parte + 280 al
   resto, el mixto genuino) + 42 sin 'parcial'. Dentro de los 42, `art.280` es
   **polisémico**: varios refieren al 2º/último párrafo (memorial/traslado), no
   al rechazo discrecional del 1er párrafo → mencionar 280 ≠ rechazo por 280; la
   detección por mención cruda sobrecontaría. El short-circuit de merit del
   dispositivo mantiene a los 70 bien como merit (no contamina el outcome).
   Decisión de fondo: el 280 opera a nivel **agravio**, no caso, y la columna
   `outcome` (case-level) no puede representar gatekeeping parcial. Extractor de
   la frontera: `scripts/diagnostico/H090/extraer_por_outcome.py` (filtro
   `--considerando-regex` + `--exclude-outcome`).
   **(H092):** el campo `causa_inadmisibilidad` (gate, nivel caso) ya está
   implementado (ver ítem 6). Los 70 de la frontera quedan con `causa=""`
   porque llegaron al fondo (el short-circuit de merit los mantiene como merit).
   Lo que queda pendiente del 280 parcial es una columna
   `causa_inadmisibilidad_parcial` que anote el 280 a nivel agravio sin tocar el
   `outcome` ni la columna terminal — DIFERIDA.
4. **sin_firma residual (16 casos pre-335)** — auditar residuo.
5. **Análisis para hipótesis:** H2 red de citas, secretaría letrada, expansión H3, dashboard.
6. **Diseño taxonómico: outcome como par gate+action.** **(H090, mitad HECHA):**
   R2 cerró la parte "dedup" — la lógica 280/ac4 estaba duplicada entre
   `classify_outcome` (dispositivo no-merit) y un bloque inline de
   `procesar_archivo` (`sin_dispositivo`); ahora `classify_outcome` es la sede
   única (maneja `por_ello_text` vacío con base `sin_dispositivo`). check_regresion
   [CLEAN] 0-delta, parser v18.09. Pendiente la mitad de fondo: modelar el outcome
   como par gate+action explícito (separar admisibilidad de mérito), que conecta
   con el ítem 3 (el 280 a nivel agravio).
   **(H092, mitad de fondo HECHA):** campo nuevo `causa_inadmisibilidad` (nivel
   caso, ADITIVO, no relabel del outcome de mérito). Vocabulario controlado de la
   Corte; la causal se ata al recurso decidido. Emite 5 nativas (derivadas del
   `outcome`) + 4 de cola validadas a mano (sent. definitiva, fuera de término,
   fundamentación autónoma, depósito previo) + residual bipartido
   (`INADMISIBLE_REMITE_DICTAMEN` / `INADMISIBLE_SIN_CAUSAL_EXPLICITA`). `otro`
   queda `""` salvo causal explícita. Invariante `causa != "" ⇔ gatekeeping`
   (0 fugas de mérito/otro). Hecho también: rename `MERIT_OUTCOMES`→
   `OUTCOMES_NO_FALLBACK_280` en `classify_outcome` (cosmético). PoC en
   `scripts/diagnostico/H092/sub_gate.py`. parser v18.11, commit ee0a62d,
   re-golden consciente de casos. **Pendiente del ítem:** validar la cola contra
   `.md` reales (eyeball + recall); habilitar las candidatas de cola
   (`SALTO_DE_INSTANCIA`, `FALTA_DENEGACION_REX`, `FALTA_RELACION_DIRECTA`,
   `FALTA_INTRODUCCION_OPORTUNA_CF`, `TRIBUNAL_SUPERIOR_CAUSA`) tras validación;
   reclasificación de `is_merit` (rechaza/competencia/originaria → merit) como
   cambio de comportamiento aparte.

*Pendientes del módulo `estadisticas/` (H083, frente analítico, fuera del pipeline):*
- **Taxonomía oficial de inadmisibilidad de la Corte (vocabulario controlado para el
  campo gate, ítems 3 y 6).** Archivo:
  `estadisticas/output_tableau/resueltos_2025/Recursos_según_cumplimiento_de_requisitos__causa_inad.csv`
  (hermanas: `__causa_inad_3.csv` con porcentajes; `__tipo_des_causas.csv` con el split
  admisible/inadmisible por tipo de recurso). NO son solo 280 + ac4: son ~22 causales.
  Conteos de la fila `%all%` (docket completo 2025, NO joineable caso a caso con nuestro
  corpus publicado — sirven como **vocabulario** y como **techo de validación** por
  causal cuando parseemos nuestro 2025: perforar el techo = bug):

  | causal (lengua de la Corte) | n 2025 |
  |---|---|
  | ART. 280 CPCCN | 12.546 |
  | ACORDADA 4/2007 | 4.549 |
  | FALTA DE SENTENCIA DEFINITIVA | 1.193 |
  | FALTA DE FUNDAMENTACIÓN | 590 |
  | DEPÓSITO PREVIO | 467 |
  | CUESTIÓN ABSTRACTA | 411 |
  | DESISTIMIENTO | 385 |
  | FUERA DE TÉRMINO | 287 |
  | FALTA DENEGACIÓN DEL REC. EXTRAORDINARIO | 144 |
  | CADUCIDAD DE LA INSTANCIA | 92 |
  | SALTO DE INSTANCIA | 29 |
  | AUTO DE CONCESIÓN (art. 257) | 25 |
  | FALTA DE FIRMA | 23 |
  | OTRAS CAUSALES | 21 |
  | PROCEDIMIENTO | 18 |
  | TRASLADO (art. 257) | 17 |
  | SIN FÓRMULA | 12 |
  | N/C | 9 |
  | TRIBUNAL SUPERIOR DE LA CAUSA | 9 |
  | MAL PRESENTADO | 9 |
  | PRESENTACIONES VARIAS | 5 |
  | FALTA DE INTRODUCCIÓN OPORTUNA DE LA CUESTIÓN FEDERAL | 2 |
  | FALTA DE RELACIÓN DIRECTA | 1 |

  Total inadmisibles 20.823 / 24.545 resueltos (84,8% del docket); 280+ac4 = 82% de los
  inadmisibles, cola larga el resto. Hoy el parser resuelve limpio 5 (280, ac4, abstracto,
  desistimiento, caducidad); la cola (falta de sentencia definitiva, falta de fundamentación,
  depósito previo, fuera de término, falta de denegación del REX…) cae a `desestima` genérico
  (541 casos) o `inadmisible`/`otro` → blanco de sub-clasificación del campo gate. Salvedad:
  verificar desfase tomo/año-calendario antes de usar el techo como cota dura.
- **Correr el extractor de los 4 tableros completo.** `export_tableau_playwright.py` quedó
  armado para ingresos/resueltos × 2024/2025 pero solo se corrió resueltos 2025. Un comando.
- **Procesar el tab voto × materia** (`Hoja 66 (2)`, ya bajado en resueltos 2025): confirma
  por materia el hallazgo del 280 de Lorenzetti.
- **Etiquetar por secretaría las capturas del cruce voto×juez.** El capturador pasivo bajó
  16 capturas filtradas pero el `filtersJson` de la respuesta no expone qué secretaría estaba
  seleccionada (los `tuples` vienen con `s:false`); falta cruzar por totales o por orden de
  clic para asignar nombre a cada captura. Tarea acotada, no cerrada en H083.
- **Limitación estructural del motor de filtros por API:** lanzar `categorical-filter` desde
  Python da 410 (sesión consumida); solo funciona el clic real en la UI capturado pasivamente.
  El capturador pasivo (`capturador_pasivo.py`) fue el camino que funcionó; el motor automático
  (`motor_voto_x_secretaria.py`) quedó descartado. Ambos scripts se borraron en limpieza H083.

*Al desparquear 335/336: incorporar ruta 336 (construir_catalogo v1.01, validada)
+ re-escaneo de páginas de cierre del papel para firmas/fechas (worklist listo).*


### Referencia: taxonomía oficial CSJN (Anuario Estadístico 2025)

Fuente: Informe sobre Anuario Estadístico 2025, Oficina de Estadísticas,
CSJN. Analizado en H077 para alinear la taxonomía del parser con las
categorías institucionales. Las tablas cubren el período 2025; nuestro
corpus es 2006–2011 (tomos 329–349) pero la estructura clasificatoria
es estable.

**Sentido de la resolución (recursos admitidos, 3722 casos 2025):**
Revoca 51.61%, **Deja sin efecto 36.32%**, Confirma 9.73%, Revoca
parcialmente 1.02%, otros 1.32% (declara competencia, rechaza,
desestima, nulidad, declara inexistencia, declara inoficioso, declara
improcedente, modifica, rechaza la demanda). → "Deja sin efecto" es
categoría separada de "Revoca". **Implementado H079:** 87 casos
como outcome `deja_sin_efecto`.

**Causales de inadmisibilidad (20823 recursos inadmitidos 2025):**
Art. 280 CPCCN 60.25%, Acordada 4/2007 21.85%, falta sentencia
definitiva 5.73%, falta fundamentación 2.83%, depósito previo 2.24%,
cuestión abstracta 1.97%, desistimiento 1.85%, fuera de término 1.38%,
falta denegación REF, caducidad instancia, salto de instancia, falta
firma, otras. → Nuestro parser distingue 280 y ac4. Subdivisión
adicional de baja prioridad.

**Cuestiones federales (recursos admitidos, 3767 cuestiones 2025):**
Art. 14 ley 48: 67.29% (cuestión federal propiamente dicha — conflicto
norma local vs. Constitución/ley federal). Sentencia arbitraria: 32.71%
(doctrina pretoriana — sentencia sin fundamentos válidos, omisión prueba
decisiva, valoración absurda, exceso ritual, auto-contradicción).
74.92% de arbitrariedades se originan en la Cámara Nacional de
Apelaciones del Trabajo. → **Implementado H078:** `tipo_cuestion_federal`
(arbitrariedad / cuestion_federal / mixto). Detección primaria en sumario
editorial (headers Secretaría de Jurisprudencia), fallback a considerando_text.
2843/5669 (50.1%) detectados.

**Vía de acceso recursiva (56614 recursos ingresados 2025):**
Queja REF denegado 77.9%, REF concedido 21.61%, queja recurso
ordinario denegado 0.35%, salto de instancia 0.09%, recurso ordinario
0.06%. → **Implementado H078:** `es_queja` (bool) + `queja_resultado`
(12 categorías). 1993/5669 fallos (35.2%). Sinónimos: queja / recurso
de hecho / presentación directa.

**Materia (por secretaría de radicación, 26524 resueltos 2025):**
Previsional 54.06%, Penal 11.84%, Laboral 11.35%, Penal Especial
5.68%, Contencioso-Administrativo 4.68%, Civil y Comercial 4.46%,
Consumo 3.93%, Tributario/Aduanero/Bancario 3.34%, Juicios Originarios
0.33%, Juicios Ambientales 0.33%. → No tenemos secretaría. Inferible
desde `tribunal_origen` (Cám. Trabajo→laboral, CFSS→previsional, etc.)
tras normalización. También desde carátula: "ANSeS"→previsional,
"ART"→laboral.

**Tipos de votos (79928 votos emitidos 2025):**
Unanimidad 48.97%, voto conjunto 33.97%, voto propio 16.92%,
disidencia propia 0.11%, disidencia conjunta 0.03%, disidencia parcial
propia 0.001%. → Nuestro parser captura voting_pattern (unanime,
disidencia, segun_su_voto, mixed). "Voto conjunto" vs "voto propio"
requeriría análisis del texto de cada voto individual.

**Cruce voto × ministro 2025 (extraído del tablero en H083; conformación de ministros, sin conjueces):**
Total firmas por ministro ~26.380 (Rosatti, Lorenzetti, Rosenkrantz; García-Mansilla 208,
asunción tardía). Unanimidad casi idéntica entre los tres (~12.960). La bifurcación es el
dato: en el tramo no-unánime, Rosatti y Rosenkrantz votan en CONJUNTO (13.345 / 12.893),
Lorenzetti vota PROPIO (12.899, solo 513 conjunto). Reparto del voto propio total (13.486):
Lorenzetti 95.6%, Rosenkrantz 3.8%, Rosatti 0.5%, García-Mansilla 0.0%. → HALLAZGO: voto
propio de Lorenzetti (12.899) ≈ total art. 280 (12.546, de la tabla de causales). Las
capturas filtradas por secretaría muestran ese voto propio repartido transversalmente
(~10-11% en las secretarías grandes), no concentrado en previsional. Lectura: Lorenzetti
emite su versión individual de la desestimación 280 a lo largo de las materias, mientras
Rosatti y Rosenkrantz la suscriben en conjunto. Es diferencia de forma de suscripción sobre
un acto impersonal (280), no fragmentación doctrinaria. Para H1: la postura frente al
proyecto de secretaría es disposición estable del ministro, no asignación institucional.
Para H3: matiza a la baja la lectura de "proliferación de votos propios" (artefacto de cómo
un ministro suscribe el 280). CSV: `estadisticas/cruce_voto_x_ministro_2025.csv`.


### B052 — `detectar_caratula` del auditor: carátula partida entre catch_all y span carátula

**Componente:** auditor (cosmético — no afecta CSV).
**Origen:** sesión H030, inspección auditoría postfix_fase_f_v2, caso `346_p885`.
**Causa raíz (corregida en H031):** el refinador `refinar_inicio_por_titulo()`
ancló correctamente en la primera línea de la carátula de Wang. El problema
real es que `detectar_caratula()` del auditor toma solo la segunda mitad de
la carátula como carátula porque la primera quedó en el catch_all inicial
(zona de residuo del caso anterior). Cuando la carátula está partida en dos
o más líneas por salto de página, `prev_no_header` se pisa en cada iteración
y devuelve solo la línea más cercana al primer sumario.
**Diagnóstico / evidencia:** `346_p885` (Wang, Dingjian): catch_all inicial
contiene epílogo de Schenone + `WANG, DINGJIAN c/ EN - M INTERIOR OP y V – DNM`.
El auditor detecta como carátula solo `s/ Recurso directo DNM`. Mismo patrón
en `329_p9` (carátula en 3 líneas) y `329_p5` (carátula con `V.`).
**Severidad:** cosmético. El dato correcto ya está en `nombres_indice` por
definición del índice editorial. No afecta `case_name_indice` del CSV ni
ningún campo analítico.
**Fix propuesto:** usar el primer token de `nombres_indice` como límite
dentro del catch_all anterior para identificar el inicio real de la carátula.
Dependiente de B054 (separar catch_all anterior del posterior por posición).
POC disponible en `scripts/auditoria/poc_b052v3.py` — 1 mejora, 0 regresiones
sobre 11 casos testigo.
**Estado del fix:** poc_validado. Pendiente integración con B054.
**Referencias:** H030, H031, commit `27bf3d5`.

---

### B053 — Parser reimplementa lógica de segmentación del auditor

**Componente:** parser / auditor.
**Origen:** sesión H030, observación durante auditoría postfix.
**Causa raíz:** `segmentar_bloque()` del auditor (carátula, sumarios,
dictamen, cuerpo_mayoria, firma, votos, disidencias) fue construida
iterativamente con inspección humana y produce segmentación más
confiable que la lógica paralela del parser productivo. El parser
reimplementa las mismas heurísticas de forma más cruda, sin el
refinamiento acumulado del auditor.
**Diagnóstico / evidencia:** comparación visual en auditorías H030 —
el auditor detecta correctamente secciones que el parser procesa
como ruido (epílogo en catch_all, carátulas partidas, dictamenes
embebidos).
**Impacto:** todos los campos analíticos del CSV (`wc_mayoria`,
`wc_votos`, `wc_considerando`, `firma_raw`, `dictamen_presente`)
son menos confiables de lo que serían si el parser consumiera
`segmentar_bloque()`.
**Estado de verificación:** confirmado_caso_testigo.
**Fix propuesto:** refactorizar `procesar_archivo` para que llame a
`segmentar_bloque()` del auditor como fuente de segmentación, en lugar
de reimplementar. Requiere mover `segmentar_bloque()` a un módulo
compartido (`scripts/pipeline/segmentador.py`) e importarlo desde
ambos. Cambio arquitectónico — requiere planificación cuidadosa y
validación exhaustiva.
**Estado del fix:** no diseñado.
**Referencias:** H030.

---

### B054 — Epílogo post-firma no tipificado (catch_all)

**Componente:** parser / auditor.
**Origen:** sesión H030, observación durante auditoría postfix.
**Causa raíz:** el bloque post-firma de cada fallo contiene información
analíticamente valiosa (representación letrada de cada parte, tribunal
de origen, tribunales intervinientes) que hoy cae en `catch_all` porque
ni el parser ni el auditor lo tipifican como span propio.
**Diagnóstico / evidencia:** casos Buttice (329_p5368) y Andreani
(329_p1301) auditados en H030 — el catch_all final tiene estructura
consistente y delimitable.
**Señal de inicio:** primera línea post-firma que matchea
`Recurso .* interpuesto por` | `Traslado contestado por` |
`Nombre de la actora` | `Nombre del actor`.
**Señal de fin:** carátula del caso siguiente o fin de bloque.
**Impacto:** tribunal de origen hoy se extrae desde el cuerpo del fallo
(menos confiable); desde el epílogo sería más preciso. Representación
letrada no se extrae en absoluto — datos para análisis de litigantes
frecuentes.
**Estado de verificación:** confirmado_caso_testigo.
**Validador propuesto:** M06 (verificar persistencia editorial de la
gramática del epílogo sobre corpus completo) antes de implementar.
**Estado del fix:** no diseñado.
**Referencias:** H030, M06.

---

### VIS001 — Clasificación robusta de catch_all_inicio en auditar_fallo
**Componente:** auditor (`auditar_fallo.py`).
**Origen:** sesión H032.
**Causa raíz:** el primer `catch_all` de cada caso es residuo del caso
anterior (epílogo arrastrado, firma del fallo previo). Hoy se distingue
en el visor por posición (termina antes del primer span semántico), pero
esta heurística falla cuando hay una firma arrastrada al inicio del bloque
que el parser detecta como span semántico, o cuando `caratula_rel` es
None (casos sin carátula detectada).
**Solución de fondo:** implementar la clasificación en `auditar_fallo.py`
usando `caratula_rel` como referencia principal, con fallback al primer
span semántico, y emitir tipos explícitos `catch_all_inicio` /
`catch_all_fin` en lugar de `catch_all` genérico. Requiere análisis
cuidadoso de casos con dos fallos cortos en la misma página y casos
con firma arrastrada al inicio del bloque.
**Estado de verificación:** identificado, no verificado exhaustivamente.
**Estado del fix:** no diseñado. Workaround activo en visor (posicional).
**Referencias:** H031 (B054), H032.
---
### VIS002 — Tipificación de epílogo como span propio en auditar_fallo
**Componente:** auditor / parser.
**Origen:** sesión H032 (referenciado desde B054).
**Nota:** este ítem complementa B054. La clasificación `catch_all_fin`
como `epilogo` requiere primero resolver VIS001 (distinguir inicio/fin
de forma robusta). Una vez resuelto VIS001, el `catch_all_fin` con señal
`Recurso .* interpuesto por` puede tipificarse como `epilogo`.
**Estado del fix:** bloqueado por VIS001.
**Referencias:** B054, H032.
---
### VIS003 — Soporte de rango en --pagina de auditar_fallo
**Componente:** auditor (`auditar_fallo.py`), CLI.
**Origen:** sesión H032.
**Causa raíz:** `--pagina` solo acepta lista comma-separated. Para
auditar casos consecutivos hay que conocer las páginas válidas de
antemano. Un rango `344-354` debería resolver automáticamente qué
páginas de inicio existen en ese intervalo según el catálogo.
**Fix propuesto:** en `_parse_paginas()`, detectar tokens con `-`,
splitear en inicio/fin, filtrar contra `fallos_localizados.csv` las
páginas válidas en ese rango. Sin cambios de lógica de auditoría.
**Estado del fix:** no diseñado.
**Referencias:** H032.
---
### VIS004 — Headers de página embebidos en contenido de spans (visor)
**Componente:** visor (`visor_auditoria.py`).
**Origen:** sesión H032.
**Causa raíz:** el parser deja líneas de `header_pagina` dentro del
texto de los spans semánticos (sumarios, cuerpos, votos). El visor
los filtra con `_limpiar_headers_embebidos()` pero el filtro es
heurístico (número de página, "FALLOS DE LA CORTE SUPREMA",
"DE JUSTICIA DE LA NACIÓN"). Si aparecen variantes editoriales
no contempladas en el regex, pasan sin filtrar.
**Impacto en tesis:** leve inflación de `wc_considerando` y
`wc_votos`. No afecta firma ni carátula.
**Fix de fondo:** resolver en el parser, no en el visor.
**Estado del fix:** workaround activo en visor. Fix de fondo
bloqueado por M08 (refactorización arquitectónica).
**Referencias:** H032, M08.
---
### B055 — Firma multilinea truncada (nombre partido por salto de línea)
**Componente:** parser.
**Origen:** sesión H032, auditoría de muestra de 80 casos. Revisado H033, H034, H042.
**Causa raíz:** `collect_firma_lines` tenía dos problemas: (1) `max_lines=40`
se agotaba antes de llegar a la firma cuando el dispositivo era largo;
(2) no tenía guarda de continuación post-started, recolectando texto
editorial post-firma (secretarios, carátulas, abogados) como parte de
la firma. Resultado: Tipo 1 (firma contaminada, 189 casos) y Tipo 2
(firma truncada mid-nombre, 48 casos), total 237 en CSV post-H041.
**Fix aplicado (H042, commit `e258f66`):**
- Eliminar `max_lines=40`, usar `len(bloque)` como techo.
- Guarda de continuación: `_RE_FIRMA_COMPLETA` (regex de apellidos
  conocidos + calificador opcional + punto) sobre texto acumulado.
  Cuando el texto acumulado termina en apellido conocido + punto,
  la firma podría estar completa → guarda estricta (`es_continuacion_firma`).
  Si no termina en apellido conocido (mid-nombre, abreviatura tipo "M."),
  seguir recolectando con solo breaks estructurales.
- Tolerancia a 1 línea vacía intercalada con lookahead.
**Resultado:** 1262 mejoras (1087 firma limpia, 159 firma con punto, 16
más jueces), 0 regresiones reales (31 falsas: prod inflado por abogados
con apellido de juez, headers de disidencia comidos, carátulas). Desconocidos:
"Ricardo Luis" 196→7, "Juan Carlos" 64→0, "CARMEN M." 52→6.
**Estado del fix:** **cerrado** (commiteado H042).
**Residuos conocidos:** 7+4 "Ricardo Luis"/"RICARDO LUIS" y 6 "CARMEN M."
aún truncados (línea anterior no termina en apellido reconocido por
`_RE_FIRMA_COMPLETA`). 45 "Estado Nacional" y 21 "Fisco Nacional" como
desconocidos indican firma_raw con texto post-firma residual.
**Referencias:** H032, H033, H034, H042, B013.
---
### B056 — Apertura de mayoría no detectada cuando hay residuo antes de "FALLO DE LA CORTE SUPREMA"
**Componente:** parser / auditor.
**Origen:** sesión H032, análisis de `344_p1695`.
**Causa raíz:** cuando el bloque comienza con residuo del caso
anterior (catch_all_inicio), `detectar_apertura_mayoria` no
encuentra "FALLO DE LA CORTE SUPREMA" / "Vistos los autos" en la
posición esperada porque el rango de búsqueda queda contaminado
por los spans previos o porque el residuo desplaza la posición
relativa del indicador.
**Diagnóstico / evidencia:** `344_p1695` (Corvalán c/ Intercórdoba):
el parser CSV tiene firma correcta (5 jueces, disidencia), pero el
auditor no detecta cuerpo_mayoria ni firma. El bug es del auditor,
no afecta el CSV productivo en este caso.
**Impacto en auditor:** cuerpo_mayoria y firma caen en catch_all,
dificultando la inspección visual. No confirmado impacto en CSV.
**Estado de verificación:** confirmado_caso_testigo (auditor).
**Estado del fix:** no diseñado. Requiere análisis de
`detectar_apertura_mayoria()` en auditar_fallo.py.
**Referencias:** H032, B057.
---
### B057 — Dictamen consume "FALLO DE LA CORTE SUPREMA" y cuerpo de mayoría cae en catch_all
**Componente:** parser / auditor.
**Origen:** sesión H032, análisis de `333_p1257`.
**Causa raíz:** cuando el dictamen es largo y termina con la firma
de la Procuradora justo antes de "FALLO DE LA CORTE SUPREMA",
el span del dictamen incluye esa línea. `detectar_apertura_mayoria`
busca después del dictamen y no encuentra nada — el cuerpo ya fue
consumido. Resultado: cuerpo_mayoria cae en catch_all como dos
spans separados ("Vistos los autos" y "Considerando").
**Diagnóstico / evidencia:** `333_p1257` (El Trébol S.A.): dictamen
(18880–19064, 185 líneas) incluye "FALLO DE LA CORTE SUPREMA" y
"Buenos Aires, 3 de agosto de 2010". Catch_all tiene "Vistos los
autos" (19065–19069) y "Considerando" (19073–19083).
**Impacto:** wc_mayoria=0, cuerpo del fallo no extraído, datos de
votación potencialmente incorrectos.
**Estado de verificación:** confirmado_caso_testigo.
**Fix propuesto:** en `detectar_dictamen()`, establecer como límite
fin del dictamen la línea inmediatamente anterior a "FALLO DE LA
CORTE SUPREMA" cuando este patrón aparece dentro del bloque del
dictamen. Requiere validación con M06 antes de implementar.
**Estado del fix:** no diseñado.
**Referencias:** H032, B056.
---
### B058 — Pérdida de símbolo de grado (°) en numeración de considerandos
**Componente:** visor / parser (encoding).
**Origen:** sesión H032, caso testigo `329_p3546`.
**Causa raíz:** el símbolo `°` en numeración ordinal (`1°`, `2°`)
parece perderse en algún punto del pipeline, dejando solo el número.
El filtro `_limpiar_headers_embebidos()` del visor tiene un regex
`\d{1,4}` que podría estar eliminando líneas que son solo un número
si el `°` ya se perdió antes. Requiere verificación contra el MD
original y el PDF para determinar si el problema está en el corpus,
el parser o el visor.
**Diagnóstico / evidencia:** caso `329_p3546`, considerandos
aparecen como `1` en lugar de `1°` en la vista del visor.
**Impacto:** leve — cosmético en el visor, posible inflación mínima
de wc si líneas de numeración se pierden.
**Estado de verificación:** identificado, pendiente comparación
MD original vs PDF.
**Estado del fix:** no diseñado. Primera acción: ajustar regex de
`_limpiar_headers_embebidos` de `\d{1,4}` a `\d{3,4}` para no
eliminar números de 1-2 dígitos que podrían ser numeración de
considerandos.
**Referencias:** H032.
---
### B061 — RE_DISID_HDR / RE_VOTO_HDR no matchean headers multi-línea
**Componente:** parser.
**Origen:** sesión H042, auditoría de regresiones B055.
**Causa raíz:** `RE_DISID_HDR` requiere `^Disidencia\s+...Señor` en la
misma línea. En el MD los headers están frecuentemente partidos:
```
DISIDENCIA PARCIAL DEL
SEÑOR MINISTRO DOCTOR DON CARLOS S. FAYT
```
"DISIDENCIA PARCIAL DEL" solo no matchea → el break en `collect_firma_lines`
no se activa. Idem para `RE_VOTO_HDR` con "Voto del Señor\nMinistro...".
**Impacto:** bajo post-B055 (la guarda de texto acumulado cubre estos
casos como segunda línea de defensa). Sin la guarda, el parser comería
el header y el texto de la disidencia/voto como parte de firma_raw.
**Fix propuesto:** comparar heurísticas con el auditor (`auditar_fallo.py`).
Posible: matchear solo "^Disidencia" o "^Voto del?" sin exigir "Señor"
en la misma línea.
**Estado de verificación:** confirmado_en_auditoria (múltiples casos en H042).
**Estado del fix:** no diseñado.
**Referencias:** H042.
---
### B062 — Nombre de juez en texto de dispositivo activa started=True
**Componente:** parser (`collect_firma_lines`).
**Origen:** sesión H042, caso testigo `347_p520`.
**Causa raíz:** `collect_firma_lines` busca el primer match de
`JUECES_CONOCIDOS` después de `por_ello_idx` para activar `started=True`.
Cuando el texto del dispositivo menciona a un juez por nombre completo
(ej: "Aceptar la excusación formulada por el señor Presidente de la
Corte Suprema de Justicia de la Nación, Doctor Don Horacio Rosatti"),
`started` se activa prematuramente. La guarda corta en la siguiente
línea que no parece firma → firma_raw = "Horacio Rosatti." con nj=1.
La firma real (líneas 20543-20544, 3 jueces) nunca se alcanza.
**Impacto:** bajo (1 caso confirmado: `347_p520`, nj 4→1).
**Fix propuesto:** en `collect_firma_lines`, no activar `started` si la
línea está en medio de una oración (verificar que la línea sea corta,
tenga dash, o esté precedida por línea vacía o fin de dispositivo).
**Estado de verificación:** confirmado_caso_testigo.
**Estado del fix:** no diseñado.
**Referencias:** H042.
---
### B065 — Validación cruzada firma↔votos (calificador sin bloque)
**Componente:** parser (validación).
**Origen:** sesión H042, observación durante auditoría.
**Causa raíz:** cuando `firma_raw` contiene "(en disidencia)" o
"(según su voto)", debería existir un bloque correspondiente
"DISIDENCIA DE..." o "Voto del..." en el caso. Si no existe, la
firma puede haber sido capturada del lugar equivocado (ej: firma
de disidencia tomada como firma de mayoría).
**Impacto:** no cuantificado. Señal de diagnóstico, no bug funcional.
**Fix propuesto:** agregar validación post-parseo que cruce calificadores
en firma con votos detectados. Loguear warnings.
**Estado del fix:** no diseñado.
**Validación parcial H054:** cruce de `n_jueces` (csjn_casos.csv) vs
`count(*)` por caso (csjn_casos_votos.csv): 0 discrepancias sobre
5668 fallos. La dimensión n_jueces↔n_votos está validada. La dimensión
calificador↔bloque_voto sigue pendiente.
**Referencias:** H042, H054.

(ya incluido en la primera parte de H032 — no agregar nueva entrada)

---
### B069 — detectar_fin_real Pista 1 trunca por tokens comunes

**Componente:** parser (`detectar_fin_real`, Pista 1).
**Origen:** H045, diagnóstico de sin_firma vía visor explorador + PoC.
**Casos testigo:** 346_p1180 (token "Fisco", cortó 411 líneas),
346_p1257 (token "Fundación", cortó 399 líneas), 346_p1419 (token
"Banco", cortó 92 líneas).
**Síntoma:** `status_fin=fin_dentro_bloque` + `pista_fin=caratula_
siguiente`. Bloques largos truncados centenares de líneas antes de
firma y dispositivo.
**Causa raíz:** Pista 1 busca `primer_token_siguiente` (primer token
de ≥5 chars de la carátula del caso siguiente) **hacia atrás** desde
`linea_fin_catalogo`. Palabras comunes en derecho ("Fisco", "Banco",
"Fundación", "Estado", "Provincia") matchean en citas, cuerpo
argumentativo y dictámenes → corte falso.
**Impacto cuantificado (PoC v2 H045):** 201 de 422 sin_firma (47.6%)
tienen motivo `sin_firma_post_fallo` — la firma no está en el bloque
porque Pista 1 lo truncó antes. **Causa raíz principal de sin_firma.**
**Fix propuesto:** Reforzar Pista 1. Opciones:
  (a) Exigir más de un token coincidente.
  (b) Largo mínimo mayor para el token.
  (c) Validar que el match esté en zona de sumario (headers ALL CAPS
      cortos, no texto corriente).
  (d) Combinar con firma como contra-señal: si hay firma detectada
      DESPUÉS del punto de corte candidato, el corte es falso.
**Prioridad:** ALTA — mayor impacto potencial que cualquier otro fix.
**Estado:** **CERRADO H046.** Eliminada búsqueda atrás de Pista 1 en
`detectar_fin_real()`. 277 mejoras, 4 regresiones aceptadas (330_p747,
330_p4071, 331_p548, 348_p1519). sin_firma 406→148. Cobertura firma
92.9%→97.4%. Votos 25603→26959.
**Referencias:** H045, H046. PoC: `scripts/auditoria/B069/poc_b069_v3.py`.

---
### A001 — Firma depende de dispositivo (hallazgo arquitectónico)

**Componente:** parser (`procesar_archivo`, flujo principal).
**Origen:** H045, análisis del flujo + PoC firma independiente.
**Síntoma:** Si `por_ello_idx is None`, `collect_firma_lines()` nunca
se ejecuta → `firma_raw = ""` → `sin_firma`, aunque la firma exista
en el bloque.
**Causa raíz:** Flujo lineal `apertura → considerando → dispositivo
→ firma` sin fallback inverso. Falla en un eslabón → cascada.
Dependencia circular: el parser YA usa `linea_es_firma_de_juez()`
como validación de candidatos de dispositivo (línea ~1776), pero
después solo busca firma a partir de `por_ello_idx`.
**Impacto cuantificado (PoC v2 H045):** 43 de 422 sin_firma (10.2%)
son recuperables buscando firma inversamente con guardas
(post-zona-fallo, span≥20, excluyendo sumarios).
**PoC:** `scripts/auditoria/poc_firma_independiente_v2.py`.
42 unánime + 1 según_su_voto. Tasa cero de falsos positivos con
guardas v2 (zona de fallo obligatoria + span mínimo).
**Fix aplicado (H047):** Fallback post-dispositivo en `procesar_archivo`:
si `firma_parsed["voting_pattern"] == "sin_firma"`, ejecuta
`buscar_firma_inversa()` desde fin de bloque hacia atrás. Guardas:
zona de fallo obligatoria (primera apertura/fecha/considerando),
span mínimo 20 líneas, filtro zona post-firma, retroceso máximo 80.
A001b: `_encontrar_zona_fallo` cambiada de ÚLTIMA a PRIMERA apertura
para evitar envenenamiento por marcadores del caso siguiente.
**Estado:** **CERRADO H047.** 34+1 mejoras, 0 regresiones.
sin_firma 148→114→113. Votos 26959→27103.
331_p548 (regresión B069) recuperada por A001.
**Referencias:** H045, H047. PoC: `scripts/auditoria/A001/poc_a001_v1.py`.

---
### B070 — Pista 1 forward matchea en texto corriente del caso actual

**Componente:** parser (`detectar_fin_real`, Pista 1 forward).
**Origen:** H048, inspección de 57 sin_firma_post_fallo.
**Casos testigo:** 329_p551 (token "Nación" matchea en dispositivo),
329_p1554 (token "Nación" matchea en "Código Procesal Civil y Comercial
de la Nación."), 329_p2829 (token "ANSeS" matchea en "ANSeS dedujo
recurso ordinario de apelación").
**Síntoma:** `status_fin=fin_extendido_pag_compartida` +
`pista_fin=caratula_siguiente`. Bloque truncado antes de la firma
porque Pista 1 forward encuentra el token del caso siguiente en el
texto corriente del caso actual.
**Causa raíz:** Pista 1 forward busca `primer_token_siguiente` desde
`lfc+1` hacia adelante. Tokens comunes en derecho ("Nación", "Provincia",
"Estado", "ANSeS", "Banco") matchean en dispositivos, considerandos y
citas de jurisprudencia del caso actual → corte antes de la firma.
Variante forward del mismo problema que B069 (que era backward).
**Impacto cuantificado:** 43 de 57 sin_firma_post_fallo (75.4%) tienen
la firma dentro de 20 líneas post-corte.
**Fix aplicado (H048):** `_es_texto_corriente()` valida que el match
de Pista 1 forward NO sea texto corriente. Condiciones (OR):
  (a) Línea empieza con minúscula (excepto "c/" y "s/").
  (b) Línea anterior significativa termina con word-split genuino
      (letra + guión, no puntuación + guión).
Si es texto corriente, skip y seguir buscando el próximo match.
6 versiones de PoC (v1 contra-señal firma → v6 texto corriente + tildes).
**Estado:** **CERRADO H048.** 37 mejoras, 0 regresiones.
sin_firma 113→76. Votos 27103→27303.
**Referencias:** H048. PoC: `scripts/auditoria/H048/poc_b070_v6.py`.

---
### B071 — Pista 1 no matchea carátulas ALL CAPS sin tildes

**Componente:** parser (`detectar_fin_real`, Pista 1).
**Origen:** H048, investigación de regresiones de B070 v4/v5.
**Causa raíz:** `primer_token_siguiente` proviene del catálogo con
tildes modernas ("Administración", "Martínez", "González") pero las
carátulas en el .md son ALL CAPS sin tildes ("ADMINISTRACION",
"MARTINEZ", "GONZALEZ"). El regex con `re.I` es case-insensitive
pero NO tilde-insensitive → no matchea.
**Impacto:** 19.4% de los tokens (1126/5819) tienen tilde. Antes de
B070 funcionaban por accidente (el token matcheaba en texto corriente
donde sí hay tildes). Con B070 los matches falsos se rechazan y la
carátula real nunca matchea.
**Fix aplicado (H048):** `_strip_accents()` normaliza tildes (á→a,
é→e, etc.) en el token y en cada línea antes del regex.
**Estado:** **CERRADO H048** (incluido en fix B070).
**Referencias:** H048. Integrado en `poc_b070_v6.py`.

---
### B072 — Conjueces faltantes en JUECES_CONOCIDOS

**Componente:** parser (JUECES_CONOCIDOS).
**Origen:** H048, inspección de sin_firma_post_fallo y auditoría v6.
**Fix aplicado (H049):** 15 conjueces agregados a JUECES_CONOCIDOS y
`_RE_FIRMA_COMPLETA`:
  - García Lema, Rabbi-Baldi Cabanillas, Méndez, Montesi, Cossio,
    Pérez Petit, Romano, Petra Fernández (del listado original H048).
  - Chausovsky, Schiffrin, Aguilar, Pérez Tognola, Corcuera,
    Andalaf Casiello, Fernández Gómez (descubiertos en H049).
  - 5 del listado original no aparecen en firma_raw del corpus:
    Bertuzzi, Botana, Rivera, Torres, Caballero (no agregados).
**Resultado:** 21 mejoras, 1 regresión aceptada (346_p610 — firma del
caso anterior capturada por superposición de bloques, caso ya deficiente
en baseline). sin_firma 76→74. Votos 27303→27325.
**Validación:** PoC `poc_b072_diff.py` contra corpus completo.
**Estado:** **CERRADO H049** (commit `bfad045`).

---
### B073 — Interacción detectar_fin_real ↔ refinar_inicio_por_titulo

**Componente:** parser (flujo procesar_archivo).
**Origen:** H048, auditoría de mejoras B070 v6.
**Investigación H049:** análisis de los 451 lfr_cambio de B070 v6.
  - 0 casos con lfr_new < linea_inicio.
  - 0 casos que perdieron firma o cambiaron voting_pattern.
  - 398 acortaron lfr (corrección B070), 53 extendieron.
  - Mediana delta: -2 líneas, media: -5.5.
  - Los 18 casos con span < 10 son bloques cortos legítimos.
  La inconsistencia lfr < li_refinado es interna al parser (el
  linea_inicio refinado no se exporta al CSV). No afecta el output.
**Estado:** **CERRADO H049** sin fix (verificado, sin problemas).

---
### B074 — Guarda posicional en búsqueda de firma (superposición de bloques)

**Componente:** parser (`detectar_fin_real`, fallback firma_actual).
**Origen:** H049, análisis de regresión 346_p610 de B072 y clasificación
de los 74 sin_firma.
**Problema:** cuando el bloque catálogo incluye residuo del caso anterior
(firma, tribunal de origen), `linea_es_firma_de_juez` detecta esa firma
como `firma_actual` del caso corriente, cortando el bloque prematuramente.
**Fix aplicado (H050, commit `47f2059`):** pre-computar la posición del
token del título (`primer_token_de_caratula`) en las primeras 15 líneas
del bloque. Pasar esa posición como `li` a `detectar_fin_real`, de modo
que `buscar_atras` no alcance la firma del caso anterior.
Si el título no se encuentra en 15 líneas → li original → baseline idéntico.
**Iteraciones H050:** 5 versiones de PoC (v1-v5).
  - v1/v2 H049 (RE_APERTURA guard): bug de implementación desactivaba
    buscar_atras siempre. 13 mejoras, 7 regresiones (causa: bug de flujo).
  - v3 (RE_APERTURA guard, rango limitado li+40): 10 mejoras, 6 regresiones
    (causa: apertura del caso siguiente dentro del bloque grande).
  - v4 (reordenar refinar_inicio antes de detectar_fin_real): 13 mejoras,
    15 regresiones (causa: false matches del título en sumarios/citas).
  - v5 (pre-cómputo título 15 líneas como lower-bound): 5 mejoras,
    2 "regresiones" (ambas correcciones), 0 regresiones reales. Aplicado.
**Resultado:** sf 74→69, votos 27325→27335. 5 mejoras + 2 correcciones
(343_p1388: firma del caso anterior 5→3 jueces correctos; 347_p1378:
sumario_con_link correctamente reclasificado). 3 MEJORA_JUECES.
**Estado:** **CERRADO H050** (commit `47f2059`).

---
### B075 — Hornos "Roberto Enrique" (conjuez no reconocido)

**Componente:** parser (JUECES_CONOCIDOS, _RE_FIRMA_COMPLETA).
**Origen:** H049 hallazgo lateral, documentado H050.
**Problema:** "Roberto Enrique Hornos" en 347_p1673 no matchea el regex
existente (`gustavo\s+m\.?\s*hornos`). Es un conjuez distinto de
Gustavo M. Hornos. Agravado por guión pegado en OCR: `(según su voto)—`
sin espacio fusiona el chunk con Rabbi-Baldi en parse_firma.
**Impacto:** 1 caso, n_jueces 4→5.
**Fix propuesto:** agregar regex `roberto\s+enrique\s+hornos` a
JUECES_CONOCIDOS y `roberto` a _RE_FIRMA_COMPLETA.
**Estado:** Abierto. Prioridad baja.

---

### B076 — Firma espuria en sumarios: Pasada 1 no sectoriza heurísticas

**Componente:** parser.py / `zonificar_bloque()`.
**Origen:** H056, inspección visual de `329_p94` en explorador v4.1.
**Causa raíz:** Pasada 1 detecta anclas (`firma_linea`,
`epilogo_marker`, `sumario_header`) de forma global sobre todo el
bloque. Las heurísticas de firma (`linea_es_firma_de_juez`) matchean
dentro de sumarios editoriales: líneas como
`(Voto del Dr. Juan Carlos Maqueda).` o `Carlos S. Fayt.` al cierre
de un párrafo de sumario disparan `firma_linea`. Esto fragmenta la
zona sumario en decenas de segmentos intercalados con firma espuria.
**Diagnóstico / evidencia:** `329_p94` tiene 17 segmentos de sumario
y 12 segmentos de firma en la zona pre-apertura. Las firmas son
líneas de atribución de votos dentro de los sumarios, no firmas
reales del fallo. Probablemente afecta a cientos de casos (todo fallo
con sumarios de votos disidentes o según-su-voto).
**Impacto:** fragmentación de la zona sumario, inflado del conteo
de segmentos firma, potencial distorsión de métricas basadas en firma.
No afecta `sin_firma` ni `word_count` porque las firmas espurias
están en zona pre-apertura. Contamina el análisis de zonas.
**Fix propuesto:** sectorizar Pasada 1. Primero detectar límites de
sumario (anclas `sumario_header` son confiables: ALL CAPS con `:` o
`.`). Después correr `firma_linea` y `epilogo_marker` SOLO fuera de
regiones de sumario detectadas. Alternativa: post-pass que re-absorba
firmas dentro de sumarios.
**Severidad:** media-alta. Afecta calidad de zonificación de muchos
casos pero no rompe métricas analíticas principales.
**Estado:** **CERRADO H057.** Flag `_en_sumario` en Pasada 1. -256887 wc firma, +226902 wc sumario. 520 casos, 142615 segmentos (-5166). sin_firma 35→34.
**Referencias:** H056.

---

## B077 — Fronteras de caso absorben acordadas/discursos/índice

**Severidad:** media. **Detectado:** H057. **Cerrado:** H058+H059.

Casos ubicados al final de la sección de fallos de un tomo absorbían
las secciones posteriores (acordadas de la Corte, discursos, índice
alfabético por materias, índice por nombres de partes).
`detectar_fin_real` no cortaba antes de estas secciones editoriales.

**Fix aplicado (H058):**
- Nueva Pista `editorial_siguiente` en `detectar_fin_real`: busca
  marcadores editoriales (regex `RE_EDITORIAL_ANY`) desde
  `linea_inicio` hacia adelante. Si encuentra uno, corta en `k - 1`.
- `RE_EDITORIAL_ANY` excluye `ACORDADAS\s*$` standalone (FP en
  sumarios temáticos, caso testigo 339_p933). Solo matchea formas
  no ambiguas: `A C O R D A D A S` (espaciado),
  `ACORDADAS Y RESOLUCIONES`, `INDICE POR LOS NOMBRES`,
  `INDICE GENERAL`, `INDICE ALFABETICO POR MATERIAS`, etc.
- Nuevo output canónico: `csjn_casos_editorial.csv`. Función
  `extraer_secciones_editoriales()`, independiente del parser.
- Zonas editoriales en `zonificar_bloque` (Bloque 3) revertidas
  por regresión (ver B078).

**Fix adicional (H059):**
- Clasificación `acordada` eliminada en `_tipo_zona_editorial()`:
  los 67 hits eran todos FP — subsecciones del índice que listaban
  acordadas bajo headers "ACORDADAS", "A C O R D A D A S". Ahora
  `RE_EDITORIAL_ACORDADA.match()` devuelve `"indice"`. Las secciones
  se fusionan con los índices adyacentes.
- Editorial: 182→53 secciones (49 indice, 4 discurso, 0 acordada).

**Impacto acumulado:** −645 segmentos, +1 voto. 0 regresiones.

**Estado:** cerrado.

## B078 — Zonas editoriales en zonificador (revertido)

**Severidad:** baja. **Detectado:** H058.

Intento de agregar zonas `acordada`/`indice`/`discurso` en Pasada 1
de `zonificar_bloque` como safety net para contenido editorial
residual dentro de bloques de caso. Revertido por regresión:
`_en_editorial` (flag irreversible) se activaba con `ACORDADAS`
standalone en sumarios temáticos, suprimiendo firma y todos los
anclas posteriores. sin_firma subió de 34 a 74.

**Fix requerido (si se reimplementa):** guard posicional — solo
activar `_en_editorial` después de la última firma detectada en el
bloque. Alternativa: restringir la activación al último caso del
archivo (flag pasado como parámetro a `zonificar_bloque`).

**Prioridad:** baja. Con el corte en `detectar_fin_real` funcionando,
el contenido editorial no entra en bloques de caso. El zonificador
solo sería necesario como safety net para edge cases no cubiertos
por la pista.

**Estado:** abierto (diferido).

## B079 — Arquitectura editorial: subtipos de índice y parser separado

**Severidad:** cosmética→media (escalabilidad). **Detectado:** H058.
**Ampliado:** H059. **PoC validada:** H060.

El CSV editorial clasifica todos los índices como zona genérica
`indice`. Falta distinguir subtipos:
- `indice_partes` (INDICE POR LOS NOMBRES DE LAS PARTES)
- `indice_materias` (INDICE ALFABETICO POR MATERIAS)
- `indice_legislacion` (INDICE DE LEGISLACION)
- `indice_general` (INDICE GENERAL / tabla de contenidos)
- `acordadas` (ACORDADAS DE LA CSJN / A C O R D A D A S Y R E S O L U C I O N E S)
- `discurso` (DISCURSOS)

**Problema arquitectural (H059):** los regex de clasificación
editorial (`ACORDADAS`, `INDICE`, `POR MATERIAS`) matchean texto
dentro de fallos. La detección de corte (Capa 1, `detectar_fin_real`)
no genera FP porque busca en rango acotado, pero la clasificación
(Capa 2, `_tipo_zona_editorial`) es frágil — demostrado por los
67 FP de `acordada` corregidos en H059. Agregar regex nuevos para
subtipos o para parsear estructura interna amplifica el riesgo.

**Propuesta:** `parser_editorial.py` como módulo separado. La
separación de dominio (caso vs. editorial) antes de parsear
elimina la necesidad de guards anti-FP. Permite parsear la
estructura interna de los índices (case_name, descriptores
temáticos, legislación citada), acordadas (número, fecha, texto),
y discursos. Escalable para el doctorado (tomos nuevos).

**PoC H060 — Resultados:**
- 135 secciones detectadas (de 53 genéricas): 45 indice_partes,
  18 indice_materias, 20 indice_legislacion, 46 indice_general,
  5 acordadas, 1 discurso. 0 desconocido.
- Detección por títulos-mojón (primera aparición de cada título
  conocido) + openers para subtipo inicial del bloque.
- Opener espaciado por OCR: `A C O R D A D A S  Y  R E S O L U C I O N E S`
  resuelve 2 secciones que eran `desconocido`.
- Truncado de INDICE GENERAL: última línea con `\.{4,}\s*$`
  (puntos trailing = entry TOC) + su página de inicio = fin del TOC.
  Sin puntos (Era 2, TOC degradado) → no trunca.
  Descarta boilerplate post-TOC y acumulativo de 330.4 (12.078 líneas).
- 329.4 conserva entry legítima de 6 puntos (Jurado de Enjuiciamiento).
- Anomalía 330.4 documentada: único archivo con índice acumulativo
  post-TOC. Se descarta por consistencia con procesamiento per-archivo.
- HOJA COMPLEMENTARIA descartada como marcador (aparece en cuerpo).

**Pendiente (H061):** Integrar en `parser_editorial.py`, migrar
desde `parser.py`, actualizar CSV con columna subtipo, commit.

**Resolución H061:**
- `parser_editorial.py` creado con `clasificar_editorial()` (254 líneas).
- parser.py refactorizado: eliminados `extraer_secciones_editoriales`,
  `_tipo_zona_editorial`, `RE_EDITORIAL_ACORDADA/DISCURSO/INDICE`,
  `lineas_editorial` (dead code). Retenidos `RE_EDITORIAL_ANY` +
  `_es_marcador_editorial` (Pista 4).
- Parseo de entries del índice de partes explorado y descartado —
  redundante con `construir_catalogo.py` (`parsear_indice_nombres`),
  que es más robusto (NBSP, separador "y", mid-line, extensión de
  inicio). Fuente canónica: `output/catalogo/catalogo.csv`.
- Crosscheck catálogo vs parser: 0 MISS, 450 EXTRA (casos en parser
  no listados en índice — legítimos). Pipeline reproducible (diff 0).
- LibroVol330.2.md: no tiene indice_partes en clasificador (45/46).
  `construir_catalogo.py` la cubre con `extender_inicio_indice_nombres`.

**Estado:** cerrado (H061).

### B080 — RE_280_ABREVIADO (CPCCN, C.P.C.C.N.) — POC REVERTIDO H067

**Componente:** parser (classify_outcome, regex 280).
**Origen / fuente del diagnóstico:** H067, análisis del corpus de 280
(corpus_inadmisible_280.md, 291 casos). Inventario de formas de cita:
535 "del Código Procesal Civil y Comercial", 219 "CPCCN", 222 "C.P.C.C.N.",
21 "del CPCCN", 24 "del C.P.C.C.N.", ~3 "del CPCC".
**Causa raíz:** RE_280_LIBRE exige "del Código Procesal Civil y Comercial".
Si un caso solo usa la forma abreviada (CPCCN, C.P.C.C.N.), no matchea.
**Diagnóstico / evidencia:** POC sobre CSV: 1 FN recuperado (344_p3095,
desestima→280, usa "art. 280 del CPCCN"). Re-run parser: 280 291→292 (+1).
0 FP. La forma abreviada casi siempre coexiste con la forma larga.
**Decisión (H067):** revertido. 1 caso no justifica regex extra (REE).
**Estado del fix:** revertido.
**Referencias cruzadas:** H067.


### B082 — classify_outcome corre sobre bloque completo incluyendo disidencias — FIX PARCIAL H070

**Componente:** parser (extraer_considerando / classify_outcome).
**Origen / fuente del diagnóstico:** H069, efecto colateral del fix
bidireccional B045.
**Causa raíz (corregida H070):** `extraer_considerando` no excluía
líneas de votos individuales (>= inicio_votos_indiv). El texto de
disidencias, votos según su voto, y sumarios editoriales filtraba al
considerando_text. En 19 casos, la detección de art. 280 en texto de
disidencia contaminaba el outcome (inadmisible_280 incorrecto).
Diagnóstico H069 parcialmente incorrecto: los 3 sospechosos originales
(344_p220, 347_p818, 348_p659) son unánimes sin disidencias — outcomes
"otro" legítimos, no B082.
**Fix aplicado (H070):** excluir del considerando todas las líneas
>= inicio_votos_indiv (fix posicional). 3 líneas de código.
Validación: 19 outcomes corregidos (todos inadmisible_280 → outcome
correcto del dispositivo: 10 desestima, 8 otro, 1 mal_concedido),
66 wc_considerando limpiados (Δ promedio -1155 palabras), 0 regresiones,
0 cambios voting_pattern, 3 is_originaria corregidos.
**Residual:** `por_ello_text` sigue extrayéndose del bloque completo.
En 64 casos, por_ello_idx >= inicio_votos_indiv (el dispositivo de
la mayoría está después de headers de votos). El fix v3 limpia el
considerando pero no aborda este camino — requiere que el zonificador
distinga zonas de mayoría vs votos individuales (ver M10).
**Referencias cruzadas:** H069. H070. B045. M10.


### B086 — Fórmulas dispositivas alternativas — FIX PARCIAL H072

**Componente:** parser (detección de dispositivo).
**Fix aplicado (H072):** "el Tribunal resuelve" agregado a Tier 4 regex
junto a "así se resuelve". 4 casos rescatados: 330_p1971→otro,
331_p2363→otro, 334_p362→otro, 339_p676→abstracto. sin_dispositivo 40→35.
**"Hágase saber" descartado (H072):** revisión manual confirmó que "Hágase
saber y archívese" es providencia de mero trámite, no dispositivo. El
dispositivo real está embebido en el considerando (caducidad de instancia,
competencia).
**Residual (4 sin_dispositivo):** 330_p1172 (competencia, "deberá entender"),
330_p2794 (caducidad), 343_p473 (competencia), 344_p776 (competencia).
Dispositivo embebido sin fórmula estándar. → ver B090 (Tier 5).
**classify_outcome:** 331_p2363 y 334_p362 dan "otro" en vez de "revoca". → ver B091.
**Referencias cruzadas:** H071, H072. B084, B090, B091.


### B089 — Bloque incluye residuo del caso anterior (pre-carátula) — PARCIAL H074

**Constancia H184 — INDEPENDIENTE de B117, demostrado en disco:** el fix de B117 (parser 26.1, bordes de epílogo) NO mueve el residuo: selección wc_residuo>300 recomputada del sello v25 = 793 casos; post-fix **0 bajan de 300 y 0 bajan algo** (conciliar vía dump_diff_h184). Mecanismo: el residuo se define pre-primera-zona-semántica (Pasada 3) y el epílogo no participa de ese borde. La corrida gemela de H182 (out.csv, 793→708 con span) sigue SIN adjudicar y es todo el frente.

**Componente:** parser (delimitación de bloques).
**Origen / fuente del diagnóstico:** H072, revisión manual de 329_p2221.
**Causa raíz:** el bloque de cada caso arranca en el inicio de la página
compartida, no en la carátula. Todo el contenido previo a la carátula
(epílogo, firma, dispositivo del caso anterior) queda dentro del bloque.
Cuando el caso anterior es corto y cabe entero en la página compartida,
el parser captura `apertura_rel`, dispositivo y firma del caso
**equivocado** — el caso real nunca se parsea.
**Impacto confirmado (H072):** 61 casos con `por_ello_text` idéntico al
caso anterior (data corruption silenciosa). Concentrados en tomos
tempranos (329+). Además, 96% de bloques (5646/5862) tienen residuo
que contamina zonas y word counts.
**Estado de verificación:** `confirmado_cuantificado`.
**Fix parcial aplicado (H074):** causa raíz identificada: `refinar_inicio_por_titulo`
no normalizaba tildes (mismo bug que B071 en Pista 1). El catálogo tiene
tildes ("Juárez", "Martínez") pero el .md es ALL CAPS sin tildes ("JUAREZ").
Fix: `_strip_accents` en token y línea del bloque para matching
tilde-insensitive. Aplicado también a B074 `_li_for_dfr`.
Guarda adicional: skip match en últimas 5 líneas del bloque (protege contra
token que matchea carátula del caso siguiente, ej: 329_p2218 "Bergés"
matcheaba "BERGES" al final del bloque).
Validación: ancla_catalogo 428→123 (-305), ~490 casos afectados, ~15
outcomes corregidos, votos +17, 0 regresiones reales. 2 aparentes
(329_p5151, 329_p326) son correcciones de datos previamente corruptos.
**Residuo:** 123 ancla_catalogo restantes. Desglose: 51 token corto (<4
chars, B095), 59 token sin tilde que no matchea (residuo >50 líneas o
nombre distinto en .md), 12+ otros (cruza archivos, página no en mapa).
**Prioridad:** residuo no es bloqueante (zonificador protege), pero B095
es atacable.
**Referencias cruzadas:** H072, H074. B083, B092, B095.


### B090 — Tier 5: fallback para sin_dispositivo con dispositivo embebido

**Componente:** parser (detección de dispositivo).
**Origen / fuente del diagnóstico:** H072, revisión manual B086 residuales.
**Causa raíz:** fallos cortos donde el dispositivo está integrado en el
considerando sin fórmula introductoria ("Por ello", "tribunal resuelve").
Patrones: "deberá entender" (competencia), "declárase competente",
"declárase operada la perención" (caducidad).
**Casos testigo:** 330_p1172, 330_p2794, 343_p473, 344_p776.
**Diseño propuesto:** Tier 5 que solo corre cuando por_ello_idx sigue
None después de Tiers 1-4. Buscar patrones embebidos con firma validada.
Sin riesgo de desplazar dispositivo correcto (no hay ninguno que
desplazar). Guarda opcional de wc bajo.
**Estado de verificación:** `confirmado_caso_testigo`.
**Estado del fix:** diseñado, PoC pendiente.
**Referencias cruzadas:** H072. B086.


### B092 — Dictamen embebido sin header: zonificador no detecta, infla dispositivo

**Componente:** parser (zonificador).
**Origen / fuente del diagnóstico:** H072, inspección de 329_p49.
**Causa raíz:** dictámenes que aparecen antes de "FALLO DE LA CORTE
SUPREMA" sin header "DICTAMEN DEL PROCURADOR" no son clasificados como
zona dictamen. Si contienen "Por ello" (ej: "Por ello, es mi parecer"),
el zonificador los clasifica como zona dispositivo, inflando wc del
dispositivo. Resultado: `dictamen_presente=False`, `wc_dictamen=0`,
zona dispositivo inflada.
**Caso testigo:** 329_p49 (Cáceres c/ La Rioja). Dictamen de Bausset
con "Por ello, es mi parecer..." clasificado como dispositivo (2 seg,
308 wc). Parser captura dispositivo correcto del Tribunal más abajo.
**Impacto:** campos estructurales (outcome, por_ello_text, firma)
correctos. Solo afecta `dictamen_presente`, `wc_dictamen` y zonas.
**Estado de verificación:** `confirmado_caso_testigo`. Cardinalidad
desconocida.
**Estado del fix:** no diseñado. B089 (trimming pre-carátula)
mitigaría parcialmente.
**Referencias cruzadas:** H072. B089.


### B095 — Token corto en refinar_inicio_por_titulo (ancla_catalogo residual) — PARCIAL H076

**Componente:** parser (refinar_inicio_por_titulo).
**Origen / fuente del diagnóstico:** H074, diagnóstico B089 residual.
**Causa raíz:** 51 casos con `case_name_indice` corto o anonimizado
(N.N., R.M., J.L., EMM S.R.L., QC, etc.) donde `primer_token_de_caratula`
devuelve tokens <4 chars. La función los descarta por riesgo de FP en
texto. Resultado: `refinar_inicio_por_titulo` no recorta el residuo.
**Importancia:** muchos son casos sensibles (menores, privacidad,
causas penales anonimizadas) donde la anonimización genera nombres
cortos. No son marginales.
**Fix aplicado (H075):**
- Pista 5 H1: prefix match (sin trailing `\b`) como fallback cuando
  word-boundary falla. Cubre abreviaciones catálogo→.md: Camnasi→CAMNASIO,
  Transp→TRANSPORTES, Schr→SCHRÖDER, Bank→BANKBOSTON, Pers→PERSONAL,
  Serv→Servicios. 6 casos. Commit `ff7b765`.
- Pista 5b: fullname + inverted para token <4. Busca el nombre completo
  del catálogo como frase, primero directo ("N. N.") luego invertido
  ("S. D. P." ← "P., S. D.") porque el catálogo usa "apellido, nombre"
  pero el .md usa "nombre apellido". Para carátulas con "c/", invierte
  cada parte. 41 casos rescatados. -2 votos = mejora (firma caso anterior
  contaminante removida, confirmado con auditar_fallo).
- Total: ancla_catalogo 122→75 (-47). Zonas -137 (residuo eliminado).
**Fix aplicado (H076) — Tier 4:**
- Ventana ampliada (100 líneas) como fallback cuando Tiers 1-3 (ventana
  50) fallan. Guardas portadas de Pista 1 de detectar_fin_real:
  `_es_texto_corriente` con retry loop, stoplist + `segundo_token_de_caratula`
  confirmatorio para tokens genéricos, trim ≤50%, fullname+inverted para
  TODOS los tokens (no solo <4). "Vistos los autos" extendido a 100 líneas.
- 11 casos rescatados (8 por Tier 4a exact guardado, 3 por vistos ampliado).
  ancla_catalogo 75→64. Zonas -99. 0 regresiones. 2 outcomes corregidos
  (contaminación del caso anterior eliminada).
**Residuo pendiente:** 64 ancla_catalogo. Desglose: 36 OCR/typo catálogo→.md
(no atacables sin fuzzy matching o parche manual), 17 token<4 sin match
fullname, 11 ventana/genéricos bloqueados por guardas (trim>50% o sin
segundo token).
**Estado de verificación:** `confirmado_cuantificado`.
**Estado del fix:** aplicado (parcial).
**Referencias cruzadas:** H074, H075, H076. B089.

### B096 — Residuo post-epílogo: sumarios del caso siguiente en bloque

**Componente:** parser (detectar_fin_real).
**Origen / fuente del diagnóstico:** H075, spot-check 333_p1192 post-fix.
**Causa raíz:** `linea_fin_real` se extiende más allá del epílogo del caso
e incluye sumarios editoriales del caso siguiente (HOJA COMPLEMENTARIA,
carátula+sumarios de otro caso). Pista de fin no detectó el límite.
**Diagnóstico / evidencia:** 333_p1192 — después de firma + datos recurso
+ tribunal de origen, aparecen HOJA COMPLEMENTARIA + carátula "CESAR
VALENZUELA" + sumarios de EXTRADICION que pertenecen al caso siguiente.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** buscar patrón en otros casos con `fin_extendido`.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H075.

### B097 — Voto de Argibay cortado en display (zona voto mal delimitada)

**Componente:** parser (zonificador).
**Origen / fuente del diagnóstico:** H075, spot-check 331_p466 post-fix.
**Causa raíz:** la disidencia de Argibay aparece contada correctamente
(disidencia) pero el span del voto está truncado: "Disidencia de la señora"
como zona de voto separado, "ministra doctora doña Carmen M. Argibay" como
firma. El contenido del voto no se captura completo en la zona.
**Estado de verificación:** `confirmado_caso_testigo`.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H075.

### B098 — Tomo 335: encabezados de voto fragmentados por OCR

**Componente:** parser (detectar_fin_real / firma).
**Origen / fuente del diagnóstico:** H079, incorporación tomo 335.
**Causa raíz:** el OCR de tomo 335 fragmenta los encabezados de voto
individual en múltiples líneas cortas: "TO DEL SEÑOR MINISTRO",
"DENCIA DE LA SEÑORA", "MINISTRA DOCTORA DOÑA CARMEN", etc. El parser
no reconoce estos fragmentos como marcadores de voto → sin_firma masivo.
**Diagnóstico / evidencia:** sin_firma salta de 16 a 78 (+62, todos de
tomo 335). Ratio votos/fallos en 335: 311/255 = 1.2 (normal ~5).
Top desconocidos en firma: fragmentos de encabezados de voto.
**Estado de verificación:** `confirmado_cuantificado`.
**Fuente externa (H221, M66):** sjconsulta trae la composición de votos codificada por la Corte para parte de los fallos de esa época (en 2013, 40/202); medir 2012 con la descarga 2006-2015 y evaluar si suple el cierre ilegible.
**Diagnóstico refinado (H080):** la prosa del cuerpo (considerandos, "por ello",
resúmenes editoriales, carátulas-en-cuerpo) está LIMPIA. El daño está localizado
en el bloque de cierre de cada fallo (fecha + firmas), que en el PDF es imagen
embebida (firma digital) y no texto. Eso rompe la detección de firma y arrastra
los cuerpos vacíos, porque el parser usa fecha/firma como anclas estructurales.
62 fallos sin firma / 207 (30%). No recuperable por parser: no hay texto.
**Estado del fix (H080):** vía decidida — re-escanear SOLO las páginas de cierre
del tomo papel (nombres tipeados, OCR limpio) de los 62 fallos rotos. Worklist
generado: `335_firmas_a_escanear.csv` (62 filas, página inicio/cierre estimado).
PARQUEADO: pendiente conseguir tomo papel.
**Referencias cruzadas:** H079, H080.

### B099 — Tomo 336: construir_catalogo no detecta índice editorial

**Componente:** construir_catalogo.
**Origen / fuente del diagnóstico:** H079, incorporación tomo 336.
**Causa raíz:** el formato del índice editorial en tomo 336 difiere de
los tomos existentes. `construir_catalogo.py` no detecta entradas →
0 filas en catálogo → 0 en fallos_localizados → parser no procesa 336.
El OCR de 336 también tenía formato distinto (page numbers inline con
tomo: "336 29" / "80 336"), corregido con preprocesamiento.
**Diagnóstico / evidencia:** `Select-String "^336" catalogo.csv` = 0.
detectar_paginas sí procesa 336 correctamente (843+1582 headers).
**Estado de verificación:** `confirmado_cuantificado`.
**Fuente externa (H221, M66):** sjconsulta lista 202 fallos de 2013, todos tomo 336 (142 con página, 40 con votos codificados): candidato a catálogo externo por tomo+página en lugar del índice editorial que falta.
**Diagnóstico refinado (H080):** la hipótesis de columnas entreveradas por
Tesseract quedó REFUTADA con datos. Causa real: 336 no tiene índice de nombres
canónico; solo un índice general alfabético por carátula, con header
"Índice"/"Indice" suelto (title case) y SIN ancla ": p.". Dos sub-formatos:
336.1 trailing ("Carátula. 448"), 336.2 con líderes de puntos
("Carátula s/ tipo. ... 1477"). El cuerpo de 336 arrastra el mismo daño de
bloque de cierre que 335 (ver B098).
**Estado del fix (H080):** DISEÑADO Y VALIDADO, PARQUEADO. construir_catalogo
v1.01 agrega ruta 336 (header title-case + dos extractores, guarda "canónico
primero" = cero regresión). Validado: 336 = 138 entradas (62 vol.1 + 76 vol.2),
329-349 idénticos al baseline (catálogo 6117→6255). El patch NO está mergeado a
main: vive como archivo (`construir_catalogo.py` patcheado) y en branch
`tomos-335-336`. Se incorpora junto con el re-escaneo de firmas (B098) cuando
llegue el papel.
**Referencias cruzadas:** H079, H080.

### B144 — Cascada de outcome matchea dentro de un APERCIBIMIENTO (caducidad anunciada ≠ caducidad dispuesta)

**Componente:** parser (`classify_outcome`, eje legacy de dispositivo).
**Origen / fuente del diagnóstico:** H181 (adjudicación del diff de M21 F3, `dump_diff_h181c`).
**Causa raíz:** el detector de `caducidad` matchea el sustantivo dentro de la cláusula de apercibimiento: «difiérese la consideración… **bajo apercibimiento de** declarar la caducidad de la instancia» → `outcome=caducidad`, cuando lo DISPUESTO es un diferimiento. La amenaza no es la disposición.
**Diagnóstico / evidencia:** 330_p1525 (pe completo destapado por F3, leído en H181). Cardinalidad corpus-wide sin medir.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** guard de ventana previa («bajo apercibimiento de», W~40 antes del match) en la cascada; medir la superficie por outcome ANTES de cablear (puede afectar a más outcomes que caducidad). NO toca mérito (el gate ya da `no`, verificado).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M21 F3 (lo destapó), B107 (familia de guards de la cascada), B123 (cola de `otro`). H181. Sin ID histórico.

### B146 — Pie con parte pre-«por»: «Recurso interpuesto a favor de X por su defensor» pierde la parte (y el «por libre» de gram_v2 diferido)

**Componente:** derivar_partes (`RE_MARK_REC`, gramática del marcador capturante).
**Origen / fuente del diagnóstico:** H187 (nivel E3 del PoC de B145: «por» libre `[^\n]*?\bpor\b` recupera 5 marcadores más, pero la lectura de los 5 mostró que en 3 la PARTE queda ANTES del «por» y la captura se lleva al letrado).
**Causa raíz:** en la variante «Recurso de hecho interpuesto **a favor de X** por su defensor Dr. Y» la parte real (X) vive entre el verbo y el «por»; cualquier captura anclada después del «por» devuelve al defensor (→ solo_letrado en el mejor caso). Es gramática NUEVA (rama que capture «a favor de (X)»), no ensanche del marcador — por eso E3 quedó fuera del fix B145.
**Diagnóstico / evidencia:** 5 casos leídos en el PoC: **3 de la clase a-favor-de** (331_p2285 Scheller, 331_p2462 Azic, 331_p600 Relats — los tres penal, imputado pre-«por») + **2 recuperos limpios que solo el por-libre agarra** (329_p5467 «Recursos de hecho interpuestos: el S.397.XXXVII por Estado Nacional…» multi-expediente; 330_p1036 «Recurso de reconsideración interpuesto a fs. 314/320 por los Dres…»). Hoy los 5 caen a sin_marcador → cascada carátula (los 3 penales probablemente rescatados por PASO 4; verificar en partes.csv antes de diseñar).
**Estado de verificación:** `confirmado_caso_testigo` (5 leídos; población corpus-wide de «a favor de» en epílogos NO medida — el PoC solo la vio dentro del universo por-libre).
**Validador propuesto:** grep «a favor de» en epilogo_text corpus-wide para dimensionar la clase; luego PoC con rama dedicada `interpuest\w+…a\s+favor\s+de(?:l)?\s+(X)` que capture la parte pre-«por» (rol penal esperable) + evaluar el por-libre restringido a los 2 patrones limpios (multi-expediente / «a fs. N por»). Patrón poc_b145.
**Estado del fix:** no diseñado. Bajo ROI individual (≤5 confirmados); vale por completitud de la gramática y porque toca la misma regex compartida (no-regresión sobre los 3882).
**Referencias cruzadas:** B145 (origen, E3 diferido), RE_PIE_START rama 5 (el por-libre del extractor, donde NO captura y por eso no duele), frente parse_parte (Tablero). H187. Sin ID histórico.


### B123 — `outcome=otro` residual (~483 post-skip): cola sin clasificar que merece escrutinio

**Componente:** parser (clasificación de dispositivo / cobertura de `classify_outcome`).
**Origen / fuente del diagnóstico:** H126 (post-integración del skip: `otro` bajó 528→483, pero el residual sigue alto y heterogéneo).
**Causa raíz:** NO es M21 — el skip ya recuperó lo truncado por banner. Los ~483 restantes caen a `otro` por otras causas a relevar: dispositivos sin verbo en el vocabulario actual de `classify_outcome`, fórmulas alternativas no cubiertas, `por_ello` ausente/mal localizado, casos sin dispositivo real (aclaratorias, providencias), etc. Candidata de categoría: `aclaratoria` (surge en 329_p551, flagueada en H125).
**Diagnóstico / evidencia:** `confirmado_cuantificado` (H127, triage sobre v19.0 + lectura de 77 `.md` estratificados, seed=127). **Reframe: los 483 son DOS frentes, no uno.**
  - **186 (38%) — mislocalización del `por_ello` (→ B124, NO taxonomía).** El `por_ello` capturado no tiene señal de dispositivo (ni "se resuelve:" ni fórmula de cierre Notifíquese/devuélvase/archívese); el parser ancló en un "Por ello, [razonamiento]" no-final del considerando/dictamen. Testigos leídos: 332_p2425 (Sosa, dispositivo real = `revoca` MERIT perdido), 337_p388 (`confirma`), 329_p2631 (`desestima`) — el verbo YA está en vocab, el clasificador no lo vio. Doble daño: `extraer_considerando` también corta en ese `por_ello_idx` (L1298) → **considerando truncado** (alimenta materia/causa_inadmisibilidad).
  - **297 (61%) — dispositivo capturado, verbo no en vocab (frente taxonómico real).** Composición (estrato primario por keyword del `por_ello`, contaminada por la mislocalización): deferencia_dictamen 87 (→ `derivar_dictamen`, no `otro`), remite_reenvia 66 (pisa M22+competencia), procesal_menor 42 (mayoría mero trámite → residual), suspension 28, aclaratoria 6, recusacion 6, honorarios 6, reposicion 3, caducidad 1, sin_keyword 238.
  - **Categorías candidatas VERIFICADAS contra `.md`:** `aclaratoria` real ("Aclarar la sentencia en el sentido indicado", verbo no en vocab) — **reabre la decisión de scope de BITACORA L285** (ignorar por frecuencia), reversión consciente; `regulacion_honorarios` real ("se regulan los honorarios de…"); `suspension` real ("Suspender el trámite/los términos"). `caducidad` YA existe en vocab (L397) → es mislocalización, no categoría. **`recusacion` MUERTA por B095** (incidente de excusación → residual, no disposición del recurso); leído confirma (jueces excusándose). Todas, de promoverse, van en zona fallback (patrón H079, solo rescatan de `otro`).
**Validador propuesto:** B124 primero (la mislocalización se arregla con localización, no con vocab nuevo, y recupera mérito + considerando). Luego, sobre el residual confiable, promover las categorías verificadas (re-golden consciente por label). Pendiente: leer deferencia/remite/procesal/sin_keyword del lado 297; cruce con gold = validación, no tuneo.
**Estado del fix:** B124 diseñado (no implementado); taxonomía 297 parcialmente caracterizada.
**Referencias cruzadas:** **B124** (mislocalización, prioritario), B117 (zona epílogo/considerando), M21 (truncado-por-banner), B120 (merit-recall), B095 (recusación residual), M22 (remite/reenvía), **B127** (capa-deriver: dispositivo bifásico, sub-patrón del frente taxonómico). H126, H127. Sin ID histórico.

**Nota H132 (capa-deriver):** el frente taxonómico de la disposición se materializó en la capa-deriver (`clasificador_disposicion.py`, importado por `derivar_recursos.py`) como el bucket **`no_fondo`** (ex `sin_disposicion_legible`), **1860 casos = 31,6% del corpus**. NO es un bug de extracción: el `por_ello` se lee perfecto, lo que falta es vocabulario para las disposiciones que no son de fondo. **El gold lo respalda** (88/89 vacío) y se diseñó binario, así que NO requiere desagregar en sub-etiquetas (competencia/liquidación/etc.) — solo se renombró el cajón a un nombre honesto. El sub-patrón "verbo de fondo PRESENTE pero precedido por la cláusula de admisibilidad" se separó como **B127** (sí accionable, toca `parte_ganadora`).

### B125 — t345: `por_ello_text` vacío en CSV donde la reconstrucción SÍ extrae dispositivo

**Componente:** sidecar `csjn_casos_textos.csv` (poblado de `por_ello_text`) — o `linea_inicio`/`linea_fin_real` de `csjn_casos.csv` para t345 (causa no determinada).
**Origen / fuente del diagnóstico:** H128 (gate G1 de `variantes_dispositivo.py`: 37 mismatch reconstrucción-vs-CSV, de los cuales **15 son de t345** con CSV vacío y reconstrucción no-vacía).
**Diagnóstico / evidencia:** `confirmado_cuantificado` — 15 casos de t345 (345_p157, p187, p204, p244, p251, p338, p384, p386, p400, p605, p716, p849, p1170, p1233, p1309) donde `por_ello_text` en el CSV está VACÍO pero la reconstrucción del diagnóstico (mismas funciones del parser, mismas líneas del `.md`) extrae un dispositivo real ("Por ello, se suspende el trámite…", "Por ello, se hace lugar a la queja…", etc.). `hipotesis_no_verificada` para la causa: no determinado si es (a) poblado del sidecar que perdió esos casos, (b) `li`/`lfr` del CSV mal apuntados para t345, o (c) el bloque real en producción difiere. NO afirmar causa sin diagnóstico.
**Estado de verificación:** `confirmado_cuantificado` (la discrepancia en H128; H230, v45.0: de los 15 siguen vacíos 3, 345_p204, 345_p400 y 345_p1170, hoy `sumario_con_link` y no fallos), `hipotesis_no_verificada` (la causa).
**Validador propuesto:** comparar para los 15 el `li`/`lfr` del CSV vs el rango real en el `.md`; correr el parser aislado sobre esos bloques y ver si `por_ello_text` sale vacío en producción. Si el parser los extrae pero el CSV no los tiene → bug de escritura del sidecar.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B124 (mismo frente dispositivo, lo destapa el gate), H113 (creación del sidecar `csjn_casos_textos`), H128. Sin ID histórico.

### B126 — Extractor de firma: nombres partidos por salto de línea se dropean según la posición del `por_ello`

**Componente:** parser (`collect_firma_lines`, L3479; `parse_firma`; loop de votos L3618).
**Origen / fuente del diagnóstico:** H129 (auditoría del −7 de filas en `csjn_casos_votos` al implementar B124/regla P; `votos_delta_P.py`).
**Causa raíz (verificada en código + `.md`):** `firma_raw = collect_firma_lines(bloque, por_ello_idx + 1)` (L3479) colecta la firma desde la línea siguiente al dispositivo; el conteo de votos = una fila por juez en `firma_parsed["jueces"]` (loop L3618). `parse_firma` no stitchea los nombres cuyas dos mitades caen en líneas distintas del OCR. Como la firma se colecta relativa al `por_ello_idx`, mover el dispositivo (regla P) cambia el arranque del `collect_firma_lines` → cambia la lista de firmantes. Caso testigo **332_p663** (Salas/Salta, ORIGINARIA no-fondo): firma real de 6 — "Lorenzetti — Highton — Carlos\nS. Fayt — Petracchi — Maqueda — E.\nRaúl Zaffaroni"; con el `por_ello` en "se resuelve:" + cuerpo multipunto I-IV entre el opener y la firma, el parse dropea **Fayt y Zaffaroni** (exactamente los dos partidos por salto de línea) y devuelve 4. El golden (con `por_ello` anterior) los stitcheaba → el conteo depende de la posición de arranque.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (332_p663: 6→4, los 2 dropeados = nombres cortados por línea). Acoplamiento dispositivo→firma confirmado en código (L3479 + loop L3618).
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** escanear el corpus por firmas con nombre partido (mitad-inicial al fin de línea + mitad-final al inicio de la siguiente) y comparar `n_jueces`/`jueces` parseados vs los nombres reales; cuantificar casos que pierden firmantes. Reusar `_unhyphenate` / la lógica de join inter-línea del parser.
**Estado del fix:** no diseñado — **PRÓXIMO FRENTE (post-H130).** **Independiente de B124** (toca cualquier firma con nombre cortado por línea, no solo bajo regla P); la regla P apenas lo EXPONE al mover el arranque del `collect_firma_lines`. **Confirmado en disco H130:** con B124 integrado (parser v20.0), `votos_delta` mide 332_p663 **6→4** — dropea **Fayt y Zaffaroni**, los 2 nombres partidos por el wrap del OCR; es el ÚNICO negativo de votos del fix B124 (el resto son mejoras: 342_p1170 +4 recupera panel, 348_p1435 dedup). Testigo Salas/BOSQUES verificado sobre el `.md` crudo: firma de la mayoría "Lorenzetti — Highton — Carlos\nS. Fayt — Petracchi — Maqueda — E.\nRaúl Zaffaroni" (6 reales). **Decisión H130:** se cerró B124 con el golden v20.0 cargando este −2 como instancia B126 conocida (firma 332_p663 = 4, real = 6), documentada acá; NO se re-stitcheó. El fix necesita el escaneo corpus-wide de firmas partidas ANTES de tocar el stitcher (riesgo de over-stitching: pegar dos jueces distintos o un nombre con su anotación inline "(en disidencia)"/"(según su voto)").
**Referencias cruzadas:** B124 (lo destapa al implementar P), L3479/L3618 (parser). H129. Sin ID histórico.

### B130 — Gold de `reenvía`: clase negativa ruidosa (codificación) → κ no reportable

**Componente:** gold de validación M20 (no el pipeline).
**Origen / fuente del diagnóstico:** H139 (κ parser↔gold: reenvía κ 0,408 [0,16–0,635], n=75).
**Causa raíz:** al codificar `reenvía`, el gold marcó los `si` con confianza pero dejó los ambiguos en blanco y en algunos puso `no` sin certeza (la válvula `'-'` para no-codificable NO se usó acá, sí en disposición/parte/vía). Resultado: 69 `si` / 6 `no` → clase negativa chica Y contaminada.
**Diagnóstico / evidencia:** κ 0,408 (acuerdo crudo 0,827) — bajo por desbalance + ruido; IC bootstrap [0,16–0,635] va de "pobre" a "sustancial" → con n=75 no se puede ni ubicar la categoría. El κ bajo es mitad base-rate, mitad ruido de codificación (informado por el usuario H139).
**Estado de verificación:** `confirmado_cuantificado` (κ + IC en disco, H139).
**Validador propuesto:** recodificar negativos explícitos de `reenvía` (revisar casos sin reenvío de fondo y marcar `no` con criterio; dejar `'-'` los no-codificables), subir n, recomputar κ con `kappa_confiabilidad.py`.
**Actualización H149 (en disco):** confirmado que el 0,408 es artefacto de DISEÑO, no de confiabilidad — muestra sparse (n=74 ambos codeados), sesgo de selección (`si` en remands explícitos, blanco en la duda, solo 6 `no`) + base-rate degenerada. **SALE de la tabla de confiabilidad** (no se reporta). Regla doctrinal anclada: `deja_sin_efecto ⟹ remand` near-determinística (gold **45/46 = 97,8%**); única excepción `330_p4592` (Larrabeiti) CORRECTA = deja sin efecto + resolución directa del fondo (prescripción, art. 16 2º párr. ley 48). Producción sub-detecta (deja 68,6% si) → ~425 candidatos a falso negativo. Lado revoca SIN establecer (gold sesgado 21 si/2 no por selección; producción 33,6% si es piso por sub-detección).
**Estado del fix:** no diseñado. **Path nuevo (H149):** derivar reenvía-deja desde `disposicion` con guard de resolución-directa (no flipear ciego los ~425; los Larrabeiti-type son legítimos). Lado revoca sin tocar. `reenvía` NO reportable.
**Referencias cruzadas:** M22 (reenvía desde dispositivo), M19 (κ/doble-codificación), `kappa_confiabilidad.py` (H139). H139, H149. Sin ID histórico.

### M22 — `reenvía` desde el dispositivo (validable contra el gold)

**Componente:** parser / capa de disposición (campo `reenvía`).
**Origen / fuente del diagnóstico:** H126 (observación al cierre: el skip recupera la cláusula de reenvío que antes el banner truncaba).
**Motivación:** la fórmula de reenvío («vuelvan los autos al tribunal de origen para que se dicte nuevo fallo/pronunciamiento») es de baja dificultad de detección desde el dispositivo, y ahora cae DENTRO del `por_ello_text` extendido (antes quedaba pasada el banner — testigo `329_p142`, recuperado en H126: «…agravios. Vuelvan los autos al tribunal de origen a fin de que, por»). Se espera ganancia de recall del detector de `reenvía` post-skip (baseline blind 0,773).
**Validador propuesto:** detector ancla sobre `por_ello_text`; medir recall vs la columna `reenvía` del gold (held-out = validación legítima, NO tuneo). Re-medir el 0,773 blind post-H126.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M21/H126 (habilitador), capa disposición/`derivar_recursos`. Sin ID histórico.

### M23 — Vía recursiva: ¿feature de dispositivo o fin analítico? + per saltum diferido

**Componente:** capa-deriver (`clasificador_via.py` v0.1 / `derivar_recursos.py` v0.2).
**Origen / fuente del diagnóstico:** H132 (detector de vía fuente-única validado 0,956 vs gold n=136; reflexión de cierre sobre el VALOR de la vía-tipo).
**Replanteo (H132, decisión del usuario):** el TIPO de recurso (ordinario/extraordinario/per saltum) NO es un fin analítico en sí. El anuario estadístico de la CSJN compara **concedidos vs quejas**, eje que ya vive en `es_queja` (y sostiene H1, certiorari criollo). La separación por tipo se concibió como **heurística para clasificar el dispositivo**: originaria, competencia, ordinario y extraordinario tienen cada uno un patrón de dispositivo característico, así que conocer el tipo ayuda a predecir/clasificar la disposición (p. ej. "se desestima el recurso" puede indicar que era extraordinario). **Reevaluar si la vía-tipo merece ser CAMPO de salida o es solo un feature interno** del clasificador de dispositivo.
**Per saltum (art. 257 bis CPCCN) — diseñado y validado, NO aplicado:** se prototipó en v0.2 (regex 'per saltum' / 'salto de instancia' / '257 bis', **16 detectados**, vía 0,956 intacta, 0 casos ext/ord del gold reclasificados) y se **revirtió a v0.1** por decisión H132: la "primacía" sobre extraordinario es innecesaria para algo <1% del corpus, y un per saltum ES un extraordinario por salto de instancia (dejarlo caer en `recurso_extraordinario` no rompe nada). Re-aplicar solo si la vía-tipo prueba valor. Casos a revisar si se retoma: 339_p1254 (posible mención no-vía), 340_p1383 (per saltum local/provincial).
**Pendientes (anotados, no diseñados):**
  - **253 quejas sin vía** (de 2297): la queja es recurso de hecho por REX denegado (art. 285 CPCCN); imputar `extraordinario` rescataría la mayoría, pero **incierto si se puede capturar** de forma confiable (la minoría son quejas por ordinario denegado). Conecta con concedido-vs-queja (el eje del anuario).
  - **Originarios sin vía:** en competencia originaria (art. 117 CN) NO hay vía recursiva → `via_recurso=""` es CORRECTO. Usar `is_originaria` como eje para excluirlos. Conecta con la deuda de recalibrar `is_originaria`.
**Estado del fix:** per saltum revertido (diseñado, no aplicado); imputación quejas + exclusión originarios + decisión vía-como-campo NO diseñados.
**Referencias cruzadas:** `clasificador_via.py`, is_originaria/B010, B127 (capa-deriver hermana), H1 (certiorari criollo queja/concedido). H132. Sin ID histórico.

### M24 — `check_regresion` general: runner que englobe el harness del parser + el resto de checks deterministas

**Componente:** infra de tests (`scripts/tests/`).
**Origen / fuente del diagnóstico:** H138 (al sellar la capa-deriver, el usuario pide "un check regression general que englobe check regresion y al resto").
**Diseño propuesto (NO implementado):** runner de nivel superior que invoque y agregue los checks ya existentes, reportando un único pass/fail. Distingue regímenes por NATURALEZA del output, NO los mezcla:
  - **Byte-regression (refactor = misma salida):** `check_regresion.py` (parser, 5 CSV) **+ `csjn_editorial_indice_partes.csv`** (output determinista de `parser_editorial`, hoy NO cubierto por el harness — único gap real de byte-regression; ver abajo).
  - **Provenance/integridad:** `generar_manifiesto.py --verify` (63 artefactos).
  - **Correctitud de clasificadores (cambian POR DISEÑO):** accuracy-gold n300 (disposición/materia/etc.). **`materia` y `recursos` NO van a byte-regression** — recursos cambió en H138 con clasificador v1.05; un byte-golden les fallaría en cada tune. Su régimen correcto es accuracy-gold + manifest.
  - **Unit tests existentes (sintéticos, fixtures):** `test_construir_catalogo.py`, `test_cruzar_catalogo_y_mapa.py`, `test_detectar_paginas.py`, `test_clasificador.py`.
**Gaps a verificar EN DISCO antes de escribir el runner (no asumir):** (1) DÓNDE vive cada test (los `test_*` hacen `sys.path.insert(0, parent)` → deben estar pegados a su módulo); (2) `test_clasificador.py` importa `from csjnv11 import …` (`clasificar_tipo_voto`/`tipo_voto_sep`) — **huele a versión vieja monolítica**, verificar si está VIVO o es legacy (si es legacy NO va al runner); (3) baseline: ¿están TODOS en verde hoy? El runner no puede envolver tests rotos/stale.
**Sub-gap `indice_partes` en `check_regresion`:** el harness corre `parser.py` a un temp y compara 5 CSV; `parser_editorial` corre en la misma llamada (cwd=PIPELINE) pero `csjn_editorial_indice_partes.csv` NO está en `OUTPUTS`. Para agregarlo hay que confirmar que `parser_editorial` ESCRIBE al dir del `--output` temp (el docstring dice "aparte" → puede escribir a ruta fija; si es así, parametrizar primero). Hoy solo lo cubre el manifest (provenance), no la byte-regression de refactor.
**Estado del fix:** no diseñado en código (scope nuevo; requiere el inventario en disco de arriba). Diferido de H138 por ventana.
**Referencias cruzadas:** `check_regresion.py`, `generar_manifiesto.py` (v1.5), accuracy-gold n300, los 4 `test_*`. H138. Sin ID histórico.

### M26 — Refactor admisión/mérito: de-interleave de `outcome` en dos canales canónicos

**Componente:** parser (+ `derivar_recursos`, votos, `causa_inadmisibilidad`, CODEBOOK, Dataverse).
**Origen / fuente del diagnóstico:** H141 (escalado desde B129).
**Causa raíz:** `outcome` es un campo plano que conflaciona dos ejes —admisión (procedente/280/desestima) y mérito (revoca/confirma)— e `is_merit` cuelga de él. Resultado medido en disco (H141): **175** casos `disposicion=FONDO` ∧ `gate=no`, **153** `gate=sí` ∧ `disposicion≠FONDO`, `procedente` total **759** (casos donde el parser se quedó en admisibilidad). El deriver ya tiene la señal correcta (24/25 de B129 con `disposicion=FONDO` pero `es_revision_fondo=no`); la fix robusta no es parchar el deriver sino separar los canales en el origen.
**Diseño (LOCKED):** dos canales canónicos del parser — `admision` (multiclass) y `disposicion` (multiclass FINO) — + eje COARSE `{fondo, procedimiento, originaria}` como rollup. `is_merit = (disposicion ∈ fondo)`, con **fondo = revoca · deja_sin_efecto · confirma · modifica · nulidad sustantiva**. `disposicion` fino conserva los granulares (competencia, nulidad_concesion, aclaratoria, revocatoria, procesal); `procedimiento` = no-fondo, no-originaria (rollup). **Corte de nulidad (define el borde del fondo):** nulidad del auto de concesión = procedimiento; nulidad de la sentencia / de todo lo actuado = fondo. Reusa la detección existente (REE, no reinventa): `clasificador_disposicion` para mérito; consolidar `RE_GRANT` (admite) + cascade 280/ac4/desestima (inadmite) en `clasificador_admision.py` nuevo (fuente única). `outcome` → derivado legacy deprecado (opción B recomendada; A = corte duro abierto).
**Refinamiento doctrinal (H142, LOCKED por Guillermo):** `procedente`/`admisible` = SIEMPRE admisión, NUNCA fondo por sí (no indican ganador; el mérito y el ganador = el VERBO). `hace lugar` es OBJECT-DEPENDENT: **al recurso** = recurrente_gana (fondo, trae verbo atrás) / **a la queja** = admisión / a la cautelar/demanda = procesal/originaria. Material del canal admisión ya existe: `admisible` vive en `QUEJA_RESULTADO_PATTERNS` (parser l.766+, campo `queja_resultado`); fórmula canónica en el comentario de parser l.392-394. `is_merit = (disposicion ∈ fondo [+ grant_remand]) AND NOT originaria`.
**Estado de verificación:** `confirmado_cuantificado` (175/153/759 en disco, H141).
**Validador propuesto:** Fase 1 = A/B en disco que simula el de-interleave sobre los 5890 antes de implementar (flips de `is_merit`, resolución de los 175/153, distribución de `admision`/`disposicion`, eyeball). Después: re-golden consciente contra `cod_disposicion`/`cod_es_revision_fondo` + recomputar TODOS los κ + re-sellar manifest + republicar Dataverse.
**Estado del fix:** diseñado; **Fase 1 (A/B) CERRADA H142** (`scripts/diagnostico/H142/ab_deinterleave_fase1.py` v2 — 175/153/+22 reproducido en disco; doctrina lockeada; canal admisión armado de `queja_resultado`+`procedente`). Fase 2 (cirugía del parser) = próxima. Plan por fases en `PROMPT_H143_cirugia_parser.md`.
**Decisiones abiertas (tras H142):** `outcome` A (dura) vs B (blanda) — sin lock; value-set de `admision` (~1047 a clasificar + competencia 903 al coarse; material en `queja_resultado`); **perilla grant_remand** (dentro de fondo, rec.) y **guard originaria** (se queda, rec.) — pendientes de lock formal. **RESUELTAS H142:** `competencia` → bifurca originaria/procedimiento (Q2); `procedente`/`admisible` → admisión (nunca fondo).
**Referencias cruzadas:** B129 (origen), B127 (premisa bifásica refutada H139), B131 (nulidad/auto), HM-01, M19/M20 (κ se reabre). H141. Sin ID histórico.

### B132 — `_SYN_Q` no cubre "recurso de queja" → admisión de queja perdida en `queja_resultado`

**Componente:** parser (`QUEJA_RESULTADO_PATTERNS` / `classify_queja`, ~L766).
**Origen / fuente del diagnóstico:** H146 (object-aware del canal admisibilidad; fuga de `sin_marcador`).
**Causa raíz:** el sinónimo de queja `_SYN_Q` matchea `quejas?` / `presentación directa` / `recursos? de hecho`, pero NO la frase "recurso de queja". El patrón de admisión espera `(?:el\s+)?{_SYN_Q}`, así que "se declara admisible **el recurso de queja**" no dispara (el "el " consume y después viene "recurso", no la palabra queja) → `queja_resultado` queda vacío y el caso cae a `sin_marcador`.
**Diagnóstico / evidencia:** `331_p434` "se declara admisible el recurso de queja" → `queja_resultado=''`. Recuperado en H146 por el `RE_ADMITE_REX_TXT` del `clasificador_admision` (object ∈ {REX, queja}), pero el origen está en el parser. Cardinalidad sin cuantificar (grep de "recurso de queja" en `por_ello_text` pendiente).
**Estado de verificación:** `confirmado_caso_testigo` (1 caso; cardinalidad pendiente).
**Validador propuesto:** grep `recurso(s)? de queja` en `csjn_casos_textos.csv`; comparar contra `queja_resultado` no-vacío; agregar la alternativa a `_SYN_Q` y re-medir `queja_resultado` + `es_queja`.
**Estado del fix:** no diseñado (capa parser → fuera de M26 capa-deriver; commit separado).
**Referencias cruzadas:** H146, M26 (canal admisibilidad). Sin ID histórico.

### HM-01 — El gate de admisibilidad como aporte del corpus frente al SCDB (metodológico)

**Componente:** metodológico (CODEBOOK / tesis, capítulo metodológico).
**Origen:** H141 (encuadre del refactor M26).
**Contenido:** el SCDB deriva `partyWinning` de `caseDisposition` trabajando POST-gate (los cert denials no se colectan). corpus-csjn tiene el gate ADENTRO (art. 280 / certiorari criollo conviven en Fallos con el fondo) → debe DETECTARLO. La admisibilidad es una dimensión que el SCDB descartó; modelarla explícitamente (canal `admision` + flag de revisión de fondo) es la sofisticación específica del instrumento argentino. El refactor M26 (separación admisión/mérito) es su expresión arquitectónica.
**Destino:** sección de método del CODEBOOK (Fase 5 de M26) + tesis (relación con H1, certiorari criollo). Grepeable como `HM-01`.
**Materializado H142:** los dos gates YA están en el corpus — admisión de la queja en `queja_resultado` (campo H078) + procedencia del REX en `procedente`/`admisible`. El A/B confirma las dos vías: `procedente` 9% queja (REX concedido) vs `hace_lugar` 93% queja (recurso de hecho). `clasificador_admision` (Fase 2) los consolida; el de-interleave es la expresión arquitectónica de HM-01.
**Avance H146:** `clasificador_admision.py` v0.1 construido; HM-01 NO se modela como valores fusionados sino como el cruce `admisibilidad × es_queja` (la queja es modo de acceso TRANSVERSAL, no un valor del eje). Cuantificado en disco: la queja es transversal a la vía-tipo (98,5% REX, 30 ordinario), a la admisibilidad (admite 1598 / inadmite 624) y al mérito (revoca+deja 1412 / confirma 106); admitir la queja implica resolver el REX (193/1485 enuncian "procedente" explícito, 1235/1292 restantes resuelven al fondo).
**Referencias cruzadas:** M26, M20 (certiorari criollo queja 95% vs concedido 68%). H141.

### M27 — Vocabulario canónico de `causa_inadmisibilidad` sobre la taxonomía de la Secretaría de Jurisprudencia

**Origen:** H147. Fuente = tratado del REX de la **Secretaría de Jurisprudencia de la CSJN** (`documento__37_.md`, actualizado 11/06/2026), la misma Secretaría que edita los tomos del corpus.
**Fundamento (validez de constructo):** aterrizar `causa_inadmisibilidad` en el esquema sistemático de requisitos de admisibilidad de la Secretaría = operacionalizar la doctrina de admisibilidad de la Corte sobre las propias decisiones de la Corte (análogo al SCDB con sus dispositions). Reemplaza el vocabulario ad-hoc por categorías canónicas.
**Mapeo verificado (índice del doc):** 8 causas actuales mapean a categorías reales — extemporáneo §1.3.10, fundamentación §1.4.3, Acordada 4/2007 §1.5, desistimiento §2.1.11, caducidad §2.6, sentencia definitiva §4, art. 280, depósito (queja, art. 286). Rótulo de mootness confirmado: `CUESTION_ABSTRACTA` = "cuestión abstracta" / "falta de actualidad del agravio" (término de la Secretaría, NO cambia).
**5 GAPS (categorías Secretaría sin causa hoy):** interposición incorrecta / ante-quién §1.2.2 (queja→CSJN, REX→a quo = "tribunal equivocado"); salto de instancia / per saltum §1.2.7.3, §1.5.1.2.3; tribunal superior de la causa (Levinas, Fallos 347:2286); relación directa; introducción oportuna de la CF.
**Oportunidad medida (5890):** ~95/429 del cajón `INADMISIBLE_SIN_CAUSAL_EXPLICITA` llevan señal canónica detectable (depósito 43 sub-capturado · tribunal superior de la causa 19 · relación directa 15 · CF oportuna 13 · per saltum 6 · fundamentación 3). **EXPLORATORIO, cota superior, polisémico** → cada causal exige disciplina holding-vs-antecedente (el doc da el fraseo por sección).
**Validación cruzada:** el tratado confirma la polisemia de caducidad (§2.6.1 *se hace lugar al planteo* / §2.6.2 *se rechaza el planteo*) = el guard del detector caducidad de H147.
**Disciplina:** un detector por causal, fuente = su sección del doc, guard de polisemia, eyeball, **commit SEPARADO** (NO fundido al re-cableo M26 paso 3 — atomicidad: el re-cableo se valida por su A/B; cada causal nueva por su sección + eyeball). Conecta con las candidatas H092 (`sub_gate.py`, parser L608-610, nunca validadas) y la cola larga.
**Estado:** ABIERTO H147 (diseño + dimensionamiento). Construcción pendiente. Fuente: `documento__37_.md` (subir al arrancar).
**Referencias cruzadas:** H147, M26 paso 3, B133 (mootness), H092 (candidatas `sub_gate.py`).

### B134 — `clasificador_admision`: originarias leak a `inadmite` por precedencia de cascada

**Componente:** deriver (`clasificador_admision.py`, eje admisibilidad).
**Origen / fuente del diagnóstico:** H149 (auditoría del cajón `INADMISIBLE_SIN_CAUSAL_EXPLICITA`, gatillada por Guillermo: "son muchos los sin causa").
**Causa raíz:** en la cascada de `admisibilidad()`, la rama `is_originaria → no_aplica` (paso 4) va DESPUÉS del gate REX (paso 2, `outcome ∈ R_INADMITE`). Una originaria con `outcome="desestima"` (∈ R_INADMITE) se captura como `inadmite` antes de llegar a su rama. Doctrinal: en competencia originaria (art. 117) NO hay gate de admisibilidad — la Corte resuelve la acción en su instancia; "desestima" ahí es resolución, no rechazo de un REX → debe ser `no_aplica`.
**Diagnóstico / evidencia (5890):** 11 `is_originaria=1` en el cajón SIN_CAUSAL, 14 en todo `inadmite` (H230, v45.0; H149 midió 13). Los 13 de H149: `queja_resultado` vacío, `es_queja=0`, `outcome=desestima` → entran por el gate REX, no por queja. 9 limpios (via vacía, disposicion no_fondo/no_revision_*); 2 contradictorios (`331_p1432`, `348_p439`: `via_recurso=recurso_extraordinario`, que choca con originaria → o is_originaria es FP o la vía lo es).
**Estado de verificación:** `confirmado_cuantificado` (sobre 5890, en disco H149).
**Validador propuesto:** banco de los 13 + sample de is_originaria; eyeball de los 2 contradictorios sobre texto real.
**Estado del fix:** no diseñado. Reordenar precedencia (`is_originaria` pre-empta el gate outcome) **solo tras validar la calidad de is_originaria** — no flipear a ciegas (los 2 contradictorios avisan posibles FP). Magnitud chica (14, H230) — NO explica el cajón 473 (eso es M27 + diseño `no_revision_*`).
**Referencias cruzadas:** H149, M27, cajón SIN_CAUSAL, `clasificador_admision`. Sin ID histórico.

### M28 — `admisibilidad` es síntesis determinística, no detección (reframe de reliability + HM-01)

**Origen:** H149 (medición sobre 5890, gatillada por Guillermo: "el derivador de admisible no detecta nada").
**Hallazgo:** `admisibilidad` reproduce **99,86% (5882/5890)** por relabeling de `{outcome, queja_resultado, disposicion, is_originaria}`; detector propio (`RE_ADMITE_REX_TXT`) = 8 casos. El eje NO detecta — sintetiza señales que el parser ya detecta.
**Implicaciones:** (a) **CODEBOOK** — `admissibility` NO lleva κ directo; reliability COMPOSITIVA (κ upstream outcome/queja M19 + disposicion 0,912 + is_originaria), regla de síntesis auditada por cruce (sacó B134). (b) **HM-01** — la contribución vs SCDB es de MODELADO (eje explícito acceso-vs-mérito sobre detección del parser), NO un detector novedoso del derivador; el writeup debe decir "eje explícito", no "detector". (c) El **ciego de admisibilidad deja de ser requisito**. (d) Si se quiere detección propia del acceso (leer por_ello/considerando independiente de outcome), es un frente nuevo.
**Estado:** registrado H149; sin acción de código requerida (reframe de documentación + HM-01).
**Referencias cruzadas:** H149, HM-01, M19 (κ upstream), B134, M27. Sin ID histórico.

### M29 — Capa de partes (petitioner/respondent): derivar actor/demandado + tipificación [PRIORITARIA — insumo SCDB]

**Componente:** capa-deriver (nuevo, patrón `derivar_materia` / `clasificador_*`).
**Origen / fuente del diagnóstico:** H153 (al cerrar Ruta 1 de `parte_ganadora`: el detector de texto de M25 necesita el ROL procesal —quién recurrió— que hoy NO existe derivado).
**Motivación / fundamento (SCDB):** no hay data derivada de partes; solo la carátula en bruto. Derivar actor/demandado + tipificar (persona física / sociedad / Estado-organismo) habilitaría un eje estilo `decisionDirection` del SCDB y le daría a M25 el insumo de rol procesal que le falta para resolver las 7 inversiones de rol (la disposición favorece a una parte pero el recurrente está del otro lado).
**Insumos disponibles (cuantificado H153, 5697 fallos):** `case_name_cuerpo` con patrón `c/` = **59,0% (3362)**; `case_name_indice` cruzado al índice editorial = **100%** (`csjn_editorial_indice_partes.csv`, 11445 entradas); señales de tipo triviales = **1370** sufijo societario (SA/SRL) · **1351** organismo/Estado (ANSeS/AFIP/Provincia).
**Estado de verificación:** `confirmado_cuantificado` (insumos medidos en disco H153).
**Validador propuesto:** parseo actor/demandado sobre `c/` + tipificación por diccionario; cruce con el índice editorial para los que no traen `c/`; medir cobertura; banco = las 7 inversiones de rol de M25.
**Estado del fix:** **capa 1 (epílogo) APLICADA Y VALIDADA H154**; **PASO 4 (carátula `case_name_cuerpo`) APLICADO Y VALIDADO H156**; frente 3 (arrastre de zona) + capa-cuerpo tail pendientes.
**Implementado H156 — paso 4 (carátula del fallo):** `derivar_partes.py` v0.4→v0.5 agrega `derivar_de_caratula()` como 4º escalón de la cascada: cuando falla el epílogo (`sin_marcador_recurso`) o no hay zona (`sin_zona`), deriva el recurrente de `case_name_cuerpo` ("Recurso … deducido por X en la causa …") con `RE_MARK_CARATULA` (= marcador de recurso + terminador "en la causa/las causas/los autos") + `parse_parte` verbatim. Es la MISMA atribución de recurso del epílogo (Eje B, voz de la Corte) en otra ubicación canónica → NO viola la doctrina de los dos ejes (no mapea actor/demandado). Buckets nuevos: `caratula:recurso` (nombre) / `caratula:rol_sin_nombre` (rol pelado "la actora"/"la demandada" → rol conocido, nombre vía Eje A). Soft-check de la columna `case_name_cuerpo` (degrada si falta). **ADITIVO PURO probado por diff v0.4↔v0.5 en disco: 169 filas cambian, TODAS desde `sin_zona` (98) o `sin_marcador_recurso` (71) → carátula; 0 regresión sobre los 3641.** Cobertura: **recurrente_ok 3641→3749 (+108 nombre)**, `caratula_rol_sin_nombre` 61. **Mérito (2870): 88,4%→90,5%** (nombre 89,3% · nombre-o-rol 91,8% · sin recurrente 235 = 8,2%). Eyeball de los 108: limpios (Boggiano, Astiz, AFIP, Estado Nacional, multi). Manifest [CLEAN] 65. **Reconciliación del residual (1893):** no-mérito-no-originaria 1133 + originaria 525 + mérito-no-originaria 235 (gap real = capa-cuerpo tail); `is_originaria`=1 total 546. **Hallazgo:** el recurrente del residual vive en `case_name_cuerpo` (canónico), NO en el `.md` → solo la cola con carátula plana `X c/ Y` (extradición/avocación/REX-directo, ~235) necesita leer cuerpo (capa-cuerpo tail, menor ROI). **Desbloquea M25** (el `recurrente_rol` que pedía existe). Polish abierto: `parse_parte` no resuelve "la defensa de X".
**Implementado H154 — capa 1 (Eje B: recurrente/recurrido desde el epílogo):** dos scripts NUEVOS en `scripts/pipeline/` (capa-deriver, parser v22.0 intacto): `extraer_epilogos.py` v0.2 → `csjn_casos_epilogo.csv` (insumo persistido; lee `zonas`+`corpus/*.md` con el offset relativo verbatim de H055; emite 5697 fallos 1:1 con `epilogo_status` ok 4345/76,3% · sin_zona 1352 · archivo_no_encontrado 0); `derivar_partes.py` v0.2 → `csjn_casos_partes.csv` (output; lee el CSV de epílogos, no el .md → reproducible para Dataverse; deriva el recurrente con marcador flexible anclado a línea `^(Recursos?|Queja)…(interpuest|deducid) por X[, rol]`). Cobertura: **recurrente_ok 3633 (63,8% de fallos / 84% de epílogos)**, epilogo_sin_marcador 712, sin_epilogo 1352, no_aplica 193, multi_recurrente (flag) 149. Rol del recurrente (sobre 3633): sin_rol 2383 · penal 444 · demandada 368 · actora 343 · solo_letrado 45 · querellante 21 · codemandada 18 · por_derecho_propio 9 · coactora 2. `parse_parte` resuelve el sub-patrón letrado (`por derecho propio`, `, por <parte>`, `defensor de <parte>`, `solo_letrado`). Corrida en disco de Guillermo = idéntica al sandbox (3633 exacto). Manifest: 2 scripts a PIPELINE_SCRIPTS + 2 CSV a OUTPUTS (`generar_manifiesto.py` v1.7, 8→10 canónicos).
**Corrección de framing (H154) — DOS ejes de partes, no uno:** los insumos cuantificados arriba (`c/` 59% en `case_name_cuerpo`, índice editorial) describen el **Eje A actor/demandado**, que es la relación procesal de origen. El insumo que M25 necesita es el **Eje B recurrente/recurrido (= petitioner SCDB): quién apeló a la Corte**, y eso sale SOLO del epílogo editorial (marcador `Recurso … interpuesto por X` + `Traslado contestado por Y`), NO de la carátula. El actor/demandado del índice no define quién recurrió. Capa 1 = Eje B (hecha); el Eje A (cruce con el índice) queda como capa futura.
**Frentes pendientes (H154):** **frente 2 — formato viejo** (`Nombre del actor:`/`Parte demandada:`, ~365 de los 712 `epilogo_sin_marcador`: listan partes pero NO marcan quién recurrió → 2ª gramática, la de mayor ganancia de cobertura); **frente 3 — arrastre de zona** (~103: la zona `epilogo` agarró cuerpo; tocaría el parser → re-golden caro, evaluar ROI; cf. B117). Residual restante: `Profesionales:` 137, tribunal/otros 107. La verificación del gold de M25 (las 7 inversiones de rol) queda FUERA de M29 por decisión (no acumular incertidumbres; 7/7 dan recurrente legible, valida el Eje B).
**Marcador de casos contrapuestos:** `multi_recurso=si` ya marca el universo donde el recurrente-de-referencia es insuficiente → NO duplicar ese marcado en `parte_ganadora`.
**Referencias cruzadas:** M25 (le da el insumo de rol), HM-01 / SCDB, `csjn_editorial_indice_partes.csv` (Eje A, futuro), zona `epilogo` / B117 (frente 3), patrón `derivar_materia`. H153/H154. Sin ID histórico.

### M30 — Centralizar resolución de paths + orquestador de re-corrida downstream

**Componente:** infra del pipeline (`scripts/pipeline/`).
**Origen / fuente del diagnóstico:** H153 (al re-derivar `recursos.csv` por Ruta 1: cada script resuelve su raíz por su cuenta).
**Causa raíz:** paths hardcodeados y dispersos — `derivar_recursos` usa `HERE.parents[1]` + `ROOT/output/parser/`; `extraer_caso` ancla por marcador `scripts/pipeline/parser.py` + `ROOT/corpus`; el subsistema κ usa `parents[1]/golds/`. No hay fuente única de paths, y la profundidad de carpeta ya rompió builds antes (path fixes `parents[2]→[1]` en H152 por el move del κ).
**Diagnóstico / evidencia:** dispersión observada al tocar el deriver en H153 + los fixes de profundidad de H152.
**Estado de verificación:** `confirmado_caso_testigo` (los fixes de H152 + la dispersión observada H153).
**Validador propuesto:** módulo único de paths (`paths.py` / config) importado por todos los scripts de `scripts/pipeline/`; encima, un orquestador de re-corrida que propague el downstream del nodo que cambió (corpus→todo · parser→parser+derivers · deriver→solo ese deriver · detección→desde ahí abajo). Destraba además unificar los dirs `scripts/parser` vs `scripts/pipeline` + `output/`.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** **M24** (runner de *validación*; esto es de *ejecución* + paths — complementarios, NO duplicados), H152 (path fixes de profundidad), `derivar_recursos` / `extraer_caso` / κ. H153. Sin ID histórico.

### M31 — Zonificación de epílogo (y de zonas en general): delimitación heurística floja = deuda de escalabilidad/modularidad

**Componente:** parser (zonificador, `zonificar_bloque()` → `csjn_casos_zonas.csv`).
**Origen / fuente del diagnóstico:** H155 (al consolidar la capa de partes; cuantificación del over-capture de B117).
**Causa raíz:** la asignación de zonas es heurística por bloque y no tiene control de calidad de frontera. La zona `epilogo` sobre-captura cuerpo/considerando (B117): **478 zonas con wc>200, 205 >1000, max 19788**, vs mediana 58 de un epílogo limpio. No es el caso testigo aislado `329_p595` — es **transversal** (~7-20% por tomo, sin corte de época). El zonificador no distingue el pie editorial real del cuerpo arrastrado.
**Impacto (por qué es deuda aunque hoy no muerda):** la capa de partes es ROBUSTA al desprolijo porque `RE_MARK_REC` ancla al footer (line-anchored + case-sensitive) — H155 verificó **0 corrupción de derivación**. PERO esa robustez es del *consumidor*, no de la *fuente*: cualquier capa futura que consuma el contenido de `epilogo_text`, los `wc_*` por zona, o las fronteras de zona, **hereda el desprolijo y tiene que defenderse sola**. A medida que el repo madura y más derivers cuelgan de `zonas`, una delimitación floja acopla a todos los consumidores a su ruido = costo de **escalabilidad y modularidad**. Es Escalable/Elegante (REE), no funcional-urgente.
**Estado de verificación:** `confirmado_cuantificado` (478 zonas, H155).
**Validador propuesto:** endurecer la frontera del zonificador (¿el epílogo arranca SOLO en el pie editorial — `Recurso … interpuesto por` / `Tribunal de origen` / `Nombre del …` / `Profesionales:` — y no en el cuerpo?); población de prueba = `wc>200`; A/B contra el golden. Antes de tocar el parser: muestrear los **189 de mérito-sin-zona** (B117) para acotar el recupero real.
**Estado del fix:** no diseñado. Toca el zonificador (parser) → re-golden. ROI funcional bajo (no recupera Eje B, no corrompe nada hoy); se justifica por base limpia + escalabilidad/modularidad = decisión de valor, no de ROI inmediato.
**Referencias cruzadas:** **B117** (síntoma puntual cuantificado), **M09** (detección sin constraint de zona — deuda arquitectónica previa), **M10** (zonificar mayoría vs votos), familia **B009** (merge come-varios-casos), H155. Sin ID histórico.

### M32 — Clasificador de TIPO SCDB (petitioner/respondent): del nombre a la categoría de Spaeth

**Componente:** capa-deriver nueva (consume `csjn_casos_partes.csv` de M29).
**Origen / fuente del diagnóstico:** H156 (al precisar el crosswalk SCDB con Guillermo: `partyWinning` ≠ `petitioner`/`respondent`; M29 da el NOMBRE, falta el TIPO).
**Motivación / fundamento (SCDB):** SCDB codifica `petitioner`/`respondent` como **TIPO categórico** (~200-300 clases: Estado federal / Estado provincial / empresa / persona física / imputado / agencia de gobierno / asociación / sindicato …), NO como nombre libre. Es lo que habilita las cuentas comparadas ("¿cuántas veces gana el Estado vs un particular?"). M29 da nombre + `recurrente_rol` (procesal: actora/demandada/penal); el TIPO es una clasificación distinta (por naturaleza de la parte) que **no está en el texto** — es conocimiento del mundo, requiere clasificación inteligente, NO regex. Llena el gap "petitioner/respondent prospectivo" del CODEBOOK §10 (crosswalk SCDB).
**Complicaciones:** (a) misma entidad con mil grafías (AFIP / A.F.I.P. / Administración Federal de Ingresos Públicos / DGI); (b) ambigüedad real (un "Estado Nacional – Ministerio de X" ¿es Estado federal o agencia federal?); (c) cola larga (empresas y personas que ningún diccionario lista → clasificar por rasgos: sufijo SA/SRL → empresa, patrón nombre-apellido → persona física, "Colegio de" → entidad profesional).
**Estado de verificación:** `confirmado_caso_testigo` (la estructura SCDB partyWinning ⊕ petitioner/respondent es firme; la lista EXACTA de códigos de Spaeth hay que verificarla contra su codebook antes de fijar el crosswalk §10).
**Validador propuesto / opciones de arquitectura:** (1) **diccionario + reglas** (gazetteer de entes públicos + heurísticas de sufijo/patrón) → determinístico, auditable, reproducible para Dataverse, pero techo bajo en la cola larga; (2) **LLM como clasificador** → cubre la cola larga, pero ROMPE el determinismo REE/Dataverse (reproducibilidad bit-a-bit) — exigiría congelar salidas, versionar prompts, validar con κ; (3) **híbrido (RECOMENDADO)** → diccionario+reglas resuelven el 80% obvio y barato (Estado/provincias/AFIP), solo el residuo va a modelo con revisión humana sobre la fracción dudosa; salidas congeladas + κ.
**Estado del fix:** no diseñado. **Capa NUEVA grande, NO un fix** — va DESPUÉS de M25. Antes de codear: confirmar la taxonomía de códigos de Spaeth para el crosswalk.
**Referencias cruzadas:** **M29** (le da el insumo nombre+rol), **M25** (partyWinning, la otra mitad SCDB), CODEBOOK §10 (gap petitioner/respondent prospectivo), HM-01 / crosswalk SCDB. H156. Sin ID histórico.

### M33 — Derivación de rol por carátula (epílogo con nombre, sin rol)

**Componente:** capa-deriver (`derivar_partes.py`, nuevo paso post-epílogo).
**Origen / fuente del diagnóstico:** H162 (al medir por qué los `(sin rol)` son 2138, a raíz de la pregunta de Guillermo).
**Causa raíz:** el rol procesal del recurrente suele estar en la carátula del cuerpo ("Recurso … deducido por la actora en la causa X c/ Y"), no en el epílogo editorial. El PASO 4 (carátula) solo dispara cuando el epílogo no trae marcador; cuando el nombre vino del epílogo SIN rol, nunca volvemos a la carátula a leer el rol aunque esté disponible.
**Diagnóstico / evidencia:** de los 2138 `(sin rol)` → **531 con rol leíble directo de la carátula** (`RE_MARK_CARATULA`+`_rol` dan "la actora"/"la demandada"; muestra: `Ferrocarriles Metropolitanos S.A.`+"la demandada", `Y.P.F. S.A.`+"la actora"); 573 con marcador de carátula pero sin rol legible ("X c/ Y" directo); 1034 sin marcador de recurso en la carátula. Los `(sin rol)` son ~98,5% estructurales (el epílogo no declara rol), no parse roto; solo 31 tienen palabra-de-rol en el clause del epílogo sin capturar (varios roles NO modelados: ejecutado, Defensor del Pueblo, Fiscalía de Estado; recuperables reales `337_p307` "actor en autos", `337_p675` "apoderada de la actora").
**Estado de verificación:** `confirmado_cuantificado` (H162).
**Validador propuesto:** nuevo paso que, cuando hay nombre del epílogo sin rol, lea el rol de la carátula reusando `RE_MARK_CARATULA`+`_rol`+`_nombre_desde_causa`. **Guard de consistencia OBLIGATORIO:** asignar el rol SOLO si el recurrente nombrado por el epílogo cae del lado del `c/` que ese rol elige; si discrepa → dejar `(sin rol)`. Consistencia medida: ~415 caen del lado correcto, **61 discrepan** (multi-parte / terceros / el nombre es el letrado), 31 ambiguos. Etiquetar `partes_fuente` propio (p.ej. `epilogo:nombre+caratula:rol`) para auditar. Impacto estimado: +~415 roles (rol-cobertura de recurrente_ok ~44%→~55%). Validar el guard contra los 61 antes de sellar.
**Estado del fix:** diseñado, no aplicado. **Población +3 H187 (B145 colateral):** los flips caratula→epilogo del fix B145 perdieron el rol que la carátula sí daba (329_p4659, 334_p1804, 348_p879: actora→∅) — exactamente el gap de esta entrada, ahora con testigos frescos. 344_p645 (Omint, sucesora por fusión) queda FUERA del alcance: el nombre del epílogo no figura en la carátula → el guard de consistencia lo deja (sin rol), conservador correcto — límite conocido a documentar al implementar.
**Referencias cruzadas:** **M29** (la capa de partes que da el nombre), `derivar_de_caratula`/PASO 4 (la maquinaria que se reusa), **M25**/**M32** (consumen el rol), fila "rol por carátula" del Tablero, **B145/H187** (población nueva). H162. Sin ID histórico.

### M34 — Re-clasificar rol-only → `rol_sin_nombre` (corregir inflación de `recurrente_ok`)

**Componente:** capa-deriver (`derivar_partes.py`: `derivar_de_epilogo` + `_registrar`).
**Origen / fuente del diagnóstico:** H162 (efecto secundario medido del handler de inversión, bump 1).
**Causa raíz:** ~80 casos "la actora, representada por la Dra. X" (la parte no se nombra en el epílogo, solo el letrado) cuentan hoy como `recurrente_ok` con nombre "la actora" — un rol restado como si fuera nombre. El handler de inversión (v0.14) ya los detecta y los vacía, pero, por la restricción de bump 1 (solo recuperación de nombre, 0 cambio de métrica), quedan como recurrente_ok con nombre vacío en vez de `rol_sin_nombre`.
**Diagnóstico / evidencia:** mérito-con-nombre honesto ≈ **90,7% (2604/2870)** vs 92,8% reportado (coincide con la cota estricta "nombre-o-rol-real = 90,7%" ya anotada en el Tablero, fila "frente consolidado"). Re-clasificar mueve `recurrente_ok` ~−80 y mérito ~−57. ~78 PURO ROL + 2 (apoderado/representación) — todos genuinamente sin nombre de parte recuperable del epílogo (el nombre vendría de la carátula/Eje A).
**Estado de verificación:** `confirmado_cuantificado` (H162).
**Validador propuesto:** en `derivar_de_epilogo`, si `parse_parte`→("", rol) con rol presente, setear `partes_fuente="epilogo:rol_sin_nombre"`; en `_registrar`, contar `partes_fuente` que termine en "rol_sin_nombre" dentro del bucket `caratula_rol_sin_nombre` (rol_sin_nombre). Diff esperado: recurrente_ok 3845→~3765, mérito 2664→~2607.
**Estado del fix:** diseñado, no aplicado. **Mueve un canónico de cobertura → requiere OK explícito de Guillermo.**
**Referencias cruzadas:** bump 1 / handler de inversión (lo destapó), **M33** (complementario: M34 limpia el accounting del nombre-ausente, M33 recupera el rol), CODEBOOK (la cifra de cobertura publicada). H162. Sin ID histórico.

### M35 — `csjn_editorial_indice_partes.csv`: output FÓSIL — demover

**Componente:** output canónico (`output/parser/`) / manifiesto de procedencia (`generar_manifiesto.py`) / atribución a `parser_editorial.py`.
**Origen / fuente del diagnóstico:** H166 (crosscheck del índice de partes vs corpus + triple verificación del productor: fuente de `parser_editorial`, grep recursivo, tabla del manifiesto).
**Causa raíz:** el CSV **no lo emite ningún script de la cadena**. Productor real = `scripts/auditoria/H061/crosscheck_indice_partes.py` (one-shot), que importa `parsear_indice_partes` — función **ELIMINADA en H061** (verificada ausente en `parser_editorial.py` y `construir_catalogo.py`). Por tanto el output es un **fósil que no se regenera**. El manifiesto (**línea 115**) lo atribuye INCORRECTAMENTE a `parser_editorial.py`, que es librería de `parser.py` (expone `clasificar_editorial`, NO emite CSV — verificado en `MAPA.md`).
**Diagnóstico / evidencia (medido en disco H166, RE-REPRODUCIDO H167):** vs `catalogo.csv` (extracción robusta del MISMO índice oficial) — **MISS = 0**; **478 EXTRA**, los 478 EN `catalogo.csv`, **478/478 con `nombres_indice` poblado**. **Reproducción H167 sobre el corpus actual (5890), no testimonio (regla #27/#28):** el censo casos-vs-fósil (`caracterizar_extra_indice.py`, escape-hatch argv) da EXTRA=478 (120 esperado + **358 SOSPECHOSOS** = mérito que el índice debería listar); el crosscheck nuevo `caracterizar_extra_vs_catalogo.py` (reúsa `pag()`/`NO_MERITO`/`esperado` del censo, anclado por `.git`) confirma **478/478 EXTRA y 358/358 SOSPECHOSOS en catalogo con `nombres_indice` poblado, 0 fuera** → `[VERDE]`: catalogo cubre lo del fósil. El fósil es redundante E INCOMPLETO frente al catálogo (los 358 son drops del fósil que el catálogo sí lista con partes). NO es FP del parser.
**Estado de verificación:** `confirmado_cuantificado` (reproducido en disco H167).
**Validador APLICADO (H167):** ① `generar_manifiesto.py` v1.7→v1.8 (sacada la tupla del fósil de `OUTPUTS`, **10→9 outputs**); `--verify [CLEAN] 64 artefactos` (46 corpus + 5 vocab + 4 inputs + 9 outputs); `check_regresion [CLEAN]` 5890 (no dependía del fósil — L13 era comentario, no contrato). ② fósil **relocado y trackeado** en `archivo/fosiles/csjn_editorial_indice_partes.csv` (ya estaba ahí de antes, `LastWriteTime` 23/5; el `git mv` falló porque era **untracked**, no por gitignore). ③ redundancia reproducida (ver evidencia). Caracterización conservada en `scripts/auditoria/H166/caracterizar_extra_indice.py`; crosscheck en `scripts/auditoria/H167/caracterizar_extra_vs_catalogo.py` (one-shot, `auditoria/` gitignored → no commiteado, Opción A).
**Estado del fix:** **① ② ③ APLICADOS y probados H167. ④ Dataverse PENDIENTE → ver entrada M35-④** (de-publicar a mano + subir manifest v1.8; el publicado quedó atrás, 10 outputs / manifest viejo). Deuda menor destapada: **D-anchor** — el anclaje `REPO = Path(__file__).resolve().parent` de `caracterizar_extra_indice.py` (y probable de `H061/crosscheck_indice_partes.py`) ancla a la carpeta del script, no a la raíz (de ahí el FATAL); el crosscheck nuevo ya usa el patrón `.git`-anclado.
**Referencias cruzadas:** M14 (manifiesto de procedencia — la atribución incorrecta vive ahí), M29/M32 (capa de partes, output adyacente), `MAPA.md` (grafo que destapó el huérfano). H061 (origen del productor muerto), H166. Sin ID histórico.

### M36 — Frontera del harness de regresión: los derivers no tienen golden

**Componente:** `scripts/tests/check_regresion.py` (harness de regresión del parser).
**Origen / fuente del diagnóstico:** H166 (instalación de los gates de cierre; lectura del golden existente).
**Causa raíz:** el golden de `check_regresion.py` cubre SOLO los **5 CSV que emite `parser.py`** (`csjn_casos`, `_textos`, `_votos`, `_zonas`, `_editorial`). Los **5 outputs de los derivers corren SIN red**: `csjn_casos_partes` (M29/M32), `csjn_casos_materia`, `csjn_casos_recursos`, `csjn_casos_epilogo`, `csjn_editorial_indice_partes` (este último, fósil → M35). Un cambio en cualquier deriver no lo agarra ninguna regresión congelada — la disciplina de byte-identidad que protege al parser no existe para la capa de derivación.
**Diagnóstico / evidencia:** verificado leyendo el script en H166 — `--make-golden` y la comparación operan sobre los 5 del parser; ningún deriver está en el set. (Cada bump de `derivar_partes` se validó a mano corriendo el script real end-to-end — verificación ad-hoc por sesión, no harness.)
**Estado de verificación:** `confirmado_cuantificado` (cobertura 5/10 outputs).
**Validador propuesto:** extender el golden a los outputs de derivers (requiere fijar la invocación canónica de cada deriver + sus inputs, ya mapeada en `MAPA.md`). Decisión: ¿golden por deriver, o un solo runner **M24** que los englobe?
**Estado del fix:** diseñado (alcance), no aplicado. H230: sigue sin aplicar, y el re-sello automático de `correr_pipeline.py` lo agrava (en un clon, si `--verify` falla re-sella y termina en [CLEAN] 65 con salida 0, y los 5 CSV de los derivers no se comparan contra nada; ver M70).
**Referencias cruzadas:** **M24** (runner general — superconjunto natural), M14 (manifiesto: sella los 10 outputs por hash pero NO compara contenido), `MAPA.md`. H166. Sin ID histórico.

### M37 — BITACORA atrasada respecto del código (H164–H165 sin documentar)

**Componente:** documentación de proceso (`BITACORA.md`).
**Origen / fuente del diagnóstico:** H166 (al fijar el número de sesión para el cierre).
**Causa raíz:** la BITACORA llega documentada hasta **H163**, pero los changelog de los scripts ya referencian **H165** (`derivar_partes` v0.15→v0.17, B136). Al menos dos sesiones (H164, H165) tocaron código pero no se escribieron en BITACORA — el relato quedó detrás del disco. Esto rompe la deducción del número de sesión por conteo desde la BITACORA (H166 se fijó por confirmación manual, no por inferencia).
**Diagnóstico / evidencia:** `Select-String -Path scripts\pipeline\*.py -Pattern 'H1[0-9][0-9]'` → máx H165; último `## H` en BITACORA → H163. Gap = H164, H165.
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** backfill de H164–H165 en BITACORA reconstruyendo desde los changelog de `derivar_partes` (conservan el detalle de cada bump) + el encabezado "Última actualización" de este archivo. Refuerza la regla de conducta: la BITACORA es **testimonio** que puede quedar viejo.
**Estado del fix:** no diseñado (backfill pendiente).
**Referencias cruzadas:** encabezado de este archivo (registró H165 vía "Última actualización", ahora reemplazado por H166), changelog de `derivar_partes`. H166. Sin ID histórico.

### M38 — Disparo de los gates de cierre: pre-commit vs paso del cierre

**Componente:** `scripts/tests/` (los gates de H166) + protocolo `cierre-sesion-corpus`.
**Origen / fuente del diagnóstico:** H166 (instalación de los gates).
**Causa raíz:** los gates (`check_allowlist_paths`, `check_append_only_docs`, `check_version_bump`, `gate_manifiesto`, + `check_regresion` ya existente, + golden) están instalados y probados en ambos sentidos, pero **standalone** — hoy se corren a mano. Falta decidir el disparo: (a) framework `pre-commit` (hook automático por commit) vs (b) un paso explícito del protocolo `cierre-sesion-corpus`. Trade-off: pre-commit es automático pero agrega dependencia + fricción por commit; el paso del cierre es explícito pero depende de no saltearlo.
**Estado de verificación:** `confirmado_cuantificado` (gates probados; mecanismo de disparo abierto).
**Validador propuesto:** decidir (a) vs (b). Si (a): `.pre-commit-config.yaml` con los gates como hooks locales. Si (b): agregar el bloque de comandos al skill `cierre-sesion-corpus` como Gate de salida.
**Estado del fix:** no diseñado (decisión pendiente de Guillermo).
**Referencias cruzadas:** **M24** (runner general — los gates serían sus clientes), skill `cierre-sesion-corpus`. H166. Sin ID histórico.

### M40 — Backlog de la auditoría REE H170: divergencias, robustez y elegancia del pipeline (D2-D6 / R2-R5 / E1-E2)

**Componente:** transversal (`scripts/pipeline/` completo).
**Origen / fuente del diagnóstico:** H170 (ejes 2+3 de la auditoría, informe completo en BITACORA H170). D1 se ejecutó (→ M39); R1 quedó absorbido en B135. El resto, priorizado:
- **D2:** `RE_DISP_INOFICIOSO` DIVERGIDO — parser L498 SIN el lookahead B129, clasificador CON; hoy acoplado-por-suerte vía el guard disposicion∉fondo. Testigo colateral H170: 337_p850 (variante «recursos de hecho» que ningún lookahead cubre del lado parser).
- **D3:** `_FONDO` en 4 copias, 1 divergente (`derivar_recursos.main` DISPVALS sin `grant_remand_implicito`, L131) → exportar desde `clasificador_disposicion`, una fuente.
- **D4:** familia 280/ac4 duplicada parser L277-318 ↔ `clasificador_causa` → dedup ANTES de la recalibración post-B010 (eje 5 de la auditoría, nunca ejecutado).
- **D5:** asimetría de normalización intra-deriver — `causa` usa `_prep` (sin banner mask), disposicion/via/admision usan `norm()` (con banner) → un 280 partido por running-head cae a `SIN_CAUSAL`. **RE-JERARQUIZADO H170:** el guionado+banner también parte la señal de originaria (B135 sub-causa b, verificado 337_p234) → D5 es condición previa del paso 1 de M39, no solo consistencia.
- **D6:** doble gramática del pie editorial (`extraer_epilogos` RE_PIE_* vs `derivar_partes` RE_MARK_*) sin test de contrato → conecta M36/M24.
- **R2:** fallback D silencioso de `clasificar_tipo_voto` L1663 → es el audit B137 (instrumentar rama).
- **R3:** writers upstream SIN `lineterminator="\n"` (cruzar L377/385/409, detectar_paginas L617-676, construir_catalogo L526/535) → CRLF, misma clase que el bug que H111 fixeó downstream; produce `--verify FAIL` espurio en re-corridas.
- **R4:** `derivar_recursos` accede columnas a pelo (is_originaria, queja_resultado, outcome, dictamen_presente) sin REQUIRED check (extraer_epilogos/derivar_partes SÍ validan).
- **R5:** merge de `derivar_recursos` L78 sin assert de cardinalidad.
- **E1:** changelogs inline monstruo (~9k chars en `__version__` de parser.py y derivar_partes.py) → mover a CHANGELOG, dejar entrada vigente.
- **E2:** fuente de `cruzar_catalogo_y_mapa.py` en CRLF.
**Estado de verificación:** `confirmado_caso_testigo` (cada ítem con línea citada en el informe de BITACORA H170; ninguno cuantificado corpus-wide salvo lo absorbido por M39/B135).
**Estado del fix:** no diseñado; triage por ROI pendiente. D5 sube de prioridad por M39.
**Referencias cruzadas:** M39, B135, B137, B129, M36, M24, post-B010, H111. H170. Sin ID histórico.

### M41 — Deriva del schema de directorios: salidas de diagnóstico fuera del árbol canónico

**Componente:** estructura de directorios del repo + gate `check_allowlist_paths` (H166) + skills apertura/cierre-sesion-corpus.
**Origen / fuente del diagnóstico:** H172 (Guillermo, al cerrar la sesión — «cuando extrajimos casos no estuvimos respetando el schema»).
**Causa raíz:** las extracciones de diagnóstico (`extraer_caso.py --out …`) se vienen escribiendo en `diagnostico/_extraidos/HXX/` **en la raíz del repo** — una carpeta que NO pertenece al schema. El precedente lo fijó H171 y H172 lo siguió sin cuestionarlo (deriva por imitación de sesión previa). Los SCRIPTS de diagnóstico están bien ubicados (`scripts/diagnostico/HXX/`); son las SALIDAS las que quedaron fuera. Existió una carpeta histórica `outputs/diagnostico/HXX` que también quedó en desuso. La regla de directorios (documentada, «no crear archivos fuera del schema sin preguntar») no la verifica ningún gate → se erosiona en la práctica: H171 y H172 son la prueba.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` — `diagnostico/_extraidos/H171/` (10 archivos) y `diagnostico/_extraidos/H172/` (15: extraídos + `b135_flips*.csv`) estaban en la raíz (medido H172 antes de la eliminación). `check_allowlist_paths` (gate H166) no incluye la raíz `\diagnostico\` en su lista de rechazo. Descubierto además: existe `archivo/exploratorios/diagnostico/` (fósiles) y `scripts/diagnostico/_extraidos/{H094,H095}/` (forma legada del agrupador) — el árbol tenía TRES `diagnostico/` distintos, fuente de la ambigüedad que causó la deriva.
**Validador propuesto / decisión pendiente de Guillermo:** (1) **destino canónico** de las salidas de diagnóstico — propuesta: `output/diagnostico/HXX/` (consistente con el árbol `output/`), manteniendo scripts en `scripts/diagnostico/HXX/`; confirmar o elegir otro. (2) **enforcement estructural**: agregar la raíz `\diagnostico\` a lo que `check_allowlist_paths` rechaza + una línea en los skills apertura/cierre-sesion-corpus (la regla que no verifica un gate se erosiona).
**Estado del fix:** **parcialmente EJECUTADO H172 con incidente de pérdida.** La carpeta fuera-de-schema `diagnostico/` (raíz) fue eliminada — objetivo cumplido. PERO: los extraídos de H171/H172 (`.md` + `b135_flips*.csv`) **NUNCA estuvieron trackeados en git** (`git ls-files diagnostico/` vacío — el diagnóstico no se versiona), y un `git mv` que falló con «source directory is empty» fue seguido de `Remove-Item diagnostico -Recurse -Force`, que **borró los archivos físicos sin papelera** (Remove-Item no usa recycle bin). **Pérdida sin consecuencia material:** los extraídos son 100% regenerables (`extraer_caso.py` sobre el corpus intacto) y toda la adjudicación analítica ya estaba destilada en DEUDA/BITACORA/CHANGELOG (clases F1-F6, IDs, veredictos por caso). No se regeneraron (no aportan sobre lo documentado). **REGLA NUEVA reforzada por el incidente:** (i) todo lo de una sesión de diagnóstico vive en `scripts/diagnostico/HXX/` (script + extraídos + CSV juntos — regla confirmada H172; el `_extraidos/` agrupador de H094/H095 queda como forma legada, no se replica); (ii) **NUNCA `Remove-Item -Recurse -Force` sobre una carpeta sin correr `git status` antes** — los archivos no-trackeados no tienen red; si hay algo que conservar, trackearlo o moverlo primero. **Pendiente H173:** wiring del enforcement (agregar raíz `\diagnostico\` a `check_allowlist_paths`; línea en skills apertura/cierre); consolidar `_extraidos/H094`+`H095` a `scripts/diagnostico/H094|H095/` (limpieza diferida, no urgente).
**Constancia H173 — WIRING EJECUTADO (gate v1.2).** El diagnóstico original era impreciso en el mecanismo: `diagnostico/` de raíz YA era rechazable (allowlist, no está en `TOP_DIRS_OK`); el gate no lo VEÍA. Dos capas de ceguera: (1) v1.0 solo miraba trackeados/staged → v1.1 sumó untracked no-ignorados (`git ls-files --others --exclude-standard`) en ambos modos; (2) el PoC en disco siguió [CLEAN] → causa real: el `.gitignore` oculta la zona a propósito (L42 `scripts/diagnostico/*` + `!README.md`, L50/53 `/diagnostico/` duplicada) — **política deliberada del repo público: el scratch de diagnóstico no se publica** (confirmado por Guillermo; `git ls-files scripts/diagnostico` = solo H109 + README). v1.2 resuelve sin violar la política: `_fs_toplevel()` audita el **primer nivel del working tree en disco** (raíz real vía `git rev-parse --show-toplevel`), esté trackeado/untracked/**ignorado**, marcado «(en disco, ignorado o no)»; deliberadamente NO camina el árbol → el scratch en `scripts/diagnostico/HXX/` sigue legítimo, ignorado y sin flagear. Validación EN DISCO: fixture `diagnostico/PoC/test.md` → [FAIL] en `--all` y staged; borrado → desaparece del reporte. **Efecto colateral valioso: el gate destapó 4 residentes fuera de schema antes invisibles.** Triage: `.env` → `ROOT_FILES_OK` [SECRETS]; `.tmp.driveupload/` → `TOP_DIRS_OK` [SYNC — transitoria de Google Drive for Desktop; nota: el repo vive en carpeta sincronizada, relevante para el incidente Remove-Item de esta misma entrada]; `muestra_zona_epilogo.csv` (scratch H155, cf. comentario `.gitignore` L55) → BORRADO (regenerable); `docs/` (PIPELINE.md 126kB pre-deprecación + analisis_forense 254kB + GRAMATICA_DEL_FALLO + changelog_parser + figuras H025) → [COMPLETAR: resolución — destino natural `archivo/docs/`, verificar duplicación con `PIPELINE_v1.md` por hash antes de mover]. Pendientes menores: línea en skills apertura/cierre (texto propuesto entregado H173, pega Guillermo); dedup de `/diagnostico/` en `.gitignore` (L50/53) o eliminación de la regla (el gate ya la cubre); decisión sobre publicar `extraer_caso.py` (herramienta canónica citada en CODEBOOK, hoy ignorada por L42 — `!scripts/diagnostico/extraer_caso.py` si se quiere reproducibilidad externa).

**Referencias cruzadas:** `check_allowlist_paths` (H166), M38 (disparo de los gates de cierre — mismo problema de enforcement no automático), skills apertura/cierre-sesion-corpus, directriz de schema del system prompt del proyecto. H172, H173. Sin ID histórico.

### M44 — Vista normalizada por línea para la Pasada 1 del zonificador (geometría preservada)

**Componente:** parser (`zonificar_bloque`, Pasada 1 — transversal a TODAS las anclas).
**Origen / fuente del diagnóstico:** H183 (adjudicación F1 de B117: los 3 FN aceptados son la clase «verbo del pie ausente o partido por wrap/soft-hyphen en la línea disparadora»). Formulación de Guillermo: leer deshifenado pero conservando las líneas-mapa.
**Causa raíz:** todas las regex de anclas de la Pasada 1 matchean línea por línea sobre el CRUDO; el wrap del OCR parte palabras clave (verbo del pie → B117-FN; firma de juez → B126; banner → familia M21) y una regex de una línea no puede verlas. La deshifenización existente (deuda #3: `extraer_epilogos`/`derivar_partes`) corre DESPUÉS de decididas las zonas — sanea el contenido, no la frontera.
**Diseño propuesto:** vista sombra por línea, geometría intacta: `bloque_norm[k] = bloque[k] + completación tomada del arranque de bloque[k+1]` solo si `bloque[k]` termina en guión/soft-hyphen (variante: lookahead acotado de línea siguiente cuando el arranque `^Recursos?/Queja` no cierra gramática). `len(bloque_norm) == len(bloque)`: índices, spans, `wc_*` y golden siguen computándose sobre el crudo — nada aguas abajo se entera. **NO deshifenar el corpus ni el bloque de verdad** (unir líneas rompe `mapa_paginas` / `linea_inicio` / spans / golden — descartado en H183).
**Superficie conocida:** los 3 FN de B117 (348_p61 soft-hyphen · 338_p1084 verbo en línea siguiente · 331_p793 solo parcial) + recuperos probables en B126 (firmas partidas) + **sub-clase H184 «contra pre-verbo» (dirección FP):** 340_p437 «Queja contra el Gobierno de Argentina presentada por el Sindicato» = cita de queja OIT en el cuerpo que RE_EPILOGO_MARKER 26.1 acepta vía gram_v2 (único FP residual de B117, aceptado documentado); discriminador candidato: «contra» entre el token de arranque y el verbo del pie nunca aparece en los 34 testigos genuinos — medir con PoC, no parchear ad-hoc. CUIDADO: cambia el matching de TODAS las anclas a la vez → diff ancho, hoy sin medir.
**Estado de verificación:** `confirmado_caso_testigo` (los 3 FN leídos en disco, H183).
**Validador propuesto:** PoC read-only con y sin vista sombra sobre los 5697 (patrón `poc_b117_superficie` v0.2, que ya trae la escalera y los testigos): flips de anclas POR TIPO + adjudicación del delta. Recién después, decidir alcance (¿solo epilogo_marker, o todas las anclas?).
**Estado del fix:** no diseñado en código. **NO acoplar a F2 de B117** (decisión H183: F2 va pura para que el diff tenga un solo culpable posible); unidad propia post-F2.
**Referencias cruzadas:** B117 (origen, 3 FN), B126 (beneficiario probable), M21 (banner partido, clase hermana), deuda #3 (deshifenización downstream). H183. Sin ID histórico.

### M45 — Explorador v8: adjudicar poblaciones de gramática de zonas — FASE 1 ADJUDICADA H188 (lazy-load pendiente)

**Componente:** explorador (`scripts/explorador/exploradorv8.py`, herramienta no canónica); el hallazgo escaló a bugs del parser (B147/B148/B149).
**Origen / fuente del diagnóstico:** H186 (calibración del instrumento nuevo «gramática de zonas» sobre los CSVs reales de H185).
**Diagnóstico / evidencia:** dos banderas destapan poblaciones nunca miradas: **epílogo-no-terminal = 154** y **firma-antes-de-dispositivo = 179**.

**Adjudicación FASE 1 (H188) — instrumento validado en disco + ambas banderas resueltas:**
- **Validación del instrumento (pendiente H186/H187 «primer uso en disco»):** ambas banderas reproducen EXACTO (154/179) reimplementando `compute_zona_metrics._flags` sobre `zonas.csv` real. El cómputo de bandera del explorador queda verificado; el explorador NO zonifica (Lección H045, lee la columna `zona` que produce `parser.zonificar_bloque`).
- **Bandera 2 (179) — partición final:** FP-A 64 (firma del caso previo en la cola-residuo, wc≤30 — confirmado 4/4 por lectura del `.md`: **329_p2179, 333_p9, 337_p346, 341_p2019**, en los 4 el bloque abre a mitad del fallo anterior) · residuo-miss 14 (firma del previo que la Pasada 3 no capturó como residuo; testigo **330_p1927**) · **BUG-1 49** (`residuo`+`firma` etiquetan la CABEZA del propio caso — carátula/sumario/dictamen; testigos **334_p1461, 333_p385** [~1100 palabras de dictamen como `firma`]) · **BUG-2 52** (`firma` DENTRO del cuerpo: párrafo denso en nombres de jueces «acéptanse las excusaciones…»/«asumido…los doctores…» disparando `linea_es_firma_de_juez` — **329_p3649, 339_p1371** · miss de dispositivo «Que por lo expuesto…se hace lugar» no detectado por `detectar_apertura_dispositivo` — **329_p2596**). **Mis-zonificación genuina = 101/179 = 56%.** El discriminador es wc + posición del tramo respecto del residuo, NO la forma de secuencia (el pase estructural inicial sobre-estimaba el FP; corregido por lectura en disco). → BUG-1/BUG-2 = **B148** (firma) + **B149** (dispositivo).
- **Bandera 1 (154) — es un detector de bleed de frontera de caso, no de zonificación.** Adjudicada por `diag_frontera_b1.py` v0.3 (disco): 51 carátula-suelta-1A + 27 fantasma-1B-fuerte + 19 fantasma-1B-ambiguo + 21 solape-1B' + 13 apéndice-1C-legítimo + 23 epílogo-previo-FP-de-bandera. → **B147** (bleed de frontera; el subconjunto fantasma = familia B012/B045 dimensionada). Testigos leídos: 329_p1480 (dos fallos en un `caso_id`: Tedesco+Albornoz), 346_p1564 (caso tragado como epilogo), 329_p2614 (carátula suelta), 339_p1530 (apéndice = 2ª resolución del mismo Club de Planeadores).

**Segunda parte (mejora, no bloqueo) — PENDIENTE:** lazy-load de `csjn_casos_textos.csv` por índice de offsets (hoy se cachea entero) — prerequisito de la eventual versión online. Sin urgencia mientras el uso sea local.
**Estado de verificación:** `confirmado_cuantificado` (154/179 en disco; cada clase con ≥1 testigo leído).
**Estado del fix:** N/A (M45 era diagnóstico; los fixes viven en B147/B148/B149 + refinamiento del explorador, unidades propias). Refinamiento del instrumento (baja prioridad): B1 debería separar clases por wc de cola + regla epílogo-previo (ya en `diag_frontera_b1`); B2 debería descontar la firma pegada a residuo + techo de wc.
**Referencias cruzadas:** M16 (cerrado H186). **B147/B148/B149 (findings del parser derivados).** B117/B141/M21 (familias candidatas confirmadas parcialmente). M43 (esta adjudicación = «madurar el pipeline» pre-κ, decisión H186). H186, H188. Sin ID histórico.

### B147 — Bleed de frontera de caso: la cola de un fallo absorbe carátula/fallo del siguiente (o pierde uno sin fila)

**Componente:** parser (`detectar_fin_real` ~2477-2650, upstream de `zonificar_bloque`; y catálogo/cruce para el subconjunto fantasma). Familia B012/B045.
**Origen / fuente del diagnóstico:** H188 (adjudicación de la bandera epílogo-no-terminal de M45).
**Causa raíz:** dos mecanismos distintos. (1) **Carátula-suelta:** las Pistas 3/4 de `detectar_fin_real` anclan en el sumario/DICTAMEN del caso siguiente y devuelven `k-1` (líneas 2585/2588/2599), pero la carátula del siguiente cae 1-2 líneas ANTES del sumario → queda dentro del bloque previo. No pierde datos (el siguiente tiene fila), pero contamina epilogo_text/partes del absorbente. (2) **Fantasma:** cuando el caso siguiente NO está en el catálogo (falta la fila), el rango previo lo absorbe entero; Pista 1 (2538-2566) matchea el token del *próximo caso catalogado* (el de más allá) y devuelve antes de que Pista 3-atrás corte en el sumario del fantasma — INFERIDO del orden del código, no demostrado con PoC. Es la familia «Hotesur real» (gap `348_p461` 18047-18076).
**Diagnóstico / evidencia:** universo bandera epílogo-no-terminal = 154. Partición corpus-wide en disco (`diag_frontera_b1.py` v0.3, discriminador = cobertura del rango absoluto de la cola por otros casos del volumen + wc de cola + señal apertura-en-cola): **51 carátula-suelta-1A** (cola wc≤15) · **27 fantasma-1B-fuerte** (apertura en cola + sin cobertura = fallo nuevo casi seguro) · **19 fantasma-1B-ambiguo** (estructura sin apertura: fantasma con apertura no detectada vs multi-resolución tipo 329_p1350) · **21 solape-1B'** (vecino con fila reclama la cola) · **13 apéndice-1C** (2ª resolución legítima del mismo caso) · **23 epílogo-previo-FP** (el bloque abre con la cola+epílogo del previo; la bandera midió mal). **Dimensión de la integridad: 27-46 fallos candidatos a ausentes del corpus (~0,5-0,8% de 5697), concentrados en tomos 329-331.** Testigos leídos: 329_p1480 (Tedesco absorbe Albornoz completo; Albornoz sin fila, vecino salta a 329_p1487), 346_p1564 (caso tragado como epilogo, fin de tomo), 329_p2614 (carátula Lacustre suelta; Lacustre tiene fila 329_p2620), 339_p1530 (apéndice cautelar mismo Club de Planeadores). Acople downstream verificado (procesar_archivo 3572-3610): un bloque con dos fallos mezcla `considerando`/`outcome`/`por_ello`/votos/partes en una fila.
**Estado de verificación:** `confirmado_cuantificado` (154 particionados en disco; 4 testigos leídos; el mecanismo fantasma es INFERIDO del código, falta PoC del orden de Pistas).
**Validador propuesto:** `scripts/diagnostico/H188/diag_frontera_b1.py` v0.3 (read-only, salida `diag_frontera_b1_out.csv` ordenada por clase). Adjudicación fase 2 = lectura del `.md` de los 27 fuertes + 19 ambiguos → separar fantasma-real de multi-resolución; el conteo de fantasmas confirmados decide si el frente upstream (recuperar filas al catálogo) se abre o se encola.
**Estado del fix:** **subconjunto FANTASMA: CERRADO H189** (adjudicación fase 2 completa + recuperación de los 4 ausentes en la misma sesión — ver B151 y «suplemento editorial»). **FRENTE (1A) carátula-suelta: CERRADO H190 (parser v26.1→27.1).** Mecanismo re-adjudicado sobre 8 testigos `.md` — el modelo de esta entrada era doble-erróneo: (i) en Pista 1 (37/51 del diag) la carátula del siguiente NO se absorbe (Pista 1 corta en carátula−1); lo que cuelga es el material PRE-carátula (rótulos temáticos, banners, apertura del dictamen del siguiente por orden OCR revuelto, strays); (ii) en Pistas 3/4 (13/51) el ancla es el DICTAMEN del siguiente y se absorbe carátula+rótulo+SUMARIO ENTERO (~12-14 líneas) — perfil causado por miss de Pista 1 (token corto «Lumi»<5, parser L2538; divergencia OCR índice/cuerpo «Hurting»/«HURTIG» 334_p405) → el fix es INDEPENDIENTE del token. Fix: `retroceder_frontera` (etapa A recorte de no-sustantivas + etapa B carátula-por-forma con prosa intermedia) sobre los fines de Pistas 1/3/4; guards adjudicados en disco (PoC v0.2→v0.4): firma-versales (`linea_es_firma_de_juez`) + header-voto (`RE_HEADER_VOTO_DISIDENCIA`) + nombre-propio (apéndices) + continuación-de-wrap (v27.1, post-FRENO: el fragmento final de firma wrapeada «LORENZETTI.»/«M. ARGIBAY.» no matchea `JUECES_CONOCIDOS` nombre+apellido — 34 casos, votos −42 en el consciente de v27.0, revertido por guard antes del regolden). **Corrección de cardinalidad: 1A real = 1866 recortes** (1197 solo-banner + 669 con contenido ajeno sustantivo) — la bandera-1 de H188 subestimó >10× (solo veía el bleed caído en zona epilogo) e incluía 3 FP verificados en `.md` (345_p683, 330_p2892, 330_p3126: frontera perfecta, carátula del siguiente en lfr+1). Validación: PoC 91/91 TP en etapa B (79 auto-match nombre del vecino), anclas 8/8, 0 fantasmas nuevos, ciclo consciente adjudicado (0 flips outcome/is_merit/gate), regresión propia post-regolden = 0 recortes corpus-wide. RESIDUALES: under-trim 345_p1219 (carátula ajena mixta wrapeada «N.N. s/…», B ancla en la 2ª línea, deja ≤1 línea — clase acotada, documentada) · conjueces completos siguen en B153. Frente restante de esta entrada: **(1C)** modelar apéndices en la gramática — 3 candidatos flageados por el detector `b_descarto_propio` del fix (339_p1648, 340_p1993, 345_p1138), disponible corpus-wide re-corriendo el PoC. **ADJUDICACIÓN FASE 2 (H189, lectura de los 46 candidatos extraídos por lote + cruce en disco contra catálogo/casos):** 46 → **43 FP + 3 fantasmas embebidos + 1 huérfano** (Alnavi, ni siquiera dentro de un bloque — detectado solo por el lado-índice B151). FP: **24 solape** (frontera extendida a pág compartida; cabeza del vecino con fila) · **13 bleed editorial** (los `fin_por_editorial`: la cola arrastra índice de partes + acordadas del cierre de volumen — 0 fallos) · **6 multi-resolución del mismo caso** (aclaratorias 332_p640/331_p1013/332_p663, incidentes 329_p4140/334_p913, votos conexos 329_p1066). **La cota «27-46 ausentes» de H188 se corrige a 4** (los masivos de cola gigante eran el índice del tomo, no tandas de fallos; las «firmas» del diag eran de acordadas). Los 4 ausentes, por causa: **Albornoz 329:1484 + Alnavi 329:2965 = pipeline** (ancla de índice degradada → B151, fix aplicado) · **Lombardi 333:1966 + Mercante 349:43 = editorial** (el índice oficial NO los lista — verificado contra índice fuente; recuperados vía suplemento editorial, `construir_catalogo` v1.03/v1.04). Corrección de constancia: el mecanismo fantasma NO era el orden de Pistas de `detectar_fin_real` — el borde inter-caso viene del catálogo (`linea_fin` argumento en `procesar_archivo` L3434; `siguiente_caso` = siguiente LOCALIZADO L3966-3979); el parser solo refina contra el siguiente localizado y nunca ve la carátula embebida. Frentes restantes de esta entrada: **(1C)** modelar apéndices en la gramática — sigue abierto y diferido (**(1A) CERRADO H190**, ver arriba; el fix registrado acá en H188 —retroceso `_parece_caratula` sobre k−1— resultó insuficiente para ambos perfiles y fue reemplazado por `retroceder_frontera`).
**Evidencia H194 (frontera engordada, sub-frente D):** la clasificación mecánica del D-87 (`poc_b148_clasificar_d` v0.2, scripts/diagnostico/H194/) aisló **30 casos FRONTERA_FPA** (firma+epílogo del previo en cabeza del bloque, ady_residuo 30/30; spot-checks leídos 330_p2478 y 331_p1596 — en este último lo absorbido es la firma de la DISIDENCIA de Argibay del previo) + 2 MIXTA graves leídas: **329_p3444 (Mendoza/Riachuelo): el bloque arranca ~46 líneas ANTES de la carátula, con DOS colas de casos previos adentro — prioritario por perfil del caso** · 329_p2179 (la disidencia ENTERA del previo dentro del bloque + FP nuevo header-de-voto-wrapeado → B160; sub-clase frontera-por-header-de-voto, hermana de la frontera-por-atribución H193). Además 331_p364 adjudicado en el residuo A/C. Lista completa: `poc_b148_d87_clasif.csv`.
**Cierre D2 (H201, parser v34.0 MAJOR):** espec = `poc_b147_d2_v02.py` VERBATIM (scripts/diagnostico/H201/; baseline sellado `poc_b147_d2_v02_baseline.csv`, regla `--out` propio estrenada). Diseño ADJUDICADO ≠ espejo literal de D1: **guard-con-fallback** — k_plain (primer match con guards viejos = ancla v33.0) + k_forma (no-firma incondicional ∧ `_es_caratula_v2`); ancla = k_forma ∨ k_plain; sin caída de pista inducida. El rechazo duro (v0.1) MUERTO con dato: el fall-through de Pista 1 NO es benigno como el de los tiers de D1 — amputa fallo propio (868/599 vía Pista 4 sobre el «FALLO» propio), voto entero (763), o epílogo (~12, clase →firma_actual); causa: carátulas genuinas sin forma en la línea del token (D1b-wrap / mixtas institucionales). Flip-set 50 (E0 5894/5894 + E1 0), 50/50 TP-o-mejora: 33 epílogo-propio recuperado + 16 prosa (330_p1135 testigo, 341_p2015 mid-dispositivo) + 1 versal (1301 +32); D1b-en-FIN = 3 (1762/6071 bleed cero vía retroceso, 1259 absorbe 1 línea mixta). Decisión 22/22 TP (1442 sumario_editorial→FALLO recuperado entero, espejo inverso de 715; 1847 = regresión de metadata con sucesor B154-bis, conjueces saga art. 110). Votos +16 · zonas +74 · blind byte-idéntico · manifest [CLEAN] 64. Residuales D2: catalogo-previos = **Pista 3** (2731/570/1784 por sumario_siguiente, 570/1784 solape +4/+11 — corrección de constancia al PROMPT_H201, unidad futura propia si se abre) · 330_p5251 (token wrapeado en prosa ajena, sin forma en ventana — el fallback conserva el bleed, con constancia) · 660 = gap-banner benigno (la sub-clase solape<0 del diag H199 mezcla clases — corrección de constancia). Regresión propia: `poc_b147_d2_v02 --esperar-version 34.0 --out propio` → E0 5894/5894 / E1 0 / flip-set VACÍO. **Cierre D1 (H200, parser v33.0 MAJOR):** espec = `poc_b147_d1_v03.py` VERBATIM (scripts/diagnostico/H200/; baseline sellado `poc_b147_d1_v03_baseline.csv` — la corrida de regresión pisa el CSV de salida, usar el baseline para diffear). Guards en tiers exact+prefix: `_es_caratula_v2` (caps-ratio ∨ conector « c/ »/« s/ » re.I fin-de-línea-ok / « V. » case-sensitive) + rechazo `linea_es_firma_de_juez`; fall-through a 5b/T4/vistos/catalogo SIN cambio. Flip-set 93 (E0/E0'' 5894/5894), perímetro completo 0-fuera-de-set en los 4 CSV, 2 flips de decisión TP (4815 otro→rechaza; 715 fallo→sumario_editorial), 2 regresiones de metadata aceptadas → **B165**. **D1b (nuevo, residual medido):** el ancla cae en la línea 2 de una carátula wrapeada y amputa la línea 1 — 6 casos conocidos (340_p1263 [línea 1 «Incidente n° 2 Denunciante:…» falla el discriminador], 329_p1767, 329_p1898, 329_p6072, 330_p1580, 330_p2584 [todos «V. …» = demandado en línea 2]); candidato: retroceso-de-1 con guards (caps ∧ no-firma ∧ no-banner), unidad propia con su flip-set. **Adjudicación H199 (sub-frente D, vista CABEZA) + plan D1-D5:** mecanismo adjudicado por lectura de 7 extractos `.md` (329_p3444, 329_p2179, 329_p4815, 329_p4811+cola80, 330_p1158, 330_p1135+cola20, 329_p2645) + código: el tier base de `refinar_inicio_por_titulo` toma el PRIMER match del token sin guards (falso-match-temprano: «Banco»/«Mendoza»/«Nuevo» matchean en la cola/epílogo/disidencia del previo); el mismo token rompe el FIN del previo vía Pista 1 (330_p1135 truncado a mitad de oración → sub-clase solape<0 = cola huérfana heredada); divergencia índice/cuerpo «Melchiori/MELCHORI» → `_ancla_catalogo` sin recorte. **Corrección de constancia: 329_p3444 = Melchiori c/ Santa Fe, NO Mendoza/Riachuelo** (el Mendoza real del pool = 330_p1158, adjudicado); su cabeza trae la cola de Ferrari 329_p3403, cuyo epílogo quedó fuera de su propio rango. 329_p4815 = interleave OCR (cuerpo del caso en gap de 64 líneas sin dueño; familia B152/329_p4140). Convergencia formal con **B018 comp. 1+2** (resucitada, ver su entrada). Instrumento: `poc_b147_d_cabeza` v0.1 (H199/), **E0 5894/5894**, flip-set candidato 105 (∩D 19/32), muestra seed-199 adjudicada: los 13 D-sin-flip = firma-versales-como-forma («Santiago»/«Juan» = nombres de jueces, FP clase H190-v0.2) + 4 Boggiano homónimos + carátulas mixtas que el detector de forma no ve; ~4/10 flips nuevos = FP del instrumento (ancla en carátula REAL anonimizada, k_forma = rubro caps → un avance ingenuo amputaría la carátula); clase 962 TITULO_PROSA = benigna (constancia: `_parece_caratula` no es discriminador de carátula); 37 CAT_FORMA_SIN_TOKEN = clase Melchiori dimensionada. **PLAN (una unidad = un flip-set = un ciclo):** **D1 (H200)** — fix CABEZA en `refinar_inicio_por_titulo`: discriminador carátula v2 (caps ∨ patrón conector «c/»/«s/»/«V.» para mixtas/anonimizadas) + guard firma-versales (reuso `linea_es_firma_de_juez`, calcado H190) + regla primer-match-CON-forma (nunca saltar carátula válida hacia un rubro); PoC v0.2 con guards → flip-set sellado → ciclo consciente (MAJOR: mueve linea_inicio→bloque→zonas/wc); los 37 sin-token entran SOLO si la adjudicación banca carátula-por-forma-sin-token (mismo riesgo FP que obligó los guards H190). **D2** — vista FIN: mismo discriminador en el es_caratula de Pista 1 (B018 comp. 2); repara previos truncados (330_p1135). **D3** — B018 comp. 1: ampliar exclusión de `primer_token_de_caratula` con el dato del PoC (Banco/Luis/Aires/Cámara/Sala/Recurso/Autos/Civil…), con la validación advertida en H068. **D4** — vecinos homónimos (Boggiano ×4, sagas): el token no discrimina propia/hermana; diseño abierto, el residuo post-D1/D2 decide. **D5** — interleave (4815, 4140): data-quality familia B152, fuera de frontera-fina; el cuerpo huérfano de 4815 documentado.
**Referencias cruzadas:** M45 (origen), B012/B045 (familia, fantasmas — cardinalidad RESUELTA), B151 (fix del subconjunto pipeline), B152 (Figueiredo, colisión de página destapada en la adjudicación), «Hotesur real» (pendiente H181/PROMPT — candidato al suplemento editorial). H188/H189. Sin ID histórico.

### B152 — Colisión de página: dos fallos que arrancan en la misma página colapsan en una fila (Figueiredo c/ Malagoli)

**Componente:** catálogo/schema (granularidad `caso_id = tomo_pPAGINA`).
**Origen / fuente del diagnóstico:** H189 (adjudicación del flip de 329_p2221 en el ciclo B151).
**Causa raíz:** el catálogo agrupa por (tomo, página): si dos fallos arrancan en la misma página (Chabán-casación y Figueiredo c/ Malagoli, ambos en 329:2221), sus entradas de índice caen en UNA fila y solo uno gana el `caso_id`. Pre-existente e invisible mientras la fila era quimera; el fix B151 la limpió a Chabán y dejó a Figueiredo visible como ausente (queja procedente c/ suspensión, Sala E Civil, firma 5 — leído en el lote H189, líneas 2930-2985).
**Estado de verificación:** `confirmado_caso_testigo` (1 testigo; cardinalidad corpus-wide no medida — detector candidato: páginas del índice con >1 carátula no-cruzada).
**Estado del fix:** no diseñado. Requiere decisión de schema (ids sub-página `2221a/2221b` o equivalente) → toca caso_id_canonico corpus-wide = decisión de fondo, NO un parche. Encolado.
**Referencias cruzadas:** B151 (destape), B012 (familia ausentes). H189.

### B155 — Bleed de epílogo dentro de `firma_raw` (~157 casos)

**Componente:** parser (`collect_firma_lines`).
**Origen / fuente del diagnóstico:** H191 (PoC B153: clase «mixta_probable_epilogo» = 751 tokens / 157 casos; testigos 337_p481 ASOCIART, 346_p888 DARIMAR, 329_p471/472 Fisco Nacional).
**Causa raíz:** el colector de firma deja pasar líneas de «Recurso interpuesto por…/Traslado contestado por…» → partes y letrados contaminan `firma_raw`. No afecta `n_jueces` cuando los nombres no matchean la tabla, pero puebla `jueces_desconocidos` de ruido ('Estado Nacional' 50, 'Fisco Nacional' 25 en el top) y degrada la señal del instrumento. **Evidencia nueva H192 — el «no afecta n_jueces» tiene EXCEPCIÓN GRAVE:** en 348_p1553 el bleed contiene «con el patrocinio letrado del Dr. Augusto César Belluscio» y el patrón TITULAR de Belluscio matchea → **n_jueces cuenta hoy a un letrado como juez** (el caso más severo documentado del bug). Observación de Guillermo: «dónde termina la firma» hoy lo definen los propios nombres — el stop por marcador de epílogo es el candidato correcto pero con PoC cuidadoso de desbordes.
**Estado de verificación:** `confirmado_cuantificado` (157 casos medidos sobre firma_raw H190; re-medir post-v28.0; FP de conteo confirmado 348_p1553 H192).
**Validador propuesto:** marcador de epílogo (`RE_EPILOGO_MARKER`) como stop del colector — PoC propio con flip-set; posible acople con B148/frontera.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B153, B154, B117 (familia epílogo), B148. H191.

### B156 — `is_full_bench` no es period-aware (semántica `==5` sobre bancos de 7/9)

**Componente:** parser (L3874).
**Origen / fuente del diagnóstico:** H191 (flip-set B153: 330_p224 0→1 = 5 titulares del banco VIEJO disparan full_bench; 329_p4178 1→0 corrigió el FP simétrico).
**Causa raíz:** `is_full_bench = int(n_titulares == 5)` asume la Corte de 5; en fallos viejos publicados tardíamente (banco de 7/9) produce FP/FN. FP aceptado y documentado en el sello H191: 330_p224.
**Estado de verificación:** `confirmado_cuantificado` (H227, auditoría FABLE-03, `u5_is_full_bench_por_tomo.csv`): el alcance no es de fallos viejos publicados tarde sino de la columna entera. `n_titulares` llega a 7 en los tomos 329-337, a 5 en 339-344, a 4 en 338 y 345-347 y a 3 en 348-349; `is_full_bench` coincide con banco completo solo en 339-344. En 329-337 marca 886 fallos de 5 sobre 7 y deja en 0 los 854 de 7 firmas; en 338 y 345-349 no marca ninguno (734 fallos con el máximo del tomo). La aritmética `int(n_titulares == 5)` se cumple en los 5703 (0 diferencias). CODEBOOK 3.1 lo anota en §3 y §11.
**Validador propuesto:** con `periodo_desde/hasta` poblados (M47): full_bench = n_titulares == titulares_del_período(date). Incluye adjudicar la política para fallos con fecha de sentencia vieja.
**Estado del fix:** no diseñado (bloqueado por M47).
**Referencias cruzadas:** M47, B157, B153. H191.

### B157 — 330_p224: fecha imposible (date=2007, panel Moliné/Belluscio/Boggiano/López/Vázquez)

**Componente:** parser (fecha) o frontera (firma de fallo embebido).
**Origen / fuente del diagnóstico:** H191 (contextos de Moliné en firma_raw).
**Causa raíz (hipótesis):** «20 de febrero de 2007» es incompatible con ese panel (todos fuera de la Corte para 2005): o la fecha parseada es de otro acto (publicación/acumulación) o la firma pertenece a un fallo viejo embebido/acumulado.
**Estado de verificación:** `hipotesis_no_verificada` — leer el `.md` (extraer_caso).
**Validador propuesto:** lectura del caso; si es clase, detector fecha-vs-período con la tabla M47.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B156, M47, familia B012/B045 si resulta embebido. H191.

### B158 — `firma_raw` truncada residual: fragmento final de firma wrapeada AUSENTE del texto (clase v27.0-espejo)

**Componente:** parser (upstream de parse_firma; frontera/collect).
**Origen / fuente del diagnóstico:** H191 (descartes del PoC B153: 329_p158 y 329_p576 terminan en «RICARDO LUIS» sin «LORENZETTI» → Lorenzetti no contado, nj=5 con panel real 6).
**Causa raíz:** pariente del FRENO v27.0 pero inverso: allí el fragmento estaba y el retroceso lo comía (guard v27.1 lo protege); acá el fragmento final NO está en el texto extraído. NO se arregla por set/tabla.
**Estado de verificación:** `confirmado_caso_testigo` (2 casos; cardinalidad de la clase sin medir — detector candidato: firma_raw que termina en nombre-de-pila de la tabla sin apellido).
**Validador propuesto:** leer los 2 `.md` para ubicar la capa (¿linea_fin_real corta antes? ¿OCR sin el apellido?); después detector corpus-wide.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H190-b (FRENO v27.0), B019 (firma wrapeada), B153 (descarte con constancia). H191.

### B160 — Residuo del detector B148 (4 sub-clases nuevas) + colector de firma sin breaks de epílogo

**Componente:** parser (`linea_es_firma_de_juez` — sub-clases 1-4; `collect_firma_lines` — colector).
**Origen / fuente del diagnóstico:** H194 (adjudicación por lectura del residuo del pool B148: 7 A/C + muestra D-87 seed 194; `collect_firma_lines` leída ENTERA por primera vez).
**Sub-clases del detector (FP residuales post-v29.0, localmente duros):** (1) **enumeración-de-recusados-wrapeada** — el wrap del OCR deja una línea de cuerpo con SOLO nombres del catálogo + conectores («Horacio Daniel Rosatti, Carlos Fernando Rosenkrantz y Ricardo Luis» 348_p1751 L63 · «Luis Lorenzetti, Elena I. Highton de Nolasco y Juan Carlos Maqueda» 339_p270 L24): residuo GENUINAMENTE vacío, los guards v29.0 no pueden salvarla sin contexto (línea previa sin puntuación final / separador «—» ausente / posición pre-dispositivo). (2) **carátula-con-juez** — la parte litigante es ex juez del catálogo: «BOGGIANO, ANTONIO c/ ESTADO NACIONAL» (339_p323, L0 dispara + P2 absorbe título+sumarios, 53 líneas). (3) **header-de-voto wrapeado** — «DISIDENCIA DE LA SEÑORA ⏎ MINISTRA DOCTORA DOÑA CARMEN M. ARGIBAY»: la 2ª línea sola dispara firma; `RE_HEADER_VOTO_DISIDENCIA` no la ve partida (329_p2179). (4) **cita-de-disidencia wrapeada en paréntesis** — «(conf. Fallos: 325:2119, disidencia de los jueces Eduardo Moliné ⏎ O'Connor, … Guillermo A. F. López).» (329_p3148): hipótesis RECONSTRUIDA (no leída en el guard): el corte de fragmentos parentéticos wrapeados del guard (ii) v29.0 vacía el residuo — GATE de lectura de `_firma_nucleo` antes de diseñar. Variante excusación 329_p4446 con semilla exacta NO adjudicada (mismo GATE).
**Colector:** los breaks de `collect_firma_lines` (L1018-1023: `RE_PAGE_HEADER`, «Recurso de», headers de voto, «Tribunal de origen», «Tribunal que») NO incluyen «Abogado:», «Tribunal interviniente:», «Parte actora:», «Nombre del actor:» → `firma_raw` absorbe epílogo cuando el pie usa esos rótulos (346_p965 testigo H193 — repara la expectativa: el veneno era del colector; formas leídas en 331_p2363/331_p364 pre-fix). Familia B155 (bleed de epílogo en firma_raw) — probable MISMO fix.
**Estado de verificación:** `confirmado_caso_testigo` (todas las sub-clases con testigo leído en `.md`; cardinalidad corpus-wide sin medir).
**Validador propuesto:** re-correr `poc_b148_cardinalidad` v0.2 (doble vista) post-v30.0 → el pool remanente acota las sub-clases 1-4; para el colector, detector sobre `firma_raw` con rótulos de epílogo adentro (cruza con B155). La vista 2 destapó además **46 casos firma wc>200 SOLO-post-dispositivo** (monstruos de 12 tramos: 329_p6087, 342_p1665) SIN adjudicar — misma familia colector/propagación (`poc_b148_pool_v2.csv`). Conciliación pendiente: 148 tramos v0.2 vs 142 de la bandera del explorador (leer cómo computa esa bandera, no presuponer).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B148 (CERRADO H193 — este es su residuo adjudicado), B155 (colector/bleed, probable mismo fix), B149 (el colector se leyó en su GATE), B147/M45 (las fronteras del D-87 van a esa entrada). H194. Sin ID histórico.

### M47 — Períodos de jueces en `_meta/jueces/jueces_csjn.csv` (habilita validador de cardinalidad + full_bench period-aware)

**Origen:** H191 (diseño de la tabla: columnas `periodo_desde/hasta` reservadas vacías — no se inventaron datos).
**Contenido:** poblar períodos (titulares: dato público verificable; conjueces: del propio corpus, min/max date por juez). Consumidores: (1) validador «n_jueces < mínimo del período» (detector original del PROMPT B153, hoy sin fuente de dato); (2) full_bench period-aware (cierra B156); (3) detector fecha-vs-período (B157). Un artefacto, tres consumidores.
**Estado:** pendiente. Cambio de DATO → ciclo consciente igual (la tabla está en provenance).
**Referencias cruzadas:** B153, B156, B157. H191.

### M48 — Backlog headroom de derivers post-B147-1A (auditoría H191 Unidad B)

**Origen:** H191 (auditoría read-only pre/post-1A; 0 degradación, dividendo cobrado limpio).
**Clases medidas en disco (5894/H191):** (1) materia `sin_ancla` **1102** (95% del pendiente_capa2 — la bolsa más grande del proyecto; candidato: heurística sobre muestra, leyendo capa2/capa3 primero para no reinventar co-ocurrencia); (2) admisibilidad `sin_marcador` **1323**; (3) `causa_inadmisibilidad` = `INADMISIBLE_SIN_CAUSAL_EXPLICITA` **467/1115 (41,9%)** — el «50% ralo» del tablero ya NO es campo vacío (0% vacío post-M26 v0.5), migró a este catch-all: reclasificarlo es el trabajo; (4) partes: mérito sin recurrente **287** (sin_marcador 164 + sin_epilogo 123, techo B117/frontera); (5) `via_recurso` vacío 2183 — medir sobre mérito antes de tratarlo como gap. **Constancias:** 2 discrepancias PROMPT-vs-disco (split tipo_entrada 5701/160/33 vs 5703/157/34; votos sello «27724» vs golden 27712) — auditar la fuente de los headers de PROMPT al generarlos.
**Decisiones taxonómicas del operador (H212):** (a) **`aduanero` es DUAL** — penal en lo delictivo, contencioso en todo lo que no es penal (clasificación de origen, multas, decomisos → `tributario`). **El operador duda de que un regex/kw pueda dividir esa frontera.** (b) **`penal_tributario` es penal Y tributario** (dual). Para contrabando ninguna etiqueta miente. (c) **`materia` clasifica EL PLEITO y NO es representativa del trabajo de las secretarías** ni proxy de la secretaría de radicación, que es **imposible de derivar del corpus** (el fallo publicado no la registra; solo algunas se adivinan). Fuente = trabajo de campo, en producción; ya resuelto por esa vía: la **secretaría 6 agrupa salud + laboral + derechos humanos**. (d) **Se puede obtener información valiosa sobre temas y firmas sin saber por qué secretaría pasó cada caso.** (e) **CANDIDATA: adoptar la taxonomía del Anuario de Estadísticas de la CSJN**, que tiene varios temas que no se corresponden con las secretarías.

**Estado:** pendiente de triage por ROI. **Actualización H208: clase (1) DESCOMPUESTA con dato** — muestra 73 adjudicada (41% vocab_faltante · 22% competencia · 19% procesal_propio · 18% remisión-dictamen); caminos diseñados en M58 (dictamen, rinde 215/748) y M59 (sidecar de normas, gap carátula 265); decisión taxonómica del operador pendiente. El veredicto de irreducibilidad H115 queda corregido: el irreducible real ≈ los 525 mudos-aun-con-dictamen + parte de las clases estructurales.
**Referencias cruzadas:** B117, B137 (audit sigue pendiente — frente votos), M40. H191.

### M50 — Semántica de `word_count`/`wc_mayoria`/`wc_voto`: la zona firma entra al conteo

**Origen:** H192 (observación de Guillermo sobre el diff B154; demostración empírica: 338_p1433 word_count 356→361 y wc_mayoria 184→189 al reclasificarse una línea de firma).
**Problema (semántica, no bug):** las palabras de la zona firma cuentan en el wc del caso y del voto. Dos fallos idénticos en sustancia difieren en wc según cuántos jueces firmen y cuán largos sean sus nombres («María Juana Leal de Ibarra» ≈ 5 palabras de «opinión»); el sesgo es sistemático y correlaciona wc con tamaño de panel — justo una variable de H5 (tesis). Ídem calificadores «(en disidencia)».
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (338_p1433, diff alineado H192). Cardinalidad = corpus-wide por construcción si se confirma en código. **Evidencia nueva H193 (masiva):** el ciclo B148 movió word_count/wc_mayoria a la BAJA en 94 casos (deltas de cientos a miles de palabras, p.ej. 333_p2445 7859→5124) al reclasificarse sumario etiquetado `firma` → el conteo estaba inflado por zonas firma espurias; confirma que wc suma la zona firma y cuantifica parcialmente el sesgo. H230 (v45.0): medido, la zona firma suma 1,85% del total de `word_count` y la mediana es 7,3% en los fallos de menos de 300 palabras.
**Decisión pendiente:** si word_count/wc_mayoria/wc_voto deben excluir la zona firma (wc_firma ya existe por separado en las métricas de zona del explorador).
**GATE:** leer cómo se computan `word_count`/`wc_mayoria`/`wc_voto` en el parser ANTES de diseñar — en H192 no se leyeron; lo afirmado viene del diff, no del código.
**Referencias cruzadas:** B148 (la zona firma inflada agrava el sesgo), M45 (wcz_*), H5/tesis. H192.

### M51 — Orquestador: exclusiones de corpus-drift como DATO (`_meta/corpus_exclusiones.csv`)

**Origen:** H192 (decisión de Guillermo: el gate de corpus-drift obliga `--ignorar-corpus-drift` en CADA corrida por la exclusión YA documentada de 335/336 — mala ergonomía que normaliza el bypass: el día que aparezca un quinto `.md` inesperado, pasa desapercibido dentro del mismo flag).
**Diseño candidato (patrón dato-curado M46):** `_meta/corpus_exclusiones.csv` (archivo, motivo, referencia B098/B099) consultado por el pre-flight: `.md` fuera del universo `source_file` Y fuera de la lista → ABORT como hoy; en la lista → `[INFO] N exclusiones declaradas` y sigue sin flag. Auto-limpieza: tomo desparqueado que entra a `source_file` pero sigue listado → aviso de fila stale. El flag queda solo para drift genuinamente excepcional.
**Estado del fix:** no diseñado en detalle (entrada de diseño). Tocarlo implica `correr_pipeline.py` v1.x + posiblemente `generar_manifiesto` (que ya conoce la exclusión) — leer ambos gates antes.
**Referencias cruzadas:** M42 (orquestador), M46 (patrón dato-curado), B098/B099 (335/336 parqueados). H192, H210.

**Constancia H211 (tercera evidencia):** los ciclos de M58 (paso 1 y paso 2, tres corridas del orquestador) volvieron a pagar el ABORT + relanzamiento con `--ignorar-corpus-drift` por los mismos 4 `.md` de 335/336 — verificados idénticos cada vez. El costo ya es rutina; la entrada sigue esperando su unidad chica.

**Constancia H210 (segunda evidencia de ergonomía):** el ciclo `--consciente` de M49 ABORTÓ por corpus-drift en la primera corrida; se verificó el drift (exactamente los 4 `.md` de 335/336, nada nuevo) y se relanzó con `--ignorar-corpus-drift`. El costo se pagó de nuevo — aunque esta vez el freno forzó la verificación explícita antes de declarar la exclusión, que es exactamente el comportamiento que esta entrada quiere hacer BARATO (lista declarada → [INFO] y sigue).

### B161 — Dictamen genuino como NOTA AL PIE intercalado: la nota nunca cierra y engulle el fallo (clase A de B159)

**Componente:** parser (`zonificar_bloque` — el header es VERDADERO, el problema es el intercalado y el no-cierre).
**Origen / fuente del diagnóstico:** H196 (escisión de B159 tras la lectura de los 7 testigos; 332_p2418 leído entero).
**Causa raíz (leída en 332_p2418):** cuando el fallo remite al dictamen de OTRA causa, el tomo lo imprime como nota: «(*) Dicho dictamen dice así:» + header real «Dictamen de la Procuración General», **intercalado a pie de página con el cuerpo del fallo durante varias páginas**. El header genuino ancla `dictamen_inicio`; la nota no tiene cierre línea-inicial (su fecha final va mid-línea) y no hay apertura posterior → la guarda H052 engulle dispositivo («Por ello, se desestima la queja…»), firma de 6 jueces y el voto de Argibay. El fix B159 clase B (forma-título) NO lo alcanza por diseño: el título es real.
**Diagnóstico / evidencia:** 6 casos corpus-wide por el marcador `^(\*)\s*Dicho dictamen dice as[ií]` (`poc_b159_superficie` v0.1, tipo=nota_al_pie): 329_p879, 329_p3089, 329_p4032 (sin «:»), 332_p1963, 332_p2418, 334_p419.
**Estado de verificación:** `confirmado_caso_testigo` (332_p2418 leído entero; los otros 5 solo por marcador — leer antes de diseñar).
**Validador propuesto:** extraer los 6 y leer el patrón de intercalado (¿la nota siempre corre al pie con el cuerpo arriba? ¿hay señal tipográfica de segmento?). El fix probable no es de cierre sino de DES-INTERCALADO o de acotado de la nota — cirugía distinta de todo lo existente; candidata a diseño-primero sin fix el mismo día.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B159 (clase B, cerrada H196 — esta es su clase A escindida), H052 (guarda dictamen), B012/B045-familia (el intercalado a pie de página es pariente del fallo-embebido-en-nota de 329_p4140/B160-diag). H196. Sin ID histórico.

**Constancia H206:** 329_p4140 ADJUDICADO A ESTA ENTRADA — la superficie B166 (b) probó que su pick es t1 DENTRO de la ventana (140 < ivi 146): el dispositivo de la sentencia embebida en la nota «(*) Dicha sentencia dice así» está zonificado como dispositivo válido, invisible a cualquier techo/pertenencia por construcción. El residual outcome/pe de 4140 (constancia H205 en B166) muere con el des-intercalado de esta entrada, no con B166 (b1). El validador ya cubría la variante hermana `Dich[ao] (dictamen|sentencia) dice as[ií]` (constancia H201 abajo).

**Constancia H201:** 329_p1928 — el fin corregido por D2 (el ancla vieja era «Halper» citado en el PROPIO considerando: la remisión de Zaffaroni a su disidencia) absorbe la nota al pie «(*) Dicha sentencia dice así: FALLO DE LA CORTE SUPREMA…». Variante HERMANA del marcador de esta entrada (sentencia remitida, no dictamen): el validador debe cubrir `Dich[ao] (dictamen|sentencia) dice as[ií]`. No-peor (la cita es texto físico de la página de 1928); el des-intercalado de esta entrada lo limpiaría.

### B163 — 334_p109: dictamen genuino zonificado como `sumario` (título no línea-inicial en el OCR)

**Componente:** parser (`zonificar_bloque` / `RE_DICT_HDR` — miss de anclaje, no FP).
**Origen / fuente del diagnóstico:** H196 (constancia del diff del ciclo B159: `dictamen_presente` True→False en 334_p109 destapó que el True previo era el bolsillo FP; el dictamen REAL de Righi — «Suprema Corte:» … «Buenos Aires, 7 de agosto de 2009. Esteban Righi.» — está zonificado como `sumario` desde siempre porque su título no aparece a inicio de línea en el OCR).
**Efecto:** `wc_dictamen` 0 / `dictamen_presente` False para un caso CON dictamen; `lineas_dictamen` no lo excluye de nada (benigno para outcome — el caso resolvió bien), pero el eje dictamen queda falso para ese caso. PREEXISTENTE: no lo crea ni lo agrava el fix B159.
**Estado de verificación:** `confirmado_caso_testigo` (1 caso leído; ¿clase? — «Suprema Corte:» sin header de título es forma conocida de tomos con dictamen embebido: dimensionar con detector «Suprema Corte:» en zona no-dictamen antes de diseñar).
**Estado del fix:** no diseñado.
**Constancia H208 (canal hermano destapado):** en la clase competencia-dirimente del pool sin_ancla, `considerando_text` ARRANCA con la voz temática del sumario editorial («JURISDICCION Y COMPETENCIA: Competencia ordinaria. Por la materia. Cuestiones previsionales/laborales/civiles…» — testigos 329_p1389, 329_p5190, 331_p1900, 330_p2345 y ~10/73 de la muestra H208). Doble lectura: constancia de zonificación (sumario dentro del considerando en layouts de competencia, familia de esta entrada) Y ancla candidata de materia de altísima precisión aparente — la voz NOMBRA la materia subyacente. Dimensionar como parte del diseño post-decisión-taxonómica.
**Referencias cruzadas:** B159 (contexto del destape), H052. H196, H208. Sin ID histórico.

### B164 — 347_p109: bloque con comentario DOCTRINAL parseado como fallo (outcome fabricado de narración)

**Componente:** localización / clase de entrada (no es un problema de anclas: el texto no es un fallo).
**Origen / fuente del diagnóstico:** H197 (lectura del extracto al adjudicar los picks expuestos de B162).
**Causa raíz (leída en 347_p109):** el bloque [4164,4440] contiene texto de análisis doctrinal («En síntesis, podríamos decir, conforme Carrió…»; el único «Por ello» es «Por ello, para la Corte…», narración) — probablemente material editorial del tomo tratado como fallo. El pick actual es «En consecuencia resolvió que no había mérito para revocar…» (narra al a quo) y `outcome=revoca` sale fabricado de esa narración.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (1 caso leído entero; cardinalidad de la clase SIN medir — ¿hay más bloques doctrinales en los tomos?).
**Validador propuesto:** dimensionar con señales de voz doctrinal («podríamos decir», «conforme <autor>», ausencia de carátula/firma canónicas) antes de diseñar; puede ser clase del catálogo/cruce más que del parser.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B162 (destape), familia B012/B045 (entradas espurias). H197. Sin ID histórico.

### B165 — D1 residual: metadata perdida en 2 flips (carátula del juez-PARTE muerta por el guard firma + salto a «Vistos» sobre apertura)

**Componente:** parser (`refinar_inicio_por_titulo`, guards D1 de v33.0).
**Origen / fuente del diagnóstico:** H200 (perímetro del ciclo consciente D1: clase regresiva del `diff_perimetro_d1`; adjudicación post-hoc estilo H178 «valor conocido-equivocado con unidad sucesora»).
**Causa raíz (leída en el diff de textos):** (a) **329_p1303 (Boggiano, juez-parte):** la carátula real «ANTONIO BOGGIANO» es indistinguible de una firma — `linea_es_firma_de_juez` la rechaza — y una CITA posterior con conector («…causa B.1695.XLI "Boggiano, Antonio s/ juicio político…») pasa `_es_caratula_v2` → ancla Δ32 dentro del cuerpo: `date`/`apertura_tipo` a ∅, `status` ok→ok_sin_marcador_apertura, considerando amputa el 1º). Los hermanos p1305/p3235 NO regresan (ningún match posterior pasa el guard → fall-through a T4 re-ancla idéntico). (b) **329_p1930:** el flip válido cae en «Vistos los autos: "H.87…"» salteando la apertura/fecha → misma pérdida de metadata sin amputación sustantiva (wc 1226→1214).
**Diagnóstico / evidencia:** `confirmado_cuantificado` — clase regresiva completa del perímetro = exactamente estos 2 (los otros 3 status-changes son etiquetado honesto del mecanismo nuevo: ok→ok_ancla_catalogo/vistos, adjudicados TP). 0 flips de decisión asociados.
**Diseño candidato (adjudicado con el dato H200, PoC propio antes de tocar):** (a) eximir el guard firma cuando la línea matchea el NOMBRE COMPLETO del caso (`_build_fullname_variants` ya existe, Pista 5b) — la identidad juez/parte se resuelve por posición y forma, NO por vigencia temporal (gate por período fabricaría FN sobre firmas genuinas publicadas tarde, clase Moliné/Bossert de B153, y sobre transcripciones B161); y/o (b) rechazar candidatos de carátula ENTRE COMILLAS de cita. (b) del caso 1930: exigir que el salto a un match válido no cruce una línea RE_APERTURA/fecha sin anclar antes.
**Estado del fix:** diseñado (candidatos), no implementado — unidad propia con flip-set (absorbe el D4 «vecinos homónimos» del plan B147 en su mitad juez-parte).
**Referencias cruzadas:** B147/D1 (origen), B153/H191 (Boggiano en JUECES_CONOCIDOS; publicación tardía), B161 (transcripciones), H178 (patrón costo-aceptado-con-sucesor). H200. Sin ID histórico.

### B166 — Outcome leído del dispositivo de la DISIDENCIA (mayoría-vs-disidencia): el último performativo del bloque no es el del caso — FIX PARCIAL H203 (vocabulario) + **FIX (c) H205 (panel por evidencia de zonas)** + **FIX (b1)-A H207 (peek de wrap en el resolutor)**; residual (b1)-B enumerado / (b2)→B161 / (d)=B167

**CONSTANCIA H216 — testigo sellado para (d): 343_p1457 (Bertuzzi).** El fix B168 le dio techo de votos (ivi=3411, header de Highton ahora contado) y mató TP el pick del voto (revoca de Highton, rel ~4325); el pick nuevo cae en la cadena de anclas argumentales «por ello» minúscula (~rel 2380, 25+ zonas dispositivo espurias 2380-3407 preexistentes) ANTES del dispositivo genuino de mayoría («Por ello, oído el señor Procurador General de la Nación interino, ⏎ se resuelve:» rel ~3352, numerado 1-10, item 2 = **Revocar** → valor real coincidente con el publicado viejo). Publicado v39: outcome=otro, is_merit=0 — costo aceptado H216 con recuperación esperada al cerrar (d): verificar que 1457 vuelva a revoca CON procedencia de mayoría. El operador sigue viendo mal-zonificados de esta familia al navegar: van acá como testigos, sin abrir unidad (regla PROMPT_H217).

**Componente:** parser (pick de dispositivo / zonificación de votos).
**Origen / fuente del diagnóstico:** H202 (paso 2 de la unidad M55+B154-bis: lectura del extracto .md de 344_p1102 para adjudicar su panel; corrección al candado de decisión H201, que había adjudicado el flip desestima→rechaza como «outcome lee el dispositivo real» — leyó UN dispositivo real, pero el del voto perdidoso).
**Causa raíz (hipótesis con testigo leído, mecánica NO adjudicada en código):** en 344_p1102 la estructura es sumario → dictamen → fallo de mayoría (dispositivo «se hace lugar a la queja… se revoca» + firma de 5 titulares L928-930, Rosenkrantz «(en disidencia)», Rosatti «(según su voto)») → voto Rosatti (concurrente, mismo sentido) → disidencia Rosenkrantz (dispositivo «se rechaza la queja» + firma solitaria al cierre del bloque). El publicado v34.0-post-B154bis: outcome=rechaza (el de la DISIDENCIA), nj=1 (solo la firma final), unanime — los tres incorrectos; el real: hace_lugar/revoca, panel 5, mixed. Candidatos de mecánica a adjudicar leyendo código+zonas: votos no zonificados (headers «Voto del Señor Ministro…» L931 y «Disidencia del Señor Presidente… Carlos Fernando ⏎ Rosenkrantz» L1172-1173 WRAPEADO — el wrap del header como causa candidata) → el resolutor pesca el último performativo; pariente del residual MEDIO-multivoto de H194 (~13 casos, dispositivo per-voto).
**Diagnóstico / evidencia:** `confirmado_caso_testigo` — 344_p1102 leído entero (extracto H202); dispositivo de mayoría, voto concurrente y disidencia citados verbatim en BITACORA H202. NO sana con B154-bis (los 5 son titulares ya en tabla — verificado: quedó en el pool M55 post-ciclo).
**Validador propuesto:** query sobre votos.csv/zonas.csv de 1102 (¿hay filas de voto? ¿zonas voto_separado?) para adjudicar la mecánica; después dimensionar la clase: casos donde por_ello_idx cae DESPUÉS de una firma-de-mayoría intermedia con headers de voto posteriores (instrumento read-only, patrón poc_b149).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B149/H194 (residual multivoto), M55 (1102 en el pool, adjudicado), B154-bis (destape), B045/B019 (pick de firma al fin del bloque). H201 (candado corregido), H202. Sin ID histórico.

**CORRECCIÓN DE MECÁNICA H203 (adjudicada con código v34.0 leído + votos/zonas publicados + extracto).** Las dos hipótesis del párrafo «Causa raíz» de arriba están MUERTAS con dato: (i) los headers wrapeados SÍ se zonifican (`detectar_votos_disidencias` concatena hasta 3 líneas, L1363-1375; zonas de 1102: voto_separado seg1 wc 8 + seg2 wc 9 con el wrap absorbido; n_votos_svoto/n_disidencias = 1/1 SIEMPRE fueron correctos); (ii) «el resolutor pesca el último performativo» es falso — `_barrer` devuelve el PRIMER performativo-con-firma del rango (L3654). Mecánica real, eslabón por eslabón: **(a) VOCABULARIO** — mayoría y voto Rosatti cierran con «En orden a lo que hasta aquí se ha expuesto» (fórmula idéntica en ambos, leída en extracto rel 900/1146), invisible a T1-T4 → T1/T2 barren (apertura=601, techo=913) y quedan VACÍOS; **(b) T3/T3b/T4 SIN TECHO DE VOTOS** — T3 re-barre (inicio, len(bloque)) (L3781-3785) sin chequeo de pertenencia del pick: encuentra el `por_todo_ello` GENUINO de la disidencia (rel 1388; regla P: firma solitaria 1391 en ventana + «se rechaza» RE_PERF) → outcome = el del voto perdidoso; **(c) PANEL FORWARD-ONLY** — `collect_firma_lines(bloque, por_ello_idx+1)` (L4117) solo mira hacia adelante del pick: toma la firma solitaria e ignora la firma de mayoría 910-912 que el PROPIO zonificador etiquetó `firma` (ancla firma_linea sin consumidor en el pick de panel) → nj=1/unanime; el writer de votos (L4271) itera SOLO los jueces de la firma pickeada → Rosatti sin fila pese a estar en marcadores, Rosenkrantz `posicion=mayoria` (firma sin calificador) con `texto_voto` de disidencia = la contradicción publicada. Colateral: la zona dispositivo 1328-1390 publicada era ancla de Pasada 1 sobre el wrap-FP «por ello desestimar» (→ B167), no del pick.

**FIX PARCIAL APLICADO H203 (parser v35.0, MAJOR) — componente (a) vocabulario:** variante T1 incondicional `en_orden_expuesto` (`^En orden a lo que hasta aqu[íi] se ha expuesto\b`, re.I). Superficie corpus-wide (superficie_b166): forma amplia «^En orden a lo» = 16 / 14 argumental-dictamen → MUERTA; estricta 2/2 TP (ambos en 1102), 0 FP. INCONDICIONAL obligada: el performativo wrapea a la línea siguiente y el resolutor no peekea (constancia H194). Espec = `poc_b166_variante.py` v0.2 (H203/, A/B fuente única con parser importado): E0 0/5894 · flip-set {1102} EXACTO (baseline `poc_b166_flipset.csv`). Validación del ciclo: candado de decisión completo (hace_lugar · mixed · nj 5 · full bench · is_merit 1) + considerando descontaminado (−95 wc, el golden traía dispositivo+firma adentro) + votos +4 + zonas +2 + blind byte-idéntica + manifest [CLEAN] 64 + gate M55 pool 46→45 baja exacta {1102} + regresión post-fix flip-set VACÍO. **Regresión viva:** `poc_b166_variante --esperar-version 35.0 --post-fix --out propio` → E0 0/5894 · flip-set VACÍO.

**RESIDUAL ESTRUCTURAL ABIERTO (los componentes (b) y (c) de la mecánica):** el vocabulario curó a 1102 y a cualquier hermano de fórmula futura, pero la clase mayoría-vs-disidencia sigue armada para cualquier caso cuyo dispositivo de mayoría sea invisible por OTRA razón. Diseños NO triviales: (b) un techo duro en T3 rompería su propósito (existe justamente para buscar más allá del techo, B067) — candidato: chequeo de pertenencia post-pick (pick ≥ inicio_votos_indiv = señal de re-inspección, no rechazo automático) con flip-set propio obligatorio; (c) candidato: consumidor de la firma_linea temprana del zonificador para el pick de panel (la evidencia ya existe, falta cablearla). **Tableros medidos H203 (clase_b166_zonas, baseline `clase_b166_zonas_out.csv` en H203/):** C2 = 16 casos nj=1∧hay-votos, TODOS ⊂ pool M55 (gemelos evidentes 344_p441 y 344_p575; ojo: 441 NO tiene la huella de zonas de 1102 → mecánica posiblemente distinta, adjudicar por extracto) · C1-no-M55 = 8 casos unanime∧nd≥1 con nj≥3 (329_p928, 329_p1930, 329_p6087, 330_p3801, 334_p35, 343_p1800, 344_p1444, 348_p1505 — clase blanda: vp mal, panel quizás bien) · constancia: la huella de zonas firma-pre-voto ∧ dispositivo-post-voto NO discrimina (2096 = layout normal multivoto; cada voto zonifica SU dispositivo — la clase solo es visible con el pick, instrumento PoC-réplica si se abre (b)).

**ADJUDICACIÓN H204 — componente (c) COMPLETO (sesión read-only, v35.0 sin cambio): gemelos leídos, regla validada corpus-wide, flip-set candidato ≈41 dimensionado.** (1) **344_p575** adjudicado = clase 1102 vía el residual-wrap DOCUMENTADO de `en_virtud_perf` (H194-A2): mayoría cierra «En virtud de lo expuesto, de conformidad con lo dictaminado por ⏎ …se hace lugar» (extracto 759-763) — el zonificador la ve (peek de wrap, zonas dispositivo 759-763 + firma 764-765 = huella 1102) y el resolutor no (perf en línea obligatorio) → T3 sin techo pesca el «Por ello» del voto de Maqueda (774-777 == pe publicado verbatim) → panel = «Juan Carlos Maqueda.» (778 == firma_raw 20 chars). Ground truth: panel 4, mixed, Rosatti disidencia parcial. La regla (c) original lo cubre. (2) **344_p441** adjudicado = mecánica NUEVA firma-colectiva-post-voto: pick de outcome CORRECTO (T1 clásico 1091); la firma del panel de 5 (1382-1384, zonificada) está POST voto concurrente de Rosatti → collect(pick+1) come el header del voto → nj=1 «mayoria»; header de disidencia wrapeado (1389-1390) rompe la extracción del juez. La regla original NO lo cubre → **ENMIENDA c′: primera zona firma post-apertura cuyo collect parsea PANEL (nj≥2 ∨ calificador RE_CALIFICADOR), cualquier posición; fallback a la original.** (3) **Regla medida** (`poc_b166_c_regla` v0.1→v0.2, H204/, fuente única): v0.1 mató dos defectos con dato (c′ sin post-apertura pescaba bleed, 11 casos; panel del span verbatim ≠ semántica del consumidor → 134 artefactos wrap clase H190-b); v0.2 (panel vía `collect_firma_lines(bloque, zona_ini)`) → **full match 5643/5687 (99,2%)** · 44 mismatches · ancla 1102 OK · baseline `poc_b166_c_regla_v02_out.csv`. (4) **Flip-set candidato ≈41:** pool c_nj>pub_nj 21 (11 C2 + 330_p3801 [C1] + 330_p3141/331_p1397/332_p5 + sin_firma 330_p2794/345_p378/347_p1084 + conjuez 329_p3649/329_p5317 + 340_p1993 [1C H190, leer]) + clase A 14 (pub inflado por voto tragado → B168) + prosa-con-juez 4 (330_p2799/340_p1510/347_p2154/346_p965=B160) + {441, 1396} vía c′. (5) **Residuo con clase 7:** 329_p3148/4426/4446 (primera-zona-firma-FP en sagas conjuez) · 329_p4140 (dos firmas de 7, sets distintos) · 339_p270 (zona arranca 1 línea tarde, pierde juez wrapeado) · 347_p520 (zona arranca en línea-prosa «…Doctor Don Horacio Rosatti.», guarda `_RE_FIRMA_COMPLETA` corta a nj1 con el panel real una línea abajo) · 348_p708 (única zona firma post-primer-voto, nj1 conjuez — puede ser dato correcto, extracto pendiente). **Estado del fix (c): DISEÑADO** — consumidor c′ en el camino del panel (L4124-4144), collect desde la zona elegida, fallback al comportamiento actual si no hay candidata; **pendiente PoC-réplica A/B** (patrón poc_b166_variante: E0 0/5894, flip-set SELLADO vs ≈41, extras = FRENAR/adjudicar) + ciclo — el PoC H204 compara regla-vs-publicado, NO código-vs-código; segundo orden (posiciones/n_titulares/is_full_bench/vp/votos.csv ±filas) solo lo captura la réplica. = **H205**.

**FIX (c) APLICADO H205 (parser v36.0, MAJOR):** consumidor `panel_cprima` (L1273) cableado en procesar_archivo ANTES de collect(pick+1)/A001 (L4174), independiente de por_ello_idx: primera zona firma (run contiguo de `_zonas_linea` post-relabel A1) con inicio > primer índice de zona apertura (−1 si no hay), cuyo `collect_firma_lines(bloque, zona_ini)` parsea PANEL (nj deduped ≥ `_MIN_JUECES_PANEL`=2 ∨ calificador); sin candidata → comportamiento v35.0 verbatim. Espec `poc_b166_c_replica.py` v0.1 (H205/, E0 0/5894) + adjudicación completa `adjudicar_h205.py` [OK]. Flip-set SELLADO 34 = 31 TP + 3 costos (→ B169): baseline `poc_b166_c_replica_out.csv`. Validación: gate M55 pool 45→29 (17 bajas ⊆ flip-set, 1 alta adjudicada = 339_p270) · sin_firma 12→8 · votos +66 · manifest [CLEAN] 64. Residuales de B166 que (c) NO cubre: **(b)** T3/T3b/T4 sin techo de votos — el OUTCOME de la clase sigue expuesto (testigo vigente: 4140 publica outcome/pe de la sentencia embebida en nota al pie, panel ya correcto) — y **(d)** wrap-FP RE_POR_ELLO minúscula (=B167). Regresión propia: réplica `--esperar-version 36.0 --post-fix` → E0 0/5894 + flip-set VACÍO.

**SUPERFICIE (b) H206 (read-only, sellada):** instrumento `poc_b166_b_superficie.py` v0.1 (H206/; tronco verbatim de `poc_b166_c_replica` + réplica-con-atribución-de-tier de las 5 llamadas de `resolver_dispositivo` L3806-3852; candados E0 pe==publicado 0/5703 y Etier réplica==canónico 0/5703; baseline `poc_b166_b_superficie_out.csv`). Pool expuesto (pick ≥ ivi ∨ zona pre-relabel voto_separado) = **13, TODOS t3-post-techo con pick en zona dispositivo** (t1 5642 · t2 13 · t3 13 · t3b 1 · t4 12 · none 22 — T3b/T4 aportan 0). **El componente (b) se PARTE en dos con dato:** **(b1)** t3-post-techo, pool 13; **(b2)** sentencia-embebida-en-nota: **4140 NO está en el pool — su pick es t1 DENTRO de la ventana (140 < ivi 146)**, el dispositivo de la embebida está zonificado como dispositivo válido → ningún techo/pertenencia puede verlo; su fix es el des-intercalado B161 (corrección de constancia: el «testigo vigente 4140» de esta entrada estaba mal clasificado). **Adjudicación 13/13 por extracto (H206):** sub-clase **A** perf-wrap «En virtud de lo expuesto» ⏎ (344_p575, 340_p1940, 347_p2160) — valor COINCIDENTE con dispositivo de mayoría casi calcado; el residual documentado H194 (perf-variantes del resolutor exigen perf en la MISMA línea) — **candidato de fix más barato: peek de wrap en el guard RE_PERF de las perf-variantes del resolutor** (espejo del peek que el zonificador usa desde H194/H197); flips esperados = texto/pe, 0 flips de decisión en los 3; superficie propia obligatoria antes (el peek puede re-pickear otros casos). Sub-clase **B** fórmula-de-mayoría no catalogada o mid-línea (330_p3141 «; por lo que deberán remitirse» mid-línea · 330_p3801 «Conforme lo señalado en los considerandos precedentes… se re-⏎suelve» · 332_p2237 «Por lo tanto» [variante con constancia de MUERTE H194 — acá era el dispositivo real] · 343_p300 «En atención al estado… se resuelve» · 332_p5 «Conforme los argumentos… se declara» mid-párrafo · 340_p204/344_p757 honorarios «En atención a…») — **todo el daño real vive acá: 2237 outcome INVERTIDO** (publicado desestima; la mayoría DISPONE la consulta al TPR) · **343_p300 INCORRECTO** (otro vs competencia; pe = disidencia truncada en habilitación de feria) · 3141 pe con mandato INVERSO y etiqueta salvada · 332_p5 etiqueta divergente; 204/757/3801 coincidentes → **daño de decisión total = 4/5894 (0,07%), enumerado**; vocabulario NO escala (una variante ya tiene constancia de descarte). Sub-clase **C** pick tardío CORRECTO (348_p728 ivi-ESPURIO por cita wrapeada «disidencia de los señores jueces…» → B170 · 347_p1084 dispositivo CONSOLIDADO impreso DESPUÉS de todos los votos, pick correcto con ivi genuino · 343_p1024 mayoría SIN dispositivo impreso, el del voto es la única fuente) → **constancia dura: techo duro en T3 y chequeo-de-pertenencia naive MUERTOS con dato** — el mismo mecanismo que expone a B rescata a C, indistinguibles por posición (solo por lectura). Estado (b1): pool sellado y adjudicado; fix candidato = sub-clase A (unidad propia con superficie + flip-set); sub-clase B queda enumerada-con-clase (fix no rentable hoy; los 2 graves NO habilitan M56, condición de activación no cumplida). Referencias: B161 (b2), B170 (ivi-FP), H194 (perf-wrap y «Por lo tanto»), H206.

**FIX (b1)-A APLICADO H207 (parser v37.0, MAJOR):** peek de wrap en el resolutor — `_barrer` computa `cola_wrap = bloque[k+1].strip()` (espejo verbatim del call-site del zonificador, Pasada 1) y la pasa a `es_candidato`; los 4 `_cand_*` +1 parámetro con default `""` (t2/t4 lo ignoran; `_cand_estructural`/`_cand_t3b` lo forwardean a `detectar_apertura_dispositivo`). Cero regex nueva; monótono por construcción (solo agrega candidatos). Alcance exacto = `RE_DISPOSITIVO_VARIANTES_PERF` (las `ZONIF_PERF` son incondicionales con `zonif=False`, el peek no las toca — la distinción con el descarte H203 queda limpia). Espec = `poc_b166_b1a_peek.py` v0.1→v0.2 (H207/; réplica verbatim de `_barrer`+cascada porque `es_candidato(stripped)` no acarrea el peek; E0 0/5703 · E0'' 0/5703). Flip-set SELLADO **4 = 4 TP** (baseline `poc_b166_b1a_peek_out.csv`): los 3 testigos A (t3→t1, exposición 1→0, valor coincidente verificado en producción, 0 flips de decisión) + **344_p2779 recuperación** adjudicada por extracto (mayoría en_virtud+perf-wrap, disidencia «Por lo tanto» invisible por diseño → sin_dispositivo/none; pick 191 pre-ivi = mayoría; outcome→desestima). Riesgos vacíos: 0 re-picks intra-T1 · anclas negativas C (728/1084/1024) sin flip. Ciclo: zonas/editorial byte-idénticos (relabel A1 no-op) · blind byte-idéntica · gate M55 pool 29 sin movimiento · manifest [CLEAN] 64 (sha casos 19028de5412d…). Regresión propia: `--esperar-version 37.0 --post-fix` → flip-set VACÍO + E0''=={4}; radar (b) pool 13→10 exacto. **El residual documentado H194 queda CERRADO.** Residual de B166 tras (b1)-A: (b1)-B enumerada (7 casos, daño 4) · (b2)→B161 · (d)=B167.

### B167 — Wrap-FP de RE_POR_ELLO: «por ello» en minúscula a inicio de línea por corte del OCR (familia B159/B162, ahora sobre la variante madre)

**Componente:** parser (detectar_apertura_dispositivo / T1 / ancla de Pasada 1).
**Origen / fuente del diagnóstico:** H203 (adjudicación de B166 en 344_p1102: la zona dispositivo publicada 1328-1390 era ancla de Pasada 1 sobre «…Corresponde ⏎ por ello desestimar la queja interpuesta.» — prosa argumental del considerando 5° de la disidencia, con «por ello» a inicio de línea SOLO por el wrap del OCR).
**Causa raíz:** `RE_POR_ELLO` es re.I y `.match()` sobre línea stripeada; el wrap del OCR deja el conector en minúscula a inicio de línea y el guard `POR_ELLO_ARGUMENTAL` solo filtra verbos conjugados (concluyó/estimó/…) — infinitivos y demás continuaciones («desestimar», «que», «no», «la», «debe»…) pasan. Mismo mecanismo que B159 (RE_DICT_HDR narrativo) y B162 (en_consecuencia): conector wrapeado a inicio de línea.
**Diagnóstico / evidencia:** `confirmado_cuantificado` — superficie corpus-wide medida H203 (`superficie_b166.py`, H203/): **76 líneas** `^por ello` minúscula estricta; distribución de primera-palabra dominada por continuaciones argumentales fuera del set (que/no/la/debe/el…; solo «entendió» ×2 cae en el guard). Efecto hoy: anclas de zona dispositivo espurias (huella tipo B162: en 1102, ~60 líneas argumentales pintadas dispositivo) + candidatos T1 vivos en el resolutor — **riesgo de pick robado y outcome corrupto donde el FP tenga una firma a ≤40 líneas** (en 1102 no la tenía: solo ensució zona). Testigo de zona: 344_p1102 rel 1328 (leído en extracto).
**Validador propuesto / discriminador candidato:** case-sensitivity — el dispositivo genuino «Por ello» abre párrafo capitalizado; el wrap-FP es minúscula. ADVERTENCIA B159 obligatoria antes de sellar: medir si existe ALGÚN dispositivo genuino en minúscula corpus-wide (precedente: el título de dictamen genuino existía en versalitas-OCR y obligó a conservar re.I); el pool de 76 se adjudica por lectura muestreada + cruce con picks publicados (¿alguno de los 76 ES por_ello_idx hoy?).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B159, B162, B166 (destape y testigo), B067 (perf-gate como patrón alternativo si case-sensitivity falla). H203. Sin ID histórico.

### B168 — Colector de firma traga el VOTO entero: header de voto invisible → firma_raw inflada, n_jueces con duplicados, posiciones PISADAS — **VOCABULARIO CERRADO H216 (v39.0) · DEDUP + PEEK-E CERRADOS H217 (v40.0/v41.0)**; residual = 329_p5741 (sub-clase E+vocab)

**Componente:** parser (`collect_firma_lines` breaks / `RE_VOTO_HDR`; consumo en `n_jueces` L4236 y columna `jueces`).
**Origen / fuente del diagnóstico:** H204 (caracterización de los mismatches del PoC B166 (c) v0.2: clase «pub_nj > regla con set idéntico»; adjudicada leyendo el `firma_raw` publicado de los 24 casos con `query_firma_raw_clase_a`, H204/).
**Causa raíz:** los breaks de `collect_firma_lines` frenan en `RE_VOTO_HDR`/`RE_DISID_HDR`, pero el header en la variante «**Voto la señora ministra doctora doña** Carmen M. Argibay» (orden/género distintos del «Voto del Señor Ministro Doctor Don…») no matchea → el colector sigue y `firma_raw` = firma del panel + VOTO COMPLETO + firma del voto. Aguas abajo: `parse_firma` deduplica por POSICIÓN y no por nombre, y `n_jueces = len(firma_parsed["jueces"])` (L4236) → el juez del voto se cuenta 2-3 veces y la columna `jueces` publica el nombre repetido. Testigo 331_p1028: firma_raw 526 chars con el voto de Argibay adentro; pub nj9 / jueces «…| Argibay | Argibay | Argibay»; panel real 7.
**Diagnóstico / evidencia:** `confirmado_cuantificado` — 14 casos con duplicado de nombre en firma_raw (query H204): 329_p3956, 331_p419, 331_p1028, 331_p1302, 331_p2376, 331_p2470, 332_p460, 337_p966, 338_p539, 340_p1236, 346_p629, 346_p931, 347_p1495, 348_p1751. Sospecha colateral SIN adjudicar: si el colector se tragó el voto, `detectar_votos` puede haber perdido la FILA de ese voto en votos.csv (adjudicar en el ciclo del fix B166 (c), cuyo flip-set los incluye a los 14 como mejoras de panel).
**Validador propuesto:** el propio ciclo del fix B166 (c) muestra el flip de estos 14 (nj baja al panel real); aparte, superficie corpus-wide de headers de voto en formas no cubiertas por RE_VOTO_HDR (grep de variantes «Voto (de )?la señora…», «Voto de los señores…» etc.) para dimensionar si hay más allá de los 14.
**Estado del fix:** no diseñado. Candidatos: (a) ensanchar RE_VOTO_HDR/breaks del colector a las variantes de género/orden (con superficie ANTES, patrón B159); (b) el fix B166 (c) corrige el PANEL de los 14 por otra vía, pero `firma_raw` seguiría inflado si el colector arranca en la misma zona — dimensionar tras (c).
**CONSTANCIA H205 (medida en la réplica del fix B166 (c)):** el flip-set real curó SOLO 2/14 (331_p419 nj9→5, 348_p1751 nj5→3 — c′ arranca en otra zona); en los otros 12, c′ elige la MISMA zona donde collect(pick+1) ya arrancaba → output idéntico, firma_raw sigue inflado y n_jueces sigue con duplicados. El «nj baja al panel real» de la adjudicación H204 era el DEDUP del contador del PoC (nj = len(set de nombres)), no un collect distinto. Ítem nuevo de la clase: 329_p2063 (recuperado sin_firma→panel por c′) publica duplicados posicionales «Fayt | Zaffaroni | Fayt | Zaffaroni» = misma mecánica de conteo. El fix propio de B168 (breaks del colector) sigue pendiente con los 12 + 2063 como pool.
**Referencias cruzadas:** B166 (c) (destape y absorción parcial), B160 (familia colector: breaks incompletos; +4 casos H204 de arranque-en-prosa: 330_p2799, 340_p1510, 347_p2154, 347_p520 — y 346_p965 la expectativa original), B148 (predicados de firma), B155. H204. Sin ID histórico.
**CIERRE H216 (vocabulario) — parser v38.0→v39.0 (MAJOR):** la sospecha colateral se adjudicó CORREGIDA: la fila de voto NO se pierde — se DUPLICA (los duplicados posicionales viajan a votos.csv), y lo que sí se pierde es el TEXTO del voto (10/13 con 0 filas wc_voto>0) más la POSICIÓN real: `posiciones` (dict keyed-by-nombre, last-write-wins) borraba 11 pares en 10 casos, 3 disidencias publicadas como mayoria. Universo sellado por superficie corpus-wide (`superficie_b168.py` v0.3 + extractos): 61 casos, 6 clases; el pool 13 = 10 header-invisible + 2 «Ampliación de fundamentos» + 1 conteo posicional (2063). **Fix aplicado:** RE_VOTO_HDR/RE_DISID_HDR ensanchadas (orden verbal-primero, «Voto Concurrente», femenino Vicepresidenta/Presidenta, «de el», «Ampliación de Fundamentos» lado voto) + rama calificador ampliación→«según su voto» vía RE_CALIFICADOR_FIRMA local + Antelo en jueces_csjn.csv. Validación: PoC A/B/B2 E0 0/5894 · flip-set 40+4 sellado (`poc_b168_vocab_baseline.csv`, H216/) · 1 costo aceptado adjudicado (343_p1457 → testigo B166(d)) · blind byte-idéntica · M55 sin movimiento · votos −14 con aritmética exacta · manifest [CLEAN] 65. **RESIDUAL VIVO de esta entrada:** (i) clase E wrap-truncado — 21 casos sellados en `b168_universo_sellado.csv` («DISIDENCIA PARCIAL DE LA ⏎ SEÑORA…»); fix candidato = peek de wrap en los TRES consumidores, superficie del peek ANTES (unidad 1 de PROMPT_H217; mismo riesgo 1457: los 21 mueven ivi y pueden re-exponer picks); (ii) dedup por NOMBRE en parse_firma — cura 2063 (nj 4→2, re-evaluar vp vía B087) + defensa estructural, superficie de dups post-v39 primero; (iii) headers CONJUNTOS asignan texto solo al primer juez (constancia 345_p869: disidencia Rosatti+Maqueda, texto a Rosatti, Maqueda fila sin texto — coherente con el diseño de marcadores, no bug nuevo); (iv) firmas wrapeadas Tyden/Corchuelo en desconocidos = familia truncamiento v27.0, no de esta entrada.

**CONSTANCIA H206:** el pool queda RECONFIRMADO por instrumento independiente — `superficie_b169.py` (H206) midió `dup_nombres` (nj posicional > nj deduped) sobre los 5.689 picks c′ y dio **13 exactos = los 12 de clase A que (c) no curó + 329_p2063**, con 331_p419 y 348_p1751 correctamente ausentes (curados H205). Segunda vía, mismo pool.

**CIERRE H217 (dedup por nombre) — parser v39.0→v40.0 (MAJOR):** residual (ii) CERRADO. Superficie post-v39 primero (dos instrumentos independientes sobre los canónicos: nombre repetido en columna `jueces` = 1 caso; pares (caso, juez) duplicados en votos.csv = 2, ambos de 2063 — los 12 de clase A quedaron absorbidos por el vocabulario H216): **único dup restante = 329_p2063, confirmando la aritmética H216 («las 2 de 2063, que queda para el dedup»)**. Fix en `parse_firma`: dedup por NOMBRE preservando orden y PRIMERA entrada, aplicado DESPUÉS del loop de calificadores (dedup temprano extendería la ventana [fin, siguiente_inicio] del juez anterior a través del match borrado y le robaría el calificador al duplicado — trampa detectada en diseño, H217) + `has_voto`/`has_disid` recomputados desde la lista final (consistencia posiciones↔vp; edge dup-con-calificador vacío hoy, candado VP 0 flips corpus-wide). `panel_cprima` ya dedupeaba para su gate (L1337) → selección c′ invariante por construcción. Espec = `poc_b168_dedup.py` v0.1 (H217/; candados E0 A==publicado 5894/5894 · E0'' réplica==real 5894/5894 · VP 0 flips; baseline `poc_b168_dedup_baseline.csv`). **FLIP-SET SELLADO {329_p2063}**: nj 4→2 · n_titulares 4→2 · vp sin flip (B087 re-aplica idéntico) · posiciones sin cambio (el dict ya dedupeaba). Ciclo: diff adjudicado contra git 1 fila casos / −2 filas votos (27.902→**27.900**), 0 fuera del set · textos/zonas/editorial byte-idénticos (blind por construcción, clave n300 ausente del git status) · ripple normas.csv ⊆{2063} (extraer_normas consume votos; la fila dup de Zaffaroni con texto se extraía dos veces) · regresión propia post-fix E0 5894/5894 + E0'' == {2063} + flip-set VACÍO · **gate M55 pool 29→30, alta única {2063} demostrada por Compare-Object contra el baseline H216**. Constancia de método: el regolden se corrió ANTES del consciente (bloque de comandos del asistente sin el paso bloqueante — familia H191); el candado anti-H178-2 del orquestador ABORTÓ con «producción stale» y el ciclo se reparó fix-forward. **CONSTANCIA MAYOR del cierre: el dedup cierra el CONTEO, no el caso — y el caso resultó no ser el caso: 329_p2063 está MAL LOCALIZADO (su bloque es la cola de Rusillo/329_p2062) → B173.** El nj=2 publicado es el conteo honesto de un bloque ajeno. **RESIDUAL de esta entrada tras el dedup: SOLO (i) clase E wrap-truncado (21) — CERRADA la MISMA SESIÓN, ver CIERRE H217 (clase E) abajo**; (iii) headers conjuntos y (iv) Tyden/Corchuelo siguen como constancias de otras familias.

**CIERRE H217 (clase E, peek de wrap) — parser v40.0→v41.0 (MAJOR):** residual (i) CERRADO con rinde **20/21**. Superficie primero (`superficie_b168e.py` v0.1, H217/): pool truncado corpus-wide **26 = los 21 E sellados + 5 FP** («VOTO» pelado de índice/voces de sumario 347-1); **discriminador sellado = JOIN contra RE_VOTO_HDR/RE_DISID_HDR reales: los 5 FP no joinean → 0 FP por construcción; 2.889 headers completos intactos (el peek ni corre); join matchea 20/21**. Lectura Gate 2: `detectar_votos` YA extiende `header_completo` con offset-loop (+3 líneas, saltea vacías, frena en Considerando) para extraer el juez — los headers completos de 2 líneas ya vivían así → la clase E no necesitaba mecánica nueva aguas abajo, solo que el match inicial dispare. Fix = helper `_hdr_tipo_wrap(stripped, cola_wrap)` (fuente única; cola estricta k+1, espejo H207) cableado en los TRES consumidores (breaks del colector L1198 · detectar_votos L1455 · zonificador Pasada 1 L3420). Espec = `poc_b168e_peek.py` v0.3 (H217/; brazos A/B = código real instalado vs código real parcheado en memoria — cero réplica de lógica; harness espejo verbatim de main(); candado E0 A==publicado 5894/5894 en 39 columnas). **FLIP-SET SELLADO 20 = 20/20 TP ⊆ E20** (`poc_b168e_peek_baseline.csv`): nd +1 los 20 (Δ+20 exacto, nsv +0) · wc_mayoria/wc_votos SOLO en 11 (ivi None→k: la disidencia tragada era el único voto separado y su texto se contaba como MAYORÍA — la reparación real) · vp 0 flips (la disidencia ya se conocía por el calificador de la firma) · votos ±0 filas (el disidente ya tenía fila) · firma_raw/por_ello/considerando/dictamen 0 diffs en el dict completo → **textos.csv BYTE-IDÉNTICO (sha f2dcf8fa46f3 invariante v40→v41) → blind por construcción, clave n300 ausente del git status** · **riesgo 1457 VACÍO CON DATO: 0 flips de outcome/is_merit/es_queja/is_originaria**. Enmienda de contrato declarada en la adjudicación: la re-partición de texto_voto alcanza a los 20, no solo a los 11 — 1092 pobló el texto de Argibay con aritmética exacta (fila vieja −544 wc == fila nueva +544); la cota real ⊆{20} se sostuvo. Ciclo: diff consciente adjudicado fila a fila contra el baseline + conjunto completo por git (casos 20/0 fuera · votos ⊆20/0 · zonas ⊆20/0, +12 filas netas por splits voto_separado) · regolden [CLEAN] 65 · gate M55 pool 30 SIN movimiento · regresión propia post-fix «parche no aplica → convergencia declarada». Ripple normas ADJUDICADO: 8 casos = 2063 ∪ 7 de los 20 (texto_voto nuevo cita leyes → ámbito voto), 0 fuera — cerró de paso la hipótesis pendiente de U2. **RESIDUAL FINAL DE B168: 329_p5741 ÚNICO** — sub-clase E+vocab («DISIDENCIA DE LOS ⏎ DOCTORES CARLOS S. FAYT Y E. RAÚL ZAFFARONI.»; el join tampoco matchea: el header salta directo a DOCTORES sin cargo del grupo). Ensanche del grupo cargo a «Doctor» MUERTO CON DATO (grep del operador: 16 citas narrativas line-initial «voto/disidencia del doctor X…» que el match ensanchado agarraría; y la ZONA no las saca — el zonificador corre en Pasada 1 pre-zonas y detectar_votos no excluye cuerpo). Constancia lateral 5741: el next2 («Visto el expediente Nº 2.667/2004 del registro de la Administración General…») sugiere resolución administrativa publicada entre fallos — observación, no se abre. Constancia de método: dos iteraciones del PoC quemadas por schema inventado (columna `source_file` inexistente en fallos_localizados.csv; clave de headers por filename en vez de `(tomo, archivo)`) — Gate 1 violado por el asistente, reparado leyendo main() completo + verificando los headers de los CSV en disco (regla REE reafirmada por el operador).

### B169 — Zona firma FALSA POSITIVA de PROSA densa en nombres: sobrevive los guards B148 y c′ la consume (3 costos aceptados del fix B166 (c)) — ADJUDICADA H206: clase = 3, costo sostenido, fix diferido

**Componente:** parser (zonificador Pasada 1 `firma_linea` / `linea_es_firma_de_juez` sobre prosa; consumo nuevo en `panel_cprima`).
**Origen / fuente del diagnóstico:** H205 (adjudicación del flip-set de la réplica B166 (c): los 3 casos donde el fix EMPEORA comparten mecánica).
**Causa raíz:** líneas de PROSA con enumeración de jueces (cita de precedente con panel, recusación/excusación, «ha perdido virtualidad… inoficioso») pasan `linea_es_firma_de_juez` — el residuo-prosa B148 corre por línea y la línea individual parece firma — → zona firma espuria TEMPRANA en el bloque → c′ (primera zona post-apertura que parsea panel) la elige antes que la firma real.
**Diagnóstico / evidencia:** `confirmado_cuantificado` sobre el flip-set H205 — 3 casos con valor conocido-equivocado publicado en v36.0: 339_p270 nj3→2 (prosa de recusación 2.175 chars; «Luis Lorenzetti» wrapeado sin RICARDO no matchea el patrón) · 329_p3148 nj9→3 (cita «(voto de los jueces Moliné O'Connor, Belluscio…)») · 329_p4446 nj7→9 (infla Zaffaroni/Fayt desde prosa de excusación). Costos ACEPTADOS con constancia en el ciclo H205 (31 TP vs 3): baseline `poc_b166_c_replica_out.csv`. 339_p270 quedó visible en el pool M55 post-H205 (la alta única adjudicada).
**Validador propuesto:** superficie corpus-wide de zonas firma cuyo `collect_firma_lines(zona_ini)` devuelve raw largo con cola de prosa (los 3 malos: 428/866/2.175 chars vs firmas reales compactas) ANTES de diseñar el discriminador — dimensionar cuánto más hay de la clase fuera de estos 3.
**Estado del fix:** no diseñado. Candidatos: (a) discriminador sobre el RAW colectado (no la línea — la línea ya pasó B148), p.ej. exigencia de forma-de-firma en el arranque del raw; (b) endurecer la zonificación de firma_linea sobre prosa (riesgo FN, medir primero). NO parche ad-hoc por caso.
**Referencias cruzadas:** B166 (c) (consumidor que la expone), B148 (guards que la dejan pasar), B160/B168 (familia colector), M55 (339_p270 en el pool). H205. Sin ID histórico.

**SUPERFICIE H206 (adjudicada — COSTO SOSTENIDO, fix DIFERIDO):** `superficie_b169.py` v0.2 (H206/, read-only, canónicos como insumo + parser importado como fuente única; candados E0t-tiling 0 · E0c pick-script == `panel_cprima` real 0 · **E2 corpus-wide: pick c′ == `b_firma_raw` del baseline H205 en TODO caso, 0**; baseline `superficie_b169_out.csv`, 9.752 runs). **Clase sobre PICKS = exactamente los 3 costos conocidos, 0 miembros nuevos**: picks con señal (chars≥300 ∧ frac_lower4≥0,30 ∧ sin dup) = 5, y los 2 no-anclas se adjudican con lo ya sellado (348_p1751 = clase-A curada H205, firma real de 3 + cola «en los términos…» → familia colector B160/B168, la zona es genuina; 329_p5317 = enumeración de conjueces sobreviviente por-diseño B148, TP del flip-set). Franja corta 150-299 barrida: 6, todas firmas legítimas cargadas de «según su voto» (piso de frac de firma-con-calificadores, no prosa). Escenario «clase chica, no amerita fix» del PROMPT_H206 confirmado: el discriminador queda diferido SIN unidad propia; los 3 costos siguen con constancia y 339_p270 visible en el pool M55. **DESTAPE (dato del prerequisito para C/M57):** runs de zona firma NO-pick = 4.063 → **1.243 califican panel** (nj≥2 ∨ calificador, medido con funciones del parser) · 807 con raw≥300 chars · ~86% de esos 807 con head clase header-de-voto-wrapeado + «Considerando:» (clasificación heurística del instrumento, SIN adjudicar caso a caso) — pool latente INERTE hoy (c′ ya pickeó una zona anterior) pero letal para cualquier consumidor nuevo de bordes de zona firma (opción C «frená donde termina la zona firma», consumidores M57). H206.

**RATIFICADA H217 (decisión del operador — U3 del PROMPT_H217, read-only):** costo sostenido, discriminador sigue diferido y acoplado a C/M57. Dato fresco de la ratificación: los 3 vigentes e idénticos bajo v40.0/v41.0 (339_p270 nj=2 · 329_p3148 nj=3 · 329_p4446 nj=9 — verificados al abrir la sesión; ni el dedup ni el peek tocan la mecánica por construcción); 339_p270 estable en el pool M55 (30) por cuarta corrida consecutiva del gate — ruido conocido del radar, 0 crecimiento de la clase desde H206.

### B170 — `detectar_votos_disidencias` FP: cita de precedente «disidencia de los señores jueces…» wrapeada a inicio de línea dispara header → `inicio_votos_indiv` espurio

**Componente:** parser (`RE_HEADER_VOTO_DISIDENCIA` / `detectar_votos_disidencias`; consumidores del ivi: techo T1/T2 del resolutor, `wc_mayoria`/`wc_votos`, conteos de votos).
**Origen / fuente del diagnóstico:** H206 (adjudicación por extracto del pool B166 (b1): 348_p728 leído entero).
**Causa raíz (leída en 348_p728):** la cita «…(Fallos: 342:1061, ⏎ disidencia de los señores jueces Maqueda y Rosatti).» wrapea y la segunda línea arranca con la forma de header de disidencia → ivi = 307 ESPURIO. Familia wrap-a-inicio-de-línea (B159/B167, ahora sobre el detector de votos).
**Efecto medido en el testigo:** el techo T1/T2 aplicado con el ivi falso EXCLUYÓ el dispositivo real (L364, la opinión principal Rosatti+conjueces) de la ventana → T1 falló POR el FP y el caso quedó en el pool expuesto (b1); T3-sin-techo lo rescató (outcome `competencia` CORRECTO — el TP que mata el techo duro, constancia sub-clase C). El FP ya daña el recall de T1 hoy y contaminaría cualquier consumidor futuro de pertenencia/techo (advertencia espejo de B169→C/M57: consumidor nuevo de señal con FPs).
**Diagnóstico / evidencia (H220, medido corpus-wide):** superficie `superficie_ivi_b170.py` v0.3 (H220/, read-only; candados E0 réplica==publicado **5737/5737** — universo = 5894 − 157 stubs `sumario_con_link`, que producción no evalúa — · E0'' barrido propio == función real · E1 sin-zonas 191 == `sumario_con_link` 157 ∪ `sumario_editorial` 34; baseline `superficie_ivi_b170_out.csv`): **2879 matches** del candidate-set de producción = prev_cerrada 2231 · **prev_abierta 647** · **prev_fallos 1** — la sub-clase LITERAL del testigo (línea previa con «(Fallos:»/paréntesis colgante) es **cardinalidad 1 corpus-wide**; la clase ancha es prev_abierta (línea previa sin «.»). 648 sospechosas en 612 casos; **el ivi se mueve en 496 casos si la clase cae, y en los 496 el techo T1/T2 estaba ACTIVO** — COTA SUPERIOR de daño, no daño adjudicado: prev_abierta puede contener headers genuinos tras prosa sin punto (OCR). Consumidor adicional leído en código, no declarado arriba: guard de vp L4504 (`unanime ∧ wc_mayoria≤4 ∧ wc_votos>wc_mayoria`) — un ivi espurio temprano puede flipear `voting_pattern`.
**Validador EJECUTADO (H220):** el propuesto, tal cual. Sucesor: adjudicación por lectura de muestra estratificada de `prev_abierta` (647) — decide si el pool es daño real o se desinfla.
**Estado del fix:** no diseñado. NO se diseña discriminador hasta adjudicar `prev_abierta`.
**Referencias cruzadas:** B166 (b1) (consumidor del techo, testigo 728 en su pool), B159/B167 (familia wrap-FP), H190-b (`_es_continuacion_wrap`, patrón espejo), M57 (advertencia de consumidores). H206. Sin ID histórico.

### B171 — Tipología de votos Tipo A: `RE_TIPO_A_REMISION_DICTAMEN` subcuenta remisiones al dictamen

**Componente:** parser (clasificador de tipo de voto, catálogo Tipo A L1683-1711).
**Origen / fuente del diagnóstico:** H208 (smoke del instrumento de dictamen contra testigos de la muestra sin_ancla).
**Causa raíz:** el catálogo no cubre al menos dos fórmulas frecuentes: «a cuyos términos corresponde remitir» (la rama anafórica solo acepta «al que/cual cabe remitir») y «comparte el dictamen» a secas (la rama comparte exige «los fundamentos»). H220 suma DOS mecanismos con dato: la variante «cuyos términos SE DAN POR REPRODUCIDOS» (sin «remitir»; verbatim de 339_p1683) y el **soft hyphen `\xad`** que parte «dic­tamen» y enmascara incluso fórmulas YA cubiertas — `clasificar_tipo_voto` trabaja sobre `texto_voto[:4000]` SIN des-guionar (L1965).
**Diagnóstico / evidencia (H220, medido corpus-wide NIVEL VOTO):** superficie `superficie_remision_b171.py` v0.1 (H220/, read-only; E0 clasificador réplica==publicado **27.900/27.900** — réplica exacta desde votos.csv: cabeza=`texto_voto[:4000]` ⊆ el `[:5000]` publicado; baseline `superficie_remision_b171_out.csv`): **75 matches, COTA INFERIOR** (el soft-hyphen también ciega al instrumento) = **F1 «a cuyos términos» 43** (publicado: `indeterminado` 32 · D 5 · A 6; **riesgo B067 MEDIDO: 16/43 en contexto precedente/ambos** — cita Fallos ±300; un ensanche de A se los robaría a E, que va DESPUÉS en la cascada L2048) + **F2 «comparte el dictamen» 16** (`indeterminado` 12 · A 4; el FP a mirar acá es la NEGACIÓN — la forma se auto-ancla, el guard de contexto no le aplica) + **F3 anafórica-«corresponde» 16 en 15 votos** (`indeterminado` 8 · D 5 · E 1 · B 1 · A 1 — los 5 D piden lectura). **Testigos originales 4/4 adjudicados con texto: NINGUNO tiene votos separados** (todas sus filas de votos.csv = mayoria / wc 0) — sus fórmulas viven en `considerando_text` (mayoría) → **el bug tiene DOS NIVELES: (i) voto separado (tipología H2, medido acá) y (ii) remisión de la MAYORÍA al dictamen (consumidores M58 / conteo de remisiones tesis-H2 / `lectura_dictamen`), SIN medir corpus-wide.** Corrección de cita: 339_p1683 no dice «a cuyos términos corresponde remitir» sino «comparte los fundamentos y conclusiones del dic­tamen … cuyos términos se dan por reproducidos en razón de brevedad». El 438/1104 del pool sin_ancla (H208) es de OTRA población (nivel caso, `dictamen_head`) — no comparable con el 75.
**Estado de verificación:** `confirmado_cuantificado` (nivel voto); nivel mayoría `confirmado_caso_testigo` (los 4 testigos). H230 (v45.0): a nivel voto hay candidatos a tipo A no contados, 92 filas en 61 votos (publicados como tipo A, 211 filas y 161 votos), 31 de esas filas solo por el guion de corte. A nivel mayoría, la búsqueda por fórmulas da 1.136 fallos y contra el gold n300 (136 casos) tiene precisión 0,81 y exhaustividad 0,54.
**Validador EJECUTADO (H220, nivel voto):** el propuesto, tal cual — y el patrón B067 quedó confirmado con número (16/43 de F1 en contexto precedente). PENDIENTE: superficie hermana nivel mayoría (mismo instrumento sobre `considerando_text`, con des-guionado).
**Estado del fix:** no diseñado. El diseño tiene que contemplar: guard de contexto anti-E (los 16/43) · variante «se dan por reproducidos» · des-guionado de la cabeza · negaciones en F2.
**Referencias cruzadas:** M58 (consumidor de la señal), tipología de votos (insumo H2 de la tesis). H208. Sin ID histórico.

### B173 — 329_p2063 (Rojas c/ Liberty ART) MAL LOCALIZADO: el bloque publicado es ÍNTEGRAMENTE la cola de 329_p2062 (Rusillo); el caso propio no lo posee ningún bloque — PARKING; gap huérfano confirmado (H219)

**Componente:** parser (localización/frontera: `refinar_inicio_por_titulo` + `detectar_fin_real`) — familia B012/B045/B147; candidato a clase B152 (colisión de página: la p. 2063 contiene el FIN de Rusillo y el INICIO de Rojas).
**Origen / fuente del diagnóstico:** H217. El dedup U2 (parser v40.0) bajó `n_jueces` de 4 (duplicados) a 2 → alta en el gate M55 → el operador leyó nj=2 como imposible y sospechó mislocalización; adjudicado contra el corpus real (greps + dump L26280–26360 de `LibroVol329.2.md`).
**Causa raíz (VERIFICADO en texto; mecanismo de tiers RECONSTRUIDO, no leído en código):** el bloque publicado [26309, fin_real 26323] arranca en el banner de la p. 2063 con `status_localizacion = ok_sin_marcador_apertura_ancla_catalogo` y **recorte 0** — `refinar_inicio_por_titulo` falló todos los tiers y el inicio quedó clavado al arranque de página, DENTRO del caso anterior. La carátula real de Rojas vive en L26325–26326 con forma actor-primero y conector wrapeado a línea 2 («MARCOS EFRAIN ROJAS ⏎ V. LIBERTY ASEGURADORA DE RIESGOS DEL TRABAJO»), divergente del índice («Liberty Aseguradora … (Rojas, Marcos Efraín c/)», él mismo wrapeado en L61099 «…(Ro-») — geometría vecina de D1b/CAT_FORMA_SIN_TOKEN (H199/H200); por qué ningún tier pescó el token en 26326 exige releer `refinar` (NO hecho — parking). El fin `sumario_siguiente` 26323 corta ANTES de la carátula real: correcto para el bloque equivocado.
**Diagnóstico / evidencia (adjudicado H217 contra el texto real):** el contenido del bloque = header wrapeado L26311–26312 «DISIDENCIA DE LOS SEÑORES MINISTROS ⏎ DOCTORES DON CARLOS S. FAYT Y DON E. RAÚL ZAFFARONI» + considerando de la disidencia + firma «CARLOS S. FAYT — E. RAÚL ZAFFARONI.» + epílogo de **Rusillo** («Recurso de hecho interpuesto por Flavia Rusillo y Marcos Rusillo…», Cámara Federal de Mar del Plata). **TODO lo publicado de 329_p2063 es de Rusillo:** sin fecha (el bloque no tiene «Buenos Aires, …»), `outcome=sin_dispositivo`, nj=2, `vp=segun_su_voto` (artefacto B087 sobre bloque ajeno), wc 121, `jueces_desconocidos` = el fragmento del header wrapeado, y hasta el `tribunal_origen` «Cámara Federal de Apelaciones de Mar del Plata» es el de Rusillo. **El caso Rojas genuino** (p. 2063–2064: «el recurso de queja no es susceptible de ser deducido por medio postal», **desestima la presentación**, 30-may-2006, **firma de 5** Petracchi–Highton–Maqueda–Zaffaroni–Lorenzetti, unánime, Cámara Federal de la Seguridad Social Sala III) tiene valor real conocido y recuperable completo.
**Estado de verificación:** `confirmado_caso_testigo`; geometría del hueco confirmada (H219, dump L26315-26350 de `LibroVol329.2.md` + casos.csv): **GAP HUÉRFANO completo, no bleed** — el Rojas genuino ocupa [26324-26347] (0-based) y ningún bloque lo posee (329_p2063 cierra en fin_real 26323; Vignolo, sucesor en p. 2064, abre en linea_inicio 26348, intacto); el genuino abre con la V1 canónica ritual («Recurso de hecho deducido por los herederos de Marcos Efraín Rojas…»). El bloque publicado de 2063 además DUPLICA la cola de Rusillo que 2062 ya posee — ambos con fin_real 26323 (solape por fin_extendido).
**Validador propuesto:** (i) ejecutado (H219; resultado en Estado de verificación); (ii) al tocar la clase, superficie corpus-wide de `ancla_catalogo ∧ recorte 0 ∧ date vacía` como screen barato de hermanos (hipótesis de instrumento, sin correr).
**Estado del fix:** no diseñado — **PARKING por protocolo (PROMPT_H217):** frente LOCALIZACIÓN, upstream del parser; se registra el testigo y NO se abre unidad. Candidato natural cuando se abra: la clase D1b/CAT_FORMA de B147 (carátula divergente índice/cuerpo) o el schema sub-página de B152.
**Referencias cruzadas:** B012/B045 (contenido fuera de todo bloque), B152 (colisión de página), B147 D1b/CAT_FORMA_SIN_TOKEN (divergencia índice/cuerpo, H199/H200), B168/U2-H217 (el dedup que lo destapó), M55 (la alta H217 = este caso, adjudicada como bloque ajeno y no como panel corto), H205 (constancia previa «la firma recuperada es la de la disidencia Fayt–Zaffaroni» — ahora se sabe que la disidencia ni siquiera era de este caso). H217. Sin ID histórico.

### B174 — Gate `apertura_rel is None` (L4193) suprime `extraer_caratula_v1` en fallos donde la fórmula ritual SÍ está presente — pool latente 6

**Componente:** parser (camino de `case_name_cuerpo`, gate previo a V1).
**Origen / fuente del diagnóstico:** H219 — los exentos del candado E0 de `poc_z_caption.py` v0.2: producción no llama a V1 cuando `apertura_rel is None` (L4193, 45 fallos); el PoC previsualizó qué devolvería V1 corriendo desde el inicio 0 sobre ellos.
**Causa raíz:** con apertura no localizada el parser saltea V1 por diseño; en 6 de los 45 la fórmula («Vistos los autos» / «Recurso de hecho deducido…») SÍ está en el bloque y V1 dispararía desde 0.
**Diagnóstico / evidencia:** [INFO] del PoC con capturas previsualizadas: 329_p988 (Dirección Provincial de Energía de Ctes.), 329_p1930 (Halper — ES el residual B165), 329_p4862 (Luchetta), 331_p1592, 334_p1193 (Gus Mig), 346_p1241 (C., J.M. c/ Swiss Medical — ES el testigo B106).
**Estado de verificación:** `confirmado_cuantificado` (pool exacto 6/45, capturas a la vista en la corrida H219).
**Validador propuesto:** el propio `poc_z_caption.py` v0.2 (H219/) — emite el [INFO] en cada corrida.
**Estado del fix:** no diseñado — llamar a V1 desde 0 sin ancla de apertura requiere SUPERFICIE PROPIA: el riesgo es capturar una V1 ajena (sumario/dictamen del vecino) en bloques con frontera degradada.
**Referencias cruzadas:** B106 (346_p1241 es su testigo; ésta es la sub-clase «no se ejecutó» que la cota H215 ya separaba), B165 (329_p1930), frente C H218/H219. H219. Sin ID histórico.

### B175 — `_RE_SOBRE`: `\b` roto por token pegado del índice («Federals/» sin espacio) — testigo 343_p1237 (Hug)

**Componente:** deriver que consume `case_name_indice` (el módulo exacto donde vive `_RE_SOBRE` NO se releyó en H219 — verificar al abrir la unidad, Gate 8).
**Origen / fuente del diagnóstico:** H218, adjudicación de los derivers del ciclo B172: «343_p1237 Hug = bug del índice (`Federals/` sin espacio rompe el `\b` de `_RE_SOBRE`), ticket propio».
**Causa raíz:** el índice trae el token pegado al separador («Federals/» sin espacio) y el `\b` de `_RE_SOBRE` no matchea → el objeto del pleito no se separa.
**Diagnóstico / evidencia:** testigo único 343_p1237; adjudicado en H218 como bug preexistente del índice, no costo del fix B172.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** superficie corpus-wide de tokens del índice con `s/`|`c/` pegados (sin espacio previo) antes de tocar la regex.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B172/H218 (destape), frente C (familia de ruido de índice). Sin ID histórico.

### B176 — `RE_CONECTOR_CARATULA_V`: FP de inicial media — « V. » matchea la inicial de un nombre («Joaquín V. González»)

**Componente:** parser (detector de forma de carátula — el conector « V. » case-sensitive de tomos viejos, H200/D1; call-sites exactos NO releídos en H219, Gate 8).
**Origen / fuente del diagnóstico:** H218 (tickets nuevos del cierre; testigo «Joaquín V. González» — detalle fino en el transcript de esa sesión).
**Causa raíz:** el conector « V. » (versus, tomos viejos) es case-sensitive por diseño, pero una INICIAL MEDIA de nombre propio produce la misma superficie « V. » → una línea con un nombre puede pasar por carátula ante los guards de forma.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** superficie corpus-wide de matches de « V. » con contexto (inicial media vs conector real) antes de diseñar guard.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H200/D1 (origen del conector), B147 (familia frontera/carátula), H218. Sin ID histórico.

### B179 — Posición expresada dentro del voto común: la firma limpia oculta votos propios y disidencias

**Componente:** parser (posiciones desde la firma) / CODEBOOK.
**Origen / fuente del diagnóstico:** H221 (adjudicación con texto de las diferencias corpus × sjconsulta 2018-2021).
**Causa raíz:** el corpus deriva la posición de cada juez del calificador de la firma. Hay fallos en que todos firman el voto común sin calificador, pero DENTRO de ese voto uno o más jueces dejan a salvo su posición: se remiten a su voto o a su disidencia en un precedente, o el considerando dice que una parte se decide "por mayoría" con nombres. sjconsulta los codifica como VOTO PROPIO o DISIDENCIA; el corpus, como mayoría o unánime.
**Diagnóstico / evidencia:** 341_p961 (L3832 "La jueza Highton de Nolasco se remite a su voto…"; SJ voto propio) · 341_p1063 (L7839 "Los jueces Lorenzetti, Highton de Nolasco, Rosatti y Rosenkrantz consideran…" y L7872 remisión de Lorenzetti y Highton a sus disidencias en "Serenar"; SJ Maqueda disidencia) · 343_p536 (L20428 y L20443, Lorenzetti y Rosenkrantz se remiten a sus votos; SJ voto propio de ambos) · 343_p1923 (L18189 Highton y Lorenzetti se remiten a sus disidencias en Fallos 331:756; L18193 "Por ello, por mayoría, se resuelve"; SJ disidencia de ambos). Cuatro fallos, seis posiciones, en tres años.
**Por qué importa:** es fragmentación de fundamentos que no aparece en la firma; afecta `voting_pattern`, `posiciones` y M67. Para la tesis es una forma específica de mantener la posición propia sin firmar aparte.
**Medición (H224):** `scripts/validacion/superficie_b179.py` v0.6 sobre `considerando_text` y `por_ello_text` des-guionados (U+00AD, guion de corte con salto y ya aplanado), 5703 fallos: 81 matches en 53 fallos (`output/validacion/superficie_b179.csv`). Fórmulas: F1 "se remite a su (respectiva) voto/disidencia" 22 · F2 "se remiten a sus (respectivos/as) votos/disidencias" 7 · F3 "por mayoría" / "la mayoría del Tribunal" anclada en `por_ello_text` 20 · F5 "los jueces A, B y C consideran/entienden" 4 · F7 "remite(n) a su(s) voto(s)/disidencia(s)" sin "se" 7 · F8 "a juicio de los jueces" 1 · F9 "el juez X, por su parte, estima" 1 · F10 mayoría absoluta / escindir el conjunto decisorio 11 · F6 "deja a salvo su opinión" 1. Adjudicación leída en `output/validacion/adjudicacion_b179_h224.csv` (una fila por juez): **56 posiciones B179 en 38 fallos, las 56 publicadas "mayoria"**; RD remite a su disidencia 27 · RV a su voto 16 · VC voto por cuestiones o mayoría con nombres 8 · RA a voto ajeno 4 · RS reserva 1. Efecto en el resultado: disiente (el por_ello dice "por mayoría") 26 en **16 fallos** · concurre 18 · sin_determinar 12. No B179: PUB (ya en la firma) 5 · FP_organo 4 · FP_doctrina 3 · FP_cita 2 · FUERA 1 · contradicción del tomo 1 (330_p4875, Argibay se remite a su voto pero no firma). Voto por cuestiones declarado (F10, "escindir el conjunto decisorio" para alcanzar la mayoría absoluta del art. 23 decreto-ley 1285/58): 341_p1063, 342_p1170, 343_p1923, con firma limpia en los tres. Efecto en M67 si se recodificara (disiente → disidencia, concurre → según su voto): 27 unánimes → cabeza con mayoría absoluta, 2 → cabeza sin mayoría absoluta (333_p1217, 343_p536). Es PISO: queda fuera al menos "al que se remiten" (343_p1923) y "remite –en lo pertinente– a los fundamentos" (332_p1082, capturado por F2 en el mismo fallo).
**Estado de verificación:** `confirmado_cuantificado` (H224; superficie corpus-wide y adjudicación leída de los 53 fallos; sin SJ para los `sin_determinar`). Constancia H228: 348_p1435 (Paratcha, 28/10/2025), que ya estaba en la superficie, contrastado con sjconsulta. El corpus lo publica unánime; SJ carga voto conjunto de Rosenkrantz y Lorenzetti, votos propios de las conjuezas Catalano y Alcalá y disidencia de Rosatti, y el tomo coincide con SJ (LibroVol348-1 L55948 "El juez Rosatti, por su parte, estima que el recurso extraordinario es inadmisible", L55953 "por mayoría"; firma sin calificadores en L55963-55964).
**Estado del fix:** no diseñado. Decisión previa del operador: si se codifica como voto propio/disidencia (criterio SJ) o como marca aparte (propuesta H222, `posicion_en_texto`). Con lo medido, la marca aparte necesita al menos dos valores de efecto (disiente / concurre) y uno para el voto por cuestiones.
**Referencias cruzadas:** M66, M67, B171 (remisión al dictamen, otra cosa). H221. Sin ID histórico.

**CONSTANCIA H222 (auditoría FABLE-01, superficie en sandbox sobre `considerando_text` + `por_ello_text` de textos.csv, sin adjudicar):**
- **Superficies candidatas.** "X se remite a su voto/disidencia" 21 fallos (captura 341_p961 y 343_p536). "se remiten a sus votos/disidencias" 4. "por mayoría, se resuelve/declara/hace/desestima" 11 (captura 341_p1063 y 343_p1923). "remite a su voto en la causa X (Fallos" 6, solapada con la primera. "los jueces A, B y C consideran/entienden" 5. "deja a salvo su opinión" 1. Unión aproximada, 40 fallos.
- **Falso positivo sellado por lectura.** 342_p287, donde "los jueces Maqueda y Lorenzetti consideran" describe a la mayoría en un fallo que ya tiene dos disidencias en la firma. *Corrección H224:* 342_p287 no contiene esa fórmula; dice "considerando 6° del voto de los jueces Maqueda y Lorenzetti" y el regex del sandbox tomaba "consideran" como prefijo de "considerando". No era un FP del fenómeno sino del instrumento.
- **Propuesta.** Marca aparte, no recodificación de `posiciones`. La remisión a voto o disidencia propia en un precedente es detectable con nombre de juez de la firma + "se remite/remiten" + "su/sus voto(s)/disidencia(s)". "Por mayoría" solo dice que hubo minoría, no quién. Mezclarla en `posiciones` cambiaría la definición validada contra SJ. Columna propuesta `posicion_en_texto` en votos.csv (`remite_voto`, `remite_disidencia`, `mayoria_declarada`, vacío por defecto).
- **Falsos positivos esperados.** Remisión dentro de un voto separado cuyo header no se detectó (familia B168/B170; se mitiga exigiendo que el juez no tenga `texto_voto`). "Por mayoría" referido al tribunal apelado (se mitiga anclando en `por_ello_text`).
- **Siguiente paso.** Adjudicación leyendo los ~40 candidatos.

### B183 — Fragmento de calificador a inicio de línea, que hace rechazar la línea de firma como header de voto

**Componente:** parser (`linea_es_firma_de_juez` L2282, guard `RE_HEADER_VOTO_DISIDENCIA` L2185 aplicado en L2291).
**Origen / fuente del diagnóstico:** H222 (auditoría FABLE-01, al validar el predicado de continuación de B019).
**Causa raíz:** cuando el calificador wrapea, la línea siguiente arranca con su cola ("disidencia) — CARMEN M. ARGIBAY.", "voto) — Carlos Fernando Rosenkrantz."). `RE_HEADER_VOTO_DISIDENCIA` matchea `^\s*(disidencia|voto)\b` sobre la línea cruda y `linea_es_firma_de_juez` devuelve False. Verificado, `linea_es_firma_de_juez("disidencia) — CARMEN M. ARGIBAY.")` → False.
**Diagnóstico / evidencia:** 492 líneas del corpus arrancan con un fragmento de calificador. En la superficie de auditoría, 0 casos con esa línea inmediatamente después de `linea_fin_real`, así que hoy no corta bloques. Esas líneas son invisibles para el zonificador (`firma_linea`), `extender_firma`, la etapa B de `retroceder_frontera` y A001.
**Estado de verificación:** `confirmado_caso_testigo` (predicado reproducido); daño medido H227 (auditoría FABLE-03, `u4_b183_cola_calificador.csv`): 513 líneas con patrón propio (no comparable 1:1 con las 492), 496 en zona `firma`; 2 con un juez de la línea ausente de `posiciones`, los dos por otra causa (329_p3148 B169, 329_p4804 B186). Daño hoy en columnas publicadas, 0.
**Validador propuesto:** zona asignada a esas 492 líneas en `csjn_casos_zonas.csv` y su efecto en `firma_raw`. Plan.
**Estado del fix:** no diseñado. Candidato, evaluar `RE_HEADER_VOTO_DISIDENCIA` sobre `_firma_nucleo(s)` (que ya recorta el prefijo hasta el ")" huérfano, L2237-2245) en lugar de sobre `s`. Radio sin medir. Es daño latente para cualquier consumidor nuevo de bordes de zona firma (M57, consumidor iii), la misma advertencia de B169.
**Referencias cruzadas:** B148, B169, M57, B019. H222. Sin ID histórico.

### M68 — Validador permanente header de voto/disidencia × `posiciones`

**Componente:** validación (script propuesto en `scripts/validacion/`).
**Origen:** H222 (auditoría FABLE-01, validador que B180 proponía y no se había corrido).
**Idea:** invariante "si hay header de disidencia detectado, hay al menos una posición con 'disidencia'; si hay header de voto, hay al menos una posición de voto o `voting_pattern segun_su_voto`". Hoy no lo controla ningún gate.
**Evidencia (sandbox, canónicos de `aa4c742`):** 26 fallos violan la invariante, 12 con header de disidencia y 14 con header de voto. Lectura de 13, con causas mezcladas.
- B180 (b) genuino, 344_p1444, 348_p1505, 329_p6087 (Fayt) y 347_p2160 (Rosatti).
- B181, 329_p928, 334_p35, 331_p866 y 343_p1800.
- Firma truncada por el colector con el calificador abierto (familia B160/B168), 329_p1930 ("…— CARMEN"), 329_p4524 ("…(segú"), 330_p2655 ("…(según su").
- FP de otras familias, 329_p3148 (B169), 348_p728 (B170), 344_p441 (B166).
Sin leer, 329_p500, 329_p2063 (B173), 329_p3568, 330_p224, 330_p452, 330_p472, 330_p1309, 330_p4263, 339_p323 (conjueces, `firma_raw` arranca en "parcial)"), 347_p520 (firma espuria), 348_p708 (conjueces).
**Uso:** candado de regresión de toda la familia de la firma, corrido en cada ciclo. Después de B181 y de B180 (b), el pool debería quedar en los FP de header conocidos.
**Estado:** CON SCRIPT desde H226 (`validar_m68.py` v0.1) y modo por juez desde H229 (v0.2). H230 corrió los dos candados sobre la v45.0, pool 11 y 36 filas en 25 fallos, 0 altas, PASS.

**SCRIPT Y ADJUDICACIÓN H226:** `scripts/validacion/validar_m68.py` v0.1 (read-only sobre `csjn_casos.csv`; ramas D y V de la invariante; `--baseline F` = PASS si no hay altas respecto de F; baseline versionado `output/validacion/m68_pool_baseline.csv`). Pool reproducido en disco sobre v43.1: **20** (no 26; los 5 B181 nombrados arriba ya no violan tras H223; el 26.º fallo nunca fue nombrado en esta entrada y no es identificable). Los 20 adjudicados LEYENDO el tomo (`adjudicacion_u1.csv`, H226/): B180 (b) genuino 4 (344_p1444, 348_p1505, 347_p2160 y 344_p441, **no FP**: el rótulo "FP B166" de arriba no sobrevive a la lectura); "(SU VOTO)" 2 (330_p452, 330_p472, B185); contradicción interna del tomo 2 (329_p4524 y 330_p2655: la firma dice "según su voto" y el header dice disidencia; ya NO están truncadas, B019 completó la firma; posición con calificador, intocable); documento ajeno dentro del bloque 6 (329_p6087 y 330_p1309 acordada anexada, 329_p1930 fallo anidado, 330_p224 y 329_p3568 fallo anterior transcripto con PANEL PUBLICADO INCORRECTO, 330_p4263 acordada anexada, B186); conjueces con apellido primero 2 (348_p708, 348_p728, B187); firma espuria 1 (347_p520, B189); conjueces fuera de la tabla 1 (339_p323); FP conocidos 2 (329_p3148 B169, 329_p2063 B173). Post-U3 (v43.3): **13** = los 20 menos los 7 que B180 (b) sube (los 4 genuinos y los 3 por rebote); 0 altas. Los 13 restantes son todos de clases con ticket propio; el candado queda como gate de la familia (correr con `--baseline` en cada ciclo).
**CONSTANCIA H227 (auditoría FABLE-03):** candado reproducido, 13 = 13, PASS, también sobre v44.0 (5732 fallos). Los 13 leídos; ninguna clase nueva. Corrección: 329_p3148 no es "FP conocido (B169)" sino panel publicado INCORRECTO (Belluscio, Petracchi, López, tomados de prosa que cita un precedente, LibroVol329.3 L7366; el panel real está en L7384-7387 con Highton, Fayt, Maqueda y Argibay en disidencia y Zaffaroni y Lorenzetti según su voto). 339_p323 no tiene número para el panel (conjueces fuera de la tabla, `firma_raw` arranca en "parcial)"). La invariante por caso es débil: por marcador (tipo de header × posición del juez en `posiciones`, sonda sobre el parser real) quedan 37 marcadores fuera de la diagonal en 32 casos (`u2_header_x_posicion_fuera_diagonal.csv`): 13 con "Disidencia parcial" solo en el header y publicados "en disidencia", 3 al revés, 11 jueces del header ausentes del panel, 10 B186 y contradicciones del tomo. Mejora propuesta: invariante por marcador, que necesita el tipo de header por juez (sonda versionada o columna nueva). `validar_m68.py` escribe `output/validacion/m68_violaciones.csv`, sin versionar ni ignorar: cada corrida ensucia el árbol.
**CANDADO POR JUEZ (H229, `validar_m68.py` v0.2, modo `--por-juez`):** con parser v45.0 cada co-firmante tiene su `texto_voto`, y la invariante se lee fila por fila en `csjn_casos_votos.csv`: el rótulo con que empieza el texto (`RE_VOTO_HDR`, `RE_DISID_HDR`, importadas del parser) contra `posicion`. Línea de base versionada `output/validacion/m68_por_juez_baseline.csv`, clave (caso, juez): **36 filas en 25 fallos** sobre 3808 filas con texto. Parcial contra no parcial 24 en 16 fallos (19 con header "disidencia parcial" y firma "en disidencia", 5 al revés; decisión del operador pendiente, B198); posición "mayoria" con voto propio 7 (329_p1066, 329_p1930, 329_p2063 ×2, 329_p4804, 329_p6087, 330_p1309, todos del pool por fallo o B186); cruzadas 5 (329_p3568 Petracchi, 329_p4524 Argibay, 329_p94 Lorenzetti, 330_p2655 Lorenzetti y Zaffaroni). No ve a los jueces sin fila en votos (fuera del panel publicado): los dos modos se corren juntos. Medición previa sobre v44.1 con la grabadora (V1 de la auditoría FABLE-03, una marca por header y juez nombrado, `u1_v1_m68_por_juez.py`, H229/): 50 marcas fuera de la diagonal en 31 fallos (34 contando solo el juez del marcador; parcial 24, fuera del panel 12, mayoria 9, cruzada 5). La cifra de H227 (37 en 32 sobre v43.3) no tiene definición escrita y no es comparable en sentido estricto.
**Referencias cruzadas:** B180, B181, B160, B168, B169, B170, B166, B173, B193, B198. H222, H229. Sin ID histórico.

### B186 — Documento ajeno dentro del bloque del caso (acordada anexada, fallo anidado o transcripto) con dispositivo y firma propios

**Componente:** parser (fronteras de caso / `detectar_fin_real`; consumidores: `panel_cprima`, `detectar_votos_disidencias`, `resolver_dispositivo`).
**Origen / fuente del diagnóstico:** H226 (6 casos del pool de M68 leídos en el tomo).
**Causa raíz:** el bloque del caso contiene otro documento completo con su "Por ello", su firma de panel y sus headers de voto. Tres formas: (i) ACORDADA anexada al final del bloque ("Acordaron:", "doy fe", Administrador General o Secretario como firmante extra): 329_p6087 (Acordada OVD, L45440-45478 de LibroVol329.4, disidencia de Fayt), 330_p1309 (reglamento del REX, L50100-50131 de LibroVol330.1, voto de Fayt; bloque `fallo_cruza_archivos` de 10.000 líneas), 330_p4263 (L55315-55320 de LibroVol330.3, voto de Argibay); (ii) FALLO ANIDADO como nota "(*) Dicha sentencia dice así": 329_p1930 (Halper dentro de Puente, L21262-21296 de LibroVol329.2; la apertura del bloque es la del fallo anidado y la disidencia de Argibay es del fallo contenedor); (iii) FALLO ANTERIOR TRANSCRIPTO en el cuerpo o en el dictamen, cuyo dispositivo y firma son tomados como los del caso: 330_p224 (fallo del 10/4/2003 con firma de Moliné O'Connor y otros, L8217-8222 de LibroVol330.1; la firma real del caso de 2007 está en L8229-8231), 329_p3568 (firma de 2003 L23784-23786 de LibroVol329.3; la real en L23919-23921 con Petracchi y Argibay según su voto).
**Efecto:** en (iii) el PANEL PUBLICADO ES INCORRECTO (jueces de otra época, `posiciones` y `voting_pattern` de otro fallo). En (i) y (ii) el panel es el correcto pero los headers del documento ajeno inflan `n_disidencias`/`n_votos_svoto`, `wc_votos` y `votos.texto_voto` (6351 palabras de Fayt en 329_p6087 son la acordada), y violan M68. Para B180 (b) los frena la guarda 4 (`_otro_panel_entre`), diseñada por esta clase.
**Estado de verificación:** `confirmado_caso_testigo` (6 casos leídos); cardinalidad medida H227 (auditoría FABLE-03, sonda sobre el parser real). El validador propuesto abajo (más de un run de zona firma que parsea panel después de `por_ello_idx`) da 787 fallos y no sirve: toda firma de voto con dos jueces o con calificador cuenta como panel. Refinado (panel posterior de composición ajena al publicado, o repetido casi completo): 31 fallos, 18 ajenos y 13 repetidos, 17 en el tomo 329 (`u4_b186_refinado_panel_ajeno_o_repetido.csv`), 3 leídos. Además, en 9 fallos el panel publicado no es el primero después del dispositivo (329_p3148 y 339_p270 leídos, incorrectos). Daño colateral leído: 329_p1928 (Puente) se publica `sin_firma` porque su cierre, con Zaffaroni y Argibay en disidencia, cae en el bloque del fallo anidado 329_p1930 (LibroVol329.2 L21289-21293). Desde v44.0 (B191) el bloque de 345_p386 contiene además un fallo ajeno no indexado (B192). H230: verificado en el CSV que el panel publicado no es el del fallo en 330_p224, 329_p3568, 329_p3148 y 339_p270.
**Validador propuesto:** superficie corpus-wide de bloques con MÁS DE UN run de zona `firma` que parsea panel (`_parsea_panel`) después de `por_ello_idx`, más marcas "Acordaron:"/"doy fe"/"(*) Dicha sentencia dice así" dentro del rango; adjudicar por lectura. Plan.
**Estado del fix:** no diseñado. Familia B077 (acordadas absorbidas) / B012 / B045 / B152 / B173 (fronteras).
**Referencias cruzadas:** B077, B173, B169, B179 (329_p1930 tiene remisiones en el fallo anidado), M57, M68. H226. Sin ID histórico.

### B188 — `detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla

**Componente:** parser (`detectar_juez_en_voto_header`, `JUECES_CONOCIDOS`).
**Origen / fuente del diagnóstico:** H226 (superficie de B184, `superficie_u2_b184.py`).
**Causa raíz:** los patrones de `jueces_csjn.csv` exigen la forma canónica completa; el header usa variantes. Superficie corpus-wide con el parser real: 17 headers sin juez en 15 casos, 2 son B184 (cerrado); quedan **15 en 13 casos**: (a) titulares con variante de nombre, 5: 340_p72 "Carlos Rosenkrantz", 334_p690 "Raúl E. Zaffaroni", 343_p1772 "Elena Highton de Nolasco", 330_p4920 "Carmen. M. Argibay" (punto de OCR), 330_p4263 "Carmen Argibay"; (b) conjueces fuera de la tabla, 8: 329_p3235 Tazza, 342_p459 Medina, 347_p1084 Bertuzzi, 347_p1673 Hornos y Rabbi-Baldi sin "Luis", 347_p1701 Sánchez Torres, 348_p728 Borinsky, 339_p323 Vélez Funes; (c) 330_p563 "Ampliación de fundamentos de la señora ministro doctora doña Elena Highton de Nolasco"; (d) el FP B170 de 348_p728.
**Efecto:** el marcador no se registra, `votos.texto_voto` del juez queda vacío, y desde v43.3 el juez queda INVISIBLE para B180 (b) (la vía del header exige juez detectado). Además, en headers CONJUNTOS el marcador lleva un solo juez, el primero en el orden de la tabla, no el primero del texto.
**Estado de verificación:** `confirmado_cuantificado` (15/13, parser real; reproducido H227 con la sonda, 15 en 13). Constancia H228, sin re-medir la superficie: con las filas nuevas ganan `texto_voto` Hornos R.E. (347_p1673), Borinsky y Alcalá (348_p728) y García Mansilla (348_p113, 348_p189); siguen entrando al panel sin texto Sánchez en 347_p1701 (el header dice "Abel Sánchez Torres"), Vélez Funes en 339_p323 ("Ignacio M."), y Bertuzzi (347_p1084) y Medina (342_p459), cuyos patrones van anclados a la raya y no pueden leer un header. La parte de headers CONJUNTOS (el marcador lleva un solo juez) tiene número propio desde H227, B193, por cardinalidad (956 co-firmantes). **Constancia H229 (superficie re-medida sobre v44.1, `u1_superficie.py`, H229/; B193 cerrado en v45.0):** 14 headers sin ningún juez de la tabla, de los cuales 12 son esta entrada (329_p3235 Tazza, 330_p563, 330_p4263, 330_p4920, 334_p690, 339_p323, 340_p72, 342_p459, 343_p1772, 347_p1084, 347_p1673, 347_p1701), 1 es el FP B170 (348_p728 L28308) y 1 es 330_p1950 (el nombre está en el renglón siguiente, con marcador). Además, 9 headers CONJUNTOS con un co-firmante que la tabla no lee, leídos en el tomo, todos con el calificador correcto en la firma del caso y sin `texto_voto` para ese juez: 329_p4506 (conjuez "EMILIO LISANDRO FERNÁNDEZ", L59731), 330_p829 ("ELENA HIGHTON DE NOLASCO", L31577), 331_p72 y 334_p376 ("Ricardo L. Lorenzetti", L2526 y L15041), 341_p1346 y 343_p432 ("Carlos F. Rosenkrantz", L18795 y L16680), 343_p827 ("Elena Higthon de Nolasco", L6053), 343_p1389 ("Elena Highton de Nolasco", L27810) y 348_p1383 ("Santiago Corcuera", L54563). El fix es de la tabla (variantes de nombre), con radio propio sobre las firmas; decisión del operador H229: fuera del ciclo de B193.
**Validador propuesto:** `superficie_u2_b184.py` (H226/) tal cual, clase `sin_juez`. Plan: cerrar junto con B182/B187 en una revisión de patrones de `jueces_csjn.csv` con superficie de radio (todo consumidor de `JUECES_CONOCIDOS`).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B184, B182, B187, B180 (b), M46. H226. Sin ID histórico.

### B189 — Firma espuria tomada del resolutivo (nombre del juez en el punto 1 de una excusación)

**Componente:** parser (`collect_firma_lines` / `linea_es_firma_de_juez` desde `por_ello_idx + 1`).
**Origen / fuente del diagnóstico:** H226 (pool de M68).
**Causa raíz:** 347_p520, L20537-20545 de LibroVol347-1: "Por ello, SE RESUELVE: 1) Aceptar la excusación formulada por el señor Presidente de la Corte Suprema de Justicia de la Nación, Doctor Don Horacio Rosatti. 2) No hacer lugar…". La línea "Corte Suprema de Justicia de la Nación, Doctor Don Horacio Rosatti." pasa como firma y el colector frena ahí; `firma_raw` publicada = esa línea (panel de 1, unánime). La firma real, L20544-20545 "Carlos Fernando Rosenkrantz — Juan Carlos Maqueda — Ricardo Luis Lorenzetti (según su voto)", no se publica; Lorenzetti no está en `posiciones` y su voto queda sin dueño (M68).
**Estado de verificación:** `confirmado_caso_testigo`; cardinalidad sin medir (clase: dispositivos que nombran a un juez, excusaciones y recusaciones).
**Validador propuesto:** firmas publicadas de un solo juez titular con `n_jueces` 1 y sin conjueces, cruzadas con la línea siguiente del tomo. Plan.
**Estado del fix:** no diseñado. Familia B148/B169 (prosa que pasa el predicado de firma).
**Referencias cruzadas:** B148, B169, B160, M68. H226. Sin ID histórico.

### B190 — La zona `sumario` de `zonas.csv` no marca los sumarios impresos antes de la sentencia

**Componente:** parser (zonificador).
**Origen / fuente del diagnóstico:** H224 (U4, al buscar la atribución de los sumarios del tomo).
**Causa raíz:** sin diagnosticar. Los offsets de `zonas.csv` son relativos al bloque (absoluta = `linea_inicio` + rel + 1, verificado en 343_p1762 contra la firma de U1).
**Diagnóstico / evidencia:** 344_p174: los sumarios impresos (L6936-7110, con "(Disidencia de la jueza Highton de Nolasco)" en L7103 y L7110) caen en `residuo_caso_anterior` y en un tramo sin zona; la zona `sumario` está en L7739-7821, dentro del cuerpo del fallo. En la muestra U4, la zona `sumario` incluye portadas de volumen, acordadas y dictámenes. Cardinalidad sin medir.
**Por qué importa:** cualquier consumidor que lea sumarios desde zonas (M57, sjconsulta × tomo, tesis) toma otra cosa. U4 los leyó del tomo con `scripts/diagnostico/H224/sumarios_impresos.py`.
**Estado de verificación:** `confirmado_caso_testigo`.
**Validador propuesto:** proporción de líneas de VOZ en mayúsculas entre `linea_inicio` y "FALLO DE LA CORTE SUPREMA" que caen en zona `sumario`. Plan.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M57, M67, B077. H224. Sin ID histórico.

### B192 — Fallos impresos que el catálogo no indexa, absorbidos por el bloque de otra entrada

**Componente:** catálogo (`construir_catalogo` / índice de partes del tomo) y, aguas abajo, parser.
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, grupo C de B191).
**Causa raíz:** sin diagnosticar. El índice de nombres del tomo no lista estos fallos, el catálogo no les da fila y su texto queda dentro del bloque de la entrada anterior, que abarca varias páginas (346_p542 va de la página 542 a la 580).
**Diagnóstico / evidencia:** 6 fallos leídos. 346_p542 (fila "Patronato de la Infancia") contiene Evolución Liberal y Otro c/ San Juan, Provincia de s/ amparo, 1/6/2023 (LibroVol346-1 L21268). 347_p1763 (fila "N.N. s/ incidente de incompetencia") contiene Cruz Chávez, Jaime Leoncio s/ abuso sexual, 21/11/2024 (LibroVol347-2 L22921). 345_p204 (fila "García, María Fabiola") contiene tres fallos del 19/4/2022 sobre "Planteo de inhibitoria respecto de la causa 14149/2020 del Juzgado Federal nro. 2 de Lomas de Zamora", firmados por conjueces (LibroVol345-1 L7799, L7983, L8175; la firma que detecta el parser en L7839 es prosa, la real en L8262 es "Bonzón Juan Carlos — Gónzalez Ramón Luis — Leal Mario Rodolfo", B187). Desde v44.0, el bloque del fallo recuperado 345_p386 (Ledesma) contiene un cuarto fallo del mismo planteo, queja del 16/6/2022 firmada por conjueces (L15010-15180): el panel publicado de 345_p386 es el correcto, pero su considerando y sus conteos de palabras probablemente incluyen el fallo ajeno.
**Por qué importa:** son fallos de 2022-2024 sin fila (sin panel, posiciones ni votos), y el texto de uno contamina a 345_p386.
**Estado de verificación:** `confirmado_caso_testigo` (6 leídos). H230 (medido sobre el disco del operador): SJ les da página propia a cinco de estos fallos, 345:208, 345:214, 345:395, 346:543 y 347:1764.
**Validador propuesto:** aperturas con firma o con "Vistos los autos" cuya carátula no coincide con ninguna del índice de la entrada (es la condición 3 de `_fallo_propio_en_bloque` negada), sobre todas las entradas, fallo incluido. Plan.
**Estado del fix:** no diseñado. Requiere fila propia en el catálogo (identificador de página, B152) y lectura de conjueces apellido-nombre (B187).
**Referencias cruzadas:** B191, B152, B012, B186, B187. H227.

### B196 — Voto o disidencia que queda fuera del bloque, detrás de la firma del fallo

**Componente:** parser (`detectar_fin_real`).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N2; generaliza el residual de B019).
**Causa raíz:** sin diagnosticar en detalle; en 5 de los 7 el voto arranca en la página siguiente, detrás del header de página, y la cascada corta en la firma.
**Diagnóstico / evidencia:** headers `_hdr_tipo_wrap` entre `linea_fin_real` y el inicio de la entrada siguiente (`u2_b019_d_voto_fuera_de_bloque.csv`): 8 headers en 7 fallos, todos leídos. 338_p1060 (LibroVol338.2 L15307), 329_p5210 (LibroVol329.4 L12746 y L12831), 342_p1426 (LibroVol342-2 L5029), 343_p1646 (LibroVol343-3 L7917), 344_p1030 (LibroVol344-1 L40073), 345_p1205 (LibroVol345-2 L12723), 347_p1891 (LibroVol347-2 L29282). Las posiciones están bien por el calificador de la firma; se pierden `texto_voto`, `n_disidencias`/`n_votos_svoto` y `wc_votos`.
**Estado de verificación:** `confirmado_cuantificado` (7).
**Estado del fix:** no diseñado. Candidato: extender `linea_fin_real` cuando lo que sigue a la firma, saltando header de página, es un header de voto de un juez del panel con calificador. Menos de 10 y no mueve posiciones: solo junto con otro ciclo de frontera.
**Referencias cruzadas:** B019, B060. H227.

### B197 — Renglón de continuación de firma etiquetado como zona `sumario` de una línea

**Componente:** parser (zonificador), efecto lateral de B019 (v42.2).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N1, diff de zonas v42.1 → v42.2).
**Diagnóstico / evidencia:** de los 40 casos de B019, 14 agregaron un segmento de zona `sumario` de una línea y una palabra, que es el renglón recuperado ("LORENZETTI." en 329_p158, LibroVol329.1 L5993; "ARGIBAY." en 330_p963, LibroVol330.1 L37080). La BITACORA H223 declaró las altas de zonas sin decir que eran `sumario`.
**Estado de verificación:** `confirmado_cuantificado` (14).
**Estado del fix:** no diseñado. Bajo; solo importa a consumidores de bordes de zona (M57).
**Referencias cruzadas:** B019, B190, M57. H227.

### M69 — El κ de posiciones contra SJ no mide si el panel está completo

**Componente:** validación (`scripts/validacion/kappa_sjconsulta.py`, `kappa_sjconsulta_posiciones.py`) / documentación.
**Origen:** H227 (auditoría FABLE-03, hallazgo N8).
**Idea:** el κ 0,988 compara posiciones sobre la intersección de jueces (`set(sj) & set(co)`); un juez que falta del panel del corpus no es desacuerdo. El script cuenta aparte 212 fallos con conjuntos distintos (H230: 195 de esas 212 entradas eran del corpus sin posiciones, 194 sumarios y un fallo sin firma; las diferencias reales de panel eran 16 en la v43.3 y son 10 en la v45.0) y 63 excluidos por conjueces, y esas cifras no estaban publicadas. Las clases B191, B192, B194 y B187 caen ahí. Propuesta: reportar junto al κ el acuerdo de conjuntos (2268 de 2480 iguales) y adjudicar una muestra de los 212.
**Estado:** constancia agregada al CODEBOOK 3.1 §9.1 y a los dos README (H227); adjudicación sin hacer. Constancia H228 (censo `h228_conjueces_sj.py`, H228/, sobre el cache local de 250 meses; 5660 fallos cruzan por tomo y página): firmantes que SJ nombra y el corpus no tenía, 21 conjueces en 18 fallos y 23 titulares en 16 fallos. De la familia de la firma, 17 y 7 fallos, todos adjudicados y cerrados en H228. Leídos en el tomo y FUERA de la familia: 339_p1254, 342_p122, 343_p283, 345_p1233, 345_p338 y 346_p931 (la firma impresa no trae al juez que SJ nombra; el parser lee bien, falta el original para saber quién tiene razón), 344_p3249 (SJ nombra a un conjuez Morán que la firma impresa no trae), 345_p599 (bloque de 19 líneas cuya "firma" es el pie de la disidencia de 345_p583, frontera), 347_p520 (B189) y 329_p4176 (sin firma). El censo sirve como candado de panel después de cada ciclo: los faltantes tienen que bajar y la lista inversa (`h228_sj_sobrantes.csv`, jueces que el corpus tiene y SJ no nombra) no tiene que crecer. Límite: SJ nombra a los conjueces desde 2021; antes usa el bloque genérico "CONJUECES" o no cargó el análisis. Residuo esperado de H228 en el censo: "Jorge Morán" de 339_p323 no entra a la tabla (identidad con Jorge Eduardo Morán sin confirmar, SJ genérico), ese fallo queda en 5 de 6. H230 (v45.0): contando como desacuerdo al juez que falta en una fuente, el κ es 0,984.
**Referencias cruzadas:** M66, B191, B192, B194, B179, B189. H227, H228.

### M70 — El manifest sella los `.md` del corpus, `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv` con fin de línea de Windows y el repo los guarda con fin de línea Unix

**Componente:** procedencia (`generar_manifiesto.py`, `gate_manifiesto.py`).
**Origen / fuente del diagnóstico:** H228, al verificar en el clon el re-sello que hizo el operador.
**Causa raíz:** el operador sella en Windows, donde los `.md` del corpus están en disco con CRLF, y `.gitattributes` (`*.md text eol=lf`) hace que el repo y cualquier clon en Linux o Mac los tengan con LF. El manifest guarda el sha256 de los bytes del disco del operador.
**Diagnóstico / evidencia:** en el clon (commit `ad722da`), `gate_manifiesto.py --verify` da [FAIL] con "sha256 no coincide" en los `.md` del corpus, y [CLEAN] en el disco del operador sobre el mismo commit. Testigo `LibroVol329.1.md`: manifest `63afbbf246b9`, archivo del clon `403d34538103`, y el mismo archivo con `\n` reemplazado por `\r\n` da `63afbbf246b9`. La diferencia es solo de fin de línea. No afecta los datos: el parser abre el corpus en modo texto y los 5 CSV salen iguales por sha en el clon y en el disco del operador (E0 de H228). Preexistente, igual en `fbba5b7`. H230: son los 46 `.md` más `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv`; en un clon limpio `generar_manifiesto.py --verify` sale con error y 50 diferencias (esos 49 archivos más el digest del corpus), y cada uno coincide con el manifest solo con fin de línea de Windows. `mapa_paginas.csv`, los 10 outputs del parser y los vocabularios coinciden con LF.
**Estado de verificación:** `confirmado_cuantificado` desde H230 (50 diferencias en un clon limpio de Linux, probadas archivo por archivo con fin de línea de Windows; en el disco del operador `--verify` da [CLEAN] 65).
**Por qué importa:** quien replique desde el repo o desde Dataverse fuera de Windows va a ver el `--verify` en [FAIL] sobre el corpus aunque sus archivos sean los correctos. Hay que decidir también con qué fin de línea se publican los `.md` en Dataverse. H230: en un clon, `correr_pipeline.py` ve fallar el `--verify`, vuelve a sellar y termina en [CLEAN] 65 con salida 0, así que el sello publicado se pisa. El campo de commit del manifest apunta siempre al commit anterior y `dirty` es verdadero en los últimos ocho manifests.
**Validador propuesto:** correr `--verify` en un clon limpio de Linux como parte del cierre.
**Estado del fix:** no diseñado. Candidatos: sellar el corpus sobre el contenido normalizado a LF, o sellar desde un clon. Decisión del operador.
**Referencias cruzadas:** R3 y E2 de la auditoría REE H170 (CRLF en writers upstream), M42. H228.

### B198 — El tomo se contradice entre el header del voto y la firma del fallo: sin fuente de desempate

**Componente:** parser (`posiciones`) / dato; decisiones del operador.
**Origen / fuente del diagnóstico:** H229 (adjudicación de B193 y candado M68 por juez). Reúne casos que estaban dispersos en B180 (b) y M68.
**Causa raíz:** erratas del tomo. La regla vigente es que el header no pisa un calificador impreso en la firma, y solo sube a quien firma sin calificador (B180 (b)).
**Diagnóstico / evidencia:** tres clases, todas con línea en `output/validacion/m68_por_juez_baseline.csv` salvo la primera.
- **Calificador impreso en el juez equivocado, 330_p4399 (nuevo en H229):** la disidencia (LibroVol330.4 L3645-3648, pie L3674-3675) la encabezan y firman Lorenzetti, Highton de Nolasco y Argibay; la firma del fallo (L3641-3644) imprime "(en disidencia)" en Lorenzetti, Petracchi y Argibay, y no hay disidencia de Petracchi en el bloque. Desde v45.0 se publica Highton "en disidencia" (por el header) y Petracchi "en disidencia" (por la firma): 4 en disidencia y 3 en mayoría. Lo probable es que el calificador de Petracchi sea el de Highton. No está en sjconsulta.
- **Header que nombra a un juez que no firma al pie, 330_p4936:** header "Voto de … Lorenzetti y de … Argibay" (LibroVol330.4 L23878-23879), pie solo Argibay (L23917), firma del fallo con Lorenzetti sin calificador. Se publica Lorenzetti "según su voto" desde v43.3.
- **Voto contra disidencia, 5 filas:** 330_p2655 Lorenzetti y Zaffaroni (header "Disidencia", LibroVol330.2 L50954-50956, firma "(según su voto)"), 329_p94 Lorenzetti, 329_p4524 Argibay, 329_p3568 Petracchi. Manda la firma.
- **Parcial contra no parcial, 24 filas en 16 fallos:** 19 con header "Disidencia parcial" y firma "(en disidencia)" (329_p2837, 329_p4054, 329_p4804, 329_p5139, 329_p5157, 330_p294, 330_p1356, 331_p1387, 332_p1376, 333_p1404, 333_p2435, 334_p573, 340_p1433) y 5 al revés (330_p704, 333_p31, 337_p1174). Manda la firma. La cifra anterior, 13 posiciones, contaba solo al juez del marcador.
**Por qué importa:** "en disidencia parcial" es una categoría con peso propio para la tesis (M67), y un panel con más disidentes que mayoría (330_p4399) es visible para cualquier usuario del dataset.
**Estado de verificación:** `confirmado_cuantificado` (candado por juez); leídos en el tomo 330_p4399, 330_p4936 y 330_p2655; los 16 de "parcial" sin leer.
**Validador propuesto:** `validar_m68.py --por-juez`. Plan: leer los 16 de "parcial" y contrastar los otros con el original de la sentencia o con sjconsulta.
**Estado del fix:** no diseñado. Decisiones del operador: si el header "parcial" pisa a la firma; si el parser admite una tabla de correcciones manuales para las erratas del tomo, que hoy no existe.
**Referencias cruzadas:** B180 (b), B193, M68, M67. H226, H227, H229.

### M71 — Control de palabras: la suma de `wc_voto` de los votos distintos de un fallo tiene que dar `wc_votos`

**Componente:** validación (script propuesto en `scripts/validacion/`).
**Origen:** H229 (pregunta del operador al elegir el schema de B193).
**Idea:** `word_count` = `wc_mayoria` + `wc_votos` se cumple en los 5732 fallos. Con `voto_firmantes`, la suma de `wc_voto` tomando una fila por (fallo, `voto_firmantes`) tiene que dar `wc_votos`: si un cambio duplica un voto o deja uno sin atribuir, la igualdad se rompe.
**Evidencia (`u2_verificar.py`, H229/, sobre v45.0):** se cumple en 2176 de los 2190 fallos con votos separados y en ninguno la suma da de más. Los 14 que no cierran tienen un voto sin atribuir: 329_p1066, 329_p3027, 329_p3148, 329_p3568, 329_p4140, 330_p224, 330_p4263, 330_p4920, 330_p563, 334_p690, 340_p72, 347_p1701, 347_p520, 348_p728 (jueces fuera del panel publicado, headers sin juez de B188, bloques con otro pronunciamiento). Sobre v44.1, sumando todas las filas, no cerraban 16.
**Uso:** candado de ciclo junto a M68 y M55, con los 14 como línea de base.
**Estado:** registrada, medida, sin script en `scripts/validacion/`. H230 (v45.0): confirmado, cierra en 2176 de 2190 fallos con votos separados y los que no cierran son los mismos 14.
**Referencias cruzadas:** B193, B188, B186, M68. H229.

### M78 — Discrepancias conocidas entre la documentación y los datos (candado `check_documentacion.py`)

**Componente:** documentación (`README.md`, `CODEBOOK.md`, `MAPA.md`, `_meta/dataverse/README.md`), tablas de `_meta/documentacion/` y candado `scripts/tests/check_documentacion.py`.
**Origen:** H231. El candado compara los cuatro documentos con los CSV canónicos. Lo que encontró distinto y no se corrigió en ese ciclo quedó marcado en la columna `conocidas` de `_meta/documentacion/cifras_documentadas.csv`. El candado lo avisa en cada corrida y no frena.
**Criterio de universo (`_meta/documentacion/variables.csv`, 114 columnas):** cada variable tiene un universo y un porcentaje se calcula sobre el universo de su variable, salvo que el texto nombre otra base. Regla aplicada: identificación y metadatos del pipeline, sobre las 5.894 entradas (`casos`); variables analíticas, sobre los 5.732 fallos (`fallos`), como indica el CODEBOOK §11.13; `queja_resultado`, sobre las quejas; columnas de `csjn_casos_votos.csv`, sobre las filas de votos, y las del voto separado, sobre las filas con texto. La tabla la armó el asistente con esa regla y queda a revisión del operador.
**Discrepancias conocidas (medidas sobre v45.0):**
- (a) README: 18 cifras en 12 filas de la tabla (R19, R20, R21, R24, R27, R30, R32, R34, R37, R38, R40, R42) están medidas sobre las entradas sin que el texto nombre la base. Porcentajes (entre paréntesis, el valor sobre fallos): `is_merit_decision = 1` 50,6 % (52,0), `= 0` 49,4 % (48,0), `is_originaria = 1` 10,1 % (10,4), `admite` 49,2 % (50,6), `sin_marcador` 22,0 % (19,8), `inadmite` 19,1 % (19,7; aparece dos veces), `no_aplica` 9,7 % (10,0), `recurso_extraordinario` 57,7 % (59,3), `recurso_ordinario` 5,5 % (5,7), `es_queja = 1` 39,2 % (40,4), materia vacía 32,3 % (30,4). Conteos que incluyen los 162 sumarios: `is_merit_decision = 0` 2.913 (2.751 fallos), `sin_marcador` 1295 (1133), vía vacía 2168 (2006), materia vacía 1.904 (1.742), `no_aplica` de `materia_capa` 162 (0), sin rol 4.160 (3.998). `voting_pattern` y la cobertura del epílogo ya están sobre fallos y coinciden.
- (b) `dictamen_presente` (fila X01): el CODEBOOK §3 lo declara `boolean` y el CSV trae `True`, `False` y `0` (el `0`, en los 162 sumarios).
- (c) CODEBOOK §8, nota de `reenvia` (fila C34): dice κ = 0.408. La tabla de §9 y `output/validacion/kappa_resultados_parte.csv` dicen 0.458.
**Observaciones que el candado informa y no adjudica:**
- (d) 25 variables analíticas tienen valor en las 162 filas de sumarios (chequeo [7] del candado): `0` en `is_originaria`, `es_queja`, `n_jueces`, `n_titulares`, `n_votos_svoto`, `n_disidencias`, `is_full_bench`, `is_merit_decision`, `dictamen_presente`, `word_count`, `wc_mayoria`, `wc_votos`, `wc_considerando` y `wc_dictamen`; `{}` en `posiciones`; `sin_marcador` en `admisibilidad`; `no_fondo` en `disposicion`; `no` en `es_revision_fondo`, `reenvia` y `multi_recurso`; `no_aplica` en `parte_ganadora`, `materia_capa` y `partes_capa`; y la etiqueta `tipo_entrada=…` en `materia_fuente` y `partes_fuente`. Es la causa de los conteos de (a) y de (b). El CODEBOOK §11.13 dice que esos campos son nulos en las entradas editoriales. Quien promedie `is_merit_decision` sobre todas las filas cuenta los sumarios como “no de fondo”.
- (e) CODEBOOK §8 describe `admisibilidad = no_aplica` como “original jurisdiction, editorial entries”. En los datos, las 162 entradas editoriales tienen `sin_marcador`. El candado no verifica descripciones.
**Uso:** el candado corre al final de `correr_pipeline.py` (v1.2). En `--regolden` un fallo frena la corrida después del sello; en la corrida normal solo informa. La tabla de cifras no guarda los números, guarda dónde están: cuando cambian los datos y se actualiza el documento, la tabla no se toca. Al corregir una cifra conocida, el candado avisa “ya coincide” y hay que quitar la marca de la columna `conocidas`.
**Estado:** registrada y medida por el candado sobre v45.0 (H231). Pendiente del operador: (a) pasar el README a la base de fallos o nombrar la base en el texto; (b) y (c) corregir el CODEBOOK; (d) decidir si los sumarios llevan esos campos vacíos (cambio de parser y derivers, ciclo propio con regolden) o si se documenta la convención; (e) corregir la descripción.
**Referencias cruzadas:** M71, CODEBOOK §3, §8, §9 y §11.13, README, `_meta/documentacion/`. H231.

### M57 — Zonas como fuente única de alcance para los extractores (consumidores pendientes de `_zonas_linea`)

**Componente:** parser (extractores que hoy delimitan su alcance con ventanas/regex ad-hoc en vez de consumir la zonificación).
**Origen:** H205 (conversación post-cierre, registrada H206): constancia estratégica de que el zonificador está SUBUTILIZADO respecto de su propósito de diseño — `panel_cprima`/B166 (c) fue el primer consumidor nuevo de `_zonas_linea` en el camino del panel y rindió 31 TP / 3 costos en un solo ciclo.
**Idea:** cada extractor con alcance propio pasa a consumir las zonas como fuente única. Consumidores pendientes, cada uno unidad propia con superficie + flip-set:
- **(i) Fecha del fallo** — mejora-futura YA escrita en el parser (comentario L4033-4035, v36.0, verificado H206; el PROMPT_H206 la ubicaba en L~3989): «lineas_dictamen se calcula más abajo, pero _zonas_linea ya está disponible. Mejora futura: excluir líneas con zona "dictamen" de la búsqueda de fecha del fallo». Candidata de ARRANQUE más barata del frente.
- **(ii) `find_tribunal_origen`** → escanear solo la zona epílogo.
- **(iii) Breaks del colector de firma** → frenar donde termina la zona firma (el zonificador YA etiqueta el voto_separado que el colector traga) — = opción C del PROMPT_H206; ABSORBE el fix propio de B168 (pool 12 + 2063).
- **(iv) A001** (búsqueda inversa de firma) → guardas de zona reales en vez de heurísticas propias.
- **(v) Frontera (inicio/fin del bloque)** = FUERA de alcance: requiere invertir la zonificación upstream del borde (constancia H131, «divisor de zonas = camino elegante futuro»).
**Prerequisito de calidad:** B169/B163 — cada consumidor nuevo convierte un error de ZONA en un error de DATO (constancia empírica: los 3 costos del ciclo B166 (c) son exactamente eso). Dimensionar la calidad de la zona que el consumidor va a leer ANTES de cablearlo.
**Estado:** registrada (H206), sin diseño por consumidor.
**Constancia H206 (prerequisito CUANTIFICADO):** la superficie B169 midió el pool latente que un consumidor de bordes de zona firma heredaría — 4.063 runs firma no-pick, **1.243 califican panel**, 807 con raw≥300 (~86% clase header-de-voto-wrapeado, heurística sin adjudicar). El consumidor (iii) —breaks del colector— NO puede asumir «fin de zona firma» sin discriminar esa clase. Y B170 agrega la advertencia simétrica del lado de los headers de voto (ivi espurio).
**Referencias cruzadas:** B166 (c)/`panel_cprima` (primer consumidor, precedente del patrón), B168 (consumidor iii lo absorbe), B169/B163 (prerequisito de calidad), H131 (constancia frontera-upstream), M45 (frontera), B159/H052 (guarda dictamen que el consumidor i alivia). H205, H206. Sin ID histórico.

### M58 — Canal DICTAMEN para materia: exportar `dictamen_text` (4ª columna de textos.csv) + tier dictamen en `derivar_materia`

**Componente:** parser (writer de textos — proyección de fieldnames, precedente exacto H113) + derivar_materia.
**Origen:** H208 (observación estructural del operador sobre la clase remisión-al-dictamen; rinde medido por `diagnostico_dictamen.py` v0.2, E1 0/3060).
**Evidencia (medida, no supuesta):** 3434 casos del corpus con zona dictamen (16.924 segmentos); en el pool sin_ancla 748/1104 con zona y `dictamen_presente`==zona 748/748; **rinde 215/748 con vocabulario VIGENTE** (cascada real sobre texto reconstruido; la carátula ya daba sin_ancla → aporte puro del canal); spot-check 35 ≈80% precisión — **canal norma 13/13 TP, los 4 FP todos en kw** (etiquetas hermanas y citas ajenas); 525 mudos aun con dictamen = techo del canal.
**Diseño (dictado por la estructura del error, no sellado):** (1) parser exporta `dictamen_text` — MAJOR de schema de textos.csv, ciclo completo con blind; consumidores además de materia: conflicto_capa2 (57), corroboración corpus-wide, e insumo directo de tesis-H2 (la remisión ES el mecanismo de adhesión a texto ajeno — ~3400 dictámenes estructurados). (2) `derivar_materia`: tier dictamen con prioridad SIEMPRE menor que las señales del caso propio; norma-en-dictamen = ancla fuerte; kw-en-dictamen GATEADA (≥2 votos o kw+norma); `materia_fuente` con procedencia explícita («dictamen:norma:24240») — la L de REEL. (3) Sinergia M59: con extraer_normas como etapa previa el canal norma-dictamen se LEE del sidecar (ámbito `dictamen`), no se re-extrae.
**Estado del fix:** DISEÑADO con rinde y estructura de error medidos; espera (a) validación del spot-check por el operador. **(b) decisión taxonómica RESUELTA (H209):** dos ejes — competencia_dirimente/procesal_propio = categoría TERMINAL (espejo `originaria`) + columna futura `materia_subyacente` vía voces JYC (B163); dos fases, relabel terminal primero. Sinergia M59 ya OPERATIVA: el sidecar de normas es canónico desde H209 — al exportar `dictamen_text`, el ámbito `dictamen` entra al extractor con cambio mínimo y el canal norma-dictamen se LEE del sidecar. Nomenclatura reservada: la capa se llamará `lectura_dictamen` (M49/H209).
**APLICADO (H211, los dos pasos):** **(1)** parser v37.0→**v38.0** — `dictamen_text` 4ª columna de textos.csv (join de `lineas_dictamen` stripeadas, convención verbatim de `extraer_considerando`, sin `_unhyphenate` — espejo del persistido de considerando); columna al FINAL; candados C1 (4 CSV byte-idénticos) / C2 (drop de la col nueva == golden H210 `dc724eeb…`, 5.894 filas) / C3 (cruce EXACTO texto≠''⇔`dictamen_presente` = 3.434, clase all-blank = 0) — corridos POST-HOC (convalidación estilo H210; el verificador v0.1/v0.2 falló dos veces —paths, field_size_limit— y el sello salió antes: ver M62 y BITACORA). Blind PASS (build_m20 proyecta las 3 columnas viejas; clave n300 intacta). **(2)** `extraer_normas` v1.1 (5º ámbito `dictamen` AL FINAL de AMBITOS: 6.206 pares / 1.378 normas / 2.515 casos; candado N1: subset sin dictamen == sellado `8e838c49…`) + `derivar_materia` v4.1 (MINOR, precedente H172/H181) — `clasificar_dictamen` corre SOLO sobre el residuo sin_ancla (conflicto_capa2 NO entra: evidencia H208 medida sobre sin_ancla; desempate por dictamen = unidad futura); canales norma+kw solamente; gates dictados por el spot-check H208: norma = ancla fuerte · kw sin norma exige ≥2 votos · empate→None (sin co-ocurrencia: H115 calibrada sobre texto del caso propio); `materia_fuente` con procedencia `dictamen:norma:NUM(n)` / `dictamen:kw+norma:…` / `dictamen:kw(n)`. Candado M1 PASS: **flip-set 77**, todas altas legales, 0 clasificados tocados, conflicto 57 intacto; canales: norma 44 / kw+norma 29 / kw 4. Cobertura 77,0%→**78,5%**; sin_ancla 1.104→1.027.
**Adjudicación de la muestra (operador, 25 seed 211, contra dictamen_text real): 24 TP / 1 FP (96%).** El FP: 329_p5108 (`dictamen:norma:24241`) — pleito «ticket canasta» Jujuy (laboral/empleo público); la 24.241 es la ÚNICA norma del dictamen, citada de rebote (impacto en aportes). **Primer FP del canal norma** (el 13/13 de H208 era muestra chica); mecanismo identificado: norma-ancla como argumento derivado sin competencia de otras señales. Se DEJA documentado sin parche (espejo FP-F5/H172); guard anti-rebote = unidad futura con superficie medida.
**Constancia rinde (WARN 77 vs 215):** el 215/748 de H208 midió la cascada completa sobre el texto, ANTES del diseño tiered; los gates recortan exactamente la región de los 4 FP (kw-solitaria, empates, canales partes/objeto/provincia). 73/77 altas tienen ancla de norma. Pool recuperable ~138 SI la validación del operador del spot-check (pendiente desde H208) habilita aflojar el gate kw — unidad propia con flip-set.
**Constancia acople relabel-terminal:** ~9/25 de la muestra son contiendas de competencia — la clase que la decisión taxonómica (H209, dos ejes) va a relabelear `competencia_dirimente` terminal + `materia_subyacente`. El tier les asigna hoy la materia subyacente (lo que la columna futura quiere), pero el flip-set del relabel terminal futuro INTERSECTA estas altas — declararlo en esa unidad.
**Constancia vocab_faltante (testigos leídos):** en 340_p1921 el extractor ve la 23.661 ×9 y la 23.660 ×5 y NINGUNA vota (ausentes del índice de anclas — solo 34 anclas / 2.056 normas vistas); en 344_p3469 ídem con la 26.682 (la ley del caso según el propio dictamen). Candidatas selladas: 23.660/23.661/26.682→salud (+26.396 a evaluar); al poblarlas, esas altas re-deciden (salud o empate→None).
**Constancia H212 (mediciones del gate kw — SIN veredicto: la validación del operador sigue pendiente):** el WARN «rinde 77 vs pin 215» tiene aritmética exacta: 215 = norma 44 + kw+norma 29 + **kw 138** + coocur 4, y las 77 altas = 44 + 29 + **los 4 `kw(2)`**. El pool kw se reparte **134 `kw(1)` / 4 `kw(2)`**. En el spot-check H208, **los 22 casos del canal kw adjudicados son todos `kw(1)`** (ningún `kw(2)` fue adjudicado nunca). Precisión de `kw(1)` con los veredictos como fueron sellados: **16/22**. Desagregado por materia asignada: `penal` 7/7 · `civil_comercial` 3/4 · `tributario` 0/2 · `lesa_humanidad` 0/1. Reparto del pool `kw(1)` por materia: penal 96 · civil_comercial 14 · laboral 12 · tributario 5 · lesa_humanidad 3 · ambiental 2 · consumo 2. **Acople con H213 (medido, heurístico):** 64 de los 134 `kw(1)` tienen señal de contienda de competencia en `dictamen_head` (en `penal`, 57 de 96), contra 9 de las 77 altas vigentes — el cruce firme es contra `outcome` de casos.csv, no hecho. **Límite del canal declarado por el operador:** `aduanero` es dual (penal en lo delictivo, contencioso en el resto) y el operador duda de que un regex/kw pueda dividirlo — los dos FP de `tributario` (330_p5020, 333_p1812) son casos de esa dualidad. **Sesgo del baseline:** la adjudicación H208 se hizo sobre `dictamen_head` (700 chars); leídos 7 casos contra texto completo, Claude propuso cambiar 2 veredictos (329_p4234, 333_p1857 → `laboral`), **no validados**. Insumo para la validación cuando se haga: `gate_kw_lectura.txt` (H212/). H212.

**Delta CODEBOOK redactado (H211, espera M43):** columna `dictamen_text`, valor de ámbito `dictamen`, capa `lectura_dictamen` + fuentes `dictamen:*` — texto listo en el cierre H211 (patrón tabla-equivalencias M49/H210); se ACUMULA con los deltas futuros del frente materia, no dispara refresh.
**Referencias cruzadas:** M59 (sidecar de normas; ámbito dictamen HABILITADO en esta unidad), B171 (señal de remisión), B163 (voces JYC — canal hermano), H113 (precedente del split de textos), M48 clase (1), M61 (DJA), M62 (candados-gate), decisión taxonómica H209 (acople relabel terminal). H208, H211. Sin ID histórico.

### M59 — `extraer_normas` como etapa canónica: sidecar caso × norma × ámbito (el hecho separado de su interpretación)

**Componente:** deriver nuevo (`scripts/pipeline/extraer_normas.py`) + refactor de derivar_materia + MAPA/orquestador/manifiesto (etapa nueva = los tres se mueven juntos, regla del MAPA).
**Origen:** H208 (propuesta del operador + tercero; v0.1→v0.2 diagnóstica corrida en H208/).
**Números v0.2 (medidos, candado E2 = 0/5894):** 5973 pares caso×norma×ámbito · **1393 normas distintas** · **2643/5894 casos con ≥1 norma** · ámbito caratula 411 pares / 396 casos · **gap carátula = 265 casos** (norma en carátula NO citada en su considerando = invisible a la cascada vigente). Alcance v0.2: solo «ley N» — decreto-ley entra de rebote (substring sin \b, explica 1285/58 top 323); 3251 casos sin norma alguna = headroom de decretos + ámbito dictamen.
**Diseño de la promoción (DOS pasos con candados separados; corrección del operador H208 post-cierre: extraer TODO lo ya exportado, habilitar por unidad):** **(1)** etapa canónica emite `csjn_casos_normas.csv` (caso, `tipo`, norma, ambito, n_menciones — `tipo` desde v1 aunque arranque solo `ley`) con **CUATRO ámbitos desde v1: `caratula` + `considerando` + `dispositivo` (por_ello_text, textos.csv — ya exportado, costo marginal ~0; «art. 280»/«ley 48»/«acordada 4» viven ahí) + `voto` (texto_voto, votos.csv — ya exportado; las disidencias citan normas que la mayoría no; granularidad por juez = dato de tesis: citación normativa por ministro)**; y `derivar_materia` v3.3 deja de correr RE_LEY: consume el sidecar filtrando `ambito=considerando` → **candado byte-idéntico de csjn_casos_materia.csv (sha 89eb50fef37b)**, contrato REEL de refactor puro (patrón M52/H198) — los otros tres ámbitos quedan EXTRAÍDOS PERO INERTES para la cascada; orden en el DAG: entre extraer_epilogos y derivar_materia (dependencia nueva espejo de epilogos→partes; suma insumo votos.csv); manifest pasa a 10 CSV. **(2)** habilitar cada ámbito nuevo en la cascada = unidad SEPARADA con flip-set propio (caratula: rinde esperado ≤265, adjudicar muestra — «amparo ley 16.986» en carátula es procesal, no ancla; dispositivo/voto: superficie primero). Ampliaciones futuras CON SUPERFICIE PROPIA: decretos/resoluciones/acordadas (formato NNNN/AA colisiona con expedientes y fechas — medir FP antes de sumar el tipo) · ámbito `dictamen` (una línea cuando M58 exporte el texto) · citas sin número (Código Penal, CN por artículo) = territorio del canal kw, NO de este sidecar.
**Rinde doble:** pipeline (canal norma multi-ámbito con pesos por confiabilidad medida; priorización permanente del vocabulario = query sobre el sidecar) + **tesis** (tabla de citación normativa de la Corte, 5894 casos × 20 tomos — continuidad doctrinaria a través de composiciones, insumo H4/H5).
**Estado del fix:** **PASO 1 APLICADO (H209):** `extraer_normas.py` v1.0 canónico (4 ámbitos desde v1) → `csjn_casos_normas.csv`; `derivar_materia` v3.3 consume el sidecar (`ambito=considerando`) — **candado byte-idéntico PASÓ** (sha 89eb50fef37b idéntico); `correr_pipeline` v1.1 · `generar_manifiesto` v1.9 (10 CSV) · MAPA actualizado · manifest [CLEAN] 65. Baselines v0.2 reproducidos exacto (411 carátula / 5562 considerando / gap 265); primeras mediciones: dispositivo 161 pares / 78 normas / 145 casos · voto 1562 / 580 / 825 — extraídos INERTES para la cascada. Validación: py_compile ×5 + harness de equivalencia sobre vocabulario y carátulas reales + sandbox end-to-end + corrida local del operador. **Paso 2 PARCIAL (H211):** ámbito `dictamen` HABILITADO — extraer_normas v1.1 lo emite (6.206 pares) y derivar_materia v4.1 lo consume vía doble filtro propio (`ambito=dictamen AND tipo=ley`) en el tier M58 (flip-set 77, candados N1/M1 PASS — detalle en M58). Restan `caratula` (flip-set ≤265, adjudicar muestra — «amparo ley 16.986» en carátula es procesal, no ancla) y `dispositivo`/`voto` (superficie primero). v0.2 diagnóstica sellada en H208/ (`csjn_casos_normas_out.csv` + `normas_resumen_out.txt`).
**Referencias cruzadas:** M58 (ámbito dictamen), M48 clase (1), `_meta/vocab_materia/indice_normas.csv` (la interpretación-como-dato que este sidecar alimenta). H208. Sin ID histórico.

### M60 — `csjn_analisis`: reescritura contra el schema vigente, post-madurez del pipeline

**Origen:** H210 (decisión del operador al abrir sesión: «csjn_analisis es muy viejo; cuando esté maduro el pipeline, habrá que hacer uno nuevo»).
**Nota de numeración:** el «M60» que H209 advirtió NO crear era un duplicado de M49; esta entrada es independiente y no lo resucita.
**Problema:** `csjn_analisis_v4.py` (v4.0) precede a buena parte de la cadena actual — no consume los sidecars nuevos (normas M59) ni `materia_capa` (constancia H210: 0 literales, ni viejos ni nuevos — el script ignora la capa); el análisis estadístico de tesis corre sobre un modelo de datos desactualizado.
**Diseño candidato:** reescritura contra el contrato vigente (10 CSV canónicos + `_manifest.json` como spec de entrada), no parche incremental. GATE: esperar estabilidad del frente materia (M58 / M59 paso 2 / vocab_faltante mueven las variables que el análisis consume).
**Estado del fix:** no diseñado (entrada de intención).
**Referencias cruzadas:** M49 (constancia 0 literales), M58, M59, tesis (H2/H5). H210. Sin ID histórico.

### M61 — Digesto Jurídico Argentino (ley 26.939) como PRIOR externo del índice de normas + `priorizar_normas.py`

**Componente:** `_meta/vocab_materia/` (dato curado, patrón M46) + instrumento read-only nuevo.
**Origen:** H211 (propuesta del operador durante la adjudicación M58: «está el digesto, que perdió vigencia pero incluye las normas por temas»).
**Contexto medido:** `indice_normas.csv` tiene 34 anclas; el sidecar M59 ve 2.056 normas distintas (cobertura 1,7%). El índice YA nació por inferencia (columnas `pureza_train`/`n_train`, fuente=poc) — lo que falta es escala y priorización permanente.
**Diseño (tres capas por norma candidata, ninguna automática):** (1) **prior_dja** — anexos I+II de la ley 26.939 (SAIJ, descargables; el anexo II de NO vigentes también viene por categoría y sirve igual: consumimos el juicio TEMÁTICO, no el de vigencia) → `dja_categorias.csv` (numero→categoría, 30 categorías art. 7) + `dja_mapeo.csv` (categoría→materia | routing | excluida, ~30 filas curadas UNA vez: P→laboral, S→penal, Q→ambiental, L→tributario, Y→previsional, ASA→salud…; H/U/V/T → routing/EXCLUIDA). (2) **pureza_corpus** — `priorizar_normas.py` read-only: sidecar × materia.csv, distribución de materia por norma no-mapeada usando SOLO `lectura_tribunal`/`refinada` como train (señal independiente del texto — **regla anti-circularidad: NUNCA `lectura_texto`/`lectura_dictamen`**, que el propio canal norma alimenta); ranking por n_casos × pureza; co-citación con anclas = señal secundaria. (3) **adjudicación del operador** — coincidencia prior×pureza = entrada barata al índice; divergencia = cola de revisión (dato en sí: uso forense ≠ objeto regulatorio). Punto metodológico sellado: **el DJA clasifica el objeto regulatorio de la norma; `materia` clasifica el pleito** — el índice ya lo documenta (notas de 24.240 y 20744); el DJA es prior, nunca verdad; `EXCLUIDA` sigue siendo del operador. Límite: DJA corta ~2013 → las 26.9xx/27.xxx quedan para el método pureza-corpus (complementarios).
**Estado del fix:** no implementado (entrada de diseño; primera unidad = parsing de anexos + `priorizar_normas.py`).
**Referencias cruzadas:** M59 (sidecar), M46 (patrón dato-curado), M58 (constancia vocab_faltante: 23.660/23.661/26.682→salud como primeras candidatas), vocab_faltante (esta entrada la escala). H211. Sin ID histórico.

### M62 — Candados de ciclo como GATE del orquestador (el freno no puede depender de un script aparte)

**Componente:** `correr_pipeline.py` / `check_regresion.py`.
**Origen:** H211 (patrón de incidentes de la sesión: TRES violaciones del orden candado→adjudicación→sello — (a) `--regolden` corrido con el verificador caído por bug de paths; (b) commit b9ceb64 declarando PASS de candados no corridos, detectado y AMENDADO pre-push; (c) commit 15e415f declarando «derivar_materia v4.1 + candados PASS + muestra adjudicada» con el `[FAIL]` de versión impreso en pantalla — PUSHEADO; corrección de constancia en BITACORA H211, mensaje honesto en el commit siguiente). Dos bugs del verificador (REPO_ROOT parents[2], field_size_limit) lo dejaron sin correr dos veces: un candado que «siempre falla» normaliza saltearlo.
**Problema estructural:** `check_regresion` corta la comparación en «HEADER cambiado» — un MAJOR de schema deja las columnas preexistentes SIN verificar celda a celda dentro del ciclo; el candado C2 vivió en un script scratch que ni el orquestador ni el gate conocen. El andamiaje frena máquinas, no manos: el `--regolden` no exige evidencia de adjudicación.
**Diseño candidato (NO sellado):** (a) `check_regresion` ante header nuevo: comparar las columnas VIEJAS proyectadas byte-a-byte y reportar la columna nueva como diff separado (el C2 de H211, integrado); (b) `--regolden` gana un requisito de constancia (p.ej. `--adjudicado <archivo/flag>` que quede logueado en el sello) — fricción mínima, huella de que la adjudicación existió; (c) los verificadores de unidad (candados M) se registran y el orquestador los corre si están declarados. Leer ambos scripts ANTES de diseñar (Gate 2).
**Estado del fix:** no diseñado (entrada de diseño con evidencia de tres incidentes en una sesión).
**Referencias cruzadas:** M42 (orquestador), M51 (la otra ergonomía del pre-flight), skill de apertura (REE: «nunca declarar limpio sin demostrarlo»). H211. Sin ID histórico.

### M63 — `git status` como GATE del cierre (el árbol sucio sobrevivió a dos cierres)

**Componente:** protocolo de cierre (`cierre-sesion-corpus`), no código del pipeline.
**Origen / fuente del diagnóstico:** H215 (cierre retroactivo del backlog H211).
**Causa raíz:** el Paso 4 del protocolo escribe la sección **Estado final** de BITACORA a partir de la cabecera de DEUDA y de la salida del manifest, no del árbol de git. Nada obliga a mirar `git status` antes de declarar el estado, así que un commit declarado y no ejecutado no deja rastro visible en el cierre y la constancia queda describiendo un estado que el repo no tiene.
**Diagnóstico / evidencia:** el backlog de H211 (commits (3) y (4) declarados en la entrada, nunca emitidos) sobrevivió **once días y dos cierres completos** — `d07b0c3` (H212) y `69f9984` (H214) se commitearon y pushearon sobre el árbol sucio sin que ninguno de los dos lo notara. Durante ese período HEAD tuvo un manifest declarando `derivar_materia` 4.0 mientras BITACORA declaraba [CLEAN] 65 con v4.1. Precedente idéntico: H210 tuvo que cerrar retroactivamente el backlog H207-H209 porque los «Commits: 2» declarados en H208 nunca se ejecutaron. **Dos ocurrencias del mismo modo de falla, con el mismo remedio no aplicado.**
**Estado de verificación:** `confirmado_cuantificado` (dos ocurrencias, ambas con log de git como evidencia).
**Validador propuesto:** al cierre, `git status --short` ANTES de escribir el Estado final, y el bloque de commits del Paso 6 se redacta contra esa salida (no contra la lista de intenciones de la sesión). Post-push, `git status --short` debe salir VACÍO y esa constancia va en la entrada.
**Estado del fix:** diseñado (cambio de protocolo, no de código). Hermano de **M62** (candados como gate del orquestador): los dos atacan la misma clase — un paso de verificación que existe pero cuya ejecución no está forzada por nada.
**Referencias cruzadas:** M62 · H208 (primera ocurrencia) · H210 (primer cierre retroactivo) · H211 (declaración de los commits) · H214 (detección del backlog) · H215 (segundo cierre retroactivo). Sin ID histórico.

### M64 — Mapeo Anuario→`materia` como CAPA DE REPORTE (`anuario_mapeo.csv` nunca formalizado)

**Componente:** taxonomía de `materia` — capa de REPORTE, no de clasificación.
**Origen / fuente del diagnóstico:** H213 (19-jul-2026), Frente A. Registrado acá al cerrar H213 retroactivamente (H215), para que el pendiente no se pierda con el cierre de la sesión.
**Decisión sellada (operador, H213): MAPEAR — ni adoptar la taxonomía del Anuario ni ignorarla.** La taxonomía interna se conserva como capa operativa y se define un mapeo **sobreyectivo** interna→Anuario como capa de reporte. El valor del mapeo es la **comparabilidad de vocabulario** con la estadística oficial.
**Estado medido (H213, reconstruido del transcript — `[VERIFICAR]` contra los CSV del Anuario en disco antes de usarlo):** `[VERIFICAR]` 8 de 10 categorías de materia del Anuario mapean 1:1 contra el vocabulario vigente (`_meta/vocab_materia/`); la fusión **«Tributaria-Aduanera-Bancaria»** del Anuario absorbe el problema de doble clasificación de `aduanero` documentado en H212. **Cuatro categorías sin resolver:** `lesa_humanidad`, `constitucional`, `electoral`, y las duales penales. Insumos leídos en H213: `anuario_csjn_por_secretaria.csv`, `anuario_csjn_por_materia.csv`, `anuario_csjn_admitidos_por_materia.csv` (extraídos en H083).
**Tres límites declarados, todos del operador:**
1. **Poblaciones distintas — el Anuario NO valida el corpus.** La oficina de estadística trata TODAS las causas; el corpus tiene solo las PUBLICADAS en la colección Fallos, y casi todo el gatekeeping no llega a publicación. «Dialogan pero no es lo mismo»: sirve por vocabulario, **nunca como contraste de distribuciones**.
2. **Cobertura temporal invertida.** El Anuario cubre solo 2024/5; el propósito del frente materia es justamente EXTENDER la estadística hacia los años en que no existía, vía parser de los fallos. El Anuario es referencia de vocabulario, no serie a replicar.
3. **La vía de resolución de las 4 categorías se cayó.** Se había pensado resolverlas por la secretaría de radicación, y (a) el fallo publicado no la registra (H212), (b) las competencias de las secretarías se reorganizaron, así que mapear radicación histórica al eje actual del Anuario puede no ser metodológicamente válido — testigo del operador: `electoral` tramitaba por la **Secretaría Especial N°5**, que ya no existe — y (c) H214 mostró que la secretaría de un caso es una **TRAYECTORIA** de pases entre vocalías y secretarías, no un valor único. El censo `muestreo_secretaria_H213.csv` (`[VERIFICAR]` 82 filas, incluidos los 7 casos gate-kw de H212) quedó **reencuadrado como material de TESIS** (diseño institucional, adjudicación discrecional del docket) y no como insumo del mapeo; su schema además fue superado por el rediseño a dos granos de H214.
**Estado de verificación:** `confirmado_caso_testigo` — la decisión está sellada y las 4 categorías pendientes están enumeradas, pero los conteos vienen de reconstrucción de transcript, no de disco.
**Validador propuesto:** construir `anuario_mapeo.csv` (columnas: `materia_interna`, `categoria_anuario`, `tipo_mapeo` ∈ {1:1, fusión, sin_correspondencia}, `nota`) y verificar la sobreyectividad: toda categoría interna cae en exactamente una del Anuario, y ninguna categoría del Anuario queda huérfana sin declaración explícita.
**Estado del fix:** no diseñado. **Requisito previo:** decidir qué se hace con las 4 categorías pendientes ahora que la vía «secretaría de radicación» está descartada como criterio.
**Referencias cruzadas:** sección «Referencia: taxonomía oficial CSJN (Anuario Estadístico 2025)» (H077) · **M61** (DJA, el otro prior externo, con el mismo filo: clasifica el objeto regulatorio, no el pleito) · H212 (decisiones taxonómicas del operador) · H213 (Frente A) · H214 (secretaría como trayectoria) · H215 (cierre retroactivo). Sin ID histórico.

### M54 — Auditoría firmas × vigencia de jueces: anomalías temporales como instrumento (publicación tardía / transcripciones / voto-fantasma del juez-parte)

**Componente:** auditoría / `_meta/jueces/jueces_csjn.csv` (dato, NO gate del detector).
**Origen:** H200 (pregunta del operador sobre Boggiano post-destitución; scan preliminar sobre votos.csv publicado).
**Idea:** agregar `vigencia_desde/vigencia_hasta` como COLUMNAS DE DATO en jueces_csjn.csv y un análisis read-only que cruce firmas × fecha del fallo. NUNCA como gate de `linea_es_firma_de_juez` (fabricaría FN sobre firmas genuinas: fallos decididos pre-salida publicados tarde — la clase que B153 tuvo que AGREGAR con Moliné/Bossert — y paneles históricos dentro de transcripciones B161; además es circular: el predicado corre a nivel línea, sin fecha disponible).
**Pool inicial (medido H200 sobre votos.csv v33.0):** 9 anomalías — Boggiano (destituido 2005-09) ×6 en tomo 329 + ×1 en 330 · Bossert (renunció 2002) ×1 en 329 · Nazareno (renunció 2003) ×1 en 330. Tres hipótesis a adjudicar POR LECTURA caso a caso: (i) publicación tardía (lag de Fallos — dato en sí para H4 de la tesis), (ii) transcripción embebida B161, (iii) **voto-fantasma del juez-parte** (si el extractor pescó «Boggiano» en p1303/p1305, cuenta al litigante como votante — sería bug de data-quality nuevo, primo de B165).
**Estado:** idea dimensionada, no diseñada. Rinde doble: data-quality del corpus + insumo directo de la tesis (memoria institucional / composición efectiva del tribunal).
**Referencias cruzadas:** B153/M46 (tabla de jueces), B161, B165. H200. Sin ID histórico.

### M55 — Invariante de quórum: `n_jueces` ∈ {0} ∪ [3, ∞) en todo `tipo_entrada=fallo` (detector de FP y errores silenciosos)

**Componente:** validación / auditoría (read-only sobre `csjn_casos.csv`); candidato a check permanente.
**Origen:** H201 (regla del operador tras cazar el FP de 342_p1847: «ningún fallo de la Corte puede tener 1 juez» — el candado de decisión del ciclo lo listó pero ningún check lo frenó solo).
**Fundamento (period-independent):** las decisiones de la CSJN requieren mayoría absoluta de sus miembros (art. 23 decreto-ley 1285/58); el mínimo de los mínimos sobre cualquier composición del corpus (9→7→5 miembros, tomos 329-349) es **3**. Un `fallo` con `n_jueces` ∈ {1, 2} es jurídicamente imposible → SIEMPRE es defecto del pipeline: firma truncada (clase v27.0/B158), conjueces fuera de tabla (B153/B154/B154-bis), letrado contado (B155), bleed, o miss del colector. `n_jueces=0` queda FUERA del invariante (sin_firma legítimo = clase conocida con su propio tablero). El piso 3 NO reemplaza a M47: es la cota inferior universal que corre HOY sin poblar períodos; M47 la refina per-período cuando exista el dato.
**Testigos (sellados H201, ambos del flip-set D2):** 342_p1847 `n_jueces=1` (García Lema solo — adjudicado contra PDF: panel real 5 conjueces, ver B154-bis en B154) · 344_p1102 `n_jueces=1` («Carlos Fernando Rosenkrantz.» — 1 firma en un fallo es imposible por construcción; adjudicación del panel real pendiente de leer el `.md`).
**Diseño candidato (a decidir en la unidad, NO sellado):** (1) instrumento inmediato: query/script read-only que liste el pool `0 < n_jueces < 3` sobre fallos — PRIMERA CORRIDA MIDE LA POBLACIÓN (no inventar cardinalidad; los 2 testigos son cota inferior); (2) integración: reporte estándar del cierre de ciclo + gate de NO-REGRESIÓN (la población no puede crecer respecto del baseline) — gate duro que frene ciclos queda descartado hasta limpiar la población conocida, si la hay; (3) patrón extensible a otros invariantes de dominio baratos (`voting_pattern=unanime` ∧ `n_jueces<3` = subclase automática del mismo pool).
**Estado:** **INSTRUMENTO IMPLEMENTADO H202** — `scripts/validacion/check_m55_quorum.py` v0.1 (read-only, stdlib, salida ordenada por caso_id LF-determinística, `--esperar-filas` candado, `--out` obligatorio regla H201). **Población medida (v34.0 pre-B154-bis): 48** = 19 nj=1 + 29 nj=2 (subclase unanime∧nj<3 = 47/48; excepción 339_p323 segun_su_voto); distribución cargada en la cola (344×8, 348×7, 347×5) + clases viejas 330-332. Baseline sellado: `output/validacion/m55_pool_baseline.csv`. **Gate de no-regresión ESTRENADO H202 post-B154-bis: pool 48→46, bajas exactas {342_p1847, 344_p3070}, 0 altas** (post: `scripts/diagnostico/H202/m55_pool_post.csv`); regla operativa: re-correr con `--out` propio al cierre de cada ciclo y diffear contra el baseline — fila NUEVA en el pool = FRENAR. Pool restante 46 = tablero de adjudicación (caras conocidas: 338_p1060 residual B019 · 330_p3801 evidencia B149 · 348_p473 fila-fantasma H181, re-mirar esa constancia · **344_p1102 adjudicado B166, no sana con tabla**). Integración como reporte estándar del cierre de ciclo: pendiente (paso 2 del diseño). **Gate corrido H203 post-B166-vocabulario: pool 46→45, baja exacta {344_p1102}, 0 altas** (post: `scripts/diagnostico/H203/m55_pool_post_h203.csv`; diff contra baseline 48 = {1847, 3070, 1102}); nj=1 19→16 · nj=2 sostiene 29 · subclase unánime 44/45 (excepción 339_p323 se mantiene única). **Sub-tablero C2 medido H203 (clase_b166_zonas): los 16 nj=1∧hay-votos del pool son TODOS candidatos B166-clase** — lista priorizada en la entrada B166, gemelos 344_p441/344_p575 al frente. **Gate corrido H205 post-B166(c) (parser v36.0): pool 45→29** — 17 bajas ⊆ flip-set (13 nj=1 + 4 nj=2, C2 prácticamente vaciado) + **1 alta ADJUDICADA: 339_p270** (nj3→2, costo aceptado B169 — el radar detectando el costo declarado, no regresión); nj=1 16→3 · nj=2 26 · subclase unánime 28/29. Post: `scripts/diagnostico/H205/m55_pool_post_h205.csv`. **Gate corrido H217 post-B168-dedup (parser v40.0): pool 29→30** — 0 bajas + **1 alta única DEMOSTRADA {329_p2063}** (Compare-Object contra el baseline H216: una sola línea, lado post); nj=1 3 · nj=2 26→27. La alta se adjudica **NO como panel corto genuino sino como BLOQUE AJENO (→ B173):** el nj=2 es el conteo honesto post-dedup de la disidencia Fayt–Zaffaroni de Rusillo (329_p2062) que el bloque mal localizado contiene — tercer valor del radar: dos costos declarados (270, 2063) y cero regresiones desconocidas en tres corridas. Post: `scripts/diagnostico/H217/m55_pool_post_u2.csv`. **Gate corrido H217 post-B168-E (parser v41.0): pool 30 SIN movimiento** — 0 altas / 0 bajas contra el post-U2 (el peek no toca nj); nj=1 3 · nj=2 27 · subclase unánime 28. Post: `scripts/diagnostico/H217/m55_pool_post_u1.csv`.
**CONSTANCIA H223 (baseline re-sellado):** `output/validacion/m55_pool_baseline.csv` re-sellado sobre parser v42.3, de 48 a **9** fallos (3 con `n_jueces=1`, 6 con `n_jueces=2`; 7 en la subclase unánime con nj<3). El baseline anterior era el de H202 y había quedado desactualizado por varias sesiones; contra la v42.1 inmediata anterior el pool era 30. Efecto de H223 aislado: salen 21 fallos, los 21 de la superficie de B019 (firma partida con panel de 2 jueces que pasa a 3), no entra ninguno. El pool de 9 queda como referencia para la próxima corrida del candado.
**Referencias cruzadas:** M47 (versión period-aware), B153/B154/B155/B158, B154-bis (constancia en B154), B166. H201, H202.

### M56 — Overlay curado en `_meta` para casos patológicos (overrides de valor y de frontera) — **PAUSADA: ÚLTIMO RECURSO, NO ATAJO**

**Componente:** `_meta/` (dato curado con procedencia) + etapa de aplicación propia en el DAG.
**Origen:** H201 (idea del operador post-1847: casos que ninguna regex va a agarrar nunca — firmas facsímil-estampadas estilo 335/336, homónimos Boggiano, interleave — curados a mano para darle precisión a las estadísticas de votos/firmas/resultados). Precedente que la legitima: `_meta/catalogo_suplemento_editorial.csv` (M46/H189) ya es dato curado con procedencia; y el modelo SCDB es codificación manual — la mano adjudicada es el gold standard, no un parche.
**CONDICIÓN DE ACTIVACIÓN (sellada por decisión del operador, H201):** esta entrada NO se abre mientras la refinación del pipeline siga rindiendo. Se activa solo cuando una clase tenga constancia en DEUDA de que el fix general es imposible o no-rentable (límite de fuente adjudicado contra el original, no fatiga). Razón de fondo: cada override absorbe un síntoma que hoy es señal de diagnóstico — el sub-frente D existió porque el dato roto quedó a la vista; curar prematuro tapa los testigos que diseñan los fixes generales. Si la lista creciera, eso es señal de bug general no atacado, no de catálogo a engordar.
**Diseño candidato (bosquejo, NO sellado):** DOS tablas separadas — (A) overrides de VALOR (`caso_id, campo, valor, fuente, motivo, sesion`; whitelist cerrada de campos: n_jueces/jueces/posiciones/voting_pattern/outcome…), aplicados como capa FINAL (`aplicar_overrides.py` tardío en el DAG) con FLAG visible en el publicado (columna/sidecar `override`) — el CSV distingue dato-parseado de dato-curado; (B) overrides de FRONTERA (`caso_id, linea_inicio, linea_fin_real`), upstream como insumo del parser (patrón M46) — killer app: 329_p4815/interleave, el mecanismo que a D5 le falta. Candados: (i) triple requisito de entrada (fuente original leída + constancia de imposibilidad + sesión citada); (ii) NUNCA dentro de la lógica de detección — PoC y candados E0 replican el parser puro, el overlay va en etapa propia versionada en el manifest; (iii) los casos overrideados se excluyen o miden aparte en M43 (inflarían el κ del parser).
**Candidatos conocidos al día de la entrada (NO cargados):** 329_p4815 (frontera/interleave, D5) · 342_p1847 si el mundo-(b) de la hipótesis firma-estampada se confirma en el `.md` (valor; ver B154-bis) · Boggiano-D4 si el residuo post-tabla lo justifica · B161 si el des-intercalado resulta imposible.
**Estado:** **PAUSADA** (regla y condición de activación selladas; diseño y carga diferidos a agotamiento de la refinación).
**Referencias cruzadas:** M46 (precedente), B147/D4-D5, B154-bis, B161, M43, M55. H201.

### M53 — Consistencia y legibilidad menores: `RUIDO_FIRMA` hardcodeado vs. jueces-como-dato + docstring de cabecera stale

**Origen:** H196 (lectura de parser.py entero para el perfil de performance).
**(a) `RUIDO_FIRMA`** (parser ~L864) hardcodea apellidos de jueces («lorenzetti», «argibay»…) mientras `JUECES_CONOCIDOS` es DATO desde M46/H191 — divergencia latente: un conjuez nuevo entra al CSV pero no a RUIDO_FIRMA. Candidato: derivar el componente-apellidos de RUIDO_FIRMA desde la misma tabla (leer primero TODOS los consumidores de RUIDO_FIRMA — Gate 2).
**(b) Docstring de cabecera** de parser.py clavado en «CSJN Fallos Parser v17 (beta)» con uso `python csjnv17_beta.py` — 14 versiones de atraso respecto de `__version__`. Higiene pura; reescribir en el próximo MAJOR que toque el archivo (0 riesgo, 0 ciclo propio).
**Estado:** (b) CERRADO H197 — header reescrito en el MAJOR v32 (B162), ahora sin número de versión (no puede envejecer). (a) pendiente (leer consumidores de RUIDO_FIRMA primero — Gate 2).
**Referencias cruzadas:** M46, M40. H196, H197.

### M65 — Unificación RE_CALIFICADOR / RE_CALIFICADOR_FIRMA (radio por medir)

**Componente:** parser (`RE_CALIFICADOR` L~1004 y sus consumidores; `RE_CALIFICADOR_FIRMA` H216).
**Origen / fuente del diagnóstico:** H216 (fix B168/F): el calificador «(con) ampliación de fundamentos» se agregó SOLO al consumo de `parse_firma` vía regex hermana LOCAL, porque `RE_CALIFICADOR` tiene otros consumidores (continuación de firma L~1152, frontera L~2326, núcleo B148 L~2087/2122) cuyo radio no se midió — una línea «Lorenzetti (Ampliación de fundamentos).» hoy es calificador para el panel pero NO para esos predicados.
**Causa raíz:** dos catálogos de calificadores que pueden divergir (mismo riesgo de clase que M53(a) RUIDO_FIRMA-vs-tabla).
**Diagnóstico / evidencia:** divergencia deliberada y documentada en el código (comentario junto a RE_CALIFICADOR_FIRMA, v39.0). Semánticamente los otros consumidores probablemente DEBERÍAN reconocer ampliación (una línea de firma con ese calificador es firma-ish), pero es hipótesis.
**Estado de verificación:** `confirmado_caso_testigo` (la divergencia existe por construcción; el daño potencial es hipótesis).
**Validador propuesto:** superficie de líneas que matchean FIRMA pero no CALIFICADOR-global por la rama ampliación, cruzada con los call-sites; medir flips de unificar antes de unificar.
**Estado del fix:** no diseñado (unificar = un solo catálogo con el consumo diferenciado si hiciera falta).
**Referencias cruzadas:** B168 (origen), B148 (núcleo), M53(a) (misma clase de divergencia catálogo-vs-dato). H216. Sin ID histórico.


### M66 — sjconsulta (base de sumarios de la Secretaría de Jurisprudencia) como SEGUNDO CODIFICADOR externo del corpus

**Componente:** validación / fuente externa (fuera del pipeline). Instrumento: `scripts/validacion/cruce_sjconsulta.py` v0.2 (promovido H221; cache de JSON local en `scripts/diagnostico/sjconsulta/`, gitignoreado). Historia en `scripts/diagnostico/H221/` (scratch).
**Origen:** H221.
**La fuente:** no hay API oficial; el portal de datos abiertos de la CSJN (CKAN, 309 datasets) no publica sentencias. sjconsulta.csjn.gov.ar sirve JSON a su propia página — sesión en `consultaSumarios/consulta.html`, búsqueda POST `buscar.html` con `filter.fullText` vacío y `filter.fechaDesde`/`fechaHasta` (dd/mm/aaaa), paginado `paginarSumarios.html?startIndex=N`. El comodín "*" da HTTP 500. Mecánica leída en csjn-mcp v0.3.0 (PyPI), que no pasa por terceros. Endpoint no documentado, puede cambiar. Desde el sandbox el dominio está bloqueado, se corre en la máquina del operador con pausa de 1,5 s entre pedidos (~10 min por año).
**Campos útiles:** por sumario, tomo, página, fecha, expediente, voces y texto; por fallo (en `analisisDocumental`), composición (`votosAnalisisDocumental`, tipo de voto + ministros; los `stringVotos*` del nivel superior vienen vacíos), secretaría de radicación y fecha de entrada (`reciboEntrada`), sentido del pronunciamiento, competencia, tipo de recurso, materia según la Secretaría, cuestiones federales, normas citadas con marca de control de constitucionalidad y marcas `sentenciaArbitraria` / `inconstitucional` / `cambiaJurisp`. `citasRex` = fallos POSTERIORES que citan el sumario (dirección verificada en 343_p184).
**Privacidad y capa funcionarial:** el JSON crudo trae, por registro, quién cargó y modificó el análisis (código de usuario interno, nombre, cargo, CUIL, mail institucional) y cuándo. La v0.2 guarda solo una lista blanca SIN esos campos (decisión H221 de minimización), así que hoy solo el sondeo (343_p184) los conserva. Decisión del operador (cierre H221): son funcionarios de un poder del Estado en ejercicio de su función; recolectar para análisis de la tesis quién, cómo, cuándo y con qué diferencia codifica la Secretaría, y anonimizar en toda exposición (tesis, Dataverse). v0.3 IMPLEMENTADA (cierre H221): `cruce_sjconsulta.py` guarda código, nombre, cargo y fechas de carga/modificación por sumario, análisis y elemento (voces, cuestiones federales, normas, votos…), sin CUIL ni mail (recomendación de minimización aplicada; reabrir si el operador lo decide); cache nuevo `sj_AAAAMM_v03.json`; reintentos mes → quincenas → semanas y 3 por página. Re-descarga completa 2016-2026 HECHA (21/11, interrumpida por el mantenimiento del PJN de 8 a 15 h y completada a la tarde); capa funcionarial en `sj_AAAAMM_v03.json` de la máquina del operador. Cautelas medidas en el sondeo: el usuario de modificación es el ÚLTIMO, no quien codificó (fallo 2020, modificación 2023); ADMIN/JUR3WP firman las tablas de vocabulario, no el fallo; JUR545 cargó entrada y análisis, JURJ3F agregó normas en 2022. El cargo no es indicador del peso real del funcionario (observación del operador): medir función, no rango.
**Validación medida (posición juez×fallo, titulares).** Equivalencia: primer bloque UNANIMIDAD o VOTO CONJUNTO = mayoría; otros bloques no disidentes = según su voto; DISIDENCIA* = en disidencia; sin bloque conjunto ni unanimidad, nadie es mayoría (corrección tras 340_p257).
- 2019 (tomo 342): 953/957 (99,6%) con v0.1; 950/957 (99,3%) con v0.2. Las 3 nuevas son el voto de cabeza unipersonal (342_p761, 342_p1061, 342_p1665; diferencia de definición, M67). Las otras 4 son B177. Cobertura 209/210.
- 2017 (340): 1130/1139 (99,2%); cobertura 268/268; 8 son B177 y 1 es artefacto de la regla v0.1 (340_p257, tres votos propios sin conjunto; el corpus tiene razón).
- 2016 (339): 373/377 (98,9%) sobre 11 meses (abril cae por timeout en cada intento); las 4 diferencias son B178. 177 fallos del inicio del tomo 339 no tienen bloque de votos en SJ. Hipótesis: la codificación de votos empieza en 2016; medir años previos.
- 2018 (341): v0.2 1020/1029 (99,1%); junio entró por quincenas, cobertura 238/238. ADJUDICADO (H221): 7 posiciones B177, 2 B179 (341_p961, 341_p1063); conjuntos: 341_p726 B019, 341_p892 sumario_editorial, 346_p931 a revisar (fecha 2018 en tomo 346).
- 2020 (343): 1037/1049 (98,9%); cobertura 235/235. ADJUDICADO (H221): 3 B177; 4 B179 (343_p536, 343_p1923); 1 B180 (343_p1800); 4 = artefacto de la regla (343_p168, empate 2-2: SJ lista los bloques por antigüedad, no por cuál encabeza; el corpus sigue la firma y tiene razón). Conjuntos: 343_p1758 B019; 343_p1762 probable B019; 343_p283 SJ incluye a Lorenzetti que no firma; 343_p970 SJ omite a Highton que firma.
- 2021 (344): 1329/1345 (98,8%); cobertura 305/306; 4 con conjueces excluidos. ADJUDICADO (H221): 11 B177; 1 B180 (344_p1444); 1 B166(c′) conocido (344_p441, firma colectiva post-voto); 1 M67 (344_p1952); 2 texto contradictorio (344_p2441: la firma del tomo pone a Highton "según su voto", pero el voto de Rosenkrantz lo firman Rosenkrantz y Lorenzetti; SJ coherente con la firma del voto). Conjuntos: 344_p66, 344_p3695, 344_p1030 B019; 344_p325, 344_p1211, 344_p2115 sumario_editorial; 344_p174 a revisar.
- 2022 (345): 568/569 (99,8%); cobertura 141/141. Los 85 conjuntos distintos son entradas de sumario sin jueces en el corpus (de los 22 listados, 20 `sumario_con_link` + 2 `sumario_editorial`, varias por página); SJ trae su composición.
- 2023 (346): 521/525 (99,2%); mayo cae con respuesta truncada (`JSONDecodeError`) aun por quincenas, cobertura 136/154; 42 conjuntos distintos (probablemente entradas de sumario, sin verificar).
- 2024 (347): 729/733 (99,5%); cobertura 205/205; 15 con conjueces; 33 conjuntos distintos (sin verificar).
- 2025 (348): 566/570 (99,3%); cobertura 204/205; 25 con conjueces; 42 conjuntos distintos (sin verificar).
- 2026 (349, parcial): 119/120 (99,2%); cobertura 43/43.
- Serie final v0.3 (con capa funcionarial): 2016 421/425 (cobertura 321/321, abril completo) · 2017 1130/1139 · 2018 1020/1029 (238/238) · 2019 950/957 · 2020 1037/1049 · 2021 1329/1345 · 2022 568/569 (141/141) · 2023 521/525 (136/154, falta mayo) · 2024 729/733 · 2025 566/570 · 2026 119/120. Total 8390/8461 (99,2%). 2016-2021: 5887/5944 (99,0%). Es CENSO, no muestra: compara prácticamente todos los fallos completos del corpus de esos años con el registro humano de la Corte (salvo conjueces y entradas de sumario).
- κ de Cohen (posición juez×fallo, matrices de 2016, 2017 y 2019): 0,896 / 0,964 / 0,986; agregado 0,970 sobre 2473 posiciones (acuerdo 99,3%). Todo el desacuerdo de esas matrices tiene causa (B177, B178, regla v0.1). Reservas: una sola variable, solo titulares; los conjuntos de jueces distintos quedan FUERA de la matriz (ahí cae B019), así que la tasa de jueces perdidos se reporta aparte.
- Meses piloto: 03/2020 10/10 y 11/2019 17/17 casos con sumario.
**Errores de SJ adjudicados con texto:** conjueces como bloque genérico "UNANIMIDAD: CONJUECES" (342_p1847 tiene un voto propio y una disidencia reales, confirmados por firma, headers y sumario impreso; 342_p459 excluido sin leer) → excluir del cruce automático; juez que no firma incluido (342_p122 Rosenkrantz, 339_p1254 Highton); página de la sentencia en vez del inicio del caso (342_p1625, SJ 342:1632) → la llave tomo+página necesita respaldo (mismo tomo y fecha, pocas páginas de diferencia).
**Errores del corpus detectados:** B177, B178, B179, B180 y B019 (8 testigos nuevos).
**κ de posiciones sobre v43.3 (H224):** `scripts/validacion/kappa_sjconsulta_posiciones.py` v0.1 (desde `posiciones_AAAA.csv`; brazo A reproduce el 0,9598 de H221): 2480 fallos, 10.301 posiciones, acuerdo 99,68%, κ 0,988 [0,982; 0,993]; 102 posiciones pasan a coincidir con SJ por B019/B177/B178/B180 (b) y 5 dejan de coincidir por error de SJ (disidencia parcial impresa). κ de disposición 0,853, vía 0,606 y `es_queja` 0,868 en `kappa_disposicion_via_sj.py` (tablas de equivalencia pendientes del operador).
**Rastro de adjudicación (H221):** `output/validacion/adjudicacion_sjconsulta_h221.csv`, dato curado: 82 filas (año, caso, juez, tipo, SJ, corpus, clase, quién tiene razón, leído con texto sí/no, evidencia con línea). 41 leídas con texto; las 41 restantes son B177 clasificadas por el código de SJ (mecanismo confirmado con texto en 342_p193) y casos de regla o de sumario sin lectura individual. Entre titulares, ningún error de quién votó con quién en lo adjudicado.
**Usos (por diseñar):** (i) κ externo de la dimensión votos (no reemplaza M43 para las demás variables); (ii) composición de votos para las 191 entradas de sumario (157 con link + 34 editoriales) en los años con votos codificados — 340_p232, 340_p538 y 340_p793 son `sumario_editorial` y SJ trae su composición; (iii) secretaría de radicación como dato REGISTRADO, no deducible del contenido (según el operador, dos casos iguales pueden radicarse distinto según el período, y la Sec. 5 concentró los temas institucionales); la etiqueta temática (`descripcionWeb`, `materiaSecretaria`) puede ser la correspondencia actual aplicada hacia atrás, validar por período contra el trabajo de campo; (iv) `sentenciaArbitraria` como etiqueta externa para B111; (v) red de citas posteriores; (vi) detector de omisiones del índice (entrada de Lombardi 333:1966 y Mercante 349:43); (vii) tomos parqueados: 335 (2012, B098, cierre de firmas en imagen) puede recibir composición de votos de SJ donde esté codificada, y 336 (2013, B099, sin índice de nombres canónico) tiene en SJ un índice de 202 fallos (142 con página, 40 con votos) que puede servir de catálogo.
**Serie 2006-2015 y κ reproducible (H221, cierre):** descarga 2006-2015 completa salvo 06/2015 (respuesta truncada; 119/120 meses). Votos codificados por SJ en esa década PARCIALES: 22-43 fallos comparables por año en 2006-2014, 120 en 2015. Acuerdo por año 2006 97,1% · 2007 97,4% · 2008 99,0% · 2009 93,5% · 2010 98,3% · 2011 98,5% · 2014 98,7% · 2015 99,8%; 2009 adjudicado: 14 B177 (disidencias parciales múltiples, Corte de siete) + 1 M67 (332_p1769); 332_p1394 a revisar. B177 pesa más en la Corte de siete (6% de las posiciones de 2009 vs <1% en años recientes). 2012 (tomo 335) 277 fallos en SJ y 2013 (336) 202, sin corpus. **κ final, salida de `kappa_sjconsulta.py` v0.1 (cruce v0.4, 250 archivos del cache, bootstrap 2000 por fallo, seed 42): 2006-2026, 2480 fallos, 10281 posiciones, acuerdo 98,93%, κ 0,960 [0,950; 0,969]**; por año entre 0,848 (2009) y 0,992 (2022). Reemplaza el κ 0,970 a mano (tres años). Salidas en `output/validacion/kappa_sjconsulta*.csv` y `sjconsulta_manifest.csv`. **Secretaría en la década 2006-2015: SJ la registra como "MIGRACION" (2154 casos), marca de la migración del sistema, no una secretaría**: el análisis por secretaría vale solo desde ~2015/2016; `secretarias_votacion.py` v0.3 la excluye y unifica "Sec. Judicial Nº 2 - Previsional/Civil…" con la Sec. 2.
**Auditabilidad (H221):** `scripts/validacion/kappa_sjconsulta.py` v0.1 recalcula acuerdo y κ desde el cache con la lógica de `cruce_sjconsulta.py` v0.4 (importada, no duplicada) e IC 95% por bootstrap por fallo, y escribe en `output/validacion/` el κ por año, la matriz y un manifiesto con sha256 de cada archivo del cache. El κ 0,970 anterior se calculó a mano desde matrices pegadas: REEMPLAZADO por la salida versionada (κ 0,960 [0,950; 0,969], 2006-2026).
**Lecturas de campos (H221, exploración `scripts/analisis/funcionarial_explora.py` sobre 3318 fallos 2016-2026):** (i) `an_fecha_entrada` NO es el ingreso a la Corte, es el ingreso a la Secretaría de Jurisprudencia para sumariar (2808/3318 a ≤30 días de la sentencia; el análisis se crea ese mismo día); no sirve para tiempos de decisión. (ii) Capa funcionarial: 7-12 códigos registran ingresos por año, no divididos por secretaría; prefijos según el operador (hipótesis, sin documento de la Corte): SJC = Secretaría de Jurisprudencia, JUR probablemente también, CYC = Copias y Coherencia. CYC casi no registra ni carga voces pero es último modificador en 1437 análisis (exactamente los 1437 con cargo escribiente auxiliar): revisión posterior, no codificación. Regla: quién codificó se lee en el registro de entrada y las voces, nunca en el último modificador. Para la pregunta de la tesis la capa no aporta (personal de Jurisprudencia, no de vocalías); se conserva y se despriorizó. El operador tiene la nómina de personal publicada en transparencia (persona, secretaría, vocalía, cargo), dejada de lado por ahora. (iii) 2013 (tomo 336, no procesado): 202 fallos en SJ, 40 con votos codificados; la codificación de votos NO empieza en 2016, es parcial antes.
**Tabla caso × secretaría (H221):** `scripts/analisis/unir_sjconsulta.py` v0.1 une 2562 casos del corpus con sjconsulta (`casos_sjconsulta.csv`, sin datos de funcionarios; `casos_sjconsulta_funcionarial.csv`, solo local). Primer corte exploratorio por secretaría (fallos completos): Sec. 6 37,1% con ≥1 disidencia (el doble que el resto), Sec. 4 26,5% "según su voto", Sec. 5 3,1% con disidencia. Controlado (H221, `scripts/analisis/secretarias_votacion.py` v0.2, 1296 decisiones de mérito 2016-2026, mismo tamaño de tribunal, chi² con Yates de cada secretaría contra el resto, ~60 comparaciones): resiste la corrección por comparaciones múltiples (p<0,0008) SOLO Sec. 6 con ≥1 disidencia en tribunal de cinco, 72,4% vs 37,6%. Sugestivas (p<0,01, no concluyentes): Sec. 6 más disidencias con cuatro jueces (40,9 vs 26,8) y menos fallos sin mayoría absoluta (5,5 vs 16,5); Sec. 4 más fallos sin mayoría absoluta con cuatro (21,8 vs 11,9); Sec. 1 menos disidencias con cinco. Por juez (mérito): la Sec. 6 es sobre todo Rosatti (35,3% de sus participaciones son disidencias, 2,5-15,5% en otras secretarías; Highton 16,4%); la fragmentación de la 4 y de Originarios es sobre todo Rosenkrantz por su voto (25% y 25,6%); en la 3 disiente Rosenkrantz (21,6%). Lectura: los desacuerdos son de juez × materia, no de la secretaría. Control B177: las 90 disidencias de Rosatti en la Sec. 6 que registra SJ son TOTALES (0 parciales). Pendientes: validar la secretaría contra el trabajo de campo; sumar 2006-2015 cuando termine la descarga.
**Relación con M43:** sjconsulta NO reemplaza la ronda ciega. M43 mide la reproducibilidad del codebook por un humano; sjconsulta mide la concordancia con la clasificación institucional. Puede achicar M43: SJ trae codificación humana para disposición (sentido del pronunciamiento), vía (tipo de recurso) y originaria (competencia), pero no para parte ganadora ni para el gate de mérito tal como lo define el CODEBOOK. Medir antes la concordancia de disposición y vía en 2016-2026 (requiere tabla de equivalencias entre taxonomías). M43 sigue última por la decisión H185.
**Pendientes:** mayo 2023 (el servidor trunca la respuesta en el mismo punto aun por semanas; probar día por día y saltear solo la página que falla, perdiendo como máximo 10 sumarios); verificar que los conjuntos distintos de 2023-2025 son entradas de sumario; recalcular κ con las matrices v0.3 de los once años y medir la tasa de jueces perdidos (B019); analizar la capa funcionarial; bajar 2006-2015 (el buscador declara sumarios 1863-2026; 2013 ya mostró 40/202 con votos) para medir la curva de codificación de votos y validar parcialmente 329-338; repetir la tabla por secretaría solo con decisiones de mérito y por período; respaldo de la llave; validar secretaría, materia, sentido y fechas antes de usarlos en argumentos; 350/5894 valores de `date` que el parser de fecha en castellano no reconoce.
**Estado de verificación:** `confirmado_cuantificado` (votos de titulares 2016-2026; adjudicación con texto completa en 2016, 2017 y 2019); el resto, hipótesis. H230 (medido sobre el disco del operador): el censo empieza en 2017 y no en 2016, año en que SJ cargó los votos de menos de la mitad de los fallos; la cobertura de 2006 a 2014 es de 7,4%; al cache le faltan junio de 2015 y mayo de 2023.
**Referencias cruzadas:** M27/H150 (misma lógica de gold externo de la Secretaría), B111, B177, B178, B019, M43, M67. H221. Sin ID histórico.

### M67 — `mayoria` = voto que ENCABEZA aunque tenga una sola firma: derivar el tamaño del bloque encabezante

**Componente:** parser / derivers (`posiciones`, `voting_pattern`) + CODEBOOK; insumo directo de la tesis.
**Origen:** H221 (cruce con sjconsulta, M66).
**Hallazgo:** en el corpus, "mayoria" es la posición de quien firma sin calificador, es decir el voto que encabeza, aunque lo firme un solo juez. 342_p761 y 342_p1061 firman "Rosenkrantz — Highton (según su voto) — Maqueda (en disidencia) — Lorenzetti (según su voto) — Rosatti (en disidencia)"; 342_p1665, "Rosenkrantz (en disidencia) — Highton (en disidencia) — Maqueda — Lorenzetti (según su voto) — Rosatti (según su voto)". El corpus asigna "mayoria" a un juez y SJ codifica VOTO PROPIO. En 340_p257 todos firman con "(según su voto)", nadie encabeza, y las dos fuentes coinciden. Cada fuente es coherente con su definición; no es bug.
**Por qué importa:** la etiqueta no distingue un voto de cabeza de tres o más firmas de uno unipersonal en un fallo 3-2 sin ninguna razón común, que es el caso de mayoría circunstancial que estudia la tesis.
**Propuesta:** derivar `n_bloque_encabezante` (firmas sin calificador) y una marca de mayoría de fundamentos (bloque encabezante ≥ mayoría absoluta del panel); validar contra los bloques VOTO CONJUNTO / UNANIMIDAD de SJ (M66). Gate 2 H221: no hay variable equivalente en DEUDA ni en el CODEBOOK.
**Medición (H221, desde `posiciones` del corpus, 5703 fallos tipo fallo; tribunal = jueces con posición, mayoría absoluta = n//2+1):** unánimes 3520 (61,7%) · voto de cabeza CON mayoría absoluta 1869 (32,8%) · voto de cabeza SIN mayoría absoluta 298 (5,2%; 207 de mérito) · sin voto de cabeza 8 (340_p257, 347_p43, 347_p1084, 347_p1446, 347_p1527, 348_p113…) · sin posiciones 8. Entre no unánimes, la proporción sin mayoría absoluta va de ~9% (2006) a 34% (2023) y 32% (2024). Cautela: el umbral cambia con el tamaño del tribunal (7 jueces → 4; 4 jueces → 3), así que el salto 2022-2024 puede ser en parte mecánico de la Corte de cuatro; comparar por tamaño de tribunal. Depende de las posiciones del parser (B019 baja el tamaño; B177 no afecta esta clase). Ruido de fechas: hay casos con año anterior a 2006.
**Instrumento:** `scripts/analisis/m67_mayoria_absoluta.py` v0.1 (corpus completo; salida por fallo en `estadisticas/resultados/m67_mayoria_absoluta.csv`) reproduce la medición ad hoc de H221 (298/5703) con la clasificación de `scripts/analisis/secretarias_votacion.py` (importada). Corrección de cifra: sin mayoría absoluta (con cabeza minoritaria o sin cabeza) entre no unánimes = 306/2175 = 14,1% (antes se informó 13,7% contando solo los 298).
**Recómputo (H230, v0.1 sin cambios, parser v45.0; H224 daba 301 sobre la v43.3):** unánimes 3530 · cabeza con mayoría absoluta 1891 · cabeza sin mayoría absoluta 295 (201 de mérito) · sin cabeza 8 · sin posiciones 8; sin mayoría absoluta entre no unánimes **303/2194 = 13,8%**. 62 filas movidas respecto de H221 por B019/B181 (H223) y B180 (b) (H226); altas genuinas a cabeza sin mayoría absoluta 329_p5913, 330_p685, 333_p1464; la alta a sin_cabeza 348_p708 es artefacto (tribunal de 1, B187). `estadisticas/resultados/m67_mayoria_absoluta.csv` re-commiteado.
**Decisiones de definición abiertas (H224, para el operador):** (a) `clasificar` deja al disidente PARCIAL fuera de la cabeza; si se lo cuenta con ella, 18 de los 301 pasan a mayoría absoluta y 2 a unánimes (20 fallos dependen de la regla). (b) Tribunal = jueces que firman: en 2025 hay tribunales de 3 con cabeza de 2 que M67 cuenta con mayoría absoluta y cuyos sumarios el tomo atribuye al voto (348_p389, 348_p1645, "Voto de los jueces Rosatti y Lorenzetti"). (c) B179 (posiciones dentro del voto común) movería 29 fallos de clase.
**Insumo de tesis (H224, superficies sin cerrar, `scripts/diagnostico/H224/`):** sumarios impresos en el tomo (`sumarios_impresos.py`, `u4_escala.py`; la zona `sumario` de zonas.csv no sirve, B190): en los 208 de mérito sin mayoría absoluta, la doctrina de la cabeza se imprime atribuida a su voto ("Voto de los jueces…") en 0 de 2006-2016 (81 fallos con cabeza sin atribución) y en 46 de 2017-2025 (33-67% por año desde 2018; 2025, 2 de 2), más 4 sin año; en el control (cabeza con mayoría absoluta) ≈0-5% hasta 2024. Citas posteriores (`u5_citas.py`): citas a fallos sin mayoría absoluta con aclaración de voto o disidencia 12,8% (control 3,1%); 5,9% si el citado es de tomo ≤339 y 35,5% si es de tomo ≥340. Muestras leídas; limitaciones: formato viejo de sumarios en 329-331, sumario sin atribución puede ser la parte común y no la doctrina propia de la cabeza, contra la base de SJ sin cruzar.
**Decisión del operador (H229) sobre (a):** la disidencia parcial concurre en parte y disiente en parte, y en qué puntos acompaña a la mayoría está en el texto del voto; ninguna regla automática lo saca. "En disidencia parcial" queda como categoría propia en los CSV y M67 se informa de las dos maneras, con el parcial dentro y fuera de la cabeza. Re-medido sobre v45.0 desde `posiciones`: 153 fallos con al menos un disidente parcial (238 posiciones; 87 fallos con uno, 49 con dos, 15 con tres, 2 con cuatro); en 20 la cabeza no llega sola a la mayoría absoluta y sí llega sumando a los parciales. Esos 20 se codifican por lectura si la tesis lo necesita. La cifra de 125 fallos que traía el prompt de H229 no se pudo reproducir. Quedan abiertas (b) y (c).
**Estado de verificación:** `confirmado_cuantificado` (definición leída en 3 testigos de 2019 + 340_p257 de contraste; cardinalidad medida corpus-wide; recomputada H224).
**Estado del fix:** no diseñado (variable nueva, no corrección).
**Referencias cruzadas:** M66, B177, B179, B190, `fragmenta_ratio` (votos.csv). H221, H224. Sin ID histórico.

### B199 — `detectar_paginas.py` sin el catálogo pierde 44 encabezados de página y sale con código 0

**Componente:** `scripts/pipeline/detectar_paginas.py`.
**Origen / fuente del diagnóstico:** H230 (auditoría de solo lectura, replicabilidad desde clon limpio).
**Causa raíz:** el script infiere con el catálogo 44 encabezados de página que abren una sección (B116). Sin catálogo no los infiere y no avisa.
**Diagnóstico / evidencia:** corrido sin el catálogo, el mapa sale con 46.936 filas en lugar de 46.980 y el script termina con código 0. `MAPA.md` marca el catálogo como opcional, y CODEBOOK §12 y el README de Dataverse listan el mapa antes que el catálogo.
**Estado de verificación:** `confirmado_cuantificado` (H230, clon limpio).
**Validador propuesto:** que el script avise o falle cuando falta el catálogo, o que el orquestador compare la cantidad de filas del mapa.
**Estado del fix:** no diseñado. Está ligado a la decisión D7 (instrucciones de reproducción).
**Referencias cruzadas:** B116, M73. H230.

### M72 — El validador de posiciones contra sjconsulta compara 16 fallos contra dos sentencias de SJ que comparten página y no empareja apellidos con guion

**Componente:** validación (`scripts/validacion/kappa_sjconsulta.py`). Es del validador, no del pipeline.
**Origen / fuente del diagnóstico:** H230 (re-corrida de la validación contra sjconsulta sobre la v45.0, sobre el disco del operador).
**Diagnóstico / evidencia:** con la v45.0, `kappa_sjconsulta.py` compara 16 fallos contra dos sentencias distintas de SJ que comparten página, y no reconoce a García Mansilla porque SJ lo escribe con guion. CODEBOOK §9.1 dice que los casos de más de una sentencia por página se excluyen, y el script no lo hace.
**Estado de verificación:** `confirmado_cuantificado` (H230, sobre el disco del operador).
**Estado del fix:** no diseñado. Hay decisión pendiente, D6 (dos reglas del cruce).
**Referencias cruzadas:** M69, M66, B194. H230.

### M73 — Las tres etapas iniciales no corren desde la raíz con las rutas por defecto y ningún documento dice qué versión de Python ni qué librerías hacen falta

**Componente:** replicabilidad (`construir_catalogo.py`, `detectar_paginas.py`, `cruzar_catalogo_y_mapa.py`, README de Dataverse, `MAPA.md`).
**Origen / fuente del diagnóstico:** H230 (auditoría de solo lectura, clon limpio).
**Diagnóstico / evidencia:** las tres etapas upstream fallan desde la raíz del repo sin argumentos (`construir_catalogo.py` llamado así sale con error). Las instrucciones de reproducción del README de Dataverse no corren como están. Ningún documento dice la versión de Python ni que hace falta pandas. La evidencia de H230 corrió con Python 3.13.18 y pandas 3.0.5.
**Estado de verificación:** `confirmado_cuantificado` (H230, clon limpio).
**Estado del fix:** no diseñado. Hay decisión pendiente, D7.
**Referencias cruzadas:** B199, M70. H230.

### M74 — `extraer_caso.py` está citado como herramienta de verificación en tres documentos y git lo ignora

**Componente:** documentación y control de versiones (`.gitignore`, `scripts/diagnostico/extraer_caso.py`).
**Origen / fuente del diagnóstico:** H230.
**Diagnóstico / evidencia:** `.gitignore` línea 42 (`scripts/diagnostico/*`) ignora `scripts/diagnostico/extraer_caso.py`, y tres documentos mandan a verificar con ese script (ver el informe H230). Un tercero que replique no lo tiene. `auditar_fallo.py`, en cambio, está versionado.
**Estado de verificación:** `confirmado_cuantificado` (H230; la línea del `.gitignore` se reprodujo con `git check-ignore`).
**Estado del fix:** no diseñado. Hay decisión pendiente, D8.
**Referencias cruzadas:** M73. H230.

### M75 — Los cuatro `test_*.py` de `scripts/tests` no cargan

**Componente:** `scripts/tests/` (`test_clasificador.py`, `test_construir_catalogo.py`, `test_cruzar_catalogo_y_mapa.py`, `test_detectar_paginas.py`).
**Origen / fuente del diagnóstico:** H230.
**Diagnóstico / evidencia:** desde `scripts/tests` los cuatro archivos no cargan (`test_clasificador.py` importa `csjnv11`). Corridos desde `scripts/pipeline`, 9 tests fallan. Hoy los tests no cubren nada, y lo que protege al pipeline es el golden y los candados.
**Estado de verificación:** `confirmado_cuantificado` (H230, según el informe).
**Estado del fix:** no diseñado. Hay decisión pendiente, D20. M24 (el runner general de tests) habla de dónde vive cada test pero no registra que no carguen.
**Referencias cruzadas:** M24, M36. H230.

### M76 — SJ registra siete fallos con una página distinta de la del corpus y el cruce los pierde

**Componente:** validación (`scripts/validacion/cruce_sjconsulta.py`, llave tomo + página).
**Origen / fuente del diagnóstico:** H230 (medido sobre el disco del operador).
**Diagnóstico / evidencia:** SJ registra con otra página estos siete fallos, 329:3922, 331:1479, 333:1771, 333:2262, 334:769, 334:1064 y 342:1632. La llave tomo + página no los empareja y el cruce los pierde. M66 ya anotaba uno de los siete (342_p1625, SJ 342:1632) y que la llave necesita respaldo.
**Estado de verificación:** `confirmado_cuantificado` (H230, sobre el disco del operador).
**Estado del fix:** no diseñado. Hace falta respaldo de la llave (mismo tomo y fecha, pocas páginas de diferencia).
**Referencias cruzadas:** M66, M72. H230.

### M77 — El tablero de la DEUDA no es completo y tres códigos nombran dos bugs distintos cada uno

**Componente:** `DEUDA_TECNICA.md` (tablero, B077, B078, B079).
**Origen / fuente del diagnóstico:** H230 (`e10`, `e11` y `e12` de la evidencia).
**Diagnóstico / evidencia:** el tablero tiene 63 IDs y el cuerpo tiene 265. Hay 142 entradas sin marca de cierre en el título que no figuran en el tablero. B077, B078 y B079 aparecen cada uno dos veces (líneas 3901 y 4025, 3936 y 4056, 3959 y 4088) y nombran dos bugs distintos.
**Estado de verificación:** `confirmado_cuantificado` (H230).
**Estado del fix:** no diseñado. Hay decisión pendiente, D21 (arquitectura de la BITACORA y la DEUDA).
**Referencias cruzadas:** B077, B078, B079. H230.

### B200 — 330_p563: el dispositivo de seis líneas justas, sin banner, se persiste cortado en «II.» y pierde el punto II

**Componente:** parser (`_barrer`, presupuesto de 6 líneas del chunk).
**Origen / fuente del diagnóstico:** H232, por decisión del operador al cerrar M21. El caso venía declarado fuera de alcance y sin código propio en M21 (Nota H174 y Cierre H181) y figura como residual adjudicado en B141 (falso terminador de oración en el chunk de `_barrer`).
**Causa raíz:** `hipotesis_no_verificada`. Según la Nota H174 de M21, el dispositivo ocupa seis líneas justas, el punto II queda fuera del chunk y no hay banner de por medio. Por eso no lo alcanzan ni el skip de líneas vacías (M21 Fase 1) ni el de `RE_PAGE_HEADER` (M21 Fase 3). Es la clase presupuesto, distinta de la clase banner.
**Diagnóstico / evidencia:** hoy el `por_ello_text` de 330_p563 en `output/parser/csjn_casos_textos.csv` (parser v45.0) termina en "…Con costas (art. 68 del Código Procesal Civil y Comercial de la Nación); II." y el texto del punto II no está. Leído en H232 de la fila. Cardinalidad corpus-wide: no medida. M21 lo dejó en H181 como verificado sin cambios, y no se conoce otro testigo.
**Estado de verificación:** `confirmado_caso_testigo` (la fila de hoy). La causa es `hipotesis_no_verificada`.
**Validador propuesto:** PoC en disco que cuente el presupuesto por contenido o lo suba para este caso. Corpus-wide, buscar `por_ello_text` que terminen en numeral romano para saber si es un caso o una clase. Si cambia algo, re-golden consciente.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M21 (Nota H174 y Cierre H181), B141 (residuales). B188 nombra el mismo caso por otro problema (el header de un voto sin juez de la tabla) y no tiene relación con este. H174, H181, H232.

### M79 — `archivar_deuda_cerrada.py` no tiene modo incremental: al cerrar una entrada suelta, el movimiento y su candado se hacen a mano

**Componente:** documentación (`scripts/auxiliares/archivar_deuda_cerrada.py`, `DEUDA_TECNICA.md`, `DEUDA_CERRADA.md`).
**Origen / fuente del diagnóstico:** H232, al proponer el texto del skill `cierre-sesion-corpus`. El script 0.1 se hizo para la mudanza de H232: lee un inventario que describe un archivo concreto (por sha256 de cada ítem) y se niega a correr si el archivo cambió. El candado prueba esa mudanza y no sirve para una entrada que se cierre después.
**Diagnóstico / evidencia:** desde H232 el cierre de un bug exige mudar la entrada entera a `DEUDA_CERRADA.md` y agregar su línea al Índice de deuda cerrada. El skill de cierre solo puede decir "comprobar con `git diff`", que no demuestra que no se perdió texto ni que el índice lleva a la entrada.
**Estado de verificación:** `confirmado_caso_testigo` (lectura del script 0.1 y del texto del skill en H232).
**Diseño propuesto:** un modo `cerrar CODIGO[@LINEA] --sesion HNNN` que (1) mude la entrada identificada por código y línea (B077 y B078 están duplicados) con el mismo criterio de cadena de bytes, (2) agregue su línea al índice y la entrada al final de las entradas de `DEUDA_CERRADA.md`, y (3) corra el candado sobre el par antes y después (mismo sha256 de la entrada, multiconjunto de líneas conservado salvo la línea del índice, el índice resuelve a un único título). Debería tomar el estado anterior del archivo desde git y no desde un inventario. Para el resumen del encabezado que se reemplaza (convención "reemplazar, no encadenar"), un modo equivalente que lo agregue al comienzo de la sección de resúmenes de `DEUDA_CERRADA.md` con su línea en el índice.
**Validador propuesto:** las pruebas por alteración que se hicieron en H232 (un byte, una línea del archivo vivo, una línea del índice) sobre una copia, y una corrida real sobre el próximo cierre.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** skill `cierre-sesion-corpus` (texto de H232), B200 (se abrió en el mismo ciclo). H232.
