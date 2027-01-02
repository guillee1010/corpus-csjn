<!-- H232:agregado:inicio -->
# Deuda técnica CERRADA

Archivo de la deuda cerrada del proyecto corpus-csjn. Las entradas de este archivo se mudaron desde `DEUDA_TECNICA.md` en la sesión H232, sin cambiar una letra, y conservan el orden relativo que tenían allá. Para encontrar una entrada se busca su código (B131, M21 y similares). `DEUDA_TECNICA.md` tiene un índice de lo mudado, con una línea por entrada.

La regla fue que no quede nada abierto en el cuerpo de la entrada, y que si el residuo se escindió a otro código, la entrada original está cerrada. El criterio aplicado a cada entrada está en `_meta/deuda/inventario_deuda.csv`. La mudanza la hizo `scripts/auxiliares/archivar_deuda_cerrada.py`, que también demuestra con su modo `verificar` que no se perdió ningún byte.
<!-- H232:agregado:fin -->

<!-- H233:agregado:inicio -->
**Cambios de H233.** El índice de este archivo estaba hasta H232 en `DEUDA_TECNICA.md` y ahora está acá abajo. Su texto dice "este archivo" porque se escribió allá. Tres entradas cambiaron de código porque compartían número con otra. Son B201 (antes B077), B202 (antes B078) y B203 (antes B079), y la tabla completa está en `deuda/README.md`. Al final de las entradas se agregaron, sin cambios, las 25 que el triage de H233 dio por cerradas o descartadas. Al final del archivo están las secciones que `DEUDA_TECNICA.md` tenía escritas a mano hasta H232. La deuda abierta vive desde H233 en `deuda/`, un archivo por código.
<!-- H233:agregado:fin -->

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
- B201 (antes B077, H066 a H068) — Quiebres de línea con guión rompen detección de outcomes — APLICADO H066 · cierre H066 · DEUDA_CERRADA.md
- B202 (antes B078, H066 a H068) — RE_ACORDADA_4 no captura "art. N de la acordada 4/2007" — APLICADO H066 · cierre H066 · DEUDA_CERRADA.md
- B203 (antes B079, H066 a H068) — MERIT_OUTCOMES incompleto en classify_outcome — CERRADO H067 · cierre H067 · DEUDA_CERRADA.md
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
<!-- deuda:cierres-desde-H233:inicio -->
**Entradas cerradas desde H233**

Las primeras 25 salen del triage de H233. Las que siguen las agrega `generar_tablero_deuda.py cerrar`, una por cierre.

- B009 — `pagina_no_en_mapa` tomos 331-334 (Fase 2 de §3.6.e) · cierre H233 (población vacía) · DEUDA_CERRADA.md
- B011 — Bug catalográfico `344_p344` (caso aislado) · cierre H233 (no se reproduce) · DEUDA_CERRADA.md
- B014 — `find_case_name` retrocede y captura citas del dictamen previo (fallback Fix 1) · cierre H218 (duplicada de B172) · DEUDA_CERRADA.md
- B033 — `cargar_localizados` no filtra `ultimo_del_tomo_sin_fin` · cierre H233 (población vacía) · DEUDA_CERRADA.md
- B037 — `dictamen_presente == '0'` (string) en `sumario_con_link` · descarte H088 (no es bug) · DEUDA_CERRADA.md
- M04 — Convención: snapshots cubren todo archivo modificable · cierre H012 (convención adoptada) · DEUDA_CERRADA.md
- M15 — Validar un patch del parser es A/B sobre texto idéntico, no contra la columna de producción · cierre H093 (regla vigente, no es deuda) · DEUDA_CERRADA.md
- B054 — Epílogo post-firma no tipificado (catch_all) · cierre H184 (lado parser) · DEUDA_CERRADA.md
- B055 — Firma multilinea truncada (nombre partido por salto de línea) · cierre H042 · DEUDA_CERRADA.md
- B065 — Validación cruzada firma↔votos (calificador sin bloque) · cierre H226 (lo implementa M68) · DEUDA_CERRADA.md
- B069 — detectar_fin_real Pista 1 trunca por tokens comunes · cierre H046 · DEUDA_CERRADA.md
- A001 — Firma depende de dispositivo (hallazgo arquitectónico) · cierre H047 · DEUDA_CERRADA.md
- B070 — Pista 1 forward matchea en texto corriente del caso actual · cierre H048 · DEUDA_CERRADA.md
- B071 — Pista 1 no matchea carátulas ALL CAPS sin tildes · cierre H048 · DEUDA_CERRADA.md
- B072 — Conjueces faltantes en JUECES_CONOCIDOS · cierre H049 · DEUDA_CERRADA.md
- B073 — Interacción detectar_fin_real ↔ refinar_inicio_por_titulo · cierre H049 (sin fix) · DEUDA_CERRADA.md
- B074 — Guarda posicional en búsqueda de firma (superposición de bloques) · cierre H050 · DEUDA_CERRADA.md
- B075 — Hornos "Roberto Enrique" (conjuez no reconocido) · cierre H228 · DEUDA_CERRADA.md
- B076 — Firma espuria en sumarios: Pasada 1 no sectoriza heurísticas · cierre H057 · DEUDA_CERRADA.md
- B077 — Fronteras de caso absorben acordadas/discursos/índice · cierre H058 y H059 · DEUDA_CERRADA.md
- B079 — Arquitectura editorial: subtipos de índice y parser separado · cierre H061 · DEUDA_CERRADA.md
- B080 — RE_280_ABREVIADO (CPCCN, C.P.C.C.N.) — POC REVERTIDO H067 · descarte H067 (PoC revertido) · DEUDA_CERRADA.md
- B082 — classify_outcome corre sobre bloque completo incluyendo disidencias — FIX PARCIAL H070 · cierre H070 (residuo en M10) · DEUDA_CERRADA.md
- B086 — Fórmulas dispositivas alternativas — FIX PARCIAL H072 · cierre H072 (residuo en B090) · DEUDA_CERRADA.md
- M22 — `reenvía` desde el dispositivo (validable contra el gold) · cierre sin dato de sesión (residuo en B130) · DEUDA_CERRADA.md
- M77 — El tablero de la DEUDA no es completo y tres códigos nombran dos bugs distintos cada uno — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- M79 — `archivar_deuda_cerrada.py` no tiene modo incremental: al cerrar una entrada suelta, el movimiento y su candado se hacen a mano — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- B016 — `RE_APERTURA` variante "partido en dos líneas" — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- B038 — `fallo_cruza_archivos` produce bloques gigantescos (residual) — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- B125 — t345: `por_ello_text` vacío en CSV donde la reconstrucción SÍ extrae dispositivo — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- M06 — Verificación de la gramática del epílogo sobre el corpus completo — CERRADO H233 · cierre H233 · DEUDA_CERRADA.md
- M72 — El validador de posiciones contra sjconsulta compara 16 fallos contra dos sentencias de SJ que comparten página y no empareja apellidos con guion — CERRADO H235 · cierre H235 · DEUDA_CERRADA.md
- B199 — `detectar_paginas.py` sin el catálogo pierde 44 encabezados de página y sale con código 0 — CERRADO H236 · cierre H236 · DEUDA_CERRADA.md
- M73 — Las tres etapas iniciales no corren desde la raíz con las rutas por defecto y ningún documento dice qué versión de Python ni qué librerías hacen falta — CERRADO H236 · cierre H236 · DEUDA_CERRADA.md
- M70 — El manifest sella los `.md` del corpus, `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv` con fin de línea de Windows y el repo los guarda con fin de línea Unix — CERRADO H237 · cierre H237 · DEUDA_CERRADA.md
- M36 — Frontera del harness de regresión: los derivers no tienen golden — CERRADO H238 · cierre H238 · DEUDA_CERRADA.md
- M74 — `extraer_caso.py` está citado como herramienta de verificación en tres documentos y git lo ignora — CERRADO H239 · cierre H239 · DEUDA_CERRADA.md
- M51 — Orquestador: exclusiones de corpus-drift como DATO (`_meta/corpus_exclusiones.csv`) — DESCARTADO H239 · descarte H239 · DEUDA_CERRADA.md
- B208 — El parser saltea un tomo que falla y escribe un dataset parcial con código de salida 0 — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B209 — El inicio del fallo se ancla después de su propia apertura cuando la carátula impresa no coincide con el índice — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B164 — 347_p109: bloque con comentario DOCTRINAL parseado como fallo (outcome fabricado de narración) — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B207 — Fallos impresos que el parser corta antes de tiempo y clasifica como sumario — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B196 — Voto o disidencia que queda fuera del bloque, detrás de la firma del fallo — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B206 — Un fallo cuyo comienzo cae en una página donde termina el anterior toma una firma ajena — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B090 — Tier 5: fallback para sin_dispositivo con dispositivo embebido — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B188 — `detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B211 — El dispositivo numerado se lee solo hasta su primer punto y el outcome no ve los siguientes — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B213 — "Resultando inoficioso que dictamine el señor Procurador General" se clasificaba como abstracto — CERRADO H244 · cierre H244 · DEUDA_CERRADA.md
- B210 — `texto_voto` guarda los primeros 5.000 caracteres y `extraer_normas` pierde las normas citadas después en el voto — CERRADO H246 · cierre H246 · DEUDA_CERRADA.md
- B215 — El dispositivo numerado se corta en el punto 1 cuando ese punto solo admite el recurso — CERRADO H248 · cierre H248 · DEUDA_CERRADA.md
- B134 — `clasificador_admision`: originarias leak a `inadmite` por precedencia de cascada — CERRADO H250 · cierre H250 · DEUDA_CERRADA.md
- B163 — 334_p109: dictamen genuino zonificado como `sumario` (título no línea-inicial en el OCR) — CERRADO H251 · cierre H251 · DEUDA_CERRADA.md
- B216 — Fórmulas de decisión que classify_outcome no lee en dispositivos numerados — CERRADO H251 · cierre H251 · DEUDA_CERRADA.md
- B025 — Falsos `unanime` — CERRADO H252 · cierre H252 · DEUDA_CERRADA.md
- B169 — Zona firma FALSA POSITIVA de PROSA densa en nombres: sobrevive los guards B148 y c′ la consume (3 costos aceptados del fix B166 (c)) — CERRADO H252 · cierre H252 · DEUDA_CERRADA.md
- B170 — `detectar_votos_disidencias` FP: cita de precedente «disidencia de los señores jueces…» wrapeada a inicio de línea dispara header → `inicio_votos_indiv` espurio — CERRADO H254 · cierre H254 · DEUDA_CERRADA.md
- B161 — Dictamen genuino como NOTA AL PIE intercalado: la nota nunca cierra y engulle el fallo (clase A de B159) — CERRADO H254 · cierre H254 · DEUDA_CERRADA.md
- B168 — Colector de firma traga el VOTO entero: header de voto invisible → firma_raw inflada, n_jueces con duplicados, posiciones PISADAS — CERRADO H254 · cierre H254 · DEUDA_CERRADA.md
- B155 — Bleed de epílogo dentro de `firma_raw` (~157 casos) — CERRADO H267 · cierre H267 · DEUDA_CERRADA.md
- B021 — `detectar_fin_real` corta corto en último del tomo — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B023 — Fin del dictamen pisa el FALLO DE LA CORTE — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B024 — Sumarios editoriales no segmentados contaminan `wc_mayoria` — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B044 — Apertura espuria de span voto sobre header de voto arrastrado del previo — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B048 — `detectar_fin_real` tiene dos modos de falla independientes — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B057 — Dictamen consume "FALLO DE LA CORTE SUPREMA" y cuerpo de mayoría cae en catch_all — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B061 — RE_DISID_HDR / RE_VOTO_HDR no matchean headers multi-línea — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B097 — Voto de Argibay cortado en display (zona voto mal delimitada) — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- M17 — Revalidar validaciones de cola previas sobre tomos con volúmenes solapados — CERRADO H271 · cierre H271 · DEUDA_CERRADA.md
- B050 — `detectar_firma_mayoria` puede absorber líneas del epílogo — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B053 — Parser reimplementa lógica de segmentación del auditor — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B040 — Auditor emite spans de fallos previos arrastrados — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B049 — Detector de carátula del auditor falla en carátulas partidas — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B051 — Último voto/disidencia extendido hasta el fin del bloque absorbe epílogo — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B052 — `detectar_caratula` del auditor: carátula partida entre catch_all y span carátula — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- B056 — Apertura de mayoría no detectada cuando hay residuo antes de "FALLO DE LA CORTE SUPREMA" — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- VIS001 — Clasificación robusta de catch_all_inicio en auditar_fallo — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- VIS002 — Tipificación de epílogo como span propio en auditar_fallo — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- VIS003 — Soporte de rango en --pagina de auditar_fallo — DESCARTADO H271 · descarte H271 · DEUDA_CERRADA.md
- M75 — Los cuatro `test_*.py` de `scripts/tests` no cargan — CERRADO H272 · cierre H272 · DEUDA_CERRADA.md
- B229 — La verificación del sello no ve un archivo canónico nuevo — CERRADO H310 · cierre H310 · DEUDA_CERRADA.md
- B221 — Originarias que deciden la demanda con disposicion no_fondo — CERRADO H312 · cierre H312 · DEUDA_CERRADA.md
- M94 — La app de consulta carga las tablas enteras en memoria; pasar a consultas con DuckDB sobre los mismos CSV — DESCARTADO H322 · descarte H322 · DEUDA_CERRADA.md
<!-- deuda:cierres-desde-H233:fin -->

### B001 — Bug `pg_fin + 1` del cruzador

**Componente:** cruzador.
**Fix aplicado:** 2026-05-09, una línea en `cruzar_catalogo_y_mapa.py`
línea 235. Disolvió bloques inflados de ~32 líneas en 5.695/5.695 pares
consecutivos.
**Referencias:** PIPELINE §3.6.a. XXI-e del forense. ID histórico: no
tenía letra propia en el documento del 2/5 (era el bug del +1 que
DEUDA_TECNICA original no había identificado todavía).

### B002 — `fallo_cruza_archivos` calibración (efecto colateral §3.6.a)

**Componente:** cruzador.
**Fix:** disuelto como efecto colateral de B001. 27 casos pre-fix → 20
post-fix. Los 7 casos que salieron eran falsos positivos predichos.
Cierre 2026-05-09.
**Referencias:** PIPELINE §3.6.d. XXI-b del forense. ID histórico: era
**Bug B** del documento del 2/5.

### B003 — Hojas complementarias tomos 331-334 (Fase 1)

**Componente:** cruzador.
**Fix aplicado:** 2026-05-09, post §3.6.a. 39 casos `pagina_fin_no_en_mapa`
reasignados (32 → `ok_pg_fin_redirigida`, 7 → `ok_cortado_en_indice`).
Fase 2 sigue abierta para los 43 `pagina_no_en_mapa` simétricos (= B009).
**Referencias:** PIPELINE §3.6.e. ID histórico: era **Bug C** del
documento del 2/5 (39 casos `pagina_fin_no_en_mapa` que se pensaban
resueltos por catálogo v15; en realidad se resolvieron acá).

### B004 — Último fallo del tomo arrastra aparato editorial

**Componente:** cruzador.
**Fix aplicado:** 2/5/2026, `cruzar_catalogo_y_mapa.py` usa
`linea_fin = linea_inicio_indice_nombres - 1` cuando se pasa
`secciones_indices_v14.csv`. Status nuevo: `ok_cortado_en_indice`. 19
casos cubiertos, uno por tomo.
**Referencias:** PIPELINE §3.6.e (mismo dominio). BITACORA H005-H008. ID
histórico: era **Bug D** del documento del 2/5.

### B005 — `RE_APERTURA` estricto doble espacio (parcial)

**Componente:** parser.
**Fix aplicado:** 2026-05-09, `parser.py` línea 57. `RE_APERTURA` cambió
de espaciado literal a `\s+` libre. 17 de 18 casos capturados (16 pasaron
de `ok_sin_marcador_apertura` a `ok`, 1 de `fallo_cruza_archivos_sin_marcador`
a `fallo_cruza_archivos`). El caso 18 (`343_p646`) tiene patrón editorial
irregular distinto, queda como B016.
**Referencias:** PIPELINE §4.6.j. XXI-g del forense (variante 1 de 3 — las
otras dos variantes "pegado" y "partido en 2 líneas" siguen vivas como B015,
B016). Sin ID histórico.

### B007 — `ok_sin_marcador_apertura` reclasificado (descriptivo)

**Componente:** parser.
**Estado:** no era bug, era información descriptiva contaminada. 185 →
347 casos post §3.6.a. Validación caso-a-caso confirmó cero regresiones
(151/163 con `wc_pre > wc_post`, 11 igual, 1 mejora). Reclasificado como
fenómeno editorial real del corpus.
**Referencias:** PIPELINE §4.6.h. Sin equivalente en XXI. Sin ID histórico.

### B008 — Fix 1: V1 como fuente primaria de `case_name_cuerpo`

**Componente:** parser.
**Fix aplicado:** commit `2adda06`. V1 como fuente primaria + columna
shadow `case_name_cuerpo_legacy` para comparación. Cubre el ~67% del
corpus donde V1 acierta. El 33% restante cae al fallback de `find_case_name`
(viejo comportamiento, sigue con bug — **ver B172**; la referencia
original a «B011» era ERRÓNEA: B011 es el bug catalográfico de
`344_p344`, sin relación. Corregido H214, con la magnitud medida).
**Referencias:** PIPELINE §4.4.i. XXI-a del forense (XXI decía "no aplicado"
porque XXI fue del 3-4/5 y el commit posterior).

### B013 — Bug XII: cascada del dispositivo por falso positivo

**Componente:** parser.
**Fix aplicado:** en dos fases:
  - **H035:** búsqueda anclada con cascada apertura_rel → dictamen_end+1 → 0
    (302 prematuros). 0 regresiones.
  - **H038:** forward con validación de firma (279 post-apertura). 0 regresiones.
**Referencias:** XXI-c. BITACORA H035, H036, H038.

### B029 — `collect_firma_lines` con `max_lines=40` (resuelto por B055)

**Componente:** parser.
**Cerrado:** H062 (auditoría). El fix B055 (H042, commit `e258f66`) eliminó
`max_lines=40`. Firma actual: `def collect_firma_lines(bloque, idx_start,
max_lines=None)` (parser.py línea 499). Con `max_lines=None`, el techo es
`len(bloque)`. El mecanismo descrito ya no opera.
**Referencias:** XXI-l.

### B030 — `detectar_fin_real` excluye solo primeras 5 líneas (= B018)

**Componente:** parser.
**Cerrado:** H062 (auditoría). Redundante con B018 (ya anotado en el propio
texto). La búsqueda atrás de Pista 1 fue eliminada en H046 (B069). El
mecanismo de B030 ya no existe.
**Referencias:** XXI-m. F013. B018.

### B039 — Tomos antiguos sin `marcador_apertura_siguiente` (descriptivo)

**Componente:** parser (descriptivo).
**Cerrado:** H062. No era bug, era información descriptiva sobre el corpus.
**Referencias:** PIPELINE §4.6.i.

### B046 — Casos desaparecidos por bloque vacío en cruzador (no manifestado)

**Componente:** cruzador.
**Cerrado:** H062 (auditoría). La hipótesis de bloque vacío por páginas
compartidas nunca tuvo testigo empírico. Los 43 faltantes catálogo-parser
se explicaban por B009, y Fase F los resolvió. Deduplicación del catalogador
previene el mecanismo en la práctica. Queda como nota arquitectónica.
**Referencias:** H025, H026, H029.

### B060 — Pista 2 de `detectar_fin_real` matchea firmas como sumarios

**Componente:** parser.
**Fix aplicado:** 2026-05-18 (H040). `linea_es_header_sumario_guardado` con
exclusión de firmas, calificadores, headers de página, marcadores de apertura.
32 mejoras, 0 regresiones.
**Referencias:** H040.

### B100 — `FUERA_DE_TERMINO` falso positivo en reposiciones contra resolución de la Corte — CERRADO H093

**Componente:** parser (`clasificar_causa_inadmisibilidad`, campo `causa_inadmisibilidad` de H092).
**Origen / fuente del diagnóstico:** H093, validando la cola de `causa_inadmisibilidad` contra `.md` reales (pendiente que H092 dejó abierto). Gatillo: H092 reportó la cola como «4 validadas» con conteos del PISO del PoC (`sub_gate.py` lee `considerando_text` truncado a 2000 → FUERA 10), pero **producción emitía 12** (corre sobre texto completo). Los 2 hits faltantes (341_p2027, 344_p249) tienen el `extempor` pasado el char 2000 — parte de los 14 «delta» de toda la cola que H092 nunca eyeballeó.
**Causa raíz:** `RE_CAUSA_FUERA_TERMINO` matchea «recurso … extemporáneo / fuera de plazo» sin distinguir si el recurso tardío es **el que la Corte decide** o uno del **antecedente narrado**. En las reposiciones contra una resolución de la Corte, el `extempor` describe la queja previa rechazada por extemporánea; el holding presente es «se desestima la reposición» (resoluciones de la Corte no susceptibles de recurso, Fallos 316:1706). `extempor` del antecedente → FUERA es FP.
**Diagnóstico / evidencia:** 12 FUERA validados a mano sobre `.md` completos = **10 TP / 2 FP**. TP: 330_p2574, 339_p180, 339_p1171, 340_p902, 341_p552, 342_p1548, 343_p1388, 344_p249, 341_p2027 (TP por considerando subsidiario «la presentación directa ha sido deducida en forma extemporánea», art. 282), 344_p1785. FP: 329_p5138, 329_p5316. Discriminador validado 11/12 (el 12º, 344_p1785, cerrado con `extraer_caso.py` sobre el vol 2): FUERA correcto cuando el recurso/queja PRESENTE es el tardío; FP cuando el `extempor` califica un recurso del antecedente. Sub-hallazgo: el truncado a 2000 no solo esconde hits, **da vuelta veredictos** (341_p2027 parecía FP leído truncado, es TP completo) → M15.
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H093):** nuevo `RE_CAUSA_FUERA_TERMINO_EXCL_DISP` anclado al `por_ello` (dispositivo: «(se) desestima/rechaza/no ha lugar a (la) reposición/revocatoria/aclaratoria»), inmune al truncado del considerando; condición extra en el bloque FUERA de `clasificar_causa_inadmisibilidad`. Efecto: 2 casos `FUERA_DE_TERMINO`→`INADMISIBLE_SIN_CAUSAL_EXPLICITA` (residual honesto; FUERA 12→10, SIN_CAUSAL 441→443). Validación: PoC `scripts/diagnostico/H093/poc_excl_reposicion.py` (drop 2 / keep 10, 0 TP falso-excluido, barrido del universo = solo 2 afectables); A/B old↔new sobre texto idéntico = 2 diffs exactos; check_regresion column-aware [FAIL] con exactamente fila 871/897 col `causa_inadmisibilidad`, votos/zonas/editorial [OK]; re-golden consciente. parser v18.11→18.12, commit 7bcac83.
**Pendiente relacionado:** el resto de la cola (SENTENCIA_DEFINITIVA 44, FUNDAMENTACION 12, DEPOSITO 4) NO está eyeball-validado a fondo (solo spot-check 348_p494 = TP; los delta nunca mirados). Posible causal nueva RESOLUCION_NO_RECURRIBLE para las 26 reposiciones-desestimadas del universo gate-genérico (hoy 22 en SIN_CAUSAL, 1 en DEPOSITO_PREVIO —posible mislabel a revisar—, 1 en `""`, 2 eran las FUERA corregidas).
**Referencias cruzadas:** H092 (causa_inadmisibilidad), H093. M15. Sin ID histórico.

### B101 — `FALTA_SENTENCIA_DEFINITIVA` falso positivo en outcome `otro` (match en dictamen/antecedente, no holding) — CERRADO H094

**Componente:** parser (`clasificar_causa_inadmisibilidad`, campo `causa_inadmisibilidad` de H092).
**Origen / fuente del diagnóstico:** H094, validando los 12 «delta» de la cola contra `.md` reales (continuación de H093/B100). Único FP de los 12: 334_p419.
**Causa raíz:** las 3 causales de cola (SENTENCIA_DEFINITIVA, FUNDAMENTACION, DEPOSITO) se chequeaban ANTES del guard `outcome == "otro" → ""`, mientras que FUERA_DE_TERMINO ya exigía `outcome in OUTCOMES_GATE_GENERICO`. Para outcome `otro` (el parser no determinó dispositivo de gate) el regex matcheaba la frase «no constituye sentencia definitiva» citada en la resolución denegatoria de la Cámara y en el dictamen del Defensor Oficial — antecedente/dictamen, no el holding. En 334_p419 la Corte declaró la NULIDAD de la sentencia de grado y reenvió (favorable): afirmar inadmisibilidad por falta de sentencia definitiva es FP.
**Diagnóstico / evidencia:** 334_p419 validado sobre el bloque exacto del parser (`extraer_caso.py` v2.0, LibroVol334.1 líneas 16342-16676): 2 matches del regex, ambos en antecedente/dictamen; dispositivo real «se declara la nulidad» posterior a ambos. Universo afectable = 1 fila (único hit de cola con outcome fuera de gate-genérico).
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H094):** las 4 causales de cola (las 3 + FUERA) gateadas bajo `if outcome in OUTCOMES_GATE_GENERICO:` (FUERA pierde su condición inline, ahora la hereda del bloque). Para `otro` no se afirma causal. PoC `scripts/diagnostico/H094/poc_cola_gate.py` (dirección = 1 fila). A/B old↔new sobre texto idéntico (M15) = exactamente 1 fila (334_p419: FALTA_SENTENCIA_DEFINITIVA → ""); re-golden consciente, check_regresion [CLEAN] 4/4. parser v18.12→18.13. Conteo: FALTA_SENTENCIA_DEFINITIVA 44→43, (vacío) 4632→4633.
**Referencias cruzadas:** H092 (causa_inadmisibilidad), H093/B100 (mismo discriminador holding-vs-antecedente). M15. Sin ID histórico.

### B102 — `extraer_caso.py` ancla en el volumen equivocado en tomos con volúmenes solapados — CERRADO H094

**Componente:** diagnóstico (`scripts/diagnostico/extraer_caso.py`, herramienta no ligada a sesión).
**Origen / fuente del diagnóstico:** H094, validando 338_p830 (ACUMAR/Mendoza). La herramienta daba 0 matches del regex y aparentaba un «label fantasma» (el CSV etiquetaba FALTA_SENTENCIA_DEFINITIVA pero el texto extraído no lo soportaba).
**Causa raíz:** `extraer_caso.py` <v2.0 resolvía el `.md` por `glob(LibroVol{tomo}*.md)` + primer match del ancla de 80 chars del considerando. En tomos partidos en volúmenes solapados (p.ej. 338.1/338.2) con fallos hermanos de considerando casi idéntico (los Mendoza de ejecución), el ancla matcheaba primero en el volumen equivocado y extraía OTRO caso. El `source_file` real de 338_p830 es LibroVol338.2.md; la herramienta leía 338.1.
**Diagnóstico / evidencia:** comparación `source_file` (CSV) vs volumen leído por v1.01 sobre los 12 delta = solo 338_p830 desalineado (los otros 11 leyeron bien). Re-validado en 338.2 (bloque del parser): el holding está presente («la prohibición… no constituye la sentencia definitiva que exige el art. 14») → 338_p830 es TP, nunca fue FP.
**Estado de verificación:** `confirmado_caso_testigo`.
**Fix aplicado (H094):** `extraer_caso.py` v1.01→v2.0. Sin `--md`: resuelve el volumen por `source_file` del CSV y extrae el bloque por rango de líneas `[linea_inicio, linea_fin_real]` reusando `construir_bloque_desde_localizacion` del parser (reproduce el bloque exacto que clasifica el parser, 0-indexado, lfr inclusive). `--md` queda como override (anclaje por texto, modo ≤v1.01); fallback a glob+ancla solo si la fila no trae source_file/líneas, con `[WARN]`; sanity check que avisa si el ancla del CSV no aparece en el bloque. Diagnóstico, no toca pipeline/golden.
**Referencias cruzadas:** H093 (creación de extraer_caso.py), H094. M17. Sin ID histórico.

### B103 — `DEPOSITO_PREVIO` falso positivo en revocatorias contra una resolución previa de la Corte — CERRADO H096

**Componente:** parser (`clasificar_causa_inadmisibilidad`, bloque DEPOSITO).
**Origen / fuente del diagnóstico:** H095, triage de los hits VISIBLE de la cola (DEPOSITO: 3 VISIBLE = 1 TP + 2 FP). El prompt de H094 anticipaba «1 posible mislabel»; son 2.
**Causa raíz:** mismo discriminador holding-vs-antecedente que B100/B101, pero el bloque DEPOSITO no tiene guard. En `330_p1025` y `343_p166` la frase del depósito describe una resolución ANTERIOR de la Corte («la resolución de fs. X, que desestimó la queja en razón de no haberse efectuado el depósito»); lo que el fallo decide es una revocatoria/planteo contra esa resolución, rechazada por el mérito del depósito (acordada 47/91 / ley 23.898), no un gate de depósito sobre el recurso decidido.
**Diagnóstico / evidencia:** `330_p1025` por_ello = desestima el recurso de revocatoria interpuesto contra la resolución de fs. 46; `343_p166` por_ello = desestima el planteo de fs. 68/70, estese a lo resuelto a fs. 62. `340_p225` = TP (holding desestima la queja por no acreditar el depósito tras intimación). Universo afectable = 2 filas.
**Estado de verificación:** `confirmado_cuantificado`.
**Estado del fix:** aplicado (H096). NO lo absorbe `RESOLUCION_NO_RECURRIBLE` (H095): estos 2 se rechazan por el mérito del depósito, no por irrecurribilidad — su considerando no enuncia la doctrina 316:1706. Fix correcto = guard en el bloque DEPOSITO, de nivel considerando (más amplio que el de B100: `343_p166` dice «planteo», no «revocatoria»; el discriminador robusto es «la resolución de fs. X que desestimó … en razón de no haberse efectuado el depósito»). Resultado esperado: 2 casos DEPOSITO_PREVIO → INADMISIBLE_SIN_CAUSAL_EXPLICITA (DEPOSITO 4→2).
**Referencias cruzadas:** H093/B100, H094/B101 (mismo discriminador). H095. Sin ID histórico.
**Fix aplicado (H096):** `RE_CAUSA_DEPOSITO_EXCL` (anclado al considerando `co`, inmune al truncado) sumado como `and not RE_CAUSA_DEPOSITO_EXCL.search(co)` a la condición del bloque DEPOSITO. PoC `scripts/diagnostico/H096/poc_b103_guard_deposito.py`: (1) A/B OLD↔NEW sobre texto idéntico = 2 flips exactos (330_p1025, 343_p166), universo de cambios ⊆ DEPOSITO del golden (el guard solo saca, nunca agrega); (2) capa anti-M15 que reconstruye el bloque completo del `.md` por `source_file` + `[linea_inicio, linea_fin_real]` (reusa `construir_bloque_desde_localizacion`) y exige EXCL solo en los 2 FP — `348_p805` (TP con considerando truncado a 2000 en el CSV) da `EXCL_full=False`, no se flipea. Hallazgo metodológico: correr la función sobre el `considerando_text` del CSV NO reproduce el golden para causales con ancla pasada el corte (p.ej. 329_p440 REMITE_DICTAMEN) → el A/B es OLD↔NEW sobre el mismo texto, el delta-conteos se deriva del golden. check_regresion [FAIL] solo esas 2 celdas de `casos` (verificado por `git diff`: 2 filas, resto byte-idéntico), votos/zonas/editorial [OK]; re-golden consciente (csjn_casos sha256 8d6360599442). parser v18.14→18.15 (DEPOSITO_PREVIO 4→2, INADMISIBLE_SIN_CAUSAL_EXPLICITA 413→415; gate total sin cambio 1036).

### B107 — Cascada de `outcome` mal-clasifica negación y «excepción de incompetencia» — CERRADO H103

**Componente:** parser (`OUTCOME_PATTERNS_DISPOSITIVO`, cascada primer-match-gana).
**Origen / fuente del diagnóstico:** H098 (codificación ciega del Marco A, M19).
**Causa raíz:** la cascada matchea «hacer lugar» por substring dentro de «no hacer lugar al recurso» (negación) y dentro de «hacer lugar a la excepción de incompetencia» (decisión de competencia), devolviendo `hace_lugar` donde la semántica es `rechaza` y `competencia` respectivamente.
**Diagnóstico / evidencia:** casos testigo 348_p61 (Piumato c/ Guerrero, «no hacer lugar al recurso» → semántica rechaza) y 329_p53 («Hacer lugar a la excepción de incompetencia» → semántica competencia). En la codificación se asignó la semántica y se anotó la divergencia con la cascada.
**Estado de verificación:** `confirmado_caso_testigo` (2 casos; sin recall).
**Validador propuesto:** guard de negación («no hacer lugar») y de «excepción de incompetencia» antes del match de `hace_lugar`; PoC A/B sobre texto idéntico; medir incidencia sobre el corpus antes de aplicar.
**Fix aplicado (H103):** dos guards en `classify_outcome` (parser v18.15→18.16). (1) `RE_B107_NEG_HACER_LUGAR` enmascara el span «no (se) hace(r) lugar» antes de la cascada → la negación no dispara `hace_lugar`; el dispositivo real lo resuelve la cascada sobre el texto enmascarado (un «hacer lugar a X» NO negado sobrevive, así los dispositivos mixtos siguen bien), y la negación pura sin otro verbo cae a `rechaza` como base DÉBIL (el 280/ac4 del considerando aún puede ganar en Paso 3 — evita pisar `inadmisible_acordada_4`). (2) `RE_B107_LUGAR_EXCEP_INCOMP`, escopado a la frase exacta, routea «hacer/se hace lugar a la excepción de incompetencia» → `competencia` antes del match de `hace_lugar`. PoC A/B (`poc_b107_v2.py`); check_regresion [FAIL] solo 29 celdas de `outcome` + `is_merit_decision` derivado, votos denormalizado, zonas/editorial [OK]; re-golden consciente, [CLEAN]. Transiciones: `hace_lugar`→`rechaza` 21 / `competencia` 4 / `desestima` 2 / `revoca` 1 (329_p1399, otorgamiento mixto); `otro`→`rechaza` 1 (329_p1669); `originaria`→`competencia` 1 (331_p1302). Conteos: hace_lugar 1367→1340, rechaza 216→237, competencia 603→608, desestima 541→543, revoca 340→341, otro 688→687, originaria 166→165. Nota M15: el A/B sobre la columna `por_ello_text` truncada a 300 sobre-predijo 1 caso mixto que el parser resolvió bien sobre texto completo (29 reales, no 30).
**Estado del fix:** aplicado (CERRADO H103, commit propio).
**Referencias cruzadas:** H098, H103. M19. B091. Sin ID histórico.

### B108 — `competencia` (incompetencia originaria) cae a `outcome=otro` — CERRADO H104

**Componente:** parser (`classify_outcome` / cascada de dispositivo).
**Origen / fuente del diagnóstico:** H100 (titular M19).
**Causa raíz:** la cascada no reconoce los dispositivos de incompetencia originaria («declárase incompetente», «ajena a la competencia originaria», «no corresponde a la competencia originaria») y los buckea en `otro`.
**Diagnóstico / evidencia:** de los 26 `otro` evaluables del Marco A, 21 son `competencia` por lectura ciega; precision `otro` 14,8%, recall `competencia` 65,5%. Casos: 329_p1917, 329_p2911, 329_p3834, 329_p4342, 329_p5336, 329_p5670, 330_p610, 330_p619, 331_p194, 332_p1029, 332_p548, 339_p506, 340_p397, 340_p822, 341_p1338, 343_p1319, 347_p833, 348_p1576 (+ 330_p3777 originaria, 348_p92 hace_lugar).
**Estado de verificación:** `confirmado_cuantificado` (Marco A; recall corpus por medir).
**Validador propuesto:** patrones de incompetencia originaria en `classify_outcome`; PoC A/B sobre texto idéntico; medir incidencia y cascada sobre `is_originaria`.
**Fix aplicado — CORE (H103):** patrón nuevo en `classify_outcome`, zona fallback (solo rescata de `otro`; parser v18.16→18.17): `declara(r|se)? (la )?incompetencia` | `(es )?ajena a (su|la) competencia originaria` | `no corresponde a (su|la) competencia originaria` → `competencia`. Cubre la Corte DECLINANDO competencia originaria (el adjetivo «incompetente» ya estaba; faltaba el sustantivo «incompetencia» y las formas «ajena a»/«no corresponde a»). Incidencia medida sobre el corpus entero (no la muestra): **157** `otro`→`competencia`. PoC A/B (`poc_b108.py`); check_regresion [FAIL] solo 157 celdas de `outcome` (CERO derivadas: ni `is_merit_decision` ni `is_originaria` se mueven, `is_originaria=1` queda en 477), votos denormalizado, zonas/editorial [OK]; re-golden consciente, [CLEAN]. Conteos: `competencia` 608→765 (+157), `otro` 687→530 (−157).
**Fix aplicado — DECLINE-GAP (H104):** el core de H103 tenía `no corresponde a` pero le faltaba `no es de la competencia originaria`; sumada esa alternativa (parser v18.17→18.18). Incidencia: **16** `otro`→`competencia` (15 vistas a ojo + 339_p876, que la deshifenación del parser rescató y mi scan truncado no veía). check_regresion [FAIL] solo esas 16 + votos denormalizado, zonas/editorial [OK]; re-golden consciente. `competencia` 765→781, `otro` 530→514.
**Estado del fix:** CERRADO H104. La mitad ACEPTA de la frontera (las «corresponde a la competencia originaria», la Corte acepta) NO se trató como `competencia` vs `originaria`: se absorbió en **B112** (deprecación de `outcome=originaria`), que las manda a `competencia`. Los **48** remite-dictamen siguen en B105.
**Referencias cruzadas:** H100, H103. M19. B105 (los 48 remite-dictamen), B107. Frente D (is_originaria/competencia). Sin ID histórico.

### B109 — Sobre-trigger `inadmisible_280` / `inadmisible_acordada_4` en outcome de quejas desestimadas — CERRADO H106

**Componente:** parser (`classify_outcome`, 280/Acordada 4; `clasificar_causa_inadmisibilidad`, bloque gate-genérico).
**Origen / fuente del diagnóstico:** H100 (titular M19).
**Causa raíz:** en quejas donde el REX es inadmisible (art.280 / Acordada 4/2007) y la disposición de la queja es `desestima`, el parser ponía `inadmisible_280`/`inadmisible_acordada_4` en `outcome`. `desestima` no estaba en `OUTCOMES_NO_FALLBACK_280`, así que caía al Paso 3 de `classify_outcome` y el 280/ac4 del considerando lo pisaba. La convención correcta (confirmada leyendo 20 `.md` completos): el verbo dispositivo manda — `outcome=desestima`, el 280/ac4 va a `causa_inadmisibilidad`.
**Diagnóstico / evidencia:** Marco A reportó 12 casos; el A/B sobre corpus completo reveló **246** (la patología afectaba todo el corpus, no solo la muestra). precision `inadmisible_280` 14%, `inadmisible_acordada_4` 0% (Marco A).
**Estado de verificación:** `cerrado_validado` (texto completo M15 + check_regresion).
**Fix (dos partes, H106, parser v18.20→18.21):**
  1. `classify_outcome`: `desestima` sumado a `OUTCOMES_NO_FALLBACK_280`. El verbo dispositivo no se sobreescribe con el 280/ac4 del considerando.
  2. `clasificar_causa_inadmisibilidad`: detección TEXTUAL de 280/ac4 al inicio del bloque gate-genérico (reusa las mismas regex de `classify_outcome`, no reimplementa). Antes la causal ART_280/ACORDADA_4 venía "gratis" del mapa `OUTCOME_A_CAUSA` cuando outcome era inadmisible_280/ac4; al pasar a `desestima` se hubiera perdido. Va PRIMERO en el bloque (fórmula explícita y literal del rechazo; ante coexistencia con causal de cola gana, 1 caso 329_p510: 280 + extempor → preserva ART_280).
**Conteos (v18.20→v18.21):** `desestima` 547→793 (+246), `inadmisible_280` 240→38 (−202), `inadmisible_acordada_4` 50→6 (−44). Conservación exacta (+246 = −246). Causa preservada en los 246, **0 caídas a SIN_CAUSAL**; invariante de gate intacto (`causa != ""` = 1056, ART_280=240, ACORDADA_4=50 idénticos). Otros outcomes sin cambio.
**Método / validación M15:** PoC A/B sobre CSV truncado dio 229 flips; el parser real dio 246. La diferencia (17) son casos con el 280/ac4 pasado el corte de 2000 del `considerando_text` del CSV — el parser clasifica sobre el `.md` completo (líneas 3307→3311 de parser.py, pre-truncamiento), el PoC no los veía. Confirmación de M15. A/B final con parsers reales v18.20↔v18.21 sobre 20 `.md` extraídos con `extraer_caso.py` = 20/20 correctos. check_regresion [FAIL] solo casos+votos (246 + espejo denormalizado), zonas/editorial [CLEAN]; re-golden consciente; golden sellado (sha256 casos f79679fe2ba1, votos 5f5bc5171fe2).
**Cola del refactor (NO B109, va a M20):** 342_p1017 (mixto de resultados opuestos: desestima queja de una parte + procedente/revoca REX de otra → `desestima` no captura la disposición de fondo); 331_p530 (dos verbos, mismo resultado: inadmisibles REX concedidos + desestima queja); 339_p597 (prioridad ACORDADA_4 vs RESOLUCION_NO_RECURRIBLE en el gate — el holding del presente, reposición contra decisión propia, sería no-recurrible; matiz menor). Residual `inadmisible_280`=38 / `ac4`=6: casos donde el dispositivo declara inadmisible directamente (legítimos); revisar en sesión futura que ninguno sea queja desestimada escapada.
**Referencias cruzadas:** H100, H106. M19. M20 (refactor etapa/disposición+parte, donde viven los mixtos). B092 (gate `causa`). DISENO_SCDB_corpus §1.

### B112 — `outcome=originaria` era category error (tipo de proceso, no disposición) — CERRADO H104

**Componente:** parser (`classify_outcome` / cascada de dispositivo, pattern estructural línea 318).
**Origen / fuente del diagnóstico:** H104 (observación del usuario al resolver la frontera de B108: «originaria es un tipo de proceso, no un mérito; competencia originaria es una de las decisiones que puede tener un originario»).
**Causa raíz:** el pattern estructural `^Por ello,.*se resuelve:\s*(I\.|1°|Primero)` etiquetaba `originaria` a cualquier dispositivo enumerado por FORMATO, no por disposición. Peor: posicionado ANTES de los patterns de verbo en infinitivo (~335-346), así que «se resuelve: I. Desestimar/Rechazar/Hacer lugar» caía en `originaria` antes de su pattern de mérito → robaba disposiciones reales.
**Diagnóstico / evidencia:** los 165 `outcome=originaria` descomponían en ~47 aceptación de competencia originaria, ~67 méritos secuestrados (rechaza/hace_lugar/desestima/abstracto/desistimiento en infinitivo), 16 traslado/apertura, resto cautelar/oficio/declina. La dimensión proceso ya vive completa en `is_originaria` (477) y `tribunal_origen_status=originaria` (477) → `outcome=originaria` no aportaba información, solo pisaba la disposición. Lossless al sacarlo.
**Estado de verificación:** `confirmado_cuantificado` (corpus entero; diff fino caso por caso, proxy=parser 182/188).
**Fix aplicado (H104):** removido el pattern estructural; en su lugar aceptación de competencia originaria → `competencia` (simétrico con la declinación de B108): `(?<!no )corresponde a (la|su)? competencia originaria` | `(?<!no )es de la competencia originaria` | `declarar la competencia originaria`. Parser v18.18→18.19. Los 165 caen a su disposición real (`originaria` 165→0): aceptaciones a `competencia`; méritos en infinitivo rescatados; ~52 aperturas/procesales (traslado, cautelar, oficio) a `otro`. Cascada: `is_merit_decision` 0→1 en ~22 (rescatados a MERIT_OUTCOMES) + ripple en `tipo_voto`. Validación: proxy v19 = outcome real 182/188; los 6 diffs son override 280/ac4 del considerando + guard B107 (parser correcto, ej. 330_p5158→inadmisible_280, 331_p1302→competencia). check_regresion [FAIL] esperado (cambio de salida deliberado); re-golden consciente. Conteos: `originaria` 165→0, `competencia` 781→863, `otro` 514→541, `rechaza` 237→267, `hace_lugar` 1340→1355, `desestima` 543→547.
**Estado del fix:** CERRADO H104. Cola larga (logueada, NO perseguida — rendimiento decreciente, quedan en `otro`): «no pertenece a la competencia originaria» (decline), «corresponde, prima facie, a la competencia originaria» (accept con interjección), deferimientos «sin perjuicio de lo que se decida respecto de la competencia originaria» (~4-5 casos).
**Referencias cruzadas:** H104. Cierra la mitad ACEPTA de la frontera de B108. Frente D (is_originaria). M19. Sin ID histórico.

### B113 — `Declarar abstracta` (infinitivo) cae a `otro` en vez de `abstracto` — CERRADO H105

**Componente:** parser (`classify_outcome`, cascada de dispositivo / pattern de `abstracto`).
**Origen / fuente del diagnóstico:** H104 (expuesto por la deprecación de `outcome=originaria`: 12 casos «Declarar abstracta la cuestión» estaban enmascarados como `originaria` y al caer afloraron en `otro`).
**Causa raíz:** el pattern de `abstracto` (`inoficioso` | `abstracto` | `se declara abstracta?`) no cubre la forma infinitiva «Declarar abstracta/o la cuestión/pretensión». Nota de diseño: la forma real lleva el ADJETIVO ANTES del sustantivo («Declarar abstracta la cuestión»), no después — el validador propuesto en H104 (`declarar (la )?(cuestión|pretensión )?abstract[oa]`) habría matcheado igual de casualidad (los grupos `(cuestión|pretensión)` son opcionales y colapsa a `declarar (la)? abstracta`), pero esos grupos eran ruido; se usó la forma mínima `declarar abstract[oa]`.
**Diagnóstico / evidencia:** 12 casos en `otro`: 329_p40, 329_p1853, 329_p1898, 329_p2293, 329_p2733, 329_p4054, 329_p4370, 330_p3893, 331_p322, 337_p1439, 344_p1230, 344_p2020. Conteo sellado: el check_regresion confirmó exactamente esos 12, sin residuales (los 4 candidatos que el truncado a 300 de `por_ello_text` no dejaba descartar —330_p5070, 343_p1096, 344_p159, 345_p123— NO entraron al regenerar con el `.md` completo).
**Estado de verificación:** `confirmado_cuantificado` (corpus entero; A/B sobre `classify_outcome` real + check_regresion column-aware = 12 celdas exactas).
**Fix aplicado (H105):** nueva entrada `("abstracto", re.compile(r"\bdeclarar\s+abstract[oa]\b", re.I))` en ZONA FALLBACK (posición final, antes del catch-all). NO se extendió el pattern alto de `abstracto` a propósito: «declarar abstracta» aparece en dispositivos MIXTOS donde no domina —329_p753 (I. declarar abstracta una cuestión incidental, II. rechazar la impugnación de liquidación → `rechaza`) y 344_p3070 (I. competencia originaria, II. declarar abstracta → `competencia`)—; subirlo a zona alta los robaría. Como fallback solo rescata de `otro` (cascada primero-que-matchea). `abstracto` ∈ `OUTCOMES_NO_FALLBACK_280` → no lo pisa el 280/ac4 del considerando; NO ∈ `MERIT_OUTCOMES` → `is_merit_decision` no se mueve. Parser v18.19→18.20. Conteos: `otro` 541→529, `abstracto` 89→101; los 12 arrastran `causa_inadmisibilidad` `""`→`CUESTION_ABSTRACTA` (vía `OUTCOME_A_CAUSA`). check_regresion [FAIL] esperado (cambio de salida deliberado): `csjn_casos.csv` 12 casos × {outcome, causa_inadmisibilidad}; `csjn_casos_votos.csv` espeja `outcome` en las filas de voto de esos 12 (propagación denormalizada, línea 3460); zonas/editorial [OK]; re-golden consciente.
**Estado del fix:** CERRADO H105. Cambio atómico (no mezclado con B112).
**Referencias cruzadas:** H104, H105. B112 (lo expuso). Sin ID histórico.

### B114 — `tribunal_origen` fragmentado por OCR (corte de línea / running-head) y no normalizado — CERRADO H111

**Componente:** parser (extractor de `tribunal_origen`, ~`find_tribunal_origen`).
**Origen / fuente del diagnóstico:** H105 (al evaluar `tribunal_origen` como señal para el Frente B/materia — ver abajo).
**Causa raíz:** el campo captura el nombre del tribunal hasta el corte de línea del OCR INCLUSIVE, sin unir la continuación. Mismo tribunal aparece en variantes fragmentadas: «Cámara Nacional de Apelaciones en lo Contencioso Administra­» / «… Contencioso Admi-» / «… Contencioso Administra-». Distinto de un mero deshifenado: si la continuación de la palabra quedó FUERA del span capturado, `_unhyphenate` no tiene qué unir → el fix no es solo aplicar `_unhyphenate` al valor, hay que revisar el rango que toma el extractor.
**Diagnóstico / evidencia:** sobre el corpus (v18.20), top de `tribunal_origen`: «Contencioso Administra­» 178 + «Contencioso Admi-» 172 + «Contencioso Administra-» 36 son el MISMO tribunal cortado en tres formas → inflan los valores distintos y rompen cualquier lookup tribunal→materia. `tribunal_origen` poblado en los 5669 fallos; `SIN_TRIBUNAL_ORIGEN` 1791, originaria 477, apelado_detectado 3876.
**Estado de verificación:** `confirmado_cuantificado` (H111: leído el extractor y el OCR fuente; PoC A/B sobre el corpus completo).
**Nota de diseño (deshyphenate selectivo, regla):** NO aplicar `_unhyphenate` «a todo» indiscriminado. Criterio = para qué se usa el texto. (a) Donde se MATCHEA regex sobre OCR, normalizar ANTES ayuda y varios sitios ya lo hacen (`classify_outcome` lo hace con por_ello/considerando); el bug es donde se matchea/extrae sobre crudo sin normalizar (este B114). (b) Donde el texto es CONTENIDO persistido (case_name, firma_raw, texto_voto, tribunal_origen), unir mejora legibilidad pero `\w-\s+\w` une también guiones legítimos con espacio espurio del OCR («Buenos Aires- La Plata» → «Buenos AiresLa Plata») → decisión campo por campo, con guard. Hay diferencia entre normalizar para PARSEAR (transitorio, no se persiste — lo que el parser hace hoy a propósito) y persistir el dato normalizado (cambia contenido). Un unhyphenate global NO es atómico: rompe el golden masivo y puede meter regresiones sutiles en nombres → se descarta como switch único. (H111: confirmado seguro para `tribunal_origen` — los únicos guiones legítimos del campo, «La Plata - Sala II» / «Córdoba -Sala», tienen espacio ANTES del guión y no matchean `(\w)[­\u00ad-]\s+(\w)`.)
**Fix aplicado (H111):** `find_tribunal_origen` v11→v12 + helper `_parece_caratula`. Dos sub-patrones de corte confirmados leyendo el OCR: **intra-palabra** (valor termina en guión/soft-hyphen «…Admi-»/«…Administra␤», continuación en minúscula que cierra en `.` — la regla vieja la rechazaba por `not endswith(".")`) e **inter-palabra** (valor corta en preposición sin guión «…en lo Contencioso », continuación en MAYÚS — rechazada por `islower()`). v12: une líneas siguientes hasta la que cierra en `.`, parando en breaks estructurales (vacío, running-head, «Tribunal(es) que…»/«Intervino…»/«Ministerio…»/«Recurso…», y carátula vía `_parece_caratula` ≥60% de tokens largos en MAYÚS); `_unhyphenate` al final colapsa el corte intra-palabra. PoC A/B sobre `.md` completo (M15): **0 violaciones de invariante** (ningún tribunal que ya cerraba en `.` se movió), residual real 0 (el único «…Federal -Sala II-» es adorno, no corte), FP de carátula L1144 («…Jujuy MARIA EUGENIA CIRILO y Otro…») resuelto por `_parece_caratula`. parser v18.23→18.24. check_regresion column-aware: **1129 celdas `tribunal_origen`** recuperadas, 0 en otras columnas, header igual, 5890/5890 filas, `tribunal_origen_status` intacto (apelado_detectado 3889 / sin_marcador 1331 / originaria 477); votos/zonas/editorial [CLEAN]; re-golden consciente + verificación [CLEAN] 4/4. Colapso a fuero demostrado en el PoC (sobre los marcadores del corpus): contencioso-adm 634, civil-comercial 769, penal 448, laboral 375, previsional 279, electoral 28, bolsón otro/provincial/sin 1348 (= insumo de la capa 2). El nombre completo SUBE los valores distintos (fidelidad: distingue Salas y variantes) pero a nivel fuero —lo que importa para materia— colapsa.
**Estado del fix:** CERRADO H111. Habilita la **capa 1 del Frente B/materia** (lookup tribunal→fuero→materia sobre la columna ya limpia).
**Referencias cruzadas:** H105, H111. B028 (`find_tribunal_origen` ventana excede el bloque). M15 (truncado/normalización). Frente B/materia. Sin ID histórico.

### B115 — Merge de fallos por hueco en índice de partes (familia B009) — CERRADO H109

**Componente:** catálogo (`construir_catalogo` / índice de partes).
**Origen / fuente del diagnóstico:** H108 (canario: los 3 FP de la capa-fuente `es_queja` — 332_p1960, 343_p1987, 331_p856).
**Causa raíz:** el índice de partes no lista ciertos fallos (p. ej. quejas penales landmark: Arriola 332:1963, Acosta 331:858). `construir_catalogo` asigna a la entrada indexada anterior un rango que se estira hasta el próximo caso indexado, fundiendo todo fallo intermedio en una sola entrada. El parser extrae fielmente el rango del catálogo (es inocente — NO es el fin-de-bloque del parser).
**Diagnóstico / evidencia:** set-diff `catalogo.csv` vs `csjn_casos.csv` = 0/0 (mismos 5862 ids → el merge ya está en el catálogo). El catálogo define `332_p1960 = pg 1960-2033 "Massuh S.A."` (73 págs, traga Arriola); `331_p856 = 856-866 "Hernández"` (traga Acosta); `343_p1987 = 1987-2006 "N.N."` (traga una versión abreviada de Pérez, que sí sobrevive como caso propio en 343_p2122). Arriola/Acosta ausentes del índice (búsqueda en `nombres_indice`: solo homónimos civiles). Detector limpio en zonas: `apertura≥2` (un caso normal = 1, incluso con votos múltiples: 329_p28 tiene firma=5/disp=3 pero apertura=1). Dimensión: 103 casos con apertura≥2 → **71 con dispositivo≥2** (merge real, 2+ fallos completos) + 32 con dispositivo≤1 (probable acumulación de causas, 1 fallo, NO swallow). Multi-merge gordos: 344_p1151 (apert=16/disp=14), 346_p970 (disp=13). Casos perdidos del orden de ~70 (~1,2% del corpus), incluye landmarks. El span de páginas NO sirve como detector (conflaciona fallos largos legítimos —Boggiano 35k, Mazzeo 42k, Schiffrin, Bertuzzi— y pierde swallows chicos: 331_p856 span=10).
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** `apertura≥2 & dispositivo≥2` sobre `csjn_casos_zonas.csv`; refinar con sample de lectura (separar merge de acumulación; verificar leakage en el bucket disp≤1, p. ej. 333_p1732 Apablaza firma=2/span=27). Confirmar el fork con el índice fuente.
**Estado del fix:** no diseñado. Fork pendiente: (a) si el índice CONTIENE Arriola/Acosta y `construir_catalogo` falla al parsear esas líneas → bug de parseo acotado; (b) si el índice los OMITE genuinamente (quejas penales no indexadas por parte) → body-scan supplement (detectar aperturas en el cuerpo que el índice no tiene). Requiere `csjn_editorial_indice_partes.csv` o el `.md` del índice de esos tomos.
**Fork RESUELTO (H108, Arriola) → rama (a) [CORRIGE una conclusión previa errónea de esta misma sesión]:** el índice SÍ lista a Arriola. La imagen del «ÍNDICE POR LOS NOMBRES DE LAS PARTES / Por nombre del actor», sección A (tomo 332), muestra «Arriola, Sebastián y otros s/ causa 9080: p. 1963» como entrada propia (y «Aguilar, Alfredo Ernesto: p. 1960» = el caso Massuh). Error de verificación previo: se buscó «Arriola» en `catalogo.csv` (la SALIDA de construir_catalogo, que ya tiene el bug horneado) y el set-diff catalog↔casos (también derivado) en vez del índice FUENTE (.md) — se chequeó la capa derivada, no el origen. Conclusión corregida: NO es omisión estructural y NO es como Y.P.F. c/ Mercante (que sí era omisión real del índice del t.349) → el fix NO es body-scan. Es un **bug acotado de parseo/cruce en `construir_catalogo` (o `cruzar_catalogo_y_mapa`)**: la entrada del índice existe pero el pipeline la perdió, por lo que el rango de Aguilar (1960) se estiró hasta el próximo caso capturado (2033) tragando a Arriola (1963). Dos lugares candidatos del fallo (a verificar con .md + scripts): (i) parseo del índice — la entrada tiene un número embebido («s/ causa 9080») antes del «: p. 1963», la regex de línea puede grabar 9080 como página (fuera de rango → descarta) o no matchear; (ii) cruce índice→cuerpo — el ancla del cuerpo es «SEBASTIAN ARRIOLA y Otros» (sin c//v//s/) y el cruzador puede no localizar la entrada y dropearla.
**Detector de «cuántos más» (H109):** índice-FUENTE vs catálogo (no `apertura≥2`, que es el lado cuerpo). Extraer del .md todas las entradas «Nombre: p. NNNN», agrupar por página (dedup actor/demandado), obtener el set de páginas esperadas y diferenciar contra las páginas de los `caso_id` del catálogo; cada página del índice sin `caso_id` = entrada perdida (cuenta autoritativa de drops). Cross-check con `apertura≥2` (71, lado cuerpo). Requiere el índice fuente (.md de los tomos, o `csjn_editorial_indice_partes.csv`/`secciones_indices.csv`) + `construir_catalogo.py` + `cruzar_catalogo_y_mapa.py`. **Arriola sigue siendo caso testigo** (leading case, inconstitucionalidad art. 14, 2º párr., ley 23.737), pero por bug de pipeline, NO por límite del índice.
**Fork RESUELTO (H109) → ni (i) ni (ii): rama (i') recorte del INICIO del bloque del índice.** Leído el `.md` fuente (LibroVol332_3.md), la entrada del índice de actor es `Arriola, Sebastián y otros: p. 1963.` — limpia, con ancla `: p.` (sin «s/ causa 9080»; eso era reconstrucción del prompt, no la fuente — lección H108 reincidente). El parseo de línea NO falla y el cruce no machea por carátula (cruza por `(tomo,página)`, nunca dropea filas). Causa raíz real: la portadilla repetida `INDICE POR LOS NOMBRES DE LAS PARTES` aparece A MITAD del listado «A» (L34087, entre «Automotores Saavedra» y «Autotransportes Andesmar»); `detectar_secciones` toma esa primera ocurrencia como inicio del bloque, y `extender_inicio_indice_nombres` (fix v15) NO lo rescata porque su **Validación 1 exigía que la línea previa a la «A» sola estuviera en blanco** — pero en tomos 331-334 el listado arranca con el header de subsección `Por nombre del actor` justo encima de la «A». La validación abortaba y se recortaban todas las entradas tempranas de la «A» (Arriola, Acosta, Astiz, Alsogaray, Apablaza…). Diagnóstico cuantitativo: A-fracción del catálogo (inicial del primer nombre) 1-4% en 331-334 vs 8-19% normal.
**Fix aplicado (H109):** `construir_catalogo.py` v1.0→1.01. (1) `RE_SUBSECCION_NOMBRES` (`^Por\s+nombre\s+del\s+(?:actor|demandado)\s*$`, IGNORECASE); (2) Validación 1 de `extender_inicio_indice_nombres` acepta línea previa vacía O header de subsección; (3) filtro de `RE_SUBSECCION_NOMBRES` en `parsear_indice_nombres` (anti-polución de carátulas — limpia el residual «Por nombre del demandado …» de B009). Validación con código real (A/B old↔new sobre LibroVol332.3): 481→515 entradas, 1963 capturado, 0 páginas perdidas, 1 polución eliminada; A-fracción 331-334 → 12.9/10.4/7.9/12.7%. Re-golden: catálogo 5862→6145 ids (+283 = **28 B115 en 331-334** [331:12, 332:8, 333:2, 334:6] + 255 tomo 335 incorporado al corpus, NO atribuible a B115); `csjn_casos` 5862→**5890** (+28; los 255 de 335 caen por `pagina_no_en_mapa`). Swallow roto: `332_p1960` (Massuh) apertura 2→1 / dispositivo 2→1, `case_name_cuerpo` deja de ser la carátula de Arriola; `332_p1963` (Arriola) caso propio 1/1, dueño de su carátula; `332_p2043` (Pérez) intacto, no absorbido. QA de los 28: 27 localizados `ok` (apertura=1), 1 (Astiz 334_p1063) `sin_mapa`→B116. FP de `es_queja`: 332_p1960 y 331_p856 → `es_queja=0` (caídos); 343_p1987 sigue `=1` (tomo no recortado, mecanismo lado-cuerpo → B116). check_regresion [FAIL] consciente (+28 casos, rangos cambiados, tomo 335). golden NO re-sellado en H109 (deuda); **re-sellado en H110** junto con B116 (estado combinado B115+B116, check_regresion [CLEAN] 4/4; hashes en `_manifest.json` al regenerarlo).
**Estado del fix:** aplicado (CERRADO H109).
**Referencias cruzadas:** H108, H109. Familia B009 (casos perdidos; mecanismo distinto del B009 original = tomos 331-334). B077 (fronteras de caso). B116 NUEVO (lado cuerpo: `pagina_no_en_mapa`, complementa este fix). Downstream: 2/3 FP de `es_queja` (332_p1960, 331_p856) cayeron; el de 343_p1987 va a B116. Sin ID histórico.

### B116 — `pagina_no_en_mapa`: páginas-apertura-de-sección sin header en el mapa (familia B009, lado cuerpo) — CERRADO H110

**Componente:** detectar_paginas / mapa (`mapa_paginas.csv`) — cruce/parser aguas abajo.
**Origen / fuente del diagnóstico:** H109 (descubierto al dimensionar y cerrar B115).
**Causa raíz (confirmada contra la fuente, H110):** las **páginas de apertura de sección** del tomo (cada mes + Acordadas/Resoluciones) **suprimen el running-head superior** `NNNN / DE JUSTICIA DE LA NACION / 33X` (convención tipográfica de página de apertura): el cuerpo arranca con un banner de sección en mayúsculas (`OCTUBRE`, `NOVIEMBRE`…) seguido del título del primer fallo. `detectar_paginas` keya *exclusivamente* en una línea `== tomo` con entero vecino, así que no emite header para esas páginas → no entran al mapa → el cruce las marca `pagina_no_en_mapa` y el parser las descarta. Verificado leyendo `LibroVol334.3.md`: páginas 1063 (Octubre, además inicio de chunk), 1143 (Noviembre), 1659 (Diciembre) sin el triple, con banner. (Corrección al prompt H110: el banner de 1143 es NOVIEMBRE, no Diciembre — el TOC del tomo venía con OCR sucio.)
**Diagnóstico / evidencia:** cruce con catálogo v1.01: tomos 331/332/333/334 = **11 `pagina_no_en_mapa` cada uno** (44 total), sistemático y acotado. Simulación de blast radius (mapa+catálogo, H110): los 44 candidatos están **todos** en 331-334, 0 fuera; los 15 tomos restantes (329-330, 337-349) sin páginas de catálogo faltantes → intactos por construcción.
**Fix aplicado (H110):** `detectar_paginas.py` v1.0→**v1.01**. Interpolación de headers sintéticos en páginas-apertura-de-sección, con tres guardas: (1) **guiada por catálogo** — `cargar_paginas_catalogo()` lee el set de `pagina_inicio` por tomo; solo se interpola una página que el catálogo espera (descarta colaterales sin caso, p.ej. 334_p1658, y aperturas de índice como 1923); (2) **anclada al banner** — `RE_BANNER_SECCION` (12 meses + ACORDADAS/RESOLUCIONES); el `linea_header` sintético apunta a la línea del banner, que cumple el rol estructural de la línea-tomo (última antes del título) → `linea_inicio == linea_header`, título en `+1`, igual que los `ok`; (3) **región file-local** — `interpolar_secciones()` solo emite en hueco interior (entre dos headers del mismo archivo) o abridor de chunk (`P == min_detectado − 1`). Trazabilidad: `mapa_paginas_inferidas.csv` (las sintéticas) y `mapa_paginas_sin_banner.csv` (páginas de catálogo en región resoluble sin banner — red de cobertura). Schema del mapa intacto (4 cols) → `cruzar` sin cambios.
**Validación (H110):** detectar_paginas → **44 inferidas** (11/11/11/11), **sin_banner=0** (las 41 no vistas en diagnóstico también tenían banner). Cruce: `pagina_no_en_mapa` 299→255 (los 44 de 331-334 a 0; 335 intacto en 255). Astiz `334_p1063` → `status_localizacion=ok`, `linea_inicio=54` (banner OCTUBRE en idx 53, título en 54), `outcome=improcedente` preservado, voto unánime 4 jueces, por_ello/considerando completos. check_regresion perímetro confinado a **331-334**: comparación por clave golden↔nuevo = 0 nuevos / 0 desaparecidos / **84 modificados = 21/tomo** (11 recuperados `pagina_no_en_mapa*`→`ok` + ~10 vecinos cuyo `linea_fin` se corrigió al aparecer el borde de sección — bonus: se arregló el bleed-through, p.ej. 331_p373 dejaba de sangrar a la sección siguiente), **0 fuera de 331-334**. Editorial +1 solo en 331 (14→15) = afloramiento de B115 (el golden era pre-B115; `331.1` recupera su sección `acordadas`), coherente. Outputs: mapa 46936→46980 (+44), fallos_localizados `pagina_no_en_mapa` 299→255, csjn_casos 84 mod, votos 27615→27639 (+24), zonas 141054→141451 (+397), editorial 151→152 (+1). Re-golden consciente + baseline re-sellado (resuelve de paso la deuda del re-sello de H109): check_regresion [CLEAN] 4/4 con el estado B115+B116.
**Estado del fix:** aplicado (CERRADO H110).
**Referencias cruzadas:** H109 (diagnóstico), H110 (cierre). Familia B009 (lado cuerpo; complementa B115, lado índice). **No incluye:** 343_p1987 (tomo 343 = 0 `pagina_no_en_mapa`; NO era B116 — su FP de `es_queja` tiene otra causa, queda pendiente aparte) ni 335-336 (excluidos hasta tener fuente confiable/legible; siguen pendientes, ver H079/H080/H088). Sin ID histórico.

### B117 — Zona `epilogo` absorbe la cola del considerando (cuerpo) a mitad del bloque — CERRADO H184

**Componente:** parser (zonificación cuerpo/epilogo en `csjn_casos_zonas.csv`).
**Origen / fuente del diagnóstico:** H112 (observado al revisar `329_p595` en el explorador).
**Causa raíz:** `hipotesis_no_verificada` — a partir de cierta línea del considerando, la zonificación cambia `cuerpo`→`epilogo` cuando el considerando todavía sigue; luego retoma bien (dispositivo, firma correctos). Falta leer el `.md` fuente para localizar el disparador (candidatos: un patrón de cierre/footer o `Buenos Aires, <fecha>` que aparece DENTRO del considerando largo y dispara epilogo temprano; o efecto de `fin_extendido_pag_compartida`/borde de página).
**Diagnóstico / evidencia (caso testigo `329_p595`):** contencioso_administrativo (CNACAF Sala III), revoca, unánime 6, `status_fin=fin_extendido_pag_compartida`, `pista_fin=caratula_siguiente`, líneas 22432–23320 de `LibroVol329.1.md`. Zona `epilogo` = **731 wc en 3 segmentos**, capturando la cola del considerando 7º (discusión de la resolución 208/98 / FEDEI), cortada mid-word «…(FEDEI), ot». `cuerpo` 3249 wc vs `wc_considerando` 3894 → la diferencia (~645) es coherente con texto de considerando sangrado a epilogo. Dispositivo y firma detectados OK, `outcome=revoca` correcto: el bug es SOLO la frontera cuerpo→epilogo, no la cascada de dispositivo.
**Cuantificación (H155, vía la capa de partes):** dimensionado sobre `csjn_casos_epilogo.csv`: **478 zonas con wc>200 (11% de 4345), 205 >1000, 60 >3000, max 19788** (mediana de un epílogo limpio = 58 wc). **NO corrompe la derivación de partes** — `RE_MARK_REC` ancla a inicio de línea + case-sensitive, así que el cuerpo arrastrado no matchea; verificado en Mazzeo/Riveros (330_p3248), ALITT (329_p5266) y Estado Nacional (340_p257) → 3/3 footer correcto al final de la zona inflada. Riesgo de derivación real = 80 zonas con ≥2 marcadores anclados, triadas 53 multi-recurrente / 16 multivoto / 11 come-varios-casos (segmentación, familia B009; ~4 con partes distintas a recodear). Techo del fix (recupero de partes) = **189 fallos de MÉRITO sin zona epílogo** (los 1163 sin-zona no-mérito = ausencia esperada: art.280=229 etc.).
**Estado de verificación:** `confirmado_cuantificado` (478 zonas, H155; antes `confirmado_caso_testigo` con `329_p595`). Generalidad verificada — transversal al corpus, ~7-20% por tomo, sin corte de época.
**Validador propuesto:** el explorador YA tiene el filtro «⚠ Epílogo > 500 wc» (`outlier_epi`) → población candidata = casos con `wc_epilogo > 500`; dimensionar ahí, cruzar con `status_fin=fin_extendido_pag_compartida`, y leer el `.md` de una muestra con `extraer_caso.py` (regla M15: validar sobre texto completo, no sobre el CSV truncado).
**Impacto:** las zonas alimentan el word-count por zona (módulo 8 del análisis, H2/H5). Si la cola del considerando cae en epilogo, `wc_considerando`/`wc_cuerpo` quedan subcontados y `wc_epilogo` inflado — justo en casos de doctrina larga, que son los de mayor valor para la tesis.
**Constancia H179 (post-cierre) — MECANISMO LOCALIZADO EN CÓDIGO (pendiente de testigo en disco):** lectura del zonificador (parser.py L2722-2850) + `RE_DATOS_PARTES` (L1890) sobre las selecciones del explorador (wc_epilogo>500: 299 casos, 93% `fin_extendido_pag_compartida`; wc_residuo>300: 793, sesgo tomos 337+, síntoma APARTE familia B089/B096). Dos fallas que se combinan: **(a) guard envenenado por el residuo** — el gate del `epilogo_marker` («solo después de firma/voto/dispositivo») evalúa las anclas del BLOQUE ENTERO (Pasada 1), y en `fin_extendido_pag_compartida` el bloque arranca con la cola del caso ANTERIOR (firma+pie incluidos) → el guard está satisfecho desde la línea cero del caso propio (la Pasada 3 reclasifica el residuo DESPUÉS de que las anclas ya se juntaron); **(b) `^Recurso` con `re.I` demasiado ancha** — matchea cualquier línea que el wrap del OCR deje empezando en «recurso…» dentro del considerando (frecuente en doctrina larga), flipeando cuerpo→epilogo a mitad del bloque hasta la próxima ancla («luego retoma bien» del testigo 329_p595 = exactamente esto). El sesgo dictamen de los peores casos (11/12 del top) sería confusor (más páginas → más fin_extendido), no causa. Gramática estricta del pie real YA existe y está validada: `RE_PIE_START` de extraer_epilogos (`Recursos?|Queja … interpuest|deducid … por`) — fuente única candidata para el fix (Gate 3). **Validador para H180:** `poc_b117_disparador.py` — para los 299, tomar el PRIMER span epilogo de zonas.csv, leer la línea real del .md donde arranca, clasificarla (pie genuino por RE_PIE_START vs «recurso narrativo») + verificar anclas-firma pre-apertura (envenenamiento (a)). MAJOR al fixear: bordes de ~478 zonas → wc_* de casos.csv → re-golden adjudicado + re-derivar epilogo→partes + re-sello (ciclo con correr_pipeline --consciente/--regolden).
**Constancia H182 — DIAGNÓSTICO EJECUTADO (poc_b117_disparador v0.1, scripts/diagnostico/H182/): la hipótesis H179 se CORRIGE Y ENSANCHA.** Corrida en disco sobre los 299 (wc_epilogo>500): A0 identidad zonificador-vivo == zonas.csv **299/299, 0 desync** (parser v25.0 == sello). El PoC clasifica el primer span global Y el primer span dentro del caso propio (hallazgo del smoke: en `fin_extendido` el 1er span suele ser pie/cola del caso ANTERIOR — 10 casos con 1er span pre-apertura-propia). Resultado (clase_post × guard_fuente): **(1) el mecanismo (b) DOMINA pero es más ancho que `^Recurso`** — recurso_narrativo 240/299 (237 arrancan en minúscula = wrap OCR inequívoco) + rotulo_pie 27 (0/27 con `:` — las ramas Profesionales/Parte actora-demandada/Tribunal de origen SIN ancla de dos-puntos fallan igual; hasta una carátula matchea: 340_p1025 «Profesionales de Parque Nacional Iguazú c/ Misiones»). **(2) El envenenamiento (a) es MINORITARIO:** 213/240 narrativos tienen guard PROPIO (flip post-firma-de-mayoría / entre votos: guard legítimo + regex floja); solo_pre_apertura ~18 + mixta ~11 → sanear anclas del residuo recupera ~29, no el grueso. **(3) pie_genuino 31 → su inflación es frontera INFERIOR = familia B096, frente aparte.** (4) Finos para el fix: 341_p1679 «Recursos ordinarios interpuestos y fundados por:» = pie genuino con gramática variante que RE_PIE_START pierde (gap a ensanchar si esa gramática gatea); 329_p4289 «recurso de apelación interpuesto por la concursada…» = narrativa que SÍ matchea RE_PIE_START vía re.I → discriminador faltante = CASE-SENSITIVITY (el pie real arranca «Recurso/Queja» mayúscula; hipótesis sustentada por 237/240+1, a medir, no asumir). sin_match 1 (337_p1451, leer). El primer span explica mediana 11% del wc inflado (la captura se reparte en múltiples spans por caso). Evidencia: poc_b117_disparador_out300.csv. La corrida gemela sobre la selección de residuo (wc_residuo>300, 793→708 con span) quedó SIN adjudicar (out.csv) — insumo del frente B089/B096.
**Constancia H183 — F1 EJECUTADA Y ADJUDICADA EN VERDE (poc_b117_superficie v0.1→v0.2 + poc_b117_triage v0.1, scripts/diagnostico/H183/, read-only).** Corpus completo: A0 5697/5697 (zonificador vivo == zonas.csv) · regresión out300 299/299 (clase reproducida + k0 entre markers). Universo real: **11.201 epilogo_marker**. V1 (case-sensitive entera + rótulos «:» + «y fundados»): queda 9848 / cae 1353. Triage (inicial mayúscula/minúscula × rama) + lectura una-a-una de las 120 de riesgo: **67 voces TODO-CAPS de sumario** (45 «RECURSO EXTRAORDINARIO» + 9 «RECURSO DE QUEJA» + …; testigo 343_p1218 leído en .md: voces intercaladas con «VIGENCIA DE LA LEY»/«SENTENCIA ARBITRARIA» — sub-clase nueva de B117) · ~15 narrativa con mayúscula (Recursos Hídricos, citas bibliográficas, carátula 340_p1025) · **34 pies genuinos con gramática degradada** (patrones: «por» comido/deformado por OCR ~13 · material entre verbo y «por» ~7 · verbos fuera de set ~5 · rótulos sin «:» 7 · Title Case t347 2) · 4 ambiguos. **V2** = case SOLO en `^(?:Recursos?|Queja)` + resto `(?i:)` · verbos `inte\w*rpu\w+|deducid|presentad|articulad|fundad` · «por» LIBRE (`\bpor\b` tras el verbo) · sin-por (artículo o `(?-i:[A-ZÁÉÍÓÚÑ])`) · `^Recurso[^:\n]{0,60}:` · rótulos Parte/Tribunal de origen/Profesionales case-sensitive con separador `[,.]`/contenido de pie: **queda 9882 / cae 1319 · recupera EXACTAMENTE los 34 testigos · 0 readmitidas no-testigo** (escalera de atribución: gram_v2 24 · rotulo_relaj 7 · case_scope 2 · recurso_dp 1) · fn_candidata_v2 = 58 = las narrativas re.I ya adjudicadas como FP del detector VIGENTE (v2 no pierde nada que el vigente detecte de verdad). Ambiguos leídos en .md (extraer_caso → scripts/diagnostico/H183/): 348_p61 = **pie genuino, verbo partido por soft-hyphen** («…Magistratura, in­⏎terpuesto por…») → FN aceptado; 330_p2877 = títulos de sección DEL DICTAMEN («Recurso Extraordinario de la Municipalidad») → recupero; 330_p3248 (Riveros/Mazzeo, 5446 líneas legítimas, sin índice absorbido) = narrativa de dictamen con wrap, el pie real del final CONSERVA marker → recupero. **FN total corpus-wide = 3 líneas** (348_p61 · 338_p1084 verbo en línea siguiente · 331_p793 sin verbo) = 0,23% de las caídas, clase única «verbo ausente/partido» → **M44**. Efecto por caso (v2): todos_caen 86 · mixto 834 · todos_quedan 3453 → 920 casos recuperan cuerpo. Hallazgo Gate 2: `RE_DATOS_PARTES` tiene un **2º consumidor** (A001 búsqueda inversa de firma, parser.py L1686, validado PoC H045) → el fix va como regex NUEVA (`RE_EPILOGO_MARKER`) solo en el sitio del marker (L2467), `RE_DATOS_PARTES` intacta. **DECISIÓN: F2 = A pura, sin lookahead** (el lookahead/deshifenado de frontera va a M44 con PoC propio, post-F2). Evidencia: poc_b117_superficie_out.csv (corrida v0.2; la de v0.1 fue pisada salvo renombre) + poc_b117_triage_riesgo.csv + los 4 .md extraídos.
**Constancia H184 — F2 EJECUTADA Y CERRADA (parser 25.0→26.0→26.1, MAJOR; golden re-congelado + manifest [CLEAN] 64).** (1) **26.0:** `RE_EPILOGO_MARKER` = los seis cuerpos de la candidata v2 unidos con `|` verbatim (único cambio sintáctico: el `re.I` global de los rótulos-`:` escopeado como `(?i:)`); swap SOLO en el sitio del marker (Pasada 1); `RE_DATOS_PARTES` intacta para A001 (verificado: exactamente 2 consumidores `.match`, L2030 y el sitio). Regresión del fix: poc superficie post-fix = **queda 9882 exactos, 34/34 testigos, cae 0, fn 0** (producción == escalera demostrado). (2) **Hallazgo del dump (dump_diff_h184.py):** la regex vieja no anclaba `Queja` y exigía `Causa:` pegado → la nueva admite **104 markers FUERA del universo F1** (partición en script: 9986 = 9882 + 104). Lectura completa: **104/104 espurios** — 103 narrativa «causa “Casal” (Fallos: …» (el `:` lo regala la cita de Fallos, rama `Causa[^:\n]*:` re.I) + 1 «Queja contra el Gobierno de Argentina presentada por el Sindicato» (340_p437, leída en .md = cita de queja OIT caso 2240/informe 332 en el cuerpo). (3) **26.1:** rama `Causa` fuera de la lista de rótulos → alternativa propia `(?i:^Causa\s*:)` (verbatim regex vieja); 0 pérdidas del universo F1 por construcción (todo marker «Causa» viejo tenía el `:` adyacente); verificado 87/87 líneas únicas mueren + 21 controles sin diff. **FP residual ACEPTADO y documentado: 340_p437** (entra por gram_v2 `presentad…por`; discriminador candidato «contra pre-verbo» → sub-clase M44, PoC propio, NO parche ad-hoc). Regresión 26.1: markers **9883 = 9882 + 1** (el FP, único readmitido no-testigo). (4) **Adjudicación del ciclo (--consciente x2):** casos/textos/votos/editorial **byte-idénticos al golden** → 0 flips de decisión/outcome/mérito por identidad (2965 == gate quieto, M43 no contaminada); materia/recursos **hash-idénticos al pre-fix** (sha256 vs backup) → 0 ripple; único CSV que cambia: zonas (141451→140459, −992 segmentos). (5) **Corrección de constancia:** el «920 casos (86+834)» de F1 era **marker-level**; el efecto real **zona-level = 728 casos** (68+1 caída entera de zona + 655 parcial), conciliado EXACTO en disco (`conciliar_f1_h184.py`: 920 − 19 todos_caen sin zona en v25 [guarda de dictamen: ancla en Pasada 1 que nunca abre zona en Pasada 2] − 173 mixtos con markers caídos redundantes [dentro de zona ya abierta por marker sobreviviente] = 728, **anomalías 0**). Corrección 2: casos.csv NO tiene columnas wc_cuerpo/wc_epilogo/wc_residuo (viven en zonas.csv). (6) **Efecto:** 470.005 wc de cuerpo recuperados / 655.469 wc de epílogo espurio descartado; Mazzeo 330_p3248 epi 19.962→56; contrato negativo cumplido (348_p61 pierde pie [FN aceptado, epi 46→0 sin_zona], 338_p1084 103→31, dictámenes 330_p2877/330_p3248 recuperan, 343_p1218 1248→434). Downstream: epilogo ok 4402→4377 (via_firma 98→100), partes recurrente_ok 3848 (mérito 2652/2965 = 89,4%). (7) **Residuo B089/B096 INDEPENDIENTE demostrado:** selección wc_residuo>300 recomputada = 793; tocados 199, **0 bajan de 300, 0 bajan algo** (mecanismo: el residuo es pre-primera-zona-semántica, Pasada 3; el epílogo no participa de ese borde). Evidencia: `scripts/diagnostico/H184/` (dump_diff_h184.py + _261.csv, conciliar_f1_h184.py, pocs postfix 26.0/26.1) + 340_p437.md.
**Estado del fix:** aplicado (CERRADO H184; parser 26.1, golden + manifest [CLEAN] 64). Costo aceptado y documentado: 3 FN (clase verbo-partido → M44) + 1 FP (340_p437, sub-clase «contra pre-verbo» → M44). Sucesor downstream **EJECUTADO H185**: `RE_PIE_START` de extraer_epilogos (v0.4) = unión escalera v2 + rama local «Nombre de la/el»; via_firma 100→104, diff adjudicado 5/5 por lectura (detalle en el encabezado H185 y en el changelog de extraer_epilogos). Expuso B145 (gramática v1 gemela en `RE_MARK_REC` de derivar_partes).
**Referencias cruzadas:** H112, H155. Elevado a deuda estructural en **M31** (delimitación de zonas = escalabilidad/modularidad). Posible familia con B045 (arrastre) / B077 (cola editorial absorbida) / el outlier de epilogo. Sin ID histórico.

### B118 — `por_ello`/dispositivo truncado por running-head de página (pierde la disposición de fondo) — CERRADO H126

**Fix aplicado (H126):** subsumido por el skip de `_barrer` (M21 Fase 1, parser v19.0). El presupuesto del chunk lo gastaban el banner Y las líneas en blanco del OCR a su alrededor; saltear las vacías sin contarlas libera el chunk hasta el `.` real y recupera el verbo de fondo pasado el corte. Las transiciones acceso→fondo del corpus (otro/procedente → confirma/revoca/hace_lugar, ~12 en casos + 44 en votos denormalizados) son exactamente este bug. Validación: inspector direccional + spot-check (487 `por_ello` extendidos, 0 pérdida) + check_regresion [CLEAN]. Ver B122/M21.

**Componente:** parser (extracción de `por_ello_text` / borde de página).
**Origen / fuente del diagnóstico:** H118 (PoC de disposición M20: casos de fondo sin verbo dispositivo legible).
**Causa raíz:** **confirmada H125** (familia del presupuesto de `_barrer`, igual que B122). El `por_ello` se corta en el salto de página: el running-head editorial («1049 DE JUSTICIA DE LA NACION 329» / «FALLOS DE LA CORTE SUPREMA») queda pegado al final del texto capturado y el verbo de disposición que sigue en la página siguiente se pierde. Testigos: `329_p1045` (`por_ello` termina en «…recurso extraordinario 1049 DE JUSTICIA DE LA NACION 329»); `329_p1480` («dejándose sin efecto la sentencia» seguida de «1484 FALLOS DE LA CORTE SUP…»).
**Diagnóstico / evidencia:** `confirmado_cuantificado` — sobre el universo de fondo (`is_merit_decision=1`, 2941), el PoC de disposición (v3) marca **33** casos `por_ello_cortado` (regex de header al final del texto). Límite superior de los que pierden disposición por borde de página; la mayoría tiene la disposición ANTES del header (recuperable corriendo el borde).
**Estado de verificación:** `confirmado_cuantificado` (33 sobre fondo; testigos 329_p1045 / 329_p1480).
**Validador propuesto:** dimensionar `por_ello` que terminan en running-head (`(DE JUSTICIA DE LA NACION|FALLOS DE LA CORTE)\s*\d*\s*$`); leer muestra con `extraer_caso.py`; arreglar el borde para arrastrar el texto post-header hasta el fin real del dispositivo (regla M15: validar sobre `.md` completo).
**Impacto:** subcuenta la disposición de fondo en M20 (queda fuera del `por_ello`) y puede truncar `outcome` en página compartida. Acotado (~33 de fondo), pero toca el campo de mayor valor del refactor.
**Estado del fix:** validado en PoC (H125, vía el skip de M21), integración H126. El skip recupera el verbo de fondo pasado el corte — las transiciones acceso→fondo del PoC (procedente/hace_lugar/mal_concedido → revoca/confirma/hace_lugar) son exactamente este bug.
**Referencias cruzadas:** H118, H125. Familia B104 (running-heads), B117 (borde de zona). M20 (disposición). DISENO_SCDB_corpus §1. H119: 12 casos marcados `flag_revisar_fuente` en el frame M20 n=300 (subconjunto del universo afectado). Sin ID histórico.

### B119 — `is_merit` sobre-incluye NO-fondo (capa disposición) — CERRADO H121

**Componente:** parser (`classify_outcome` + `is_merit_decision` + `es_originaria`).
**Origen / fuente del diagnóstico:** H119 (validación ciega M20, gate `cod_es_revision_fondo` sobre el frame n=300).
**Causa raíz:** `hipotesis_no_verificada`. El detector de revisión de fondo cuenta como merit casos de queja que resuelven acceso/admisibilidad (no el fondo sustantivo de una sentencia anterior). Probable interacción con la sobre-inclusión de quejas en la cadena de outcome (familia B109/B110).
**Diagnóstico / evidencia:** `confirmado_cuantificado` (H120, gold completo n=300). GATE accuracy 0,907; **19 FP** (parser=fondo / gold=no): **6 quejas, ~4 originarias, 3 competencia, 1 cautelar, resto mixto**. Hallazgo clave: NO es solo un problema de quejas — `is_merit` toma como fondo varias categorías de no-fondo (competencia, cautelar, originaria). El fix debe excluir esas familias, no solo gatear quejas. 9 FN (parser pierde fondo real).
**Estado de verificación:** `confirmado_cuantificado` (H120).
**Validador propuesto:** `validar_H120.py` bloque GATE (confusión + FP×es_queja/is_originaria) sobre planilla completa. HECHO.
**Estado del fix:** **APLICADO H121 (parser v18.26).** Tres edits encolados en una sola re-corrida + re-golden:
- **#1** — guard `is_merit = int(outcome in MERIT_OUTCOMES and not is_originaria)`: las originarias no son revisión de fondo.
- **#2** — `_unhyphenate` sobre el cuerpo de `es_originaria`: «Corte Su- prema» rompía `RE_COMPETENCIA_ORIGINARIA` y comía competencias originarias.
- **PASO 2 (capa disposición)** — 4 detectores pre-cascada en `classify_outcome` (corren ANTES de `OUTCOME_PATTERNS_DISPOSITIVO`, donde el verbo de merit ganaba por posición): `RE_DISP_NULIDAD_CONCESION` (nulidad/auto de concesión + denegatoria del REX → label nuevo `nulidad_concesion`, distinto de la `nulidad` de fondo), `RE_DISP_CAUTELAR` (revoca/deja sin efecto medida cautelar → `cautelar`), `RE_DISP_COMPETENCIA` («resulta competente para conocer» / «tomar intervención en el conflicto» → `competencia`), `RE_DISP_INOFICIOSO` («inoficioso emitir pronunciamiento» → `abstracto`). Dos labels nuevos (`cautelar`, `nulidad_concesion`) agregados a `OUTCOMES_NO_FALLBACK_280`; ninguno entra a `MERIT_OUTCOMES`.

**REVISITADO H165 (→ B136):** el guard #1 (`not is_originaria`) excluye la originaria DE FONDO además de la no-fondo. Se construyó —junto con el golden de M20— sobre la premisa (FALSA) de que SCDB excluye la jurisdicción originaria; el codebook SCDB v2021_01 (§17) la INCLUYE (Marbury entra). Medido en disco (H165): de 546 originarias, 167 son de-fondo (96 hace_lugar + 68 rechaza + 3 otras; 153 con Provincia/Estado en carátula) y hoy quedan indebidamente fuera de mérito. El fix NO es revertir #1 sino CONDICIONARLO a la disposición (originaria-no-fondo sigue excluida; originaria-de-fondo entra). Es cambio del eje más usado → re-golden + re-κ. Ver **B136**.
**Validación (H121):** recall-safety n300 = **0 disparos sobre gold=sí** (no crea FN). Gate **0,907→0,953** (FP 19→5, FN=9 sin cambios). Recupera 11 FP: competencia(5) 339_p490·347_p360·329_p2645·331_p989·340_p431, cautelar(1) 342_p2399, nulidad_concesion(4) 329_p1626·348_p1717·329_p472·346_p439, inoficioso→abstracto(1) 348_p1499. Corpus completo: `competencia` 877, `abstracto` 146, `nulidad_concesion` 30, `cautelar` 4. **Proyección sandbox == corrida real** (medido sobre `csjn_casos.csv` post-fix).
**FP residuales (5, deferidos a sus arcos, NO fallas de detector):** `329_p1936` (gold-edge: confirma sobre incidente de revisión, codificado no-fondo — irreducible), `329_p2856` (queja de cumplimiento de fallo previo), `343_p646` (recurso directo, reenvío procesal), `344_p1283` (competencia vía «radicación ante el juzgado que corresponda», cue débil — duro), `346_p1241` (remisión total al dictamen: la disposición vive en el dictamen, no en el `por_ello` — va al deriver de dictamen).
**FN (9, sin cambios):** 6 de zona → **B122** (`330_p1907`, `332_p2625`, `334_p941`, `334_p1081`, `344_p2393`, `345_p583`; `334_p1081` reclasificado de "limpio" a frontera de captura); 3 de detector → **B120** (merit-recall).
**Fragilidad conocida (DEUDA viva):** el guard inoficioso asume que un `revoca` acompañante es instrumental a la abstracción. Un mixto inoficioso+merit sobre puntos SEPARADOS (tipo `332_p2208`, hoy con el inoficioso en el dictamen y no en el `por_ello`) sería FN si el «inoficioso» cayera en el dispositivo. 0 casos en n300. Mismo punto ciego del hifenado probable en `es_queja` / cuestión federal (no medido).
**Referencias cruzadas:** H119 (diagnóstico). H120 (cuantificación, gate 0,907 sellado). H121 (fix). B120 (merit-recall, FN), B122 (zona, FN). Familia B109/B110 (quejas — confirmado que NO eran la causa: 69/114 quejas son merit). Sin ID histórico.

### B010 — `RE_CONSIDERANDO` restrictivo + `.match()` con anclaje `^...$` — CERRADO H064

**Componente:** parser.
**Fix aplicado (H064):** regex cambiado de `^Considerando\s*[:.]?\s*$` a
`Considerando\s*[:.]\s*$` (sin anchor `^`, colon/punto obligatorio).
`.match()` → `.search()` en 5 ubicaciones (L657, L1305, L1321, L1812, L2287).
Guarda en `extraer_considerando`: solo acepta matches antes de `por_ello_idx`
para evitar matchear "Considerando:" de votos individuales o del caso siguiente.
**Validación:** 1188 cambios en `wc_considerando` (911 reducciones, 277 aumentos,
0 a cero). Cascada: 62 `is_originaria` (36 mejoras legítimas 1→0 por exclusión
de texto editorial, 26 nuevas 0→1, 0 bugs — auditados con audit_originaria_1a0.py).
2 `outcome` (otro→inadmisible_280). Firma, voting_pattern, n_votos, n_disidencias
sin cambios.
**Referencias cruzadas:** PIPELINE §4.6.b. BITACORA H019, H063, H064.

### B136 — `is_merit` excluye originaria DE FONDO (premisa SCDB falsa) — golden/eje partyWinning afectados — CERRADO H169

**Componente:** parser (`is_merit_decision` / `es_revision_fondo`, guard #1 de B119) + metodología (golden M20).
**Origen / fuente del diagnóstico:** H165 (obs. Guillermo; verificado contra el codebook SCDB v2021_01 y el corpus en disco).
**Causa raíz — PREMISA FALSA:** el guard #1 de B119 (`is_merit = int(outcome in MERIT_OUTCOMES and not is_originaria)`) excluye TODA originaria del universo de mérito en bloque. Se construyó —y con él el golden de partyWinning (M20)— sobre la premisa de que **SCDB excluye los casos de jurisdicción originaria**. La premisa es FALSA: el codebook SCDB v2021_01 (`varJurisdiction`, §17 «Manner in which the Court takes Jurisdiction») lista la jurisdicción originaria como UNA categoría más del modo de acceso, junto a certiorari/appeal/error/certification; Marbury v. Madison (originaria) ESTÁ en la base, codificado por el writ (mandamus). SCDB INCLUYE la originaria y le asigna petitioner/respondent; solo difiere en cómo codifica el modo de acceso y deja partyWinning INDEFINIDO fuera del mérito (que es OTRA variable). «SCDB no computa quién ganó en no-mérito» ≠ «SCDB excluye el caso».
**Diagnóstico / evidencia:** `confirmado_cuantificado` (H165, en disco sobre csjn_casos.csv). `is_originaria=1` = 546 fallos; `is_originaria=1 ∩ is_merit=1` = **0** (exclusión en bloque confirmada — coincide con cómo Guillermo armó el golden). Desglose por `outcome` de las 546: **379 NO-fondo** (281 competencia + abstracto/desestima/cautelar/sin_dispositivo) — exclusión CORRECTA — y **167 DE FONDO** (96 hace_lugar + 68 rechaza + 2 procedente + 1 confirma) — exclusión INDEBIDA: son sentencias donde la Corte resuelve el FONDO en instancia originaria. De las 167, **153 tienen Provincia/Estado en la carátula** = el Estado-litigante de H1–H5 en su forma más pura (Estado demandado de origen, no recurrente de un extraordinario), hoy fuera del universo de mérito y del golden.
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** sobre csjn_casos.csv: `is_originaria=1 ∧ outcome∈MERIT_OUTCOMES → is_merit=1`; medir el delta (≈167) y verificar que las 379 no-fondo siguen en `is_merit=0`. El golden M20 (partyWinning) se RE-CODIFICA sobre el universo ampliado (las 167 entran como mérito; codificar `parte_ganadora` a mano para ellas) y se re-computa κ.
**Estado del fix:** aplicado (H169). **La «UNA palanca» era falsa:** el eje NO estaba solo en el guard #1 de B119 (`is_merit`) sino en DOS capas — `is_merit` (parser) Y `es_revision_fondo` (deriver `derivar_recursos.py`), que también hardcodeaba «no» para toda originaria. Y los verbos NO estaban: la originaria resuelve la demanda (hacer lugar / rechazar), no revisa un inferior (confirma/revoca/deja_sin_efecto que trae `outcome`). Condicionar solo el guard #1 al `outcome` habría dejado el deriver inconsistente y no habría capturado los verbos correctos.
**Fix aplicado (H169):** detector nuevo `es_de_fondo(considerando, por_ello)` en `clasificador_disposicion.py` (v1.09→v1.10, módulo hoja que solo importa `re`), reusado en las DOS capas para consistencia: (1) importado por `parser.py` (v22.0→v23.0) → `if is_originaria: is_merit = int(es_de_fondo(...))`; (2) usado por `es_revision_fondo` (gana param `considerando`, `derivar_recursos.py` v0.5→v0.6, backward-compat 3-args). Detector = split de `RE_DEMANDA`: grant (`hac\w+ lugar`|`admit\w+`) + reject (`rechaz\w+`|`desestim\w+`), con {0,30} de interposición («la presente demanda», «en todas sus partes la demanda»), verbos de fondo extra (inconstitucionalidad / nulidad-decreto / condena / ejecución), y asimetría: grant⇒fondo siempre, reject⇒fondo salvo INADM en considerando. Reusa el `norm()` \xad-aware del módulo (resuelve el soft-hyphen sin reinventar `_unhyphenate`) y los guards `RE_B107_NEG_HACER_LUGAR` + excepción. NO toca `disposicion()` (verbo congelado, blind 0.930). El estimador naive del diagnóstico (167 por `outcome∈{hace_lugar,rechaza,…}`) se refina a **133** exigiendo el fraseo de grant/reject de la demanda (no un hacer-lugar a una excepción/cautelar). **Medido en disco:** 133/546 originarias-de-fondo (89 grant + 44 reject); `is_merit` 2870→3003, `es_revision_fondo` 2816→2949; 0 no-originarias tocadas; consistencia `is_merit`⟺`es_revision_fondo` en las 546 = True. Validación: `check_regresion` [CLEAN] 5/5 (re-golden consciente — solo `csjn_casos.csv` [133] + `csjn_casos_votos.csv` [denormalización 662 + cascade tipo_voto 13]; textos/zonas/editorial byte-idénticos); `confirmar_scope_b136` [OK] (cascade confinado a las 133); `--verify [CLEAN] 64`; commit `10f2c5c`. **Cascade → B137:** las 13 filas de tipo_voto reclasificadas (`indeterminado→D`) destapan un error silencioso pre-existente de `clasificar_tipo_voto` (ver B137). **Pendiente:** κ ciego nuevo de `es_de_fondo` sobre muestra de originarias antes de republicar Dataverse (M35-④).
**Constancia H176 (v1.14):** `_DEM_FONDO` gana «impugnación» — sinónimo funcional de demanda/pretensión en la originaria contencioso-administrativa; gap hallado por la re-estratificación B139. Gemelos San Juan c/ AFIP-DGI leídos contra el `.md` (330_p1927 reject/INADM=False + 330_p2478 grant), ambos mérito real, ambos coincide-en-error invisibles a la divergencia. Riesgo acotado con dato: la palabra aparece en el pe de solo 3/589 originarias (los 3 leídos; ancla no-op 331_p2769). Flip-set exacto {1927, 2478} verificado bimodal (poc_b136_impugnacion.py, scripts/diagnostico/H176/): is_merit 3008→3010, gate=si 2948→2950, divergencia 216 sin cambio; disposicion() 0 diffs / clave n300 byte-idéntica (RE_DEMANDA es regex aparte). Golden re-congelado (2 filas casos + 13 votos), manifest [CLEAN] 64. Riesgo residual documentado: tomos futuros con «impugnación» procesal (liquidación/pericia) entrarían por la rama grant sin red — testigo nuevo a leer si aparece; M43 vigila.

**Referencias cruzadas:** REABRE/REFINA **B119** (su guard #1 `not is_originaria` es el que sobre-excluye). **B112** (doctrina originaria=proceso, no mérito — sigue válida; el matiz nuevo es que un proceso originario SÍ puede tener una disposición de fondo). **M20** (golden de partyWinning a re-codificar). **M32** (las 153 partes con Estado son tesis-central y hoy quedan fuera del universo). **B135** (is_originaria subdetecta — si se cablea, más originarias entran al pool). Sin ID histórico.
**Observación lateral (H171, teórica, no muerde hoy):** `RE_FONDO_EXTRA_GRANT` cubre «declarar la inconstitucionalidad» y «declarar la nulidad de…» pero NO «declarar la **invalidez** de…». No morde mientras el `pe` traiga también «hacer lugar a la demanda» (ruta grant-demanda llega antes — verificado en 337_p813 Johnsondiversey, acierto del gate); mordería solo en una originaria que declare invalidez SIN esa fórmula. Anotado para el eventual afinado de `es_de_fondo` junto con el κ ciego pendiente.

### B138 — `RE_RECHAZA_REC` sobre-dispara en la denegatoria de acceso pura → `es_revision_fondo=si` espurio — CERRADO H175

**Componente:** deriver (`clasificador_disposicion.py`, regla `RE_RECHAZA_REC` → `confirma`).
**Origen / fuente del diagnóstico:** H170 (D1, mecanismo M5 de la taxonomía de M39).
**Causa raíz:** `rechaza…{0,40}(recurso|queja)→confirma` es doctrina válida para el REX tratado al fondo (rechazo = deja firme), pero matchea igual «se rechaza la queja / el recurso de hecho» = gatekeeping puro sin tratamiento del mérito. Los guards del gate (competencia / inoficioso / nulidad_concesion) no lo cubren. `parte_ganadora_regla` proyecta el FP a `recurrente_pierde` y `es_revision_fondo` lo cuenta como fondo.
**Diagnóstico / evidencia:** `confirmado_cuantificado` (**CORPUS-WIDE, H171**) — **cardinalidad total = 19, invisibles a D1 = 0** (medido con `cardinalidad_gate.py` v0.2, detectores reales; ancla 19/19 de M5 [OK]). La invisibilidad temida NO existe empíricamente: cuando el `pe` dice «se rechaza el recurso/queja», el parser lee el mismo texto y da `outcome=rechaza` (nunca `confirma`) → el mecanismo SIEMPRE diverge y D1 lo vio completo. Composición por objeto del match: **queja 9 + recurso de hecho 1** (denegatoria de acceso clara) · **recurso 9** (7 REX, 2 ordinarios) · 1 reposición dentro de los 9 (procesal). Testigos leídos contra el `.md` (4 acumulados): `329_p4083` y `330_p826` (H170, gatekeeping puro) + **`330_p1205` (H171: considerando de UNA línea — «el recurso extraordinario es inadmisible, art. 280 CPCCN» — 280 disfrazado de «rechaza»)** + **`348_p747` (H171: remisión al dictamen que funda en falta de fundamentación autónoma art. 15 ley 48 y opina «mal concedido»)** — los 4 son FP del gate. IDs completos: 329_p4083, 329_p4783, 330_p826, 330_p1205, 330_p1534, 330_p1564, 330_p3657, 330_p3801, 330_p4549, 330_p4891, 331_p1284, 331_p2567, 331_p2621, 332_p1406, 334_p1302, 340_p725, 340_p1068, 342_p1524, 348_p747. **Residuo sin leer: los 2 ordinarios (`334_p1302` «rechaza el ordinario + declara desierto», `342_p1524` «rechaza el ordinario de apelación del Estado Nacional») — únicos candidatos a `confirma` CORRECTO (el ordinario es apelación plena; rechazarlo puede ser confirmar en el fondo) — + 4 REX restantes.** Los 19 tienen `gate=si` y `parte_ganadora=recurrente_pierde` hoy.
**Validador propuesto:** ~~medición corpus-wide~~ **EJECUTADO H171**; **residuo de los 2 ordinarios ADJUDICADO H172**. `334_p1302` (Mezzadra c/ EN, 3ª instancia ordinaria: cons. 7° «cabe ingresar… en el examen del planteo», revisa responsabilidad estatal por morosidad judicial — «rechaza el ordinario» ≡ confirma en el fondo) y `342_p1524` (Deutsche Rück c/ Caja Nac. Ahorro: la mayoría escribe «rechaza el recurso ordinario», los votos Rosenkrantz y Rosatti escriben «confirma» para el MISMO resultado — equivalencia rechaza≡confirma TEXTUAL dentro del fallo) → **ambos ACIERTO del gate**. **B138 = 17 FP reales (REX/quejas/recurso de hecho) + 2 aciertos ordinarios.**
**Fix aplicado (H175, clasificador_disposicion v1.11→v1.12):** guard en `es_revision_fondo` (patrón B119/B131, verbo intacto): si `disp=confirma` llegó por el FALLBACK (ningún patrón de DISP matchea) ∧ `RE_RECHAZA_REC` ∧ objeto INEQUÍVOCO de acceso (`RE_RECHAZA_ACCESO`, lista POSITIVA: queja / recurso de hecho / recurso de queja / reposición) → `no`. **El diseño v1 (lista negativa: suprimir todo salvo ordinario, 17 flips) se DESCARTÓ pre-instalación** al leer los 4 testigos no-leídos contra el `.md`: la clase «se rechaza el REX» es HETEROGÉNEA — `330_p3801` (Minaglia, Fallos 330:3801) es FONDO REAL (dispositivo MIXTO: mal concedido ×2 + «bien concedido»/«ingresando al fondo del agravio» en el 3º, art. 18 CN en 4 considerandos, 2 disidencias → evidencia B142) y `331_p2567` (Espejo Sola) borderline inclinado a fondo (cons. 4º trata un agravio en sustancia); vs `331_p2621` (insuficiencia, remisión a dictamen) y `330_p4891` (reposición encubierta: el pe dice «el recurso de fs. 34» pelado — objeto genérico ambiguo, fuera de la lista a propósito) = acceso puro. La excepción del ordinario va POR OBJETO TEXTUAL, NO por `via_recurso` (FP conocido de la columna: 330_p826 via=ordinario siendo queja pura — mismo modo que 331_p1262/B139b). **Contabilidad 19/19:** 11 FP corregidos (flip-set exacto, PoC corpus-wide + verificación bimodal en disco) + 2 aciertos ordinarios (si) + 4 FP RESIDUALES documentados (1205, 747, 2621, 4891 — límite del guard; su tratamiento exigiría señal de considerando y roza B142) + Minaglia (si, correcto) + 2567 (si, sin daño). Validación: divergencia M39 219→208; `disposicion()` 0 diffs sobre 5697 (verbo intacto); `parte_ganadora` 0 cambios (residual: los 11 quedan `recurrente_pierde` — deriva del verbo lockeado; partyWinning solo interpretable bajo gate=si); is_merit del parser 0 ripple (importa `es_de_fondo`, intacto); gold n300 no tocado. Verificador: `scripts/diagnostico/H175/poc_b138_flips.py` (bimodal pre/post rederivación).
**Estado del fix:** APLICADO H175 (v1.12). Restricciones históricas que rigieron el diseño — Restricción dura: `disposicion()` está LOCKEADA (blind 0,930) → **preferir el patrón B119/B131: guard nuevo en `es_revision_fondo`** (denegatoria-de-acceso → no), verbo intacto, sin re-validar el blind. **Restricción nueva (H171): el guard debe discriminar POR OBJETO — queja/recurso de hecho/reposición → no es fondo; REX requiere discriminador propio (280/remisión-mal-concedido vs. REX tratado al fondo), NO barrer todo `RE_RECHAZA_REC`.** **Restricción H172: EXCLUIR `via_recurso=ordinario` del barrido** — en el ordinario «se rechaza el recurso» ES la disposición de mérito (la Corte opera como tribunal de apelación plena; Deutsche Rück da el par mínimo rechaza≡confirma para el test del guard). Si se toca la regla misma → re-validación held-out completa obligatoria. Impacta `parte_ganadora` (re-κ parte).
**Referencias cruzadas:** M39 (M5), M25/κ-parte, B119/B131 (patrón guard-en-gate). H170, H172. Sin ID histórico.

### B141 — Falso terminador de oración en el chunk de `_barrer`: inicial anonimizada / numeral romano a fin de línea truncaba el dispositivo — CERRADO H174

**Componente:** parser (`_barrer`, chunk del dispositivo). NO el detector: `es_de_fondo` v1.10 resultó INOCENTE (PoC sobre el texto completo de 3894 → `True`; los 3 candidatos de H173 descartados: `rechaz\w+` cubre el infinitivo, `finditer` barre todo el pe, ningún guard suprimía).
**Causa raíz (H174, verificada contra código):** el chunk corta en la primera línea terminada en `.` (v23.1 L3102). Una inicial anonimizada («...sus hijos E.»), la inicial de un juez o parte («Eugenio R.», «Dolores G.») o un enumerador romano a fin de línea («se resuelve: I.», «...Nación); II.») actúa como falso terminador: partía el dispositivo escondiendo (a) el verbo de fondo al detector, (b) la granularidad al cascade de outcome, y (c) el marcador performativo a la regla P — tercera cara descubierta al validar: 334_p1047, el «: I.» ocultaba «Se revoca» → chunk no-performativo → fallback al pick argumental equivocado, que además ROBABA el cierre del considerando (wc 2471→2629 al sanar).
**Cardinalidad (H174, cerrada corpus-wide):** firma de dos niveles (inicial suelta ∪ numeral romano) = 16 hits → 14 truncamientos reales + 2 FP de firma (fines genuinos en inicial: 332_p238 «M. E. A. V.», 340_p397 «Sala B.»); los 14 adjudicados contra texto fuente. Mérito perdido por el mecanismo = **2 exactos** (329_p3894, 341_p1148 — «se resuelve: I.» le comió el dispositivo entero, «Hacer lugar a la demanda» c/ INAI).
**Fix aplicado (H174):** parser v23.1→v23.2 — `RE_FALSO_TERMINADOR` + peek `_proxima_linea_es_firma` (reusa `linea_es_firma_de_juez`, fuente única): la línea en falso terminador NO corta salvo que lo próximo con contenido sea firma (freno anti-contaminación para los 2 fines genuinos). **ACOPLE embarcado ANTES:** `clasificador_disposicion` v1.10→v1.11, guard `RE_FONDO_IN_LIMINE` en la rama reject de `es_de_fondo` — el rechazo «in limine» de la demanda es UMBRAL (falta de caso justiciable, Fallos 325:474), no fondo; testigo adjudicado 330_p3777 (cons. 5º-8º): sin guard, destapar «Rechazar in limine la demanda» fabricaba 1 FP de mérito (INADM no cubre falta-de-caso). Guard no-op sobre el corpus pre-fix (A/B módulo-vs-módulo, 0 flips en 589 originarias) y endurece 5 'no' que dependían de INADM (329_p1675, 329_p2754, 330_p3109, 331_p1364, 337_p627; cubre comillas OCR).
**Validación (H174, en disco):** `_barrer` de producción viejo-vs-parcheado sobre los 14 bloques fuente (el viejo reproduce el CSV = fidelidad; el nuevo recupera 12, genuinos byte-idénticos) + corrida completa + `verificar_b141_post.py` + diff contra golden 100% adjudicado: 13 `por_ello` extendidos (12 familia + 1047), is_merit flips EXACTOS {329_p3894, 341_p1148} 0→1 (3006→3008, coherente bicapa), 330_p3777 sostenido en 0 por el guard EN PRODUCCIÓN, outcome flips solo en familia (3894 hace_lugar→rechaza = mejora; 1148/4526/1047 → B142), zonas/editorial byte-idénticos. Divergencia M39 = 219 sin cambio. Golden re-sellado, recursos + materia re-derivados, manifest [CLEAN] 64. + Fix infra: stdout/stderr `errors="replace"` (UnicodeEncodeError cp1252 bajo stdout REDIRIGIDO, latente en todas las versiones — reproducido sobre v23.1 intacta; a consola directa PEP 528 lo tapaba).
**Residuales (adjudicados, NO de este fix):** 333_p1951, 343_p2080, 334_p1237, 330_p563 y la medida 3 de 344_p274 = truncamiento por PRESUPUESTO (banner partido en 3 líneas físicas que drena el chunk, o dispositivo largo) → clase M21 Fase 3, encolados en su nota H174. 2080/1237 ganan cola de banner cosmética (norm() enmascara la terna downstream). 338_p699: su mérito lo bloquea `is_originaria=0`, no el truncado (EXTRA_GRANT ya matcheaba sobre el trunco) → candidato post-B010.
**Referencias cruzadas:** B135 (el ripple que lo expuso), B136 (detector compartido), M39 (divergencia verificada estable; constancia H174), M21 (residuales de presupuesto → Fase 3), **B142** (dispositivos mixtos, destapado por este diff), post-B010 (candidatos FN is_originaria). Scratch: `scripts/diagnostico/H174/` (verificar_b141_post, pocs, backups PRE, corrida_v232.log). H172, H173, H174. Sin ID histórico.

### B143 — FP latente del gate: «nulidad de todo lo actuado» (nulidad DE ACTUACIONES) cuenta como fondo vía el alt window-free de DISP — CERRADO H177 · EXTENDIDO v1.18 H181

**Componente:** deriver (`clasificador_disposicion.py`) — eje gate (`es_revision_fondo`), NO el verbo.
**Fix aplicado (H177):** guard del gate v1.15 (patrón B119/B131, verbo intacto): `disp=="nulidad" ∧ RE_NULIDAD_ACTUADO ∧ ¬RE_ABSOLUCION → "no"`. Prerequisitos cumplidos: 16 lecturas contra el `.md` (extraídas a `scripts/diagnostico/H177/`, adjudicadas caso a caso con Guillermo) + solapamiento con gold n300 = **0**. Adjudicación: **15 FP procesales** (6 in-forma-pauperis/asistencia ineficaz [incl. 330_p5052 Domínguez: «desde la sentencia» pero retrotrae por defensa ineficaz, no sustituye] · 4 juzgado incompetente/avocación · 1 inexistencia de caso art. 116 [332_p1823 PROCURAR, sin controversia = umbral, coherente con B141] · 4 vicio de trámite) + **1 acierto** (330_p399 López, sustitutiva con absolución → cubierto por la excepción RE_ABSOLUCION). Corrección al diagnóstico H176: eran 14 invisibles + 2 ya divergentes (347_p327, 348_p1152, is_merit=0). Superficie del alt = 17; el 17º (333_p405, disp=revoca) queda fuera por el ancla disp==nulidad. Validación: PoC bimodal `poc_b143_guard.py` (candado de versión) PRE+POST verdes en disco; flip-set EXACTO 15 si→no, 0 no→si; gate=si 2950→**2935** · divergencia 216→**227** (+13 expuestos lado parser → paso 3, −2 salen) · parser 0 ripple ([CLEAN] sin re-golden) · clave n300 byte-idéntica (blind 0,930 vigente) · manifest [CLEAN] 64. Residual estilo B138: `parte_ganadora=recurrente_gana` queda en los 15 (deriva del verbo lockeado). RE_NULIDAD_ACTUADO duplica el alt de DISP verbatim (dedup pendiente, mismo estatus que RE_NULIDAD_CONCESION → D3/M40).
**Origen / fuente del diagnóstico:** H176 — destapado por el CRITERIO DE CODEBOOK fijado por Guillermo al adjudicar 348_p1352 (Pereyra): **nulidad DE LA SENTENCIA (vicio de la decisión, subsumida en la apelación — art. 253 CPCCN) = fondo · nulidad DE ACTUACIONES/procedimiento (vicio in procedendo, retrotrae el trámite aunque barra la sentencia) = procesal.** Coherente con Rivera 333_p1152 (H172, nulidad por vicio pupilar = acierto en 'no').
**Causa raíz:** el alt window-free `nulidad de todo lo actuado` de DISP (correcto como caseDisposition=nulidad) arrastra gate=si por `nulidad ∈ _FONDO`, pero bajo el criterio nuevo la mayoría de esa fórmula es retrotraer-el-trámite (procesal), no revisión de fondo. Mismo patrón conceptual que B119/B131: verbo-de-fondo ≠ revisión-de-fondo.
**Diagnóstico / evidencia:** `confirmado_cuantificado` (H176, PoC read-only): **16 casos** disposicion=nulidad vía el alt, TODOS gate=si, TODOS coincide-en-error candidatos (outcome del parser acompaña) → **invisibles a la divergencia M39**. Familias por contexto: in-forma-pauperis/voluntad recursiva (329_p1794, 330_p487, 330_p4925, 333_p1671 — patrón Pereyra), actuado ante juzgado incompetente (334_p1458, 337_p97, 345_p191), inexistencia de «caso» art. 116 (332_p1823 — primo del in-limine B141), retrotraídos varios (330_p1169, 330_p5052, 339_p656, 344_p163, 344_p1259, 347_p327, 348_p1152). **Contraejemplo que PROHÍBE guard ciego: 330_p399** («nulidad de todo lo actuado Y SE ABSUELVE», art. 16 segunda parte ley 48 — sustitutiva con absolución = fondo indiscutible).
**Validador propuesto:** leer los 16 contra el `.md` (extraer_caso) ANTES de diseñar; verificar solapamiento con el gold n300 (si alguno está en la clave, el κ-gate 0,946 ya incorpora codificación humana de estos casos — respetar o re-mapear conscientemente).
**Estado del fix:** no diseñado. Candidato: guard del gate estilo B119/B131 (verbo intacto) con señal de excepción para sustitutivas (absolución / art. 16). NO abrir sin las 16 lecturas.
**Referencias cruzadas:** B119/B131 (patrón guard-en-gate), B141 (umbral/falta de caso), B142 (mixtos), M39 (invisible al instrumento), M43 (re-κ medirá el eje post-fix), criterio de codebook H176 (registrado también en B139). H176. Sin ID histórico.

**Constancia H181 — extensión v1.18 (la clase 333_p405, materializada):** el pe completo de Pereyra `348_p1352` (destapado por M21 F3) muestra «se deja sin efecto **todo lo actuado** con posterioridad a la notificación…» = nulidad de actuaciones bajo `disp=grant_remand_implicito` (verificado en disco: el remand «vuelvan los autos… conforme lo decidido» lo metía en `_FONDO`), fuera del ancla `disp=="nulidad"` de v1.15. Guard espejo v1.18: `disp ∈ {grant_remand_implicito, deja_sin_efecto} ∧ RE_DSE_ACTUADO ∧ ¬RE_ABSOLUCION → no`. Superficie corpus-wide de `RE_DSE_ACTUADO` medida sobre `norm(pe)` ANTES de cablear = **exactamente 1 = el testigo** (0 lecturas nuevas). Método: sobre el pe CRUDO la superficie da 0 — el guión de corte «efec- to» derrota la regex; medir siempre sobre norm. Bimodal verde (control sin-guard = si = el FP que el golden habría consagrado — lógica de orden (a) de esta entrada, aplicada por segunda vez).


### B019 — `detectar_fin_real` off-by-one en firmas multilínea — CERRADO H223

**Componente:** parser.
**Fix aplicado (H223, parser v42.2, commit H223-01):** helper `_es_continuacion_firma(lines, k)` (≤ 60 caracteres, `_RE_FIRMA_COMPLETA`, NO `linea_es_firma_de_juez`) aplicado una sola vez en `procesar_archivo` sobre el fin que devuelve `detectar_fin_real`, un renglón como máximo, sin pasar el techo de la cascada; el techo se extrajo verbatim a `_limite_adelante_fin_real` (fuente única, valor idéntico, decisión del operador). `jueces_csjn.csv` y `hay_juez_conocido` intactos. Validación: harness A/B sobre `parser.main()` real (`scripts/diagnostico/H223/harness_ab.py`, gitignoreado), E0 brazo A byte-idéntico al publicado y al golden; superficie en disco 40 (22 `firma_actual`, 7 `sumario_siguiente`, 11 `caratula_siguiente`), igual al sandbox, todos a un renglón; corpus-wide 1571 pares, censo de las 103 continuaciones distintas 100 % firma (incluye 112 de la familia B183). Flip-set sellado 40, 0 fuera del set: `linea_fin_real` +1 en 40, `n_jueces` +1 y juez agregado en `posiciones` en 38, `jueces_desconocidos` limpiado en 22, `is_full_bench` en 16 por aritmética de `int(n_titulares == 5)`, `voting_pattern` flip único 338_p1060 `unanime` → `segun_su_voto`, `n_votos_svoto`/`n_disidencias`/`outcome`/`pista_fin` sin movimiento. Sub-clase separada en la adjudicación: 330_p963 y 330_p1564, la firma partida es la del voto separado que cierra el fallo y el panel ya estaba completo (solo `wc_voto` +1). Residual registrado, no abierto: 338_p1060 y 329_p5210 tienen un voto entero detrás de la firma partida que sigue fuera del bloque (H227, auditoría FABLE-03: el residual es de 7 fallos, no 2, y tiene número propio, B196). Informe `informe_u1.md` y adjudicación `adjudicacion_u1.csv` (entregados fuera del repo, carpeta gitignoreada).

*Entrada histórica:*

**Componente:** parser.
**Origen / fuente del diagnóstico:** F010 (BITACORA sesión 2026-05-09,
línea 631).
**Causa raíz:** no diagnosticada al nivel de mecanismo. Caso paradigmático
`339_p1648`: la firma se extiende líneas 26598-26599 con silabación
("Juan / Carlos Maqueda."). `detectar_fin_real` reporta linea_fin_real=26598,
omitiendo la segunda línea de la firma.
**Diagnóstico / evidencia:** caso testigo `339_p1648`. Detectado por la
alerta `firma_multilinea_partida_por_fin_real` del detector de borde
inferior del auditor.
**Estado de verificación:** `confirmado_caso_testigo` — 9 testigos: 339_p1648 (original) + 339_p155, 339_p680, 340_p403 (H221, "Juan ⏎ Carlos Maqueda") + 341_p726, 343_p1758, 344_p66, 344_p3695 y 344_p1030 (H221, adjudicación 2018-2021: el último juez de la firma cae en una línea posterior a `linea_fin_real` y se pierde; 343_p1762 probable, sin leer). La clase es más general que Maqueda: cualquier último juez partido de línea. Los tres nuevos tienen la misma superficie "Ricardo Luis Lorenzetti — Elena I. Highton de Nolasco — Juan ⏎ Carlos Maqueda."; `linea_fin_real` (5888 / 25545 / 15143) termina antes de la firma y el panel sale con 2 jueces, sin Maqueda. Cardinalidad sin medir.
**Validador propuesto:** correr `auditar_fallo.py --random 50` con
detector de borde inferior activo y filtrar alerta
`firma_multilinea_partida_por_fin_real` para cuantificar magnitud. Plan. Alternativa H221: el cruce con sjconsulta (M66) detecta la clase sin auditor, como juez de más en SJ cuya firma está partida en el texto (los años bajados ya dan la lista).
**Estado del fix:** no diseñado. Prioridad alta según BITACORA.
**Referencias cruzadas:** F010. Sin §X.Y en PIPELINE. Sin ID histórico.

**CONSTANCIA H222 (auditoría FABLE-01, solo lectura; superficie en sandbox sobre el commit `aa4c742`, sin reproducir en disco local):**
- **Causa raíz (leída en código, reproducida con los predicados del parser importado).** Todos los patrones de `_meta/jueces/jueces_csjn.csv` exigen nombre y apellido. El renglón de continuación de una firma partida ("Carlos Maqueda.", "Rosatti.", "LORENZETTI.", "ARGIBAY.", "RAÚL ZAFFARONI.") no pasa `hay_juez_conocido` (L1095) y por eso tampoco `linea_es_firma_de_juez` (L2282, guard L2306). Esa invisibilidad corta `linea_fin_real` un renglón antes por tres caminos.
  - **Camino A, pista `firma_actual`.** `extender_firma` (L3284) avanza mientras `linea_es_firma_de_juez` sea True (L3295) y frena en la continuación. Testigos leídos 339_p155, 339_p680, 340_p403, 341_p726, 343_p1758, 344_p66, 344_p3695, 344_p1030.
  - **Camino B, pista `sumario_siguiente`.** `linea_es_header_sumario` (L2159) acepta "LORENZETTI." (cinco mayúsculas y punto) y su guard en `linea_es_header_sumario_guardado` (L2468) es `linea_es_firma_de_juez`, que falla por la misma raíz. Pista 3 ancla en la propia continuación. Testigo 329_p158, reproducido.
  - **Camino C, pista `caratula_siguiente`.** En la etapa B de `retroceder_frontera` (L3055), "RAÚL ZAFFARONI." pasa `_es_caratula_forma_frontera` (L3032). El guard v27.1 `_es_continuacion_wrap` (L3003) no lo protege porque exige que la línea anterior no cierre en punto, y "…— E." cierra en el punto de la inicial. Testigo 330_p4345, reproducido (`retroceder_frontera` → 1477).
- **Superficie.** Predicado, la línea `linea_fin_real` es firma y la siguiente no vacía mide 60 caracteres o menos, matchea `_RE_FIRMA_COMPLETA` (L1252) y no es firma. **40 casos**, 22 por A, 7 por B y 11 por C (lista en el informe FABLE-01, anexo A). El mismo predicado sin la condición de `linea_fin_real` da 1.571 pares firma+continuación corpus-wide. En los 400 revisados no hubo ninguno que no fuera firma.
- **Corrección de constancia.** 339_p1648, el testigo original, ya no exhibe el bug, porque su fin lo fija `marcador_apertura_siguiente` (lfr 26621) y publica nj 3 con Maqueda. 343_p1762 no es B019, es un apellido truncado por OCR (→ B182).
- **Residual de la clase (no lo cura el fix).** En 338_p1060 y 329_p5210 hay además un voto entero detrás de la firma partida (338_p1060, header "Voto del señor ministro doctor don Juan Carlos Maqueda" en L15306 de LibroVol338.2). Extender un renglón agrega solo la continuación y el voto sigue fuera del bloque.
- **Fix diseñado, no aplicado.** Helper `_es_continuacion_firma(lines, k)` con el predicado de la superficie, aplicado una sola vez al fin que devuelve `detectar_fin_real` (preferentemente en el caller, entre L4122 y la reconstrucción del bloque en L4133), un renglón como máximo y sin pasar `limite_adelante`. Se descarta ensanchar `jueces_csjn.csv` o `hay_juez_conocido` a apellidos solos, por el radio sobre sus consumidores (zonificador, B148, frontera, A001, RUIDO_FIRMA L1107, B169). Flip-set previsto 40, con `linea_fin_real` +1, `n_jueces` +1 y el juez agregado en `posiciones`. Flip de `voting_pattern` previsto solo en 338_p1060 (`unanime` → `segun_su_voto`, por el calificador de la continuación). `n_votos_svoto` sin movimiento. Implementación → H223 (FABLE-02).
- **Estado de verificación:** `confirmado_caso_testigo` (causa y tres caminos); cardinalidad 40 = `hipotesis_no_verificada` hasta la superficie en disco.

### B032 — `RE_VOTO_HDR` requiere "Señor[es]" / "Vicepresidente" / etc. — CERRADO H063

**Componente:** parser.
**Fix aplicado (H063):** agregado `|l[ao]s?` al grupo de artículos en
`RE_VOTO_HDR` (L160) y `RE_DISID_HDR` (L165). Validación corpus completo:
+13 votos, +3 disidencias, 0 regresiones. Todos Argibay, tomos 329–332.
Impacto: corrección de `n_votos_svoto`/`n_disidencias` en 16 casos y
mejor delimitación de `texto_voto`. Filas de votos sin cambio (generadas
por `parse_firma`, no por RE_VOTO_HDR).

### M01 — Re-recorrer parser y actualizar PIPELINE.md — CERRADO H062

**Cerrado H062 (auditoría).** PIPELINE.md deprecado a `archivo/docs/PIPELINE_v1.md`.
El documento tenía valor como mapa de las cuatro etapas, pero las secciones de
bugs (§X.Y) quedaron obsoletas tras ~30 sesiones de desarrollo (H035-H061). El
conocimiento vivo de bugs migró íntegramente a DEUDA_TECNICA.md. Actualizar las
secciones de bugs requeriría trabajo de varias sesiones sin beneficio claro: la
fuente única de verdad ya es este archivo.

PIPELINE_HALLAZGOS.md también deprecado a `archivo/docs/` (el propio archivo
declaraba "cuando PIPELINE.md cubra las cuatro etapas, este archivo debería
archivarse").

### M05 — Verificación caso-a-caso de identidad de los 32 oks de XXI-v — CERRADO H062

**Cerrado H062 (auditoría).** Ya flagueado 15/5 para reconsiderar: la premisa
"probablemente son los mismos 32 casos" no se sostiene (direcciones opuestas),
y la identificación caso-a-caso es imposible sin git log de ese período. Cerrado
como no-resoluble. No tiene impacto operativo.

---

### M09 — Detección sin constraint de zona (deuda arquitectónica) — APLICADO H064

**Componente:** parser (loop principal de votos).
**Origen / fuente del diagnóstico:** H063 (diagnóstico B010).
**Descripción:** el zonificador crea zonas (dictamen, mayoria, voto,
disidencia, editorial) pero el loop principal de detección de votos (L2256-2289)
solo excluía `lineas_dictamen`. Zonas como `residuo_caso_anterior`, `sumario`,
`epilogo` y `header_pagina` no se filtraban.
**Fix aplicado (H064):** nuevo set `lineas_excluir` derivado de `_zonas_linea`
(todo lo que no esté en `{apertura, cuerpo, dispositivo, firma, voto_separado}`).
Reemplaza `lineas_dictamen` en el skip del loop.
**Validación:** 0 regresiones sobre 5667 fallos (poc_m09.py). ~500K líneas
ahora protegidas (155K sumario, 137K header_pagina, 107K residuo, 100K epílogo).
**Impacto directo:** ninguno (los regex actuales no matcheaban en esas zonas).
**Impacto preventivo:** protege B010 y futuros regex más permisivos contra
FP en zonas no-fallo.
**Pendiente:** extender constraint a otros detectores (apertura, dispositivo,
considerando) cuando se justifique. `_encontrar_zona_fallo` no puede usar
zonas (corre antes del zonificador).

---

### M16 — Refacción del explorador Streamlit para auditoría a ojo — CERRADO H186

**Origen:** H093. El explorador (`scripts/explorador/`, Streamlit) quedó desactualizado tras las categorías nuevas de filtro (causa_inadmisibilidad, queja, cuestión federal) y ya venía recargado de filtros; dudas de escalabilidad (Streamlit re-ejecuta todo el script ante cada widget, muchos filtros degradan UX y latencia).
**Propuesta:** refaccionarlo orientado a **auditoría a ojo** en vez de a apilar filtros. Modo «un caso a la vez» con texto completo (considerando+por_ello, estilo `extraer_caso.py` pero en navegador), navegable filtrando por outcome/causa_inadmisibilidad; separar el modo exploración-masiva del modo auditoría-de-precisión. Habilita la validación pendiente de la cola (B100) sin scripts ad-hoc.
**Estado:** PARCIAL (H096). `scripts/explorador/exploradorv6.py` agrega los filtros de las categorías nuevas (`causa_inadmisibilidad`, `es_queja`/`queja_resultado`, `tipo_cuestion_federal`, `apertura_tipo`, `tribunal_origen_status`, flags is_*/dictamen, filtro por juez, rangos numéricos), todos autopoblados del CSV (sin listas hardcodeadas). Sidebar reorganizado en grupos colapsables (Búsqueda / Clasificación / Proceso / Panel / Métricas) + contador y «limpiar filtros»; toggles de zona movidos al panel de fuente del detalle. Tabs Tabla/Resumen (distribuciones de la selección) + descarga del subconjunto a CSV. El detalle (un caso a la vez) muestra el bloque `.md` completo coloreado por zona — cubre el «texto completo en navegador». PENDIENTE: separación explícita modo masivo / modo auditoría-de-precisión; panel inline del considerando+por_ello completos (hoy se ven vía el bloque `.md`, no como campo dedicado).
**Cierre (H186):** `scripts/explorador/exploradorv8.py` cierra los dos pendientes: (1) tab Auditoría = modo auditoría-de-precisión separado del masivo (banderas precomputadas con conteo y click-para-filtrar, muestreo aleatorio reproducible por seed, marcado TP/FP/dudoso con export a CSV — las marcas viven en la sesión del navegador, descargar antes de cerrar); (2) panel inline del considerando/por_ello/firma COMPLETOS desde `csjn_casos_textos.csv` en el detalle (habilitado por el split H113; respeta M15: texto sin truncar). Además: joins graceful de los 4 sidecars del deriver, métricas `wcz_*`/`nseg_*` por zona con sliders bajo demanda, gramática de zonas con 14 banderas (poblaciones nuevas → M45), detalle en tabs con la fuente a ancho completo, README en `scripts/explorador/`; (3) v8.1 misma sesión: tabla multi-selección (los ticks eligen, no abren — semántica corregida) + export de casos crudos `.md` (anclaje canónico source_file+líneas, lección B102) + reporte de auditoría `.md` (filtros+banderas+muestra+marcas+crudos) como insumo directo de la sesión H siguiente. La duda de escalabilidad (H093) se mitigó (expanders colapsados, sliders solo para zonas elegidas), no se eliminó; si duele, el paso siguiente es el lazy-load de textos (M45, segunda parte).
**Referencias cruzadas:** H093, H096. B100. M15. H186, M45.

### B063 — Conjueces faltantes en JUECES_CONOCIDOS ✓ CERRADO
**Componente:** parser.
**Origen:** sesión H042, análisis de desconocidos post-fix B055.
**Causa raíz:** `JUECES_CONOCIDOS` no incluía conjueces frecuentes.
**Fix aplicado (H043, commit `8a2558e`):**
- 10 conjueces agregados: Najurieta (8), Alcalá (9), Morán (7),
  Tyden de Skanata (5), Poclava Lafuente (3), Pereyra González (5,
  corregido PEREIRA→PEREYRA), Ferro (5), Pacilio (6), Argañaraz (4),
  Mill de Pereyra (2, nueva).
  Moliné O'Connor excluido: destituido 12/2003, no puede ser conjuez.
- Apellidos sincronizados en `_RE_FIRMA_COMPLETA`.
- Fix cosmético línea 550: `j["nombre"].split(" (")[0].lower()` para
  que el filtro de desconocidos no deje pasar nombres con sufijo "(conjuez)".
**Resultado:** 40 mejoras n_jueces (↑40, ↓0), +55 votos, sin_firma 425→422.
**Estado del fix:** aplicado y validado (PoC v2 con comparación campo a campo).
---
### B064 — LUIS CÉSAR OTERO no matchea pese a estar en JUECES_CONOCIDOS ✓ CERRADO
**Componente:** parser.
**Origen:** sesión H042, análisis de desconocidos.
**Diagnóstico (H043):** no era problema de encoding. Era el bug cosmético
en línea 550 de `parse_firma`: el filtro de desconocidos comparaba
`"otero (conjuez)" in "luis césar otero"` → False. Otero sí matcheaba
en JUECES_CONOCIDOS (10 casos reconocidos).
**Fix:** resuelto como parte de B063 (fix cosmético línea 550).
**Estado del fix:** cerrado (commit `8a2558e`).
---
### B066 — RE_VOTO_HDR/RE_DISID_HDR: "juez/jueza" requiere filtro posicional — INVALIDADO
**Componente:** parser.
**Origen:** sesión H043, Fase 2 inventario de headers.
**Diagnóstico original (H043):** inventario del corpus mostraba ~85 headers de
voto/disidencia con "juez/jueza" en vez de "Señor Ministro". Agregar
`Juez(?:as?|es)?` al grupo de títulos causaba regresiones (sin_firma +19).
Se estimó que un filtro posicional (post-firma) resolvería el problema.
**Invalidado (H044):** PoC empírico con regex ampliado restringido a zona
post-firma encontró 42 matches, de los cuales **42/42 son citas
jurisprudenciales** (texto corrido que cita votos de otros fallos), no
headers de sección. Diagnóstico de contexto ±5 líneas confirmó que ninguno
es un header real: todos son mid-sentence wraps de OCR tipo
"(Fallos: 328:3312, voto del juez Fayt)." o "voto del juez Lorenzetti,
considerando 6°).".
Los ~85 "headers reales" del inventario H043 eran en su mayoría citas.
**Impacto real:** ~0 headers recuperables con filtro posicional.
**Estado:** INVALIDADO. No requiere fix. B066 no existe como fue estimado.
**Lección:** validar matches contra contexto real antes de estimar impacto.
**Referencias:** H043 Fase 2, H044 PoC A + diagnóstico de contexto.

---
### B067 — Tier 3: dispositivo retry sin techo ✓ CERRADO
**Componente:** parser (`procesar_archivo`, búsqueda de dispositivo).
**Origen:** sesión H044, análisis arquitectónico de segmentación por zonas.
**Causa raíz:** cuando `inicio_votos_indiv` cae antes del dispositivo real
(por votos-antes-de-dispositivo o residuo de fallo anterior no recortado),
el techo trunca el rango de búsqueda del dispositivo. Tier 1 y Tier 2
buscan en rango vacío o insuficiente, y el caso queda como sin_dispositivo
aunque el "Por ello" existe más adelante en el bloque.
**Diagnóstico (H044):** 22 casos con votos detectados + sin_dispositivo.
17 de ellos tienen dispositivo presente pero bloqueado por el techo
(TECHO_CORTA). Dos patrones: (a) bloque corto que es un voto individual
completo (first_voto=1, apertura=None); (b) fallo largo con votos
separados antes del dispositivo colectivo.
**Fix aplicado (H044):** Tier 3 — si Tier 1+2 con techo no encuentran
NADA (por_ello_idx queda None), repetir Tier 1 sin techo sobre todo el
bloque. Solo se activa para casos que producirían sin_dispositivo.
Incluye fallback (primer candidato sin firma validada) como Tier 1.
**Resultado:** 17 mejoras (16 recuperan firma, 1 queda sin_firma).
sin_firma: 422 → 406 (-16). 0 regresiones (validado full corpus, 5702).
2 casos bonus no anticipados (347_p2160, 348_p728).
**Estado del fix:** aplicado y validado (PoC B067 full corpus).
**Referencias:** H044.

---
### B068 — Moliné O'Connor en JUECES_CONOCIDOS — CANCELADO

**Componente:** parser (JUECES_CONOCIDOS).
**Origen:** H045, visor explorador.
**Síntoma:** Eduardo Moliné O'Connor desaparece de `jueces` y
`jueces_desconocidos` en 3 casos donde aparece en `firma_raw`
(329_p3568, 329_p4178, 330_p224). `parse_firma()` pierde el nombre
por el apóstrofe en O'Connor que rompe el tokenizador de desconocidos.
**Cancelado:** Moliné O'Connor es PARTE (demandante) en 2 juicios
post-remoción (340_p1993 "c/ EN - M° Desarrollo Social",
347_p1673 "c/ Estado Nacional"). Agregarlo a JUECES_CONOCIDOS
haría que `linea_es_firma_de_juez()` matchee líneas de carátula
(la carátula contiene " - " que pasa la guarda `tiene_raya`).
Impacto: ±1 juez en 3 casos vs. 2 falsos positivos. No justifica.
**Detectado por:** visor explorador, búsqueda libre "Moliné".
**Estado:** CANCELADO.
**Referencias:** H045.

---
### B201 (antes B077, H066 a H068) — Quiebres de línea con guión rompen detección de outcomes — APLICADO H066

**Componente:** parser (classify_outcome).
**Origen / fuente del diagnóstico:** H066, análisis de 334_p256 ("mal con- cedido"
no matchea `mal concedid[ao]`).
**Causa raíz:** el texto digitalizado corta palabras con guión al final de
línea ("se deses- tima", "se revo- ca", "proce- dente", "mal con- cedido").
Los regex de OUTCOME_PATTERNS_DISPOSITIVO esperan palabras continuas y no
matchean las variantes rotas. El dispositivo cae en catch-all "otro", lo que
deshabilita la merit guard y permite que paso 3 (280/ac4) sobreescriba con
un outcome incorrecto.
**Diagnóstico / evidencia:** 37.3% de los fallos (2112/5667) tienen guión de
quiebre en por_ello_text. 150 rompen un outcome keyword. 85 cambiarían de
outcome de dispositivo con la normalización. 229 outcomes finales cambian
(simulación sobre CSV H065).
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H066):** función `_unhyphenate(text)` que aplica
`re.sub(r"(\w)[-\u00ad]\s+(\w)", r"\1\2", text)` — une quiebres tipográficos
sin tocar guiones legítimos (Buenos Aires-La Plata no tiene whitespace
después del guión). Aplicada en `classify_outcome` v12 (paso 0, antes de
regex matching) y en el fallback sin_dispositivo. No modifica el texto
almacenado en CSV, solo el usado para clasificación.
**Validación (H067):** re-run confirmado. otro: 1791→1668 (-123),
redistribuidos a outcomes correctos: procedente +51, confirma +17,
competencia +15, hace_lugar +11, 280 +18, ac4 +12, abstracto +3,
mal_concedido +1, originaria +1. Diverge de la simulación H066 porque
el re-run re-extrae texto desde .md fuente (más preciso que el CSV viejo).
**Referencias cruzadas:** H066, H067. Afecta B025 (falsos unánime), 280/ac4
(merit guard), sin_firma (indirectamente via outcomes).


### B202 (antes B078, H066 a H068) — RE_ACORDADA_4 no captura "art. N de la acordada 4/2007" — APLICADO H066

**Componente:** parser (classify_outcome, regex ac4).
**Origen / fuente del diagnóstico:** H066, auditoría de 40 ac4.
**Causa raíz:** las dos regex originales (RE_ACORDADA_4_CONSIDERANDO y
RE_ACORDADA_4_REGLAMENTO) exigen la secuencia "del reglamento ... acordada
4/2007". La Corte también usa la variante directa "art. N de la acordada
4/2007" (sin mencionar "reglamento"). Además, el año solo aceptaba "2007"
(4 dígitos), no la variante corta "4/07". Y "art." no matcheaba "arts."
(plural).
**Diagnóstico / evidencia:** 1 FN confirmado (333_p1235: "artículo 4º de la
acordada 4/2007, por lo que corresponde declarar inadmisible"). 4 borderline
(menciones contextuales que la regex captura: 339_p597, 342_p122, 344_p1783,
348_p1502) — revisar post re-run.
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H066):** tres cambios:
1. Nueva regex `RE_ACORDADA_4_DIRECTA`: captura "art. N de la acordada 4".
2. Año: `2007` → `(?:20)?07` en las 3 regex.
3. Guard: `4` → `4(?!\d)` para no matchear "acordada 47/91" etc.
4. Plural: `art\.?` → `art[s]?\.?` para matchear "arts.".
Agregada en classify_outcome (paso 3) y fallback sin_dispositivo.
**Validación:** 8/8 strings de prueba correctos. 34/40 actuales preservados.
6 FP fantasma (sin mención de ac4 en texto) quedan fuera. FN 333_p1235
recuperado.
**Validación (H067):** re-run confirmado. ac4: 40→52. 0 fantasmas
detectables (los 12 sin match en CSV truncado son textos donde la
mención aparece después de los 2000 chars — el parser clasifica con
texto completo). Los 6 fantasmas del CSV viejo desaparecieron (guard
`4(?!\d)` funciona). 4 borderline siguen como ac4.
**Referencias cruzadas:** H066, H067. Subsume el fix de regex parcial de H065.


### B203 (antes B079, H066 a H068) — MERIT_OUTCOMES incompleto en classify_outcome — CERRADO H067

**Componente:** parser (classify_outcome).
**Origen / fuente del diagnóstico:** H067, auditoría post re-run B077+B078.
**Causa raíz:** MERIT_OUTCOMES en classify_outcome solo contenía
{hace_lugar, procedente, revoca, confirma, nulidad}. Faltaban competencia,
abstracto, originaria, desistimiento. Estos outcomes de dispositivo eran
sobreescritos por 280/ac4 en paso 3 cuando el considerando mencionaba
art. 280 o acordada 4, aunque la mención fuera tangencial.
mal_concedido NO se agrega: puede coexistir legítimamente con 280/ac4
(la Corte declara "mal concedido" porque "es inadmisible art. 280").
**Diagnóstico / evidencia:** 5 casos afectados:
331_p1854 (280→competencia), 331_p2309 (280→abstracto),
330_p5158 y 338_p724 (280→originaria), 340_p251 (280→desistimiento).
Verificación: 3 mal_concedido+280 confirmados como genuinos (329_p292,
329_p437, 330_p88: el considerando dice "es inadmisible art. 280").
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H067):** MERIT_OUTCOMES ampliado a {hace_lugar, procedente,
revoca, confirma, nulidad, competencia, abstracto, originaria, desistimiento}.
Docstring de classify_outcome actualizado (v12b).
**Validación (H067):** re-run confirmado. 280: 296→291 (-5). competencia
577→578 (+1), originaria 158→160 (+2), abstracto 86→87 (+1),
desistimiento 9→10 (+1). mal_concedido 38→38 (sin cambio, correcto).
**Referencias cruzadas:** H067.


### B083 — considerando_text incluye residuo_caso_anterior — CERRADO H071

**Componente:** parser (extraer_considerando).
**Origen / fuente del diagnóstico:** H071, barrido diagnóstico de monstruos.
**Causa raíz:** `extraer_considerando()` (L703) excluía `lineas_dictamen`
pero NO `lineas_residuo`. `wc_mayoria` (L2554) sí excluía ambos.
Resultado: considerando_text capturaba sumarios, dictámenes PGN y headers
editoriales del caso anterior. En 161 casos wcC > wcM (72 sin dictamen).
Concentrado en competencia (26 casos) y otro (15).
**Fix aplicado (H071):** L2514: `_lineas_no_cons = set(lineas_dictamen) | lineas_residuo`.
1 línea. Validación: 0 outcomes cambiados, 617 wcC limpiados (todos Δ
negativos, min=-4640, mean=-116), 2 is_originaria FP corregidos
(329_p2469, 330_p1599: residuo mencionaba art. 117 / cónsul del caso anterior),
wcC > wcM: 161→0. 0 regresiones.
**Referencias cruzadas:** H071. B082.


### B084 — Tier 4 dispositivo "así se resuelve" — CERRADO H071

**Componente:** parser (detección de dispositivo).
**Origen / fuente del diagnóstico:** H071, clasificación de 37 sin_dispositivo+firma.
**Causa raíz:** 7 fallos usan "Lo que así se resuelve" / "Así se resuelve"
como cierre dispositivo en vez de "Por ello". El parser no tenía esta variante.
Es un CIERRE (no apertura), aparece mid-line, siempre precede a firma.
**Fix aplicado (H071):** Tier 4 — último recurso, solo si Tier 1/2/3 no
encontraron nada. `.search()` mid-line con firma validada obligatoria.
20 líneas. Validación: 7 sin_dispositivo→otro, 0 regresiones.
Casos: 329_p317, 330_p22, 330_p4590, 331_p548, 333_p1784, 340_p1392, 348_p532.
**Referencias cruzadas:** H071. B085 (Por ello perdido). B086 (otras fórmulas).


### B085 — 7 "Por ello" genuinos no detectados por Tier 1/2/3 — CERRADO H072

**Componente:** parser (detección de dispositivo).
**Fix aplicado (H072):** Tier 3b insertado entre Tier 3 y Tier 4. Búsqueda
forward desde línea 0 hasta len(bloque), sin exclusión de lineas_dictamen,
sin restricción de rango. Firma validada obligatoria, sin fallback. Guarda
argumental extendida (opino, opinó, etc.). Validación PoC corpus completo:
71 mejoras (5/7 B085 targets + 66 extras), 0 regresiones. Los 2 targets
no contados (331_p1013, 334_p1033) ya eran resueltos por el baseline del
PoC — diferencia entre reimplementación simplificada y parser real.
sin_dispositivo 50→40.


### B087 — 4 unanime que deberían ser segun_su_voto (wcM≤4) — CERRADO H072

**Componente:** parser (voting_pattern).
**Fix aplicado (H072):** guard post-firma: si voting_pattern=="unanime" y
wc_mayoria≤4 y wc_votos>wc_mayoria, reclasificar a segun_su_voto.
5 casos corregidos (4 originales + 331_p793). unanime 3501→3496,
segun_su_voto 740→745.


### B088 — 330_p2849 linea_fin_real desbordada al índice editorial (110k wc) — CERRADO H072

**Componente:** parser (detectar_fin_real).
**Fix aplicado (H072):** reorden de Pistas en detectar_fin_real. Pista
editorial (B077) movida de posición 4 a posición 2, antes de sumario y
apertura. El bug ocurría porque Pista 2-sumario encontraba un header
de sumario dentro del índice editorial y cortaba ahí, impidiendo que
Pista 4-editorial detectara los marcadores reales. Post-fix: 330_p2849
wc 110236→7448, status_fin fin_por_editorial. Efecto colateral positivo:
editorial sections 135→150, zonas 142489→141938, votos 27377→27382.
0 regresiones en sin_dispositivo (35).


### B091 — classify_outcome no detecta "revoca" en textos con "tribunal resuelve" — CERRADO H073

**Componente:** parser (classify_outcome).
**Fix aplicado (H073):** fallback `("revoca", re.compile(r"\brevocar\b", re.I))`
insertado justo antes del catch-all "otro" en OUTCOME_PATTERNS_DISPOSITIVO.
Posición final para que originaria, abstracto y otros merit outcomes
mantengan prioridad. classify_outcome v13. Validación corpus completo:
151 outcomes cambiados (otro→revoca ~140, inadmisible_280→revoca ~10
por merit guard), 1 FP marginal (347_p109, editorial). revoca 208→359.
0 regresiones en sin_dispositivo, sin_firma, votos.
**Referencias cruzadas:** H073. B086.


### B093 — Pista 1 falsa carátula por token genérico en citas del cuerpo — CERRADO H073

**Componente:** parser (detectar_fin_real, primer_token_de_caratula).
**Origen / fuente del diagnóstico:** H073, análisis de 31 sin_firma.
**Causa raíz:** `primer_token_de_caratula` devolvía el primer token
significativo (ej: "Provincia", "ANSeS") sin verificar si era genérico.
Pista 1 encontraba estos tokens en citas jurisprudenciales del cuerpo
("Fallos: 329:573", "Halper, Cristina María c/ ANSeS"), firmas de
jueces ("Ricardo Luis Lorenzetti"), o transcripciones in extenso
("Dicha sentencia dice así:"), truncando el bloque antes de la firma.
**Fix aplicado (H073):** dos capas:
1. `primer_token_de_caratula` reescrita con búsqueda profunda: recorre
   TODOS los tokens de TODAS las variantes (separadas por "|"), saltea
   tokens en `_GENERICOS` (provincia, anses, nación, estado, afip,
   buenos, nacional, administracion, federal, direccion, instituto),
   devuelve el primer token específico. Ej: "D.G.I. c/ Provincia de
   Mendoza" → "Mendoza"; "ANSeS (Benaben c/) | Benaben c/ ANSeS" →
   "Benaben".
2. `_STOPLIST_PISTA1` sincronizada con `_GENERICOS` como red de
   seguridad: si ambas variantes son entidades genéricas, Pista 1
   se saltea y el fallo cae a Pista 2/3/4/fallback-firma.
**Iteraciones descartadas:** guarda de mayúsculas ≥60% (v1, −297
votos por carátulas mixed-case en tomos 337+); stoplist sola (v2,
+0 votos, +6 blanks).
**Validación:** sin_firma 31→17 (−14), sin_dispositivo 35→24 (−11),
votos 27382→27455 (+73), blanks 194→193 (−1). 0 regresiones masivas.
**Residuo (17 sin_firma):** ~5 citas in extenso (token específico
aparece en texto transcrito), ~4 bloques cortos, ~3 firma atípica
o token en firma, ~5 otros. 1 regresión nueva: 329_p1881
(Tortorelli, no era sin_firma antes de B093, investigar causa).
**Referencias cruzadas:** H073. B070, B071.


### B094 — Pista 1 forward matchea firma de juez como carátula del siguiente — CERRADO H074

**Componente:** parser (detectar_fin_real, Pista 1 forward).
**Origen / fuente del diagnóstico:** H074, regresión 329_p1881 post-B093.
**Causa raíz:** B093 cambió el token del caso siguiente (Zavalía c/
Provincia de Santiago del Estero) de "Provincia" a "Santiago". "SANTIAGO"
matcheaba en la firma "ENRIQUE SANTIAGO PETRACCHI —" antes de llegar a
la carátula real. Pista 1 cortaba en la firma → bloque perdía la firma.
`_es_texto_corriente` no filtraba porque la firma es ALL CAPS.
**Fix aplicado (H074):** guarda en Pista 1 forward: si la línea matchea
`linea_es_firma_de_juez` Y tiene raya (— o –), skip y seguir buscando.
Raya obligatoria para no filtrar carátulas de jueces-parte (Boggiano,
Moliné O'Connor — verificados: 0 FP en 5862 casos).
**Validación:** diff 5862 casos: 8 cambios, todos en 2 casos recuperados.
sin_firma 17→15 (329_p1881 Tortorelli, 340_p1213). 0 regresiones.
**Referencias cruzadas:** H074. B093, B070.


### M11 — Versionar scripts canónicos con __version__ — CERRADO H076

**Componente:** parser + pipeline + auditor.
**Origen:** H075, propuesta de Guillermo.
**Fix aplicado (H076):** `__version__` agregado a 6 scripts canónicos:
parser.py (v18.01), parser_editorial.py (v1.0), construir_catalogo.py (v1.0),
cruzar_catalogo_y_mapa.py (v1.0), detectar_paginas.py (v1.0),
auditar_fallo.py (v1.0.0, ya lo tenía). Print de versión en output del parser.
Convención: minor sube .01 por sesión, major por cambio de arquitectura.
**Referencias cruzadas:** H076.

### M12 — Harness de regresión del parser (red para refactor) — APLICADO H084

**Componente:** infra / tests.
**Origen / fuente del diagnóstico:** H084. Restricción REE innegociable del
frente A: ningún refactor se mergea sin demostrar outputs idénticos (diff de los
CSV canónicos pre/post sobre el corpus completo). El diagnóstico encontró que esa
condición no se podía ejecutar: no había red.
**Descripción:** el parser de 3638 líneas (procesar_archivo 757 líneas;
classify_outcome; cascada de dispositivo Tier 1→2→3→3b→4; es_originaria 212
líneas) producía los 4 CSV canónicos sin ningún test de regresión.
`scripts/tests/` cubría los scripts chicos (clasificador, construir_catalogo,
cruzar_catalogo_y_mapa, detectar_paginas) pero NO parser.py ni auditar_fallo.py.
Existía `csjn_casos_BASELINE_H079.csv` suelto, sin harness que lo usara.
Refactorizar bajo esa condición violaba la propia regla REE ("refactor sin red").
**Fix aplicado (H084):** `scripts/tests/check_regresion.py`, harness de dos modos.
`--make-golden` corre el parser a un dir temporal y congela los 4 CSV
(casos/votos/zonas/editorial) en `scripts/tests/golden/`. Modo default corre el
parser a otro temporal y diffea contra el golden: SHA256 por archivo (pasada
rápida) + diff posicional fila-a-fila celda por celda en caso de mismatch
(reporta fila, caso_id, columna). Sale con código 1 si cambia una sola celda.
Nunca pisa `output/parser/` productivo (corre a tempdir). Invoca con
`cwd=scripts/pipeline` para resolver el import de `parser_editorial`.
**Validación:** golden congelado sobre main `bcc143f`; `check` inmediato dio
[CLEAN] (4/4 CSV idénticos; el golden se reproduce a sí mismo).
**Alcance:** cubre los 4 CSV de parser.py. NO cubre
`csjn_editorial_indice_partes.csv` (lo emite parser_editorial.py aparte) ni el
pipeline upstream (catálogo/localización/cruce), tratados como inputs congelados.
Extender a esos es otro golden con otra invocación.
**Habilita:** refactor seguro de M03 (unidad por línea), M07 (dedup
parser↔auditor), M08 (`_ordenar_y_validar`), classify_outcome gate+action, y el
colapso de la cascada de tiers en procesar_archivo. Cada refactor se gatea a
[CLEAN]: si cambia un número, es bug, no refactor.
**Referencias cruzadas:** H084. M03, M07, M08.

### M13 — Descomposición de procesar_archivo (función monstruo) — CERRADO H091

**Componente:** parser.
**Origen / fuente del diagnóstico:** H084 (diagnóstico de deuda estructural).
**Diagnóstico:** procesar_archivo concentraba 757 líneas mezclando localización,
detección de sumarios, dictamen zonificado y la cascada de dispositivo Tier
1→2→3→3b→4. Acumulación incremental pura: cada tier agregado en sesión distinta
(B067, B084, B085, B086) con la misma forma "si los anteriores no encontraron
nada, repetir con menos guardas".
**Plan:** descomponer en pasos de extracción pura (cada uno gateado a [CLEAN]
por M12) y, recién después, refactor de la lógica de las piezas ya aisladas.
Mover primero, reescribir después: más barato de depurar que las dos cosas a la vez.
**Progreso:**
- **R1 (H085) — APLICADO.** Cascada Tier 1→4 extraída a
  `resolver_dispositivo(bloque, apertura_rel, lineas_dictamen, inicio_votos_indiv)
  → (por_ello_idx, por_ello_text)`. Extracción pura, 0 cambios de heurística.
  Contrato verificado leyendo el código: las internas (inicio_busqueda,
  fin_busqueda, dictamen_end) no escapan; los únicos valores que cruzan la
  frontera son por_ello_idx y por_ello_text. procesar_archivo 757→543 líneas.
  check_regresion [CLEAN] (4/4 CSV idénticos al golden). parser v18.06.
  Commit en branch `refactor/h085-r1-resolver-dispositivo`.
- **R5 (H086) — APLICADO.** Cascada Tier 1→2→3→3b→4 colapsada a un motor
  `_barrer(bloque, rango, lineas_dictamen, *, excluye_dictamen, es_candidato,
  permite_fallback)` único + 4 detectores `_cand_*` + 5 llamadas en cascada. NO
  es extracción pura: reescribe la lógica de las 5 capas (el mismo bucle ×5, que
  difería solo en rango / exclusión de dictamen / detector / fallback). Lo común
  (skip de vacías, armado del chunk, validación de firma) pasa de 5 copias a 1.
  Decisión de diseño: `_T2_PATS`/`_T3B_ARG_RE`/`_RE_ASI` subidos a nivel de módulo
  (antes se compilaban en cada una de las ~5862 llamadas); los 12 literales raw
  quedan byte-idénticos (solo se mudan + renombran). La cascada de 5 llamadas en
  orden NO se data-ificó: los rangos dependen de valores de runtime y el orden
  codifica prioridad de dominio (elegante ≠ máximamente comprimido). Equivalencia
  no solo empírica: chunk y firma están anclados a `k` (independientes del
  detector), y la única reescritura real —Tier 2 chequeaba firma per-patrón, ahora
  una vez tras "algún patrón pasó la guarda"— es equivalente porque firma(k) no
  depende del patrón. resolver_dispositivo 223→63 líneas; archivo 3650→3603.
  Validación: PoC de equivalencia original↔parcheado (21 dirigidos + 9
  adversariales + 60k fuzz, todos idénticos; 5644/5644 dispositivos reales
  reconocidos por las closures → 0 bugs de transcripción) → check_regresion
  [CLEAN] (4/4 CSV idénticos al golden). parser v18.06→18.07. B090 (Tier 5)
  entraría como sexta configuración, no como otra copia.
- **H089 — APLICADO.** Detector de sumarios extraído a
  `clasificar_tipo_entrada(bloque, zonas_linea)` (única costura: `zonificar_bloque`
  hoisteada arriba del detector). Equivalencia old↔new sobre 2009 bloques (0) →
  check_regresion [CLEAN] 4/4. parser v18.07→18.08.
- **R2 (H090) — APLICADO.** Fallback 280/ac4 unificado en `classify_outcome` como
  sede única (el bloque inline `sin_dispositivo` de procesar_archivo colapsó a una
  línea). parser v18.08→18.09.
- **H091 — APLICADO (cierra M13).** Las dos últimas piezas inline extraídas:
  `detectar_votos_disidencias(bloque, lineas_excluir) → (n_votos_svoto, n_disidencias,
  inicio_votos_indiv, marcadores_votos)` (movimiento puro del bucle; se descartó el
  `pass` muerto que dejó H085 al sacar la detección de dispositivo) y
  `refinar_status_localizacion(status_loc, apertura_rel, ancla_inicio) →
  status_loc_final` (colapsa el `if/else` cuyas dos ramas producían el mismo sufijo
  — dead branching, behavior-preserving). `procesar_archivo` 513→458 líneas, ahora
  orquestador puro. Validación: poc_votos (13 dirigidos × 4 máscaras de exclusión +
  80k fuzz = 0 discrepancias), poc_status (105 combinaciones exhaustivas = 0),
  check_regresion [CLEAN] 4/4 (5862/27463/140956/151, 0-delta), manifiesto regenerado
  a 18.10 (sha256 sin cambios), --verify [CLEAN] 54. parser v18.09→18.10.
**Pendiente:** ninguno — M13 cerrado. `es_originaria` quedó fuera de alcance (ya era
top-level desde antes de M13; candidata de recalibración art. 117, no de extracción).
B090 (Tier 5) entraría como 6ª configuración del motor `_barrer`, no como copia.
**Referencias cruzadas:** H084, H085, H086, H089, H090, H091. M12. B090.

### M14 — Manifiesto de procedencia del pipeline (trazabilidad) — IMPLEMENTADO H087

**Componente:** parser / outputs.
**Origen / fuente del diagnóstico:** H085 (propuesta de Guillermo).
**Diagnóstico:** los 4 CSV canónicos no registran con qué versión del parser
fueron generados. No hay trazabilidad de procedencia del dataset.
**Decisión de diseño:** NO agregar columna de versión a los CSV. Motivos:
(a) rompería el golden de M12 y, peor, cada bump de `__version__` dispararía una
[REGRESION] espuria — el harness dejaría de distinguir cambio de lógica de
cambio de etiqueta, que es justo la propiedad que lo hace útil; (b) redundancia
de una string repetida en 175k+ filas; (c) cambiaría el esquema de datasets ya
publicados en Dataverse (doi:10.7910/DVN/TJTVKW). En su lugar, manifiesto
sidecar (`_meta/` o `output/parser/_manifest.json`) con parser_version,
git_commit, fecha, conteos y sha256 de cada CSV. No toca los CSV → golden
intacto → harness [CLEAN]. De paso, los hashes son una segunda red de
integridad.
**Estado del fix:** IMPLEMENTADO H087. Script `scripts/pipeline/generar_manifiesto.py`
v1.0 (standalone, último paso del pipeline; no hook en parser.py). Escribe
`output/parser/_manifest.json` de tres capas: **(A)** `git` commit HEAD + flag
`dirty` —cuando dirty=false fija TODO el código del repo, transitivamente, no solo
los dos generadores—; **(B)** `pipeline_scripts`: `__version__` de los 5 scripts de
la cadena (detectar_paginas, construir_catalogo, cruzar_catalogo_y_mapa, parser,
parser_editorial), leído ESTÁTICAMENTE vía `ast` sin importar el módulo (un PoC
mostró que `import parser` dispara `from parser_editorial import ...` y compila los
regex de módulo: leer la versión no debe depender de que ese grafo importe limpio);
**(C)** `inputs`/`outputs`: sha256 + filas (vía csv.reader, robusto a newlines
embebidos) + bytes de los 3 intermedios (`mapa_paginas.csv`, `catalogo.csv`,
`fallos_localizados.csv`) y los 5 CSV canónicos finales — captura el DATO (cambios de
corpus/intermedios que el commit no distingue). Decisiones de diseño: standalone y
no-hook (cubre el 5º CSV que escribe `parser_editorial.py`, se re-corre sobre
outputs ya publicados sin reparsear, no engrosa la función monstruo); allow-list
explícita en vez de glob (excluye `csjn_casos_BASELINE_H079.csv` y el propio
`_manifest.json`, y falla ruidoso si falta un canónico en vez de manifestar parcial
en silencio); el sha256 es una 2ª red de integridad además del golden, materializada
en el modo `--verify` (re-hashea y compara, exit≠0 si discrepa). No toca ningún CSV →
golden `[CLEAN]` por construcción; parser sin bump (sigue v18.07) — esta sesión corta
la racha de bumps sin procedencia agregando el mecanismo, sin bumpear ella misma.
Validación en máquina real (H087): generar OK; `check_regresion` `[CLEAN]` 4/4;
`--verify` `[CLEAN]` 8/8. Conteos sellados — outputs 5862/27463/140956/151/11445,
inputs 46936/5862/5862. Los 3 intermedios canónicos se confirmaron contra BITACORA
(no se adivinaron): `fallos_localizados.csv` = output de etapa 3 / frontera
arquitectónica; `catalogo.csv` = fuente de `linea_inicio`; `mapa_paginas.csv` =
mapa que consume el parser (`--mapa` confirmado en el log de invocación). **Pendiente
menor (futura sesión):** digest del corpus crudo (`LibroVol*.md`), único eslabón de
la cadena que el manifiesto todavía no fija.
**Referencias cruzadas:** H085, H086. M12.

### B122 — Zonificador: dispositivo cortado/ausente, carátula faltante, contaminación entre fallos — CERRADO H126 (dispositivo truncado)
**Componente:** parser (segmentación / detección de zonas).
**Origen:** H121 (notas_m20 del gold M20).
**Causa raíz:** la detección de zona dispositiva y la frontera de fallos falla en una clase de casos; el `por_ello` queda cortado por header, ausente, o con texto de otro fallo. **Mecanismo confirmado H123:** el chunk de `_barrer` (~3091) topa a 6 líneas o al primer `.`; el running-head intercalado (línea propia) gasta presupuesto y el chunk corta sobre el banner antes del `.` real → `por_ello` truncado. La `RE_PAGE_HEADER` existente (línea 204) NO lo agarra: está anclada a frase-sola/número-solo, pero el banner real es `número + frase + número` → hace falta `RE_RUNNING_HEAD`.
**Diagnóstico/evidencia:** 25 casos zona-flagged en n=300. Impacto medido en el gate: 1 FP (340_p431) + 5/9 FN (330_p1907, 332_p2625, 334_p941, 344_p2393, 345_p583). Contaminación entre fallos: 334_p941. Carátula faltante: 330_p50, 332_p2625, 337_p481, 345_p241, 348_p1378. **Banco ampliado H123:** 42 casos no-merit con `por_ello` truncado por banner + señal jurisdiccional (incompetencia/competencia originaria) en el considerando, que cayeron a `otro` en vez de competencia/originaria (la cláusula determinante quedó pasada el corte). Cruce gold: 3/42 en el n300, gate parser==gold **3/3** (son no-merit de verdad — el gate NO se equivoca; lo que se pierde es la disposición específica), 2/3 marcados `ZONA` a mano. Banco en `B122_banco_truncado_jurisdiccional_n42.csv`. **Aclaración B118:** para el subconjunto merit el verbo de fondo sobrevive antes del banner → outcome correcto; la pérdida es de granularidad de disposición en la cola no-merit, NO de clasificación de fondo.
**Estado de verificación:** `confirmado_cuantificado` (notas_m20 + cruce gate + banco 42 cruzado contra gold).
**Resultado H125 (PoC corpus-wide en disco, n=5697):** el lever real es el **skip de vacías en el presupuesto del chunk de `_barrer`**, NO el masking — el presupuesto lo comen el banner Y las líneas en blanco del OCR a su alrededor; saltearlas libera el chunk hasta el `.` real. Medido: +masking solo 0 flips / +skip solo 50 / +masking+skip 64. `otro→competencia` 37; `otro` 528→473; `competencia` 877→914. Las 9 transiciones no-`otro` verificadas con `diag_textos` son todas ganancias (acceso→fondo, H118/M20); 0 regresiones. El masking suma +14 (limpia ruido donde el banner tapaba el regex).
**Estado del fix (H126):** **INTEGRADO** — skip en `_barrer` (parser v18.26→v19.0). Resultado en disco sobre el corpus completo: `competencia` 877→**910** (+33), `otro` 528→**483** (−45), 50 flips de outcome (33 otro→competencia + acceso→fondo), 487 `por_ello` con la cola recuperada (todo extensión, 0 pérdida vía spot-check), votos solo en columnas denormalizadas (identidad intacta), considerando/firma/zonas/editorial byte-idénticos. Re-golden [CLEAN] + manifest v19.0. **Cierra la mitad de dispositivo-truncado de B122** (y B118). El skip recuperó ~33 de las 37 `competencia` previstas; los ~4 restantes son territorio del masking (Fase 2). **Pendiente (NO cerrado por el skip):** carátula faltante (330_p50, 332_p2625, 337_p481, 345_p241, 348_p1378) y contaminación entre fallos (334_p941) — frentes de zonificación aparte. **M21 Fase 2 (masking):** gated, ver M21. Perilla `guion` DROP (redundante, downstream ya deshifena).

### B145 — `RE_MARK_REC` de derivar_partes sin tolerancia «y fundado»: gramática v1 gemela de la reemplazada en extraer_epilogos — CERRADO H187

**Componente:** derivar_partes (capa de marcadores, `RE_MARK_REC` L67).
**Origen / fuente del diagnóstico:** H185 (regresión del ensanche RE_PIE_START: partes recurrente_ok 3848→3848 +0 pese a 4 epílogos nuevos; adjudicado a nivel fila).
**Causa raíz:** `RE_MARK_REC` = `^(?:Recursos?|Queja)\b[^\n]*?(?:interpuest\w+|deducid\w+)\s+por\s+` exige `por` ADYACENTE al verbo — la misma gramática v1 que RE_PIE_START v0.3 y RE_DATOS_PARTES pre-B117. «Recurso ordinario interpuesto **y fundado** por el Estado Nacional…» rompe la adyacencia → sin marcador → el caso muere ANTES de parse_parte (no es problema de parte-institucional vs persona: el marcador no mira qué sigue al `por`).
**Diagnóstico / evidencia:** 334_p1876 (mérito) con epílogo capturado por v0.4 y fila de partes `partes_fuente=sin_marcador_recurso`, recurrente vacío — verificado en disco H185. Mérito epilogo_sin_marcador 187→188 (+1 == el testigo). El epílogo es el caso resoluble de la cascada actual: pelado el «y fundado», parse_parte resolvería «el Estado Nacional –Secretaría…–, representado por la Dra. Rey» → Estado Nacional (wrapper de representación + pasada artículo-inicial v0.17 ya existentes).
**Estado de verificación:** `confirmado_caso_testigo` (1 verificado a nivel fila; población corpus-wide de la clase «y fundado»/verbos ensanchados en epílogos capturados NO medida).
**Validador propuesto:** PoC read-only sobre csjn_casos_epilogo.csv: RE_MARK_REC vigente vs tolerante (`(?:\s+y\s+fundad\w+)?`; evaluar además si los verbos ensanchados de gram_v2 aplican al deriver) — contar flips de marcador y adjudicar por lectura antes de tocar v0.17. Patrón poc_h185_ensanche_pie.
**Estado del fix:** **APLICADO Y CERRADO H187 (derivar_partes v0.17→v0.18).** El PoC (poc_b145_mark_rec v0.1, escalera E0→E3 sobre csjn_casos_epilogo.csv v0.4 real, universo ok 4381 == sello H185) redimensionó el bug: E0 match 3722; la clase «y fundado» era 3 casos — **el grueso era el «por:» de tomos viejos (35), el gap que H161 anotó sin medir**; verbos gram_v2 sumaron 12 más. Fix = gramática v2 completa portada (verbos `inte\w*rpu\w+|deducid\w+|presentad\w+|articulad\w+|fundad\w+` + tolerancia «y fundado» + `por[:\s]`) + **guard «contra» pre-verbo** (tempered dot `(?:(?!\bcontra\b)[^\n])*?` entre token y verbo) — divergencia DELIBERADA vs RE_PIE_START: acá el marcador CAPTURA el clause y el FP lo corrompe; superficie del guard medida corpus-wide = **1 línea exacta** (340_p437, cita queja OIT «Queja contra el Gobierno … presentada por el Sindicato», sub-clase M44 «contra pre-verbo»), 0 matches genuinos afectados. «Por libre» (rama 5) DIFERIDO → **B146**. Flip-set del PoC: recupera 50 / pierde 0 / 4 clause_movido adjudicados por lectura (patrón principista: ancla el PRIMER marcador genuino del pie, convención leftmost; incluye el fino H182 341_p1679 TANDANOR). Diff en disco (diff_partes_b145 v0.1, vs backup v0.17): **52 filas = 34 GANA + 8 CAMBIA_FUENTE + 10 MOVIDO + PIERDE 0** — conciliación exacta con el PoC (50 recuperos = 34 sin-rescate + 16 con rescate previo de carátula; los 2 movidos restantes del PoC salieron byte-idénticos porque parse_parte extrajo la misma parte). Eyeball del único MOVIDO con cambio real de entidad (344_p645, extraído contra el `.md`): el pie nombra a **Omint S.A. = sucesora por fusión** de la ejecutada disuelta (dictamen §VI) — el pie es MÁS preciso que la carátula; doctrina de cascada vindicada en el caso más difícil. Efecto: recurrente_ok 3848→**3882** (+34); mérito **2677/2965 = 90,3%** (+25); epilogo_sin_marcador mérito 188→163. Colaterales documentados (no bugs del fix): 3 roles perdidos en flips caratula→epilogo (329_p4659/334_p1804/348_p879 → población M33; 344_p645 fuera del alcance del guard M33, Omint no figura en la carátula — límite conocido) + micro-gap RE_MULTI (341_p1727: la señal plural «Recursos … interpuestos por:» queda en la línea del marcador, FUERA del clause que RE_MULTI evalúa → multi si→no pese a pie multi genuino; anotado en la fila multi-recurrente del Tablero). Parser [CLEAN] 5/5, manifest [CLEAN] 64 (partes.csv sha 6ef71c06167a… v0.18). Unidad atómica: extractor y clasificadores intactos.
**Referencias cruzadas:** B117 (F1/F2: origen de la gramática v2), H161 (gap `por:` ya anotado en el flujo del fallback), H182 (finos 341_p1679/329_p4289), H185, **B146** (sucesor: «a favor de X por» + por-libre), **M33** (roles perdidos), M36 (deriver sin golden — el diff se validó con script de sesión). H187. Sin ID histórico.

### M21 — Recuperación del `por_ello` truncado: skip en `_barrer` (F1) + masking del banner (F2) + skip de RE_PAGE_HEADER (F3) — CERRADA H181 (F1 H126 · F2 H138, cerrada H232 · F3 H181)

**Componente:** parser (arquitectura de pasadas).
**Origen:** H123 (revisión a mano del gold: los ruidos recurrentes en los `por_ello` son hifenado + running-heads).
**Motivación:** hoy deshifenado y saltado de headers son per-función (~10 call-sites `_unhyphenate`; `RE_PAGE_HEADER` en ~11 sitios). La EXTRACCIÓN (`_barrer`, zona) ve texto sucio; solo la CLASIFICACIÓN limpia, e inconsistentemente → familia B122/B118.
**Diseño:** pasada `normalizar_bloque` post-localización / pre-extracción que devuelve una vista limpia (running-heads enmascarados a `""` in-place — preserva índices; líneas deshifenadas), preservando marcadores editoriales (`RE_EDITORIAL_ANY`, señal de corte en `detectar_fin_real`). **Doble vista:** limpio → match/extracción; crudo → campos persistidos (case_name, firma_raw, sidecar textos). Subsume B122/B118.
**Caso testigo nuevo (H171):** `329_p4634` — el `por_ello` de producción termina «se deja sin efecto la sen-» con banner «4645 DE JUSTICIA DE LA NACION 329» interpolado mid-dispositivo; verificado contra fuente (`--cola`): el `.md` sigue «-tencia apelada. Notifíquese…». Salió del bucket B139a de H171 (el truncado esconde el objeto, no la ventana W/OBJ); hay más de la misma clase entre los 59 de B139a (330_p4129, 329_p59) — población de prueba adicional para esta mejora.
**Método (decisión H123):** por pasos para atribución (medir +headers y +guión por separado + interacción en +ambos), big-bang en la implementación SI ambos son ganancia. Compuerta contra el gold + dirección de check_regresion. PoC-mide-primero, sin re-golden hasta decidir.
**Clase:** B112 (re-golden masivo). Bump parser MAJOR (v18.26→v19.0) al aplicar.
**Corrección de modelo (H125):** el blueprint original fijaba el fix como "enmascarar a `""` preservando el conteo de líneas". Eso ataca el mecanismo equivocado: preservar el conteo es justamente NO liberar el presupuesto del chunk de `_barrer` (L3092-3095, cuenta líneas no contenido). El lever real, emergido del diagnóstico, es que **`_barrer` saltee las líneas vacías sin contarlas** en el presupuesto de 6 → el chunk pasa de largo el banner y los blancos del OCR y llega al `.` real. `extraer_considerando` (sin presupuesto, filtra vacías) y zona (escaneo de marcadores) ya consumen bien la vista limpia; el único camino con presupuesto-por-líneas es `_barrer`.
**Estado del fix (H126):** **Fase 1 (skip) INTEGRADA** en `parser.py` v19.0. El skip en el chunk de `_barrer` (L3091+) saltea las líneas vacías sin contarlas en el presupuesto de 6 → no mueve `k`/`por_ello_idx` ni la ventana de firma k+1..k+41 (verificado leyendo + unit-test del `_barrer` real). Resultado corpus-completo en disco: 50 flips outcome, competencia 877→910, otro 528→483, 487 `por_ello` extendidos (0 pérdida), votos denormalizado (identidad intacta), resto byte-idéntico, re-golden [CLEAN], manifest v19.0. Diagnósticos en `scripts/diagnostico/H126/` (`inspect_diff_h126.py` column-aware + votos posicional; `diag_porello_h126.py` clasifica extensión/whitespace/pérdida). Infra: `csv.field_size_limit` agregado a `check_regresion` (el sidecar textos tiene campos > 131072 → diff_celdas crasheaba la 1ª vez que textos difiere).

**Fase 2 (masking del banner) — parser v21.0 (H138), cerrada H232 con la medición de abajo.** `RE_RUNNING_HEAD` (terna substring, número obligatorio a un lado, 0 FP sobre 'Corte Suprema de Justicia de la Nación') se enmascara en `_barrer` ANTES de armar el chunk. **Corrido y medido en disco H138:** Gate A = **467 banners restantes (= pre-fix)**, Gate B = 0 flips `real→otro`, `check_regresion` **[CLEAN]** (5 CSV byte-idénticos). **Por qué no movió nada: el masking limpia la vista de matching (`candidate_text`), pero el `por_ello_text` que se PERSISTE al sidecar sale del CRUDO, no del chunk enmascarado** → v21.0 = no-op sobre todo output persistido. **La mitad faltante de Fase 2 = persistir al `por_ello_text` el chunk YA enmascarado** (entonces Gate A baja de 467 y el canónico cambia → re-golden consciente + re-sello, bump MAJOR). El banner INTERPOLADO (línea presente) ya se recupera aguas abajo en el clasificador (v1.05, B127/banner cerrado H138); lo que queda para el parser es el TRUNCADO (verbo nunca persistido). **Decisión H138:** v21.0 QUEDA (código correcto), documentado como parcial — no se revierte por estética de git. Diagnósticos en `scripts/diagnostico/H138/`; validador `validar_m21_fase2.py`.
**Cierre de la Fase 2 (H232, medido sobre `output/parser/csjn_casos_textos.csv`, parser v45.0).** La mitad que H138 dejó faltante (persistir al `por_ello_text` el chunk ya enmascarado) ya no tiene objeto que medir. De 5.894 filas, 5.711 tienen `por_ello_text` no vacío y **0** contienen un banner según `RE_RUNNING_HEAD` del parser (H138 medía 467). Control positivo con la misma regex y el mismo archivo: **4.067** filas de `considerando_text` sí lo contienen, así que la regex y el archivo detectan. Comando: `python -c "import csv,sys;sys.path.insert(0,'scripts/pipeline');from parser import RE_RUNNING_HEAD as R;csv.field_size_limit(sys.maxsize);f=list(csv.DictReader(open('output/parser/csjn_casos_textos.csv',encoding='utf-8',newline='')));print(len(f),sum(1 for r in f if r['por_ello_text']),sum(1 for r in f if R.search(r['por_ello_text'])),sum(1 for r in f if R.search(r['considerando_text'])))"` (imprime 5894 5711 0 4067). Límite de la medición. `RE_RUNNING_HEAD` cubre la terna en una línea, no el banner partido en varias líneas físicas; ese caso lo resuelve el skip de la Fase 3 (H181), que saca la línea del chunk. No se atribuye el paso de 467 a 0 a una versión en particular. El caso 330_p563 (dispositivo de seis líneas justas, sin banner), que H174 y H181 dejaron fuera de alcance, tiene desde H232 entrada propia, B200.
**(histórico) Fase 2 original — gated.** Suma ~+4 competencia (los que faltan para 37) + limpia el banner que hoy queda **embebido como ruido** en el `por_ello` extendido (testigo: `…550 FALLOS DE LA CORTE SUPREMA 329 de Quilmes…`). Preguntas abiertas a resolver ANTES de integrar (verificando, no presuponiendo): (1) bug de detección de terna en layouts orden tomo/página/frase (343_p86 deja "96 FALLOS…"; 340_p1428 deja "1430"); (2) fuente de los offsets al parsear — verificar si `headers_archivo` ya provee los `linea_header` o hay que cablear `mapa_paginas`; (3) threading crudo-vs-limpio por campo (extracción sobre limpio; persistidos case_name/firma_raw/sidecar sobre crudo, lección B114). Base: `normalizar_bloque.py` (detección por `mapa_paginas`, no regex). Importar `RE_EDITORIAL_ANY` del parser (deduplicar). Bump MINOR al integrar.
**Referencias cruzadas:** B118, B122, B114 (el global sobre la copia de match NO es lo que B114 rechazó, que era PERSISTIR texto deshifenado). H123.
**Nota H174 (población para Fase 3):** el cierre de B141 dejó adjudicada la sub-clase PRESUPUESTO, hermana del banner-partido: 333_p1951 y 343_p2080 (banner en 3 líneas físicas — «1959 / DE JUSTICIA DE LA NACION / 333» — cuenta como contenido y drena el chunk; `RE_RUNNING_HEAD` cubre la terna en UNA línea, no el split), 334_p1237 (ídem; el fix B141 le recupera el verbo del punto II pero arrastra «1239 DE JUSTICIA DE LA NACION 334» como cola cosmética que norm() enmascara downstream), 330_p563 (dispositivo largo de 6 líneas justas, pierde el punto II sin banner de por medio) y la medida 3 de 344_p274. Lever candidato: skipear `RE_PAGE_HEADER` (línea-sola, parser L204) dentro del chunk SIN contar presupuesto — mismo patrón que el skip de vacías de Fase 1; cardinalidad corpus-wide no medida, exige PoC en disco. Se suman a 329_p4634/330_p4129/329_p59 (H171).

**Cierre H181 — FASE 3 IMPLEMENTADA y validada en disco (parser v24.1→25.0, MAJOR):** skip de `RE_PAGE_HEADER` (línea-sola) dentro del chunk de `_barrer` sin contar presupuesto — el lever exacto de la Nota H174, simétrico al skip de vacías de F1; el banner partido en N líneas físicas dejaba de drenar hasta 3 unidades del presupuesto de 6. Detector reusado, 0 regex nueva; el componente no entra al chunk (higiene del pe persistido). Medición = ciclo `--consciente` corpus-wide adjudicado por lectura (`dump_diff_h181c`, 52 casos con flip de decisión): pe 547 cambiados · outcome 23 (1 FP nuevo del eje legacy → **B144**) · **is_merit +18 TP** (4/4 truncados del paso 3 + 14 extras nítidos) · orig +1 (343_p726) · quejas ~15 · totalidad estructural considerando/firma = SOLO 332_p663 (**testigo B126 sanado**, panel 4→6, +2 votos). FUERA DE ALCANCE declarado y verificado quieto: 330_p563 (dispositivo >6 líneas sin banner — si se ataca alguna vez, es presupuesto, otra clase). FP evitado pre-golden: Pereyra 348_p1352 (→ constancia v1.18 en B143). Sello: orig 596 · merit 2965 · div 0 · [CLEAN] 64. El residual de la fila F2-original (threading crudo-vs-limpio) queda histórico: el skip de F3 remueve la línea-sola entera, la mayor fuente del ruido.

### B124 — `por_ello` mislocalizado: `_barrer` ancla el PRIMER "Por ello", no el del dispositivo — CERRADO H130

**Componente:** parser (`resolver_dispositivo` / `_barrer`, L3071-3181; `detectar_apertura_dispositivo`, L103-129).
**Origen / fuente del diagnóstico:** H127 (escrutinio B123: ~186/483 `otro` con `por_ello` = razonamiento, no dispositivo).
**Causa raíz (verificada en código + `.md`):** `_barrer` (L3083-3118) devuelve el **PRIMER** candidato con firma de juez en k+1..k+41 (o el primero sin firma como fallback B059, L3116). El único filtro por línea es el **blacklist angosto** `POR_ELLO_ARGUMENTAL` (L68-71, ~15 verbos): un "Por ello, si bien…/cabe…/es que…" del considerando de la Corte (no excluido como dictamen) pasa el guard, y si está ANTES del dispositivo real con firma a ≤40 líneas, gana. La cascada Tier 1→4 no prefiere el último. Segundo mecanismo: si la frontera del dictamen (`RE_FECHA_LINEA`/"Buenos Aires", L62) se dibuja mal, los "Por ello" del dictamen dejan de excluirse.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (332_p2425/337_p388/329_p2631: sidecar `por_ello` = razonamiento; dispositivo real = revoca/confirma/desestima en el `.md`). `confirmado_cuantificado` para la cota: 186/483 `otro` sin señal de dispositivo (proxy, cota superior). MEDIDO corpus-wide H128 (ver Fix validado abajo).
**Fix hipótesis descartada (H127, "último-con-firma"):** que `_barrer` devuelva el ÚLTIMO candidato con firma. **REFUTADA en disco H128:** mete el accesorio posterior (acordada 47/91, art. 94 CPCC, "no se hace lugar a fs. 58/59") → rompe 86 (A1) / 93 (A2) casos en corpus y 14 en gold. La posición pura no distingue dispositivo de accesorio.
**Fix VALIDADO (H128, regla P):** `_barrer` debe devolver el **PRIMER candidato performativo con firma**, con fallback al actual (primer-con-firma) si no hay performativo. Performativo = `RE_PERF.search(chunk)` con `RE_PERF = \bse\s+(resuelve|decide|declara|revoca|confirma|hace lugar|deja sin efecto|rechaza|desestima|tiene por|admite|anula|hace saber|intima)\b`. Razón: el dispositivo de fondo SIEMPRE abre con marca performativa ("se resuelve/declara/revoca…"); el argumental que se cuela antes es no-performativo ("En consecuencia, no discutida…", "Por ello, si bien…", "Por lo expuesto, habida cuenta…") y se saltea; los accesorios posteriores son no-performativos o performativos-posteriores (y P toma el PRIMER performativo, no el último). Distingue por forma estructural, no por posición ni por enumerar verbos semánticos (no se pierde los verbos nuevos de B123, que viven en el frente taxonómico aparte).
**Evidencia (corrida en disco local, scripts `variantes_dispositivo.py` + `cruce_gold_variantes.py` + `autopsia_candidatos.py`):** sobre las 6 reglas medidas (actual, A1, A2, B=último-c/verbo, C=primer-c/verbo, P). **Corpus 5890:** rotos P=31 (mínimo; A1=86, A2=93, B=69, C=39), recuperados reales P=119 (sin pérdida a `sin_dispositivo`; B/C inflan +295 a vacío), neto P=+88 (mejor; A1=+40, A2=+33). **Gold M20 n300:** cambios en fuente-OK (probable regresión) P=7 — **los 7 son mejoras** (argumental→dispositivo: 332_p2625, 334_p941, 334_p1081, 344_p2393, 345_p583, 346_p44, 348_p405); A1/A2=14 (incluyen los 5 accesorios 331_p2913/332_p979/332_p1280/339_p1530/340_p1554 que P NO mete), B=25, C=23. Autopsia de 11 casos clave: hipótesis confirmada 11/11 (el dispositivo de fondo es el primer `perf=si` c/firma; argumentales `perf=.`; accesorios posteriores). Gates: G1 99,4%, G2 réplica cascada 0 fails, firma confiable.
**Validador propuesto:** `autopsia_rotos_P.py` (entregado H128) — autodetecta los 31 rotos de P en corpus e imprime el paisaje de candidatos (idx|zona|firma|perf|outcome|texto) + picks actual/P, para clasificar cada cambio como corrección (el actual capturaba mal, p.ej. `inadmisible_280` espurio del considerando) o regresión (hueco de `RE_PERF`). El gold solapa solo ~5% con los rotos del corpus → NO los cubre; van por lectura. Patrón esperado: correcciones `inadmisible_280`→merit (338_p1032, 340_p1380, 341_p242, 342_p259); revisar 330_p1759 (único P→`sin_dispositivo`).
**Estado del fix:** **CERRADO H130 (parser v20.0, `RE_PERF v2`).** Fix aplicado: `_barrer` devuelve el PRIMER candidato performativo-con-firma; si ninguno lo es, cae al primer-con-firma (= comportamiento v19, sin regresión). `RE_PERF v2` = `se <verbo>` (clítico opc., v1) | `(el Tribunal|esta Corte|la Corte) resuelve` | `resuelve:`. El universo "resuelve sin se" se auditó en disco ANTES de diseñar la regex (`audit_resuelve_sin_se.py`, 5890): únicas formas sin-`se` entre candidatos-con-firma = "el Tribunal resuelve" (300) + "resuelve:" (23, = Tribunal hifenado por OCR / interpuestos / "esta Corte Suprema" / "la mayoría del Tribunal"); `OTRO_RESUELVE`/`ESTA_CORTE`/`LA_CORTE`/`RESUELVE_UP` = 0 → sin over-match de instancia inferior. **Validación en disco:** outcome **+121 recup** (otro→real) / 29 real→real (dom. `inadmisible_280`→merit) / **0 regresiones a otro**; **`scan_concurrencia` (check NUEVO de pick-de-concurrencia, generaliza `scan_disidencia` con `RE_VOTO_HEAD v2` que agarra "Voto la señora/el señor ministro") = 0 sospechosos** (331_p1028 cerrado, ninguno nuevo); `es_queja` +8 recup / 2 correcciones de FP / 1 FN conocido (340_p114); votos net +1 (342_p1170 1→5 panel, 348_p1435 dedup; **332_p663 −2 = exposición de B126, frente aparte**). Re-golden [CLEAN] 5/5 + manifest re-sellado [CLEAN] 61 artefactos, parser v20.0. Scripts H130: `audit_resuelve_sin_se.py`, `scan_concurrencia.py`, `outcome_delta_P.py` (`scripts/diagnostico/H130/`).

**Antecedente H129 (regla P v1, implementada y revertida):** **IMPLEMENTADO en H129 (v20.0, `RE_PERF` con clítico opcional) y ROLLBACK a v19.0 — REABIERTO por mis-pick.** Validación en disco H129 (scripts `cruce_gold_variantes_clitico.py`, `impacto_P_clitico.py`, `autopsia_rotos_P_clitico.py`, `scan_disidencia_recup.py`): outcome **+147 corrige / 0 rompe** (119 otro→real + 28 real→real), gold n300 **7 mejoras / 0 regresiones**, `es_queja` **+6 neto** (7 quejas reales recuperadas; el clítico fixeó 346_p931). **PERO** `check_regresion` destapó **−7 filas en `csjn_casos_votos`** (4 casos); auditados sobre `.md` con `extraer_caso`: **331_p1028 = mis-pick** — la mayoría cierra "Por ello, **el Tribunal resuelve**: I)…" (sin `se` → `RE_PERF` NO matchea) seguida de Argibay según-su-voto "Por ello, **se confirma**…" → P ancla en la concurrencia (outcome=confirma de Argibay, firma solo Argibay, 9→1). **Causa: `RE_PERF` solo cubre `se <verbo>`; los performativos de mayoría sin `se` ("el Tribunal resuelve", "resuelve:", "RESUELVE:") quedan fuera → P prefiere el según-su-voto performativo sobre la mayoría.** **Blind spot de la validación H128/H129:** el scan de disidencia buscaba *votos perdedores*, no *concurrencias* (Argibay concurre, mismo resultado) → el A/B contó el `otro→confirma` como corrección. (342_p1170 1→5 = mejora; 348_p1435 dedup; **332_p663 6→4 = B126, no mis-pick.**) **Fix pendiente: `RE_PERF v2`** que matchee performativos de mayoría sin `se` — **auditar el universo "resuelve sin se" en el corpus (frecuencia + formas) ANTES de tocar la regex**, después re-implementar + re-validar con **check NUEVO de pick-de-concurrencia** (no solo disidencia) + re-correr A/B completo + votos-delta + `check_regresion` column-aware + re-golden + bump MAJOR + re-sello manifest. Scripts diagnóstico H129: `votos_delta_P.py`, `esqueja_flips_P.py` (`scripts/diagnostico/H129/`).
**Referencias cruzadas:** B123 (lo descubre), B117 (zona epílogo absorbe considerando), B120 (merit-recall), B125 (t345 sidecar, hallazgo colateral), M21 Fase 2 (frontera banner/dictamen). H127, H128. Sin ID histórico.

### B127 — Dispositivo bifásico (admisibilidad + fondo) — CERRADO H139 (premisa refutada: `search` es global)

**Componente:** capa-deriver (`clasificador_disposicion.py`, NO el parser).
**Origen / fuente del diagnóstico:** H132 (diagnóstico del bucket `no_fondo`: de 1860, 31 con verbo de fondo en el `por_ello` que el clasificador no captura).
**Causa raíz:** el dispositivo de la CSJN es BIFÁSICO — primero ADMISIBILIDAD del recurso ("se declara procedente/admisible el recurso extraordinario", "se hace lugar a la queja") y DESPUÉS el FONDO ("y se deja sin efecto / se revoca / se declara la nulidad"). `disposicion()` matchea el PRIMER verbo dispositivo; el primero es la admisibilidad (no está en el vocab de fondo ni de no-revisión) → cae a `no_fondo` sin seguir hasta el verbo de fondo tras la conjunción "y".
**Diagnóstico / evidencia:** de los 31 con verbo de fondo en el bucket `no_fondo`: **26 con `es_revision_fondo=si`** (FN reales de fondo — revocaciones/nulidades = victorias del recurrente perdidas) y **5 con `es_revision_fondo=no`** (FP de la regex de detección: el "deja sin efecto/nulidad" es de algo accesorio — cautelar/actuaciones procesales/concesión de recursos; el parser los marcó no-fondo bien: 330_p4045, 331_p1583, 334_p1272, 346_p439, 346_p960). **14 de los 26 son quejas** (fórmula "se declara procedente la queja, se hace lugar al REX y se deja sin efecto" — admisibilidad de la queja + fondo en el mismo dispositivo). **Confirmación gold:** de los 89 del bucket en el n300, solo **1** está codificado como fondo (330_p1907 = `deja_sin_efecto`); los otros 25 candidatos NO caen en el n300 → no validados contra ground truth.
**Estado de verificación:** `confirmado_caso_testigo` (330_p1907, gold) + `hipotesis_cuantificada` (26 corpus, por estructura, no validados).
**Impacto:** COBERTURA del corpus (~26 victorias de fondo subcontadas → sesga `parte_ganadora` en producción), NO la métrica validada (el gold sub-representa la fórmula bifásica; cuesta 1 caso en el n300, ~+0,7 pts). M20 sigue defendible sobre el gold.
**Validador propuesto:** enseñar a `disposicion()` a SALTAR la cláusula de admisibilidad ("se declara procedente/admisible el recurso", "se hace lugar a la queja") y leer el verbo de FONDO que sigue. Cambio de LÓGICA (no una regex más), sobre el clasificador congelado → re-validar contra el gold como held-out. Los 5 FP de la regex de detección NO se tocan (el parser ya los marca no-fondo).
**Estado del fix:** **PARCIAL.** El sub-frente **banner interpolado** (el `por_ello` trae embebido un running-head `…FALLOS DE LA CORTE SUPREMA…` que tapa el verbo de fondo) se **CERRÓ H138**: `clasificador_disposicion.py` v1.03→**v1.05** enmascara `RE_RUNNING_HEAD` en `norm()` antes de clasificar → `por_ello_cortado` 18→0, 4 interpolados recuperan fondo (330_p380/330_p960/333_p1951/344_p1444), fondo leída 2886→2892, 0 regresiones. El sub-frente **bifásico (admisibilidad + fondo)** se **CERRÓ H139 — PREMISA REFUTADA en disco.** Leído `disposicion()`: hace `pat.search(pe)` **GLOBAL** sobre todo el `por_ello` (NO "matchea el primer verbo dispositivo"); la cláusula de admisibilidad no está en el vocab DISP → no matchea ni bloquea, y el verbo de fondo tras la "y" se captura igual. Medido en disco: de **1935** `por_ello` con forma bifásica, **1917 se capturan como fondo**; los **13** que caen a `no_fondo` se leyeron uno por uno y **NINGUNO** cae por el bifásico — causas reales: truncado/banner (329_p4634/347_p474/348_p355), OCR/typo (331_p2628), OBJ fuera de vocab (laudo, "lo resuelto", "declaración de inconstitucionalidad", contracautela, "recurso de casación", "todo lo actuado") y plural `-es` en nulidad (340_p1193). **No hay lógica de salto que diseñar.** El recuperable real (≈ +0,1pp sobre `parte_ganadora`) pertenece a **OBJ-vocab + M21**, NO a B127. (vía/quejas, capa-deriver hermana). H132, **H139**. Sin ID histórico.

### B128 — `extraer_caso.py` stale post-H113: lee `considerando_text`/`por_ello_text` de `csjn_casos.csv`, que ya no los tiene — CERRADO H135

**Componente:** diagnóstico (`scripts/diagnostico/extraer_caso.py` v2.1, herramienta canónica no ligada a sesión).
**Origen / fuente del diagnóstico:** H134 (al intentar usarla para auditar arbitrariedad por remisión al dictamen).
**Causa raíz:** H113 separó el texto pesado a un sidecar — `considerando_text` y `por_ello_text` viven ahora en `output/parser/csjn_casos_textos.csv` (cols 2-3) y ya NO están en `csjn_casos.csv`. Pero `extraer_caso.py` sigue leyendo del canónico (`CSV_CANONICO = .../csjn_casos.csv`, línea 60) y hace `fila.get("considerando_text","")` / `por_ello_text` (líneas 121-122) → ambos devuelven `""`.
**Diagnóstico / evidencia (verificado en disco H134):** `head -1 csjn_casos.csv` NO contiene `considerando_text`/`por_ello_text`; el sidecar SÍ. En el script: `ancla` (121) y `pe` (122) quedan vacíos; el char-count y el flag `TRUNCADO` (213/230) reportan 0/completo erróneo. Modos que dependen del ancla → **muertos**: `--md` override, fallback por glob, `--blind`, y el sanity-check ancla↔bloque. **La extracción canónica por rango de líneas sobre el `.md` (líneas 158+, vía `source_file` + rango) SÍ funciona** — no depende de esas columnas.
**Estado de verificación:** `confirmado_cuantificado` (columnas inspeccionadas en disco; rutas/líneas del script confirmadas).
**Validador propuesto:** leer `considerando_text`/`por_ello_text` del sidecar `csjn_casos_textos.csv` (join por `caso_id_canonico`) en vez del canónico; o re-derivar el ancla del `.md` directamente. Fix mínimo: cargar el sidecar y mergear las dos columnas a `fila`.
**Estado del fix:** **aplicado y validado (H135), commit `0333379`.** `extraer_caso.py` v2.1→**v2.3**. (1) **B128:** tras cargar la fila del canónico, mergea `considerando_text`/`por_ello_text` desde el sidecar `csjn_casos_textos.csv` por `caso_id_canonico` (mismo join que `derivar_recursos.py`), solo si faltan; degrada con WARN si el sidecar no está. Revive `--md`/`--blind`/glob/sanity-check. Nuevo flag `--csv-textos`. El flag `TRUNCADO@2000` muerto post-H113 se reemplazó por largo+fuente honestos. (2) **Display:** el `norm()` mezclaba dos transformaciones (des-hifenado + colapso de espacios); ahora **default = CRUDO** (el `.md` tal cual) + perillas ortogonales `--norm` (atajo), `--deshifen`, `--colapso`. Decisión de diseño: la herramienta de diagnóstico NO reusa la normalización del parser a propósito — replicarla heredaría sus errores y cegaría el contraste fuente↔CSV (por eso tampoco se sube `parser.py` para copiarla). Sanity-check sigue sobre el normalizado total (sin WARN falso). **Validación en disco:** 332_p663 (POR_ELLO poblado; char-count del sidecar 12453; firmas partidas Fayt/Zaffaroni de B126 visibles en crudo); 329_p142 (POR_ELLO poblado, char-count 162; running-head embebido en el dispositivo visible). NO toca pipeline ni golden.
**Referencias cruzadas:** H113 (split del sidecar, causa), B102 (otro bug de la misma herramienta, CERRADO H094), B125 (t345 con sidecar vacío: el BLOQUE del `.md` lo muestra igual), B126 (firmas partidas, visibles con el default crudo). H134, **H135**. Sin ID histórico.

### M25 — `parte_ganadora`: detector real del texto en vez de derivarla de la disposición — DESCARTADO H158 (lockeado)

**Componente:** capa-deriver (`clasificador_disposicion.py` / `derivar_recursos.py`).
**Origen / fuente del diagnóstico:** H140. Al examinar por qué `parte_ganadora` da el κ más bajo del set M20 (**0,653 [0,504–0,783]**, "sustancial", frente al casi-perfecto del resto).
**Causa raíz:** `parte_ganadora` NO se lee del texto — se *deriva* de la disposición (`out["parte_ganadora"] = out["disposicion"].map(parte_ganadora_regla)`). Es una proyección de disposición, no una detección independiente. "Quién gana" necesita el ROL procesal (quién recurrió) y la GRANULARIDAD (total vs parcial), que el verbo dispositivo no contiene.
**Diagnóstico / evidencia (H140, medido sobre el gold n=135 fondo):** la regla determinística óptima disposición→parte (deja_sin_efecto/revoca→recurrente_gana; confirma→recurrente_pierde; modifica→parcial) toca un **TECHO de 0,889** — aun con la disposición perfecta no puede superarlo. Los 15 que escapan son SEÑAL, no ruido, en dos grupos:
- **parcial (8):** `329_p3213`, `332_p962`, `337_p373` (confirma); `329_p5007`, `337_p505`, `349_p280` (revoca); `348_p296`, `332_p2208` (deja_sin_efecto). Resultado mixto que una disposición binaria no refleja.
- **inversiones de rol (7):** confirma→recurrente_gana `329_p5368`/`331_p2257`/`340_p1450`/`344_p344`; revoca→recurrente_pierde `333_p300`/`333_p1639`; deja_sin_efecto→recurrente_pierde `346_p675`. La disposición favorece a una parte pero el recurrente está del otro lado.
**Efecto en el κ:** además del techo, el desbalance (`recurrente_gana` 104/135 = 77%) infla pe y comprime κ → accuracy 0,794 pero κ 0,653. Las clases minoritarias (`parcial`, `recurrente_pierde`) son las que κ premia; un detector real que las recupere sube el κ fuerte, no solo el accuracy.
**Validador propuesto:** extraer los 15 con `extraer_caso.py`, confirmar que son inversiones/parciales genuinos (no error de codificación del gold). Si lo son → detector de texto leyendo rol procesal (`es_queja` + vía/tipo de recurso + partes) + granularidad. Banco de prueba = esos 15.
**Actualización H151:** los 8 `parcial` recodeados a mano leyendo el `.md` y colapsados a binario por la regla SCDB (`partyWinning` no tiene clase parcial; victoria parcial = gana) → `329_p3213`/`337_p373`→pierde, resto→gana, Maza→gana. Con el parcial resuelto, el banco efectivo del detector de texto se concentra en las **7 inversiones de rol** (la señal genuina que el verbo dispositivo no contiene). Gold consolidado en `planilla_M20_57GOLD_parte_limpia.xlsx` (134 fondo, 110 gana / 24 pierde). **κ recomputado H151: 0,784** [.632–.908] (n=134, acuerdo 0,933) — sube de 0,653; el residual (~9 desacuerdos) son las 7 inversiones de rol = el banco del detector de texto.
**Actualización H153 (Ruta 1 — `parcial` eliminado del OUTPUT):** la regla de derivación `parte_ganadora_regla` (`clasificador_disposicion` v1.08→**v1.09**) deja de emitir `parcial`: `modifica` entra al grupo gana (SCDB: `partyWinning` binario, victoria parcial = gana; blindaje no-reformatio-in-pejus — el recurrente no sale peor de su propio recurso). Los **3 únicos `parcial` del corpus** (`329_p2864` Olivan/superintendencia, `331_p1282` Patoco c/ ANSeS/movilidad, `331_p1890` Picapau/pesificación) — los tres `multi_recurso=no`, los tres coincidían 1:1 con `disposicion=modifica` — validados a mano sobre el `.md` (extraídos con `extraer_caso.py`) → los tres `recurrente_gana`. `recursos.csv` re-derivado: `parte_ganadora` **binario {recurrente_gana 2335 / recurrente_pierde 537 / no_aplica 3018}**, 0 `parcial`, 3 celdas cambian. `disposicion()` INTACTO (κ disposición 0,912 sin tocar); firma de la regla sin cambio (call site `.map` del deriver intacto). **κ-parte 0,784 sin cambio** (los 3 no caen en el gold n=134). Manifest re-sellado **[CLEAN] 63** (`recursos.csv` sha `e4e90c08d091…`, 5890 filas, deriver v0.5). **M25 SIGUE ABIERTO:** esto alinea el OUTPUT con el gold binario de H151 (elimina el valor `parcial`), pero el detector de texto de las **7 inversiones de rol** —la señal genuina que el verbo dispositivo no contiene— sigue sin construir.
**Estado de verificación:** `confirmado_cuantificado` (techo 0,889 medido en disco H140).

**Actualización H158 — DESCARTADO y LOCKEADO.** Probadas en disco las dos rutas determinísticas para detectar las inversiones de rol: (1) el cruce `disposicion × recurrente_rol` over-firea (`confirma×demandada` 61 casos para ~3 inversiones; `deja×demandada` 164 para 1); (2) el marcador de disposición `"con el alcance"` over-firea ~3:2. La señal que separa una inversión real de una no-inversión es de **MÉRITO** (a favor de quién era la sentencia revisada y de qué lado está el recurrente), no un patrón presente en `{disposicion, recurrente_rol, por_ello}` — par mínimo `342_p1393`/`344_p344`: `por_ello` casi byte-idéntico + firma `(confirma,demandada)` idéntica, lecturas opuestas. **Detector determinístico inviable; no hay banco que detectar por patrón.** Sin cambios canónicos (parser v22.0 intacto, golden [CLEAN]).
**Estado del fix:** DESCARTADO — no reabrir sin evidencia nueva.
**Estado del fix:** DESCARTADO H158 (lockeado), ver arriba. Esta línea decía antes "no diseñado (es el campo v0.3 que `derivar_recursos` ya anota: eje queja/concedido, admisión)"; se corrigió en H232 porque contradecía el descarte.
**Referencias cruzadas:** M20 (validación), disposición (`clasificador_disposicion`), B127 (OBJ-vocab toca parte). H140. Sin ID histórico.

### B129 — Falso inoficioso: `result\w+ inoficioso` (dictamen PGN) clasifica revocación como `abstracto` — CERRADO H145

**Fix aplicado (H145):** el lookahead `(?![^.]{0,40}(?:dictamin|procurador))` se incorporó al guard `RE_DISP_INOFICIOSO` de `clasificador_disposicion` v1.08 (gate function `es_revision_fondo`, NO al parser — `outcome`/`is_merit_decision` siguen con el bug, pero el gate ya no cuelga de ellos tras el rewiring). Absorbido por el rewiring M26, no commit standalone. Validado en disco corpus: 24 asides-dictamen conservados como fondo (revoca/deja/procedente), 22 mootness genuina fuera de fondo; n300 gate 0,946, 0 regresión.

**Componente:** parser (`RE_DISP_INOFICIOSO` + pattern alto abstracto).
**Origen / fuente del diagnóstico:** H138 (alta) / H141 (diagnóstico cerrado). Caso testigo `334_p1272` (salvataje hipotecario, leyes 25.798/26.167).
**Causa raíz:** alt-2 `(?:deviene|torna|result\w+)\s+inoficioso` matchea "resultando inoficioso que dictamine el PGN" → devuelve `abstracto` ANTES de que la cascada vea "se revocan" → `outcome=abstracto` → `is_merit=0` → `es_revision_fondo=no`. Es un aside del dictamen, no mootness de fondo. Fórmula endémica CSJN; el comentario de B119 (parser ~l.493-496) ya lo anticipaba.
**Diagnóstico / evidencia (H141):** A/B validado (`scripts/diagnostico/H141/ab_b129_inoficioso.py`) — **25 flips** `abstracto`→`{revoca 5, procedente 16, confirma 2, hace_lugar 1, nulidad 1}`, **0 regresiones**, `348_p1499` intacto, los 25 ∈ MERIT_OUTCOMES, `is_originaria=0`, eyeball = falso-inoficioso genuino.
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto / fix:** lookahead `(?![^.]{0,40}(?:dictamin|procurador))` en `RE_DISP_INOFICIOSO` + pattern alto. VALIDADA en A/B.
**Estado del fix:** **APLICADO / CERRADO H145** — el lookahead va en el guard del gate (`es_revision_fondo`, clasificador_disposicion v1.08), no en el parser; absorbido por el rewiring M26.
**Referencias cruzadas:** M26 (lo subsume), B119. H141, H145.

### B131 — `nulidad del auto de concesión` puede clasificarse como fondo — CERRADO H143

**Componente:** parser / `clasificador_disposicion`.
**Origen / fuente del diagnóstico:** H141 (taxonomía del refactor M26, corte de nulidad).
**Causa raíz:** el pattern `nulidad` de `clasificador_disposicion` usa `OBJ` que incluye `auto` → puede matchear "nulidad del auto de concesión" (que es procedimiento) como `nulidad` sustantiva (fondo).
**Diagnóstico / evidencia:** hipótesis del corte de nulidad. **Cuantificado parcialmente H142:** el A/B muestra **30 casos `outcome=nulidad_concesion` que el deriver etiqueta `disposicion∈fondo`** (los gana el de-interleave) — hotspot exacto donde el `nulidad` del clasificador podría estar colando "nulidad del auto de concesión" como fondo. Falta el por_ello de esos 30 para confirmar.
**Estado de verificación:** `confirmado_caso_testigo` (30 candidatos cuantificados H142; eyeball pendiente, requiere `csjn_casos_textos.csv`).
**Validador propuesto:** grep de "nulidad del auto" / "nulidad ... concesión" en `por_ello_text`; verificar que `nulidad_concesion` (pre-cascade del parser) lo agarre antes que `nulidad`, o desambiguar el regex del clasificador.
**Estado del fix:** aplicado (CERRADO H143, commit `a890d92`, `clasificador_disposicion` v1.06 → v1.07, pre-cascada `RE_NULIDAD_CONCESION`). H230: la v45.0 tiene 42 casos con disposición `nulidad_concesion`.
**Referencias cruzadas:** M26, H141. Sin ID histórico.
**Nota H170:** el guard `RE_NULIDAD_CONCESION` (cerrado H143 con esta entrada) tiene la ventana insuficiente cuando la referencia al auto se intercala («nulidad parcial del auto de fs. … en cuanto … concedió», testigo `343_p2098`) → gap registrado como sub-causa (b) de **B140**.

### B133 — `clasificador_admision` sub-marca la cuestión abstracta (mootness) como NO inadmite — CERRADO H148

**Componente:** deriver (`clasificador_admision.py`, eje admisibilidad).
**Origen / fuente del diagnóstico:** H147 (A/B del re-cableo de `causa_inadmisibilidad` + corrección doctrinal de Guillermo, respaldada por el tratado de la Secretaría: la mootness es decisión de ADMISIBILIDAD — la actualidad del agravio es requisito de admisibilidad, no fondo; sin caso vivo se rechaza el planteo sin entrar al fondo).
**Causa raíz:** `clasificador_admision` keyea en señales de concesión/gate (procedente / hace lugar / admisible) y NO reconoce "se declara abstracta la cuestión" como inadmisión. La mootness pura no trae verbo de mérito ni marcador de inadmisión explícito → cae a `admite` / `sin_marcador`.
**Diagnóstico / evidencia (5890):** de 148 `outcome=abstracto`, solo **5** son `admisibilidad=inadmite`; 143 quedaron `admite`(49) / `sin_marcador`(87) / `no_aplica`(7). Split: **~96 abstracción pura** (`disposicion=no_fondo`, gate=no) → deberían ser `inadmite` + causa `CUESTION_ABSTRACTA`; **~52 mixtos** (verbo de mérito real: 28 revoca + 15 deja_sin_efecto + 4 nulidad…) → son mérito, el abstracto es un subtema secundario (vive en `outcome` legacy), NO se tocan.
**Estado de verificación:** `confirmado_cuantificado` (sobre 5890, en disco H147).
**Validador propuesto:** detector `se declara abstracta la cuestión` / `devino abstracto` (ancla dispositivo; guard contra el mixto = sin verbo de mérito en `disposicion`) → `admisibilidad=inadmite`; A/B sobre los ~96 puros; re-medir κ-admisibilidad. Rótulo de causa confirmado por la Secretaría: `CUESTION_ABSTRACTA` ("cuestión abstracta" / "falta de actualidad del agravio").
**Estado del fix:** aplicado (CERRADO H148, `clasificador_admision` v0.1 → v0.2; si `outcome` es `abstracto` y la disposición no es de fondo, la admisibilidad es `inadmite`). H230: la regla está en `clasificador_admision.py`, línea 80.
**Referencias cruzadas:** H147, M26 paso 3 (re-cableo causa), κ-admisibilidad (verificación diferida H146), M27 (vocabulario canónico). Sin ID histórico.

### B135 — `is_originaria` SUBDETECTA: señal de demanda originaria disponible pero no usada en el gate — CERRADO COMPLETO H181 ((a)+(b) H172 · (c) H181)

**Componente:** parser (`es_originaria`, L1285) / eje is_originaria.
**Origen / fuente del diagnóstico:** H156 (al reconciliar el residual de M29: ¿por qué tantos fallos sin recurrente? — separar originaria real de acceso-denegado).
**Causa raíz:** `es_originaria` no aprovecha toda la señal disponible. `RE_CN_DEMANDA_ESTADO` (parser L1277-1321) está DEFINIDA pero NUNCA USADA en `es_originaria` — el detector deja afuera demandas originarias que el case_name marca (`c/ Provincia de …` / `c/ Estado Nacional` en posición de demanda directa, sin a-quo ni recurso).
**Diagnóstico / evidencia:** pool de **275 fallos** con `case_name` tipo `c/ Provincia|Estado` pero `is_originaria=0`, de los cuales **133 son de mérito**. PERO la precisión de case_name SOLA es baja ≈**11%** (medido sobre 64 legibles: 22 apelación / 7 originaria / 3 ambiguo / 32 indeterminado) → el case_name NO alcanza para flipear; un `c/ Provincia` puede ser apelación de un juicio donde la provincia es parte, no acción originaria. Total `is_originaria=1` hoy = **546** (consistente con la cota doctrinal "~500-550").
**Estado de verificación:** `confirmado_cuantificado` (275/133 sobre el corpus; precisión 11% sobre muestra de 64 — H156).
**Validador propuesto:** señal COMPUESTA en `es_originaria` (case_name `c/ Estado-provincia` **+** corroboración de demanda-originaria del cuerpo **+** ausencia de recurso/a-quo), NO case_name a secas. Cuantificar el flip-limpio corpus-wide requiere `csjn_casos_textos.csv`; eyeball del subconjunto ambiguo.
**Estado del fix:** no diseñado. Toca el parser → re-golden (NO aprovecha lo de H156, que es capa-deriver). Limpia el denominador de M29 (separa originaria real de acceso-denegado) y desbloquea/depura **B134** (los 2 contradictorios via=REX).
**Referencias cruzadas:** **B134** (originarias leak a inadmite), **post-B010** (recalibrar is_originaria, ahora cuantificado), L624, M27. H156. Sin ID histórico.

**Actualización H170 (D1/M39), `confirmado_cuantificado` — TRES sub-causas nuevas:**
**(a) Regex angosta:** `RE_COMPETENCIA_ORIGINARIA` (parser L1260) exige la cola «de esta Corte / del Tribunal / de la Corte Suprema»; las fórmulas «mantener su / asume su competencia originaria para dictar sentencia» NO matchean. Medido (consistencia_merito v0.3): **15/15 del bucket M1 recuperables por el ensanche** — 329_p2226, 329_p2688, 329_p3894, 329_p4944, 330_p563, 331_p1690, 332_p1688, 332_p2265, 332_p2842, 334_p996, 334_p1821, 337_p901, 338_p652, 342_p2198, 348_p983. Guard obligatorio antes de aplicar: holding-vs-antecedente («competencia originaria» citada de un precedente no debe flipear) + validar 0 flips sobre las 546 actuales.
**(b) Guionado + banner parte la señal:** verificado en disco (sidecar de `337_p234` Credicoop): «competencia origi- [running head 247 DE JUSTICIA…] naria de esta Corte» — la palabra partida por fin de página derrota CUALQUIER regex sobre texto crudo, incluso la amplia. La detección debe correr sobre texto normalizado (des-guionado + banner mask) → **los 15 de (a) son PISO**; cardinalidad real del miss por guionado pendiente de medir corpus-wide. **Re-jerarquiza D5** (asimetría de normalización intra-deriver, ver M40): deja de ser consistencia/elegancia y pasa a condición previa del fix.
**(c) Carátula invertida:** `RE_CN_DEMANDA_ESTADO` (L1278, la regex huérfana) NO cubre la forma canónica de Fallos «X c/ <Nombre>, Provincia de» (verificado: «Bustos c/ La Pampa, Provincia de»; «Coihue S.R.L. c/ Santa Cruz, Provincia de») — 0/15 flags en M1 y 3/13 en M2C siendo casi todos pleitos contra provincias. Cablearla tal cual está rendiría poco; normalizar la forma invertida es parte del fix de la señal compuesta.
**El ensanche (a) NO cierra B135:** `329_p3403` (Ferrari de Grand, señal en el Resulta) y `344_p3476` (Coihue, señal solo en Resulta/voto concurrente) tienen la mención FUERA de `considerando_text` → la señal compuesta (case_name normalizado + corroboración + ausencia de recurso/a-quo) sigue siendo necesaria. **Originarias adicionales confirmadas por lectura H170:** 329_p3403, 337_p234, 344_p3476 (+ 348_p473 ya adjudicada H161). Post-B136 este bug contamina `is_merit` directamente (la originaria no detectada cae a la cascada de apelados). Orden del fix: B135 es el paso 1 de M39.

**Cierre H172 — sub-causas (a)+(b) IMPLEMENTADAS y validadas en disco (parser v23.0→23.1), `confirmado_cuantificado`:**
Fix cableado a `es_originaria`: **(b)** `RE_RUNNING_HEAD.sub(" ", cuerpo)` ANTES de `_unhyphenate` — el banner intercalado partía la señal («competencia origi-[banner]naria») y `_unhyphenate` unía el guión con el NÚMERO de página (`\w` matchea dígitos), no con «naria». Miss por guionado corpus-wide **medido = 1** (337_p234 Credicoop; los 15 de (a) NO eran piso, eran casi el techo). **(a)** 5ª señal `competencia originaria` pelada, DESPUÉS de las 4 existentes, con 4 guards POR-MATCH calibrados contra FP leídos: `local` (cita CIDH «competencia originaria local», Barreto Leiva: 337_p901/342_p2389), `apelada` («originaria o apelada», aside doctrinal: 339_p1254), `precedente` («…originaria en la causa "X"»: 345_p220), `provincial` (tribunal/constitución provincial en ventana previa W=120: 329_p6072 TSJ Neuquén, 330_p76 Const. del Chaco).

**Metodología (PoC read-only antes de tocar el parser):** `scripts/diagnostico/H172/poc_b135_flips.py` v0.1→v0.3, importa detectores reales del parser (Gate 3), mide el flip-set corpus-wide bajo las condiciones EXACTAS del fix. Anclas A1 (replicación es_originaria == columna publicada), A4 (0 pérdidas 1→0), A2' (14/14 M1), A3 (Credicoop por mask), A5 (7 FP fuera), A6 (igualdad exacta contra set de 43) — TODAS [OK] en v0.3. Los 8 flips ambiguos adjudicados por lectura contra el `.md` (extraídos H172).

**Flip-set final = 43 = 39 TP + 4 FP-F5 aceptados.** Clases de FP identificadas y su tratamiento: **F1** «originaria local» CIDH (guard `local`), **F2** tribunal provincial (guard `provincial`), **F3** «originaria o apelada» (guard `apelada`), **F4** precedente «en la causa X» (guard `precedente`), **F6** doctrina causa-o-controversia art. 116/117 (resuelto al RECHAZAR el ensanche art.117), **F5** historia procesal narrada / doctrina — NO regexeable sin overfit → **4 FP ACEPTADOS y documentados**: 349_p163 (Banco de Bosques, cautelar), 347_p2146 (Cruz c/ Tucumán), 347_p2286 (Ferrari-Levinas), 334_p1842 (Sorrento, precedente citado ANTES de la mención → guard precedente no aplica). **Costo real medido del FP-F5: 347_p2146 pierde is_merit** (REX de mérito genuino que al marcarse originaria cae porque es_de_fondo no ve verbos de demanda) — 1 caso de mérito incorrecto contra 39 TP. Los otros 3 F5 no tenían is_merit que perder.

**Ensanche de `RE_ART_117_CN` a «116 y 117»: medido y RECHAZADO.** Contribución marginal corpus-wide = 0 TP / 1 FP (348_p841, doctrina causa-o-controversia en REX). `RE_ART_117_CN` queda INTACTA; la señal pelada ya cubre los holdings «artículos 116 y 117».

**M1 corregido 15→14:** 337_p901 (Duarte, doble conforme penal) adjudicado FP — su única mención de originaria es la cita CIDH; es REX penal, no originaria. Su membresía en M1 era mecánica (señal amplia + is_merit=1 + is_originaria=0), no adjudicada. Gemelo confirmatorio 342_p2389 (misma cita párrafo 90 Barreto Leiva).

**Validación post-cableado (`verificar_b135_post.py` v0.2, diff fila-a-fila vs golden):** P1 is_originaria=1 546→**589** [OK]; P2 43/43 [OK]; P3 7/7 FP fuera [OK]; P4 cambios confinados a los 43 IDs × {is_originaria, is_merit_decision, tribunal_origen_status} [OK]. **Ripple de is_merit BIDIRECCIONAL** (B136 sobre las 43 nuevas): 3003→**3006** (+6/−3). Suben (0→1, todas `rechaza`-de-fondo, mérito denegatorio que el verbo apelativo no veía): 329_p2088, 330_p748, 330_p4064, 332_p552, 334_p376, 337_p712. Bajan (1→0): 329_p2226 (caducidad en originaria, correcto), 329_p3894 (M1, `hace_lugar` — **eyeball pendiente H173**: ¿a la demanda o a un incidente?), 347_p2146 (FP-F5, costo documentado). Golden re-sellado (csjn_casos sha b8a21dcd1169), recursos re-derivado v0.6, manifest [CLEAN] 64.

**Efecto en M39 (paso 1):** divergencia 234→**219**. Los 14 M1-verdaderos convergieron. El «1» que `consistencia_merito` v0.3 sigue reportando en M1 (337_p901) es divergencia del detector de DIAGNÓSTICO (regex `RE_ORIG_AMPLIA` sin guards) contra el parser — en el parser 337_p901 está correctamente en 0. **M1-real-del-parser = 0.** (Fix cosmético opcional: portar los 4 guards a la regex amplia del diagnóstico.)

**Sub-causa (c) — señal compuesta — PENDIENTE:** case_name «c/ Provincia|Estado» normalizado (incl. carátula invertida «X c/ Nombre, Provincia de») + corroboración de demanda-originaria + ausencia de recurso/a-quo. NO cablear case_name solo (precisión ≈11%, H156). Casos con señal fuera de `considerando_text` que (a)+(b) NO recuperan: 329_p3403 (Ferrari de Grand, señal en el Resulta), 344_p3476 (Coihue, voto concurrente) — siguen en M2C. Es diseño de precisión para sesión dedicada.

**Cierre H181 — sub-causa (c) IMPLEMENTADA y validada en disco (parser v24.0→24.1), `confirmado_cuantificado`:** señal 6 COMPUESTA en `es_originaria` = case_name demanda-contra-Estado/Provincia (`RE_CN_DEMANDA_ESTADO` ensanchada con la forma invertida «c/ <Nombre>, Provincia de» — Ferrari L191 «c/ Entre Ríos, Provincia de», Coihue L499 «c/ Santa Cruz, Provincia de»; la regex deja de ser huérfana) ∧ `_orig_pelada_con_guards` reusada INTACTA (4 guards H172) sobre la ventana RESULTA (`_ventana_resulta`: apertura `RE_VISTOS` → primer `RE_CONSIDERANDO`, verbatim de `poc_b135c` v0.1). La señal de los objetivos vivía en el Resulta («A fs. 380 esta Corte asume su competencia originaria», 329_p3403 L335; «a fs. 90/91, esta Corte declara su competencia originaria», 344_p3476 L607) — fuera de `considerando_text` por construcción. PoC en disco: A0 identidad 0 diffs/5890 · pool 326 → 6 · **flip-set 6 = 6 TP adjudicados por lectura** (329_p3168, 329_p3403, 340_p1025, 342_p917, 344_p3476, 348_p1686) · 0 FP · F5 intactos. Ripple: **is_originaria 589→595** · is_merit +5 vía rama originaria del gate (Equística requirió además v1.16: «Condenar AL Estado» rompía `\bcondenar\s+a\b` de `RE_FONDO_EXTRA_GRANT` por la contracción — ensanche `al?`, poc_condenar_al: flip-set 1=testigo, 0 pérdidas, 0 FP-costas, superficie no-originaria 5 con efecto 0) · `tribunal_origen_status→originaria` en los 6 (Coihue corrige `apelado_detectado` FALSO — contraejemplo del flag como señal de a-quo). **Ruta D (dispositivo: verbos-de-demanda en el pe ∧ contra-Provincia ∧ sin a-quo) evaluada y DESCARTADA-FUNDADA:** su testigo único 348_p473 = fila fantasma (⊂ 348_p461 La Rioja, ya orig=1/merit=1 — ver constancia B045). Corrección de constancia H178: los «3 costos autorreparables» eran **2 reales + 1 espurio**. Golden/manifest: ciclo empaquetado con v1.16, casos 6 filas / votos 28 (2 D-por-fallback en Barrick → B137), [CLEAN] 64.

### M39 — Eje de mérito bicapa divergente: `is_merit` ⟺ `es_revision_fondo` (234 mismatches, taxonomía M1-M5 cerrada) — CERRADA H178 (paso 3 ejecutado; divergencia 0; D1 retirado)

**Componente:** parser (`is_merit_decision` vía outcome) + deriver (`es_revision_fondo` vía disposicion+guards) — el eje vive en DOS capas con derivaciones distintas; B136 las unificó SOLO en la originaria (vía `es_de_fondo`).
**Origen / fuente del diagnóstico:** H170 (auditoría REE, ítem D1; `scripts/diagnostico/H170/consistencia_merito.py` v0.1→v0.3 — v0.2+ importan `norm`/`DISP`/`RE_RECHAZA_REC` del clasificador real, no regex paralelas).
**Diagnóstico / evidencia:** `confirmado_cuantificado` — **234/5697 fallos (4,1%), 0 en las 546 originarias, 0 residuales**. Desglose FINAL (v0.3 en disco + **19 testigos leídos contra el `.md`**):
- **M1_ORIGINARIA_PERDIDA (15):** originarias no detectadas por la regex angosta → error de AMBAS capas → **B135** (sub-causa a; recuperables por ensanche, son PISO por la sub-causa b).
- **M2A_SOBREINCLUSION (98):** hace_lugar/procedente sobre acto procesal/vía (citaciones, quejas por ordinario, suspensiones) — **el gate tiene razón**, error de `is_merit`. Testigos: 329_p222 (OSDOP, citación de terceros), 329_p926 (Vaggi, queja por mal denegado), 329_p623 (Casas, «sin pronunciamiento sobre el fondo» textual).
- **M2B_OUTCOME_FONDO (18):** outcome de fondo × gate=no. Adjudicado MIXTO sobre 4 testigos: 2 FN reales del gate por objeto material (332_p731, 340_p411 → **B139a**) y 2 aciertos del gate con outcome equivocado (330_p251 Carrillo dejar-sin-efecto-la-EXCUSACIÓN; 333_p1152 Rivera nulidad por vicio pupilar). IDs completos: 330_p251, 330_p1950, 330_p4396, 332_p731, 332_p2797, 333_p1152, 337_p1024, 338_p234, 338_p284, 339_p852, 340_p411, 341_p1924, 344_p2513, 345_p722, 347_p729, 348_p83, 348_p1714, 349_p207 — los 14 no leídos exigen adjudicación caso a caso antes de cualquier fix masivo.
- **M2C_CAND_ORIGINARIA (13):** hace_lugar × no_revision_demanda. 3/3 testigos = fondo real: 337_p234 y 344_p3476 **originarias confirmadas** (señal fuera de `considerando_text` → B135) — con 329_p3403 (Ferrari de Grand) y 348_p473 (H161) suman **4 originarias confirmadas del bucket**; 331_p100 (Tucumán c/ Fisco) NO es originaria sino sentencia sustitutiva art. 16 in fine ley 48 (→ **B139b**). IDs restantes sin leer: 331_p718, 332_p2559, 333_p1279, 337_p548, 337_p1174, 338_p113, 344_p277, 348_p895.
- **M3_MIXTO (44):** dispositivo mixto — `outcome` ancla el PRIMER verbo (de gate), `disposicion()` lee el de fondo con search global. **El gate tiene razón.** Testigo: 329_p1767 (Mathieu).
- **M4_ASIDE_B129 (24):** coincide EXACTO con los «24 asides conservados» de B129/H145 — **validación cruzada independiente**. El gate tiene razón. Testigo: 334_p1272 (Breitfeld).
- **M4_ABSTRACTO_OTRO (3):** adjudicado 3/3 — 337_p850 (Malossi) fondo real, el aside es «inoficioso…**recursos de hecho**» (variante del patrón B129 del lado parser/outcome, el lookahead del deriver la cubre y el del parser no existe); 329_p5261 (ADC) y 343_p2098 (Paccagnini) = FP del gate → **B140**.
- **M5_RECHAZA_REC (19):** FP del gate por `RE_RECHAZA_REC` en denegatoria de acceso pura → **B138**.
**Impacto:** `is_merit` se denormaliza a votos (define el universo del audit B137), es denominador de la cobertura de partes (92,8% M29) y delimitó el golden M20. Hoy el corpus publica DOS respuestas a «¿decidió el fondo?» en 234 casos. Pesa sobre Dataverse (M35-④+B136): decidir si la publicación documenta la divergencia o espera la unificación.
**Fix (diseñado, NO implementado) — por mecanismo y EN ORDEN OBLIGATORIO:** (1) **B135** (ensanche + normalización de señal + señal compuesta) → M1 converge solo vía `es_de_fondo`; (2) **bugs del gate**: B138, B139, B140 → como guards, verbo lockeado intacto; (3) recién entonces **extender el patrón B136** (clasificador como fuente única; `is_merit` derivado, no paralelo) a todo el corpus → absorbe M2A/M3/M4 por construcción. **El orden inverso consagra los FP del gate como canon.** Cada paso: re-golden + re-derivar + re-κ.
**Actualización H171:** cardinalidad corpus-wide del paso 2 MEDIDA (`scripts/diagnostico/H171/cardinalidad_gate.py` v0.2, read-only, anclas contra D1 [OK]): B138=19 cerrado (0 invisibles) · B139a=59 brutos estratificados · B139b=13/178 (la vía derivada resuelve, restringida a no-originarias) · B140a=3 fuertes (1 FP confirmado ADC, 1 acierto 340_p1973 art. 16 in fine, 1 pendiente doctrinal 329_p5115) · B140b=10 cerrado (9 invisibles, fórmula única). Detalle y adjudicaciones en cada entrada. El orden del fix NO cambia.
**Constancia H172 — PASO 1 (B135) EJECUTADO.** El paso (1) del orden lockeado se implementó (B135 sub-causas a+b, parser v23.1) y se midió: divergencia **234→219**, los 14 M1-verdaderos convergieron vía `es_de_fondo` (B136), ripple bidireccional de is_merit 3003→3006. El orden de fix SIGUE lockeado — próximo es (2) guards del gate (B138/B139/B140), con la adjudicación de H172 ya hecha: B138 = 17 FP + 2 aciertos ordinarios (guard debe excluir via=ordinario + barrer por objeto), B140a cardinalidad real = 1 (ADC/329_p5261). B135(c) señal compuesta queda como refinamiento, NO bloquea el paso 2.

**Constancia H175 — PASO 2 SUSTANCIALMENTE EJECUTADO (B138 ✓ + B140b ✓ + B140a documentado).** B138 cerrado con guard lista-positiva (v1.12, 11 flips; la lectura de testigos REVIRTIÓ el diseño v1 pre-instalación — Minaglia 330_p3801 fondo real → B142) y B140b cerrado con ensanche de `RE_NULIDAD_CONCESION` (v1.13, 10 flips de verbo, ripple a admisibilidad adjudicado). Divergencia: 219→208 (B138: 17 convergen menos los residuales)→**216** (B140b: +9 invisibles EXPUESTOS = residuo lado parser [outcome=nulidad / is_merit=1, copia propia de la regex en parser L470 sin tocar], −1 Paccagnini). Los 9 expuestos son la señal honesta de que el instrumento ahora VE lo que antes coincidía-en-error; se absorben en el paso 3. Gold n300 intacto (clave byte-idéntica con v1.13). Restante del paso 2: **B139** (re-estratificar los 59 contra el corpus post-B141 antes de decidir guard o diferir) — luego paso 3.

**Constancia H176 — PASO 2 COMPLETADO (B139 re-estratificado, adjudicado y diferido-fundado; superficie originaria cerrada v1.14).** Los 59 brutos de B139a re-corridos post-B141/B138/B140b (mismo total, composición rotada 42/17); 17 lecturas adjudicadas caso a caso: 10 FN reales del gate (5 mecanismos, documentados-sin-guard — detalle en B139) + ~7 aciertos-del-gate con outcome equivocado del parser (1950, 4396, 1024, 852, 2513, 83, 1857) que son **insumo directo del paso 3**. Micro-unidad cableada: v1.14 (+«impugnación», gemelos San Juan) → is_merit 3008→**3010** · gate=si 2948→**2950** · **divergencia 216 SIN CAMBIO** (flip bicapa simétrico — el fix es tan invisible al instrumento como lo era el bug, tercera instancia documentada de la clase coincide-en-error junto a 334_p1047/B142 y los 16 de B143). Criterio de codebook nuevo (nulidad de sentencia vs. de actuaciones) destapa **B143** (16 FP latentes del gate, invisibles). Golden re-congelado (2+13 filas, solo is_merit), clave n300 byte-idéntica probada vía git, manifest [CLEAN] 64. **El orden lockeado avanza: próximo es el PASO 3** (is_merit derivado del clasificador como fuente única) — absorbe los 9 expuestos de B140b + los ~15 aciertos-del-gate/outcome-equivocado ya adjudicados (H172+H176).

**Constancia H178 — PASO 3 EJECUTADO Y CERRADO; M39 CERRADA; RETIRO FORMAL DE D1.** is_merit derivado del gate como fuente única (parser v24.0, opción (i)/patrón B136 extendido; MERIT_OUTCOMES retirado, GATEKEEP_OUTCOMES muerto removido). Flip-set = exactamente la divergencia (227 = 151+76, PoC bimodal A1-A5 [CLEAN] sandbox+disco); golden con totalidad demostrada (227 filas casos / 1078 votos exactas); derivers 0 ripple (hashes idénticos); clave n300 con 8 filas nuevas → candado byte-idéntico retirado CON D1, blind 0,930 describe el eje viejo, re-validación = M43; tipo_voto 6 flips reales (≤ cota 15+2). Costos aceptados (~22, con unidad sucesora): 9 FN-B139a · 4 resid-B138 (tomos completados: 330_p1205/330_p4891/331_p2621/348_p747) · 3 originarias B135(c) (329_p3403/344_p3476/348_p473, autorreparables) · 331_p100 (B139b) · 4 truncados M21 · ADC/329_p5261. **Límite de D1, para el registro:** el instrumento midió divergencia, no verdad — las clases coincide-en-error (B142; B143 pre-fix; v1.14/impugnación) le fueron invisibles por construcción; su detección exigió criterio de codebook + lectura, no diff. Trayectoria: 234→219→208→216→227→0. Sucesor de medición: M43 (re-κ ciego del eje unificado).

**Constancia H177 — B143 CERRADO ANTES del paso 3 (decisión de orden (a), la lógica del orden lockeado aplicada al propio gate).** Los 16 del alt «nulidad de todo lo actuado» leídos y adjudicados (15 FP + 330_p399 acierto-por-excepción); guard v1.15 en el gate, verbo intacto. La razón del orden se verificó en el dato: el paso 3 sin este cierre habría consagrado 14 coincide-en-error como canon **y fabricado 2 errores nuevos** (347_p327/348_p1152, hoy is_merit=0 correcto, habrían flipeado a 1). Divergencia 216→**227**: +13 coincide-en-error expuestos lado parser (outcome hace_lugar/nulidad sobre nulidades procesales — se suman a los 9 de B140b y a los ~15 de H172/H176 como residuo que el paso 3 absorbe), −2 que convergen. Gate=si 2950→**2935**. Solapamiento con gold n300 = 0; clave byte-idéntica; parser 0 ripple. **El paso 3 arranca H178 sobre gate limpio de FP conocidos** — pendientes de diseño ya identificados: dónde vive is_merit derivado (¿parser importa el gate, patrón B136 extendido, o migra al deriver?), destino de la copia parser L470, denormalización a votos (cascade B137/tipo_voto), golden con diff ~227 adjudicado POR CLASE, ¿build_m20 consume is_merit? (verificar, no asumir), retiro documentado del instrumento D1 (la divergencia pasa a 0 por construcción; B142/B143 quedan como el límite que el instrumento nunca vio), y corrección del docstring del parser («40 columnas» → 39 real).

**Constancia H174 — B141 CERRADO sobre el mismo módulo; el paso 2 SIGUE pendiente y lockeado.** El cierre de B141 tocó `clasificador_disposicion` (v1.11: guard in-limine en `es_de_fondo`) y el parser (v23.2) SIN tocar los guards del gate — próximo sigue siendo (2) B138/B139/B140b. Divergencia re-medida post-B141: **219 sin cambio** (329_p3894 y 341_p1148 convergen en `si` por ambas capas a la vez; 334_p1047 coincide-en-error en `no`/0 en ambas → clase nueva **B142**, invisible al instrumento de divergencia — límite documentado). is_merit 3006→3008.

**Constancia H173 — eyeball 329_p3894 EJECUTADO → regresión detectada (B141).** El pendiente H172 se adjudicó contra el `.md` real: 329_p3894 es FONDO (ver B141) → el flip is_merit 1→0 del ripple B135 fue una regresión, no una corrección. Costo real de B135 en mérito genuino perdido = **2** (347_p2146 FP-F5 documentado + 329_p3894 vía B141). La divergencia 219 y el orden lockeado NO cambian; B141 se encola con los bugs del detector compartido (afecta AMBAS capas por construcción, cf. B136: mismo `es_de_fondo` en parser y deriver).

**Referencias cruzadas:** B135, B136, B137, B138, B139, B140, B129, B131, M19, M20, M26. H170, H171. Sin ID histórico.

### M42 — Orquestador del pipeline: script único que corra la cadena completa en orden — CERRADO H179

**Componente:** infra del pipeline.
**Origen / fuente del diagnóstico:** H174 (Guillermo, durante la re-corrida de B141: la invocación canónica del parser no vive en el repo — se reconstruyó desde argparse + chats — y la cadena de post-fix se corre a mano y en orden de memoria).
**Motivación:** la cadena canónica es parser → derivar_recursos → derivar_materia (si cambió considerando) → check_regresion (→ adjudicar → --make-golden) → generar_manifiesto + --verify, con precondición de orden (manifest sella el estado FINAL). Correrla a mano produjo en H174: invocación olvidada (una corrida en falso), manifest fuera de orden (benigno de casualidad: el golden vive fuera de los 64 artefactos sellados) y materia casi-stale (el considerando de 1047 cambió y materia capa 2 lo consume). Un orquestador con la invocación hardcodeada + orden + gates elimina la clase entera.
**Diseño (esbozo):** `correr_pipeline.py` con flags `--solo-derivers` / `--sin-parser` / `--consciente` (sin él, aborta si check_regresion FAIL); invocación canónica confirmada H174: `python scripts/pipeline/parser.py --localizados output/localizacion/fallos_localizados.csv --mapa output/mapa/mapa_paginas.csv --corpus corpus --output output/parser/csjn_casos.csv`. Considerar portar el fix infra de salida (stdout errors="replace", parser v23.2) a los demás scripts de la cadena si el orquestador loguea.
**Fix aplicado (H179):** `correr_pipeline.py` v1.0 en `scripts/pipeline/`. Alcance v1: parser → extraer_epilogos → derivar_partes → derivar_materia → derivar_recursos → check_regresion (gate) → manifest (verify → sello condicional, siempre último), con el DAG de MAPA.md como spec (el esbozo omitía epilogos/partes; MAPA manda). Invocaciones verbatim de las CLIs leídas en sesión (`--out` en recursos, `--input` en materia — la no-uniformidad se cablea, no se normaliza). Invariantes H178: (a) fail-fast total; (b) pre-flight de versiones (10 módulos) + pin `--esperar` + frescura post-etapa por mtime; (c) assert golden==producción (sha256, 5 CSV del parser) en toda corrida; (d) paths constantes desde REPO_ROOT, existencia verificada. Flags: `--plan` (dry-run), `--solo-derivers`, `--consciente` (tolera [FAIL], imprime el diff y FRENA con exit 3 sin tocar golden/manifest), `--regolden` (make-golden + assert + re-sello), `--esperar`, `--ignorar-corpus-drift`; `--sin-parser` del esbozo eliminado (redundante). NUEVO: gate de corpus-drift en pre-flight (corpus/*.md vs universo source_file, derivación de fuentes_corpus) — primer contacto con disco detectó los 4 .md de 335/336. Upstream fuera del ejecutable v1: **la v2 se diseña cuando haya tomos nuevos reales, leyendo las CLIs de las etapas 1–3** (unidad futura explícita, no omisión silenciosa). Provenance: NO entra a PIPELINE_SCRIPTS del manifest (no moldea datos; mismo estatus que check_regresion). Validación: `--plan` adjudicado contra MAPA.md; corrida real reprodujo el sello H178 en **0 cambios** (check [CLEAN] 5/5 · hashes golden==prod idénticos · manifest [CLEAN] 64 sin re-sello). Infra: PYTHONUTF8=1 al env de los hijos (clase charmap H174) + errors=replace propio.
**Estado del fix:** **CERRADO H179** (v2-upstream queda como unidad futura, condicionada a tomos nuevos).
**Referencias cruzadas:** M38 (enforcement de gates, mismo espíritu), M41 (schema), `check_regresion --make-golden`, `generar_manifiesto`, MAPA.md §«Cómo correr la cadena». H174, H179. Sin ID histórico.

### M43 — Paquete de re-validación pre-Dataverse: re-κ ciego n300 + κ de es_de_fondo — CERRADA POR REEMPLAZO H224

**Decisión del operador (H224):** no se hace otra ronda manual. La validación del dataset pasa a ser el censo contra la base de sumarios de SJ (M66; CODEBOOK §9.1): posiciones κ 0,988 (10.301), disposición 0,914 (3126), fondo / no fondo 0,916 (2984), `es_queja` 0,868, vía 0,606 (2549). El κ manual n300 queda como antecedente, recomputado sobre v43.3 en H224. Lo que la ronda ciega debía cubrir y el censo no cubre: `parte_ganadora` y `reenvia` (SJ no los codifica) y la confiabilidad de `es_de_fondo` sobre las originarias.

*Entrada histórica:*

**Componente:** validación (scripts/validacion/) — condición de publicación de la próxima versión del dataset.
**Origen / fuente del diagnóstico:** H175 (Guillermo, durante el gold de B140b): los κ publicados (gate 0,946 · vía 0,941 · disposición 0,912 · parte 0,784) describen el pipeline al momento en que se midieron; con B136+B138+B140b encima (y el paso 3 de M39 en el horizonte) quedan descriptivamente stale respecto de lo que se publicaría. Además arrastra el κ ciego de `es_de_fondo` pendiente desde H169 (v1.10).
**Motivación:** la regresión build_m20 verifica que el blind NO SE ROMPIÓ (clave estable), pero no re-describe la confiabilidad del pipeline actual sobre una muestra ciega nueva. Antes de subir la versión 2 a Dataverse: ronda ciega n300 nueva (o re-uso del frame con re-codificación donde los ejes cambiaron) para los cinco ejes + κ de es_de_fondo sobre las originarias. Insumos ya en disco: `scripts/validacion/kappa_confiabilidad.py`, golds/, textos_n300.csv.
**Estado del fix:** no diseñado — **CALZADA COMO PRÓXIMA UNIDAD (H178)**: el paso 3 quedó ejecutado y el eje unificado (is_merit == gate, 2935) es lo que la ronda ciega debe re-describir. El candado byte-idéntico de la clave n300 se retiró con D1 (el paso 3 cambió 8 filas: parser_es_revision_fondo/_ctx_is_merit ahora SON el gate) → el blind 0,930 describe el eje viejo; M43 es la re-validación comprometida en el retiro. Sesión propia; atar al hito de publicación.
**Recómputo H224 (no es la ronda ciega):** contra el gold existente y los recursos v43.3, `es_revision_fondo` 0,893 (antes publicado 0,940), disposición 0,923, vía 0,943, parte 0,804, reenvía 0,458; 8 de los 16 desacuerdos de fondo son originarias sobre la demanda codificadas "no" en el gold contra el criterio B136. La ronda ciega tiene que fijar ese criterio en la codificación. Contra SJ: disposición 0,914 y fondo / no fondo 0,916 (`kappa_disposicion_via_sj.py` v0.2).
**POSTERGADA por decisión H185:** se ejecuta como ÚLTIMA unidad, después de TODAS las refacciones pendientes, como gate de publicación de Dataverse v2 (racional: cada refacción que toque el eje o los insumos invalida la ronda ciega y arriesga contaminar la muestra; una sola ronda, con el pipeline congelado de verdad). NO proponer como unidad de sesión hasta orden explícita de Guillermo.
**Referencias cruzadas:** M19/M20 (gold y frame), B136 (κ es_de_fondo pendiente — el κ ciego validará la versión FINAL del detector, incluida v1.14/«impugnación» de H176), M39 paso 3 (conviene medir DESPUÉS del paso 3, con el eje bicapa unificado). H175. Sin ID histórico.


### B148 — Detector de firma sobre-extiende: cuerpo/dictamen/cabeza denso en nombres etiquetado como `firma` — CERRADO H193

**Componente:** parser (`linea_es_firma_de_juez`, ancla firma_linea de Pasada 1 de `zonificar_bloque` ~2872; + Pasada 3 residuo ~2939-2956 para la variante cabeza-propia).
**Origen / fuente del diagnóstico:** H188 (adjudicación de la bandera firma-antes-de-dispositivo de M45, sub-clases BUG-1 49 + parte de BUG-2).
**Causa raíz:** `linea_es_firma_de_juez` dispara sobre texto de cuerpo denso en nombres de ministros — párrafos «acéptanse las excusaciones de los doctores Petracchi, Fayt, Maqueda…» / «en razón de haber asumido…los doctores Rosatti y Rosenkrantz». Ya existe el guard `_en_sumario` (B076, 2836-2876) que suprime firma espuria DENTRO de sumario; falta el guard análogo para cuerpo/dictamen. Variante (BUG-1): cuando la carátula+sumario del propio caso no dispara ancla al arranque, la Pasada 3 lo marca `residuo_caso_anterior` incondicionalmente (2951-2956) y la línea de atribución de disidencia queda `firma`.
**Diagnóstico / evidencia:** 49 (BUG-1, cabeza-propia) + ~parte de 52 (BUG-2, cuerpo). Discriminador wc: un tramo `firma` con wc>200 antes del primer dispositivo es cuerpo mal etiquetado (una firma real tiene ~5-20 palabras). Testigos leídos: **333_p385** (dictamen entero de la Procuración ~1100 palabras en 4 segmentos `firma` de wc 70/402/426/235; el caso NO tiene zona `dictamen` — todo absorbido), **334_p1461** (carátula+sumario «ANDREU c/ INTEGRA» como `residuo`, atribución de disidencia como `firma`), **329_p3649**/**339_p1371** (excusaciones/asunción de jueces como `firma`, wc 43/81/209). Acople: la zona `firma` entra a `_ZONAS_FALLO` (visible a votos M09); `lineas_residuo` (2939) SÍ borra del `considerando_text` y del wc (3583/3607) — la variante cabeza-propia pierde considerando real. Severidad del ripple a `outcome` = TBD (medir por ciclo `--consciente`).
**Estado de verificación:** `confirmado_caso_testigo` (4 testigos leídos; cardinalidad 49+ estimada por wc, no toda leída).
**Validador propuesto:** PoC de flip-set sobre `zonas.csv` — medir tramos `firma` wc>200 pre-dispositivo corpus-wide; adjudicar por lectura una muestra por sub-clase (excusación / asunción-de-jueces / cabeza-propia). El fix (guard en `linea_es_firma_de_juez` o post-guard de zona) NO admite PoC read-only sobre outputs: cambia bordes de zona → ciclo `--consciente` corpus-wide con adjudicación del diff (camino H126/B117).
**Estado del fix:** **APLICADO H193 (ver «Fix aplicado» abajo).** Registro del diseño H192: Diagnóstico H192 (sesión de lectura + medición, pipeline INTOCADO en este frente): `linea_es_firma_de_juez` L1842-1876 leída ENTERA (el agujero motor es `es_corta ≤80`: el OCR wrapea el cuerpo a ~70-85 chars) + Pasadas 1-3 de `zonificar_bloque` (supresión SOLO en sumario L3019; el ancla tiñe hasta la próxima ancla L3078). **Dos causas raíz exactas verificadas en código:** (1) `RE_HEADER_VOTO_DISIDENCIA` L1832 exige `^\s*(disidencia|voto)\b` y las atribuciones editoriales traen guión/paréntesis adelante («-Disidencia del juez X-», «(Voto del Dr. X)») o cola parentética → el guard #2 del detector no dispara; (2) `linea_es_header_sumario` L1806 exige «.»/«:» que las voces caps del sumario no tienen → `_en_sumario` (B076) INERTE donde más se necesita. Pool medido (`poc_b148_cardinalidad` v0.1, post-B154): **217 casos / 398 tramos** firma-pre-primer-dispositivo (A>200wc 48 ≈ los 49 BUG-1; B 21; C 18; D 130 dominado por FP-A M45); LIMITACIÓN: la vista pre-primer-dispositivo subcuenta multi-voto (346_p1564/348_p841 fuera) → el PoC del fix necesita doble vista (+ tramos wc>200 en cualquier posición). Adjudicación por lectura 34 casos / 99 tramos (`dump_b148_tramos.md`): **15 SUMARIO-atribución** (clase dominante) + **9 CUERPO-denso** (excusaciones/recusaciones/cesaciones/designaciones/enumeraciones/citas; incluye los 5 FP-B154) + 5 no-B148 (frontera/FP-A + B149). **firma_raw mayormente DESACOPLADO del daño de zona** (5/6 verificado: fin_real ancla en la firma final real); excepción 346_p965 (firma_raw arranca en el dispositivo — el fix A también lo repara). **Fix A** (causa raíz, en el detector): (i) guard nuevo `RE_ATRIBUCION_SUMARIO` DENTRO de `linea_es_firma_de_juez` — NO ensanchar RE_HEADER_VOTO_DISIDENCIA, tiene segundo consumidor en frontera L2488 sin adjudicar; (ii) predicado residuo-forma-de-nombre para la clase cuerpo (residuo prosa-minúscula → no firma; residuo capitalizado → firma — PELIGRO: no re-romper firmas de conjueces desconocidos, clase B153/v27.1). **Opción B (pasada correctiva por umbral wc) DESCARTADA como parche — no encolada; el residuo post-A decide.** Radio (call-sites grep H192): L1990/2005 (A001) · L2029 (header_sumario_guardado usa el detector como EXCLUSIÓN — achicar el detector puede agrandar sumarios, adjudicar) · L2488 · L2595/2705/2776 (fin_real/extender/retroceder) · L3019 · L3329 · L3412. Contrato H193: textos.csv VA a cambiar → candado blind a re-verificar (build_m20 + git status).
**Fix aplicado (H193, parser v29.0):** tres guards de consumo LOCAL en `linea_es_firma_de_juez` (RE_HEADER_VOTO_DISIDENCIA y RE_CALIFICADOR intactas): (i) `RE_ATRIBUCION_SUMARIO` — prefijo «[-–—(] Disidencia(s)/Voto(s)» + cola «(Disidencia(s)|Voto(s)) [parcial/conjunta] de»; (ii) `_firma_nucleo` — strip de paréntesis balanceados SIN juez + corte de fragmentos parentéticos wrapeados (prefijo hasta «)» colgante / sufijo desde «(» colgante), con la regla juez-debe-sobrevivir-en-el-núcleo; (iii) `_firma_residuo_es_prosa` sobre el núcleo. La espec NO es la de H192 tal cual: la iteración del PoC en disco (v0.1→v0.3) destapó y cerró dos clases de FP que el diseño H192 habría producido (521 firmas con calificador partido por wrap + 71 continuaciones «cia)—…» + 5 calificadores fuera de catálogo «mi voto»/«fundamentos»/soft-hyphen — clase FRENO v27.0). Validación: flip-set sellado 3799/1303 adjudicado por clases; regresión propia 0 kills / viejo=True −3799 exacto; ciclo consciente 100% TP (contrato 0 flips decisión, votos 27818 identidad intacta, zonas 552/552 ⊆ flipset); blind [CLEAN]; sello [CLEAN] 64. Bonus: 2 fronteras reparadas de rebote (337_p505, 340_p1070 — la atribución del caso siguiente era ancla falsa de fin_real). CORRECCIÓN de la expectativa H192: firma_raw 346_p965 NO se reparó (mecanismo del colector, la semilla no menciona juez del set → B149-familia); sus zonas sí. Residuo del pool 217/398→101/125; lo no-adjudicado del residuo (5 A + 3 C) diseña la unidad siguiente. **Residuo ADJUDICADO H194 (unidad completa):** los 7 A/C leídos = 4 FP-detector reales (sub-clases nuevas → **B160**: recusados-wrapeados 348_p1751/339_p270 · carátula-con-juez 339_p323 Boggiano · excusación 329_p4446) + 2 FP-del-pool (329_p4140 = fallo de 2004 transcripto en nota al pie «(*) Dicha sentencia dice así», interleaved por páginas, zonas del caso mezclan DOS fallos — constancia data-quality familia B152; 331_p364 = frontera B147/M45) + 1 B149 (331_p2363, CERRADO H194); D-87 clasificado + muestra 15/15 leída (ver B149/B147/B160); **346_p1564 y 348_p841 YA reparados** (tramos firma wc 8/13 en v29.0 — la vista-1 del PoC ocultaba residuo CERO); vista 2 nueva: 46 casos firma wc>200 SOLO-post-dispositivo sin adjudicar (`poc_b148_pool_v2.csv`) + conciliación 148-vs-142 con la bandera del explorador PENDIENTE (leer su métrica). Observación 2ª vez sin adjudicar: cabeceras de recusación (carátula+rubros+sumarios) zonificadas como `residuo_caso_anterior` en 339_p270/348_p1751.
**Referencias cruzadas:** M45 (origen), B076 (guard precedente), B117 (familia zona-que-come-cuerpo), M44 (vista normalizada de Pasada 1), B149 (hermano, destape 330_p3801), B153/B154 (los 5 FP del ciclo H192 = testigos). H188, H192. Sin ID histórico.

### B149 — Detector de dispositivo se pierde «Que por lo expuesto… se hace lugar/resuelve» — CERRADO H194 (fix A, parser v30.0)

**Componente:** parser (`detectar_apertura_dispositivo`, ancla dispositivo de Pasada 1 de `zonificar_bloque` ~2866).
**Origen / fuente del diagnóstico:** H188 (adjudicación de la bandera firma-antes-de-dispositivo de M45, sub-clase de BUG-2).
**Causa raíz:** el dispositivo de la mayoría que abre «Que por lo expuesto, oído el señor Procurador General, se hace lugar…» no matchea `detectar_apertura_dispositivo` (que espera «Por ello,» u otros performativos) → queda `cuerpo`. El PRIMER dispositivo detectado pasa a ser el de una disidencia/voto posterior que sí abre con «Por ello,», así que la firma de la mayoría queda antes del primer dispositivo (por eso dispara la bandera).
**Diagnóstico / evidencia:** subconjunto de BUG-2 (52). Testigo leído: **329_p2596** (Del'Olio — mayoría «Que por lo expuesto, oído el señor Procurador General, se hace lugar a la queja…» etiquetada `cuerpo`; primer dispositivo detectado = disidencia Argibay «Por ello… se desestima»). NB: en `zonas.csv` esto afecta la etiqueta `zona=dispositivo`, PERO el `outcome`/`por_ello` los decide `resolver_dispositivo`/`_barrer` (3602) por su cuenta sobre `lineas_dictamen`, NO sobre la zona `dispositivo` → severidad probablemente acotada a `zonas.csv`/`wc_*`; el ripple a `outcome` es TBD (medir).
**Estado de verificación:** `confirmado_caso_testigo` (2 testigos leídos; cardinalidad no aislada del resto de BUG-2). **Evidencia nueva H192:** 330_p3801 — firma REAL de mayoría (con calificadores) etiquetada pre-dispositivo en el pool B148 porque el dispositivo de su voto no fue detectado; adjudicada como FP-del-pool-B148 / TP-de-B149 en `dump_b148_tramos.md`. **Evidencia nueva H193:** 346_p965 — firma_raw sigue envenenado POST-fix-B148 (arranca en el dispositivo «1°) Declarar que la Dra. Figueroa cesó…»): la línea semilla no menciona juez del set, o sea el veneno NO era del detector (expectativa H192 corregida) sino del camino del colector/dispositivo → leer el camino de `collect_firma_lines`/`detectar_apertura_dispositivo` para este caso al abrir B149. Además el pool post-B148 (101/125) retiene 330_p3801 y 329_p2596 como testigos vivos.
**Validador propuesto:** grep corpus-wide de «Que por lo expuesto» / «Que en atención» + performativos sin «Por ello» como arranque de párrafo pos-considerando; adjudicar cardinalidad. Fix = ensanche de `detectar_apertura_dispositivo` (o su regex fuente). Cuidado con no pisar el eje de `outcome`: verificar que el detector de zona y `_barrer` no diverjan tras el ensanche.
**Estado del fix:** **APLICADO H194 (ver «Fix aplicado» abajo).** Registro del plan original: acotado a `detectar_apertura_dispositivo`, sin tocar la máquina de estados de Pasada 2; MAJOR (mueve borde de zona). El diseño final resultó DOBLE (el ensanche de anclas era solo la mitad del bug — la otra mitad era arquitectural).
**Fix aplicado (H194, parser v29.0→30.0, MAJOR):** causa raíz LEÍDA (GATE del PROMPT cumplido: `detectar_apertura_dispositivo` L122-148, `collect_firma_lines` L974-1030, `resolver_dispositivo` L3524-3584 con la cascada T1→2→3→3b→4, call-sites del zonificador L3109/3364/3388, secuencia de `procesar_archivo` L3729→3849→4027): **el resolutor de outcome ya conocía T2 mid-línea y T4 «Así/el Tribunal resuelve», pero el zonificador (Pasada 1) anclaba dispositivo SOLO con Tier 1** — por eso outcome resuelto con zona ausente. Espec = `poc_b149_anclas` v0.1 VERBATIM (scripts/diagnostico/H194/; importa el parser real, réplica de la secuencia L3729→3849 con candado E0 por caso = re-zonificación == zonas publicadas, **5703/5703, 0 mismatch**). DOS piezas: **(A1) herencia del ancla** — en `procesar_archivo`, post-resolver/pre-`extraer_segmentos`: si `por_ello_idx≠None ∧ zona[idx]=='cuerpo'`, relabel cuerpo→dispositivo desde el idx hasta la primera zona de cierre (firma/voto_separado/epilogo). Flip-set SELLADO 25/25 TP (cierre en firma 25/25, rangos 1-11 líneas; incluye el testigo histórico **329_p2596** Del'Olio); guard de alcance excluye los 7 zona=dictamen (dictamen-sin-cierre, rangos 111-1213 líneas → **B159**); consumidores previos de `_zonas_linea` inmunes POR CONSTRUCCIÓN (lineas_dictamen/residuo no tocan cuerpo; `_ZONAS_FALLO` contiene cuerpo Y dispositivo). **(A2) `RE_DISPOSITIVO_VARIANTES_PERF`** — 2 variantes T1 condicionales-a-performativo (guard `RE_PERF` fuente única H130, sobre cola de línea + wrap; `detectar_apertura_dispositivo` +1 arg opcional `cola_wrap`, peek SOLO en el zonificador — en el resolutor el performativo debe estar en la misma línea, los wrapeados recuperan ZONA y no outcome, residual documentado): `en_virtud_perf` = **B067 RESUCITADA** (BITACORA:4450 la había pospuesto sobre 5 hits de UN tomo, 60% FP; corpus-wide 268 matches / 204 en dictamen / perf-gated 16 = **16/16 TP** adjudicados, 8 son dispositivos de VOTO que A1 no alcanza, testigo original **348_p443 recuperado** — sin_dispositivo→rechaza) + `que_de_conf_perf` (análogo `que_por_ello`; 29 matches / perf-gated 1 = 344_p776, sin_dispositivo→competencia). **«Por lo tanto» DESCARTADA con constancia** (patrón RE_ART_117_CN: 640 superficie / H039 «70% argumental» confirmado a escala / rinde 2-3 / borde 341_p250 «se declara inconstitucional…» con firma a 50 líneas, indecidible sin extracción; residuales documentados 343_p720, 346_p1068). Guarda-dictamen H052 verificada en sandbox como red extra (variante perf DENTRO de dictamen no ancla). Validación: ciclo consciente adjudicado **100% dentro del contrato** — casos/textos/votos 3/3 TP (341_p739 otro + is_merit 0→1 vía gate «se modifica la sentencia apelada»; sin_dispositivo 27→24; is_merit 2967→2968), **0 re-picks** materializados, zonas 41/41 = 25 A1 + 16 A2 con diff ALINEADO por caso_id (`diff_zonas_b149.py` v0.1: +38 filas exactas / 36×+1 + 5×+2 = +46 tramos dispositivo / 0 fuera de contrato / 0 formas raras / 342_p1393 redundante-inocuo ausente como predicho); candado blind **[CLEAN]** (build_m20 + git limpio, ninguno de los 3 en la clave n300); regolden + manifest **[CLEAN] 64**. Regresión propia post-fix: `poc_b149_anclas --esperar-version 30.0` → e0_mismatch=25 EXACTOS (== flip-set A1: la réplica corta en L3849, pre-relabel — esperado, no FRENO) + A1 flip-set=7 (solo dictamen/B159) + matches 937→936 (el −1 = un match no-perf de «Por lo tanto» dentro de un caso A1 excluido por E0, contabilizado). Baselines conservados: `poc_b149_a1_flipset_v29_baseline.csv` (32) / `_postfix.csv` (7) · `poc_b149_a2_anclas_v29_baseline.csv` (937) / `_postfix.csv` (936); NB: `diff_zonas_b149.py` default apunta al nombre viejo → re-corridas con `--a1 …_v29_baseline.csv`. RESIDUALES → B159 (7 dictamen) · **B160** (colector: los breaks de `collect_firma_lines` no incluyen «Abogado:»/«Tribunal interviniente:» — leído H194, repara la expectativa 346_p965) · ~13 MEDIO-multivoto (dispositivo per-voto con fórmula no cubierta, p.ej. voto Rosatti 344_p1102 — lista en `poc_b148_d87_clasif.csv`) · «Por lo tanto» con constancia arriba.
**Residual multivoto (H232):** los ~13 casos MEDIO-multivoto (dispositivo per-voto con fórmula no cubierta) los siguen B166 y B162. B166 los llama pariente de su residual y B162 los cita como solape del residual per-voto.
**Referencias cruzadas:** M45 (origen), B148 (hermano, misma bandera), B124/B130 (regla P de `_barrer`, eje outcome separado). H188. Sin ID histórico.

### B151 — Ancla del índice de nombres degradada por OCR: entradas pegadas → fallos fantasma + polución de `nombres_indice` — CERRADO H189

**Componente:** catálogo (`construir_catalogo.py`, `RE_ANCLA` / `parsear_indice_nombres`).
**Origen / fuente del diagnóstico:** H189 (adjudicación B147 fase 2 → cruce en disco: «Albornoz» solo aparecía como línea de índice pegada al campo `nombres_indice` de otras filas).
**Causa raíz (leída en código):** `RE_ANCLA` exige `':' + 'p.'` juntos; el OCR degrada de a un token — variante A `': 1484.'` (sin «p.»), variante B `'p. 748.'` (sin «:»). `parsear_indice_nombres` joinea el bloque y corta por anclas: la entrada sin ancla queda pegada como prefijo de la carátula siguiente y su página muere. Si TODAS las entradas de una página se degradan → sin fila de catálogo → sin localización → el caso anterior se estira (fin_extendido) → fallo fantasma. Si sobrevive otra entrada → solo polución de nombre (la B150 provisoria de la sesión = esta faceta; misma raíz, misma población, cerrada por el mismo fix).
**Diagnóstico / evidencia:** PoC en disco (`scripts/diagnostico/H189/poc_b151_ancla_degradada.py` v0.1, read-only, 2 pasadas: estricta real + rescate sobre carátulas): **10 rescates / 14.406 entradas (0,07%)** = 2 páginas GHOST (**329:1484 Albornoz** ×4 entradas, **329:2965 Alnavi** ×2 — ambos fallos completos verificados por lectura; Alnavi era huérfano total: cabecera de 329.3 antes de la primera localización, invisible al lado-cuerpo) + 2 POLUCION (329:1385 Rizzo, 330:748). El detector lado-índice es la cuenta autoritativa de drops (diseño H109 L546, implementado acá); complementario del lado-cuerpo (bandera 1 / B147).
**Fix aplicado (H189):** `construir_catalogo` v1.01→**v1.02**: `RE_ANCLA_DEG` en 2ª pasada SOLO sobre carátulas de la estricta (RE_ANCLA intacta); guards: 1-4 dígitos, punto final obligatorio, página en rango del bloque, carátula ≥8 chars con letras, invariante «una estricta nunca se pierde». Sandbox A/B: 0 páginas perdidas, controles byte-idénticos. **Ciclo consciente sellado:** catálogo 6145→6147 · N 5890→**5892** (+329_p1484 desestima/5, +329_p2965 nulidad_concesion/5) · Tedesco 329_p1480 descontaminado (wc_votos 805→137, tipo_voto indeterminado→B) · **reparación colateral de fronteras por token**: Bergés 329_p2218 panel 1→6 (la Pista 1 buscaba el token espurio «Catering»), Chabán-casación 329_p2221 quimera resuelta (outcome procedente→**desestima**: el `procedente` viejo era el dispositivo de Figueiredo mal atribuido, adjudicado contra el lote). check_regresion [FAIL] consciente adjudicado → re-golden → manifest [CLEAN].
**Referencias cruzadas:** B147 (origen), B012/B045 (familia), B115 (precedente exacto: entrada de índice perdida → rango estirado), B152 (Figueiredo, destapado en la adjudicación del flip 2221). H189.

### M46 — Suplemento editorial del catálogo: fe de erratas curada para fallos que el índice oficial omite — IMPLEMENTADO H189

**Componente:** catálogo (`construir_catalogo.py` v1.03/**v1.04** + `_meta/catalogo_suplemento_editorial.csv`).
**Motivación:** Lombardi 333:1966 y Mercante 349:43 son fallos completos que el índice oficial del tomo NO lista (omisión de la Secretaría de Jurisprudencia, verificada contra el índice fuente — el índice existe y no los tiene). Sin entrada no hay rescate posible por regex; un fallback heurístico que escanee el cuerpo comería citas a fallos (descartado por diseño).
**Mecanismo:** CSV curado como DATO (tomo, pagina, caratula, fuente_verificacion), cada fila adjudicada por lectura con procedencia; `cargar_suplemento_editorial` lo mergea al agrupado (tomo, página) del flujo normal → pagina_fin por inferencia global, cruce/parser sin cambios, idempotente. v1.04: path robusto anclado al script (el default CWD-relative de v1.03 fallaba SILENCIOSO desde la raíz del repo — dos ciclos no-op hasta detectarlo por la ausencia de la línea de aviso; ahora avisa SIEMPRE, cargado-con-conteo o «no encontrado»).
**Ciclo sellado (H189):** catálogo 6147→6149 · N 5892→**5894** · +333_p1966 Lombardi (confirma extradición, según_su_voto 7: mayoría 4 + voto Highton/Maqueda/Argibay, dictamen González Warcalde) · +349_p43 Mercante (desestima 280, disidencia Rosatti-Lozano) · **Parques 333_p1959 y Décima 349_p40 descontaminados de rebote** (el residuo 22% de Décima = F002 queda REPARADO; Parques recupera su propio Vistos «Misiones»). Handoff de rangos verificado sin solape ni agujero.
**Candidatos futuros:** el gap 348:18047-18076 («Hotesur real», constancia H181) — si la lectura lo confirma, va al suplemento como fila nueva.
**Referencias cruzadas:** B147 (ausentes editoriales), F002 (BITACORA — cerrado de rebote), B153 (Lozano destapado en Mercante). H189.

### B153 — Conjueces no reconocidos en la firma: paneles subcontados — CERRADO H191

**Componente:** parser (lista de ministros de `linea_es_firma_de_juez` / extracción de votos).
**Origen / fuente del diagnóstico:** H189 (349_p43 Mercante: panel real con conjuez **Lozano** → fila `mixed, 2`; ídem **Rodríguez Basavilbaso** ya visible en la firma de Tedesco 329_p1480).
**Causa raíz:** la detección de firma/votos reconoce el elenco de ministros; los conjueces (desinsaculados, frecuentes en recusaciones/excusaciones y en la Corte 2025-2026 reducida) no están en la lista → sus líneas de firma no anclan → panel subcontado y `posicion` incompleta.
**Estado de verificación:** `confirmado_caso_testigo` (3 testigos: Lozano, Rodríguez Basavilbaso, y **329_p4506 «LORENZETTI — EMILIO L. FERNÁNDEZ.» destapado en H190** por el flip-set del PoC B147-1A). Cardinalidad no medida — detector candidato: `n_jueces` < mínimo del período + «conjuez» en el texto de firma.
**Fix aplicado (H191, parser v27.1→28.0 MAJOR):** opción dato-curado (patrón M46): `JUECES_CONOCIDOS` externalizado a `_meta/jueces/jueces_csjn.csv` (74 entradas = 56 migradas verbatim [2 con ensanche: Otero `(?:luis\\s+)?`, Leal de Ibarra `(?:mar[íi]al?\\s+)?`] + 18 nuevas [titulares históricos Moliné O'Connor/Bossert — fallos 1998-2003 publicados tardíamente — + 16 conjueces]), loader `_cargar_jueces_conocidos` fail-fast. Columna `jueces_desconocidos` re-conectada en el mismo ciclo (estaba muerta por construcción). Validación: PoC `poc_b153_conjueces` v0.1 con triple candado (E0 0 diffs/5703 · E1 · E2), sandbox + disco; flip-set 35 casos / +48 jueces / 0 pérdidas / 0 FP fuera del pool; ciclo consciente con contrato verificado retroactivo (outcome/is_merit/is_originaria 0 flips; voting_pattern 2 TP; is_full_bench 2 adjudicados: 329_p4178 corrige FP, 330_p224 FP aceptado → B156); ripple de frontera adjudicado TP (collect_firma_lines extiende sobre firmas ahora reconocidas: 1303 nj 1→5, 1305 2→6, votos +61). Corrección de constancia: 349_p43 (Lozano) NO era testigo válido — panel en disco Rosatti|Lorenzetti; los otros 2 testigos estaban parcialmente resueltos pre-H191 (H189/v27.1). Residuales → B154 (Müller/Leal-«M.»/Aranguren), B155 (bleed), B158 (truncamiento). Escala: conjueces de tomos futuros = fila nueva en el CSV + mini-ciclo; el detector permanente es la columna re-conectada. Opciones descartadas en el diseño original: patrón posicional (no evaluado; innecesario con dato curado). **Reparación parcial de rebote (H190):** el guard continuación-de-wrap de parser v27.1 protege el FRAGMENTO wrapeado de estas firmas del retroceso de frontera (329_p4506 ya no pierde la línea), pero el reconocimiento del conjuez para votos/panel sigue abierto. Encolado; relevante para el eje de votos de la tesis (H5).
**Referencias cruzadas:** M46 (destape), B025/B019 (familia firma), B147-1A/H190 (329_p4506). H189.


### B154 — Conjueces/variantes residuales destapados por el ciclo H191 (Müller, Leal-«M.», candidatos del top de desconocidos) — CERRADO H192

**Componente:** dato (`_meta/jueces/jueces_csjn.csv`) + mini-ciclo parser.
**Fix aplicado (H192, ciclo de DATO — parser v28.0 sin cambio de código):** tabla 74→87 entradas: +13 conjueces (Müller [`m[üu]ller`, la Ü rompía el token del colector], Aranguren B.E. [alternancia por orden INVERTIDO en 348_p563], Irurzun, Lozano [el conjuez de H189/Mercante, visible recién post-ripple v28.0], Boldú [`bold[úu]`], Sánchez A.G., Barreiro, Sotelo de Andreau, Bejas, Candisano Mera [invertido 348_p716/755], Llorens [invertido 348_p569], Moltini [invertida ×3], González R.L.) + 2 ensanches (Leal `(?:mar[íi]al?\s+|m\.\s+)?`; Tazza `alejandr?o` por OCR «Alejando» 348_p1357). Adjudicación por lectura de TODOS los contextos (3 iteraciones hasta converger; la bola de nieve destapó el cluster Tabacalera Sarandí t.348 y los paneles conjueces t.349); descartes con constancia: Juan José Aranguren (ministro PEN, bleed, persona distinta) y Barreiro Deymonnaz (letrado, bleed). 331_p1397 adjudicado por `.md` extraído: Irurzun SÍ firmó (panel real 7), pero el ancla de firma es errónea (POR ELLO capturado) → testigo VIVO de B148. Validación: flip-set 24 casos / +45 jueces / 0 pérdidas / 0 full_bench / 0 fuera del pool; E0 del PoC B153 = 24 diffs pre-regolden y 0 post; contrato con diff alineado por caso_id: 1 flip TP (344_p1557 voting_pattern → mixed). Ripple zonas +10 = 2 TP + 5 FP clase-B148 aceptados con constancia (daño canónico cero). Golden re-congelado, manifest [CLEAN] 64, blind intacto por construcción (textos byte-idéntico). Residual cosmético (d) Tyden-wrap sigue (es del colector de desconocidos, no del reconocimiento). «Guillermo Antelo» nombrado conjuez suplente en 348_p841 SIN firma vista → constancia, NO fila.
**Origen / fuente del diagnóstico:** H191 (ciclo consciente de B153: la firma recuperada por el ripple de frontera expone nombres que el PoC —corrido sobre el firma_raw viejo— no podía ver).
**Causa raíz:** (a) **Müller, Carlos Antonio** (variantes MULLER/MÜLLER) firma en 329_p1303/1305/3221/3235 y no está en la tabla → esos paneles siguen subcontados (1303: cuenta 5, panel real 7). (b) **Leal de Ibarra «JAVIER M. LEAL DE IBARRA»**: la inicial «M.» no entra en el ensanche `mar[íi]al?` (en 3221/3235 «MARÍA» completo sí matchea) → miss en 1303/1305. (c) Candidatos del top de `jueces_desconocidos` (columna re-conectada): **Beatriz Estela Aranguren (4)** — adjudicar conjuez vs bleed; **Martín Irurzun (3)** — huele a cita/bleed, adjudicar. (d) Cosmético: «MIRTA D. TYDEN DE» (4) = fragmento de wrap de conjuez YA conocida; miss del filtro `nombres_jueces` del colector (chequea substring del nombre completo), no del reconocimiento.
**Estado de verificación:** `confirmado_caso_testigo` (a y b leídos en el diff del consciente H191; c sin adjudicar).
**Validador propuesto:** re-correr `poc_b153_conjueces.py` post-fila-nueva; el flip-set esperado son exactamente los casos testigo.
**Estado del fix:** diseñado (filas nuevas en el CSV + mini-ciclo consciente/regolden). Barato por construcción post-B153.
**Referencias cruzadas:** B153 (CERRADO H191), B155. H191.


**Constancia H201 (evidencia nueva, ciclo de dato candidato «B154-bis»):** el ciclo D2 destapó un CLUSTER NUEVO de conjueces fuera de tabla — 342_p1847 = CSJ 7/2007 (43-A) «Álvarez, Gladys Stella y otros c/ EN – CSJN – Consejo de la Magistratura – art. 110» (5/11/2019), saga art. 110/intangibilidad resuelta por TRIBUNAL DE CONJUECES ÍNTEGRO (titulares excusados): Julio César Rivera, Diego Botana, Verónica Nidia Torres, María Rosa Caballero (por su voto), Alberto Manuel García Lema (en disidencia) — panel real 5 / voting mixed. ADJUDICADO CONTRA EL PDF OFICIAL (leído H201; corrección de la adjudicación intra-sesión que lo había mandado a B155: García Lema es CONJUEZ, no letrado). El parser v34.0 publica n_jueces=1/unanime (García Lema vía colector de desconocidos — la columna `jueces_desconocidos` re-conectada en H191 detectando como se diseñó); golden previo decía 0/sin_firma: ambos incorrectos → regresión de metadata aceptada con constancia y sucesor (patrón H178/B165). RINDE POTENCIAL: el propio fallo registra 54 causas gemelas de la saga (592 accionantes) ante el mismo tribunal de conjueces → puede haber más paneles idénticos en t.342+ esperando la tabla. Sucesor: ciclo de dato patrón B153/B154 — sumar los 5 a `_meta/jueces/jueces_csjn.csv` + leer el `.md` de 1847 para adjudicar por qué la firma de mayoría (Rivera/Botana/Torres/Caballero) no entró al conteo + grep de la saga en el corpus.

**B154-bis CERRADO H202 (ciclo de dato, tabla 87→91, parser v34.0 sin cambio de código).** CORRECCIÓN DE CONSTANCIA al párrafo anterior: García Lema fue contado vía su FILA propia (migrada verbatim <=27.1) sobre la firma de cierre de su disidencia, NO «vía colector de desconocidos» (la columna publicaba VACÍA en 1847); y el ciclo real fue **4 filas nuevas** (Rivera J.C., Botana, Torres V.N., Caballero — todas con alternación invertida sellada contra 344_p2752) **+ 4 ensanches invertidos** (García Lema, Méndez, Montesi, Leal de Ibarra — sellados contra 344_p3070). Hipótesis firma-estampada MUERTA con dato (mundo (a): firma de mayoría tipografiada, leída en el .md). Grep saga: de las 54 gemelas, 2 más llegaron a Fallos con firma de conjueces legible (2752 invertida sin acentos, 3070 invertida con 3 conjueces extra) + 345_p12 interlocutoria de titulares (nj=4 correcto, control) + 329_p1092 ya contado (control). Flip-set del ciclo: {1847 nj 1→5 mixed · 2752 nj 0→4 unanime · 3070 nj 1→5} + 3 FP zona-label letrado-Rivera(h) aceptados con constancia (334_p38/339_p194/344_p782, daño canónico cero → pool B148/B155). Votos +12, zonas +9 (contabilidad completa), 0 flips decisión, blind byte-idéntica, manifest [CLEAN] 64. Regresión viva: `poc_b154bis_conjueces.py --esperar-version 34.0 --out propio` → E1 0/0/0, E0 0 diffs, flip-set VACÍO (baseline `poc_b154bis_flipset_baseline.csv`, H202/). Lo no-publicado de la saga queda fuera por construcción; conjueces futuros de la saga = fila nueva + mini-ciclo (patrón vigente).

### B159 — Zona `dictamen` sin cierre engulle el fallo entero — CERRADO H196 (clase B; clase A escindida → B161)

**Componente:** parser (`RE_DICT_HDR` — la causa resultó estar en el DETECTOR, no en el cierre de la zona).
**Origen / fuente del diagnóstico:** H194 (flip-set A1 de `poc_b149_anclas` v0.1: 7 casos con `por_ello_idx` en zona `dictamen` y cierre en `(borde)`, rangos de relabel-hipotético 111-1213 líneas → excluidos del fix B149-A1 por guard de alcance).
**Corrección de constancia (H196):** la hipótesis H194 («la apertura del fallo posterior al dictamen no dispara ancla de cierre») era el modelo del SÍNTOMA, no la causa. Lectura de los 7 `.md`: en **6/7 no hay dictamen terminal que cerrar** — hay un FP NARRATIVO de `RE_DICT_HDR`: el wrap del OCR deja «dictamen de la/del Procura…» a inicio de línea en una remisión/cita del cuerpo y `re.I` lo matcheaba → `dictamen_inicio` espurio → guarda H052 suprime todo lo posterior. El 7mo (332_p2418) es dictamen GENUINO como nota al pie «(*) Dicho dictamen dice así» intercalado a pie de página — mecanismo distinto → **B161**.
**Fix aplicado (H196, parser v30.0→31.0, MAJOR):** `RE_DICT_HDR` pasa a forma-título LAXA (la línea es SOLO el título: prefijo verbatim + slot de 1 token para «General» que tolera OCR «Geberal»/«Genera» + cola opcional «de la Nación» + remate de puntuación/(*)); `re.I` SE CONSERVA (títulos genuinos en versalitas-OCR de 336.1 ×8 — capitalización à la H139 descartada con dato; prev_abierta descartada: 565 títulos genuinos con prev abierta). Calibración corpus-wide (`poc_b159_superficie` v0.1, scripts/diagnostico/H196/): 3804 matches → quedan 3789 / caen 15 / **0 pérdidas**. Flip-set sellado (`poc_b159_flipset` v0.2, réplica fiel CON relabel A1, E0 5703/5703): **7 casos / 0 flips outcome / 0 por_ello_idx**; los otros 8 FP del dump = no-op adjudicado (línea dentro de dictamen genuino, exenta en Pasada 2). Ciclo: perímetro completo 7/7 ids exactos en casos.csv y zonas.csv · radio fin_real VACÍO (medido) · is_merit_decision 0 flips vs golden v30.0 · blind byte-idéntica · zonas +41 · votos recuperan CONTENIDO sin +filas · manifest [CLEAN] 64. Regresión propia: flipset post-regolden → VACÍO/E0 0; superficie = baseline histórico (regex vieja hardcodeada por diseño).
**Referencias cruzadas:** B149 (origen del flip-set), H052 (guarda dictamen), B161 (clase A escindida), B162/B163 (destapes del ciclo), B117-F2/H184-b y H139 (familia FP-narrativo-por-re.I). H194, H196. Sin ID histórico.

### M49 — Legibilidad de las capas de materia: rename semántico de `materia_capa` — APLICADO H210

**Origen:** H191 (cierre; propuesta de Guillermo). Los valores actuales (`capa1`, `capa1_refinado`, `capa2`, `pendiente_capa2`) nombran el orden de implementación, no la semántica — le exigen al lector del CODEBOOK conocer la historia de desarrollo del proyecto.
**Esquema candidato (Guillermo):** `capa1`→**`lectura_tribunal`** · `capa1_refinado`→**`lectura_tribunal_refinada`** · `capa2`→**`lectura_texto`** · `pendiente_capa2`→**`sin_clasificar`** (el motivo ya vive en `materia_fuente`). Decisión pendiente para `originaria`: queda como está (no es una lectura sino categoría terminal por ausencia de tribunal, art. 117) o pasa a `lectura_originario` por consistencia de prefijo — adjudicar al aplicar. `sui_generis`/`residual`/`no_aplica` quedan. Mismo criterio aplicable a la nomenclatura interna «TIER 1/3» del deriver (router de partes / co-ocurrencia) en comentarios y docstrings.
**Alcance:** dict de mapeo + bump de `derivar_materia` — pero `materia_capa` es columna PUBLICADA (Dataverse) y el explorador v8 filtra por sus valores → arrastra re-derivar + re-sello + tabla de equivalencias vieja→nueva en CODEBOOK + update del explorador.
**Estado:** RATIFICADO por el operador (H209, conversación post-sesión 2026-07-15) — esquema SELLADO: `capa1`→`lectura_tribunal` · `capa1_refinado`→`lectura_tribunal_refinada` · `capa2`→`lectura_texto` · `pendiente_capa2`→`sin_clasificar`. Decisiones cerradas: `originaria` QUEDA (categoría terminal art. 117, no es una lectura); `lectura_dictamen` RESERVADO para M58 — descartado `lectura_tribunal_dictamen` para el refinamiento porque describiría un mecanismo que la capa no tiene (el override es por parte fiscal AFIP/DGI/DGA/ARBA/AGIP/DGR, H114; el dictamen NO clasifica hoy, ni se exporta). En H209 estuvo por duplicarse como «M60» — NO crear: esta entrada es la única. **Implementación = unidad H210:** `derivar_materia` v3.3→v4.0 (MAJOR: valores publicados) · candado = CSV idéntico salvo `materia_capa` mapeada 1:1 (cross-tab viejo→nuevo exacto contra el dict, cero valores fuera; script de verificación propio) · ciclo consciente/regolden · explorador v8 (filtros por valores) · grep de literales `capa1|capa1_refinado|capa2|pendiente_capa2` en `csjn_analisis_v*.py` · tabla de equivalencias vieja→nueva como texto para el refresh CODEBOOK/Dataverse diferido.
**APLICADO (H210):** `derivar_materia` v3.3→**v4.0** (MAJOR) — 28 sitios de código a constantes (`CAPA_TRIBUNAL`/`CAPA_TRIBUNAL_REFINADA`/`CAPA_TEXTO`/`SIN_CLASIFICAR`); **`MAPEO_M49` como contrato importable** (fuente única del rename — lo consume el verificador, patrón M59/`_norm`); «TIER 1/3» → «router de partes» / «motor de co-ocurrencia» en comentarios/docstrings; nombres de FUNCIÓN (`clasificar_capa1/2`, `refinar_capa1`) y prosa arquitectónica «capa 1/2» quedan (fuera del alcance sellado). **Candado PASÓ** (`verificar_m49.py` v0.1, H210/; el instrumento se smokeó en ambos sentidos: PASS limpio + FAIL con 3 sabotajes detectados): 5894 filas, cross-tab exacta {capa1→lectura_tribunal 2301 · capa2→lectura_texto 1472 · pendiente_capa2→sin_clasificar 1161 · capa1_refinado→lectura_tribunal_refinada 159 + identidades originaria 596 / no_aplica 191 / sui_generis 8 / residual 6}, cero pares fuera, materias/fuentes/orden idénticos. Convergencias independientes: sin_clasificar 1161 = 1104 sin_ancla + 57 conflicto_capa2 (H208/M58) · cobertura 77,0% (3932/5107) reproducida. sha `csjn_casos_materia.csv` 89eb50fe…→**607793de53ed…**; resto de la cadena byte-idéntico; manifest re-sellado **[CLEAN] 65**. Constancias de alcance: explorador v8 **0 literales** (multiselect dinámico L571 — smoke en pantalla: 8 valores nuevos / 0 viejos, 159 en refinada) · `csjn_analisis_v4` **0 literales** (además → M60, reescritura) · `materia_fuente` INTACTA incl. prefijo histórico `conflicto_capa2:` (residuo de nomenclatura DELIBERADO — renombrarlo sería otra unidad con candado propio; decidir si molesta) · tabla de equivalencias vieja→nueva entregada como texto (espera el refresh CODEBOOK/Dataverse, M43/M35). Nota de método: en el ciclo el `--regolden` se corrió ANTES del candado (orden invertido); el candado corrido después PASÓ → sello convalidado post-hoc, pero el orden canónico es candado→sello.
**Referencias cruzadas:** M48 (sin_ancla 1102), M35/Dataverse, M16/explorador, M58 (reserva `lectura_dictamen`), M60. H191, H209, H210.

### B162 — Variantes T1 FP-narrativas ({en_consecuencia, atento_a}) sobre-extienden `dispositivo` — CERRADO H197

**Fix aplicado (H197, parser v32.0 MAJOR):** ambas variantes movidas a `RE_DISPOSITIVO_VARIANTES_ZONIF_PERF`, perf-gated SOLO en el zonificador (`zonif=True`, único call-site, peek de wrap H194); resolutor incondicional. Corrección de constancia: L923 adjudicado = **atento_a** (no en_consecuencia); la clase se ensanchó con dato y con la constancia madre H041. Gate de resolutor descartado con dato (341_p774 revoca correcto, perf wrapeado). Validación: superficie 4607/16 variantes · flip-set E0 5703/5703, 423 casos, 0 flips outcome · perímetro completo `diff_perimetro_b162` (candado de decisión 0 flips; votos solo wc_mayoria denormalizada) · zonas −99 filas · 17 casos con wc descontaminado de bleed (clase M50) · regresión post-fix VACÍA. Vecino-por-solape 330_p2122 adjudicado TP. Residual documentado: dispositivos genuinos NO-pick sin perf ni wrap (per-voto) pierden zona — enumerable en el baseline `poc_b162_flipset.csv`; solapa con la constancia multivoto ~13 de H194.

*(Entrada original al diagnóstico H196:)*

**Componente:** parser (`RE_DISPOSITIVO_VARIANTES` L112: `^En consecuencia\s*,?` INCONDICIONAL, re.I — matchea el wrap en minúscula; radio doble: ancla del zonificador + candidato del resolutor).
**Origen / fuente del diagnóstico:** H196 (destape del ciclo B159: los votos recuperados de 344_p1952/344_p2123 quedaron con zonas `dispositivo` de cientos de líneas; mecánica PREEXISTENTE, visible recién al destapar el dictamen espurio).
**Causa raíz (adjudicada en 3/4 anclas):** «En consecuencia» conector argumental dentro del voto dispara T1 → la zona `dispositivo` persiste hasta la próxima ancla, que en un voto largo es la firma. Testigos leídos: 344_p1952 L1586 «En consecuencia, los actos de las legislaturas provinciales…» → ~360 líneas hasta la firma de Lorenzetti · 344_p2123 L1237 «en consecuencia, ajeno a la vía extraordinaria…» (wrap a mitad de oración) · 344_p2123 L1596. **Pendiente:** 344_p1952 L923 (segmento dispositivo 923-972 del voto de Highton) — ancla sin identificar, leer `bloque[923]` completo.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (4 zonas en 2 casos; cardinalidad corpus-wide SIN medir — la variante es incondicional, la superficie puede ser grande).
**Validador propuesto / camino:** espejo EXACTO del tratamiento B067→perf-gated de H194-A2, con playbook validado dos veces (H194, H196): (1) GATE — PoC de superficie corpus-wide de la variante (matches totales / en zona dispositivo hoy / cuántos anclan outcome vía el resolutor: **un perf-gate acá PUEDE mover outcome**, dimensionar ANTES de decidir alcance zonificador-solo vs. resolutor+zonificador); (2) flip-set con réplica fiel (adaptar `poc_b159_flipset`, candado E0); (3) fix + ciclo. Riesgo declarado: si hay muchos T1 legítimos sin performativo en la cola, el gate pierde recall — lo decide la medición.
**Estado del fix:** APLICADO H197 (v32.0).
**Referencias cruzadas:** B067/H130/H194-A2 (patrón perf-gate, constancias madre), H041 (constancia madre del trío), B159 (destape), constancia multivoto ~13 de H194 (solape del residual per-voto), M50 (17 casos wc autocorregidos), B164 (destape del ciclo), B147/M45 (constancia 329_p4815 pick en b0). H196, H197. Sin ID histórico.

### B172 — `find_case_name` (fallback de `case_name_cuerpo`) sin guards de forma: devuelve citas y fragmentos del dictamen — CERRADO H218

**Componente:** parser (extractor de carátula del cuerpo).
**Origen / fuente del diagnóstico:** H214. Detectado al intentar usar `case_name_cuerpo` como clave de búsqueda para el crosswalk caso→expediente del sistema de gestión (frente circulación). Desprendimiento de **B008**, cuya referencia cruzada «sigue con bug — ver B011» apunta a la entrada EQUIVOCADA (B011 es el bug catalográfico de `344_p344`, sin relación) — por eso este bug nunca tuvo ticket propio ni magnitud medida.
**Causa raíz (leída en código, parser v38.0):** L4105 `case_name_cuerpo = case_name_cuerpo_v1 or case_name_cuerpo_legacy`. La primaria `extraer_caratula_v1` (L313) busca `^Vistos los autos: "X"` HACIA ADELANTE desde `apertura_rel`; cuando el fallo abre con otra fórmula —típicamente `Autos y Vistos:` de las resoluciones de competencia— devuelve `""` y cae a `find_case_name` (L1012), que escanea HACIA ATRÁS desde la apertura —o sea, hacia adentro del dictamen— y devuelve la PRIMERA línea que contenga `c/` (max_back=15) o `c/`|`s/` (max_back_fallback=60), **sin ningún guard de forma**: no exige que la línea parezca carátula, no descarta firmas, no descarta citas.
**Diagnóstico / evidencia (medido en disco sobre `csjn_casos.csv`, 5894 filas; la rama es identificable porque `cuerpo == legacy` ⇔ V1 devolvió vacío):** V1 acierta 3795 (64,4%) con 9 señales de daño (**0,24%**) · **fallback `find_case_name` 1171 (19,9%) con 423 (36,1%)** · vacío 928 (15,7%) → B106. Señales (PISO, no estimación — no atrapan el fragmento con forma válida): arranca en minúscula 366 · arranca con `s/` 60 · arranca con número 40 · contiene identificador clásico `L. NNN. ROMANO` 27 · menciona «sentencia del N» 20. Testigo `339_p1373`: carátula real `Riv S.A. y Otro s/ Infracción ley 24.144` (correcta en `case_name_indice`), pero `case_name_cuerpo` = `1075, L. XLV, "Da Silva, Jorge s/ presunta infracción al régimen penal",` — una `Comp.` CITADA en la sección III del dictamen, devuelta verbatim con la coma final. Otros: `330_p2799` (trae «Vistos los autos: "López, José Florencio c/ ANSeS…"», que es OTRO caso) · `340_p1660` (trae la cita `CSJ 00602/2016/CS1, "Pino, Evangelina Magalí c/ ACA Salud"`) · `329_p4418` · `339_p1388`.
**Corrección de constancia (BITACORA L1622-1624):** analizando `330_p829` se concluyó que «como Fix 1 prima V1 sobre find_case_name, el daño no llega al CSV». Vale SÓLO cuando V1 dispara; en los 1171 casos donde no dispara, el daño llega al CSV. La observación de un caso quedó generalizada a la población equivocada.
**Propagación medida:** `case_name_cuerpo` alimenta DOS derivaciones — `classify_queja(por_ello_text, case_name_cuerpo)` (L4179) y `es_originaria(case_name_cuerpo, …)` (L4243, con ripple a `is_merit` por la rama originaria del gate). NINGUNA variable de votación lo consume (`voting_pattern`, `n_jueces`, `n_disidencias`, `n_votos_svoto`, `jueces`, `posiciones`, `outcome` vienen de otros extractores). **Hallazgo de COBERTURA, más grave que el ruido:** el ancla `RE_CARAT_QUEJA` aparece en el **54,0%** de las filas de V1 y en el **0,0%** de las otras tres ramas — no es «menos», es NUNCA: `find_case_name` devuelve una línea suelta y la fórmula ritual completa no sobrevive. En el 35,6% del corpus donde V1 no dispara, la capa carátula de `es_queja` (los +225 flips de H108) NO PUEDE contribuir y `es_queja` depende sólo del `por_ello`. Punto ciego con forma, no ruido aleatorio: cualquier cruce de `es_queja` contra otra variable va a mostrar una correlación del detector.
**Nota de alcance — la rama NO es muestra aleatoria del corpus:** V1 dispara sobre la fórmula de las sentencias de fondo; las resoluciones cortas de competencia abren `Autos y Vistos:`. Medido: `is_merit_decision` 74,7% en V1 vs 6,7% en fallback y 6,6% en vacío. El daño está concentrado en una población que además es de otra naturaleza → **el subcorpus de MÉRITO, que sostiene el análisis de configuraciones de voto, es el limpio.** Reportar así en el CODEBOOK, partido por rama, NO como tasa global.
**Estado de verificación:** `confirmado_cuantificado` (rama identificada, magnitud medida, mecanismo leído en código, propagación medida).
**Validador propuesto:** re-correr la partición por rama (`cuerpo == legacy` ⇒ fallback) más las cinco señales; post-fix el daño dentro del fallback debe caer y la partición V1/fallback/vacío NO debe moverse (si se mueve, el fix está induciendo vaciados nuevos).
**Estado del fix:** DISEÑADO, no implementado. El discriminador ya existe en el proyecto: `_es_caratula_v2` (L2458) y `linea_es_firma_de_juez` se construyeron en H200 (sub-frente D1) para EXACTAMENTE esta clase de falso-match-hacia-atrás en `refinar_inicio_por_titulo`, y `find_case_name` nunca los recibió. El fix es aplicar el mismo guard en la otra función con **fallback al comportamiento actual** (patrón D2/H201: guard-con-fallback, NO rechazo duro — en D1 el rechazo duro mató 46 pistas). Precedente de costo: en H200 el guard de firma mató la carátula legítima del juez-PARTE (`329_p1303`, Boggiano) → clase conocida, ver B165/D4.
**Contrato esperado del ciclo:** flips de `case_name_cuerpo` ⊆ rama fallback · `case_name_indice` sin cambio · `es_queja`/`is_originaria` pueden moverse ⊆ flip-set y se adjudican · `is_merit` puede moverse por la rama originaria del gate · candado BLIND obligatorio (clave n300) · `derivar_partes` re-deriva (consume `case_name_cuerpo` en el PASO 4).
**Referencias cruzadas:** **B008** (el fix que dejó el fallback con el bug viejo, con el puntero roto) · **B106** (hermano: `case_name_cuerpo` vacío con «Vistos los autos» presente — magnitud medida acá: 928 filas, 15,7%) · B011 (referencia ERRÓNEA de B008, sin relación) · H200/D1 y H201/D2 (guards y patrón guard-con-fallback) · B165/D4 (juez-parte, costo conocido) · M29/`derivar_partes` (consumidor aguas abajo) · H108 (capa carátula de `es_queja`). H214.

**ENMIENDA H215 — el fix se redirige de (A) guard-con-fallback a (B) eliminar el fallback.** Medido sobre el mismo `csjn_casos.csv` (5894 filas) verificado en disco.

*(a) La carátula nunca estuvo perdida.* `case_name_indice` = **0 vacías en 5894**. El identificador está completo en todo el corpus y viene del catálogo. Lo que `case_name_cuerpo` intenta recuperar no es la carátula sino los AUTOS COMPLETOS («Recurso de hecho deducido por X en la causa Y»), que es lo que `RE_CARAT_QUEJA` necesita y lo que el índice —en forma invertida de catálogo— no tiene. Consecuencia: las variantes de fix «repoblar desde el índice» y «repoblar desde el encabezado de página» quedan sin objeto para el problema de identificador.

*(b) El fallback no compra cobertura.* `is_originaria`=1 por rama: **V1 165/3795 (4,3%) · fallback 263/1171 (22,5%) · vacío 168/928 (18,1%)**. Con `case_name_cuerpo` VACÍO la detección de originaria rinde prácticamente lo mismo que con el fallback. Y dentro del propio fallback, las filas dañadas dan **24,5%** contra **20,9%** las sanas: indistinguible. La tasa alta es propiedad de la POBLACIÓN (las resoluciones de competencia y las originarias abren «Autos y Vistos:», que es justo lo que manda al fallback), no del campo. **Corrección de constancia:** en H214 se conjeturó que la rama podía estar sosteniendo `es_originaria` — medido, no lo hace.

*(c) ★ Y sí inyecta dependencias falsas.* **34 filas del fallback tienen la palabra «Originario» dentro del string contaminado** —porque el fragmento capturado es la cita de un precedente originario— y en las 34 `is_originaria=1`: **34/34 = 100%**, contra 20,1% de base en la misma rama. En V1 y en vacío hay **0** filas con esa palabra en el campo. Un 100% contra un 20% no es efecto de población: es dependencia mecánica del flag respecto de una subcadena de OTRO caso. Perfil: `outcome` competencia 23 / otro 8 / sin_dispositivo 1 / desestima 1 / hace_lugar 1; `is_merit_decision=1` en **0**; 16/34 conservan marcador de cita visible. Testigos: `329_p3065` («in re M. 466. XXIV. Originario. "Muñoz, Ana Rosa c/ Buenos Aires»), `330_p4678` (Barreto), `331_p994` (Galiano). **CAVEAT: no son 34 FP declarados** — `330_p2610` (Mendoza c/ Estado Nacional, Riachuelo) es originaria genuina, y en las 23 con `outcome=competencia` declarar la propia competencia originaria es el resultado esperable. La PROCEDENCIA está rota en las 34; la corrección material exige adjudicarlas una por una.

*(d) Tampoco ayuda a `es_queja`.* Por rama: V1 2168 (57,1%) · fallback 94 (8,0%) · vacío 39 (4,2%). Dentro del fallback, dañadas **4,8%** contra sanas **10,4%** — el string contaminado degrada la señal en vez de aportarla, consistente con el 0,0% de `RE_CARAT_QUEJA` ya medido en H214.

*(e) Fix redirigido.* **(B) eliminar el escaneo hacia atrás.** `case_name_cuerpo = case_name_cuerpo_v1` y punto: el campo pasa a significar «autos completos, cuando el fallo los trae con la fórmula ritual», que es honesto y auto-descriptivo. Vacías 15,7% → ~35,6%. El identificador lo sigue dando `case_name_indice`, completo. **Prerrequisito NO NEGOCIABLE:** columna de procedencia propia **`case_name_cuerpo_fuente`** ∈ {`v1`,`fallback`,`vacio`}, porque hoy la partición solo es reconstruible por el accidente `cuerpo == legacy` y L4101 marca `case_name_cuerpo_legacy` como «eliminable en una corrida posterior» — si esa columna se borra antes, las filas dañadas se vuelven invisibles otra vez. **Flip-set de adjudicación del ciclo = las 34.** El ciclo deja de ser MAJOR sobre `find_case_name` (guards, fallbacks, costo del juez-PARTE de B165/D4) y pasa a ser un borrado + una columna.

*(f) Número no comparable, declarado.* El screen de daño usado en H215 (minúscula inicial · `s/`|`c/` inicial · dígito inicial · identificador clásico · romano inicial · «sentencia del N») midió **497/1171 = 42,4%** en el fallback. **NO es el mismo screen que las 423 (36,1%) de H214** — distinta definición de señales. Los dos números conviven; no fusionarlos ni presentarlos como serie. `is_merit_decision` re-medido: V1 74,7% · fallback 6,4% · vacío 6,6% (H214 reportó 6,7%/6,6%; diferencia sin consecuencia).

*(g) Pendiente para cerrar el diseño.* El único consumidor que podría vivir del fallback es **`derivar_partes`** (PASO 4). Falta medir su rinde sobre las 1171 filas de la rama (proporción con actor y demandado / solo una / ninguna). Si predomina «ninguna», (B) queda cerrada sin discusión. H215.

**FIX APLICADO H218 — (B) ELIMINACIÓN del fallback. parser v41.0→v42.0 (MAJOR, schema 39→40).**

*Fix.* Sale el `or` de L4169: `case_name_cuerpo = extraer_caratula_v1` y punto. `find_case_name` QUEDA en el código alimentando `case_name_cuerpo_legacy`, que NO se borra en este ciclo (su borrado es decisión propia — hoy es lo único que deja leer QUÉ agarró el fallback en cada fila). Entra `case_name_cuerpo_fuente` ∈ {`v1`, `fallback`, `vacio`}, adyacente a sus hermanas en el schema.

*(g) respondido — el pendiente que H215 dejó abierto.* Rinde de `derivar_partes` sobre la rama: «ninguna» 75,9% · «solo una» 20,6% · «ambas» 3,5%. Los buckets de capa carátula dan **107 en v1, 1 en fallback, 0 en vacío**, y la causa es ESTRUCTURAL: `RE_MARK_CARATULA` es `.match()` anclado en `^(?:Recursos?|Queja)` case-sensitive — un string de la rama no puede satisfacerlo. La única vía expuesta es `_match_letrado_caratula` (L531), que no exige el marcador ritual y solo pide ` c/ `: superficie 513 filas, disparó **1 vez**, TP (347_p357 Gil Domínguez, carátula genuina en versales). Ese es el costo entero del fix sobre partes.

*Partición CONTAMINADA — corrección de constancia.* La rama se venía identificando por el accidente `cuerpo == legacy` (1171 filas). Corriendo `extraer_caratula_v1` REAL sobre el bloque reconstruido (`superficie_c_v1.py` v0.2, candado E0 V1==""), la partición real es **fallback_real 1160 + v1_coincidente 11**: en esas 11, V1 SÍ disparó y `find_case_name` devolvió la carátula del MISMO caso desde el dictamen. Sin la columna de procedencia la rama no es auditable — ese es el argumento duro que la justifica, más allá del que dio H215.

*Daño re-medido por dos métodos independientes.* Screen de forma **42,6%** (499/1160, con dos señales nuevas: abre con comilla de cita 46 · ley ausente del índice 17) y overlap de tokens contra el índice **44,6% de OTRO caso** (517/1160; 45,8% del propio, 9,7% dudoso). Dos instrumentos sin señales en común aterrizan en el mismo lugar.

*★ CORRECCIÓN DE CONSTANCIA a la enmienda (c) de H215 — era FALSA.* El «34/34 = 100% contra 20,1% de base» se leyó como dependencia mecánica del flag respecto de una subcadena de otro caso. Es **correlación**: las 34 son originarias genuinas y el texto lo dice por su cuenta — las señales 1/2/4 de `es_originaria` disparan solas en **33/34** (la 34ª por la señal 5), verificado cargando las regex verbatim del parser sobre `textos.csv`. La causa mecánica es el ORDEN: en L1633-1639 las señales 1 (`RE_COMPETENCIA_ORIGINARIA`) y 2 (art. 117 CN) se evalúan ANTES que la 3, y en esta población el considerando dice «competencia originaria» o cita el 117. **La carátula nunca llega a decidir.** El «flip-set de adjudicación = las 34» que anunciaba H215 queda sin objeto.

*CORRECCIÓN a la propagación de H214 — eran CINCO consumidores, no tres.* El grep sobre `scripts/{pipeline,validacion,tests}` suma `derivar_materia` (L91 columnas requeridas, L524 `caratula = case_name_cuerpo + " " + case_name_indice`) y `extraer_normas` (L17/L90/L136, ámbito `caratula`, idéntica concatenación). Ninguna variable de votación lo consume — eso sigue en pie.

*Decisión: NO se toca ningún consumidor.* Se evaluó cambiar `extraer_normas` para leer solo el índice y se **descartó con dato**: costaría **106 pares legítimos** de la rama v1 (filas donde el cuerpo trae una ley que el índice no) para ganar 17 contaminados. Se arregla el campo, no el consumidor (fuente única).

*Flip-set del ciclo = VACÍO, medido.* `poc_b172_flipset.py` v0.1 (H218/), brazos A/B con `es_originaria` / `classify_queja` / `es_revision_fondo` reales sobre el bloque; candados E0 orig/queja/merit **1171/1171**. `is_originaria` 0 flips · `es_queja`/`queja_resultado` 0 flips · 0 ripple a **`tribunal_origen_status`** (L4309-4316 — columna que esta entrada NO declaraba), `is_merit_decision` ni `tipo_voto_sep`. La partición vieja habría aportado 0 flips espurios.

*Ciclo.* `--consciente` → `check_regresion` `[FAIL]` SOLO por header (**y ahí corta: nunca compara celdas** — su FAIL no demuestra nada, constancia de instrumento) → adjudicación celda a celda con `verificar_h218.py` (H218/, PRE extraído de `git show HEAD`), **[CLEAN] en los 6 candados**: schema 39→40 con única columna nueva · `fuente` v1 3806 / fallback 1160 / vacio 928 · `case_name_cuerpo` vaciada en 1160 exactas y 0 a otro valor · set == `fallback_real` exacto · **0 diffs en las otras 38 columnas** · las 11 `v1_coincidente` intactas → `--regolden` → invariante golden==producción [OK] en los 5 → manifest **[CLEAN] 65**.

*Sha post-ciclo.* casos `46abe17fe666` (era `d22dd411f633`) · textos `f2dcf8fa46f3` · votos `5df40a20cfd5` · zonas `0a5b1b650d47` · editorial `30a6da652e3a` — los cuatro últimos **idénticos al sello H217**: byte-idéntico demostrado, no declarado. Clave n300 byte-idéntica (`build_m20` corrido, ausente de `git status`) → blind vigente, sin acople con M43. Gate M55 sin movimiento (el fix no toca panel).

*Derivers.* `epilogo.csv` y `recursos.csv` byte-idénticos · `partes.csv` 1 fila · `normas.csv` 13.926→13.908 (−18 pares, todos `ambito=caratula`, INERTE para la cascada por el doble filtro L506-511 de `derivar_materia`) · `materia.csv` 87 filas (`poc_b172_materia.py` v0.1, candado E0 5894/5894, baseline `poc_b172_materia_baseline.csv`) = **61 reparaciones · 4 costos · 19 no-ops · 2 dudosos**; 45 de las 53 que pierden materia tenían string de OTRO caso. Deltas de producción EXACTOS contra las transiciones del PoC: cobertura 78,5%→77,5%, `sin_clasificar` 1084→1133 (+49 = 53−4), `lectura_texto` 1472→1420, `lectura_dictamen` 77→80, `conflicto_capa2` 57→53.

*COSTOS ACEPTADOS 4, nombrados.* `329_p1243` Blomqvist · `330_p1183` Pavicich · `331_p357` Lawny — los tres pierden `objeto(1)` porque el `s/ objeto` vive SOLO en el cuerpo: el índice está en forma invertida de catálogo y no lo trae. `331_p125` Correa — el cuerpo dice «ESTADO NACIONAL» y el índice abrevia «E.N.», el trigger estatal no dispara. **`343_p1386` Alessandria NO es costo sino REPARACIÓN:** el fragmento «PROVINCIA de BUENOS AIRES» sin el «Banco» delante burlaba `_RE_BANCO_PROV` (H114), guard que existe justamente para no rutear a CA — el fix restaura el comportamiento diseñado. **`343_p1237` Hug es bug del índice, no costo del fix** (`Federals/` sin espacio rompe el `\b` de `_RE_SOBRE`) → ticket propio.

*Regresión propia post-fix.* `poc_b172_flipset --esperar-version 42.0` → E0 1171/1171 + flip-set VACÍO (ambos brazos convergen: con el `or` eliminado, el brazo B ES el código nuevo). `superficie_c_v1 --esperar-version 42.0` → `fallback_real` 1160 sin mover clases.

*RESIDUAL con superficie medida — frente (C), ensanche de V1.* `superficie_c_v1.py` v0.2 clasifica las 1160 por CAUSA de que V1 no disparara: **`F2_otra_formula_SIN_caratula` 1089 (93,9%) con `ritual: 0`** — la apertura «Autos y Vistos: / Por los fundamentos y conclusiones del dictamen…» **no nombra los autos en ningún momento**: techo estructural, no hay nada que ensanchar. Recuperable ≈41: `B_formula_sin_dos_puntos` 15 · `F1_otra_formula_CON_caratula` 10 · **`Z_caption_anidado` 9** · `S_formula_singular_u_ocr` 6 · `E_caratula_sin_comillas` 1. La clase Z es un bug del reconstructor de V1, no de su regex de entrada: con caption anidado `Vistos los autos: "'X'; Y"` abre en la comilla doble y encuentra la simple en posición 0 → `acumulado[:0] == ""`; la fórmula matchea perfecto y devuelve nada.

**Referencias cruzadas nuevas:** H218 · `superficie_c_v1.py` / `poc_b172_flipset.py` / `poc_b172_materia.py` / `verificar_h218.py` (todos en `scripts/diagnostico/H218/`) · B114 (`_RE_BANCO_PROV`) · H163 (orden de partes sin ancla `c/`).

### B177 — `parse_firma` descarta el "parcial" del calificador: la disidencia parcial se publica como "en disidencia" — CERRADO H225

**Componente:** parser.
**Fix aplicado (H225, parser v43.0, MAJOR, commit H225-U1):** en `parse_firma` (L1398-1400 en v42.3), si `cm.group(2)` no es vacío, `calificador = "en disidencia parcial"`; `has_disid` (L1444) pasa de `== "en disidencia"` a `startswith("en disidencia")` con guard de `None`, así la parcial sigue contando como disidencia en `voting_pattern`. Solo la vía de la firma; la vía de los headers (`RE_DISID_HDR` colapsado en `detectar_votos_disidencias`) queda para B180 (b). Validación: superficie en disco con `parse_firma` REAL (`superficie_u1_b177.py` v0.1, H225/, grabador sobre `RE_CALIFICADOR_FIRMA`, 27.940 llamadas en 5894 firmas), 237 posiciones en 152 fallos, grupo 1 "en disidencia" en las 237, publicadas hoy como "en disidencia"; `voting_pattern` de los 152: disidencia 118, mixed 34. Cruce con sjconsulta: 11 de las 12 posiciones en 10 de los 11 fallos; 340_p1433 queda fuera porque su firma dice "(en disidencia)" a secas y el "parcial" está solo en el header (B180 (b)). Cruce con `superficie_b177.csv` (H221, 132 con marcas_firma ≥ 1): 130 en ambas; 22 solo del parser (329_p537, 329_p2688, 329_p2929, 329_p3966, 329_p5068, 329_p5123, 330_p3787, 330_p4015, 331_p1441, 332_p2108, 333_p1613, 333_p2237, 334_p240, 334_p959, 334_p1070, 337_p548, 344_p2791, 345_p102, 347_p128, 347_p178, 347_p474, 347_p1403), marca partida en dos líneas "(en disidencia" / "parcial)" que el conteo línea a línea de H221 no veía (leído 329_p537 L20334, 347_p128 L6773-6774); 2 solo de H221 (329_p4804, 329_p5157), marca fuera de la firma, fuera de U1 por construcción. Flip-set sellado (harness A/B de H223, brazo A = v42.3, E0 limpio, `parche_u1.py`, `flipset_out_B1_*.csv`): `casos.posiciones` 152 celdas (237 jueces "en disidencia" → "en disidencia parcial", conjunto de jueces intacto), `votos.posicion` 237 filas, `voting_pattern` 0, `n_disidencias` 0, 0 fuera del set; textos, zonas y editorial byte-idénticos; parser commiteado = brazo B byte a byte en los 5 CSV; regolden en disco del operador con los mismos sha (casos f3b470ffc570, votos 62d5292ff197). Consumidores confirmados en v42.3 sin movimiento fuera de lo previsto. CODEBOOK actualizado (vocabulario de `posiciones` L117, tabla `posicion` L408-413).

*Entrada histórica:*

**Componente:** parser (`parse_firma`, asignación de calificador, L~1355-1368 en v42.1).
**Origen / fuente del diagnóstico:** H221 (cruce de posiciones contra sjconsulta, M66).
**Causa raíz:** `RE_CALIFICADOR_FIRMA` captura "parcial" en el grupo 2, pero `parse_firma` solo lee el grupo 1 y asigna "en disidencia" (leído en el código en H221). La categoría disidencia parcial no existe en `posiciones` ni en `csjn_casos_votos.csv`. `n_disidencias` cuenta los headers "Disidencia (parcial)" como disidencias (docstring L~1537).
**Diagnóstico / evidencia:** sjconsulta codifica DISIDENCIA PARCIAL PROPIA o CONJUNTA en 12 posiciones de 11 fallos que el corpus publica como "en disidencia" — 2019: 342_p193, 342_p2136, 342_p2198, 342_p2344; 2017: 340_p1038, 340_p1193, 340_p1236 (dos jueces), 340_p1433, 340_p1570, 340_p1644, 340_p1795. Testigo leído 342_p193: firma "Carlos Fernando Rosenkrantz (en disidencia parcial)", header "Disidencia parcial del Señor Presidente…" y sumario impreso "(Disidencia parcial del juez Rosenkrantz)". "disidencia parcial" aparece en 1 sola línea de csjn_casos.csv. La detección del voto es correcta, se pierde solo la granularidad. Superficie textual (H221, conteo de apariciones en corpus/*.md, no de casos): 253 marcas de firma "(en disidencia parcial)" y 189 encabezados "Disidencia parcial de", concentrados en los tomos viejos (329: 61, 330: 48, 332: 29); 335, 336, 338 y 349 dan 0 y 339 da 1 (¿real o variante de escritura? medir). Donde hay SJ, el texto coincide: tomo 340 = 7 marcas frente a 7 fallos en SJ 2017; tomo 342 = 4 frente a 4 en SJ 2019. La señal está en el texto para todos los años; SJ sirve de control solo desde 2016. Por CASO (`scripts/validacion/superficie_b177.py` v0.1, reemplaza el conteo ad hoc por aparición; salida `output/validacion/superficie_b177.csv`): 170 de 5703 fallos tienen alguna marca dentro de su rango (132 en la firma, 167 con header, 129 con ambas); `posiciones` publica 0 como parcial; 3 fallos con la marca no publican ninguna disidencia (leer). Por tomo coincide con SJ donde hay SJ (340: 7, 341: 6, 342: 4).
**Estado de verificación:** `confirmado_cuantificado` (2017 y 2019 contra SJ; superficie textual corpus-wide medida por conteo, sin adjudicar por caso).
**Validador propuesto:** superficie corpus-wide de matches de `RE_CALIFICADOR_FIRMA` con grupo 2 no vacío (fuente única, parser importado), cruzada con la lista de sjconsulta de los años bajados. Antes de diseñar, decisión de schema (categoría nueva en `posiciones`/`votos.csv` = cambio semántico, MAJOR + CODEBOOK) y lectura de consumidores (voting_pattern, clasificar_tipo_voto, fragmenta_ratio).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M66 (fuente del hallazgo), B168 clase E y la entrada del break "DISIDENCIA PARCIAL DEL" (detección del header, otra capa), B178 (mismo bloque de código). H221. Sin ID histórico.

**CONSTANCIA H222 (auditoría FABLE-01, consumidores leídos en código):**
- **Leer el grupo 2 no alcanza.** `has_disid` (L1406) compara por igualdad con "en disidencia". Con un valor nuevo "en disidencia parcial", un fallo cuya única disidencia es parcial publicaría `voting_pattern unanime`. El fix necesita también cambiar esa comparación (`startswith` o `"disidencia" in`).
- **Por la vía de los headers tampoco se preserva.** `RE_DISID_HDR` (L257) captura `(Parcial\s+)?`, pero `detectar_votos_disidencias` (L1564-1569) lo colapsa en `tipo="disidencia"`.
- **Consumidores.** `posiciones` (L4469) y `votos.csv.posicion` (L4566) publican el literal nuevo (cambio de schema, CODEBOOK L117 y tabla L408-413). `voting_pattern` invariante con el fix de L1406. `n_disidencias` invariante (cuenta headers, L1569). `clasificar_tipo_voto` (L1927) y `fragmenta_ratio` invariantes, no reciben `posicion`. `panel_cprima.tiene_cal` (L1463) invariante (truthiness). `secretarias_votacion.clasificar`/`juez_cat` (L31-49) y `m67_mayoria_absoluta` (importa `clasificar`) invariantes, usan `"disidencia" in`. `cruce_sjconsulta.cat_corpus` (L192-197) ya mapea "disidencia parcial" → `disid_parcial` y `pos_sj` (L182) produce `disid_parcial` del lado SJ, así que el cruce pasa de desacuerdo a acuerdo en esas posiciones. `check_m55_quorum`, `unir_sjconsulta` y el guard B087 (L4503) solo leen `voting_pattern`. Derivers y `extraer_normas` no consumen `posicion`. Sin revisar, los filtros del explorador (`scripts/explorador/`).
- **Flip-set previsto.** Los 132 fallos de `superficie_b177.csv` con `marcas_firma ≥ 1` en `posiciones`, 0 en `voting_pattern`. Los fallos con header y sin marca en la firma solo se mueven si se implementa el consumo de headers (B180 (b)).
- **Decisión pendiente del operador.** Valor "en disidencia parcial", ciclo MAJOR junto con B178.

**DECISION DEL OPERADOR (H223, 2026-11-21):** opción 1 de 3. Valor nuevo "en disidencia parcial" en `posiciones` y en `csjn_casos_votos.csv.posicion` (ciclo MAJOR + CODEBOOK), con el cambio de `has_disid` (L1406) para que la disidencia parcial siga contando como disidencia en `voting_pattern`. Descartadas la columna aparte de marca parcial (opción 2) y el cierre documentado sin cambio (opción 3). B178 entra en el mismo ciclo ("por su voto" → "según su voto"). Solo la vía de la firma; la vía de los headers (`RE_DISID_HDR` colapsado en `detectar_votos_disidencias`) queda para B180 (b). Prompt de implementación `PROMPT_H225_B177_B178_vocabulario_posicion.md` (H224 sigue reservado a la agenda de H221).

### B178 — Calificador "por su voto" publicado sin normalizar: dos etiquetas para la misma posición en `posiciones` — CERRADO H225

**Componente:** parser.
**Fix aplicado (H225, parser v43.1, MINOR dentro del ciclo MAJOR 43.0, commit H225-U2):** una línea en `parse_firma` (L1406 en v42.3), `calificador = "según su voto"` en la rama "por"; vocabulario de la Corte, una sola etiqueta por posición. `has_voto` conserva "por su voto" en la tupla por robustez, hoy sin consumo. Validación: superficie en disco (`superficie_u2_b178.py` v0.1, H225/, misma técnica que B177) 8 posiciones en 5 fallos, 329_p1066 (Fayt, Maqueda), 331_p77 (Petracchi), 339_p1323 (Rosatti), 339_p1763 (Highton de Nolasco, Rosenkrantz), 339_p1804 (Lorenzetti, Highton de Nolasco), los 8 matches "(por su voto)" literal; coincide con `votos.posicion`, `casos.posiciones` y CODEBOOK (N 8). Superficie < 10 (criterio H223); el operador pidió el ciclo completo igual. Flip-set sellado (`parche_u2.py`, `flipset_out_B2_*.csv`, brazo A = v43.0): `casos.posiciones` 5 celdas / 8 jueces, `votos.posicion` 8 filas, `voting_pattern` 0, 0 fuera del set; textos, zonas y editorial byte-idénticos; parser commiteado = brazo B byte a byte. `cruce_sjconsulta.cat_corpus` deja de devolver "otro:por su voto".

*Entrada histórica:*

**Componente:** parser (`parse_firma`, L~1368 en v42.1).
**Origen / fuente del diagnóstico:** H221 (cruce sjconsulta 2016: 339_p1763 y 339_p1804).
**Causa raíz:** `parse_firma` normaliza "según su voto" y "ampliación de fundamentos" a "según su voto", pero deja "por su voto" como etiqueta propia. `voting_pattern` no se afecta (`has_voto` acepta las dos, L~1404); sí `posiciones` y todo consumidor que compare por literal.
**Diagnóstico / evidencia:** 5 líneas de csjn_casos.csv contienen "por su voto" (conteo H221 en disco del operador; no necesariamente 5 casos). En los 2 testigos sjconsulta codifica VOTO CONJUNTO no encabezante, equivalente a "según su voto".
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** listar las filas y los consumidores de `posiciones` que comparan por literal. El fix es una línea, pero mueve sha de casos y votos (ciclo completo, flip-set acotado).
**Estado del fix:** no diseñado (candidato trivial).
**Referencias cruzadas:** B177 (mismo bloque), M65 (catálogos de calificadores). H221. Sin ID histórico.

**CONSTANCIA H222 (auditoría FABLE-01, contado sobre canónicos):** 8 posiciones en 5 fallos, 329_p1066 (Fayt, Maqueda), 331_p77 (Petracchi), 339_p1323 (Rosatti), 339_p1763 (Highton de Nolasco, Rosenkrantz) y 339_p1804 (Lorenzetti, Highton de Nolasco). Coincide con CODEBOOK L413 (N 8). Consumidor que hoy lo cuenta como desacuerdo, `cruce_sjconsulta.cat_corpus` (L192-197) devuelve "otro:por su voto". Fix en L1368 (`calificador = "según su voto"`), 0 flips de `voting_pattern` (`has_voto` L1404 ya acepta las dos). Va en el mismo ciclo MAJOR que B177 porque ambos cambian el vocabulario de `posicion`.

### B180 — Calificador fuera de la línea de firma — CERRADO H226

**Componente:** parser.
**Fix aplicado (H226, parser v43.3, commit H226-U3; (a) absorbida por B181 en H223):** `_subir_posiciones_desde_headers` en `procesar_archivo`, después de `extraer_textos_votos` y ANTES del guard B087. Sube SOLO jueces sin calificador a la posición del marcador de header (voto → "según su voto", disidencia → "en disidencia", disidencia parcial → "en disidencia parcial"; el marcador conserva "parcial" vía `RE_DISID_HDR` grupo 1, también en el header wrapeado; `n_disidencias` no cambia). Cuatro guardas, medidas POR SEPARADO corpus-wide sobre 2864 marcadores con el parser real (`superficie_u3_b180b.py`, H226/): (1) header posterior a `por_ello_idx`, 2852; (2) juez presente en la firma, 2853; (3) `texto_voto` no vacío, 2864 (VACUA, el texto del voto incluye el header; se mantiene por diseño); (4) ningún OTRO panel firmado entre el dispositivo y el header (`_otro_panel_entre`, cuenta runs de zona `firma` que parsean panel con `_parsea_panel`, el predicado extraído de `panel_cprima`), 2687. La guarda 4 NO estaba en el diseño: con las tres originales se movían 16 marcadores y 4 eran FP leídos (329_p6087 y 330_p1309, header de ACORDADA anexada al bloque; 329_p1930, header de la disidencia de Puente dentro del bloque de Halper, fallo anidado; 348_p708, firma espuria); con cuatro se mueven 11 y frena además 329_p1066 y 329_p4804 (bloques con varios dispositivos). `voting_pattern` recomputado con `_voting_pattern_de_jueces`, la regla extraída de `parse_firma` (no duplicada). Flip-set sellado 11 jueces / 10 casos (`harness_ab.py` + `parche_u3.py`, `flipset_parche_u3_*.csv`, brazo A = v43.2): `posiciones` 10 celdas, `voting_pattern` 7 (unánime → disidencia 344_p1444, 348_p1505; unánime → según su voto 347_p2160, 330_p452, 330_p472, 348_p708; disidencia → mixed 344_p441), `votos.posicion` 11 filas; 0 fuera del set; textos, zonas y editorial byte-idénticos (el refactor de `panel_cprima` es no-op demostrado). Genuinos 7, leídos en el tomo: 344_p1444, 348_p1505, 347_p2160, 344_p441 (la auditoría H222 lo había rotulado "FP B166"; el texto muestra un voto separado de Rosatti con la firma colectiva sin calificador, L18318 y L18580-18582 de LibroVol344-1), 329_p1998 (Argibay, voto después del de Zaffaroni), 330_p4936 (Lorenzetti, voto conjunto con Argibay, firma con calificador solo en Argibay), 330_p5131 (Petracchi, disidencia conjunta con Fayt y Zaffaroni, firma con calificador solo en ellos). Curados POR REBOTE, decisión del operador (opción A) con constancia: 330_p452 y 330_p472 ("(SU VOTO)" que `RE_CALIFICADOR_FIRMA` no lee, B185) y 348_p708 (firma espuria, B187); el valor que queda es el correcto y no se mueve al cerrar B185. Decisión de ciclo del operador: MINOR (43.3), no cambia schema ni vocabulario, cambia la FUENTE de `posicion` (firma completada por el header), anotada en CODEBOOK. Residuo conocido: en headers conjuntos el marcador lleva un solo juez, el primero en el orden de la tabla (`detectar_juez_en_voto_header` devuelve el primer patrón que matchea); en 4936 y 5131 fue el juez sin calificador por azar; los otros jueces del header conjunto no se suben. B188 (headers sin juez) deja 15 headers invisibles para esta vía. Candado M68 (`validar_m68.py`) 20 → 13, 0 altas. Golden y manifest pendientes del regolden del operador.

*Entrada histórica:*

**Componente:** parser (`parse_firma`, colector de firma).
**Origen / fuente del diagnóstico:** H221 (adjudicación 2020-2021 contra sjconsulta).
**Causa raíz:** (a) el calificador queda partido a la línea siguiente: 343_p1800, L13487-13488 "…Horacio Rosatti ⏎ (en disidencia.)", y Rosatti queda como mayoría; (b) la firma impresa omite el calificador aunque hay header de disidencia: 344_p1444, firma L7569-7570 sin calificador y L7571 "Disidencia del Señor Presidente…", y Rosenkrantz queda como mayoría.
**Estado de verificación:** `confirmado_caso_testigo` (2 casos). Constancia H227 (auditoría FABLE-03): de los 7 genuinos de (b), 330_p4936 es contradicción del tomo, no genuino. El header es conjunto (Lorenzetti y Argibay, LibroVol330.4 L23878-23879), pero la firma del fallo califica solo a Argibay (L23875-23877) y el voto lo firma solo Argibay (L23917); Lorenzetti quedó "según su voto" por el header. 348_p708 es acierto por la razón equivocada (panel de 1 sobre 4, B187). 330_p452 y 330_p472 son rebote legítimo (header propio de cada juez).
**Validador propuesto:** superficie de firmas cuyo siguiente renglón empieza con "(" y de fallos con header de disidencia cuyo juez figura como mayoría (cruce header × posiciones; la familia B168 ya tiene los regex de header).
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B019 (familia wrap de firma), B168, M66. H221. Sin ID histórico.

**CONSTANCIA H222 (auditoría FABLE-01):**
- **(a) se reclasifica a B181.** En 343_p1800 el calificador no queda fuera del bloque (lfr 13500, calificador en L13487) ni fuera de `firma_raw` (publicado "…Horacio Rosatti (en disidencia.)"). Lo que falla es `RE_CALIFICADOR_FIRMA` (L1127), que exige `\s*\)` y no tolera el punto interno. No comparte mecanismo con B019. El caso publica además una inconsistencia interna, `n_disidencias` 1 y voto de Rosatti con texto (wc 106, tipo B) junto con `voting_pattern unanime`.
- **(b) mecanismo leído en código.** `posiciones` se arma solo desde `firma_parsed["jueces"]` (L4467-4469) y `voting_pattern` desde la misma lista (L1404-1416). Los headers alimentan `n_votos_svoto`, `n_disidencias`, `inicio_votos_indiv` y `marcadores_votos` (L4322-4324), y esos marcadores solo reparten texto (`extraer_textos_votos`, L1497) y fijan techos del resolutor. Ningún punto del código corrige una posición desde un header. En 344_p1444, además, el juez del header no se detecta (→ B184), así que la fila de Rosenkrantz sale sin texto.
- **Fix candidato de (b), no diseñado en detalle.** Subir a "en disidencia" o "según su voto" la posición de un juez sin calificador cuando tiene marcador con juez detectado, con tres guardas, header posterior a `por_ello_idx`, juez presente en la firma y juez con `texto_voto` no vacío. Solo sube posiciones, nunca cambia las que ya traen calificador. Riesgo medio (los FP de header de B170 pasarían a tocar `posiciones` sin la guarda de posición). Depende de B181 y de la decisión de schema de B177. Validador → M68.

### B181 — Calificador deforme que `RE_CALIFICADOR_FIRMA` no lee, y el juez con calificador se publica como mayoría — CERRADO H223

**Componente:** parser.
**Fix aplicado (H223, parser v42.3, commit H223-02):** `RE_CALIFICADOR_FIRMA` admite `(?:su|mi)` y `[.,;:]?` antes del cierre; nuevo `_normalizar_ventana_calificador(ventana)` = `_unhyphenate(ventana).replace("\u00ad", "")`, aplicado SOLO a la ventana `firma_raw[fin:limite_busqueda]` de `parse_firma` antes del search. `RE_CALIFICADOR`, `_unhyphenate`, búsqueda de jueces, paso 3 y `firma_raw` publicado intactos. Dos desvíos respecto del diseño de abajo, con dato: (1) `_unhyphenate` (L627) exige espacio después del guion, el U+00AD pegado de 334_p35 ("disiden­cia") no se une sin el borrado adicional; (2) deshifenar `firma_raw` entero antes de buscar jueces (variante medida, `parche_u2.py`) cura 11/12 y mueve fuera del set 329_p4426 (zona `firma` falsa del zonificador, texto de excusaciones LibroVol329.3 L56297-56303, pasa de 1 a 2 jueces al unir "Enri- que S. Petracchi", cumple `nj_dedup >= 2` en `panel_cprima` y desplaza a la firma real de 8 jueces con conjueces, regresión) y `jueces_desconocidos` en 31 casos ajenos (unión mala "Nación- y" → "Nacióny", 339_p1223). Validación: superficie en disco 12 casos, no 10 (+ 329_p500 "(según su vo- to)", + 329_p5913 "(con ampliación de funda- mentos)", el sandbox buscó solo "disiden-"); grep de corpus 16 hits, 2 fuera de rango, 2 FP de prosa en 343_p319; U+00AD en `jueces_csjn.csv` 0. Flip-set sellado 12 (brazo A = v42.2), 0 fuera del set: `posiciones` 12/12, `voting_pattern` 5 (`unanime` → `disidencia` 329_p928, 334_p35, 343_p1800; `unanime` → `segun_su_voto` 329_p500, 331_p866), 12 filas de votos con `posicion` corregida; textos, zonas y editorial byte-idénticos. Visto, no abierto: apellidos de jueces partidos con guion de corte en firmas reales (clase aparte, sin medir); `jueces_desconocidos` con guion de corte en 31 casos (columna de auditoría). Informe `informe_u2.md`, adjudicación `adjudicacion_u2.csv`.

*Entrada histórica:*

**Componente:** parser (`parse_firma` L1317, `RE_CALIFICADOR_FIRMA` L1127).
**Origen / fuente del diagnóstico:** H222 (auditoría FABLE-01). Absorbe B180 (a).
**Causa raíz:** `RE_CALIFICADOR_FIRMA` exige el calificador limpio, con `\s*\)` inmediatamente después y solo "su voto". `parse_firma` busca sobre `firma_raw` sin pasarlo por `_unhyphenate` (L627), que ya existe y se usa en `classify_outcome`. El calificador partido con guion de corte, con guion blando U+00AD, con puntuación interna o con la variante "mi voto" no matchea y el juez queda como mayoría. El colector lo trae entero en todos los casos (verificado en `firma_raw` publicado), así que no es un problema de frontera.
**Diagnóstico / evidencia:** superficie en sandbox (grep sobre `corpus/*.md` cruzado con el rango de cada caso y con `firma_raw`), **10 fallos**.
- Guion de corte "(en disiden- cia)", 7 líneas en corpus y 5 en fallos localizados, 329_p928 (Zaffaroni, vp `unanime`), 329_p2649, 329_p2655, 329_p2847 (Zaffaroni) y 330_p685 (Highton de Nolasco). Las otras dos (LibroVol329.4 L69430 y L78152) no caen en ningún rango de caso.
- Guion blando, 334_p35 (Argibay "(en disiden­cia)", vp `unanime`), 332_p1095 y 333_p1464 (Zaffaroni "(en disi­ dencia)").
- "(según mi voto)", 331_p866 (Petracchi, vp `unanime`). Única en corpus.
- "(en disidencia.)", 343_p1800 (Rosatti, vp `unanime`). Única en corpus.
Cuatro de los diez (329_p928, 334_p35, 331_p866, 343_p1800) publican `voting_pattern` incorrecto. En los otros seis el vp ya era `disidencia` o `mixed` por otro juez y se pierde solo la posición.
**Estado de verificación:** `confirmado_caso_testigo` (los 10 vistos en `firma_raw` publicado); cardinalidad `hipotesis_no_verificada` hasta la superficie en disco.
**Validador propuesto:** la misma superficie corrida en disco, más grep de U+00AD en `jueces_csjn.csv` (ningún patrón debe depender del guion blando).
**Estado del fix:** diseñado, no aplicado. En `parse_firma`, `_unhyphenate(firma_raw)` antes de buscar jueces y calificadores (índices y ventanas sobre el mismo string), y `RE_CALIFICADOR_FIRMA` con `(?:su|mi)` y puntuación opcional antes del cierre. `RE_CALIFICADOR` (L1117) queda intacta (decisión H216). `firma_raw` publicado sin cambio. `panel_cprima` (L1461) usa el mismo `parse_firma`, así que `tiene_cal` puede cambiar la zona elegida; lo controla el candado E0 fuera del set. Flip-set previsto 10, con vp `unanime` → `disidencia` en 343_p1800, 329_p928 y 334_p35, y → `segun_su_voto` en 331_p866. Implementación → H223 (FABLE-02).
**Referencias cruzadas:** B180 (a), B019 (no comparte mecanismo), B171 (el mismo guion blando enmascara fórmulas en `clasificar_tipo_voto`, L1965), M68. H222. Sin ID histórico.

### B182 — Apellido de juez truncado por OCR en la firma, y el juez desaparece del panel — CERRADO H228

**Componente:** parser (`parse_firma` vía `JUECES_CONOCIDOS`) / insumo OCR.
**Origen / fuente del diagnóstico:** H222 (auditoría FABLE-01, al releer el "B019 probable" de la adjudicación H221).
**Causa raíz:** L12093-12094 de LibroVol343-3 traen "Ricardo Luis ⏎ Lorenzett." (corrección H224: la L12264 citada en H222 es `linea_fin_real`, firma de Rosenkrantz al pie de su disidencia parcial) y el patrón `ricardo\s+(luis\s+)?lorenzetti` no matchea. Lorenzetti no entra en `posiciones`.
**Diagnóstico / evidencia:** testigo 343_p1762 (`firma_raw` publicado "…— Ricardo Luis Lorenzett.", nj 3). En `output/validacion/adjudicacion_sjconsulta_h221.csv` la fila de 343_p1762 (LORENZETTI) figuraba como `clase=B019`; corregida a B182 en H224 (leída con texto, `jueces_desconocidos` = "Ricardo Luis Lorenzett." en v43.3).
**Estado de verificación:** `confirmado_caso_testigo`; cardinalidad medida H227 (auditoría FABLE-03, firmantes impresos del panel publicado no reconocidos, distancia de edición 1 de un apellido de la tabla): 1 caso, el testigo. Sola no justifica ciclo; va con B187, B194 y B195.
**Validador propuesto:** buscar en `firma_raw` tokens a distancia de edición 1 de los apellidos de `_RE_FIRMA_COMPLETA` que no matcheen `JUECES_CONOCIDOS`. Plan.
**Fix aplicado (H228, dato):** no hay regla tolerante. La forma descubierta entra como variante de nombre en la fila de Lorenzetti (`ricardo\s+(luis\s+)?lorenzett(?:i|\.)`), con 343_p1762 como testigo, por decisión del operador (las formas descubiertas se toman como variantes de nombre). Flip-set 1, Lorenzetti entra en mayoría, `n_jueces` y `n_titulares` 3 → 4, 0 fuera del set. sjconsulta lo carga en el voto conjunto. No se vio el PDF: no se sabe si el truncado es del tomo o de la conversión.
**Referencias cruzadas:** B019 (testigo mal clasificado), M66. H222. Sin ID histórico.

### B184 — `detectar_juez_en_voto_header` no deshifena el header de dos líneas — CERRADO H226

**Componente:** parser.
**Fix aplicado (H226, parser v43.2, commit H226-U2):** en `detectar_votos_disidencias`, `detectar_juez_en_voto_header(_unhyphenate(header_completo))` en cada intento del loop de hasta 3 líneas (el candidato de abajo, tal cual). Superficie corpus-wide con el parser real (`superficie_u2_b184.py`, H226/; grabadora sobre la función real, sin réplica de regex; E0 5 CSV): 17 headers sin juez en 15 casos; B184 = **2** (344_p1444 "Ro­ ⏎ senkrantz", 342_p2344 "Fer­ ⏎ nando Rosenkrantz"), U+00AD + espacio en ambos, `_unhyphenate` alcanza (0 pegados, no hizo falta `_normalizar_ventana_calificador`). Los otros 15 → B188. Flip-set sellado 2 (`parche_u2.py`, `flipset_parche_u2_*.csv`): 8 celdas de `votos.csv` (texto_voto, wc_voto 0→91 y 0→675, tipo_voto_sep, fragmenta_ratio, de Rosenkrantz en los 2); 0 fuera del set; casos, textos, zonas y editorial byte-idénticos. Constancia de método: la primera versión de la superficie abortaba un archivo entero por un `assert` dentro del wrapper (main() atrapa la excepción y SALTEA el archivo), lo que daba E0 DIFF en los 5 CSV con 251 fallos menos; corregido antes de medir (los chequeos del instrumento van a una lista, nunca a un assert dentro del wrapper).

*Entrada histórica:*

**Componente:** parser (`detectar_votos_disidencias` L1572-1584, `detectar_juez_en_voto_header` L1521).
**Origen / fuente del diagnóstico:** H222 (auditoría FABLE-01, testigo de B180 (b)).
**Causa raíz:** el loop concatena las líneas del header con un espacio (L1584). Si el apellido viene partido con guion blando ("Ro­" ⏎ "senkrantz"), queda "Ro­ senkrantz" y ningún patrón de `JUECES_CONOCIDOS` matchea. El marcador no se registra y el texto del voto no se asigna al juez.
**Diagnóstico / evidencia:** 344_p1444, header L7570-7571 "Disidencia del Señor Presidente Doctor Don Carlos Fernando Ro­ ⏎ senkrantz". `n_disidencias` 1, pero la fila de Rosenkrantz en votos.csv sale sin texto (wc_voto 0).
**Estado de verificación:** `confirmado_caso_testigo`; cardinalidad sin medir.
**Validador propuesto:** headers con `n_disidencias`/`n_votos_svoto` > 0 y `marcadores_votos` sin juez, corpus-wide. Plan.
**Estado del fix:** no diseñado. Candidato, `_unhyphenate(header_completo)` antes de L1574.
**Referencias cruzadas:** B180 (b), B181 (mismo guion blando), B171. H222. Sin ID histórico.

### B185 — Calificador "(SU VOTO)" sin "según" ni "por" en la firma, invisible para `RE_CALIFICADOR_FIRMA` — CERRADO H228

**Componente:** parser (`RE_CALIFICADOR_FIRMA`, `parse_firma`).
**Origen / fuente del diagnóstico:** H226 (adjudicación del pool de M68 leyendo el tomo).
**Causa raíz:** la regex exige `seg[úu]n\s+(?:su|mi)\s+voto` o `por\s+(?:su|mi)\s+voto`; la firma impresa en versales del tomo 330 usa "(SU VOTO)" a secas. El juez sale como mayoría.
**Diagnóstico / evidencia:** 330_p452, L17539-17541 de LibroVol330.1 "JUAN CARLOS MAQUEDA (SU VOTO) — CARMEN M. ARGIBAY (SU VOTO)" (2 jueces, los dos con voto propio detrás); 330_p472, L17901-17902 "CARMEN M. ARGIBAY (SU VOTO)". Desde v43.3 los tres jueces se publican correctamente POR REBOTE de B180 (b) (el header del voto los sube), decisión del operador H226 con constancia; el fix de vocabulario no los mueve de nuevo.
**Estado de verificación:** `confirmado_cuantificado` (H227, auditoría FABLE-03): los únicos "(su voto)" o "(mi voto)" a secas del corpus dentro de bloques son los 2 testigos (3 posiciones), ya curados por B180 (b). Sin superficie pendiente; el fix de una línea puede ir dentro del ciclo de B194/B195.
**Validador propuesto:** grep corpus-wide de `\(\s*(su|mi)\s+voto\s*\)` sin "según/por" delante, cruzado con el rango de cada caso y con `firma_raw`; medir cuántos NO tienen header (esos sí cambian). Plan.
**Fix aplicado (H228, parser v44.1):** alternativa `(?:su|mi)\s+voto` en `RE_CALIFICADOR_FIRMA` y rama `elif "voto" in cal_text` en `parse_firma` (`RE_CALIFICADOR` sigue intacta). Superficie con grabadora sobre las 28.211 ventanas de una corrida real: 8 ventanas cambian, 2 formas ("(SU VOTO)." y "(SU VOTO) —"), todas de los 2 testigos. Flip-set VACÍO sobre la tabla H228, porque B180 (b) ya los publicaba bien; la firma deja de depender del rebote (`parche_u4_b185.py`, `u4_superficie_b185.py`, H228/).
**Referencias cruzadas:** B181 (calificador deforme, misma regex), B178, B180 (b) (vía que hoy los cura), M65. H226. Sin ID histórico.

### B187 — Firmas con conjueces en orden apellido-nombre (tomo 348) que ningún patrón de `jueces_csjn.csv` lee — CERRADO H228

**Componente:** parser (`linea_es_firma_de_juez`, `parse_firma`, `_meta/jueces/jueces_csjn.csv`).
**Origen / fuente del diagnóstico:** H226 (pool de M68).
**Causa raíz:** en fallos con conjueces del tomo 348 la firma impresa invierte el orden ("Rosatti Horacio — Rabbi—Baldi Cabanillas Luis Renato (según su voto)— Alcalá Rocío — Andalaf Casiello Silvina María.", L27409-27410 de LibroVol348-1; "Borinsky Mariano Hernan (según su voto)— Alcalá Rocío (según su voto)" en 348_p728). Los patrones exigen nombre y apellido en ese orden; la línea no parsea como firma.
**Diagnóstico / evidencia:** 348_p708, la firma real no se lee y `firma_raw` publicada es el HEADER del voto de Rabbi-Baldi (panel de 1 sobre 4 reales; desde v43.3 su posición es "según su voto" por rebote de B180 (b), decisión del operador H226 con constancia). 348_p728, Borinsky y Alcalá "(según su voto)" no entran a `posiciones` (3 de 5). Argumento de B019 (H222): ensanchar patrones tiene radio en todo el parser; medir primero.
**Estado de verificación:** `confirmado_caso_testigo` (2 casos); cardinalidad medida H227 (auditoría FABLE-03, firmantes impresos del panel publicado): 3 casos más 348_p708 (Tyden Mirta Delia, Sánchez Abel Guillermo, Borinsky Mariano Hernán, Alcalá Rocío). Los fallos del planteo de inhibitoria de 2022 (B192) están firmados solo por conjueces en este orden.
**Validador propuesto:** grep de líneas de firma del tomo 348 con la forma "Apellido Nombre —" y conteo de casos cuyo `n_jueces` es menor que los jueces impresos. Plan.
**Fix aplicado (H228, dato, candidato (a)):** forma apellido-nombre en las filas de Tyden de Skanata, Sánchez, Borinsky (con segundo nombre opcional), Alcalá, Andalaf Casiello y Rabbi-Baldi Cabanillas. Flip-set 5: 345_p583 (+Tyden), 347_p1701 (+Sánchez según su voto, Lorenzetti a mayoría), 347_p2278 (+Sánchez), 348_p728 (+Borinsky y +Alcalá según su voto con `texto_voto`, `voting_pattern` disidencia → mixed), 348_p708 (firma real leída, panel 1 → 3). Superficie medida en H228: 5 fallos más 348_p708, no 3 (se suman 347_p2278 y 347_p2334, este con conjuez nuevo, Russo). Origen de la forma, confirmado con la sentencia original de 348_p708: el tomo transcribe el sello de la firma digital ("ROSATTI Horacio Daniel", "ALCALA Rocio"). **Excepción para un titular, decisión del operador:** `rosatti\s+horacio` entra como variante en la fila de Rosatti, única aparición de un titular en ese orden en los 50 archivos del corpus; 348_p708 queda con panel de 4 y Rosatti en mayoría. Esa variante depende de las filas de conjueces: medida sola, Rosatti hereda el "(según su voto)" de Rabbi-Baldi (B195) y va en el commit siguiente al de los conjueces. sjconsulta nombra a los seis conjueces y a Rosatti en esos fallos.
**Referencias cruzadas:** B153/B154 (conjueces), B019, B182, M46 (tabla de jueces), B170 (348_p728 en su pool). H226. Sin ID histórico.

### B191 — Fallo impreso completo clasificado como `sumario_con_link` por una nota al pie ajena — CERRADO H227

**Componente:** parser (`clasificar_tipo_entrada`).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N3).
**Causa raíz:** `clasificar_tipo_entrada` devolvía `sumario_con_link` si CUALQUIER renglón del bloque matcheaba `RE_SUMARIO_LINK` ("(*) Sentencia del … Ver fallo"), y su docstring lo daba por señal suficiente. En los tomos 345-348 esa nota se imprime al pie de la página y cae dentro del bloque de un fallo impreso completo que comparte la página. En 20 de 33 la llamada (*) está en la entrada anterior; en 13 la entrada junta el sumario con link de un caso y el fallo impreso de otro de la misma página (B152).
**Diagnóstico / evidencia:** 33 fallos completos (apertura + firma) dentro de 32 entradas `sumario_con_link`, todos 2022-2025; leídos en el tomo (`adjudicaciones/n3_adjudicacion_33.csv`, H227/): A 14 de la propia entrada (345_p157 Alfazucar, firma LibroVol345-1 L6165-6166; 348_p54 Carrizo; 348_p1730 Asociación Gremial…), B 15 de una de dos carátulas del índice (345_p386: Gómez c/ Swiss Medical con link y Ledesma c/ Hospital Garrahan impreso, L14919-14934), C 4 fallos sin fila en el catálogo (→ B192).
**Fix aplicado (H227, parser v44.0, MAJOR, PR #5):** `clasificar_tipo_entrada(bloque, zonas_linea, nombres_indice=None)`; la nota deja de bastar cuando `_fallo_propio_en_bloque` encuentra apertura (`RE_APERTURA`), firma después de ella (`linea_es_firma_de_juez`) y carátula del fallo (`_caratula_fallo_impreso`: "Vistos los autos / Autos y Vistos: “…”", con comilla sin cerrar admitida, o el renglón de carátula anterior, sin comillas y con el renglón previo) que contiene al menos la mitad de los tokens `_tokens_nombre_significativos` de una carátula del índice. La guarda de carátula deja afuera al grupo C. Espec = `poc_n3.py` v0.3 (H227/), tres vueltas corregidas con lectura (carátula de dos renglones, prosa de sumario que cita otra causa, "Autos y Vistos" con carátula larga en 345_p204).
**Validación:** parser de la rama byte-idéntico al PoC en los 5 CSV; flip-set 29 (A 14 + B 15), C 0, 0 celdas fuera del set en casos, votos, textos y zonas; editorial idéntico. Panel publicado = firma impresa del fallo 29/29; fecha 28/29 (347_p824 sin fecha, falla previa del extractor con "Buenos Aires 11 de julio de 2024" sin coma). Derivados solo en esas 29 (epílogo +29, normas +47 filas en 19 casos, partes 29, materia 29, recursos 28). Candados M68 13 = 13 y M55 9 = 9. Corrida consciente en disco del operador: los 5 sha iguales al clon (casos `771a81127c73`, textos `c7df8f08e109`, votos `9a9725a62bcf`, zonas `112189bd7787`, editorial `30a6da652e3a`). Después del fix, de las 162 entradas no fallo solo 5 tienen una apertura adentro: 3 son B192 y 2 no son fallo (345_p202, encabezado de sumario "SENTENCIA DE LA CORTE SUPREMA" L7734; 345_p277, la apertura de 345_p278 en su última línea).
**Estado de verificación:** `confirmado_cuantificado`.
**Referencias cruzadas:** B152, B192, B186, B012. H227.

### B193 — Header de voto conjunto: el marcador guarda un solo juez y los co-firmantes quedan sin `texto_voto` — CERRADO H229

**Componente:** parser (`detectar_votos_disidencias`, `extraer_textos_votos`; consumidor `_subir_posiciones_desde_headers`).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N6). Mencionado sin cifra en B188 (H226) y en la memoria de la familia ("headers conjuntos texto solo al primer juez").
**Causa raíz:** `detectar_votos_disidencias` registra un marcador (k, juez, tipo) con el primer juez de `JUECES_CONOCIDOS` que matchea en el header; los demás jueces nombrados no reciben marcador.
**Diagnóstico / evidencia:** sonda sobre el parser real (`u5_b188_headers_conjuntos.csv`, H227/): 792 de 2864 headers nombran dos o más jueces de la tabla; 957 co-firmantes en 762 fallos no son el juez del marcador, y 956 tienen `texto_voto` vacío y `wc_voto` 0 en `votos.csv`. Explica casi todas las 1001 posiciones propias sin texto de v43.3. En `posiciones` el efecto es de 2 fallos leídos con el co-firmante publicado "mayoria": 330_p4399 Highton (LibroVol330.4 L3645-3648, firma al pie L3674) y 344_p2441 Lorenzetti (LibroVol344-2 L46863-46865, L46909).
**Por qué importa:** todo conteo por juez de votos con texto, palabras o `tipo_voto_sep` subestima a quien no es el primero en el orden de la tabla.
**Estado de verificación:** `confirmado_cuantificado`.
**Estado del fix:** aplicado (H229).
**Re-medición H229 (v44.1, `u1_grabadora.py` + `u1_superficie.py`, H229/):** grabadora sobre `detectar_votos_disidencias` y `_subir_posiciones_desde_headers` en una corrida real que reproduce los cinco CSV por sha. 2885 headers (2872 con marcador); 792 nombran dos o más jueces de la tabla, en 762 fallos; 957 co-firmantes sin marcador, 953 en el panel publicado (todos con `wc_voto` 0) y 4 fuera del panel (329_p3148, 329_p4804). El juez del marcador es el primero en el orden de la tabla, no el primero impreso (341_p169: header "Maqueda y … Rosatti", texto en Rosatti).
**Adjudicación (H229, `H229_U1_adjudicacion.csv`, 812 headers, 82 leídos en el tomo con archivo y líneas):** muestra estratificada por tomo con semilla 229 (54 headers en 19 tomos) más todos los que no cerraban contra la firma al pie. Clase 1, conjunto genuino: 783; los 54 de la muestra lo son. Clase 2, juez nombrado que no firma: 0 confirmados; de los 8 candidatos, 3 tienen el pie incompleto en el tomo (330_p4960 L24912, 344_p684 L26807, 330_p4936 L23917), 3 eran error del instrumento (pie real en 334_p156 L6737, 341_p169 L6837, 329_p4426 L56370 con errata "COCHUELO") y 2 son bloques con otro pronunciamiento adentro (329_p4804, 329_p5157; B186). Clase 3, co-firmante que la tabla no lee en el header: 9 (B188). Clase 4, header y firma se contradicen: 330_p4936 y 330_p2655 (B198).
**Decisiones del operador (H229):** opción C (el mismo texto en la fila de cada firmante y una columna que identifica el voto); el marcador sale del header sin exigir la firma al pie; los 9 de la clase 3 quedan para B188; 330_p4399 se publica con Highton en disidencia y Petracchi como está impreso (B198).
**Fix aplicado (H229, parser v45.0, MAJOR):** (1) `_header_logico` y `jueces_en_voto_header`: el header sigue mientras la línea aporte solo jueces de la tabla, vocabulario de encabezado o tokens con forma de nombre, hasta 4 renglones de continuación; `detectar_votos_disidencias` registra un marcador por cada juez nombrado, en el orden impreso (el juez que detectaba v44.1 va siempre: en 330_p1950 el header lógico se corta en un ":" y lo conserva la vía anterior). (2) `extraer_textos_votos` da el mismo texto a todos los marcadores del mismo header; el fin del voto es el inicio del próximo header. (3) `firmantes_votos` y columna nueva `voto_firmantes` al final de `csjn_casos_votos.csv`: los jueces del header en el orden impreso, separados por " | ", igual en cada fila del voto; vacía si la fila no tiene `texto_voto`. Un voto es un valor distinto de `voto_firmantes` dentro del fallo. (4) `extraer_normas.py` v1.2 cuenta cada voto una vez por (caso, `voto_firmantes`).
**Validación:** harness A/B (`harness_ab.py` + `parche_u2_b193.py`, H229/, brazo A = v44.1). Votos: 950 filas en 761 fallos ganan `texto_voto`, `wc_voto`, `tipo_voto_sep` y `fragmenta_ratio` (175 también `punto_divergencia`); ninguna fila con texto lo cambia; 884.107 palabras atribuidas; `tipo_voto_sep` de las que ganan: indeterminado 493, B 232, D 159, A 50, E 16. Casos: 2 celdas de `posiciones` vía B180 (b), leídas en el tomo, 330_p4399 Highton de Nolasco mayoria → en disidencia (LibroVol330.4 L3645-3648, pie L3674-3675) y 344_p2441 Lorenzetti mayoria → según su voto (LibroVol344-2 L46863-46865, pie L46909; sjconsulta coincide, `adjudicacion_sjconsulta_h221.csv`); `voting_pattern`, `wc_votos` y `word_count` sin cambio. 0 celdas fuera del set; textos, zonas y editorial byte-idénticos. Parser commiteado igual por sha al brazo B en los cinco CSV, y la espec de U1 igual a `_header_logico` en los 2885 headers (`u2_espec_vs_parser.py`). Derivados: normas 1 celda (329_p5157, ley 23540, 1 → 2: la disidencia de LibroVol329.4 L10203 no estaba atribuida a nadie y ahora la recibe Belluscio); sin la guarda de `extraer_normas` se inflaban 452 filas del ámbito voto en 259 casos (3253 → 4149 menciones); epílogo, partes, materia y recursos idénticos. Posiciones propias sin texto 1004 → 57. `voto_firmantes`: 3808 filas, 2860 votos distintos (2072 de un juez, 628 de dos, 156 de tres, 4 de cuatro). Candados M68 11 = 11 y M55 5 = 5.
**Residuo:** 9 co-firmantes que la tabla no lee en el header (B188); 329_p2063, Fayt gana el texto y sigue "mayoria" porque la firma publicada es el propio header (pool M68); en 9 pares (fallo, juez) el juez figura en dos headers del mismo bloque y gana el último (329_p1066, 329_p4140, 329_p4804, 329_p5157), igual que antes del fix.
**Referencias cruzadas:** B188, B180 (b), B198, M68, M71, CODEBOOK §6. H227, H229.

### B194 — Apellido compuesto impreso con raya ("García—Mansilla") que el patrón de la tabla no lee — CERRADO H228

**Componente:** `_meta/jueces/jueces_csjn.csv` (patrón de García Mansilla) / parser.
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N4).
**Causa raíz:** el patrón `manuel\s+jos[eé]?\s+garc[íi]a[\-\s]+mansilla` admite guion o espacio; el tomo 348 imprime raya (U+2014) en 6 de las 25 apariciones del apellido, todas en firmas. La misma forma aparece en "Rabbi—Baldi" (B187).
**Diagnóstico / evidencia:** juez ausente del panel en sus 4 firmas con raya (`u5_n_apellido_con_raya.csv`): 348_p83 (LibroVol348-1 L3338-3339, publicado con 2 jueces), 348_p113 (L5445-5447), 348_p179 (L7113), 348_p189 (L8323-8325). García Mansilla no tiene ninguna fila en `votos.csv`. En 348_p189 su calificador se le asigna a Lorenzetti (B195).
**Estado de verificación:** `confirmado_cuantificado`.
**Fix aplicado (H228, dato):** `garc[íi]a[\-\s—–]+mansilla`. Flip-set 4 medido con `parser.main()` real y la tabla en memoria, 0 fuera del set: García Mansilla entra en mayoría en 348_p83 (`n_jueces` 2 → 3) y 348_p179, y según su voto con `texto_voto` en 348_p113 (3423 palabras) y 348_p189 (8185). En 348_p189 Lorenzetti pasa a mayoría sin tocar código (B195). sjconsulta lo nombra en los cuatro.
**Referencias cruzadas:** B187, B195, M46. H227.

### B195 — Calificador atribuido al juez anterior cuando entre ambos hay un firmante no reconocido — CERRADO H228

**Componente:** parser (`parse_firma`, ventana del calificador).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N5).
**Causa raíz:** la ventana del calificador va del fin de un juez reconocido al inicio del siguiente; si en medio hay un firmante que la tabla no lee, su "(según su voto)" cae en la ventana del juez anterior.
**Diagnóstico / evidencia:** grabadora sobre `_normalizar_ventana_calificador` en `parse_firma` real, 3831 ventanas con calificador, 3 con un nombre intercalado, las 3 leídas: 348_p189 Lorenzetti publicado "según su voto" con el calificador de García—Mansilla (LibroVol348-1 L8324-8325); 347_p1701 Lorenzetti con el del conjuez Sánchez Abel Guillermo (LibroVol347-2 L20613-20614); 347_p1673 Corcuera con el de Roberto Enrique Hornos (L19536-19538).
**Estado de verificación:** `confirmado_cuantificado` (3).
**Fix aplicado (H228):** dos capas. (1) DATO: los tres firmantes intercalados pasan a leerse (García Mansilla por B194, Sánchez por B187, Hornos R.E. con fila nueva) y la ventana del juez anterior termina donde empieza el nombre; Lorenzetti (348_p189, 347_p1701) y Corcuera (347_p1673) pasan a mayoría, lo que sjconsulta confirma (voto conjunto). (2) CÓDIGO, parser v44.1: `_RE_FIRMANTE_INTERCALADO` en `parse_firma`, no se asigna el calificador si entre el fin del juez y el paréntesis hay una raya seguida de un nombre; "CARLOS S. FAYT — (según su voto)" (330_p399) no matchea. Superficie con grabadora sobre 28.174 ventanas: 3, las conocidas. Medido solo sobre v44.0 mueve esos 3 fallos y deja 347_p1701 y 347_p1673 sin ningún "según su voto" (2 altas de M68), por eso la tabla va primero; sobre la tabla H228 el flip-set es VACÍO y queda como guarda. Costo aceptado por el operador: con la guarda, un fallo futuro con un conjuez fuera de la tabla pierde el "según su voto" en `voting_pattern` hasta que se agregue la fila, y M68 lo marca como alta; sin la guarda lo conservaba atribuido a un juez que no lo emitió.
**Referencias cruzadas:** B194, B187, B182. H227.

### M52 — Performance del parser: prefiltro para JUECES_CONOCIDOS (~55% del runtime en juego) — CERRADO H198

**Componente:** parser.
**Fix aplicado (H198, parser v32.0→32.1, MINOR):** prefiltro de LITERALES OBLIGATORIOS — el diseño candidato original (unión de alternación única) MURIÓ con dato en sandbox: 1.0x en el caso negativo dominante (`re` de stdlib no optimiza alternaciones grandes; la unión prueba las 87 ramas en cada posición = mismo O(87·n) que el loop; el ahorro de overhead solo aparece en positivos, 3.1x, que son ~1,2% de las líneas). Diseño enmendado: de cada patrón del CSV se deriva mecánicamente (árbol `re._parser`, fallback `sre_parse`, del MISMO patrón — fuente única, cero drift con la tabla) un literal que cualquier match debe contener (garantía por construcción: solo aportan runs LITERAL no-opcionales; BRANCH exige que todas las ramas aporten); helper `hay_juez_conocido(texto)` = etapa 1 `lit in texto.lower()` (substring en C) → etapa 2 loop existente intacto; patrón sin literal ≥4 cae a chequeo incondicional (hoy 0/87). Reemplaza los 6 sitios de existencia pura (`collect_firma_lines` ×2, `_firma_nucleo`, `linea_es_firma_de_juez` ×2, frontera de firma); los 3 sitios de extracción de nombre (`parse_firma` finditer, `detectar_juez_en_voto_header`, `_firma_residuo_es_prosa` sub) intactos. Literal genérico único documentado: «ctor» (Méndez) dispara etapa 2 en «Doctor/doctora» — costo de velocidad, no de corrección.
**Validación (H198):** equivalencia `hay_juez_conocido` == loop: sandbox 0 mismatches (batería + 9933 fuzz, predicados v32.0 vs v32.1 importados contra el CSV real) + **disco E3 0 mismatches / 2.207.636 líneas / 50 `.md`** (26.356 positivos ≈ 1,2%: la constancia de por qué el negativo dominaba). Contrato byte-idéntico por triple vía: 5/5 sha _tmp del perfil == producción · `check_regresion` [CLEAN] · invariante (c) golden==producción con los mismos sha del sello H197 — manifest [CLEAN] 64 sin re-sello de artefactos. **Performance medida:** `re.Pattern.search` 133,8M→10,6M llamadas (−92%) · `linea_es_firma_de_juez` 162,4→66,1 s cumulative (perfiles v32.0/v32.1, mismo día y máquina) · perfil total 218,8→195,6 s · **etapa parser del orquestador sin profiler: 107,8 s** (vs ~208 s histórico H196/H197).
**Correcciones de constancia:** el «~74 re.search» de la entrada original estaba stale desde H192/B154 (tabla 74→87); el prefiltro se construye de los 87. Margen futuro (no urgente, unidad propia): el genexpr del prefiltro es ahora el costo visible del filtro (109,7M llamadas / 21 s tottime) — micro-opt candidata: loop plano en vez de `any(genexpr)`.
**Regresión propia viva:** `poc_m52_literales.py` (scripts/diagnostico/H198/) `--esperar-version 32.1` → E1 versión / E2 tabla 87→74 literales / E3 equivalencia corpus completo / E4 timing.
**Referencias cruzadas:** M46 (tabla-dato fuente del prefiltro), B154/H192 (tabla 74→87), B148/B153 (historia del predicado), M40. H196 (perfil madre), H198.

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

### M04 — Convención: snapshots cubren todo archivo modificable

**Lección de la sesión 2026-05-02 (BITACORA H012).** El snapshot inicial
solo cubrió archivos de raíz, no de `paginas/`. Cuando se aplicó el fix
Bug D al script de `paginas/`, el original quedó sobrescrito sin backup
explícito.

**Convención adoptada:** antes de modificar archivo X, copiar X al
snapshot del día sin asumir que el snapshot inicial cubre todo.

### M15 — Validar un patch del parser es A/B sobre texto idéntico, no contra la columna de producción

**Origen:** H093 (fix B100). Recalcular una función del parser sobre `csjn_casos.csv` NO reproduce producción para los casos cuyo match cae pasado el truncado a 2000 chars de `considerando_text`: la propia detección (p.ej. FUERA) falla sobre texto truncado aunque en producción (texto completo) acierte. Consecuencias observadas: (a) los conteos de cola sobre el CSV son PISO, no producción (H092 reportó 58, producción emitía 72 — los 14 delta); (b) leer un caso truncado puede **dar vuelta el veredicto** a ojo (341_p2027 parecía FP, es TP completo).
**Regla:** para medir el efecto de un patch del parser, correr A/B `old↔new` de la función sobre EL MISMO texto: el artefacto de truncado se cancela y queda solo el delta del patch. Nunca comparar patched-vs-columna-de-producción (mezcla el patch con el desfase truncado↔completo). La verificación de regresión cero final es el harness sobre texto completo (`check_regresion.py`), no el recálculo sobre el CSV. Para validar a ojo hits truncados, usar `scripts/diagnostico/extraer_caso.py` (texto completo desde el `.md`), nunca el snippet del CSV.
**Estado:** regla activa.
**Referencias cruzadas:** H092, H093. B100.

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


### M22 — `reenvía` desde el dispositivo (validable contra el gold)

**Componente:** parser / capa de disposición (campo `reenvía`).
**Origen / fuente del diagnóstico:** H126 (observación al cierre: el skip recupera la cláusula de reenvío que antes el banner truncaba).
**Motivación:** la fórmula de reenvío («vuelvan los autos al tribunal de origen para que se dicte nuevo fallo/pronunciamiento») es de baja dificultad de detección desde el dispositivo, y ahora cae DENTRO del `por_ello_text` extendido (antes quedaba pasada el banner — testigo `329_p142`, recuperado en H126: «…agravios. Vuelvan los autos al tribunal de origen a fin de que, por»). Se espera ganancia de recall del detector de `reenvía` post-skip (baseline blind 0,773).
**Validador propuesto:** detector ancla sobre `por_ello_text`; medir recall vs la columna `reenvía` del gold (held-out = validación legítima, NO tuneo). Re-medir el 0,773 blind post-H126.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** M21/H126 (habilitador), capa disposición/`derivar_recursos`. Sin ID histórico.

### M77 — El tablero de la DEUDA no es completo y tres códigos nombran dos bugs distintos cada uno — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: El tablero se genera desde los archivos de deuda/ y el control --check falla si no coincide, así que no puede quedar incompleto. B077, B078 y B079 quedaron con un solo significado: el trío de H066 pasó a B201, B202 y B203. La parte de la decisión D21 que toca a la DEUDA la tomó el operador en H233 (un archivo por deuda abierta).

Encabezado del archivo `deuda/M77.md` al cierre:

- codigo: M77
- titulo: "El tablero de la DEUDA no es completo y tres códigos nombran dos bugs distintos cada uno"
- estado: abierta
- componente: documentacion
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "142 entradas fuera del tablero y 3 códigos duplicados"
- magnitud_parser:
- magnitud_sesion: H230
- sesiones: [H230]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Es lo que resuelve esta sesión: tablero generado y completo, y B077, B078 y B079 desdoblados. Se migra como archivo y se cierra con el modo cerrar al terminar U3.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M77 — El tablero de la DEUDA no es completo y tres códigos nombran dos bugs distintos cada uno

**Componente:** `DEUDA_TECNICA.md` (tablero, B077, B078, B079).
**Origen / fuente del diagnóstico:** H230 (`e10`, `e11` y `e12` de la evidencia).
**Diagnóstico / evidencia:** el tablero tiene 63 IDs y el cuerpo tiene 265. Hay 142 entradas sin marca de cierre en el título que no figuran en el tablero. B077, B078 y B079 aparecen cada uno dos veces (líneas 3901 y 4025, 3936 y 4056, 3959 y 4088) y nombran dos bugs distintos.
**Estado de verificación:** `confirmado_cuantificado` (H230).
**Estado del fix:** no diseñado. Hay decisión pendiente, D21 (arquitectura de la BITACORA y la DEUDA).
**Referencias cruzadas:** B077, B078, B079. H230.

### M79 — `archivar_deuda_cerrada.py` no tiene modo incremental: al cerrar una entrada suelta, el movimiento y su candado se hacen a mano — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: generar_tablero_deuda.py trae el modo cerrar, que muda una deuda a DEUDA_CERRADA.md, agrega su línea al índice y corre un candado. Este cierre y el de M77 son su primer uso.

Encabezado del archivo `deuda/M79.md` al cierre:

- codigo: M79
- titulo: "`archivar_deuda_cerrada.py` no tiene modo incremental: al cerrar una entrada suelta, el movimiento y su candado se hacen a mano"
- estado: abierta
- componente: documentacion
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H232]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** El generador de esta sesión trae el modo para cerrar una deuda con candado. Se migra como archivo y se cierra con ese modo al terminar U3.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M79 — `archivar_deuda_cerrada.py` no tiene modo incremental: al cerrar una entrada suelta, el movimiento y su candado se hacen a mano

**Componente:** documentación (`scripts/auxiliares/archivar_deuda_cerrada.py`, `DEUDA_TECNICA.md`, `DEUDA_CERRADA.md`).
**Origen / fuente del diagnóstico:** H232, al proponer el texto del skill `cierre-sesion-corpus`. El script 0.1 se hizo para la mudanza de H232: lee un inventario que describe un archivo concreto (por sha256 de cada ítem) y se niega a correr si el archivo cambió. El candado prueba esa mudanza y no sirve para una entrada que se cierre después.
**Diagnóstico / evidencia:** desde H232 el cierre de un bug exige mudar la entrada entera a `DEUDA_CERRADA.md` y agregar su línea al Índice de deuda cerrada. El skill de cierre solo puede decir "comprobar con `git diff`", que no demuestra que no se perdió texto ni que el índice lleva a la entrada.
**Estado de verificación:** `confirmado_caso_testigo` (lectura del script 0.1 y del texto del skill en H232).
**Diseño propuesto:** un modo `cerrar CODIGO[@LINEA] --sesion HNNN` que (1) mude la entrada identificada por código y línea (B077 y B078 están duplicados) con el mismo criterio de cadena de bytes, (2) agregue su línea al índice y la entrada al final de las entradas de `DEUDA_CERRADA.md`, y (3) corra el candado sobre el par antes y después (mismo sha256 de la entrada, multiconjunto de líneas conservado salvo la línea del índice, el índice resuelve a un único título). Debería tomar el estado anterior del archivo desde git y no desde un inventario. Para el resumen del encabezado que se reemplaza (convención "reemplazar, no encadenar"), un modo equivalente que lo agregue al comienzo de la sección de resúmenes de `DEUDA_CERRADA.md` con su línea en el índice.
**Validador propuesto:** las pruebas por alteración que se hicieron en H232 (un byte, una línea del archivo vivo, una línea del índice) sobre una copia, y una corrida real sobre el próximo cierre.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** skill `cierre-sesion-corpus` (texto de H232), B200 (se abrió en el mismo ciclo). H232.

### B016 — `RE_APERTURA` variante "partido en dos líneas" — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: El único caso confirmado, 343_p646, se publica en v45.0 con la apertura detectada (apertura_tipo fallo), 5 jueces y status ok. La variante nunca se cuantificó en otros tomos. Decisión del operador, H233.

Encabezado del archivo `deuda/B016.md` al cierre:

- codigo: B016
- titulo: "`RE_APERTURA` variante \"partido en dos líneas\""
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: []
- decision_pendiente:
- sin_verificar_desde: "registro (05/2026)"
- alias: []

> **Triage H233.** Un solo caso confirmado (343_p646); nunca cuantificado en otros tomos. **Control sobre el código o los datos (v45.0).** 343_p646 hoy tiene apertura detectada (apertura_tipo fallo), 5 jueces y status ok. **Candidata a cierre.** El único testigo está curado.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B016 — `RE_APERTURA` variante "partido en dos líneas"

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

### B038 — `fallo_cruza_archivos` produce bloques gigantescos (residual) — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: En v45.0 hay 27 filas fallo_cruza_archivos, todas fallos con firma. Ninguna supera el percentil 99 de word_count de los fallos (15.280) y la mayor tiene 11.731 palabras, contra las 105.559 del registro. Los bloques gigantes que describía la entrada ya no existen. Decisión del operador, H233.

Encabezado del archivo `deuda/B038.md` al cierre:

- codigo: B038
- titulo: "`fallo_cruza_archivos` produce bloques gigantescos (residual)"
- estado: abierta
- componente: cruzador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: []
- decision_pendiente:
- sin_verificar_desde: "registro (05/2026)"
- alias: []

> **Triage H233.** Documentado en el PIPELINE viejo; dependía de la etapa 3. **Control sobre el código o los datos (v45.0).** 27 filas fallo_cruza_archivos en v45.0, con word_count máximo 11.731 (el registro hablaba de 105.559). **Candidata a cierre.** Los bloques gigantes ya no aparecen.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B038 — `fallo_cruza_archivos` produce bloques gigantescos (residual)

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

### B125 — t345: `por_ello_text` vacío en CSV donde la reconstrucción SÍ extrae dispositivo — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: De los 15 casos quedaban 3 con por_ello_text vacío (H230) y los tres son sumario_con_link. 345_p400 y 345_p1170 se leyeron en el tomo en H233: el bloque termina en la nota con el link a sj.csjn.gov.ar, así que el campo vacío es lo correcto. 345_p204 es de B192 (fallos impresos que el catálogo no indexa). Decisión del operador, H233.

Encabezado del archivo `deuda/B125.md` al cierre:

- codigo: B125
- titulo: "t345: `por_ello_text` vacío en CSV donde la reconstrucción SÍ extrae dispositivo"
- estado: abierta
- componente: parser
- variables: [por_ello_text]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "3 de los 15 casos siguen con por_ello_text vacío, hoy clasificados sumario_con_link"
- magnitud_parser: v45.0
- magnitud_sesion: H230
- sesiones: [H113, H128, H230]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Causa nunca verificada; H230 re-midió. **Candidata a cierre.** Los 3 que quedan ya no son fallos.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B125 — t345: `por_ello_text` vacío en CSV donde la reconstrucción SÍ extrae dispositivo

**Componente:** sidecar `csjn_casos_textos.csv` (poblado de `por_ello_text`) — o `linea_inicio`/`linea_fin_real` de `csjn_casos.csv` para t345 (causa no determinada).
**Origen / fuente del diagnóstico:** H128 (gate G1 de `variantes_dispositivo.py`: 37 mismatch reconstrucción-vs-CSV, de los cuales **15 son de t345** con CSV vacío y reconstrucción no-vacía).
**Diagnóstico / evidencia:** `confirmado_cuantificado` — 15 casos de t345 (345_p157, p187, p204, p244, p251, p338, p384, p386, p400, p605, p716, p849, p1170, p1233, p1309) donde `por_ello_text` en el CSV está VACÍO pero la reconstrucción del diagnóstico (mismas funciones del parser, mismas líneas del `.md`) extrae un dispositivo real ("Por ello, se suspende el trámite…", "Por ello, se hace lugar a la queja…", etc.). `hipotesis_no_verificada` para la causa: no determinado si es (a) poblado del sidecar que perdió esos casos, (b) `li`/`lfr` del CSV mal apuntados para t345, o (c) el bloque real en producción difiere. NO afirmar causa sin diagnóstico.
**Estado de verificación:** `confirmado_cuantificado` (la discrepancia en H128; H230, v45.0: de los 15 siguen vacíos 3, 345_p204, 345_p400 y 345_p1170, hoy `sumario_con_link` y no fallos), `hipotesis_no_verificada` (la causa).
**Validador propuesto:** comparar para los 15 el `li`/`lfr` del CSV vs el rango real en el `.md`; correr el parser aislado sobre esos bloques y ver si `por_ello_text` sale vacío en producción. Si el parser los extrae pero el CSV no los tiene → bug de escritura del sidecar.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B124 (mismo frente dispositivo, lo destapa el gate), H113 (creación del sidecar `csjn_casos_textos`), H128. Sin ID histórico.

### M06 — Verificación de la gramática del epílogo sobre el corpus completo — CERRADO H233

Cerrada en H233 con `generar_tablero_deuda.py cerrar`. Motivo: Pedía verificar la gramática del epílogo en todo el corpus antes de darle epílogo al auditor. Desde H154 extraer_epilogos.py corre sobre todo el corpus (29.500 filas en csjn_casos_epilogo.csv en v45.0). Lo que falta es que el auditor tenga el tipo epílogo, y eso es B047. Decisión del operador, H233.

Encabezado del archivo `deuda/M06.md` al cierre:

- codigo: M06
- titulo: "Verificación de la gramática del epílogo sobre el corpus completo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H025, H026]
- decision_pendiente:
- sin_verificar_desde: H062
- alias: []

> **Triage H233.** Pedía verificar la gramática del epílogo en todo el corpus antes de darle epílogo al auditor (B047). **Control sobre el código o los datos (v45.0).** Desde H154 extraer_epilogos corre sobre todo el corpus (29.500 filas en csjn_casos_epilogo.csv). **Candidata a cierre.** La verificación corpus-wide la cubre el extractor de epílogos.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M06 — Verificación de la gramática del epílogo sobre el corpus completo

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

### M72 — El validador de posiciones contra sjconsulta compara 16 fallos contra dos sentencias de SJ que comparten página y no empareja apellidos con guion — CERRADO H235

Cerrada en H235 con `generar_tablero_deuda.py cerrar`. Motivo: las dos reglas del cruce (decisión D6 a) implementadas en cruce_sjconsulta.py v0.5, kappa_sjconsulta.py v0.2 y kappa_sjconsulta_posiciones.py v0.2 (PR #11); medido en el disco del operador sobre la v45.0, salen los 16 fallos con dos sentencias de SJ en la página y García Mansilla coincide en sus 4 posiciones.

Encabezado del archivo `deuda/M72.md` al cierre:

- codigo: M72
- titulo: "El validador de posiciones contra sjconsulta compara 16 fallos contra dos sentencias de SJ que comparten página y no empareja apellidos con guion"
- estado: abierta
- componente: validacion
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "16 fallos"
- magnitud_parser:
- magnitud_sesion: H230
- sesiones: [H230, H235]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H230).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M72 — El validador de posiciones contra sjconsulta compara 16 fallos contra dos sentencias de SJ que comparten página y no empareja apellidos con guion

**Componente:** validación (`scripts/validacion/kappa_sjconsulta.py`). Es del validador, no del pipeline.
**Origen / fuente del diagnóstico:** H230 (re-corrida de la validación contra sjconsulta sobre la v45.0, sobre el disco del operador).
**Diagnóstico / evidencia:** con la v45.0, `kappa_sjconsulta.py` compara 16 fallos contra dos sentencias distintas de SJ que comparten página, y no reconoce a García Mansilla porque SJ lo escribe con guion. CODEBOOK §9.1 dice que los casos de más de una sentencia por página se excluyen, y el script no lo hace.
**Estado de verificación:** `confirmado_cuantificado` (H230, sobre el disco del operador).
**Estado del fix:** aplicado en H235 (abajo). Hasta H235 no estaba diseñado y esperaba la decisión D6 (dos reglas del cruce).
**H235 (decisión del operador D6 a en las dos reglas):** implementado en la rama `h235-sjconsulta-reglas-cruce` (PR #11). `cruce_sjconsulta.py` v0.5 suma `norm_juez` (guion, raya y semirraya como espacio, solo para nombres de jueces; `norm` no cambia) y `colisiones_pagina` (la definición de `unir_sjconsulta.py`); `kappa_sjconsulta.py` v0.2 y `kappa_sjconsulta_posiciones.py` v0.2 dejan afuera las páginas con más de un fallo de SJ. Medido en el disco del operador: salen 16 fallos (21 entradas del corpus), García Mansilla se compara en 348_p83, 348_p113, 348_p179 y 348_p189 y coincide en las 4; desaparecen los 2 desacuerdos y las 3 diferencias de panel fabricadas. Disposición, vía y queja no cambian (no importan el cruce). PR #11 mergeado en `main` (H235), con las tablas regeneradas por el operador en su disco y `check_documentacion.py` en CLEAN.
**Referencias cruzadas:** M69, M66, B194. H230.

### B199 — `detectar_paginas.py` sin el catálogo pierde 44 encabezados de página y sale con código 0 — CERRADO H236

Cerrada en H236 con `generar_tablero_deuda.py cerrar`. Motivo: detectar_paginas.py v1.02: sin catálogo sale con error y no escribe nada (D7); con catálogo, salida byte a byte igual a v1.01

Encabezado del archivo `deuda/B199.md` al cierre:

- codigo: B199
- titulo: "`detectar_paginas.py` sin el catálogo pierde 44 encabezados de página y sale con código 0"
- estado: abierta
- componente: mapa
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "46.936 filas en lugar de 46.980"
- magnitud_parser:
- magnitud_sesion: H230
- sesiones: [H230, H236]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H230).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B199 — `detectar_paginas.py` sin el catálogo pierde 44 encabezados de página y sale con código 0

**Componente:** `scripts/pipeline/detectar_paginas.py`.
**Origen / fuente del diagnóstico:** H230 (auditoría de solo lectura, replicabilidad desde clon limpio).
**Causa raíz:** el script infiere con el catálogo 44 encabezados de página que abren una sección (B116). Sin catálogo no los infiere y no avisa.
**Diagnóstico / evidencia:** corrido sin el catálogo, el mapa sale con 46.936 filas en lugar de 46.980 y el script termina con código 0. `MAPA.md` marca el catálogo como opcional, y CODEBOOK §12 y el README de Dataverse listan el mapa antes que el catálogo.
**Estado de verificación:** `confirmado_cuantificado` (H230, clon limpio).
**Validador propuesto:** que el script avise o falle cuando falta el catálogo, o que el orquestador compare la cantidad de filas del mapa.
**Estado del fix:** aplicado en H236 (`detectar_paginas.py` v1.02, decisión D7 del operador: que falle). Si la ruta del catálogo no existe o el archivo no trae filas, el script sale con código 1, explica el orden y no escribe ningún archivo. Validación H236: con catálogo, `mapa_paginas.csv`, sus cinco archivos hermanos y la salida de consola salen byte a byte iguales a los de v1.01 (46.980 filas); sin catálogo, con catálogo vacío y desde la raíz sin tercer argumento, código 1 y cero archivos escritos. `MAPA.md`, CODEBOOK §12 y `scripts/pipeline/README.md` dejan de marcar el catálogo como opcional.
**Referencias cruzadas:** B116, M73. H230.

### M73 — Las tres etapas iniciales no corren desde la raíz con las rutas por defecto y ningún documento dice qué versión de Python ni qué librerías hacen falta — CERRADO H236

Cerrada en H236 con `generar_tablero_deuda.py cerrar`. Motivo: comandos exactos de las nueve etapas en los dos README, requirements.txt y dos pruebas de aceptación con los diez CSV idénticos (D7, opción a)

Encabezado del archivo `deuda/M73.md` al cierre:

- codigo: M73
- titulo: "Las tres etapas iniciales no corren desde la raíz con las rutas por defecto y ningún documento dice qué versión de Python ni qué librerías hacen falta"
- estado: abierta
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H230, H236]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H230).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M73 — Las tres etapas iniciales no corren desde la raíz con las rutas por defecto y ningún documento dice qué versión de Python ni qué librerías hacen falta

**Componente:** replicabilidad (`construir_catalogo.py`, `detectar_paginas.py`, `cruzar_catalogo_y_mapa.py`, README de Dataverse, `MAPA.md`).
**Origen / fuente del diagnóstico:** H230 (auditoría de solo lectura, clon limpio).
**Diagnóstico / evidencia:** las tres etapas upstream fallan desde la raíz del repo sin argumentos (`construir_catalogo.py` llamado así sale con error). Las instrucciones de reproducción del README de Dataverse no corren como están. Ningún documento dice la versión de Python ni que hace falta pandas. La evidencia de H230 corrió con Python 3.13.18 y pandas 3.0.5.
**Estado de verificación:** `confirmado_cuantificado` (H230, clon limpio).
**Estado del fix:** aplicado en H236 (decisión D7 del operador, opción a). `README.md` (“Cómo reproducir el dataset”) y `_meta/dataverse/README.md` (“Reproducing the dataset”) traen el comando exacto de las nueve etapas, todos desde la raíz, y una comprobación de los diez CSV contra el sello; `requirements.txt` en la raíz (pandas para la cadena) viaja al paquete como `dataverse/requirements.txt`. Las rutas por defecto de las tres etapas iniciales no se tocaron (siguen relativas a `scripts/pipeline/`): por D7 a, lo que se arregla es el texto. Validación H236, dos pruebas de aceptación corriendo tal cual los comandos del texto publicado, en un entorno de Python vacío (3.13.18, pandas 3.1.2 instalado por el paso 1): clon limpio con el README del repo y paquete de Dataverse armado con `preparar_bundle_dataverse.py` en una copia descartable; en las dos, los diez CSV con el mismo sha256 que los del repo.
**Referencias cruzadas:** B199, M70. H230.

### M70 — El manifest sella los `.md` del corpus, `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv` con fin de línea de Windows y el repo los guarda con fin de línea Unix — CERRADO H237

Cerrada en H237 con `generar_tablero_deuda.py cerrar`. Motivo: las tres etapas iniciales escriben con fin de línea Unix, el generador se niega a sellar un archivo con fin de línea de Windows y el operador convirtió su disco y volvió a sellar; en un clon limpio de Linux y en el paquete de Dataverse --verify da [CLEAN] 65 (D1, opción b con candado)

Encabezado del archivo `deuda/M70.md` al cierre:

- codigo: M70
- titulo: "El manifest sella los `.md` del corpus, `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv` con fin de línea de Windows y el repo los guarda con fin de línea Unix"
- estado: abierta
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H170, H228, H230, H236, H237]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H228); el sello no cierra en un clon.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M70 — El manifest sella los `.md` del corpus, `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv` con fin de línea de Windows y el repo los guarda con fin de línea Unix

**Componente:** procedencia (`generar_manifiesto.py`, `gate_manifiesto.py`).
**Origen / fuente del diagnóstico:** H228, al verificar en el clon el re-sello que hizo el operador.
**Causa raíz:** el operador sella en Windows, donde los `.md` del corpus están en disco con CRLF, y `.gitattributes` (`*.md text eol=lf`) hace que el repo y cualquier clon en Linux o Mac los tengan con LF. El manifest guarda el sha256 de los bytes del disco del operador.
**Diagnóstico / evidencia:** en el clon (commit `ad722da`), `gate_manifiesto.py --verify` da [FAIL] con "sha256 no coincide" en los `.md` del corpus, y [CLEAN] en el disco del operador sobre el mismo commit. Testigo `LibroVol329.1.md`: manifest `63afbbf246b9`, archivo del clon `403d34538103`, y el mismo archivo con `\n` reemplazado por `\r\n` da `63afbbf246b9`. La diferencia es solo de fin de línea. No afecta los datos: el parser abre el corpus en modo texto y los 5 CSV salen iguales por sha en el clon y en el disco del operador (E0 de H228). Preexistente, igual en `fbba5b7`. H230: son los 46 `.md` más `catalogo.csv`, `secciones_indices.csv` y `fallos_localizados.csv`; en un clon limpio `generar_manifiesto.py --verify` sale con error y 50 diferencias (esos 49 archivos más el digest del corpus), y cada uno coincide con el manifest solo con fin de línea de Windows. `mapa_paginas.csv`, los 10 outputs del parser y los vocabularios coinciden con LF. H236: las tres etapas iniciales escriben con fin de línea de Windows también en Linux (`catalogo.csv`, `secciones_indices.csv`, `mapa_paginas.csv`, `fallos_localizados.csv` y sus archivos hermanos, con CR en todas las líneas); regenerados en un clon, su contenido es idéntico al del repo y `git status` los muestra como modificados. Los dos README lo dicen y comprueban la reproducción solo sobre los diez CSV. H237, vuelto a medir sobre `7d1ba63`: en un clon limpio coinciden 16 de 65 huellas y 16 de 65 tamaños (`--verify` no compara tamaños), ninguno de los 65 archivos trae fin de línea de Windows, y con los 49 pasados a fin de línea de Windows coinciden 65 de 65 (simulación del disco del operador, que nadie vio).
**Estado de verificación:** `confirmado_cuantificado` desde H230 (50 diferencias en un clon limpio de Linux, probadas archivo por archivo con fin de línea de Windows; en el disco del operador `--verify` da [CLEAN] 65).
**Por qué importa:** quien replique desde el repo o desde Dataverse fuera de Windows va a ver el `--verify` en [FAIL] sobre el corpus aunque sus archivos sean los correctos. Hay que decidir también con qué fin de línea se publican los `.md` en Dataverse. H230: en un clon, `correr_pipeline.py` ve fallar el `--verify`, vuelve a sellar y termina en [CLEAN] 65 con salida 0, así que el sello publicado se pisa. El campo de commit del manifest apunta siempre al commit anterior y `dirty` es verdadero en los últimos ocho manifests.
**Validador propuesto:** correr `--verify` en un clon limpio de Linux como parte del cierre. H237: es la prueba de aceptación 1 (clon limpio del `main` final, [CLEAN] 65 contra el sello hecho en el disco del operador y 65 tamaños iguales), y cierra esta deuda.
**Estado del fix:** aplicado en H237 (decisión D1, opción b con candado). Las tres etapas iniciales escriben con fin de línea Unix (`construir_catalogo.py` 1.05, `detectar_paginas.py` 1.03, `cruzar_catalogo_y_mapa.py` 1.1), `generar_manifiesto.py` 1.10 se niega a sellar un archivo con fin de línea de Windows, `correr_pipeline.py` 1.3 no sella en la corrida normal (D2) y `scripts/auxiliares/normalizar_fin_de_linea.py` convierte el disco. El operador convirtió su disco (53 archivos, cada uno con la misma huella antes y después e igual al repo), corrió ahí las tres etapas iniciales con `git status` sin cambios, y volvió a sellar; el sello está en `main` (`ea36287`). Validación H237 contra ese sello: clon limpio de Linux, `--verify` [CLEAN] 65 y 65 de 65 tamaños iguales (antes coincidían 16 de 65); paquete de Dataverse sin regenerar nada, [CLEAN] 65; clon limpio con los pasos 2 a 10 del README, `git status` con 0 archivos modificados y el orquestador en [CLEAN] con código 0, sin volver a sellar; candado probado con una marca de Windows en cada una de las cuatro secciones del manifest.
**Referencias cruzadas:** R3 y E2 de la auditoría REE H170 (CRLF en writers upstream), M42. H228.

### M36 — Frontera del harness de regresión: los derivers no tienen golden — CERRADO H238

Cerrada en H238 con `generar_tablero_deuda.py cerrar`. Motivo: el golden de check_regresion.py 2.0 cubre los diez CSV (D19, opción a); el operador generó el golden de los cinco derivers con --regolden y el control da [CLEAN] en los diez en su disco y en un clon limpio de Linux

Encabezado del archivo `deuda/M36.md` al cierre:

- codigo: M36
- titulo: "Frontera del harness de regresión: los derivers no tienen golden"
- estado: en_validacion
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "5 de los 10 CSV canónicos sin golden (los cinco de los derivers, 3,5 MB)"
- magnitud_parser: v45.0
- magnitud_sesion: H238
- sesiones: [H166, H230, H238]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Según el tablero viejo, los derivers no tienen golden; H230 lo confirma.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M36 — Frontera del harness de regresión: los derivers no tienen golden

**Componente:** `scripts/tests/check_regresion.py` (harness de regresión del parser).
**Origen / fuente del diagnóstico:** H166 (instalación de los gates de cierre; lectura del golden existente).
**Causa raíz:** el golden de `check_regresion.py` cubre SOLO los **5 CSV que emite `parser.py`** (`csjn_casos`, `_textos`, `_votos`, `_zonas`, `_editorial`). Los **5 outputs de los derivers corren SIN red**: `csjn_casos_epilogo`, `csjn_casos_partes` (M29/M32), `csjn_casos_normas` (M59), `csjn_casos_materia` y `csjn_casos_recursos` (H238, lista vuelta a medir sobre `db28bd5`, parser v45.0; la lista de H166 traía `csjn_editorial_indice_partes`, dado de baja en M35, y no traía normas, que es posterior). Un cambio en cualquier deriver no lo agarra ninguna regresión congelada — la disciplina de byte-identidad que protege al parser no existe para la capa de derivación.
**Diagnóstico / evidencia:** verificado leyendo el script en H166 — `--make-golden` y la comparación operan sobre los 5 del parser; ningún deriver está en el set. (Cada bump de `derivar_partes` se validó a mano corriendo el script real end-to-end — verificación ad-hoc por sesión, no harness.)
**Estado de verificación:** `confirmado_cuantificado` (cobertura 5/10 outputs). H238, sobre `db28bd5`: el sello de H237 ya frenaba un cambio de deriver con código 4, porque el manifest guarda la huella de los diez CSV y la corrida normal dejó de sellar; lo que faltaba era el diff celda por celda (el código 4 nombra el archivo, no las celdas) y el caso de un ciclo que cambia a la vez el parser y un deriver, en el que `--consciente` mostraba solo el diff del parser y `--regolden` sellaba los diez.
**Validador propuesto:** extender el golden a los outputs de derivers (requiere fijar la invocación canónica de cada deriver + sus inputs, ya mapeada en `MAPA.md`). Decisión D19, tomada en H238: opción a, un solo golden de diez CSV en `check_regresion.py`, sin runner aparte (M24 sigue diferida).
**Estado del fix:** aplicado y validado en H238 (`check_regresion.py` 2.0 y `correr_pipeline.py` 1.4; golden de diez CSV en `main`). El control corre el parser y los cinco derivers en una carpeta temporal, con los comandos que toma de `correr_pipeline.etapas_cadena()`, y compara los diez CSV contra el golden; el invariante golden == producción y `--regolden` alcanzan a los diez; un CSV que falta en el golden es una falla (antes se salteaba). Medido en un clon de Linux: los derivers a una carpeta temporal tardan 16,7 s y salen 10 de 10 iguales a los publicados. Demostrado en una copia de trabajo (BITACORA H238-04): una etiqueta cambiada en `derivar_materia.py` y un renglón cambiado en `_meta/vocab_materia/vocab_keywords.csv` frenan la cadena con el diff de `csjn_casos_materia.csv` a la vista (código 1, y 3 con `--consciente`); revertidos, la cadena vuelve a [CLEAN] en los diez. Validación (BITACORA H238-07): el operador corrió `--regolden` en su disco (Windows, Python 3.14) después del merge; los cinco CSV de los derivers quedaron en el golden con los sha256 vigentes (epílogo `a52eaa608fe5`, partes `8e06125a0710`, normas `f432251cdc37`, materia `6bffc214c8f6`, recursos `80a2dff6fa1d`), golden == producción 10 de 10, manifest `[CLEAN] 65` sin volver a sellar; la corrida normal siguiente dio `[CLEAN]` en los diez con código 0, en ese disco y en un clon limpio de Linux sobre el `main` con el golden commiteado. Las pruebas de falla (etiqueta, vocabulario y columna nueva) se corrieron solo en Linux. Histórico H230: sin aplicar, agravado por el re-sello automático de `correr_pipeline.py`, que H237 quitó (v1.3).
**Referencias cruzadas:** **M24** (runner general — superconjunto natural), M14 (manifiesto: sella los 10 outputs por hash pero NO compara contenido), `MAPA.md`. H166. Sin ID histórico.

### M74 — `extraer_caso.py` está citado como herramienta de verificación en tres documentos y git lo ignora — CERRADO H239

Cerrada en H239 con `generar_tablero_deuda.py cerrar`. Motivo: D8 tomada en H231, opción a: extraer_caso.py versionado (registrada en H239)

Encabezado del archivo `deuda/M74.md` al cierre:

- codigo: M74
- titulo: "`extraer_caso.py` está citado como herramienta de verificación en tres documentos y git lo ignora"
- estado: abierta
- componente: documentacion
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H230, H231, H239]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H230).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M74 — `extraer_caso.py` está citado como herramienta de verificación en tres documentos y git lo ignora

**Componente:** documentación y control de versiones (`.gitignore`, `scripts/diagnostico/extraer_caso.py`).
**Origen / fuente del diagnóstico:** H230.
**Diagnóstico / evidencia:** `.gitignore` línea 42 (`scripts/diagnostico/*`) ignora `scripts/diagnostico/extraer_caso.py`, y tres documentos mandan a verificar con ese script (ver el informe H230). Un tercero que replique no lo tiene. `auditar_fallo.py`, en cambio, está versionado.
**Estado de verificación:** `confirmado_cuantificado` (H230; la línea del `.gitignore` se reprodujo con `git check-ignore`).
**Estado del fix:** aplicado en H231 (D8, opción a). El commit "H231: herramientas — extraer_caso.py versionado" agrega `!scripts/diagnostico/extraer_caso.py` al `.gitignore` y versiona el script. Verificado en H239: `git ls-files scripts/diagnostico/extraer_caso.py` lo lista en `main` (commit 9ca4882). El cierre de H231 no actualizó esta entrada; se cierra en H239.
**Referencias cruzadas:** M73. H230.

### M51 — Orquestador: exclusiones de corpus-drift como DATO (`_meta/corpus_exclusiones.csv`) — DESCARTADO H239

Cerrada en H239 con `generar_tablero_deuda.py cerrar`. Motivo: Descartada: H231 pasó el corpus-drift a alerta y el operador descartó la lista de exclusiones como dato; D9 tomada por la opción a (H239)

Encabezado del archivo `deuda/M51.md` al cierre:

- codigo: M51
- titulo: "Orquestador: exclusiones de corpus-drift como DATO (`_meta/corpus_exclusiones.csv`)"
- estado: abierta
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "si"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H192, H210, H211]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** H231: el aviso de tomos faltantes pasó de frenar a alertar; las exclusiones como dato siguen pendientes.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M51 — Orquestador: exclusiones de corpus-drift como DATO (`_meta/corpus_exclusiones.csv`)

**Origen:** H192 (decisión de Guillermo: el gate de corpus-drift obliga `--ignorar-corpus-drift` en CADA corrida por la exclusión YA documentada de 335/336 — mala ergonomía que normaliza el bypass: el día que aparezca un quinto `.md` inesperado, pasa desapercibido dentro del mismo flag).
**Diseño candidato (patrón dato-curado M46):** `_meta/corpus_exclusiones.csv` (archivo, motivo, referencia B098/B099) consultado por el pre-flight: `.md` fuera del universo `source_file` Y fuera de la lista → ABORT como hoy; en la lista → `[INFO] N exclusiones declaradas` y sigue sin flag. Auto-limpieza: tomo desparqueado que entra a `source_file` pero sigue listado → aviso de fila stale. El flag queda solo para drift genuinamente excepcional.
**Estado del fix:** descartado en H239. La molestia que la originó (el ABORT por corpus-drift en cada corrida) la resolvió H231, que pasó el drift a alerta. En H231 el operador además descartó dejar la lista de exclusiones en un archivo de datos, y en H239 tomó D9 por la opción a (dejarlo como está). No diseñado en detalle (entrada de diseño). Tocarlo implica `correr_pipeline.py` v1.x + posiblemente `generar_manifiesto` (que ya conoce la exclusión) — leer ambos gates antes.
**Referencias cruzadas:** M42 (orquestador), M46 (patrón dato-curado), B098/B099 (335/336 parqueados). H192, H210.

**Constancia H211 (tercera evidencia):** los ciclos de M58 (paso 1 y paso 2, tres corridas del orquestador) volvieron a pagar el ABORT + relanzamiento con `--ignorar-corpus-drift` por los mismos 4 `.md` de 335/336 — verificados idénticos cada vez. El costo ya es rutina; la entrada sigue esperando su unidad chica.

**Constancia H210 (segunda evidencia de ergonomía):** el ciclo `--consciente` de M49 ABORTÓ por corpus-drift en la primera corrida; se verificó el drift (exactamente los 4 `.md` de 335/336, nada nuevo) y se relanzó con `--ignorar-corpus-drift`. El costo se pagó de nuevo — aunque esta vez el freno forzó la verificación explícita antes de declarar la exclusión, que es exactamente el comportamiento que esta entrada quiere hacer BARATO (lista declarada → [INFO] y sigue).

### B208 — El parser saltea un tomo que falla y escribe un dataset parcial con código de salida 0 — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: Arreglado en parser v47.1 (H244-15): un tomo que falta, está vacío o falla frena antes de escribir ningún CSV

Encabezado del archivo `deuda/B208.md` al cierre:

- codigo: B208
- titulo: "El parser saltea un tomo que falla y escribe un dataset parcial con código de salida 0"
- estado: "diseñada"
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "0 tomos salteados en la corrida v47.0 (riesgo, no error actual)"
- magnitud_parser: v47.0
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B208 — El parser no frena cuando falla un tomo

**Origen:** H244-13, verificación de una auditoría externa del repo que trajo el operador.
**Causa raíz:** en el `main` de `parser.py`, el bucle sobre los tomos tiene tres salidas que siguen de largo. Si el `.md` no está en el corpus imprime "ARCHIVO NO ENCONTRADO en corpus, salteado". Si tiene menos de 200 bytes imprime "[VACÍO/incompleto, salteado]". Si `procesar_archivo` lanza una excepción imprime el traceback y hace `continue`. En los tres casos escribe los cinco CSV sin ese tomo y sale con código 0.
**Efecto:** en la cadena del operador lo frena `check_regresion.py`, porque los CSV no coinciden con el golden. Quien reproduzca el dataset desde el paquete de Dataverse corre el parser suelto y solo lo ve en el paso 11, al comparar los sha256.
**Estado de verificación:** `confirmado_mecanismo` (H244). En la corrida de la v47.0 no se saltea ningún tomo. Lo de las tres salidas se leyó en el código de main y no se corrió contra un corpus incompleto.
**Estado del fix:** diseñado y probado en el clon de trabajo (H244-13), sin aplicar. Los tres casos frenan con `sys.exit` y un mensaje que nombra el tomo, antes de escribir ningún CSV. Con el corpus completo, los diez CSV salen byte por byte iguales. Con el corpus sin `LibroVol329.1.md` sale con código 1 y no escribe nada. No se aplicó porque obliga a subir el parser a 47.1. El candado de documentación pide entonces cambiar o declarar como históricas unas 35 menciones de la v47.0, entre ellas las del README de Dataverse de la V6. Va con el próximo cambio del parser, cuando la versión se mueve de todas formas.
**Referencias cruzadas:** M75 (los tests que no cargan), M70 (sello y fin de línea). H244.

**Arreglo aplicado (parser v47.1, H244-15, OK del operador):** el diseño de H244-13, sin cambios. Los tres casos frenan con `sys.exit` y un mensaje que nombra el tomo, antes de escribir ningún CSV. Probado otra vez sobre la v47.1: con el corpus sin `LibroVol329.1.md` sale con código 1 y no escribe nada. Con el corpus completo no cambia ningún dato (los diez CSV de la v47.1 son iguales al brazo B del PoC de B209, que no tenía este cambio).

### B209 — El inicio del fallo se ancla después de su propia apertura cuando la carátula impresa no coincide con el índice — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: Arreglado en parser v47.1 (H244-15): los 4 casos recuperan la apertura; el residual de la fecha 1º pasa a B034

Encabezado del archivo `deuda/B209.md` al cierre:

- codigo: B209
- titulo: "El inicio del fallo se ancla después de su propia apertura cuando la carátula impresa no coincide con el índice"
- estado: abierta
- componente: parser
- variables: [date, apertura_tipo, case_name_cuerpo, word_count, linea_inicio]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "4 fallos sin fecha ni apertura (330_p69, 329_p4862, 331_p1592, 334_p1193); 330_p69 pierde además el comienzo del considerando"
- magnitud_parser: v47.0
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B209 — El inicio se ancla después de la apertura del propio fallo

**Origen:** H244-15. Auditoría del operador con el explorador sobre 330_p69 (Lale Demoz c/ Galdeano), que salió con la fecha vacía y el inicio en mitad del considerando.
**Lectura en el tomo:** en `LibroVol330.1.md` (las líneas del parser cuentan desde 0, así que en un editor son una más), 330_p64 termina en la 2410 con "tancia en lo Civil Nº 91." y no pierde nada. De la 2411 a la 2428 están la carátula de 330_p69 ("EDITH HILDA LALE DEMOZ Y OTRA V. JOSE MIGUEL GALEANO"), el sumario, "FALLO DE LA CORTE SUPREMA", la fecha (13 de febrero de 2007), "Autos y Vistos; Considerando:" y el comienzo del considerando. El parser arranca el fallo en la 2429, en "y otra c/ Galdeano, José Miguel” –en la que se discute...", que es la cita de la otra causa dentro del considerando.
**Causa raíz:** `refinar_inicio_por_titulo` busca el token del índice ("Galdeano") en las primeras 50 líneas del bloque. La carátula impresa dice GALEANO, así que no coincide. La primera línea con "Galdeano" es la del considerando, y pasa la guarda D1 (B147) porque tiene el conector " c/ ". El parser corta todo lo anterior y con eso pierde la apertura y la fecha. En los otros tres casos el token o el nombre completo tampoco coincide con la carátula impresa y el ancla cae en la línea "Vistos los autos", después de la fecha. En 329_p4862 el índice dice "INPS" y la carátula "I.N.P.S" (ancla `vistos`). En 334_p1193 el índice dice "(TF 15806-I)" y la carátula "(TF 15.806-I)" (ancla `vistos`). En 331_p1592 la carátula impresa ("M. de los A. D. c/ I.N.S.S.J.P. y/o E.N.", línea 22495 de `LibroVol331.2.md`) quedó como última línea del caso anterior, 331_p1583, y el nombre completo del índice ("D., M. de los A.", token corto, Pista 5b) coincide después en la línea "Vistos los autos".
**Efecto:** los cuatro salen con `date` y `apertura_tipo` vacíos. 330_p69 pierde también las tres primeras líneas del considerando (`word_count` 169). 331_p1583 se lleva una línea de más, la carátula de 331_p1592. En 329_p4862, 331_p1592 y 334_p1193 el `case_name_cuerpo` vacío que registra B174 es consecuencia de esto. La firma, el dispositivo y el `outcome` salen bien en los cuatro.
**Medición (v47.0, solo lectura, en el clon de trabajo):** para cada fallo se miró el hueco entre el `linea_fin_real` del caso anterior del mismo archivo y su `linea_inicio`, y se buscó en el hueco una apertura ("FALLO DE LA CORTE SUPREMA", "Buenos Aires, <fecha>", "Autos y Vistos", "Vistos los autos"). Hay 30 huecos con apertura. Se leyeron los 30.
- 4 son este patrón: 330_p69, 329_p4862, 331_p1592 y 334_p1193.
- 15 son de B207 (el fallo anterior cortado antes de tiempo y clasificado como sumario, con su apertura y su firma en el hueco).
- 3 tienen la carátula partida por el orden de la página en el `.md` (329_p2733, 329_p4815 y 330_p1854). Tienen fecha y les falta la apertura. Es otra forma y queda para leer aparte.
- 1 es la nota al pie de 330_p224 (B161).
- 7 son restos del encabezado de página que el `.md` repite antes de la carátula (331_p2283, 332_p582, 338_p651, 341_p715, 341_p1367, 345_p241 y 348_p287). No pierden nada.
**Estado de verificación:** `confirmado_cuantificado` para los cuatro, leídos en el tomo.
**Arreglo propuesto (H244-15, primera redacción):** después de `refinar_inicio_por_titulo`, si entre el `linea_fin_real` del caso anterior y el ancla queda una apertura de la Corte ("FALLO DE LA CORTE SUPREMA" o "SENTENCIA DE LA CORTE SUPREMA") sin ninguna firma de juez en el medio, retroceder `linea_inicio` a la primera línea con forma de carátula (`_es_caratula_v2`) después de ese fin. En 331_p1592 esa línea es la del sumario, porque la carátula quedó en el caso anterior. Recupera la fecha y la apertura igual, y la línea que se llevó 331_p1583 queda como residual. Es la misma idea que la segunda pasada de B206, con otra condición. La guarda de la firma deja afuera los huecos de B207. Hace falta un PoC antes de implementarlo: flip-set contra main, con los cuatro casos como testigos y los siete de encabezado y los tres de carátula partida como control. Cambia datos, así que obliga a subir el parser.
**PoC (H244-15, fuera de la cadena, brazo A byte por byte igual a main):** la versión 1, sin más guardas que la de la firma, movió 9 casos y dejó mal 3. 330_p5294 se quedaba con el fallo de Jara (B207) y cambiaba de jueces y de `outcome`, 330_p224 (B161) tomaba otro fallo y 329_p2733 perdía la fecha. La versión 2 agrega dos guardas. El ancla de `refinar_inicio_por_titulo` tiene que haber sido `titulo` o `vistos` (no `catalogo`), y la línea de carátula encontrada, o la última línea del caso anterior, tiene que nombrar al caso (un token significativo del índice, o el nombre completo de 8 o más caracteres comparado solo por letras y dígitos). Flip-set de la versión 2: exactamente los 4 casos, 0 fuera, leídos en el tomo.
**Arreglo aplicado (parser v47.1, H244-15, OK del operador):** la versión 2 del PoC, en `procesar_archivo` (`_b209_nuevo_inicio`). Los diez CSV salen byte por byte iguales al brazo B del PoC. Los cuatro recuperan la apertura y el comienzo del fallo. 330_p69 y 329_p4862 recuperan la fecha. 329_p4862, 331_p1592 y 334_p1193 recuperan `case_name_cuerpo` (B174 baja de 6 a 3). 334_p1193 pasa de `contencioso_administrativo` a `tributario` (es IVA y ganancias). 331_p1592 arranca en el último rubro del sumario ("CORTE SUPREMA."), porque su carátula quedó en el caso anterior.
**Residual escindido:** 331_p1592 y 334_p1193 siguen sin fecha porque la escriben "1º de", que `RE_FECHA_EXTRACT` no lee. Pasa a B034 (formatos de fecha), con la medición de H244-15.
**Referencias cruzadas:** B147 (guarda D1 del ancla), B174 (`case_name_cuerpo` vacío de tres de estos casos), B206 (segunda pasada del inicio), B207 (huecos con un fallo entero), B161 (330_p224). H244.

### B164 — 347_p109: bloque con comentario DOCTRINAL parseado como fallo (outcome fabricado de narración) — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser v47.6 (regla C) manda 347_p109, artículo editorial leído en el tomo, a sumario_editorial; el candado b164 frena si la regla reclasifica una entrada que no esté leída.

Encabezado del archivo `deuda/B164.md` al cierre:

- codigo: B164
- titulo: "347_p109: bloque con comentario DOCTRINAL parseado como fallo (outcome fabricado de narración)"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "1 caso (347_p109)"
- magnitud_parser: v47.6
- magnitud_sesion: H244
- sesiones: [H197, H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Sin diseño. **Control sobre el código o los datos (v45.0).** 347_p109 sigue publicado como fallo, sin firma y con outcome revoca.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B164 — 347_p109: bloque con comentario DOCTRINAL parseado como fallo (outcome fabricado de narración)

**Componente:** localización / clase de entrada (no es un problema de anclas: el texto no es un fallo).
**Origen / fuente del diagnóstico:** H197 (lectura del extracto al adjudicar los picks expuestos de B162).
**Causa raíz (leída en 347_p109):** el bloque [4164,4440] contiene texto de análisis doctrinal («En síntesis, podríamos decir, conforme Carrió…»; el único «Por ello» es «Por ello, para la Corte…», narración) — probablemente material editorial del tomo tratado como fallo. El pick actual es «En consecuencia resolvió que no había mérito para revocar…» (narra al a quo) y `outcome=revoca` sale fabricado de esa narración.
**Diagnóstico / evidencia:** `confirmado_caso_testigo` (1 caso leído entero; cardinalidad de la clase SIN medir — ¿hay más bloques doctrinales en los tomos?).
**Validador propuesto:** dimensionar con señales de voz doctrinal («podríamos decir», «conforme <autor>», ausencia de carátula/firma canónicas) antes de diseñar; puede ser clase del catálogo/cruce más que del parser.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** B162 (destape), familia B012/B045 (entradas espurias). H197. Sin ID histórico.

##### H244-24 — Arreglo en parser v47.6 (regla C) y candado b164

**Lectura en el tomo.** 347_p109 es el artículo editorial "Rey c/ Rocha. Sobre el origen de la doctrina de arbitrariedad" (LibroVol347-1.md L4164-4440, base 0). No tiene firma ni apertura de la Corte.
**Regla C (parser v47.6).** En `clasificar_tipo_entrada`, una entrada cuyas zonas no tienen firma ni apertura es `sumario_editorial`. Con v47.6 la regla reclasifica una sola entrada, 347_p109 (fallos 5.726 con las reglas A y B).
**Candado b164 (pedido del operador).** `scripts/validacion/check_b164_editorial.py` v0.1 rearma el bloque de cada `sumario_editorial`, lo zonifica con las funciones del parser y lista los que tienen cuerpo o dispositivo, que son los que entran por la regla C. Frena si alguno no está en `output/validacion/b164_editoriales_leidas.csv` con su lectura, y avisa si uno de la lista deja de entrar. Corre en `correr_candados.py` v0.7. Si una corrida nueva suma una entrada, hay que leerla en el tomo antes de sumarla a la lista.

### B207 — Fallos impresos que el parser corta antes de tiempo y clasifica como sumario — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser v47.6 (regla A) y v47.8 (regla D) devuelven a fallo las 15 entradas medidas, leídas en el tomo; medir_b207 queda con las 3 sumario_con_link de B192.

Encabezado del archivo `deuda/B207.md` al cierre:

- codigo: B207
- titulo: "Fallos impresos que el parser corta antes de tiempo y clasifica como sumario"
- estado: parcial
- componente: parser
- variables: [tipo_entrada, jueces, n_jueces, is_full_bench, outcome, word_count]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "11 entradas sumario_editorial con FALLO DE LA CORTE SUPREMA y firma impresa fuera del bloque (eran 14 y 1 fallo sin firma en v47.0; 4 arregladas en v47.6)"
- magnitud_parser: v47.8
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B207 — Fallo impreso clasificado como sumario

**Origen:** H244, al medir B206 (el problema inverso).
**Diagnóstico:** el detector de fin (`detectar_fin_real`) corta la entrada en uno de sus propios sumarios o antes de la línea "FALLO DE LA CORTE SUPREMA", y el bloque que queda tiene solo sumarios: el clasificador lo da como `sumario_editorial` y el fallo impreso (apertura, considerandos, dispositivo y firma) queda fuera de todo rango o dentro del rango del caso siguiente.
**Medición:** `scripts/validacion/medir_b207.py` v0.1 busca, en las entradas que no son fallo, una línea "FALLO DE LA CORTE SUPREMA" seguida de una firma de juez antes de la apertura del caso siguiente. Con parser v47.0 da 17: 14 `sumario_editorial` (329_p324, 329_p326, 330_p1643, 330_p1759, 330_p5292, 339_p1353, 339_p1380, 340_p232, 340_p538, 340_p793, 341_p892, 344_p325, 344_p1211, 344_p2115) y 3 `sumario_con_link` que son B192 (fallos sin fila en el catálogo). Leídos en el tomo: 329_p324 (fallo del 28/2/2006, LibroVol329.1.md L12163-12208), 344_p325 (fallo del 18/3/2021, LibroVol344-1.md L12956-12969) y 330_p5292 (fallo del 18/12/2007, LibroVol330.4.md L37513-37538, firma en el rango de 330_p5294). Los tres son fallos impresos.
**Constancia H244 (después del regolden v47.0):** 329_p4243 tiene el mismo mecanismo con `tipo_entrada = fallo`. El bloque (LibroVol329.3.md L49431-49444) termina en el encabezado de página que sigue a sus sumarios. Su FALLO DE LA CORTE SUPREMA (L49449, 3/10/2006) y su firma (L49471-49472, cinco jueces) quedan fuera, y la fila sale con `n_jueces = 0`. `medir_b207.py` no la ve porque mira solo las entradas que no son fallo, y `medir_b206.py` la marca como firma huérfana después del bloque.
**Corrección a la BITACORA:** la constancia de H241 que dice que 340_p232, 340_p538 y 340_p793 "no son errores" por ser `sumario_editorial` no se sostiene: en el tomo los tres tienen fallo impreso y firma.
**Efecto:** el universo de fallos pierde hasta 14 fallos impresos, con sus votos, y 329_p4243 queda sin firma.
**Estado del fix:** no diseñado. Leer las 15 antes de diseñar.
**Referencias cruzadas:** B206 (el problema espejo), B192, M66. H244.

##### H244-24 — Arreglo parcial en parser v47.6 (regla A)

**Pedido del operador:** los tres fallos sin firma que quedaban después de B186 (329_p4243, 331_p1468, 347_p109), con PoC antes de implementar.
**Causa leída en 329_p4243.** El título del fallo está fuera de la ventana de 15 líneas de B074, así que `detectar_fin_real` arranca en el comienzo del bloque (LibroVol329.3.md L49409, base 0). La pista 3 toma el segundo sumario ("RECURSO DE QUEJA: Trámite.", L49444) como el comienzo del caso siguiente y corta en L49443. El FALLO DE LA CORTE SUPREMA está en L49449 y la firma en L49471-49472.
**Regla A (parser v47.6).** Si el caso anterior del mismo archivo terminó en una línea igual o posterior a la línea desde la que se busca el fin, la búsqueda arranca en la línea siguiente al fin real del anterior. Así un sumario que el anterior ya cubrió no se toma como comienzo del siguiente.
**Efecto (flip-set igual al PoC).** 329_p4243 recupera fallo y firma (5 jueces, desestima). 329_p324, 329_p326 y 330_p1759 pasan de `sumario_editorial` a fallo con firma, los tres leídos en el tomo. 347_p1376 (`sumario_con_link`) solo cambia su fin, de L7815 a L7819.
**Residuos.** 329_p324 queda con 4 jueces: la firma trae "E, RAÚL ZAFFARONI" (coma del OCR, LibroVol329.1.md L12207) y el parser no lo lee. `medir_b207.py` v0.1 da 14 candidatas con v47.6 (eran 17): 11 `sumario_editorial` (330_p1643, 330_p5292, 339_p1353, 339_p1380, 340_p232, 340_p538, 340_p793, 341_p892, 344_p325, 344_p1211, 344_p2115) y las 3 `sumario_con_link` de B192. En las 11 la regla A no actúa porque el corte no viene de un sumario que el anterior ya cubrió. Siguen sin diseño.

**Constancia H244-25 (parser v47.7).** 329_p324 lee ahora a Zaffaroni: los patrones de jueces se buscan sobre el texto con la coma del OCR después de una inicial cambiada por punto (pedido del operador). Queda con sus cinco firmantes.

##### H244-26 — Arreglo de las 11 que quedaban (parser v47.8, regla D)

**Pedido del operador:** seguir con B207 después de la PR 50, con PoC antes de implementar.
**Lectura en el tomo (base 0).** En las 11 el bloque termina antes del FALLO DE LA CORTE SUPREMA propio. Tres causas:
- 7 cortes en el propio FALLO (pista `marcador_apertura_siguiente`): el fallo empieza en la página que el índice le da al caso siguiente y `detectar_fin_real` toma su FALLO DE LA CORTE como la apertura del siguiente. 339_p1353 (LibroVol339.2.md L15520, firma L15529-15530), 339_p1380 (L16456, firma L16466-16467), 340_p232 (LibroVol340.1.md L8537, firma L8551-8552), 340_p538 (L20340, firma L20349-20350), 340_p793 (L29945, firma L29965-29966), 341_p892 (LibroVol341.2.md L1311, firma L1327-1328), 344_p325 (LibroVol344-1.md L12956, firma L12968-12969).
- 2 cortes en un sumario propio (pista `sumario_siguiente`): 330_p1643 (LibroVol330.2.md, corte en "HONORARIOS: Regulación." L12026; FALLO L12029, firma L12064-12066) y 330_p5292 (LibroVol330.4.md, FALLO L37513, firma L37536-37538).
- 2 cortes en un renglón en mayúsculas del dictamen (pista `sumario_siguiente`): 344_p1211 (LibroVol344-1.md, FALLO L47262, firma L47271-47273, disidencia de Rosenkrantz y Maqueda L47278-47288) y 344_p2115 (LibroVol344-2.md, FALLO L33632, firma L33650-33651).
**Regla D (parser v47.8, `_b207_regla_d`).** Después de las reglas A y B, si la pista fue `sumario_siguiente` o `marcador_apertura_siguiente` y el bloque (desde el comienzo refinado) no tiene una línea FALLO DE LA CORTE SUPREMA, se busca la siguiente hacia adelante y la primera firma de juez después de ella; el fin pasa al final de esa firma. No actúa si la carátula del caso siguiente aparece en el bloque o antes del FALLO. Después de la firma sigue por los votos y disidencias impresos (encabezado reconocido y firma después de su texto).
**PoC.** La primera versión sumaba 348_p53, un `sumario_con_link` cuyo bloque ya contenía la carátula de 348_p54 (LibroVol348-1.md L2073): la guarda de carátula dentro del bloque lo dejó afuera. La segunda cortaba 344_p1211 en el segundo renglón del encabezado de la disidencia; con la firma pedida después del texto, toma la disidencia completa. Versión final: cambian exactamente las 11, ninguna otra entrada, y los diez CSV de la rama son iguales al PoC.
**Efecto.** Las 11 pasan de `sumario_editorial` a fallo con fecha, firma y resultado leídos en el tomo. Fallos 5.726 → 5.737, `sumario_editorial` 33 → 22. `medir_b207.py` queda con las 3 `sumario_con_link` de B192, que no son de esta deuda.

### B196 — Voto o disidencia que queda fuera del bloque, detrás de la firma del fallo — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser v47.9 (regla E) mete en el bloque los votos y disidencias impresos después de la firma; los 8 fallos medidos los toman y medir_b206 queda sin firmas sueltas.

Encabezado del archivo `deuda/B196.md` al cierre:

- codigo: B196
- titulo: "Voto o disidencia que queda fuera del bloque, detrás de la firma del fallo"
- estado: abierta
- componente: parser
- variables: [texto_voto]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "8 fallos, 9 encabezados"
- magnitud_parser: v47.0
- magnitud_sesion: H244
- sesiones: [H227, H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H227).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B196 — Voto o disidencia que queda fuera del bloque, detrás de la firma del fallo

**Componente:** parser (`detectar_fin_real`).
**Origen / fuente del diagnóstico:** H227 (auditoría FABLE-03, hallazgo N2; generaliza el residual de B019).
**Causa raíz:** sin diagnosticar en detalle; en 5 de los 7 el voto arranca en la página siguiente, detrás del header de página, y la cascada corta en la firma.
**Diagnóstico / evidencia:** headers `_hdr_tipo_wrap` entre `linea_fin_real` y el inicio de la entrada siguiente (`u2_b019_d_voto_fuera_de_bloque.csv`): 8 headers en 7 fallos, todos leídos. 338_p1060 (LibroVol338.2 L15307), 329_p5210 (LibroVol329.4 L12746 y L12831), 342_p1426 (LibroVol342-2 L5029), 343_p1646 (LibroVol343-3 L7917), 344_p1030 (LibroVol344-1 L40073), 345_p1205 (LibroVol345-2 L12723), 347_p1891 (LibroVol347-2 L29282). Las posiciones están bien por el calificador de la firma; se pierden `texto_voto`, `n_disidencias`/`n_votos_svoto` y `wc_votos`.
**Constancia H244 (parser v47.0):** `medir_b206.py` (firma de juez después de `linea_fin_real`, antes del caso siguiente) encuentra los 7 y uno más, 345_p849 (LibroVol345-1 L33279). Ahí la disidencia de Rosenkrantz arranca detrás del encabezado de página y su encabezado ocupa dos líneas ("Doctor Don Carlos" / "Fernando Rosenkrantz"). El detector de H227 no la contó y no está verificado por qué. Los ocho están leídos en el tomo. En 344_p1030, 345_p849 y 347_p1891 el voto empieza en la página siguiente; en 345_p1205 empieza en la línea siguiente a la firma, sin cambio de página.
**Estado de verificación:** `confirmado_cuantificado` (8).
**Estado del fix:** no diseñado. Candidato: extender `linea_fin_real` cuando lo que sigue a la firma, saltando header de página, es un header de voto de un juez del panel con calificador. Menos de 10 y no mueve posiciones: solo junto con otro ciclo de frontera.
**Referencias cruzadas:** B019, B060. H227.

##### H244-27 — Arreglo en parser v47.9 (regla E)

**Pedido del operador:** cerrar B206 (H244-27), que lista estos fallos como firmas sueltas después del bloque.
**Regla E (parser v47.9, `_b206_seguir_votos`).** Después de B019, si el bloque termina en una firma de juez, se saltean los renglones del encabezado de página y, si viene un encabezado de voto o disidencia (`_hdr_tipo_wrap`), el fin pasa a la firma que sigue al texto de ese voto; se repite mientras siga otro. No pasa la carátula del caso siguiente ni un FALLO DE LA CORTE SUPREMA. Es el mismo tramo que la regla D de B207 usaba para 344_p1211.
**Efecto (PoC, flip-set exacto).** Los 8 fallos de esta deuda toman su voto o disidencia y nada más cambia por esta regla: 329_p5210 (voto de Petracchi y disidencia, fin L12744 → L12839), 338_p1060 (voto de Maqueda, L15305 → L15340), 342_p1426 (disidencia de Highton de Nolasco y Rosatti, L5023 → L5038; además lee su tribunal de origen), 343_p1646 (disidencia de Rosatti, L7911 → L7923), 344_p1030 (disidencia de Rosenkrantz, L40067 → L40080), 345_p849 (disidencia de Rosenkrantz, L33274 → L33289), 345_p1205 (disidencia de Rosatti, L12721 → L12733) y 347_p1891 (disidencia de Rosatti y Maqueda, L29276 → L29292). Las posiciones no cambian, porque la firma de la mayoría ya traía los calificadores.

### B206 — Un fallo cuyo comienzo cae en una página donde termina el anterior toma una firma ajena — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser v47.0 a v47.9 (comienzo corrido, reglas B, E y F): medir_b206 da 0 fallos con la firma del anterior y 0 firmas huérfanas; las entradas leídas en el tomo están en la deuda.

Encabezado del archivo `deuda/B206.md` al cierre:

- codigo: B206
- titulo: "Un fallo cuyo comienzo cae en una página donde termina el anterior toma una firma ajena"
- estado: parcial
- componente: cruzador
- variables: [jueces, jueces_conocidos, n_jueces, n_titulares, posiciones, is_full_bench, titulares_ausentes]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "16 fallos con la firma del anterior en v46.1 (9 sin fallo impreso y 7 reales); 0 en v47.0; 331_p1468 con su firma desde v47.6"
- magnitud_parser: v47.6
- magnitud_sesion: H244
- sesiones: [H243, H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B206 — Firma ajena por el comienzo corrido del fallo

**Origen:** H243, lectura en el tomo de los 5 fallos del pool de M55 (menos de 3 firmas leídas) pedida por el operador antes de publicar la versión 6.0.
**Diagnóstico:** el catálogo ubica el comienzo del fallo en la página del índice, y en esa página todavía termina el fallo anterior. La línea de inicio de `fallos_localizados.csv` cae entonces en el final del anterior, y el parser lee como firma la del anterior o la de una disidencia o un voto suyo. Casos leídos:
- 329_p2063 (Rojas c/ Liberty ART): lee la disidencia de Fayt y Zaffaroni de 329:2062 (LibroVol329.2.md L26311-26319). La firma propia está en la p. 2064 (L26344-26345): Petracchi, Highton, Maqueda, Zaffaroni y Lorenzetti.
- 331_p1468 (San Juan c/ AFIP): lee el final del voto de Lorenzetti en 331:1455 (LibroVol331.2.md L17747). El fallo sigue hasta la p. 1479 y su firma (L18186-18188: Lorenzetti, Highton, Fayt, Petracchi, Maqueda y Zaffaroni) cae en el rango de 331_p1478.
- 339_p270: el fallo sigue en la p. 272 y su firma (LibroVol339.1.md L10014-10015: Lorenzetti, Highton y Maqueda, toda la Corte en marzo de 2016) cae en el rango de 339_p272.
- 345_p599 (Villafañe c/ BTF Media): el tomo publica solo los sumarios y remite a la Secretaría de Jurisprudencia; el parser lee el final de 345:583 (LibroVol345-1.md L22949, "Horacio Rosatti - Juan Carlos Maqueda").
**Efecto medido:** en los cuatro, la firma leída tiene 1 o 2 jueces. Con parser v46.1, 339_p270 daba `is_full_bench` 0 y el valor real es 1; 345_p599 no tiene firma impresa; en 329_p2063 y 331_p1468 el 0 era correcto pero `titulares_ausentes` no. Los cuatro pasan a `_meta/jueces/is_full_bench_vacio.csv` (decisión del operador, H243-09). Las demás columnas que salen de la firma (`jueces`, `n_jueces`, `n_titulares`, posiciones) siguen mal en los cuatro.
**Sin medir:** los vecinos que reciben una firma completa ajena (por ejemplo, el rango de 339_p272 contiene la firma de 339_p270) no se detectan con el invariante de quórum (M55) y no están contados.
**Estado del fix:** no diseñado. El arreglo de fondo es ubicar el comienzo real del fallo dentro de la página (carátula o "FALLO DE LA CORTE SUPREMA") y no solo la página del índice. Medir primero cuántos rangos empiezan antes de la carátula del fallo.
**Referencias cruzadas:** M55, B156, B205, B186. H243.

##### H244 — Medición, arreglo en parser v47.0 y correcciones a lo anotado en H243

**Medición (parser v46.1).** `scripts/validacion/medir_b206.py` v0.1 ubica en el tomo la firma que leyó el parser (`firma_raw`, comparada solo en letras y dígitos) y marca el fallo si esa firma cae dentro del rango del caso anterior. Da 16 fallos. M55 (control de quórum) veía 3 (329_p2063, 331_p1468, 345_p599). Leídos en el tomo:
- 9 entradas sin fallo impreso, con solo los sumarios y la nota "(*) Sentencia del … Ver" que remite a la Secretaría de Jurisprudencia, contadas como fallos con la firma del anterior: 345_p154, 345_p296, 345_p378, 345_p599, 346_p1086, 346_p1241, 348_p60, 348_p259 y 348_p473. Seis tenían `is_full_bench` 1.
- 7 fallos reales con la firma del anterior: 329_p472 (carátula L17820, firma propia L17844-17845), 329_p988 (L37333, firma L37358-37360), 329_p2063 (firma L26343-26344), 329_p3917 (carátula L37177), 329_p4769 (L69374, firma L69403-69404), 331_p1468 (firma L18185-18187) y 332_p1624 (L27123, firma L27272-27273). En los siete `is_full_bench` daba 0 igual; estaban mal jueces, ausentes, resultado y fecha.

**Causa común.** El caso anterior extiende su `linea_fin_real` hasta la carátula de este (pista `caratula_siguiente` o `sumario_siguiente`), pero este no encuentra su título (ancla `catalogo` o `vistos`), arranca en el encabezado de página y `detectar_fin_real`, que corre antes de refinar el comienzo, corta en la firma del anterior.

**Correcciones a H243.** 339_p270 no es B206: el parser lee como firma el considerando 2°, donde la parte recusa a Lorenzetti, Highton y Maqueda (B169). Su firma propia (LibroVol339.1.md L10014-10015) está en su rango y el valor real de `is_full_bench` es 1. Sigue en la tabla de vacíos con el motivo corregido. La firma de 331_p1468 está en la p. 1478, no en la 1479.

**Arreglo (parser v47.0, decisión del operador H244 opción 1, después del PoC).** Si el caso anterior del mismo archivo ya extendió su fin hasta este caso, el título de este no se encuentra y la línea siguiente al fin del anterior parece carátula (`_es_caratula_v2`), la delimitación se repite una vez arrancando en esa línea. Sin la guarda de carátula, 330_p1179 y 346_p1521 perdían su carátula, que el anterior ya se había quedado. PoC (parser 46.1 sin tocar con `fallos_localizados.csv` corrido; H244/poc_inicio.py modo guarda): 28 casos, 0 fuera; los 10 CSV del parser 47.0 byte-idénticos al brazo B. Los 9 pasan a sumario (fallos 5.732 → 5.723), 6 de los 7 toman su firma y 12 fallos más pierden el final del anterior (palabras, epílogo y recurrente pasan a ser los propios). `medir_b206.py` da 0 con v47.0.

**Tabla de vacíos (H244, después del regolden v47.0).** Con v47.0 345_p599 es `sumario_editorial` y el parser aplica `_meta/jueces/is_full_bench_vacio.csv` solo a los fallos, así que su fila no actuaba y el parser avisaba en cada corrida ("nombra 345_p599, que no es un fallo de esta corrida"). El aviso ya salía en el PoC. Se sacó la fila y los 10 CSV quedan idénticos al golden (check_regresion), sin el aviso.

**Resto abierto.** 331_p1468 queda sin firma (`n_jueces` 0): su firma propia queda fuera del alcance de `detectar_fin_real`. Sigue en `_meta/jueces/is_full_bench_vacio.csv`. El problema inverso, fallos impresos cortados antes y clasificados como sumario, queda en B207.

##### H244-24 — 331_p1468 con su firma (parser v47.6, regla B)

**Causa leída.** El índice ubica a 331_p1478 (Fioroni) en la p. 1478, pero empieza en la p. 1479 (LibroVol331.2.md L18192, base 0). El límite de búsqueda del fin de 331_p1468 es el encabezado de la p. 1478 más 50 líneas (L18173), antes de su firma (L18185-18187), y el parser daba `fin_no_detectado`.
**Regla B (parser v47.6).** Si no se encontró el fin y hay un encabezado de página siguiente, la búsqueda se repite una vez con el encabezado de la página que sigue, y solo se acepta si encuentra la carátula del caso siguiente o la firma del propio. La primera versión del PoC aceptaba cualquier pista y movía el fin de 8 `sumario_con_link`; con la restricción no cambia ninguna otra entrada.
**Efecto.** 331_p1468 toma su firma (6 jueces: Lorenzetti, Highton de Nolasco, Fayt, Petracchi, Maqueda y Zaffaroni), su fin pasa a L18191 y su resultado a `hace_lugar`. Su fila de `_meta/jueces/is_full_bench_vacio.csv` (motivo "firma ajena") ya no corresponde y se sacó: `is_full_bench` pasa de vacío a 0 y `titulares_ausentes` a Argibay. El epílogo queda incompleto: tiene "Profesionales intervinientes" y le faltan los nombres de la actora y la demandada.
**Lo que queda.** `medir_b206.py` v0.2 da 0 fallos con la firma del anterior. Los casos con una firma de juez huérfana después del bloque bajan de 24 a 19: 10 son los `sumario_editorial` de B207 y 9 son fallos con firma propia (329_p3218, 329_p5210, 338_p1060, 342_p1426, 343_p1646, 344_p1030, 345_p849, 345_p1205, 347_p1891) que no se leyeron en el tomo. La deuda sigue parcial hasta leer esos 9.

##### H244-26 — Firmas sueltas después de la regla D de B207 (parser v47.8)

`medir_b206.py` da 0 fallos con la firma del anterior y 9 casos con una firma huérfana después del bloque (eran 19): los 10 `sumario_editorial` de B207 la recuperaron. Quedan los 9 fallos sin leer de la constancia anterior. Además, el bloque de 330_p5294 empieza en LibroVol330.4.md L37531, dentro del dispositivo y la firma de 330_p5292 (L37532-37538); lee su propia firma, pero su texto incluye esos renglones del anterior.

##### H244-27 — Cierre (parser v47.9, reglas E y F)

**Pedido del operador:** cerrar B206 con PoC antes de implementar.
**Lectura en el tomo de las 9 firmas sueltas y de 330_p5294 (base 0).**
- 8 son votos o disidencias impresos después de la firma del fallo (B196): 329_p5210, 338_p1060, 342_p1426, 343_p1646, 344_p1030, 345_p849, 345_p1205 y 347_p1891. Los arregla la regla E (ver B196).
- 329_p3218 no tenía una firma suelta: "ANTONIO BOGGIANO" (LibroVol329.3.md L9694) es la carátula del caso siguiente, 329_p3221 (Boggiano, Antonio). Ese fallo empezaba en L9734, en el medio de su dictamen, donde se cita su carátula, y perdía la carátula, los sumarios y el comienzo del dictamen (L9694-9733).
- 330_p5294 empezaba en L37531, dentro del dispositivo y la firma de 330_p5292 (L37532-37538). Su carátula "L. A. L." (L37539) no pasa `_es_caratula_v2`, así que la regla de la v47.0 no actuaba.
**Regla F (parser v47.9, `_b206_mismo_nombre`).** En la primera pasada, si la primera línea útil después del fin real del caso anterior dice el nombre del índice con las mismas palabras (sin orden ni puntuación), el caso empieza ahí. No actúa si en las 80 líneas siguientes aparece otra línea, o un par de líneas, con un nombre del índice: el índice da dos causas en la página (B152). La primera versión del PoC, sin esa guarda, movía 345_p380 y 347_p824 a la carátula de la otra causa.
**Efecto.** 329_p3221 empieza en su carátula (gana dictamen, 3.692 palabras), 330_p5294 en "L. A. L." (pierde el final de 330_p5292). La regla mueve además siete comienzos, leídos uno por uno: 331_p427 empezaba en el dispositivo, la firma y el pie de 331_p423 (L15908-15916) y ahora en su carátula (L15917); 333_p935, 341_p1768 y 329_p4339 empiezan en su carátula (antes en el segundo renglón, en una nota al pie y en el encabezado de página); 346_p969 incluye su carátula y la nota "(*) Sentencia del … Ver fallo" y pasa de `sumario_editorial` a `sumario_con_link`; en 329_p3917 y 333_p1789 el comienzo no cambia y solo cambia `status_localizacion`.
**Resultado.** `medir_b206.py` da 0 fallos con la firma del anterior y 0 casos con una firma huérfana después del bloque. Flip-set total de la v47.9: 17 entradas.

### B090 — Tier 5: fallback para sin_dispositivo con dispositivo embebido — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: Tier 5 en parser v47.11: los 15 fallos sin_dispositivo recuperan el dispositivo; residuales en B211 y B212

Encabezado del archivo `deuda/B090.md` al cierre:

- codigo: B090
- titulo: "Tier 5: fallback para sin_dispositivo con dispositivo embebido"
- estado: "diseñada"
- componente: parser
- variables: [outcome]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "15 fallos con outcome sin_dispositivo en v47.10; 0 en v47.11"
- magnitud_parser: v47.11
- magnitud_sesion: H244
- sesiones: [H072, H233, H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Tier 5 diseñado, sin PoC. **Control sobre el código o los datos (v45.0).** 330_p1172, 330_p2794 y 343_p473 siguen sin_dispositivo; 344_p776 pasó a competencia.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B090 — Tier 5: fallback para sin_dispositivo con dispositivo embebido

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

###### H244-29 — Cierre (parser v47.11, Tier 5)

**Pedido del operador:** pendiente 4 del traspaso. En la v47.10 quedaban 15 fallos con `outcome` `sin_dispositivo`, leídos todos en el tomo. Tres causas: 9 con la decisión dentro del considerando sin fórmula de apertura ("devuélvanse", "se declara que deberá entender", "corresponde dejar sin efecto", "declárase operada la perención", "fíjase la audiencia", "estese a la remisión"); 4 con "Por lo tanto" (329_p4590, 333_p1140, 343_p720, 346_p1068), descartada como fórmula general porque es argumental en la mayoría de los fallos; 2 con "se resuelve" a mitad de renglón (343_p473, 344_p997).
**Arreglo (parser v47.11, `_cand_t5`).** Tier 5 en `resolver_dispositivo`, solo si los tiers 1 a 4 no dieron dispositivo, así que no desplaza ninguno. Lee esas fórmulas en cualquier parte del renglón, con la firma validada por `_barrer` como los demás. Opción 2 del operador: el patrón `caducidad` del dispositivo acepta "perención" y no toma el aviso "evitar que se declare la caducidad" (329_p991 difiere la queja).
**PoC antes de implementar:** cambian exactamente los 15; ningún otro `outcome` del corpus. Quedan competencia 3 (329_p3444, 330_p1172, 340_p812), caducidad 2 (330_p2792, 330_p2794), hace lugar 1 (343_p720), desestima 1 (346_p1068) y otro 8. Los residuales van aparte: 343_p473 en B211 y 344_p997 en B212.

### B188 — `detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser 47.13 (H244-31): variantes de nombre leídas solo en el encabezado del voto (columna patron_encabezado); 20 fallos ganan el texto de 20 votos y 12 votos conjuntos su co-firmante

Encabezado del archivo `deuda/B188.md` al cierre:

- codigo: B188
- titulo: "`detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla"
- estado: abierta
- componente: parser
- variables: [texto_voto]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "15 encabezados sin juez en 13 casos"
- magnitud_parser:
- magnitud_sesion: H226
- sesiones: [H226, H227, H228, H229]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H226).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B188 — `detectar_juez_en_voto_header` no tolera variantes de nombre de titulares ni conjueces fuera de la tabla

**Componente:** parser (`detectar_juez_en_voto_header`, `JUECES_CONOCIDOS`).
**Origen / fuente del diagnóstico:** H226 (superficie de B184, `superficie_u2_b184.py`).
**Causa raíz:** los patrones de `jueces_csjn.csv` exigen la forma canónica completa; el header usa variantes. Superficie corpus-wide con el parser real: 17 headers sin juez en 15 casos, 2 son B184 (cerrado); quedan **15 en 13 casos**: (a) titulares con variante de nombre, 5: 340_p72 "Carlos Rosenkrantz", 334_p690 "Raúl E. Zaffaroni", 343_p1772 "Elena Highton de Nolasco", 330_p4920 "Carmen. M. Argibay" (punto de OCR), 330_p4263 "Carmen Argibay"; (b) conjueces fuera de la tabla, 8: 329_p3235 Tazza, 342_p459 Medina, 347_p1084 Bertuzzi, 347_p1673 Hornos y Rabbi-Baldi sin "Luis", 347_p1701 Sánchez Torres, 348_p728 Borinsky, 339_p323 Vélez Funes; (c) 330_p563 "Ampliación de fundamentos de la señora ministro doctora doña Elena Highton de Nolasco"; (d) el FP B170 de 348_p728.
**Efecto:** el marcador no se registra, `votos.texto_voto` del juez queda vacío, y desde v43.3 el juez queda INVISIBLE para B180 (b) (la vía del header exige juez detectado). Además, en headers CONJUNTOS el marcador lleva un solo juez, el primero en el orden de la tabla, no el primero del texto.
**Estado de verificación:** `confirmado_cuantificado` (15/13, parser real; reproducido H227 con la sonda, 15 en 13). Constancia H228, sin re-medir la superficie: con las filas nuevas ganan `texto_voto` Hornos R.E. (347_p1673), Borinsky y Alcalá (348_p728) y García Mansilla (348_p113, 348_p189); siguen entrando al panel sin texto Sánchez en 347_p1701 (el header dice "Abel Sánchez Torres"), Vélez Funes en 339_p323 ("Ignacio M."), y Bertuzzi (347_p1084) y Medina (342_p459), cuyos patrones van anclados a la raya y no pueden leer un header. La parte de headers CONJUNTOS (el marcador lleva un solo juez) tiene número propio desde H227, B193, por cardinalidad (956 co-firmantes). **Constancia H229 (superficie re-medida sobre v44.1, `u1_superficie.py`, H229/; B193 cerrado en v45.0):** 14 headers sin ningún juez de la tabla, de los cuales 12 son esta entrada (329_p3235 Tazza, 330_p563, 330_p4263, 330_p4920, 334_p690, 339_p323, 340_p72, 342_p459, 343_p1772, 347_p1084, 347_p1673, 347_p1701), 1 es el FP B170 (348_p728 L28308) y 1 es 330_p1950 (el nombre está en el renglón siguiente, con marcador). Además, 9 headers CONJUNTOS con un co-firmante que la tabla no lee, leídos en el tomo, todos con el calificador correcto en la firma del caso y sin `texto_voto` para ese juez: 329_p4506 (conjuez "EMILIO LISANDRO FERNÁNDEZ", L59731), 330_p829 ("ELENA HIGHTON DE NOLASCO", L31577), 331_p72 y 334_p376 ("Ricardo L. Lorenzetti", L2526 y L15041), 341_p1346 y 343_p432 ("Carlos F. Rosenkrantz", L18795 y L16680), 343_p827 ("Elena Higthon de Nolasco", L6053), 343_p1389 ("Elena Highton de Nolasco", L27810) y 348_p1383 ("Santiago Corcuera", L54563). El fix es de la tabla (variantes de nombre), con radio propio sobre las firmas; decisión del operador H229: fuera del ciclo de B193.
**Validador propuesto:** `superficie_u2_b184.py` (H226/) tal cual, clase `sin_juez`. Plan: cerrar junto con B182/B187 en una revisión de patrones de `jueces_csjn.csv` con superficie de radio (todo consumidor de `JUECES_CONOCIDOS`).
**Estado del fix:** cerrado en el parser 47.13 (H244-31, opción 1 del operador después del PoC). Superficie con 47.12 (grabadora sobre la cadena real, 2.895 encabezados): 12 encabezados sin juez y 9 co-firmantes de votos conjuntos sin leer, todos leídos en el tomo y del mismo juez que firma el fallo. Fix: columna `patron_encabezado` en `_meta/jueces/jueces_csjn.csv`, que el parser suma a la tabla solo para el encabezado del voto (`JUECES_ENCABEZADO`). Descartadas con dato: las variantes en la tabla para todos rompen 329_p3649 ("SANTIAGO CORCUERA Y OTROS" es la carátula; el fallo pierde fecha y carátula) y, ancladas a "doctor", 343_p1457 ("doctor Pablo Daniel Bertuzzi" en el texto; 800 renglones del dispositivo pasan a firma) y la zona de 40 fallos. Flip-set igual al PoC: 20 fallos, solo `csjn_casos_votos.csv` (39 filas: 20 ganan `texto_voto`, 12 suman el co-firmante en `voto_firmantes`, 7 dejan de llevarse el texto del voto siguiente) y `csjn_casos_normas.csv` (5 fallos, ámbito voto, +2 filas). Casos, textos y zonas sin cambio. Quedan fuera 348_p728 (B170) y 330_p4263 (voto de una acordada anexada, B186); tres residuos de vocabulario ("DOCTOR A", "vcepresidentadoctora", "Dorctor") no pierden juez.
**Referencias cruzadas:** B184, B182, B187, B180 (b), M46. H226. Sin ID histórico.

### B211 — El dispositivo numerado se lee solo hasta su primer punto y el outcome no ve los siguientes — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser 47.14 (H244-32): el dispositivo numerado cortado en un punto 1 que no decide se lee hasta la firma; 30 fallos del tomo 343

Encabezado del archivo `deuda/B211.md` al cierre:

- codigo: B211
- titulo: "El dispositivo numerado se lee solo hasta su primer punto y el outcome no ve los siguientes"
- estado: abierta
- componente: parser
- variables: [outcome]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "1 caso leído (343_p473); sin medir en el corpus"
- magnitud_parser: v47.11
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B211 — El dispositivo numerado se lee solo hasta su primer punto

**Origen:** H244-29, residual de B090.
**Causa raíz:** `_barrer` arma el texto del dispositivo con hasta 6 renglones o hasta el primer punto. En 343_p473 el dispositivo dice "se resuelve: 1) Habilitar días y horas inhábiles…" y la competencia está en el punto 2) ("declarar que resulta competente para conocer… el Juzgado Federal de Primera Instancia de Tartagal"), así que `outcome` queda en otro.
**Verificado en el tomo:** 343_p473, `LibroVol343-1.md` L18080-18089.
**Estado del fix:** cerrado en el parser 47.14 (H244-32, OK del operador después del PoC). Medido en el corpus: 30 fallos, todos del tomo 343, cuyo punto 1 es "Habilitar días y horas inhábiles del día de la fecha…" (feria de la pandemia) y la decisión está en el punto 2. `_b211_extender_numerado` lee los puntos siguientes hasta la firma solo si el texto tiene el punto 1 y no el 2 y no decide nada (outcome otro), y adopta el texto si aparece el punto 2 y el outcome deja de ser otro. Flip-set igual al PoC: otro → competencia 9, revoca 7, hace_lugar 6, desestima 3, procedente 2, deja_sin_efecto 1, confirma 1; 343_p412 inadmisible_acordada_4 → revoca; 343_p536 queda en revoca por B213. Cambian también queja_resultado (13), is_merit_decision (18) y la capa de recursos (28 fallos). 343_p389 pasa a is_originaria 1, igual que 343_p319 y 343_p547 (demandas contra una provincia que la Corte declara ajenas a su competencia originaria). Los 30 puntos 2 leídos en el tomo.
**Estado de verificación:** `confirmado_caso_testigo`.
**Referencias cruzadas:** B090, B122. H244.

### B213 — "Resultando inoficioso que dictamine el señor Procurador General" se clasificaba como abstracto — CERRADO H244

Cerrada en H244 con `generar_tablero_deuda.py cerrar`. Motivo: parser 47.14 (H244-32): la frase del dictamen inoficioso se enmascara antes de clasificar; 26 fallos dejan abstracto, leídos en el tomo

Encabezado del archivo `deuda/B213.md` al cierre:

- codigo: B213
- titulo: "\"Resultando inoficioso que dictamine el señor Procurador General\" se clasificaba como abstracto"
- estado: abierta
- componente: parser
- variables: [outcome]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "26 fallos con outcome abstracto que deciden el fondo"
- magnitud_parser: v47.13
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B213 — "Resultando inoficioso que dictamine el señor Procurador General" se clasificaba como abstracto

**Origen:** H244-32, al medir B211 (343_p536).
**Causa raíz:** `classify_outcome` tiene dos lecturas de lo abstracto que toman la frase con que la Corte dice que resuelve sin pedir dictamen al Procurador ("resultando inoficioso que dictamine el señor Procurador General"): `RE_DISP_INOFICIOSO` (rama "result… inoficioso") y el patrón `abstracto` de la cascada (`\binoficioso\b`). Esos fallos deciden el fondo (procedente, revoca, confirma, nulidad) y salían `abstracto`.
**Verificado en el tomo:** los 26 dispositivos leídos (330_p2795, 331_p1024, 331_p1105, 331_p2491, 331_p2898, 332_p424, 332_p588, 332_p797, 332_p1152, 333_p914, 333_p1316, 333_p1467, 334_p35, 334_p1272, 338_p349, 339_p919, 341_p648, 343_p536, 343_p961, 344_p672, 344_p1481, 344_p1535, 346_p802, 346_p1514, 347_p327, 347_p684). Ninguno declara abstracta la cuestión.
**Estado del fix:** cerrado en el parser 47.14 (H244-32, OK del operador, que pidió leer los 26 antes de implementar). `RE_B213_INOFICIOSO_DICTAMEN` enmascara la frase en el Paso 0b de `classify_outcome`. Flip-set: exactamente los 26, abstracto → procedente 16, revoca 6, confirma 2, hace_lugar 1, nulidad 1 (343_p536 incluido, que llega por B211). `queja_resultado` e `is_merit_decision` ya los daban bien y no cambian.
**Estado de verificación:** `confirmado_cuantificado`.
**Referencias cruzadas:** B211, B119. H244.

### B210 — `texto_voto` guarda los primeros 5.000 caracteres y `extraer_normas` pierde las normas citadas después en el voto — CERRADO H246

Cerrada en H246 con `generar_tablero_deuda.py cerrar`. Motivo: arreglada en parser 47.15: texto_voto completo; residual en B214

Encabezado del archivo `deuda/B210.md` al cierre:

- codigo: B210
- titulo: "`texto_voto` guarda los primeros 5.000 caracteres y `extraer_normas` pierde las normas citadas después en el voto"
- estado: abierta
- componente: parser
- variables: [texto_voto, norma, n_menciones]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "828 filas de normas del ámbito voto en 332 casos (559 normas que el caso no cita en otro ámbito, 244 casos) y 516 filas con menos menciones; 1.338 votos cortados"
- magnitud_parser: v47.1
- magnitud_sesion: H244
- sesiones: [H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B210 — El corte de 5.000 caracteres de `texto_voto` le esconde normas a `extraer_normas`

**Origen:** H244-16. Punto de la auditoría externa del operador (H244-13), medido a pedido suyo.
**Causa raíz:** `parser.py` escribe `"texto_voto": texto_voto[:5000]` en `csjn_casos_votos.csv`. `extraer_normas.py` arma el ámbito `voto` de `csjn_casos_normas.csv` con ese texto, así que no ve lo que el voto dice después del carácter 5.000.
**Medición (v47.1, solo lectura, fuera de la cadena):** se corrió la cadena entera con el corte y sin él. Solo cambia el ámbito `voto` de `csjn_casos_normas.csv`. Faltan 828 filas en 332 casos y 516 filas cuentan menos menciones de las que tienen. De las 828, hay 559 normas en 244 casos que el caso no cita en ningún otro ámbito. 1.338 de los 3.806 votos con texto pasan los 5.000 caracteres, en 817 casos. `csjn_casos_materia.csv` y los demás CSV no cambian, porque `derivar_materia` solo lee los ámbitos considerando y dictamen.
**Verificado en el tomo:** 329_p473, ley 24.028 en el voto de Argibay (carácter 15.693 de 35.624, `LibroVol329.1.md`). 329_p646, ley 24.449 en el voto de Lorenzetti (carácter 7.867).
**Opciones:** (a) sacar el corte. `csjn_casos_votos.csv` pasa de 14 a 28 MB y el texto de 1.338 votos se alarga. (b) dejar el corte en la columna publicada y que `extraer_normas` lea el voto completo por otra vía. Decisión pendiente del operador.
**Estado de verificación:** `confirmado_cuantificado`.
**H246, arreglada en la v47.15 (decisión del operador, D16 opción a).** `texto_voto` se publica completo. Medido de nuevo sobre la v47.14: 1.341 filas cortadas en 814 fallos. Sin el corte entran 825 filas al ámbito `voto`, pero 19 venían del epílogo o del caso siguiente, que el último voto arrastraba en 1.920 fallos. Con el voto cortado en el epílogo entran 806 en 323 fallos (536 no citadas en otro ámbito, 231 fallos) y salen 16 que ya estaban. Residual en B214.
**Referencias cruzadas:** M59 (extractor de normas), B171 (usa la cabeza de `texto_voto`), B193 (votos conjuntos). H244.

### B215 — El dispositivo numerado se corta en el punto 1 cuando ese punto solo admite el recurso — CERRADO H248

Cerrada en H248 con `generar_tablero_deuda.py cerrar`. Motivo: parser 49.0: la parte resolutiva numerada se publica entera (308 fallos); outcome 10 y fondo 17; residuales en B216

Encabezado del archivo `deuda/B215.md` al cierre:

- codigo: B215
- titulo: "El dispositivo numerado se corta en el punto 1 cuando ese punto solo admite el recurso"
- estado: abierta
- componente: parser
- variables: [outcome, is_merit_decision]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "2 fallos vistos (330_p2361 y 330_p2414), los dos con outcome procedente; superficie sin medir"
- magnitud_parser: v48.0
- magnitud_sesion: H247
- sesiones: [H247]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B215 — El dispositivo numerado se corta en el punto 1 cuando ese punto solo admite el recurso

**Componente:** parser (`resolver_dispositivo`, `_b211_extender_numerado`).
**Origen:** H247, al leer los fallos de B179.
**Diagnóstico:** en Rosza (330_p2361) y Cherquis (330_p2414) `por_ello_text` termina en "1. Declarar procedente el recurso extraordinario." Los puntos siguientes, donde el fallo revoca en parte y se pronuncia sobre el régimen de subrogancias, quedan afuera y `outcome` es `procedente`.
**Relación con B211:** es la misma clase. B211 sigue leyendo cuando el punto 1 "no decide nada" (habilitar días y horas) y acá el punto 1 parece decidir.
**Siguiente paso:** medir cuántos dispositivos numerados terminan en un punto 1 que solo admite el recurso o la queja. PoC antes de tocar, porque mueve `outcome`.
**Estado de verificación:** `confirmado` en los dos fallos, sin cuantificar.
**Referencias cruzadas:** B211, B179. H247.

**ARREGLO H248 (parser v49.0, clasificador_disposicion v1.19, OK del operador después del PoC).** La superficie era mayor: 308 fallos perdían algún punto, no solo los cortados en el 1.
- Texto. `_b215_dispositivo_entero` lee todos los puntos hasta la firma.
- `outcome`. No se recalcula sobre el texto entero, porque toma puntos accesorios (338_p1356, "III. Rechazar la excepción", y Santa Fe gana). `_b215_outcome` cambia solo si el punto 1 es un paso previo o declara inoficioso un planteo. 10 fallos: 329_p5023, 330_p1814, 330_p2361, 330_p2414, 334_p1047, 337_p850, 345_p298, 347_p1787, 348_p782 y 349_p95.
- Fondo. Un dispositivo numerado resuelve el fondo si lo hace leído entero, en su punto 1 o en el resto. 16 pasan a sí y 1 a no (348_p108, rechazo in limine e incompetencia).
- `disposicion`. Manda el punto 1 si ya resuelve el fondo (337_p492, I confirma y II deja sin efecto otra parte).
- Control externo. De los 16 que pasan a resolver el fondo, sjconsulta tiene `sentido` en 12 y en los 12 coincide. Con la misma tabla, el acuerdo de fondo pasa de 97,0 % a 97,3 % (κ 0,933 a 0,939) y el de disposición de 94,5 % a 94,8 % (κ 0,925 a 0,928).
- Queda en B216 lo que no es corte: fórmulas que `classify_outcome` no lee.

### B134 — `clasificador_admision`: originarias leak a `inadmite` por precedencia de cascada — CERRADO H250

Cerrada en H250 con `generar_tablero_deuda.py cerrar`. Motivo: clasificador_admision 0.3 mira qué se rechaza; los originarios van a no_aplica

Encabezado del archivo `deuda/B134.md` al cierre:

- codigo: B134
- titulo: "`clasificador_admision`: originarias leak a `inadmite` por precedencia de cascada"
- estado: abierta
- componente: derivers
- variables: [admisibilidad]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "14 originarias clasificadas inadmite"
- magnitud_parser: v45.0
- magnitud_sesion: H230
- sesiones: [H149, H230]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H149), con la medición de H230.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B134 — `clasificador_admision`: originarias leak a `inadmite` por precedencia de cascada

**Componente:** deriver (`clasificador_admision.py`, eje admisibilidad).
**Origen / fuente del diagnóstico:** H149 (auditoría del cajón `INADMISIBLE_SIN_CAUSAL_EXPLICITA`, gatillada por Guillermo: "son muchos los sin causa").
**Causa raíz:** en la cascada de `admisibilidad()`, la rama `is_originaria → no_aplica` (paso 4) va DESPUÉS del gate REX (paso 2, `outcome ∈ R_INADMITE`). Una originaria con `outcome="desestima"` (∈ R_INADMITE) se captura como `inadmite` antes de llegar a su rama. Doctrinal: en competencia originaria (art. 117) NO hay gate de admisibilidad — la Corte resuelve la acción en su instancia; "desestima" ahí es resolución, no rechazo de un REX → debe ser `no_aplica`.
**Diagnóstico / evidencia (5890):** 11 `is_originaria=1` en el cajón SIN_CAUSAL, 14 en todo `inadmite` (H230, v45.0; H149 midió 13). Los 13 de H149: `queja_resultado` vacío, `es_queja=0`, `outcome=desestima` → entran por el gate REX, no por queja. 9 limpios (via vacía, disposicion no_fondo/no_revision_*); 2 contradictorios (`331_p1432`, `348_p439`: `via_recurso=recurso_extraordinario`, que choca con originaria → o is_originaria es FP o la vía lo es).
**Estado de verificación:** `confirmado_cuantificado` (sobre 5890, en disco H149).
**Validador propuesto:** banco de los 13 + sample de is_originaria; eyeball de los 2 contradictorios sobre texto real.
**Estado del fix:** no diseñado. Reordenar precedencia (`is_originaria` pre-empta el gate outcome) **solo tras validar la calidad de is_originaria** — no flipear a ciegas (los 2 contradictorios avisan posibles FP). Magnitud chica (14, H230) — NO explica el cajón 473 (eso es M27 + diseño `no_revision_*`).
**Referencias cruzadas:** H149, M27, cajón SIN_CAUSAL, `clasificador_admision`. Sin ID histórico.

**H250, fix aplicado.** `clasificador_admision` 0.3 (M27) mira qué se rechaza antes de decidir. Los juicios originarios sin recurso rechazado van a `no_aplica` y dejaron de entrar por `outcome = desestima`. Pasan 10. Quedan 3 con `is_originaria = 1` e `inadmite` (338_p724, 347_p2025, 349_p163), y en los tres la Corte rechaza de verdad un recurso: el error está en `is_originaria`, que sigue en M82.

### B163 — 334_p109: dictamen genuino zonificado como `sumario` (título no línea-inicial en el OCR) — CERRADO H251

Cerrada en H251 con `generar_tablero_deuda.py cerrar`. Motivo: Dimensionada en 28 fallos; 27 recuperados en el parser 51.0 y el resto documentado en la entrada

Encabezado del archivo `deuda/B163.md` al cierre:

- codigo: B163
- titulo: "334_p109: dictamen genuino zonificado como `sumario` (título no línea-inicial en el OCR)"
- estado: abierta
- componente: parser
- variables: [dictamen_presente, wc_dictamen]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "28 fallos con dictamen impreso sin título o perdido"
- magnitud_parser: v51.0
- magnitud_sesion: H251
- sesiones: [H052, H072, H196, H208, H233, H251]
- decision_pendiente:
- sin_verificar_desde:
- alias: [B092]

> **Triage H233.** Sin diseño.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B163 — 334_p109: dictamen genuino zonificado como `sumario` (título no línea-inicial en el OCR)

**Componente:** parser (`zonificar_bloque` / `RE_DICT_HDR` — miss de anclaje, no FP).
**Origen / fuente del diagnóstico:** H196 (constancia del diff del ciclo B159: `dictamen_presente` True→False en 334_p109 destapó que el True previo era el bolsillo FP; el dictamen REAL de Righi — «Suprema Corte:» … «Buenos Aires, 7 de agosto de 2009. Esteban Righi.» — está zonificado como `sumario` desde siempre porque su título no aparece a inicio de línea en el OCR).
**Efecto:** `wc_dictamen` 0 / `dictamen_presente` False para un caso CON dictamen; `lineas_dictamen` no lo excluye de nada (benigno para outcome — el caso resolvió bien), pero el eje dictamen queda falso para ese caso. PREEXISTENTE: no lo crea ni lo agrava el fix B159.
**Estado de verificación:** `confirmado_caso_testigo` (1 caso leído; ¿clase? — «Suprema Corte:» sin header de título es forma conocida de tomos con dictamen embebido: dimensionar con detector «Suprema Corte:» en zona no-dictamen antes de diseñar).
**Estado del fix:** no diseñado.
**Constancia H208 (canal hermano destapado):** en la clase competencia-dirimente del pool sin_ancla, `considerando_text` ARRANCA con la voz temática del sumario editorial («JURISDICCION Y COMPETENCIA: Competencia ordinaria. Por la materia. Cuestiones previsionales/laborales/civiles…» — testigos 329_p1389, 329_p5190, 331_p1900, 330_p2345 y ~10/73 de la muestra H208). Doble lectura: constancia de zonificación (sumario dentro del considerando en layouts de competencia, familia de esta entrada) Y ancla candidata de materia de altísima precisión aparente — la voz NOMBRA la materia subyacente. Dimensionar como parte del diseño post-decisión-taxonómica.
**Referencias cruzadas:** B159 (contexto del destape), H052. H196, H208. Sin ID histórico.

#### Fundida en H233: B092

B092 se fundió en esta deuda en H233 con `generar_tablero_deuda.py fundir`. Motivo: Es la misma clase que B163, el dictamen sin título de encabezado que no se zonifica como dictamen. El testigo de B092, 329_p49, se publica en v45.0 con dictamen_presente True y wc_dictamen 954; lo que queda es dimensionar la clase, que ya es el pendiente de B163. Decisión del operador, H233.

Encabezado del archivo `deuda/B092.md` al fundirse:

- codigo: B092
- titulo: "Dictamen embebido sin header: zonificador no detecta, infla dispositivo"
- estado: abierta
- componente: parser
- variables: [dictamen_presente, wc_dictamen]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H072]
- decision_pendiente:
- sin_verificar_desde: H072
- alias: []

> **Triage H233.** Un testigo (329_p49); cardinalidad nunca medida. **Control sobre el código o los datos (v45.0).** 329_p49 hoy tiene dictamen_presente True y wc_dictamen 954. **Candidata a cierre.** El único testigo está curado.

##### Intentos descartados

Ninguno registrado.

##### Entrada

###### B092 — Dictamen embebido sin header: zonificador no detecta, infla dispositivo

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

#### Cierre H251

**Dimensión.** Se buscó en todo el corpus el cierre del dictamen (lugar, fecha y firma del procurador) antes de "FALLO DE LA CORTE SUPREMA" en fallos sin dictamen. Son 28 y no los 18 estimados en B217. 334_p109, el testigo de esta deuda, ya se leía bien.
**Causa.** En 26 el tomo no imprimió el título y el dictamen quedaba dentro del sumario. En 330_p222 el título está, y el dictamen se perdía al separar la sentencia transcripta al pie (B186). 330_p224 es esa transcripción.
**Fix aplicado (parser 51.0).** `_inicio_dictamen_sin_titulo`: con ese cierre, el dictamen empieza en "Suprema Corte:" o en "– I –". En 330_p222 el bloque llega hasta la nota.
**Validación.** 27 fallos cambian `dictamen_text`: 25 sin título, 330_p222 y 334_p1342, que tenía 43 palabras y pasa a 1.130. Normas 15.142 → 15.177. 332_p287 y 332_p1738 pierden el dictamen de sus considerandos. 332_p1738 pierde también `tipo_cuestion_federal`, que salía de ahí. `resultado_vs_dictamen` se completa en 14.
**Queda afuera.** 334_p1063 no tiene ni "– I –" ni "Suprema Corte:". 348_p1109 trae un dictamen de la Defensoría General, que no es de la Procuración. En 330_p5257 y 333_p1401 el dictamen empieza cortado, porque el fallo arranca una página tarde.

### B216 — Fórmulas de decisión que classify_outcome no lee en dispositivos numerados — CERRADO H251

Cerrada en H251 con `generar_tablero_deuda.py cerrar`. Motivo: Las formulas se midieron en todo el corpus; 9 fallos corregidos en el parser 51.0

Encabezado del archivo `deuda/B216.md` al cierre:

- codigo: B216
- titulo: "Fórmulas de decisión que classify_outcome no lee en dispositivos numerados"
- estado: abierta
- componente: parser
- variables: [outcome, por_ello_text, queja_resultado]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "4 fallos vistos; superficie sin medir"
- magnitud_parser: v51.0
- magnitud_sesion: H251
- sesiones: [H248, H251]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B216 — Fórmulas de decisión que classify_outcome no lee en dispositivos numerados

**Origen:** H248, residual de B215.
**Casos:**
- 343_p560, "2) … se resuelve declarar mal concedido el recurso extraordinario", queda en otro.
- 343_p463, "2) … la causa debe continuar su trámite ante la justicia de la Provincia de Buenos Aires", queda en otro.
- 347_p520, el texto se corta en "Doctor Don Horacio Rosatti.", que se lee como firma, y se pierde "2) No hacer lugar a los recursos".
- 331_p2406, al leerse el punto II ("Desestimar el recurso de hecho C.767.XL") el caso pasa a `es_queja` 1 y `admisibilidad` inadmite, aunque el punto I admite el recurso extraordinario y confirma.
**Siguiente paso:** medir cada fórmula en todo el corpus antes de tocar.
**Constancia aparte:** `scripts/validacion/M20_clave_parser_n300.csv` no se regenera desde la v33.0 (2026-07); `build_m20.py` sobre la v49.0 cambia 12 de 300 filas, 5 de ellas por B215. No se actualizó. Ver M43.
**Estado de verificación:** `confirmado` en los cuatro.
**Referencias cruzadas:** B215, B211, M43. H248.

#### Cierre H251

**Medición en todo el corpus.** "Mal concedido" quedaba en `otro` en 5 fallos (330_p940, 330_p2284, 330_p4170, 331_p2223, 343_p560), por el plural o el infinitivo. "Deben continuar su trámite ante" es una decisión de competencia en 3 (343_p463, 344_p386, 346_p1201). El corte en el nombre del presidente está solo en 347_p520. 331_p2406 ya estaba bien desde B218.
**Fix aplicado (parser 51.0, clasificador_disposicion 1.21).** Las dos fórmulas, y una línea que nombra al presidente de la Corte no es firma. Una versión más amplia, por el tratamiento "Doctor Don", se descartó porque cortaba el voto de 329_p3021.
**Validación.** Cambian esos 9 fallos. 347_p520 recupera su decisión y sus tres jueces; antes figuraba Rosatti, que se había excusado, como único firmante.

### B025 — Falsos `unanime` — CERRADO H252

Cerrada en H252 con `generar_tablero_deuda.py cerrar`. Motivo: Vuelta a medir: el mecanismo original da 0; dos errores corregidos y los 16 fallos por mayoría dejan de ser unánimes (parser v52.0)

Encabezado del archivo `deuda/B025.md` al cierre:

- codigo: B025
- titulo: "Falsos `unanime`"
- estado: abierta
- componente: parser
- variables: [voting_pattern]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "72 falsos unánimes"
- magnitud_parser:
- magnitud_sesion: H068
- sesiones: [H022, H024, H055, H062, H068, H069]
- decision_pendiente:
- sin_verificar_desde: H069
- alias: []

> **Triage H233.** re-medido en H068 (414 a 72); acoplado a B045. Sin medición sobre la versión actual.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B025 — Falsos `unanime` — re-medido H068 (414→72)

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

**CIERRE H252 (parser v52.0).** Vuelto a medir sobre 3.535 unánimes, con búsqueda de encabezados de voto, calificativos en la firma, segunda firma, atribución de los sumarios y la fórmula "por mayoría", y lectura en el tomo.

- El mecanismo original (la firma del fallo anterior) da 0. En todos los unánimes la firma elegida está después de la apertura propia, incluido el testigo 343_p2243.
- 329_p3148 tomaba como firma una lista de jueces citada. Corregido con B169.
- 331_p2745 se vota juez por juez ("dijo:"), único en el corpus. Posiciones en `_meta/jueces/correcciones_posiciones.csv`.
- 16 fallos con todas las firmas limpias se resuelven "por mayoría". Quien se remite a una disidencia queda en disidencia; donde no se puede ubicar por regla, el patrón es `por_mayoria` (6 fallos).

Unánimes 3.535 → 3.517.

### B169 — Zona firma FALSA POSITIVA de PROSA densa en nombres: sobrevive los guards B148 y c′ la consume (3 costos aceptados del fix B166 (c)) — CERRADO H252

Cerrada en H252 con `generar_tablero_deuda.py cerrar`. Motivo: Una lista de jueces citada ya no se toma como firma si hay otra después: seis fallos (parser v52.0)

Encabezado del archivo `deuda/B169.md` al cierre:

- codigo: B169
- titulo: "Zona firma FALSA POSITIVA de PROSA densa en nombres: sobrevive los guards B148 y c′ la consume (3 costos aceptados del fix B166 (c))"
- estado: abierta
- componente: parser
- variables: [n_jueces]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "3 casos con panel equivocado aceptados como costo; el resto sin medir"
- magnitud_parser: v36.0
- magnitud_sesion: H206
- sesiones: [H205, H206, H217, H244]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Adjudicada en H206; el discriminador quedó diferido. **Control sobre el código o los datos (v45.0).** 339_p270 sigue en el candado de quórum (menos de 3 jueces).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B169 — Zona firma FALSA POSITIVA de PROSA densa en nombres: sobrevive los guards B148 y c′ la consume (3 costos aceptados del fix B166 (c)) — ADJUDICADA H206: clase = 3, costo sostenido, fix diferido

**Componente:** parser (zonificador Pasada 1 `firma_linea` / `linea_es_firma_de_juez` sobre prosa; consumo nuevo en `panel_cprima`).
**Origen / fuente del diagnóstico:** H205 (adjudicación del flip-set de la réplica B166 (c): los 3 casos donde el fix EMPEORA comparten mecánica).
**Causa raíz:** líneas de PROSA con enumeración de jueces (cita de precedente con panel, recusación/excusación, «ha perdido virtualidad… inoficioso») pasan `linea_es_firma_de_juez` — el residuo-prosa B148 corre por línea y la línea individual parece firma — → zona firma espuria TEMPRANA en el bloque → c′ (primera zona post-apertura que parsea panel) la elige antes que la firma real.
**Diagnóstico / evidencia:** `confirmado_cuantificado` sobre el flip-set H205 — 3 casos con valor conocido-equivocado publicado en v36.0: 339_p270 nj3→2 (prosa de recusación 2.175 chars; «Luis Lorenzetti» wrapeado sin RICARDO no matchea el patrón) · 329_p3148 nj9→3 (cita «(voto de los jueces Moliné O'Connor, Belluscio…)») · 329_p4446 nj7→9 (infla Zaffaroni/Fayt desde prosa de excusación). Costos ACEPTADOS con constancia en el ciclo H205 (31 TP vs 3): baseline `poc_b166_c_replica_out.csv`. 339_p270 quedó visible en el pool M55 post-H205 (la alta única adjudicada).
**Validador propuesto:** superficie corpus-wide de zonas firma cuyo `collect_firma_lines(zona_ini)` devuelve raw largo con cola de prosa (los 3 malos: 428/866/2.175 chars vs firmas reales compactas) ANTES de diseñar el discriminador — dimensionar cuánto más hay de la clase fuera de estos 3.
**Estado del fix:** no diseñado. Candidatos: (a) discriminador sobre el RAW colectado (no la línea — la línea ya pasó B148), p.ej. exigencia de forma-de-firma en el arranque del raw; (b) endurecer la zonificación de firma_linea sobre prosa (riesgo FN, medir primero). NO parche ad-hoc por caso.
**Referencias cruzadas:** B166 (c) (consumidor que la expone), B148 (guards que la dejan pasar), B160/B168 (familia colector), M55 (339_p270 en el pool). H205. Sin ID histórico.

**SUPERFICIE H206 (adjudicada — COSTO SOSTENIDO, fix DIFERIDO):** `superficie_b169.py` v0.2 (H206/, read-only, canónicos como insumo + parser importado como fuente única; candados E0t-tiling 0 · E0c pick-script == `panel_cprima` real 0 · **E2 corpus-wide: pick c′ == `b_firma_raw` del baseline H205 en TODO caso, 0**; baseline `superficie_b169_out.csv`, 9.752 runs). **Clase sobre PICKS = exactamente los 3 costos conocidos, 0 miembros nuevos**: picks con señal (chars≥300 ∧ frac_lower4≥0,30 ∧ sin dup) = 5, y los 2 no-anclas se adjudican con lo ya sellado (348_p1751 = clase-A curada H205, firma real de 3 + cola «en los términos…» → familia colector B160/B168, la zona es genuina; 329_p5317 = enumeración de conjueces sobreviviente por-diseño B148, TP del flip-set). Franja corta 150-299 barrida: 6, todas firmas legítimas cargadas de «según su voto» (piso de frac de firma-con-calificadores, no prosa). Escenario «clase chica, no amerita fix» del PROMPT_H206 confirmado: el discriminador queda diferido SIN unidad propia; los 3 costos siguen con constancia y 339_p270 visible en el pool M55. **DESTAPE (dato del prerequisito para C/M57):** runs de zona firma NO-pick = 4.063 → **1.243 califican panel** (nj≥2 ∨ calificador, medido con funciones del parser) · 807 con raw≥300 chars · ~86% de esos 807 con head clase header-de-voto-wrapeado + «Considerando:» (clasificación heurística del instrumento, SIN adjudicar caso a caso) — pool latente INERTE hoy (c′ ya pickeó una zona anterior) pero letal para cualquier consumidor nuevo de bordes de zona firma (opción C «frená donde termina la zona firma», consumidores M57). H206.

**RATIFICADA H217 (decisión del operador — U3 del PROMPT_H217, read-only):** costo sostenido, discriminador sigue diferido y acoplado a C/M57. Dato fresco de la ratificación: los 3 vigentes e idénticos bajo v40.0/v41.0 (339_p270 nj=2 · 329_p3148 nj=3 · 329_p4446 nj=9 — verificados al abrir la sesión; ni el dedup ni el peek tocan la mecánica por construcción); 339_p270 estable en el pool M55 (30) por cuarta corrida consecutiva del gate — ruido conocido del radar, 0 crecimiento de la clase desde H206.

**Constancia H244:** 339_p270 se había anotado en H243 como B206 (firma ajena). Leído en el tomo, es esta deuda: el parser lee como firma el considerando 2°, donde la parte recusa a Lorenzetti, Highton y Maqueda (LibroVol339.1.md L9970-9971); la firma propia (L10014-10015) está en su rango. Sigue en `_meta/jueces/is_full_bench_vacio.csv`, con el motivo corregido. Valor real de `is_full_bench`: 1.

**CIERRE H252 (parser v52.0).** `_arranca_en_prosa` en `panel_cprima`. En una firma, al primer juez lo sigue una raya, un punto o su calificador; en una lista citada lo sigue una coma, una "y" u otra palabra. Medido sobre las 5.737 firmas publicadas, solo seis arrancan de otra forma y las seis son prosa. El parser las usa solo si no hay otra candidata después. Se corrigen los tres costos aceptados (329_p3148, 329_p4446, 339_p270) y además 329_p3649, 329_p5317 y el texto de la firma de 348_p1751. Ninguna otra firma cambia.

### B170 — `detectar_votos_disidencias` FP: cita de precedente «disidencia de los señores jueces…» wrapeada a inicio de línea dispara header → `inicio_votos_indiv` espurio — CERRADO H254

Cerrada en H254 con `generar_tablero_deuda.py cerrar`. Motivo: un solo fallo (348_p728): una cita partida en dos renglones ya no se toma como título de voto. Parser v54.0

Encabezado del archivo `deuda/B170.md` al cierre:

- codigo: B170
- titulo: "`detectar_votos_disidencias` FP: cita de precedente «disidencia de los señores jueces…» wrapeada a inicio de línea dispara header → `inicio_votos_indiv` espurio"
- estado: abierta
- componente: parser
- variables: [texto_voto]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "647 coincidencias sospechosas en 612 casos; el índice de votos se mueve en 496 (cota superior, sin adjudicar)"
- magnitud_parser: v42.1
- magnitud_sesion: H220
- sesiones: [H190, H206, H220]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Sin diseño: primero hay que adjudicar las 647.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B170 — `detectar_votos_disidencias` FP: cita de precedente «disidencia de los señores jueces…» wrapeada a inicio de línea dispara header → `inicio_votos_indiv` espurio

**Componente:** parser (`RE_HEADER_VOTO_DISIDENCIA` / `detectar_votos_disidencias`; consumidores del ivi: techo T1/T2 del resolutor, `wc_mayoria`/`wc_votos`, conteos de votos).
**Origen / fuente del diagnóstico:** H206 (adjudicación por extracto del pool B166 (b1): 348_p728 leído entero).
**Causa raíz (leída en 348_p728):** la cita «…(Fallos: 342:1061, ⏎ disidencia de los señores jueces Maqueda y Rosatti).» wrapea y la segunda línea arranca con la forma de header de disidencia → ivi = 307 ESPURIO. Familia wrap-a-inicio-de-línea (B159/B167, ahora sobre el detector de votos).
**Constancia H244-31 (B188):** 348_p728 (L28308) es el único encabezado sin juez que queda en la superficie de B188 con el parser 47.13. No es un voto sino esta cita partida, así que B188 no lo toca.
**Efecto medido en el testigo:** el techo T1/T2 aplicado con el ivi falso EXCLUYÓ el dispositivo real (L364, la opinión principal Rosatti+conjueces) de la ventana → T1 falló POR el FP y el caso quedó en el pool expuesto (b1); T3-sin-techo lo rescató (outcome `competencia` CORRECTO — el TP que mata el techo duro, constancia sub-clase C). El FP ya daña el recall de T1 hoy y contaminaría cualquier consumidor futuro de pertenencia/techo (advertencia espejo de B169→C/M57: consumidor nuevo de señal con FPs).
**Diagnóstico / evidencia (H220, medido corpus-wide):** superficie `superficie_ivi_b170.py` v0.3 (H220/, read-only; candados E0 réplica==publicado **5737/5737** — universo = 5894 − 157 stubs `sumario_con_link`, que producción no evalúa — · E0'' barrido propio == función real · E1 sin-zonas 191 == `sumario_con_link` 157 ∪ `sumario_editorial` 34; baseline `superficie_ivi_b170_out.csv`): **2879 matches** del candidate-set de producción = prev_cerrada 2231 · **prev_abierta 647** · **prev_fallos 1** — la sub-clase LITERAL del testigo (línea previa con «(Fallos:»/paréntesis colgante) es **cardinalidad 1 corpus-wide**; la clase ancha es prev_abierta (línea previa sin «.»). 648 sospechosas en 612 casos; **el ivi se mueve en 496 casos si la clase cae, y en los 496 el techo T1/T2 estaba ACTIVO** — COTA SUPERIOR de daño, no daño adjudicado: prev_abierta puede contener headers genuinos tras prosa sin punto (OCR). Consumidor adicional leído en código, no declarado arriba: guard de vp L4504 (`unanime ∧ wc_mayoria≤4 ∧ wc_votos>wc_mayoria`) — un ivi espurio temprano puede flipear `voting_pattern`.
**Validador EJECUTADO (H220):** el propuesto, tal cual. Sucesor: adjudicación por lectura de muestra estratificada de `prev_abierta` (647) — decide si el pool es daño real o se desinfla.
**Estado del fix:** no diseñado. NO se diseña discriminador hasta adjudicar `prev_abierta`.
**Referencias cruzadas:** B166 (b1) (consumidor del techo, testigo 728 en su pool), B159/B167 (familia wrap-FP), H190-b (`_es_continuacion_wrap`, patrón espejo), M57 (advertencia de consumidores). H206. Sin ID histórico.

**CIERRE H254 (parser v54.0).** Adjudicado sobre los 2.895 títulos que toma el parser. La clase es un solo fallo, el testigo 348_p728. Regla: si el renglón anterior deja un paréntesis abierto, no es un título. Ningún otro título cambia.

### B161 — Dictamen genuino como NOTA AL PIE intercalado: la nota nunca cierra y engulle el fallo (clase A de B159) — CERRADO H254

Cerrada en H254 con `generar_tablero_deuda.py cerrar`. Motivo: seis fallos: el dictamen de otra causa impreso al pie se aparta y el fallo se lee entero. Parser v54.0

Encabezado del archivo `deuda/B161.md` al cierre:

- codigo: B161
- titulo: "Dictamen genuino como NOTA AL PIE intercalado: la nota nunca cierra y engulle el fallo (clase A de B159)"
- estado: abierta
- componente: parser
- variables: [dictamen_presente, wc_dictamen]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "6 casos por marcador, 1 leído entero"
- magnitud_parser:
- magnitud_sesion: H196
- sesiones: [H052, H196, H201, H205, H206]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Sin diseño; leer los otros 5 antes de diseñar.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B161 — Dictamen genuino como NOTA AL PIE intercalado: la nota nunca cierra y engulle el fallo (clase A de B159)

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

**CIERRE H254 (parser v54.0).** `_b161_pie_de_dictamen`. Leídos los seis: misma disposición que B186, el fallo arriba de cada página y la nota abajo, en renglones de 78 caracteres o más, hasta la página con la fecha y la firma del procurador. La nota se aparta para leer el fallo y vuelve como zona dictamen, salvo en 334_p419, donde es del Defensor Oficial. 332_p1963 recupera cinco votos, dispositivo y epílogo; 329_p3089, dispositivo y epílogo; 332_p2418, el voto de Argibay; 329_p4032 y 334_p419, considerandos y dispositivo sin el texto ajeno. La variante "Dicha sentencia dice así" es de B186.

### B168 — Colector de firma traga el VOTO entero: header de voto invisible → firma_raw inflada, n_jueces con duplicados, posiciones PISADAS — CERRADO H254

Cerrada en H254 con `generar_tablero_deuda.py cerrar`. Motivo: residual 329_p5741 leído, y 329_p2037 por una errata del título. Parser v54.0

Encabezado del archivo `deuda/B168.md` al cierre:

- codigo: B168
- titulo: "Colector de firma traga el VOTO entero: header de voto invisible → firma_raw inflada, n_jueces con duplicados, posiciones PISADAS"
- estado: parcial
- componente: parser
- variables: [n_jueces, posiciones]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "1 caso residual (329_p5741)"
- magnitud_parser: v41.0
- magnitud_sesion: H217
- sesiones: [H178, H191, H204, H205, H206, H207, H216, H217]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Vocabulario cerrado en H216 y clase E en H217; queda un residual. Operador H232: se queda.

#### Intentos descartados

| Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|
| H217 | Ensanchar el grupo cargo a “Doctor” para el header partido “DISIDENCIA DE LOS ⏎ DOCTORES…” | Muerto con dato. El grep del operador dio 16 citas narrativas con ese arranque de línea y la zona no las saca | Entrada de este archivo; BITACORA H217; DEUDA_CERRADA, resumen de sesión H217 |

#### Entrada

##### B168 — Colector de firma traga el VOTO entero: header de voto invisible → firma_raw inflada, n_jueces con duplicados, posiciones PISADAS — **VOCABULARIO CERRADO H216 (v39.0) · DEDUP + PEEK-E CERRADOS H217 (v40.0/v41.0)**; residual = 329_p5741 (sub-clase E+vocab)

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

**CIERRE H254 (parser v54.0).** El residual 329_p5741 se lee ("DISIDENCIA DE LOS ⏎ DOCTORES", `_RE_HDR_DOCTORES`, que distingue mayúsculas porque "voto del doctor Maqueda" al comienzo de un renglón es texto). También 329_p2037, por la errata "DISIDENCIA DEL LOS SEÑORES". Buscado en todo el corpus, ningún otro renglón cambia.

### B155 — Bleed de epílogo dentro de `firma_raw` (~157 casos) — CERRADO H267

Cerrada en H267 con `generar_tablero_deuda.py cerrar`. Motivo: arreglada en parser 56.0: el colector de la firma frena donde empieza el pie; firma_raw sin pie en los 100 fallos afectados

Encabezado del archivo `deuda/B155.md` al cierre:

- codigo: B155
- titulo: "Bleed de epílogo dentro de `firma_raw` (~157 casos)"
- estado: abierta
- componente: parser
- variables: [firma_raw]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "unos 157 casos"
- magnitud_parser:
- magnitud_sesion: H192
- sesiones: [H190, H191, H192, H267]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Sin diseño.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B155 — Bleed de epílogo dentro de `firma_raw` (~157 casos)

**Componente:** parser (`collect_firma_lines`).
**Origen / fuente del diagnóstico:** H191 (PoC B153: clase «mixta_probable_epilogo» = 751 tokens / 157 casos; testigos 337_p481 ASOCIART, 346_p888 DARIMAR, 329_p471/472 Fisco Nacional).
**Causa raíz:** el colector de firma deja pasar líneas de «Recurso interpuesto por…/Traslado contestado por…» → partes y letrados contaminan `firma_raw`. No afecta `n_jueces` cuando los nombres no matchean la tabla, pero puebla `jueces_desconocidos` de ruido ('Estado Nacional' 50, 'Fisco Nacional' 25 en el top) y degrada la señal del instrumento. **Evidencia nueva H192 — el «no afecta n_jueces» tiene EXCEPCIÓN GRAVE:** en 348_p1553 el bleed contiene «con el patrocinio letrado del Dr. Augusto César Belluscio» y el patrón TITULAR de Belluscio matchea → **n_jueces cuenta hoy a un letrado como juez** (el caso más severo documentado del bug). Observación de Guillermo: «dónde termina la firma» hoy lo definen los propios nombres — el stop por marcador de epílogo es el candidato correcto pero con PoC cuidadoso de desbordes.
**Estado de verificación:** `confirmado_cuantificado` (157 casos medidos sobre firma_raw H190; re-medir post-v28.0; FP de conteo confirmado 348_p1553 H192).
**Validador propuesto:** marcador de epílogo (`RE_EPILOGO_MARKER`) como stop del colector — PoC propio con flip-set; posible acople con B148/frontera.
**Medición H267 (v55.1):** `jueces_desconocidos` lleno en 153 fallos. En 100 `firma_raw` traía renglones del pie: en 90 el renglón del pie tiene una raya ("Estado Nacional – Ministerio…") que el colector lee como separador de jueces, y en 10 la firma no cierra en un apellido de la lista seguido de punto y el colector no aplica su freno. En 77 de los 100 el zonificador ya marcaba ese renglón como epílogo.
**Fix aplicado (H267, parser 56.0):** `collect_firma_lines` frena en el primer renglón que no puede ser de una firma (`_renglon_fuera_de_firma`, el mismo predicado que abre el pie en el zonificador, B214). Resultado: `firma_raw` se acorta en 100 fallos y en los 100 la firma nueva es el comienzo exacto de la vieja; `jueces_desconocidos` lleno pasa de 153 a 58, y los 58 que quedan son pedazos de firmas verdaderas que la tabla de jueces no lee (conjueces, "SU VOTO"); 348_p1553 deja de contar como juez al letrado Belluscio (`n_jueces` 5 a 4, `is_full_bench` de vacío a 0). Ningún otro fallo cambia `jueces`, `posiciones` ni `voting_pattern`.
**Estado del fix:** aplicado.
**Referencias cruzadas:** B153, B154, B117 (familia epílogo), B148. H191.

### B021 — `detectar_fin_real` corta corto en último del tomo — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Los 19 últimos de tomo tienen la firma entera (v56.0).

Encabezado del archivo `deuda/B021.md` al cierre:

- codigo: B021
- titulo: "`detectar_fin_real` corta corto en último del tomo"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H014, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Un testigo (349_p306); los 19 últimos de tomo nunca se auditaron. **Control sobre el código o los datos (v45.0).** 349_p306 hoy con 3 jueces (el tribunal de 2026) y status ok_cortado_en_indice.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B021 — `detectar_fin_real` corta corto en último del tomo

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Los 19 fallos con status ok_cortado_en_indice, uno por tomo, tienen la firma entera con su segunda línea. 349_p306 termina en “Ricardo Luis / Lorenzetti.” y le sigue el epílogo. Cero casos con el defecto.

### B023 — Fin del dictamen pisa el FALLO DE LA CORTE — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Ningún dictamen contiene el FALLO DE LA CORTE SUPREMA y ningún fallo con dictamen queda sin apertura (v56.0).

Encabezado del archivo `deuda/B023.md` al cierre:

- codigo: B023
- titulo: "Fin del dictamen pisa el FALLO DE LA CORTE"
- estado: "diseñada"
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H014, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** El arreglo es el que ya tiene el auditor; la migración al parser nunca se hizo ni se re-midió.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B023 — Fin del dictamen pisa el FALLO DE LA CORTE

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Ningún tramo de zona dictamen contiene el renglón FALLO DE LA CORTE SUPREMA y no hay ningún fallo con dictamen y sin apertura. Quedan 8 dictámenes que terminan en un renglón suelto “Autos y Vistos” que el tomo imprime fuera de lugar (333_p762, 338_p697, 339_p1834, 340_p1294, 341_p39, 344_p1235, 333_p1729, 339_p1223), de 2 a 4 palabras por fallo. No justifican deuda propia.

### B024 — Sumarios editoriales no segmentados contaminan `wc_mayoria` — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Arreglo de H250 vigente; el resto (encabezados de página, 1,71 % de wc_mayoria) pasa a B104.

Encabezado del archivo `deuda/B024.md` al cierre:

- codigo: B024
- titulo: "Sumarios editoriales no segmentados contaminan `wc_mayoria`"
- estado: en_validacion
- componente: parser
- variables: [wc_mayoria]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "1.325.063 palabras de sumarios en 3.941 entradas, 18,5 % de wc_mayoria"
- magnitud_parser: v49.1
- magnitud_sesion: H250
- sesiones: [H013, H014, H051, H055, H250, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Su campo dice parcialmente mitigado por el zonificador (H051, H055); falta el detector de sumarios sin link.

#### Intentos descartados

| Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|
| H051 | Check de cuatro marcadores (sin fecha ni vistos) en la integración del zonificador con sumario_editorial | 40 candidatos y 40 regresiones. Hay fallos reales sin apertura por page sharing | BITACORA H051 (H051-04) |

#### Entrada

##### B024 — Sumarios editoriales no segmentados contaminan `wc_mayoria`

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

**H250, primera medición (v49.1).** En los 3.536 fallos sin votos separados `wc_mayoria` suma 3.711.890 palabras. La zona `sumario` aporta 603.879 (16,3 %). Lo que queda entre apertura, cuerpo, dispositivo y firma suma 2.978.626 (80,2 %), y el resto son sobre todo encabezados de página. `residuo_caso_anterior` ya está excluido desde H055. Es una estimación: B190 dice que la zona `sumario` no es confiable, así que antes de restarla hay que ver qué hay adentro.

**H250, fix aplicado (parser 49.2, OK del operador después del PoC).** `wc_mayoria` y `word_count` no cuentan las líneas de zona `sumario` anteriores a la apertura de la sentencia (o al primer tramo de cuerpo o dispositivo, si no hay apertura). La zona `sumario` posterior no se toca, porque ahí B190 mezcla texto de la Corte.

**Por qué importaba.** El editor imprime sumarios todos los años. En los tomos 329 a 334 el parser los marcaba `sumario` y los contaba; desde el 337 marcaba la mayor parte `residuo_caso_anterior` y los descontaba. El desvío iba de 35 % en el tomo 329 a 2 % en el 338, así que torcía cualquier comparación entre años. Mediana por fallo antes y después: 329 551 y 216, 334 1.019 y 744, 338 1.000 y 1.000, 344 1.034 y 674, 348 821 y 658, todos 706 y 436.

**Validación.** Cadena entera comparada contra la v49.1: cambian solo `wc_mayoria` y `word_count`, en `csjn_casos.csv` y la copia de `csjn_casos_votos.csv`. De los 7.170 tramos descontados, 53 tienen giros de sentencia; leídos 16, ninguno es de la Corte (sumarios y dos pasajes que parecen del dictamen). Total de `wc_mayoria` 7.143.994 a 5.818.931.

**Resto:** los encabezados de página se siguen contando, cerca del 4 %.

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El arreglo de H250 sigue vigente. En los 3.532 fallos sin votos separados, 504.835 palabras de sumarios anteriores a la apertura quedan fuera de wc_mayoria. Lo que resta son los encabezados de página dentro de la mayoría, 52.784 palabras, el 1,71 % de wc_mayoria en esos fallos. Ese resto pasa a B104, que es la deuda de los encabezados de página dentro del texto.

### B044 — Apertura espuria de span voto sobre header de voto arrastrado del previo — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: 332_p244 sin voto espurio; 0 zonas voto_separado antes de la apertura en el corpus (v56.0).

Encabezado del archivo `deuda/B044.md` al cierre:

- codigo: B044
- titulo: "Apertura espuria de span voto sobre header de voto arrastrado del previo"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H022, H023, H024, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Mecanismo verificado en H024 sobre un parser anterior; depende de B022.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B044 — Apertura espuria de span voto sobre header de voto arrastrado del previo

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** 332_p244 sale con 7 jueces, patrón segun_su_voto y dos votos según su voto (Petracchi y Zaffaroni en el mismo encabezado, Maqueda), sin el voto espurio de L3. En los 5.894 casos no hay ninguna zona voto_separado antes de la apertura de la sentencia.

### B048 — `detectar_fin_real` tiene dos modos de falla independientes — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Modo A y modo B dan 0 en los 5.894 casos (v56.0).

Encabezado del archivo `deuda/B048.md` al cierre:

- codigo: B048
- titulo: "`detectar_fin_real` tiene dos modos de falla independientes"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H026, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Medido sobre una muestra de 80 casos en H026; después cambiaron las pistas de fin (B069, B070, B074, B147) y no se re-midió.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B048 — `detectar_fin_real` tiene dos modos de falla independientes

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Se revisó, en los 5.894 casos, el tramo entre el linea_fin_real de cada fallo y el comienzo de lo propio del siguiente. Ninguno empieza en minúscula (modo A), ninguno trae un “Por ello” o “Por lo expuesto” (modo B) y ninguno trae un renglón de firma con dos jueces. Los dos modos dan 0. Las pistas de fin cambiaron desde la muestra de H026 (B069, B070, B074, B147, B019, B206, B207, B212).

### B057 — Dictamen consume "FALLO DE LA CORTE SUPREMA" y cuerpo de mayoría cae en catch_all — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: 333_p1257 con wc_mayoria 217; ningún dictamen contiene la apertura (v56.0).

Encabezado del archivo `deuda/B057.md` al cierre:

- codigo: B057
- titulo: "Dictamen consume \"FALLO DE LA CORTE SUPREMA\" y cuerpo de mayoría cae en catch_all"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H032, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Un testigo (333_p1257) visto en el auditor. **Control sobre el código o los datos (v45.0).** 333_p1257 se publica con 6 jueces y patrón disidencia.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B057 — Dictamen consume "FALLO DE LA CORTE SUPREMA" y cuerpo de mayoría cae en catch_all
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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** 333_p1257 sale con apertura, wc_mayoria 217, 6 jueces y patrón disidencia. Ningún tramo de zona dictamen del corpus contiene el renglón FALLO DE LA CORTE SUPREMA (misma medición que B023).

### B061 — RE_DISID_HDR / RE_VOTO_HDR no matchean headers multi-línea — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: 510 de 518 encabezados partidos caen en voto_separado; los 7 restantes son B020; 0 firma_raw con encabezado (v56.0).

Encabezado del archivo `deuda/B061.md` al cierre:

- codigo: B061
- titulo: "RE_DISID_HDR / RE_VOTO_HDR no matchean headers multi-línea"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H042, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Impacto bajo después de B055; familia de B168 (clase E, corte de línea) y B184 (cerrado H226). Sin re-medir.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B061 — RE_DISID_HDR / RE_VOTO_HDR no matchean headers multi-línea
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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** En el corpus hay 518 encabezados de voto o disidencia partidos en dos renglones (el primero termina en DEL, DE LA, SEÑOR o similar). 510 caen en zona voto_separado. 7 están en residuo_caso_anterior de fallos que se solapan con el anterior (329_p1930, 329_p4804, 330_p224, 347_p43), que es B020, y 1 fuera de todo bloque. Ningún firma_raw trae un encabezado de voto o disidencia.

### B097 — Voto de Argibay cortado en display (zona voto mal delimitada) — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: La disidencia de Argibay en 331_p466 está entera (v56.0).

Encabezado del archivo `deuda/B097.md` al cierre:

- codigo: B097
- titulo: "Voto de Argibay cortado en display (zona voto mal delimitada)"
- estado: abierta
- componente: parser
- variables: [texto_voto, wc_voto]
- toca_tesis: "si"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H075, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Un testigo (331_p466). **Control sobre el código o los datos (v45.0).** La disidencia de Argibay en 331_p466 se publica hoy con wc_voto 118; no leí el tomo para saber si está entera.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B097 — Voto de Argibay cortado en display (zona voto mal delimitada)

**Componente:** parser (zonificador).
**Origen / fuente del diagnóstico:** H075, spot-check 331_p466 post-fix.
**Causa raíz:** la disidencia de Argibay aparece contada correctamente
(disidencia) pero el span del voto está truncado: "Disidencia de la señora"
como zona de voto separado, "ministra doctora doña Carmen M. Argibay" como
firma. El contenido del voto no se captura completo en la zona.
**Estado de verificación:** `confirmado_caso_testigo`.
**Estado del fix:** no diseñado.
**Referencias cruzadas:** H075.

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El texto_voto de Argibay en 331_p466 (en disidencia) va de “Disidencia de la señora ministra doctora doña Carmen M. Argibay” a “Carmen M. Argibay.”, 55 palabras, entero. Lleva adentro un encabezado de página, que es B104.

### M17 — Revalidar validaciones de cola previas sobre tomos con volúmenes solapados — CERRADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: No queda ninguna lectura identificada sin revalidar; el resto es hipotético.

Encabezado del archivo `deuda/M17.md` al cierre:

- codigo: M17
- titulo: "Revalidar validaciones de cola previas sobre tomos con volúmenes solapados"
- estado: parcial
- componente: validacion
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H092, H093, H094, H095, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Saneada para los 10 FUERA_DE_TERMINO (H095); el resto de las validaciones a ojo previas a extraer_caso v2.0 no se revisó.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M17 — Revalidar validaciones de cola previas sobre tomos con volúmenes solapados

**Origen:** H094 (B102). El bug de volumen equivocado de `extraer_caso.py` <v2.0 pudo contaminar validaciones a ojo de la cola hechas con la herramienta antes del fix, no solo la de H094. Si en H092/H093 (p.ej. FUERA_DE_TERMINO) se validó algún hit de un tomo partido (329, 334, 338, 343, 344, 345…) leyendo el volumen equivocado, el veredicto podría estar mal.
**Regla / acción:** revalidar con `extraer_caso.py` v2.0 (que ancla por `source_file`) cualquier hit de cola eyeballeado pre-v2.0 cuyo tomo tenga más de un volumen. No urgente: los conteos de producción no dependen de la herramienta; es saneamiento de la evidencia de validación.
**Estado:** parcialmente saneado (H095). Los 10 `FUERA_DE_TERMINO` (todos en tomos partidos) se revalidaron por chequeo de ancla única intra-tomo desde el CSV (no por re-extracción): los 10 tienen ancla de considerando única dentro del tomo → el glob+ancla pre-v2.0 resolvía el volumen correcto, sin contaminación B102. Los 12 «delta» de SENTENCIA_DEFINITIVA/FUNDAMENTACION ya se habían leído con v2.0 en H094, y los 44 VISIBLE se triaron con v2.0 en H095. Residual: cualquier hit de cola eyeballeado pre-v2.0 que no se haya re-tocado, si reapareciera.
**Referencias cruzadas:** H094. B102. M15. H095.

---

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** No quedó ninguna lectura a ojo identificada sin revalidar con extraer_caso v2.0. El resto que nombra la entrada es hipotético y no se puede medir. Si aparece una lectura vieja, se revalida en el momento.

### B050 — `detectar_firma_mayoria` puede absorber líneas del epílogo — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: La firma del auditor no trae rótulos de epílogo en ninguno de los 5.737 fallos; la hipótesis da 0.

Encabezado del archivo `deuda/B050.md` al cierre:

- codigo: B050
- titulo: "`detectar_firma_mayoria` puede absorber líneas del epílogo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H027, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Hipótesis por lectura de código; acoplado a B047.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B050 — `detectar_firma_mayoria` puede absorber líneas del epílogo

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Se corrió el auditor sobre los 5.737 fallos. Ningún span firma del auditor trae rótulos de epílogo (recurso interpuesto por, tribunal de origen, representado por, profesionales intervinientes). La hipótesis da 0.

### B053 — Parser reimplementa lógica de segmentación del auditor — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Superada por el zonificador del parser (H051); el auditor ya no reproduce el bloque del parser.

Encabezado del archivo `deuda/B053.md` al cierre:

- codigo: B053
- titulo: "Parser reimplementa lógica de segmentación del auditor"
- estado: abierta
- componente: parser
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H030, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Observación de arquitectura de H030, anterior al zonificador del parser (H051); sin re-evaluar.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B053 — Parser reimplementa lógica de segmentación del auditor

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** La observación es anterior al zonificador (H051). Hoy el parser zonifica todo el bloque (6 filas de intersticio en 138.855) y es el auditor el que no reproduce su bloque. El auditor arranca en la línea del catálogo y no en la que fija el parser en 5.881 de 5.894 casos, deja más del 15 % del bloque como catch_all en 948 fallos y no encuentra el cuerpo de mayoría en 599 fallos en que el parser tiene apertura.

### B040 — Auditor emite spans de fallos previos arrastrados — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que emitía como votos del fallo los encabezados del fallo anterior arrastrado (4 en 50). Hoy 329 fallos en el auditor, 0 en el parser. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/B040.md` al cierre:

- codigo: B040
- titulo: "Auditor emite spans de fallos previos arrastrados"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H014, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Del auditor; acoplado a B022.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B040 — Auditor emite spans de fallos previos arrastrados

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** En el auditor, 329 fallos empiezan con un span voto o disidencia antes de la carátula y 390 rompen la disjunción. En el parser hay 0 zonas voto_separado antes de la apertura (ver B044, cerrada en H271).

### B049 — Detector de carátula del auditor falla en carátulas partidas — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que no encontraba la carátula partida en dos renglones (variante A arreglada en H028, B sin diagnóstico). Hoy 981 fallos sin carátula en el auditor. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/B049.md` al cierre:

- codigo: B049
- titulo: "Detector de carátula del auditor falla en carátulas partidas"
- estado: parcial
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H026, H027, H028, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Var-A aplicado y validado (H028, 8 de 8 testigos); Var-B sin diagnosticar.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B049 — Detector de carátula del auditor falla en carátulas partidas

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El auditor no encuentra la carátula en 981 de 5.737 fallos. case_name_indice no depende del auditor.

### B051 — Último voto/disidencia extendido hasta el fin del bloque absorbe epílogo — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que el último voto se extendía hasta el fin del bloque y se comía el epílogo. Confirmada en el auditor (2.165 fallos); en el parser es B214, arreglada en la v56.0. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/B051.md` al cierre:

- codigo: B051
- titulo: "Último voto/disidencia extendido hasta el fin del bloque absorbe epílogo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H027, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Por lectura de código; acoplado a B047.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B051 — Último voto/disidencia extendido hasta el fin del bloque absorbe epílogo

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Confirmada en el auditor. Ningún fallo con votos tiene catch_all final, contra el 78 % de los fallos sin votos, y en 2.165 fallos el último span voto o disidencia trae rótulos de epílogo. En el parser el último voto termina donde empieza el epílogo desde la v47.15 (B210) y la frontera de la firma con el pie se rehízo en la v56.0 (B214).

### B052 — `detectar_caratula` del auditor: carátula partida entre catch_all y span carátula — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que tomaba solo la mitad de una carátula partida (cosmético, PoC validado). Es la misma falla que B049. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/B052.md` al cierre:

- codigo: B052
- titulo: "`detectar_caratula` del auditor: carátula partida entre catch_all y span carátula"
- estado: "diseñada"
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H030, H031, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Cosmético del auditor; PoC validado, falta integrarlo con B054.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B052 — `detectar_caratula` del auditor: carátula partida entre catch_all y span carátula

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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Es la misma falla del auditor que B049 (carátula partida) y no toca ningún CSV.

### B056 — Apertura de mayoría no detectada cuando hay residuo antes de "FALLO DE LA CORTE SUPREMA" — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que no detectaba el cuerpo de mayoría cuando hay residuo antes del FALLO DE LA CORTE SUPREMA (un testigo, bien en el CSV). Hoy 599 fallos en el auditor. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/B056.md` al cierre:

- codigo: B056
- titulo: "Apertura de mayoría no detectada cuando hay residuo antes de \"FALLO DE LA CORTE SUPREMA\""
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H032, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Diferencia entre el auditor y el parser en un caso. **Control sobre el código o los datos (v45.0).** 344_p1695 está bien en el CSV (5 jueces, disidencia); el problema era del auditor.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B056 — Apertura de mayoría no detectada cuando hay residuo antes de "FALLO DE LA CORTE SUPREMA"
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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El auditor no encuentra el cuerpo de mayoría en 599 fallos en que el parser tiene apertura, ni la firma en 478.

### VIS001 — Clasificación robusta de catch_all_inicio en auditar_fallo — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que faltaba separar el catch_all inicial del final. El parser ya lo hace con las zonas residuo_caso_anterior y epilogo. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/VIS001.md` al cierre:

- codigo: VIS001
- titulo: "Clasificación robusta de catch_all_inicio en auditar_fallo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H031, H032, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Del auditor y el visor; sin diseño.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### VIS001 — Clasificación robusta de catch_all_inicio en auditar_fallo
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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El parser ya separa el residuo inicial (zona residuo_caso_anterior) del pie (zona epilogo).

### VIS002 — Tipificación de epílogo como span propio en auditar_fallo — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que faltaba tipificar el epílogo como span propio. El parser tiene zona epilogo desde H184 (B054). El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/VIS002.md` al cierre:

- codigo: VIS002
- titulo: "Tipificación de epílogo como span propio en auditar_fallo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H032, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Bloqueada por VIS001.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### VIS002 — Tipificación de epílogo como span propio en auditar_fallo
**Componente:** auditor / parser.
**Origen:** sesión H032 (referenciado desde B054).
**Nota:** este ítem complementa B054. La clasificación `catch_all_fin`
como `epilogo` requiere primero resolver VIS001 (distinguir inicio/fin
de forma robusta). Una vez resuelto VIS001, el `catch_all_fin` con señal
`Recurso .* interpuesto por` puede tipificarse como `epilogo`.
**Estado del fix:** bloqueado por VIS001.
**Referencias:** B054, H032.
---

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** El parser tiene zona epilogo desde H184 (B054).

### VIS003 — Soporte de rango en --pagina de auditar_fallo — DESCARTADO H271

Cerrada en H271 con `generar_tablero_deuda.py cerrar`. Motivo: Auditor. Decía que faltaba aceptar rangos de páginas en --pagina. Sigue sin hacer. El auditor (auditar_fallo.py) no reproduce el bloque del parser. Arranca en la línea del catálogo en 5.881 de 5.894 casos y ninguna de estas fallas toca un CSV. Desde H244 se audita con el explorador v8.

Encabezado del archivo `deuda/VIS003.md` al cierre:

- codigo: VIS003
- titulo: "Soporte de rango en --pagina de auditar_fallo"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "sin medir"
- magnitud_parser:
- magnitud_sesion:
- sesiones: [H032, H271]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** Pedido de la línea de comandos del auditor; sin diseño.

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### VIS003 — Soporte de rango en --pagina de auditar_fallo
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

**H271, triage de las deudas sin verificar anteriores a H100 (parser v56.0).** Sigue sin hacer.

### M75 — Los cuatro `test_*.py` de `scripts/tests` no cargan — CERRADO H272

Cerrada en H272 con `generar_tablero_deuda.py cerrar`. Motivo: Los cuatro tests arreglados sin tocar ninguna etapa (D20 opción a): detectar_paginas 31, construir_catalogo 19, cruzar_catalogo_y_mapa 10 y clasificador 8 ejemplos, todos pasan.

Encabezado del archivo `deuda/M75.md` al cierre:

- codigo: M75
- titulo: "Los cuatro `test_*.py` de `scripts/tests` no cargan"
- estado: abierta
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "4 archivos de test; 9 pruebas fallaban y 1 archivo no cargaba"
- magnitud_parser: v56.2
- magnitud_sesion: H272
- sesiones: [H230, H268]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

> **Triage H233.** En el tablero viejo figuraba como nueva (H230).

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### M75 — Los cuatro `test_*.py` de `scripts/tests` no cargan

**Componente:** `scripts/tests/` (`test_clasificador.py`, `test_construir_catalogo.py`, `test_cruzar_catalogo_y_mapa.py`, `test_detectar_paginas.py`).
**Origen / fuente del diagnóstico:** H230.
**Diagnóstico / evidencia:** desde `scripts/tests` los cuatro archivos no cargan (`test_clasificador.py` importa `csjnv11`). Corridos desde `scripts/pipeline`, 9 tests fallan. Hoy los tests no cubren nada, y lo que protege al pipeline es el golden y los candados.
**Estado de verificación:** `confirmado_cuantificado` (H230, según el informe).
**Estado del fix:** no diseñado. Hay decisión pendiente, D20. M24 (el runner general de tests) habla de dónde vive cada test pero no registra que no carguen.
**Referencias cruzadas:** M24, M36. H230.

**H268.** Hoy hay otros doce archivos `test_*.py` que sí cargan y pasan, y GitHub los corre en cada PR (`.github/workflows/controles.yml`). Los cuatro de esta deuda quedan afuera de esa corrida por su nombre. Al arreglarlos o borrarlos (D20) hay que sacar sus renglones del flujo.

**H272 (28/12/2026, D20 opción a).** Medido con la ruta corregida: `test_detectar_paginas.py` pasaba 31 de 31; `test_construir_catalogo.py` fallaba 2 de 19 porque esperaba `pagina_fin` = página del siguiente menos uno, como decía la docstring, cuando el código y el catálogo publicado dan la página donde empieza el siguiente (6.129 de 6.129); `test_cruzar_catalogo_y_mapa.py` fallaba 7 de 8 porque `cruzar()` sumó el argumento `mapa_por_archivo` y los estados `ok_cortado_en_indice` y `ok_pg_fin_redirigida`; `test_clasificador.py` importaba `csjnv11`, que ya no existe (la función está en `parser.py`). Arreglo: las cuatro rutas apuntan a `scripts/pipeline`; las dos pruebas del catálogo esperan la página del siguiente; las del cruce se reescribieron contra lo que hace hoy (10 pruebas, dos nuevas para los dos estados); el clasificador importa de `parser.py` y suma una prueba de pytest con sus ocho ejemplos. Ninguna etapa cambia. Toda la carpeta `scripts/tests` pasa junta con pytest.

### B229 — La verificación del sello no ve un archivo canónico nuevo — CERRADO H310

Cerrada en H310 con `generar_tablero_deuda.py cerrar`. Motivo: la verificación compara también la lista de archivos del sello

Encabezado del archivo `deuda/B229.md` al cierre:

- codigo: B229
- titulo: "La verificación del sello no ve un archivo canónico nuevo"
- estado: abierta
- componente: orquestador
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "1 caso visto, csjn_casos_arbitrariedad.csv en H308"
- magnitud_parser: v57.3
- magnitud_sesion: H308
- sesiones: [H308]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

Ninguno registrado.

#### Entrada

##### B229 — La verificación del sello no ve un archivo canónico nuevo

**Componente:** `generar_manifiesto.py --verify` y `correr_pipeline.py --regolden`.
**Origen:** H308, al sumar el CSV número catorce.

**Qué pasa.** `--verify` compara los archivos que están en `_manifest.json`. Si el código declara uno más (`OUTPUTS`), no lo echa de menos y da CLEAN. `--regolden` vuelve a sellar solo cuando `--verify` encuentra diferencias, así que termina bien sin sellar el archivo nuevo. En H308 dio "76 artefactos coinciden" con 77 declarados. Se selló corriendo `generar_manifiesto.py` a mano.

**Resuelto en H310.** `generar_manifiesto.py` 1.20 compara la lista de archivos del sello con la que declara el código y falla, con el nombre, si falta o sobra uno. `--regolden` se corrió con un archivo declarado y sin sellar. Lo detectó, selló y verificó 78. Se revisó además si algún otro archivo había quedado afuera, registrando todo lo que abre la cadena. Faltaba `_meta/catalogo_suplemento_editorial.csv`, que lee `construir_catalogo.py`, y entró al sello.

**Arreglo que se había propuesto en H308.** Que `--verify` compare también la lista de `archivos_que_se_sellan()` con la del manifiesto y falle si falta o sobra alguno.

### B221 — Originarias que deciden la demanda con disposicion no_fondo — CERRADO H312

Cerrada en H312 con `generar_tablero_deuda.py cerrar`. Motivo: las 21 ejecuciones dejan de ser fondo y las otras 7 dicen si se hizo lugar a la demanda o se la rechazó (D44, D45)

Encabezado del archivo `deuda/B221.md` al cierre:

- codigo: B221
- titulo: "Originarias que deciden la demanda con disposicion no_fondo"
- estado: abierta
- componente: derivers
- variables: [disposicion, es_revision_fondo, parte_ganadora]
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "28 fallos (17 con no_fondo y 11 con no_revision_procesal); 0 después del arreglo"
- magnitud_parser: 57.3
- magnitud_sesion: H312
- sesiones: [H264, H312]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

| Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|
| H312 | Pasar los 28 a `no_revision_demanda`, con las 21 ejecuciones contadas como fondo | El operador no aceptó las ejecuciones. Leídos los considerandos, tres ejecutan honorarios o una sentencia ya dictada, y en los juicios ejecutivos la Corte dice que no puede revisar cómo se formó la deuda | BITACORA H312-02 |

#### Entrada

##### B221 — Originarias que deciden la demanda con disposicion no_fondo

**Componente:** `derivar_recursos`.
**Origen / fuente del diagnóstico:** H264 (validación ciega con muestra fresca n380, M19/M20).
**Causa raíz:** `disposicion` buscaba las palabras "demanda", "acción" o "pretensión", y `es_de_fondo` reconocía además otras fórmulas (declarar la inconstitucionalidad, condenar, la impugnación de un acto, mandar llevar adelante la ejecución). El programa marca estos fallos `es_revision_fondo = si`, pero les deja `disposicion = no_fondo`, que contradice el gate. Según el CODEBOOK, la originaria que decide la demanda lleva `no_revision_demanda`.
**Diagnóstico / evidencia:** 331_p1468 y 330_p1927 (impugnaciones de deuda de la Provincia de San Juan contra la AFIP) y 339_p1581 (ejecución fiscal contra Formosa). Detalle en `estadisticas/validacion/fresca_n380/adjudicacion_n380.csv`. Medido en el corpus en H264 (parser 55.1). Son 17 fallos con `es_revision_fondo = si` y `disposicion = no_fondo`, todos originarios que deciden la demanda. Hay 12 ejecuciones fiscales, 3 impugnaciones de deuda, una declaración de inconstitucionalidad (334_p1162) y una condena (348_p1686). Casos en `estadisticas/validacion/fresca_n380/medicion_corpus_B219_B222.csv`.
**Estado de verificación:** `confirmado_cuantificado`.
**Validador propuesto:** contar en `csjn_casos_recursos.csv` las filas con `es_revision_fondo = si` y `disposicion = no_fondo`.
**Medición de H312 (parser 57.3).** Además de los 17 hay 11 con `no_revision_procesal`: nueve ejecuciones, porque la regla leía "excepción", y 338_p1356 y 338_p1389 (Santa Fe contra el Estado Nacional). De los 28, 21 son ejecuciones.
**Estado del fix:** aplicado en H312 (`clasificador_disposicion` 1.23, `derivar_recursos` 1.3; D44 y D45). Las 21 ejecuciones dejan de ser fondo. Los otros siete dicen si se hizo lugar a la demanda o se la rechazó. `leer_demanda` es la única función que lo lee y `es_de_fondo` se apoya en ella. Lo controla `scripts/tests/test_originarias_demanda.py`.
**Referencias cruzadas:** H264. B136. M19, M20. Sin ID histórico.

### M94 — La app de consulta carga las tablas enteras en memoria; pasar a consultas con DuckDB sobre los mismos CSV — DESCARTADO H322

Cerrada en H322 con `generar_tablero_deuda.py cerrar`. Motivo: DuckDB no gana sobre devolver la memoria que sobra al cargar, que es lo que hace la app 0.16. Volver a mirarlo si se suman tablas mucho más grandes, como los textos completos de los fallos

Encabezado del archivo `deuda/M94.md` al cierre:

- codigo: M94
- titulo: "La app de consulta carga las tablas enteras en memoria; pasar a consultas con DuckDB sobre los mismos CSV"
- estado: abierta
- componente: herramientas
- variables: []
- toca_tesis: "no"
- bloquea_republicar: "no"
- magnitud: "pico de 658 a 707 MB con dos descargas a la vez (690 MB garantizados)"
- magnitud_parser: 58.0
- magnitud_sesion: H319
- sesiones: [H319, H322]
- decision_pendiente:
- sin_verificar_desde:
- alias: []

#### Intentos descartados

| Sesión | Qué se probó | Por qué se descartó | Relato |
|---|---|---|---|
| H322 | Consultar Históricos, Acordadas y Resoluciones con DuckDB 2.0.1, afuera de la app | No gana sobre devolver la memoria que sobra al cargar. Con las tres tablas suma 117 a 129 MB después de buscar contra 118 a 120, y pide una dependencia y un archivo temporal | BITACORA H322-02 |

#### Entrada

##### M94 — Consultar con DuckDB en vez de cargar las tablas enteras

**Componente:** la app de consulta (`scripts/consulta`).
**Origen:** H319. El operador pidió anotarlo sin implementar.

**Problema.** Históricos, Acordadas, Resoluciones y Votos leen sus CSV con pandas y los dejan en memoria. Filtrar y descargar deja solo las columnas que se ven. Streamlit garantiza 690 MB y publica un límite de 2,7 GB.

**Propuesta.** Consultas con DuckDB sobre los mismos CSV, sin cargarlos enteros en memoria y sin cambiar ni duplicar los datos. Empezar por las tablas más pesadas. Por peso en disco son los históricos (30 MB), la base por juez (30 MB) y las resoluciones (28 MB).

**Memoria medida en H319.** Copia local, parser 58.0, app 0.13. Memoria residente del proceso.

| Qué | Memoria |
|---|---|
| Navegando Votos, Históricos, Acordadas y Resoluciones, pico en tres corridas | 517 a 558 MB |
| Lo mismo más dos personas en la base por juez | 540 a 587 MB |
| Dos descargas a la vez de 26.569 filas de la base por juez, pico en tres corridas | 658 a 707 MB |
| Lo mismo armando el CSV con pandas (descartado en la sesión) | 781 MB |

En una corrida de la misma sesión, con cada pestaña abierta una detrás de otra, la memoria pasó de 259 MB con Votos a 405 con Históricos, 357 con Acordadas y 461 con Resoluciones.

**Lo medido en H322.** Las tablas guardadas pesan unos 113 MB entre todas. El resto es memoria que se pide para cargarlas y que el proceso no devolvía. Cuánto suman las tres tablas de búsqueda juntas, afuera de la app, en dos corridas por variante.

| Variante | Pico al cargar | Después de buscar |
|---|---|---|
| pandas, como en la app 0.15 | 285 a 287 MB | 229 a 232 MB |
| pandas, devolviendo la memoria | 272 a 273 MB | 118 a 120 MB |
| DuckDB sobre un archivo armado al momento | 243 a 246 MB | 125 a 129 MB |
| DuckDB, devolviendo la memoria | 245 MB | 117 a 119 MB |

- Las 26 búsquedas de la prueba dieron las mismas filas en el mismo orden. Una búsqueda con tilde en Resoluciones tarda de 50 a 75 ms con los dos.
- DuckDB directo sobre el CSV de Resoluciones tarda de 1,2 a 1,3 segundos en esa misma búsqueda. El archivo temporal tarda unos 5 segundos en armarse por cada tabla grande.
- DuckDB no se probó dentro de la app.

**Estado del fix:** DuckDB descartado por el operador en H322. La app 0.16 devuelve al sistema la memoria que sobra (`soltar_memoria()` en `app.py`). En la app entera, con dos descargas a la vez, el pico pasó de 630 a 703 MB a 544 a 602 MB, en una copia en Linux. En el servidor público no está medido.
**Cuándo volver a mirarlo:** si se suman a la app tablas mucho más grandes, como los textos completos de los fallos. DuckDB evita tener las tablas en memoria, y eso recién pesa cuando las tablas guardadas son la parte grande.
**Referencias cruzadas:** BITACORA ya tenía la idea de una vista DuckDB o SQLite de solo lectura sobre los CSV, para buscar en los textos. Es otro fin.

<!-- H232:agregado:inicio -->
## Resúmenes de sesión del encabezado de DEUDA_TECNICA.md y Constancia H184

Los resúmenes de sesión que estaban encadenados en el encabezado de `DEUDA_TECNICA.md` y la Constancia H184 (encabezado histórico) se mudaron acá en H232, sin cambios y en el orden en que estaban, del más nuevo al más viejo. Cada uno tiene su línea en el índice de `DEUDA_TECNICA.md`.
<!-- H232:agregado:fin -->

**Última actualización:** 2026-12-05 (H231 — candado de documentación `scripts/tests/check_documentacion.py` v0.2 (solo lectura) con tres tablas en `_meta/documentacion/` (variables con archivo de origen y universo, cifras declaradas, versiones históricas); `correr_pipeline.py` 1.1 → 1.2 (el candado corre después del manifest y frena en `--regolden`; el corpus-drift pasa de abort a alerta); `actualizar_codebook.py` 0.1 → 0.2. Parser, derivers y outputs canónicos sin cambios, sin regolden. M78 nuevo: 20 discrepancias conocidas (18 cifras del README medidas sobre entradas, tipo de `dictamen_presente`, κ de `reenvia` en CODEBOOK §8) y 25 variables con valor en los sumarios. Pendiente del operador: las decisiones de M78. // H229 — **Votos firmados por varios jueces: B193 CERRADO, opción C por decisión del operador. Pipeline TOCADO: `parser.py` v44.1 → v45.0 (MAJOR, columna nueva `voto_firmantes` en `csjn_casos_votos.csv`), `extraer_normas.py` v1.1 → v1.2, `validar_m68.py` v0.1 → v0.2 (candado por juez); regolden y re-sello del manifest HECHOS por el operador en disco local (los 6 sha esperados reproducidos, golden == producción, manifest 65 artefactos [CLEAN], M68 por fallo 11 PASS, M68 por juez 36 PASS, M55 5).** Superficie con grabadora sobre una corrida real de v44.1: 2885 headers de voto o disidencia, 792 con dos o más jueces de la tabla en 762 fallos, 957 co-firmantes sin marcador (las cifras de H227 sobre v43.3 se sostienen). 82 headers leídos en el tomo (muestra estratificada con semilla 229, 54, más todos los que no cerraban contra la firma al pie): ninguno nombra a un juez que no firma el voto. Flip-set sellado contra v44.1: 950 filas de votos en 761 fallos ganan `texto_voto`, `wc_voto`, `tipo_voto_sep` y `fragmenta_ratio`; 2 celdas de `posiciones` (330_p4399, 344_p2441); 0 celdas fuera del set; textos, zonas, editorial, epílogo, partes, materia y recursos idénticos; normas 1 celda (329_p5157). Posiciones propias sin texto 1004 → 57. M68 por fallo 11 = 11, M55 5 = 5; M68 por juez nace con línea de base 36 filas en 25 fallos. Decisión del operador sobre M67: «en disidencia parcial» queda como categoría propia y M67 se informa de las dos maneras (20 fallos dependen de la regla). Nuevos: B198 (contradicciones del tomo entre header y firma, con 330_p4399 nuevo) y M71 (control suma de votos distintos = `wc_votos`). **Próxima sesión, en este orden:** leer los 16 fallos de «parcial» contra «no parcial» (24 filas del candado por juez) y decidir si el header pisa a la firma; B188 (9 co-firmantes de headers conjuntos que la tabla no lee, más los 12 individuales); P4, B196; P5, B186; M70 antes de republicar en Dataverse.)

**Anterior:** 2026-11-22 (H228 — **Firmantes que la tabla de jueces no leía: B194, B195, B187, B182 y B185 CERRADOS. Pipeline TOCADO: `_meta/jueces/jueces_csjn.csv` 92 → 110 filas (11 commits de dato) y `parser.py` v44.0 → v44.1 (MINOR, dos guardas con flip-set vacío); regolden y re-sello del manifest HECHOS por el operador en disco local (los 6 sha esperados reproducidos, manifest 65 artefactos [CLEAN], M68 13 → 11 PASS, M55 5, censo de sjconsulta con 1 fallo de conjueces faltantes sobre 18).** Superficie única sobre el `firma_raw` publicado (5724 fallos con firma, `parse_firma` reproduce `jueces` y `jueces_desconocidos` en los 5724): 125 piezas no reconocidas en 88 fallos, 94 ruido de epílogo; segundo barrido de firmas impresas fuera del panel publicado, +3 fallos. Adjudicación leída en el tomo (36 filas) y contrastada con sjconsulta (31 fallos, 26 con jueces nombrados, 0 contradicciones) y con dos sentencias originales (348_p708, 346_p319). Censo inverso desde sjconsulta (40 conjueces nombrados; faltantes en 18 fallos): 17 ya adjudicados, 0 casos nuevos de la familia. Decisiones del operador: entran los 18 conjueces sin fila; las formas descubiertas se toman como variantes de nombre, incluidas las erratas del tomo y "Rosatti Horacio" (única aparición, documentada); "Jorge Morán" (339_p323) queda afuera por identidad sin confirmar; la tabla va antes que el código. FLIP-SET SELLADO 29 fallos, 0 fuera del set, 343_p1457 idéntico. M68 13 → 11 y M55 9 → 5, sin altas.)

**Anterior:** 2026-11-22 (H224 — **Sesión read-only, pipeline INTOCADO: 0 scripts de la cadena, 0 `__version__`, 0 outputs canónicos; parser v43.3; manifest sin re-sello.** Agenda que dejó H221. U1: 343_p1762 (Lorenzetti) a B182 en `adjudicacion_sjconsulta_h221.csv`; la línea citada L12264 era `linea_fin_real`, la firma está en L12093-12094. U2: 332_p1394, 346_p931, 344_p174 eran discrepancias de CONJUNTO, no de disidencia parcial; leídas, las tres `error_sj`. M67 recomputado sobre v43.3 (306/2175 → 310/2187). U3: B179 medido, `scripts/validacion/superficie_b179.py` v0.6 + `adjudicacion_b179_h224.csv` (56 posiciones en 38 fallos, todas publicadas como mayoria; piso). U4/U5 superficies de tesis en `scripts/diagnostico/H224/` (gitignoreado). B190 nuevo. U6 pendiente de datos del operador.)

**Anterior:** 2026-11-22 (H226 — **B184 y B180 (b) CERRADOS, M68 con script y candado. Pipeline TOCADO: `parser.py` v43.1 → v43.2 (U2, B184) → v43.3 (U3, B180 (b), MINOR por decisión del operador), dos commits en la rama `h226-headers-posiciones`; golden y manifest PENDIENTES de regolden en disco local del operador.** U1: `scripts/validacion/validar_m68.py` v0.1 (invariante header × `posiciones` sobre canónicos, `--baseline`); pool de la auditoría 26 → **20** sobre v43.1 (los 5 B181 nombrados ya no violan; el 26.º nunca fue nombrado); los 20 adjudicados LEYENDO el tomo (`adjudicacion_u1.csv`, H226/): B180 (b) genuino 4 (344_p1444, 348_p1505, 347_p2160 y **344_p441, que la auditoría había rotulado FP B166**), "(SU VOTO)" sin "según" 2 (B185 nueva), contradicción interna del tomo 2 (329_p4524, 330_p2655, ya no "truncadas"), documento ajeno dentro del bloque 6 (B186 nueva; 2 con panel publicado incorrecto), conjueces con apellido primero 2 (B187 nueva), firma espuria desde el resolutivo 1 (B189 nueva), conjueces fuera de la tabla 1 (339_p323), FP conocidos 2 (B169, B173). U2: superficie corpus-wide con el parser real 17 headers sin juez en 15 casos, B184 = 2; flip-set sellado 2 (8 celdas de votos), 0 fuera; los otros 15 → B188 nueva. U3: cuatro guardas medidas por separado sobre 2864 marcadores (g1 2852 · g2 2853 · g3 2864, vacua · g4 2687); la cuarta (ningún otro panel firmado entre dispositivo y header, `_otro_panel_entre`, predicado `_parsea_panel` extraído de `panel_cprima`) es NUEVA respecto del prompt y frena 5 FP de otro documento que las tres originales dejaban pasar (con 3 guardas se movían 16 marcadores; con 4, 11). Flip-set sellado 11 jueces / 10 casos, `voting_pattern` 7, 0 fuera del set, textos/zonas/editorial byte-idénticos; 7 genuinos + 3 curados por rebote con constancia (330_p452, 330_p472, 348_p708). Candado M68 20 → **13**, 0 altas; baseline `output/validacion/m68_pool_baseline.csv`. Conteos post-U3 (clon): vp unánime 3513→3507, según su voto 758→762, disidencia 1120→1121, mixed 304→305; `posicion` mayoría 24.107→24.096, según su voto 1571→1579, en disidencia 2023→2026, parcial 237.)

**Anterior:** 2026-11-22 (H225 — ver el bloque H225 en BITACORA; B177 y B178 CERRADOS, parser v43.0/v43.1, regolden y manifest [CLEAN] 65 en disco del operador.)

**Anterior:** 2026-11-21 (H223 — **FABLE-02, implementación. Pipeline TOCADO: `parser.py` v42.1 → v42.2 (U1, B019) → v42.3 (U2, B181), dos commits, PR #1 mergeado en `main`; golden y manifest PENDIENTES de regolden en disco local del operador (`correr_pipeline.py --consciente` / `--regolden`).** Harness A/B sobre `parser.main()` real, brazo A byte-idéntico a lo publicado y al golden (sha256, 5 CSV). **B019 CERRADO:** superficie en disco 40 casos (22 A + 7 B + 11 C) = sandbox; corpus-wide 1571 pares, censo de 103 continuaciones distintas 100 % firma; helper `_es_continuacion_firma` en el caller con techo extraído a `_limite_adelante_fin_real`; flip-set sellado 40, 0 fuera del set, `n_jueces` +1 en 38, sub-clase firma-de-voto-separado 2 (330_p963, 330_p1564), `voting_pattern` flip único 338_p1060, `is_full_bench` 16 por aritmética. **B181 CERRADO:** superficie en disco **12** (no 10: + 329_p500, 329_p5913, guion de corte); `RE_CALIFICADOR_FIRMA` con `(su|mi)` y puntuación opcional; deshifenado SOLO en la ventana del calificador (`_normalizar_ventana_calificador` = `_unhyphenate` + borrado del U+00AD pegado, que `_unhyphenate` L627 NO cubre); la variante de la DEUDA (deshifenar `firma_raw` entero) DESCARTADA con dato (regresión 329_p4426 vía gate `nj_dedup` de `panel_cprima` + 31 `jueces_desconocidos` ajenos); flip-set sellado 12, 0 fuera del set, `voting_pattern` corregido en 5. B180 (a) cerrada por absorción. Conteos: casos 5894 (5703 fallos + 191), votos 27.900 → 27.938 (+38), zonas 138.062, editorial 152; vp unánime 3519→3513, según su voto 755→758, disidencia 1117→1120, mixed 304, sin firma 8. U3 (B179) NO hecha, decisión del operador (costo vs. 4 testigos). Visto, no abierto: `test_*.py` de `scripts/tests/` importan `csjnv11` inexistente; apellidos de jueces partidos con guion en firma real sin medir.)

**Anterior:** 2026-11-21 (H222 — **Sesión read-only, pipeline INTOCADO: 0 scripts de la cadena, 0 `__version__`, 0 outputs canónicos; parser v42.1; manifest sin re-sello.** Auditoría externa de solo lectura de la familia de la firma, rotulada **FABLE-01** (informe `informe_auditoria_firma.docx`, fuera del repo). Corrió en un sandbox sobre un clon del commit `aa4c742`, con el parser importado como fuente única de los predicados; **sus superficies son preliminares hasta reproducirlas en disco local (Gate 4)**. Los testigos citados se leyeron con texto. **B019** causa raíz diagnosticada (los patrones de `jueces_csjn.csv` exigen nombre y apellido; la continuación de firma es invisible para `linea_es_firma_de_juez` y corta `linea_fin_real` por tres caminos), superficie 40 casos, fix diseñado. **B180 (a)** no es corte de frontera, se reclasifica a **B181** (calificador deforme, 10 fallos). **B177** el fix exige también `has_disid`. **B178** 5 fallos listados. **B179** superficie candidata y propuesta de marca aparte. **Nuevos** B181, B182, B183, B184, M68. **Correcciones de constancia** 343_p1762 no es B019 (es B182) y 339_p1648 ya no exhibe B019. Numeración acordada con el operador, H223 = implementación FABLE-02 (B019 y B181), H224 = la agenda que H221 dejó como PROMPT_H222.)

**Anterior:** 2026-11-21 (H221 — **Sesión read-only, pipeline INTOCADO: 0 scripts de la cadena, 0 `__version__`, 0 outputs canónicos; parser v42.1; manifest sin re-sello.** sjconsulta (base de sumarios de la Secretaría de Jurisprudencia) evaluada como SEGUNDO CODIFICADOR externo → **M66 (nuevo)**. Serie completa 2016-2026 (cruce_sjconsulta v0.3, en `scripts/validacion/`, con capa funcionarial): 8390/8461 posiciones juez×fallo de titulares coinciden con la Corte (99,2%), ningún año bajo 98,8%; cobertura completa salvo mayo 2023; κ (2016+2017+2019) = 0,970. Discrepancias adjudicadas con texto. Del corpus: disidencia parcial publicada como "en disidencia" (12 posiciones en 11 fallos) → **B177 (nuevo)** · "por su voto" sin normalizar (5 líneas) → **B178 (nuevo)** · firma partida "Juan ⏎ Carlos Maqueda" pierde al juez, 3 testigos nuevos → **B019 actualizado**. De SJ: conjueces en bloque genérico unánime (342_p1847, 342_p459), juez que no firma incluido (342_p122, 339_p1254), página de la sentencia en vez del inicio (342_p1625). Hueco único: mayo 2023 (respuesta truncada por el servidor en el mismo punto aun por semanas; 18 fallos). Abril 2016 y junio 2018 entraron con la v0.3. Definición: el corpus llama "mayoria" al voto que encabeza aunque tenga una sola firma → **M67 (nuevo)**. CHANGELOG sin entrada (sesión sin cambios de pipeline, regla H220). **Cierre (21/11 noche):** κ de votos reproducible y commiteado: 2006-2026, 2480 fallos, 10281 posiciones, κ 0,960 [0,950; 0,969] (`output/validacion/kappa_sjconsulta.csv`); B179 y B180 nuevos; M67 medido; secretaría solo desde ~2015 (2006-2015 = MIGRACION). Próxima sesión: PROMPT_H222.)

**Anterior:** 2026-07-29 (H220 — **Sesión de SUPERFICIES read-only + cierre real de H219. Pipeline INTOCADO: 0 scripts de la cadena, 0 `__version__`, 0 outputs canónicos; parser v42.1 sin cambio; manifest [CLEAN] 65 vigente SIN re-sello.** **(0) Cierre real de H219 (M63, TERCERA ocurrencia):** los 2 commits declarados estaban SIN emitir (HEAD en docs-H218). Candados verificados en disco ANTES de emitir: casos 5894×40 · fuente v1 3821/fallback 1151/vacio 922 · golden==producción `59f2c4792262` · manifest [CLEAN] 65. BITACORA reparada: fence huérfano L20014 borrado (la entrada H219 entera renderizaba como bloque de código) + bloque H219-07 «Estado final» escrito CONTRA `git status` (regla M63), con constancia: adjudicación fina ⊆73 de los derivers SIN hacer — normas 13.908→13.911 (+3, sha `5adc4b9cdead`) · materia `56d5b601017a` · partes `df83ac2b7803`, movidos sin adjudicar. Commits emitidos, árbol limpio; push pendiente al cierre. **(1) B170 — validador EJECUTADO, pool SELLADO:** `superficie_ivi_b170.py` v0.3 (H220/; fuente única `_hdr_tipo_wrap`/`detectar_votos_disidencias` importados; `lineas_excluir` reconstruida de zonas.csv — invariante bajo relabel A1 por construcción; E0 5737/5737 · E0'' [OK] · E1 sin-zonas 191 == `sumario_con_link` 157 ∪ `sumario_editorial` 34): **2879 matches = prev_cerrada 2231 · prev_abierta 647 · prev_fallos 1** (la sub-clase LITERAL del testigo 348_p728 — «(Fallos:» colgante — es cardinalidad 1 corpus-wide); 648 sospechosas en 612 casos; **el ivi se mueve en 496 casos si la clase cae, 496/496 con techo T1/T2 activo** = cota superior, sin adjudicar. Consumidor extra leído en código: guard de vp L4504. **(2) B171 — validador EJECUTADO (nivel voto), pool SELLADO como COTA INFERIOR:** `superficie_remision_b171.py` v0.1 (H220/; clasificador real importado; cabeza=`texto_voto[:4000]` ⊆ el `[:5000]` publicado → réplica exacta desde votos.csv; E0 27.900/27.900): **75 matches** = F1 43 (32 hoy `indeterminado`; **riesgo B067 MEDIDO: 16/43 en contexto precedente/ambos**) + F2 16 + F3 16/15. Testigos 4/4 adjudicados con texto: CERO votos separados en los 4 — sus fórmulas viven en el considerando de MAYORÍA → **B171 tiene DOS NIVELES** (voto medido / mayoría SIN medir; consumidores M58, tesis-H2, `lectura_dictamen`). 339_p1683 = variante NUEVA «cuyos términos SE DAN POR REPRODUCIDOS» + **soft hyphen `\xad` que parte «dic­tamen»** y enmascara fórmulas YA cubiertas (la cabeza no se des-guiona, L1965). **Correcciones de constancia:** (a) al registro H219: los «stub 191 exentos» de `poc_z_caption` son `sumario_con_link` 157 ∪ `sumario_editorial` 34 — los 34 SÍ se evalúan en producción; (b) la cita de 339_p1683 en B171 era laxa. **Constancias de método (asistente, 5):** contador de líneas físicas por filas CSV · `csv.reader` sin `field_size_limit` · corrida pedida con el dato ya demostrado por sha · gate de stubs NO replicado en v0.1 (lección poc_z_caption/H219 REPETIDA) · E1 v0.2 postuló identidad falsa stubs==sin-zonas, corregida con dato. Candidatas para la próxima: **adjudicación estratificada de `prev_abierta` (647/612 — decide B170)** · **B171 nivel-mayoría** (hermana barata, + des-guionado) · unidad 3 del PROMPT_H220 (título de cabeza/Eje A) · B175+B176 · decisiones del operador: validación H208 (NO abandonada — verificar primero campos del baseline) y M62 · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-27 (H219 — **frente C, clase Z_caption_anidado CERRADA: parser v42.0→v42.1 (MINOR, precedente B135/H172), ciclo completo, manifest [CLEAN] 65; B173 validador (i) EJECUTADO: GAP HUÉRFANO.** `extraer_caratula_v1`: cierre por CLASE PAR de la comilla de apertura + guard de captura no vacía + fallback `_extraer_caratula_v1_legado` verbatim (patrón D2/H201: todo flip tiene cierre genuino) + `_acotar_primera_causa` GATEADA a capturas que ARRANCAN con comilla (decisión del operador: el campo lleva la CAUSA LÍDER, denominación SJ-CSJN — el expediente del titular ni figura en el caption; corte en ’+separador, fallback separador+patrón de expediente para la ’ perdida de 337_p1006). El anidamiento es CONVENCIÓN de acumulados (cada causa en simples dentro del caption en dobles, 5 tomos), no OCR — el OCR agrega ruido encima (” impresa como “ en 330_p2414, «““» duplicada en 339_p841). CONTRATO DEMOSTRADO celda a celda (`verificar_h219.py` v2, H219/, **[CLEAN] 7/7**, PRE de git HEAD extraído vía `cmd /c`): columnas tocadas EXACTAS {case_name_cuerpo: 73, case_name_cuerpo_fuente: 15} · casos con diff == baseline 73/73 · valores y transición de fuente 73/73 · conteo fuente 3806/1160/928 → **3821/1151/922** (v1 +15 = 9 del fallback + 6 del vacio) · barrido completo 5894×40 sin diffs fuera. FLIP-SET SELLADO 73 (`poc_z_caption.py` v0.2, H219/, baseline `poc_z_caption_baseline.csv`; E0/E0'' 5658/5658 con los DOS gates de producción replicados — stub 191 + apertura None 45 EXENTOS): **58 reparaciones-v1** (A prefijo de B 58/58 — la captura truncada en comilla simple interna se EXTIENDE al cierre real: apóstrofos D'Amore/O'Donnell/Moliné O'Connor/Brink's, apodos citados 'El Sol'/'El Día', acumulados rituales completos) + **9 Z_a_valor** + **6 Z_rama_vacio**. **CORRECCIÓN DE SUPERFICIE a H218: la clase Z real es 15, no 9** — la superficie solo clasificaba `cuerpo != ""`; los 6 de la rama vacio eran invisibles (firma inequívoca: fuente=vacio ∧ legacy==""). RIPPLE DE DECISIÓN VACÍO, medido (`poc_z_ripple.py` v0.1, brazos con es_originaria/classify_queja/es_revision_fondo REALES sobre los 73; candados E0 4× 73/73): is_originaria 0 · es_queja/queja_resultado 0 · tribunal_origen_status/is_merit/tipo_voto_sep 0 · **clave n300 INTACTA** (0 del flip-set en el n300; ausente de git status post-build_m20) → sin acople M43. Byte-idénticos DEMOSTRADOS POR SHA (== sello H218): textos `f2dcf8fa46f3` · votos `5df40a20cfd5` · zonas `0a5b1b650d47` · editorial `30a6da652e3a`; casos `46abe17fe666`→**`59f2c4792262`**. Derivers re-derivados con movimiento ⊆73 (dirección INVERSA a H218 — la concatenación carátula GANA contenido): materia cobertura 77,5%→**77,7%** · partes recurrente_ok 3897→**3899** (+62 vía carátula, mérito 90,6%) · normas ámbito carátula 393→**396 pares** (72 normas / 382 casos); epilogo/recursos byte-idénticos. Regresión propia post-fix: E0 5658/5658 + **flip-set VACÍO**; E0'' mismatch == los 73 exactos (la réplica A' es v42.0 — esperado, patrón H217-U2; la expectativa enunciada «E0'' limpio» estaba mal, constancia menor). **B173 SELLADO por dump L26315-26350 de 329.2: GAP HUÉRFANO COMPLETO, no bleed** — el Rojas genuino [26324-26347, 0-based] no lo posee ningún bloque (2063 fin_real 26323; Vignolo inicio 26348 INTACTO); trae V1 canónica ritual; bonus: el bloque de 2063 DUPLICA la cola de Rusillo que 2062 ya posee (ambos fin_real 26323, solape fin_extendido). Sigue PARKING. **POOL LATENTE anotado → B174 (nueva):** 6 fallos con apertura None gateados por L4193 donde V1 dispararía desde 0 (329_p988, 329_p1930/B165, 329_p4862, 331_p1592, 334_p1193, 346_p1241/testigo-B106). **TRES CONSTANCIAS DE MÉTODO (todas del asistente):** (1) el comando de extracción del PRE usó `git show | Out-File` en PowerShell → PowerShell re-decodifica el stream con la codepage de consola → mojibake de todo no-ASCII (C3/C5 espurios con miles de celdas «tocadas» en columnas con tildes; vía correcta `cmd /c "git show … > file"`); (2) `verificar_h219.py` v1 con ⊆ en prints sin `errors="replace"` → UnicodeEncodeError bajo redirección, clase H174 — entregado auto-testeado pero SIN test bajo redirección; v2 con patrón H174 + lectura utf-8-sig, auto-testeado 5/5 incl. control que reproduce el crash; (3) el candado C6 esperaba `vacio 928→913` — error aritmético: restaba los 15 migrantes completos del vacio cuando migran 9 desde fallback y 6 desde vacio (913 ni sumaba 5894); la cifra errada estaba TAMBIÉN en el changelog de `parser.py`; ambas corregidas pre-commit (hash post-fix `cda9b0fe0884bd42…` verificado por certutil). Pendientes siguen: B168 residual 329_p5741 · B173 (parking, gap adjudicado) · B169 · B170 · B171 · **B106 (6 recuperados H219, vacio 922; testigo 346_p1241 → B174)** · **frente C restante = 32 recuperables (B 15 · F1 10 · S 6 · E 1) sobre techo 1119 — Z CERRADA** · **B174 (nueva: gate L4193 apertura-None suprime V1, pool 6)** · **B175 (nueva: `_RE_SOBRE`/343_p1237)** · **B176 (nueva: `RE_CONECTOR_CARATULA_V` FP de inicial media)** · título-de-cabeza/Eje A (potencial 2578 sin medir) · borrado de `case_name_cuerpo_legacy` (decisión propia) · M57 · M61 · M62 · M63 · M64 · M65 · relabel terminal · validación operador H208 · M43 ÚLTIMA.)

**Anterior:** 2026-07-26 (H218 — **B172 CERRADO: parser v41.0→v42.0 (MAJOR, schema de casos.csv 39→40), ciclo completo, manifest [CLEAN] 65. Sale el `or` de L4169 — `case_name_cuerpo = extraer_caratula_v1` y punto — y entra la columna de procedencia `case_name_cuerpo_fuente` ∈ {v1, fallback, vacio}.** CONTRATO DEMOSTRADO celda a celda (`verificar_h218.py`, H218/, [CLEAN] en los 6 candados, PRE extraído de git HEAD): schema 39→40 con la única columna nueva · `fuente` v1 **3806** / fallback **1160** / vacio **928** · `case_name_cuerpo` vaciada en **1160 filas exactas, 0 a otro valor** · ese set == `fallback_real` de la superficie, exacto · **0 diffs en las otras 38 columnas viejas** · las 11 `v1_coincidente` conservan su carátula. Byte-idénticos DEMOSTRADOS POR SHA (mismos hashes que el cierre H217): textos `f2dcf8fa46f3` · votos `5df40a20cfd5` · zonas `0a5b1b650d47` · editorial `30a6da652e3a`; casos `d22dd411f633`→`46abe17fe666`. Clave n300 **byte-idéntica** (`build_m20` corrido, ausente de `git status`) → blind vigente, SIN acople con M43. (1) **Pendiente (g) de H215 respondido:** rinde de `derivar_partes` sobre la rama = «ninguna» 75,9% · «solo una» 20,6% · «ambas» 3,5%; los buckets de capa carátula dan 107 en v1, **1 en fallback**, 0 en vacío — y la causa es estructural: `RE_MARK_CARATULA` es `.match()` anclado en `^(?:Recursos?|Queja)` case-sensitive, imposible de satisfacer por un string de la rama. Único costo: `347_p357` (Gil Domínguez) pierde `recurrente` vía `_match_letrado_caratula` (L531), que no exige el marcador ritual y solo pide ` c/ ` — superficie de esa vía = 513 filas, disparó 1 vez, TP. (2) **CORRECCIÓN DE CONSTANCIA a la propagación de H214: no eran tres consumidores sino CINCO.** El grep sobre `scripts/{pipeline,validacion,tests}` suma `derivar_materia` (L91 columnas requeridas, L524 `caratula = case_name_cuerpo + " " + case_name_indice`) y `extraer_normas` (L17/L90/L136, ámbito `caratula`, idéntica concatenación). Ninguna variable de votación lo consume — eso sigue en pie. (3) **CORRECCIÓN DE CONSTANCIA a (c) de H215 — la enmienda ★ era FALSA.** El «34/34 = 100% contra 20,1% de base» se leyó como dependencia mecánica y es **correlación**: las 34 son originarias genuinas y el texto lo dice solo (señales 1/2/4 de `es_originaria` disparan en 33/34; la 34ª por la señal 5). Causa: en `es_originaria` las señales 1 y 2 se evalúan ANTES que la 3 (L1633-1639), y en esta población el considerando dice «competencia originaria» o cita el art. 117 — la carátula nunca llega a decidir. (4) **FLIP-SET DEL CICLO = VACÍO, medido** (`poc_b172_flipset.py` v0.1, H218/, brazos A/B con `es_originaria`/`classify_queja`/`es_revision_fondo` reales sobre el bloque reconstruido; candados E0 orig/queja/merit **1171/1171**): `is_originaria` 0 flips · `es_queja`/`queja_resultado` 0 flips · 0 ripple a `tribunal_origen_status` (columna que la entrada NO declaraba, L4309-4316), `is_merit_decision` ni `tipo_voto_sep` · **clave n300 INTACTA** (0 casos del flip-set en el n300, y `build_m20` proyecta columnas nombradas: la columna nueva es invisible por construcción) → sin acople con M43. (5) **PARTICIÓN VIEJA CONTAMINADA:** `cuerpo == legacy` daba 1171, pero correr `extraer_caratula_v1` real sobre el bloque sella **fallback_real 1160 + v1_coincidente 11** (V1 disparó y `find_case_name` devolvió la carátula del MISMO caso desde el dictamen). La columna de procedencia deja de ser burocracia: sin ella la rama no es auditable. (6) **Superficie del frente (C)** (`superficie_c_v1.py` v0.2, H218/, candado E0 V1-real==""): por qué V1 no dispara — `F2_otra_formula_SIN_caratula` **1089 (93,9%) con `ritual: 0`** (la apertura «Autos y Vistos: / Por los fundamentos del dictamen…» NO NOMBRA LOS AUTOS: techo estructural, no hay nada que ensanchar) · `G` 30 · `B_formula_sin_dos_puntos` 15 · `F1_otra_formula_CON_caratula` 10 · `Z_caption_anidado` 9 · `S_formula_singular_u_ocr` 6 · `E_caratula_sin_comillas` 1 → **recuperable ≈41, techo 1119**. `Z_caption_anidado` = bug del reconstructor: con caption anidado `Vistos los autos: "'X'; Y"` V1 abre en la comilla doble y encuentra la simple en posición 0 → `acumulado[:0] == ""`; la fórmula matchea perfecto y devuelve nada. (7) **Derivers medidos:** `normas.csv` 48 filas cambian / **18 pares desaparecen**, todos `ambito=caratula`, INERTE para la cascada (doble filtro L506-511 de `derivar_materia` solo admite considerando y dictamen) — y de paso queda medido que cambiar `extraer_normas` para leer solo el índice costaría **106 pares legítimos** de la rama v1: se arregla el campo, no el consumidor. `materia.csv` **87 filas** (`poc_b172_materia.py` v0.1, candado E0 5894/5894) = **61 reparaciones · 4 costos · 19 no-ops · 2 dudosos**; 45/53 de las que pierden materia tenían string de OTRO caso. **COSTOS ACEPTADOS 4:** `329_p1243` Blomqvist · `330_p1183` Pavicich · `331_p357` Lawny (los tres pierden `objeto(1)`: el `s/ objeto` vive solo en el cuerpo porque el índice está en forma invertida de catálogo) · `331_p125` Correa («ESTADO NACIONAL» en el cuerpo, «E.N.» en el índice). `343_p1386` Alessandria NO es costo sino **reparación**: el fragmento «PROVINCIA de BUENOS AIRES» sin el «Banco» delante burlaba `_RE_BANCO_PROV` (H114) y el fix restaura el comportamiento diseñado. `343_p1237` Hug = bug del índice (`Federals/` sin espacio rompe el `\b` de `_RE_SOBRE`), ticket propio. (8) **FRENTE NUEVO — título de cabeza como fuente del Eje A** (corrige mi propia lectura de que era redundante): de 141 títulos en versales visibles, **solo 2 son idénticos al índice**; el índice invierte nombres y separa con `|`, el título trae el **orden directo con `c/`** (o « V. » en tomos viejos). **2578/5894 casos (43,7%) no tienen `c/` en el índice** ⇒ orden de partes no derivable — y H163 ya lo había medido (convención «primer segmento = actora» 85,3%, 464 mismatch, por eso `derivar_partes` se niega a asumirlo). Demostrado 52; potencial 2578 SIN MEDIR. (9) **Derivers post-ciclo, medidos contra el sello H217:** `epilogo.csv` y `recursos.csv` byte-idénticos (ausentes de `git status`) · `partes.csv` 1 fila (347_p357) · `normas.csv` 13.926→**13.908** con ámbito carátula 411→**393** (−18 pares, todos inertes para la cascada) · `materia.csv` 87 filas = 61 reparaciones + 4 costos + 19 no-ops + 2 dudosos, con cobertura 78,5%→**77,5%** y `sin_clasificar` 1084→**1133** (+49 = 53 pierden − 4 ganan), `lectura_texto` 1472→**1420**, `lectura_dictamen` 77→**80**, `conflicto_capa2` 57→**53** — los cuatro deltas salen EXACTOS de las transiciones que selló el PoC. (10) **CONSTANCIAS DE MÉTODO (dos, ambas del asistente):** el `--regolden` se corrió ANTES de la adjudicación (el protocolo pide adjudicar y después congelar — familia del regolden-antes-del-consciente de H217/U2); recuperable sin costo porque no había commit y el golden viejo vivía en `HEAD` (extracción verificada por tamaño: 4.335.906 bytes == el `casos.csv` pre-fix exacto). Y `adjudicar_h218.py` se entregó SIN PROBAR: el flag `--golden` quedaba registrado en argparse pero `main()` seguía leyendo el default (el golden ya re-congelado) → comparaba producción contra sí misma y devolvía «+[] / -[]», un FRENAR sin significado; sucesor `verificar_h218.py` con paths posicionales y auto-testeado antes de entregarse. Constancia de instrumento: **`check_regresion` compara el header primero y ahí CORTA — nunca compara celdas**, así que su `[FAIL]` ante un cambio de schema no demuestra el contrato; cualquier ciclo MAJOR de schema necesita adjudicador propio. Pendientes siguen: B168 residual 329_p5741 · B173 (parking) · B169 · B170 · B171 · B106 · **frente C (ensanche de V1, ~41 recuperables sobre techo 1119)** · **título-de-cabeza/Eje A (NUEVO, potencial 2578 sin medir)** · **`_RE_SOBRE`/343_p1237 (NUEVO)** · **`RE_CONECTOR_CARATULA_V` FP de inicial media (NUEVO)** · borrado de `case_name_cuerpo_legacy` (decisión propia) · M57 · M61 · M62 · M63 · M64 · M65 · relabel terminal · validación operador H208 · M43 ÚLTIMA.)

**Anterior:** 2026-07-26 (H217 — **B168 CERRADO salvo residual único: dedup por nombre (parser v40.0) + peek de wrap clase E (parser v41.0), dos ciclos MAJOR con [CLEAN] 65; B173 NUEVA: 329_p2063 MAL LOCALIZADO (parking).** Camino de la sesión: (1) **U2 dedup:** superficie post-v39 primero (único dup restante = 2063, por dos instrumentos independientes — los 12 clase A absorbidos por el vocabulario H216) → diseño leído en código (dedup DESPUÉS del loop de calificadores para no robarle el calificador al duplicado; has_voto/has_disid desde la lista final; panel_cprima ya dedupeaba → c′ invariante) → PoC E0 5894/5894 · E0'' PASS · VP 0 flips corpus-wide · flip-set {2063} EXACTO → ciclo con FRENO reparado: el regolden se corrió ANTES del consciente (bloque de comandos del asistente sin el paso bloqueante — familia H191) y el candado anti-H178-2 ABORTÓ con «producción stale»; fix-forward → diff adjudicado contra git (1 fila casos / −2 votos → 27.900) · blind por construcción · gate M55 29→30 con alta única {2063} DEMOSTRADA por Compare-Object. (2) **B173 — destape del gate:** nj=2 imposible → lectura del corpus real (greps + dump L26280-26360 de 329.2): el bloque publicado [26309-26323] es ÍNTEGRAMENTE la cola de 329_p2062 (Rusillo: disidencia Fayt–Zaffaroni impresa en p. 2063, header wrapeado, + su epílogo). La carátula real de Rojas vive en L26325-26 (actor-primero, conector wrapeado a línea 2; el índice también wrapea «…(Ro-») y ancla_catalogo quedó con recorte 0 — todos los tiers de refinar fallaron. El caso genuino (desestima presentación postal de queja, 30-may-2006, firma de 5 Petracchi–Highton–Maqueda–Zaffaroni–Lorenzetti, unánime) NO lo posee ningún bloque — familia B012/B045/B152. **El dedup cierra el CONTEO, no el caso — y el caso resultó no ser el caso.** PARKING por protocolo, entrada B173 con validador. (3) **U1 peek clase E:** superficie corpus-wide (`superficie_b168e.py` v0.1): pool truncado 26 = 21 E + 5 FP; discriminador = JOIN contra las regex reales → 0 FP por construcción, 2.889 completos intactos, join 20/21 → **329_p5741 RESIDUAL SANCIONADO** (E+vocab «DISIDENCIA DE LOS ⏎ DOCTORES…»; ensanche a «Doctor» MUERTO con dato: 16 citas narrativas line-initial del grep del operador, y la zona no las saca — Pasada 1 pre-zonas + cuerpo no excluido en detectar_votos). Lectura Gate 2: el offset-loop de detectar_votos ya maneja headers multi-línea → fix mínimo = helper `_hdr_tipo_wrap` en los 3 call-sites (cola k+1 estricta, espejo H207). PoC A/B v0.3 (código real vs código real parcheado en memoria; harness espejo de main): E0 5894/5894 · **flip-set 20 = 20/20 ⊆ E20 · riesgo 1457 VACÍO CON DATO (0 flips de decisión)** · nd +1 los 20 · wc solo en 11 (la disidencia tragada se contaba como mayoría) · votos ±0 · **textos byte-idéntico → blind por construcción**. Ciclo: adjudicación fila a fila + conjunto completo por git (20/0 · ⊆20/0 · ⊆20/0, zonas +12) · regolden [CLEAN] 65 · **M55 pool 30 SIN movimiento** · post-fix «parche no aplica → convergencia declarada». (4) **Ripple normas adjudicado (cerró la hipótesis de U2):** 8 casos = 2063 (la fila dup de Zaffaroni con texto se extraía 2×) ∪ 7 de los 20 (texto_voto nuevo cita leyes), 0 fuera. (5) **Constancias de método:** regolden-antes-del-consciente (U2, asistente) · dos PoC quemados por schema inventado — `source_file` / clave de headers (Gate 1, asistente; reparado leyendo main() completo + verificación de headers CSV en disco; regla REE reafirmada por el operador). Pendientes siguen: **B168 residual = SOLO 329_p5741 (E+vocab)** · **B173 (nueva, parking, verificar gap-o-bleed del sucesor)** · B169 (decisión pendiente; dato fresco de sesión: 339_p270 nj=2 · 329_p3148 nj=3 · 329_p4446 nj=9 vigentes) · B170 · B171 · B172 (ciclo B) · B106 · M57 · M61 · M62 · M63 · M64 · M65 · relabel terminal (sin número) · validación operador H208 · M43 ÚLTIMA.)

**Anterior:** 2026-07-26 (H216 — **B168 fix VOCABULARIO CERRADO: parser v38.0→v39.0 (MAJOR), ciclo completo [CLEAN] 65, commit único pusheado.** Camino de la sesión: (1) **Daño re-dimensionado en el publicado ANTES de tocar nada:** `posiciones` es dict keyed-by-nombre con last-write-wins → el voto tragado (clase B168) BORRABA 11 pares (juez, posición) en 10 casos del pool — 3 disidencias reales publicadas como «mayoria» (337_p966 Highton+Fayt, 346_p629/931 Rosatti) → B168 no era cosmético: tocaba voting_pattern/posiciones, las columnas de H3. RE_VOTO_HDR gatea TRES consumidores (breaks colector L1180 · detectar_votos L1415 · zonificador L3380). (2) **Superficie corpus-wide** (`superficie_b168.py` v0.1→v0.3, H216/, fuente única = regex importadas; candados A0/A0b): universo SELLADO **61 líneas/61 casos** de header invisible en zona firma/epílogo = A orden-verbal 20 («Voto la señora…», «Disidencia el Señor…») · B «Voto Concurrente» 10 · C femenino «vicepresidenta» 3 · D OCR «de el» 1 · E wrap-truncado 21 · F «Ampliación de Fundamentos» 6. Pool 13 descompuesto por extracto: 10 header + 2 clase F (340_p1236 Gimbutas / 347_p1495 Riachuelo — la firma cierra «(…ampliación de fundamentos).», `_RE_FIRMA_COMPLETA` no dispara, el colector atraviesa el header y duplica al juez) + 1 conteo posicional (329_p2063, fuera del fix por diseño). Baseline: `b168_universo_sellado.csv`. (3) **Fix v39.0** = regex ensanchadas a A/B/C/D/F (E fuera por diseño: exigen el cargo en la MISMA línea) + rama calificador «(con) ampliación de fundamentos»→«según su voto» vía **RE_CALIFICADOR_FIRMA LOCAL** (la global INTACTA — consumidores frontera/núcleo B148 sin medir → M65 nueva) + **fila Antelo en jueces_csjn.csv** (conjuez CNACAF, extracto 345_p869; flip-set propio {332_p1124, 345_p869}). Espec = `poc_b168_vocab.py` v0.1 (brazos A/B/B2, harness real de main; E0 0/5894 casos + 0 votos; calibración 40/40 · 0 FP · 0 pérdidas). **FLIP-SET SELLADO 40 + 4 incrementales B2 ⊆ F** (563/1236 disidencia→mixed · 1717/1495 unanime→segun_su_voto) — 10 posiciones restauradas, 12 duplicados limpiados, nsv +34 / nd +6. (4) **COSTO ACEPTADO 1, adjudicado por extracto: 343_p1457 (Bertuzzi)** outcome revoca→otro + is_merit 1→0 — el revoca publicado era el dispositivo del VOTO de Highton (rel ~4325, pick sin techo); el techo nuevo (ivi=3411) lo mata TP, pero el pick cae en la cadena B166(d) de anclas argumentales (~rel 2380) ANTES del «Por ello… se resuelve:» genuino de mayoría (rel ~3352, item 2 = Revocar → **valor real COINCIDENTE, recuperable al cerrar B166(d)** — testigo sellado en esa entrada). (5) **Ciclo:** consciente `--ignorar-corpus-drift` → adjudicado → blind **n300 byte-idéntica** (ausente de git status) → regolden → manifest **[CLEAN] 65** → regresión propia `--esperar-version 39.0 --out propio`: E0 0/5894 + flip-set VACÍO → **votos 27.916→27.902 con aritmética exacta (−16 dup que el fix limpia + 2 filas Antelo)** → **gate M55 pool 29→29, 0 altas / 0 bajas DEMOSTRADO** (ningún tocado tenía nj<3; ningún miembro del pool fue tocado). (6) Adjudicación colateral de sesión: 345_p869 (Salvini) = control negativo de la superficie (sus headers son formas cubiertas; la línea flageada vive en el residuo) + destape Antelo. Pendientes siguen: **B168 residual = E wrap-truncado (21, peek con superficie propia) + dedup por nombre (2063)** · B169 (decisión) · B170 · B171 · B172 (ciclo B) · B106 · M57 · M61 · M62 · M63 · M64 · **M65 (nueva: unificación RE_CALIFICADOR/_FIRMA)** · relabel terminal sin número · validación operador H208 (SEXTA sesión diferida) · **M43 ÚLTIMA**.)


**Anterior:** 2026-07-25 (H214 — **Sesión de DIAGNÓSTICO. Pipeline INTOCADO: 0 scripts de la cadena, 0 `__version__`, 0 outputs canónicos; parser v38.0 sin cambio; manifest [CLEAN] 65 vigente SIN re-sello — Paso 2 del cierre N/A, candado blind N/A.** **B172 NUEVA — `find_case_name` (fallback de `case_name_cuerpo`) sin guards de forma.** Causa raíz LEÍDA en código (L4105 `v1 or legacy`; L1012 escanea HACIA ATRÁS al dictamen y devuelve la primera línea con `c/`|`s/`, sin guard). Medición por rama sobre las 5894 filas (la rama es identificable porque `cuerpo == legacy` ⇔ V1 devolvió vacío): **V1 3795 (64,4%) con 0,24% de daño · fallback 1171 (19,9%) con 423 (36,1%) · vacío 928 (15,7%)**. El daño NO está repartido: está concentrado en una rama identificada. Propagación medida: el campo alimenta SOLO `classify_queja` (L4179) y `es_originaria` (L4243, ripple a `is_merit`); ninguna variable de votación lo consume. **Hallazgo de cobertura mayor que el ruido:** `RE_CARAT_QUEJA` aparece en 54,0% de V1 y **0,0%** de las otras tres ramas — la capa carátula de `es_queja` (los +225 flips de H108) NO PUEDE contribuir en el 35,6% del corpus. **Nota de alcance:** la rama NO es muestra aleatoria (V1 dispara sobre la fórmula de fondo; las competencias abren «Autos y Vistos:») — `is_merit_decision` 74,7% en V1 vs 6,7%/6,6% en las otras → **el subcorpus de MÉRITO es el limpio**, reportar por rama en el CODEBOOK y no como tasa global. Fix DISEÑADO no implementado: `_es_caratula_v2` (L2458) + `linea_es_firma_de_juez` ya existen desde H200/D1 y `find_case_name` nunca los recibió → mismo guard, otra función, con fallback al comportamiento actual (patrón D2/H201, NO rechazo duro). **Dos correcciones de constancia:** (1) **B008** remitía a «ver B011» para el bug del fallback, pero B011 es el bug catalográfico de `344_p344`, sin relación — puntero corregido a B172, por eso el bug nunca tuvo ticket propio ni magnitud; (2) BITACORA L1622-24 concluyó sobre `330_p829` que «el daño no llega al CSV», lo que vale SÓLO cuando V1 dispara. **B106 pasa a `confirmado_cuantificado`:** la incidencia que pedía su validador está medida — 928 filas (15,7%), con el pendiente de separar los `apertura_rel is None` (L4106-4108), que no son ese bug. Frente CIRCULACIÓN (sistema de gestión, fuera del pipeline) trabajado en paralelo — ver BITACORA H214. Pendientes siguen: B168 · B169 · B170 · B171 · **B172 (PoC + fix)** · B106 · M57 · M43 ÚLTIMA.)

**Anterior:** 2026-07-15 (H212 — **FRENTE MATERIA: sesión READ-ONLY (parser v38.0, `derivar_materia` v4.1, manifest [CLEAN] 65 INTACTOS). CERRADA SIN CONCLUSIÓN: la validación del operador de los baselines H208 NO se produjo y sigue PENDIENTE.** Registro solo de hechos medidos y decisiones del operador; ninguna interpretación del frente se sella acá. **(1) Baselines H208 recuperados:** no estaban en `scripts/diagnostico/H208/` sino en `Downloads` — se entregaron en H208 y nunca se movieron al schema (H208/ es gitignoreado). `sin_ancla_muestra_adjudicada.csv` sha12 `590c5a7d11c4` (73 filas) y `dictamen_spotcheck_adjudicado.csv` (748 filas / 35 adjudicadas: 26 TP + 2 dudoso-TP + 3 dudoso + 2 FP + 1 FP-etiqueta + 1 dudoso-FP). Reconstrucción previa desde el transcript de H208: **sha idéntico, 0 diffs en 73 filas × todas las columnas**. **(2) Instrumento** `dump_gate_kw.py` v0.1 (H212/, read-only; invoca `extraer_caso.py` v2.3 por subprocess; raíz por marcador, no `parents[N]`): 7/7 rc=0 → `gate_kw_lectura.txt` (101.712 bytes) + `gate_kw_adjudicacion.csv` (sin adjudicar). **(3) Mediciones sobre el baseline:** 215 = norma 44 + kw+norma 29 + kw 138 + coocur 4; las 77 altas del tier = 44 + 29 + los 4 `kw(2)`; el pool kw es **134 `kw(1)` / 4 `kw(2)`**; **los 22 casos kw adjudicados en el spot-check son todos `kw(1)`**; `kw(1)` = **16/22** con los veredictos como fueron sellados, desagregado por materia asignada: `penal` 7/7 · `civil_comercial` 3/4 · `tributario` 0/2 · `lesa_humanidad` 0/1; el pool `kw(1)` por materia: penal 96 · cc 14 · laboral 12 · tributario 5 · lesa 3 · ambiental 2 · consumo 2; **64 de 134 casos del pool `kw(1)` tienen señal de contienda de competencia** en `dictamen_head` (heurística — el cruce firme es contra `outcome` de casos.csv), contra 9 de las 77 altas vigentes. **(4) DECISIONES TAXONÓMICAS DEL OPERADOR:** `aduanero` es **DUAL** — penal en lo delictivo, contencioso en todo lo que no es penal (clasificación de origen, multas, decomisos → `tributario`), y **el operador duda de que un regex/kw pueda dividir eso**; `penal_tributario` **es penal Y tributario** (dual); para contrabando ninguna etiqueta miente; **`materia` clasifica EL PLEITO y NO es representativa del trabajo de las secretarías**; la secretaría de radicación es **imposible de derivar del corpus** (el fallo publicado no la registra) — su fuente es el trabajo de campo, en producción (ya resuelto por esa vía: la **secretaría 6 agrupa salud + laboral + derechos humanos**); **se puede obtener información valiosa sobre temas y firmas sin saber por qué secretaría pasó cada caso**. **CANDIDATA:** adoptar la **taxonomía del Anuario de Estadísticas de la CSJN**, que tiene varios temas que no se corresponden con las secretarías. **(5) Constancia:** el baseline H208 se adjudicó sobre `dictamen_head` (700 chars); leídos 7 casos contra texto completo, Claude propuso cambiar 2 veredictos (329_p4234, 333_p1857 → `laboral`) — **propuestas no validadas por el operador**. Nada sellado, ningún flip-set, ningún re-sello.)

**Anterior:** 2026-07-15 (H211 — **M58 APLICADO COMPLETO (los dos pasos):** (1) parser v37.0→**v38.0** (MAJOR de schema de textos.csv): exporta `dictamen_text` (4ª columna, misma fuente H052 que `dictamen_presente`); candados C1/C2/C3 PASS post-hoc — 4 CSV byte-idénticos, columnas preexistentes byte-idénticas (drop de la col nueva == golden viejo `dc724eeb…`), cruce exacto texto≠''⇔dictamen_presente = **3.434**. (2) `extraer_normas` v1.0→**v1.1** (5º ámbito `dictamen`: 6.206 pares / 1.378 normas / 2.515 casos; candado N1 PASS: subset sin dictamen == sellado `8e838c49…`) + `derivar_materia` v4.0→**v4.1** (tier `lectura_dictamen`, gates norma-fuerte / kw≥2 / empate→None; candado M1 PASS: **77 altas** SOLO sin_ancla→lectura_dictamen, 0 clasificados tocados, conflicto_capa2 clavado en 57). Cobertura 77,0%→**78,5%** (4009/5107); sin_clasificar 1161→1084. Muestra M2 (25, seed 211) adjudicada por el operador contra texto real: **24 TP / 1 FP** (96%) — el FP es del canal NORMA (329_p5108, cita de rebote de la 24.241; primer FP del canal, acota el 13/13 de H208). WARN rinde 77 vs pin 215: diferencia = diseño tiered (kw-solitaria/empates/canales excluidos), pool recuperable si la validación del spot-check H208 lo habilita. Manifest [CLEAN] 65. **Método:** TRES violaciones de orden candado→sello en la sesión (regolden pre-candado ×1, commits con PASS/versión no demostrados ×2, uno pusheado 15e415f — corrección de constancia en BITACORA); dos bugs del verificador (paths, field_size_limit) lo dejaron sin correr → M62 nueva (candados como gate del orquestador). Constancias: acople relabel-terminal×tier (decisión taxonómica) · vocab_faltante con candidatas leídas 23.660/23.661/26.682→salud · M61 nueva (Digesto DJA como prior) · M51 tercera evidencia · textos.csv 62,39 MB (aviso GitHub, git-lfs a decidir).)

**Anterior:** 2026-07-15 (H210 — **CIERRE RETROACTIVO H209 VERIFICADO EN DISCO Y COMMITEADO (backlog git H207–H209 pusheado; corrección de constancia: los «Commits: 2» declarados en H208 nunca se habían ejecutado) + M49 APLICADO: `derivar_materia` v3.3→v4.0 (MAJOR) — `materia_capa` renombrada a lectura_tribunal / lectura_tribunal_refinada / lectura_texto / sin_clasificar; candado `verificar_m49` PASÓ (cross-tab 1:1 exacta, 0 pares fuera, materias/fuentes/orden idénticos); sha materia 89eb50fe…→607793de…; resto de la cadena byte-idéntico; manifest re-sellado [CLEAN] 65.** Detalle en Prioridad H210 y entrada M49. Constancias: M51 segunda evidencia de ergonomía (ABORT corpus-drift) · M60 nueva (csjn_analisis reescritura post-madurez) · explorador v8.2 no canónico (ID clickeable).)

**Anterior:** 2026-07-14 (H207 — **B166 (b1) sub-clase A CERRADA: fix PEEK DE WRAP en las perf-variantes del RESOLUTOR (parser v36.0→37.0, MAJOR) — `_barrer` computa `cola_wrap = bloque[k+1].strip()` (espejo VERBATIM del call-site del zonificador, Pasada 1) y la pasa a `es_candidato`; los 4 `_cand_*` ganan el parámetro (t2/t4 lo ignoran; `_cand_estructural`/`_cand_t3b` lo forwardean a `detectar_apertura_dispositivo`) → las perf-variantes (`en_virtud_perf`, `que_de_conf_perf`) toleran el performativo wrapeado TAMBIÉN en el resolutor. Cierra el residual documentado H194 («los wrapeados recuperan ZONA, no outcome»). Cero regex nueva; monótono por construcción (solo AGREGA candidatos — el resto de línea ya estaba en la cola). Distinción con el descarte H203: agrega peek a variantes YA perf-gated, no gatea incondicionales.** Espec = `poc_b166_b1a_peek.py` v0.1→v0.2 (scripts/diagnostico/H207/, A/B con réplica verbatim de `_barrer`+cascada — la interfaz `es_candidato(stripped)` no puede acarrear el peek sin réplica; detectores importados del parser; candados E0 canónico==publicado 0/5703 · E0'' réplica-sin-peek==canónico 0/5703). **FLIP-SET SELLADO 4 = 4 TP adjudicados** (baseline `poc_b166_b1a_peek_out.csv`): 344_p575 / 340_p1940 / 347_p2160 (sub-clase A H206, t3→t1 vía `en_virtud_perf`, exposición post-ivi 1→0, valor COINCIDENTE — el pe pasa al de mayoría, 0 flips de decisión, verificado en producción) + **344_p2779 RECUPERACIÓN adjudicada por extracto** (Caamaño c/ EN: la mayoría Rosenkrantz–Highton–Lorenzetti cierra «En virtud de lo expuesto y oída la señora Procuradora Fiscal, se ⏎ desestima…» [perf-wrap] y la disidencia de Maqueda cierra «Por lo tanto» [variante con constancia de muerte H194/H039] → publicado `sin_dispositivo`/tier none; pick nuevo 191 PRE-ivi (197) = dispositivo de mayoría → outcome sin_dispositivo→desestima). Riesgos medidos VACÍOS: 0 re-picks intra-T1 (la advertencia del PROMPT quedó vacía con dato) · anclas negativas sub-clase C (728/1084/1024) SIN flip (E4, lección H206 honrada). Ciclo: consciente adjudicado 100% en contrato — casos.csv 5 celdas ⊆{4} (wc_considerando ×4 a la baja + outcome SOLO 2779; is_merit/es_queja sin flip) · textos.csv SOLO {4} (pe+considerando) · votos.csv identidad INTACTA, solo denormalizado outcome ×4 filas de 2779 · **zonas y editorial BYTE-IDÉNTICOS** (relabel A1 no-op en ambos brazos, predicho exacto) → blind byte-idéntica (n300 ausente de git status) → regolden [CLEAN] → manifest **[CLEAN] 64** — sha casos 19028de5412d… / textos dc724eebd435… / votos b64f241085fe… / zonas 0fd3c38237e3… (sin cambio) / editorial 30a6da652e3a… (sin cambio) / recursos 433006ff0f68… (re-derivado del pe nuevo de 2779). **Gate M55 pool 29 SIN movimiento (0 altas / 0 bajas — el fix no toca panel, predicho).** Outcome `sin_dispositivo` 22→21. Regresión propia: `poc_b166_b1a_peek --esperar-version 37.0 --post-fix --out propio` → E0 0 · flip-set VACÍO · **E0'' == flip-set sellado {4}** (la réplica sin peek ES v36.0, patrón H200); radar `poc_b166_b_superficie --esperar-version 37.0 --out propio` → pool 13→**10** · t1 5646 · t2 13 · t3 10 · t3b 1 · t4 12 · none 21 — **los 6 números exactos de la predicción**; regresiones vivas H200-H205 ajustan pin a 37.0. Residual B166: **(b1)-B enumerada-con-clase** (fórmula de mayoría no catalogada/mid-línea, 7 casos, daño de decisión 4 = 0,07%, vocabulario no escala) · **(b2)→B161** (4140) · **(d)=B167**. Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 · B161 (+4140) · B163 · B164 · **B166 (b1)-B / (b2)→B161 / (d)=B167** · B167 · B168 (pool 13) · B169 (costo sostenido) · B170 · M44 · M47-M51 · M53(a) · M54 · M56 (PAUSADA) · M57 · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-14 (H206 — **Sesión READ-ONLY triple (parser v36.0 SIN cambio; outputs/golden/manifest intactos): B169 superficie ADJUDICADA (clase pick = 3, costo sostenido, fix diferido) + B166 (b) superficie SELLADA (pool expuesto 13 = solo t3-post-techo; 13/13 adjudicados por extracto en sub-clases A/B/C) + M57 registrada + B170 nueva.** (i) `superficie_b169.py` v0.2 (H206/, candados E0t-tiling / E0c-vs-`panel_cprima`-real / E2-corpus-wide-vs-baseline-H205 = 0/0/0): 9.752 runs de zona firma · 5.689 picks c′ · picks con señal FP-prosa (chars≥300 ∧ frac≥0,30 ∧ sin dup) = 5, y los 2 no-anclas se adjudican con lo sellado H205 (348_p1751 = clase-A curada, firma real + cola; 329_p5317 = conjueces por-diseño B148) → **clase B169 sobre picks = EXACTAMENTE los 3 costos conocidos, 0 nuevos** (franja corta 150-299 barrida: 6, todas firmas legítimas con «según su voto» — el piso de frac de firma real con calificadores). DESTAPE cuantificado (prerequisito C/M57): runs firma NO-pick 4.063 → **1.243 califican panel** · 807 con raw≥300 (~86% clase header-de-voto-wrapeado + «Considerando:», heurística de instrumento SIN adjudicar) — pool latente inerte hoy que cualquier consumidor nuevo de bordes de zona firma tomaría por bueno. Bonus: dup_nombres en picks = **13 exactos == pool B168** (12 clase A + 2063; 419/1751 correctamente ausentes) — reconfirmación por instrumento independiente. (ii) `poc_b166_b_superficie.py` v0.1 (H206/, E0 pe==publicado 0/5703 · Etier réplica-con-tier==resolutor-canónico 0/5703): tiers t1 5642 / t2 13 / t3 13 / t3b 1 / t4 12 / none 22 → **pool expuesto (post-ivi ∨ zona voto_separado) = 13, TODOS t3-post-techo con pick en zona dispositivo; T3b/T4 aportan 0**. **E3: 4140 NO está en el pool y eso ADJUDICA — su pick es t1 DENTRO de la ventana (pick 140 < ivi 146)** → (b) se PARTE: **(b1)** t3-post-techo (pool 13) y **(b2)** sentencia-embebida-en-nota (4140; fix = des-intercalado B161, NO techo) — corrección de constancia: el testigo 4140 estaba en la clase equivocada. (iii) 13/13 leídos por extracto (6 nd≥1 + 7 nd=0), TRES sub-clases: **A** perf-wrap «En virtud de lo expuesto» (575/1940/2160 — valor COINCIDENTE, dispositivo calcado; candidato = peek de wrap en las perf-variantes del RESOLUTOR, flips de texto sin flips de decisión esperados, superficie propia obligatoria) · **B** fórmula-de-mayoría no catalogada/mid-línea (3141/3801/2237/343_p300/332_p5/204/757 — TODO el daño real acá: **2237 INVERTIDO** [publicado desestima; la mayoría DISPONE consulta al TPR — «Por lo tanto», variante con constancia de muerte H194] · **343_p300 INCORRECTO** [otro vs competencia real; pe = disidencia Rosenkrantz truncada en la habilitación de feria] · 3141 pe-mandato-INVERSO con etiqueta salvada · 332_p5 etiqueta divergente [improcedente-280 vs mal-concedido]; 204/757 honorarios coincidentes-mismas-sumas · 3801 coincidente en sentido → **daño de decisión = 4/5894 = 0,07%, enumerado con clase**) · **C** pick tardío CORRECTO (728 ivi-ESPURIO por cita wrapeada → **B170 nueva** · 1084 dispositivo CONSOLIDADO post-todos-los-votos · 1024 mayoría SIN dispositivo impreso) → **techo duro en T3 y chequeo-de-pertenencia naive MUERTOS con dato** (matarían 728/1084/1024). Housekeeping: M57 registrada (5 consumidores; prerequisito B169/B163 ahora cuantificado). Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 · B161 (+4140 adjudicado acá) · B163 · B164 · **B166 (b1) pool 13 / (b2)→B161 / (d)=B167** · B167 · B168 (pool 13 reconfirmado) · **B169 (adjudicada: costo sostenido, fix diferido)** · **B170 (nueva)** · M44 · M47-M51 · M53(a) · M54 · M56 (PAUSADA) · **M57 (nueva H206)** · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-14 (H205 — **B166 (c) CERRADO: fix real PANEL POR EVIDENCIA DE ZONAS (parser v35.0→36.0, MAJOR) — consumidor c′ (`panel_cprima`) cableado en el camino del panel, ciclo completo [CLEAN].** Espec = `poc_b166_c_replica.py` v0.1 (scripts/diagnostico/H205/, A/B fuente única, candado E0 0/5894 == publicado); predicado VERBATIM de la regla H204. **FLIP-SET SELLADO 34** (vs candidato ≈41 de H204) **= 31 TP + 3 costos aceptados**, adjudicación completa demostrada keyed-by-caso (`adjudicar_h205.py`: diff EXACTO ⊆ {34}, solo columnas de panel, 0 flips de decisión corpus-wide). Hitos de la adjudicación: (i) gemelos C2 curados (441 nj1→5 disidencia · 575 nj1→4 mixed) + pool C2 casi entero; (ii) **329_p4140 adjudicado por extracto = familia nota-al-pie (B161):** la firma publicada (Belluscio/Boggiano, banco dic-2004) era de la sentencia EMBEBIDA «(*) Dicha sentencia dice así» (Ursina c/ Chianese) — c′ recupera el panel PROPIO 2006; outcome/pe de 4140 SIGUEN siendo los de la embebida (el pick no se toca — residual B166(b)/B161 con constancia); (iii) **CORRECCIÓN DE CONSTANCIA a clase A/B168: flipea solo 2/14** (331_p419 9→5, 348_p1751 5→3) — en los otros 12 c′ elige la MISMA zona que collect(pick+1) ya alcanzaba, output idéntico: el «nj baja al panel real» del PoC H204 era el DEDUP del contador del PoC, no un collect distinto → B168 conserva fix propio; (iv) sin_firma→panel ×4 (2794/378/1084/2063; 2063 con duplicados posicionales clase-B168 + vp vía B087, y su firma recuperada es la de la DISIDENCIA Fayt–Zaffaroni con posiciones=mayoria incorrectas — constancia); (v) **3 COSTOS con clase única = primera-zona-firma-FP de PROSA densa en nombres → B169 (nueva):** 339_p270 nj3→2 · 329_p3148 nj9→3 · 329_p4446 nj7→9. Ciclo: consciente adjudicado [OK] → regolden → blind byte-idéntica (n300 ausente de git status) → manifest **[CLEAN] 64** — sha casos 5faa27f472cf… / textos 390ace04abf1… / votos 73700c5ef7a8… / zonas 0fd3c38237e3… (sin cambio) / editorial 30a6da652e3a… (sin cambio) / recursos 676ca037a1d8… (sin cambio). Votos 27.850→**27.916** (+66 == predicción exacta de la réplica) · sin_firma 12→**8** · **gate M55 pool 45→29**: 17 bajas ⊆ flip-set + **1 alta ADJUDICADA = 339_p270** (el costo aceptado entra al pool — es el radar funcionando, no regresión desconocida). Regresión propia: réplica `--esperar-version 36.0 --post-fix` → E0 0/5894 + flip-set VACÍO; **las regresiones vivas H200-H203 ajustan pin a 36.0**. Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 · B161 (+4140) · B163 · B164 · **B166 (b)/(d)** · B167 · **B168 (2/14 curados, 12 siguen inflados)** · **B169 (nueva)** · M44 · M47-M51 · M53(a) · M54 · M56 (PAUSADA) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-13 (H204 — **Unidad B166 (c) ADJUDICADA COMPLETA (sesión read-only, parser v35.0 SIN cambio de código ni outputs): gemelos C2 adjudicados por extracto+publicado+código — DOS mecánicas DISTINTAS — y regla panel-por-evidencia-de-zonas medida corpus-wide en dos iteraciones: candado 5643/5687 (99,2% full match) · flip-set candidato del fix ≈ 41.** (i) **344_p575 (Grindetti)** = clase 1102 pero NO variante nueva de vocabulario: es el residual-wrap DOCUMENTADO de `en_virtud_perf` (H194-A2/B067) con caso real — la mayoría Rosenkrantz–Highton cierra «En virtud de lo expuesto, de conformidad con lo dictaminado por ⏎ la señora Procuradora Fiscal, se hace lugar…» (performativo wrapea; el resolutor no peekea, L135/L142, peek solo zonificador L3333) → zonas OK (dispositivo 759-763 + firma 764-765 = huella 1102 completa) pero T1 del resolutor vacío → T3 sin techo pesca el «Por ello» del voto de Maqueda (774-777 == `por_ello_text` publicado VERBATIM) → panel forward-only = «Juan Carlos Maqueda.» (778, 20 chars == `firma_raw` publicado exacto); ground truth: panel 4, mixed, Rosatti en disidencia parcial (1036-1041). La regla (c) original SÍ lo cubre (firma pre-primer-voto_separado). (ii) **344_p441 (Comunidad Mapuche Catalán)** = mecánica NUEVA firma-colectiva-post-voto: el pick de outcome es CORRECTO (T1 «Por ello, y conforme con lo dictaminado» 1091, revoca OK == pe publicado); lo roto es SOLO el panel — la mayoría NO firma tras su dispositivo; la firma colectiva del panel de 5 («Rosenkrantz (en disidencia) – Highton – Maqueda – Lorenzetti – Rosatti.», 1382-1384, ZONIFICADA) está POST voto concurrente de Rosatti (1121-1381) → `collect(pick+1)` se topa primero con el header del voto → nj=1 Rosatti «mayoria», firma_raw 1830 chars de basura; bonus: header de la disidencia WRAPEADO («…Don Carlos Fernando ⏎ Rosenkrantz» 1389-1390) rompe la extracción del juez del header (jueces_desconocidos «Señor Ministro Doctor Don»), nv/nd correctos → la regla (c) original NO cubre 441 → **ENMIENDA c′** (primera zona firma post-apertura cuyo collect parsea panel: nj≥2 ∨ calificador, en cualquier posición; fallback a c). (iii) **Regla medida** (`poc_b166_c_regla` v0.1→v0.2, H204/, read-only, fuente única parser importado): v0.1 mató DOS defectos propios con dato — c′ sin filtro post-apertura pescaba firmas del bleed (11 casos, cp_ini<<c_ini) y el panel leído del span VERBATIM de la zona no es la semántica del consumidor (134 mismatches = ARTEFACTO wrap-de-firma clase H190-b, pub nj6→zona nj5 en 329/330); v0.2 = c′ post-apertura + panel vía `collect_firma_lines(bloque, zona_ini)` → mismatches 155→44 · **full match 5643/5687** · flip-pool 21 · ancla 1102 match · tablero C2: 13/16 panel completo vía c, +441/1396 vía c′, 347_p520 y 348_p708 residuales con clase. (iv) **Clase A adjudicada con firma_raw publicado (query 24 casos): 14/14 = pub INFLADO por VOTO TRAGADO** — el colector no frena en el header «Voto la señora ministra doctora doña …» (variante invisible a los breaks de `collect_firma_lines`) → firma_raw = firma panel + VOTO ENTERO + firma del voto → `n_jueces = len(lista)` (L4236; parse_firma dedup por POSICIÓN, no por nombre) cuenta duplicados — testigo 331_p1028: pub nj9, columna jueces «…Argibay | Argibay | Argibay», panel real 7 → **B168 (nuevo)**; +4 pub-inflado por PROSA-CON-JUEZ al arranque del collect (330_p2799, 340_p1510, 347_p2154; 346_p965 = la expectativa B160 exacta, Figueroa contada desde prosa donde es PARTE; 347_p520 resuelto: la zona firma ARRANCA en línea-prosa «…Doctor Don Horacio Rosatti.» y la guarda `_RE_FIRMA_COMPLETA` corta a nj1 con los 4 jueces reales una línea abajo). (v) Residuo con clase = 6 (329_p3148/4426/4446 primera-zona-firma-FP en sagas conjuez · 329_p4140 dos firmas de 7 con sets distintos, leer · 339_p270 la zona arranca 1 línea tarde y pierde el juez wrapeado · 347_p520) + 348_p708 (única zona firma POST-primer-voto, nj1 conjuez Rabbi-Baldi Cabanillas — puede ser dato correcto, adjudicar por extracto). **FLIP-SET CANDIDATO ≈ 41** = pool 21 (11 C2 + 330_p3801 [de C1-no-M55] + familia pub-nj2 330_p3141/331_p1397/332_p5 + sin_firma recuperados 330_p2794/345_p378/347_p1084 + conjuez 329_p3649/329_p5317 + 340_p1993 [flageado 1C H190, leer]) + clase A 14 + prosa 4 + {441, 1396} vía c′. **PRÓXIMO (H205) = fix real:** cablear el consumidor (c) en el camino del panel (L4124-4144) + **PoC-réplica A/B con candado E0 y FLIP-SET SELLADO** — el PoC de hoy mide regla-vs-publicado, NO código-vs-código; los efectos de segundo orden (posiciones, n_titulares, is_full_bench, vp derivado, votos.csv ±filas — p.ej. el voto de Argibay tragado) solo los captura la réplica. Manifest [CLEAN] 64 y sha de H203 VIGENTES (nada tocado). Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 (+4 casos medidos) · B161 (+1928) · B163 · B164 · **B166 (c) fix H205 / (b) después** · B167 · **B168 (nuevo)** · M44 · M47-M51 · M53(a) · M54 · M56 (PAUSADA) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-13 (H203 — **B166 fix parcial VOCABULARIO CERRADO (parser v34.0→35.0, MAJOR): variante T1 incondicional `en_orden_expuesto`; el candado de decisión de 344_p1102 (Verbitsky ejecución) cumplido COMPLETO por vocabulario.** Mecánica REAL adjudicada con código+extracto (corrección total a la entrada B166): (i) hipótesis headers-wrapeados MUERTA con dato (los dos headers zonificados OK, seg2 con wrap absorbido wc 9) y «último performativo» MUERTA con código (`_barrer` devuelve el PRIMER performativo-con-firma del rango, L3654); (ii) causa real: mayoría y voto Rosatti cierran con «En orden a lo que hasta aquí se ha expuesto» — fórmula INVISIBLE a T1-T4 → T1/T2 vacíos en (apertura=601, inicio_votos_indiv=913) → **T3 SIN TECHO DE VOTOS** (L3781: rango hasta len(bloque), sin chequeo de pertenencia del pick) pesca el `por_todo_ello` GENUINO de la DISIDENCIA (rel 1388, regla P vía firma solitaria 1391) → **`collect_firma_lines(pick+1)` FORWARD-ONLY** (L4117) toma la firma de Rosenkrantz e ignora la firma de mayoría 910-912 que el propio zonificador etiquetó `firma` → el writer de votos (L4271) itera SOLO la firma pickeada (Rosatti sin fila pese a estar en marcadores; Rosenkrantz `posicion=mayoria` con texto de disidencia = la contradicción publicada). Superficie medida (superficie_b166, H203/): forma amplia «^En orden a lo» = 16 matches / 14 argumental-dictamen («opino que», «entiendo que V.E.») → MUERTA; forma estricta = 2/2 TP, ambos 1102, 0 FP corpus-wide; INCONDICIONAL obligada (el performativo wrapea a la línea siguiente y el resolutor no peekea, constancia H194 — perf-gate anularía el pick). Espec = `poc_b166_variante.py` v0.2 (H203/, A/B FUENTE ÚNICA: parser importado como módulo + harness de main() replicado, brazo B = tabla + variante parcheada en memoria): E0 0/5894 · FLIP-SET SELLADO {344_p1102} EXACTO (baseline poc_b166_flipset.csv). Ciclo: consciente adjudicado ⊆ {1102} — outcome rechaza→hace_lugar · vp unanime→mixed · nj/n_titulares 1→5 · is_full_bench 0→1 · is_merit 0→1 · queja_resultado→hace_lugar · posiciones = panel real (Rosenkrantz en disidencia / Rosatti según su voto) · wc_considerando −95 (**bonus TP: el golden traía dispositivo+firma de mayoría DENTRO del considerando; el pick nuevo lo descontamina**) — · votos 27.846→**27.850** (+4 = Highton/Maqueda/Lorenzetti/Rosatti; Rosatti con texto de su voto) · zonas 137.988→**137.990** (+2: dispositivo de mayoría 900-909 en 2 segmentos + dispositivo del voto Rosatti; **la zona FP 1328-1390 del wrap QUEDA → B167**) · recursos re-deriva (universo mérito 2969→2970, cobertura 90,6% sostenida) · blind byte-idéntica (n300 ausente de git status) · regolden [CLEAN] · invariante (c) 5/5 · manifest **[CLEAN] 64** — sha casos 457cdc863dbb… / textos 988a089b0094… / votos 2e662dc8e5ea… / zonas 0fd3c38237e3… / editorial 30a6da652e3a… (sin cambio) / recursos 676ca037a1d8…. **Gate M55 pool 46→45, baja exacta {344_p1102}, 0 altas** (diff contra baseline 48: {1847, 3070, 1102}). Regresión propia post-fix: E0 0/5894 · flip-set VACÍO. DESTAPES dimensionados H203: **B167 (nuevo)** — wrap-FP de RE_POR_ELLO en minúscula, pool 76 líneas corpus-wide · tablero **C2 = 16 ⊂ pool M55** (nj=1 ∧ hay votos; gemelos 344_p441/344_p575; 4 C-sin-huella-de-zonas incl. 441 → mecánica posiblemente DISTINTA de 1102) · **C1-no-M55 = 8** (unanime∧nd≥1 con nj≥3 — clase blanda, vp mal / panel quizás bien) · constancia: instrumento H de huella-de-zonas NO discriminante (2096 = layout normal multivoto; la clase no es visible en zonas solas, requiere el pick). RESIDUAL ESTRUCTURAL B166 ABIERTO: (b) T3/T3b/T4 sin techo de votos · (c) panel forward-only sin consumidor de la firma_linea temprana. Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 · B161 (+1928) · B163 · B164 · **B166 (b)/(c)** · **B167 (nuevo)** · M44 · M47-M51 (M51 destacada) · M53(a) · M54 · M56 (PAUSADA) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H202 — **Tándem M55 + B154-bis CERRADOS: instrumento de quórum + ciclo de DATO (tabla 87→91, parser v34.0 SIN cambio de código) — la unidad se auto-validó: medición → fix → re-medición con gate estrenado.** **(i) M55 instrumento:** `check_m55_quorum.py` v0.1 (`scripts/validacion/`, read-only, `--out` obligatorio regla H201) sobre casos.csv sha-verificado contra el manifest; **población medida 48** (nj=1: 19 · nj=2: 29; subclase unanime∧nj<3 = 47/48, excepción 339_p323) — los 2 testigos eran cota inferior ×24; baseline sellado `output/validacion/m55_pool_baseline.csv`. **(ii) B154-bis adjudicado por lectura de 5 extractos .md:** hipótesis firma-estampada de 1847 MUERTA con dato (mundo (a): la mayoría Rivera—Botana—Torres—Caballero—García Lema es texto tipografiado, wrapeada en 3 líneas); grep saga corpus-wide destapó el CLUSTER INVERTIDO «Apellido Nombre» sin acentos (344_p2752 firma real con panel de 4 publicado sin_firma/nj=0; 344_p3070 panel de 5 con Méndez/Montesi/Leal de Ibarra invertidos, publicado nj=1 solo Cossio — cuya fila YA tenía la alternación invertida); 345_p12 = interlocutoria de 4 titulares (nj=4 CORRECTO, los 5 conjueces en prosa del considerando — control de guards B148); 329_p1092 García Lema y Méndez YA contados (control no-flip). **CORRECCIÓN DE CONSTANCIA a H201/B154-bis: García Lema fue contado vía su FILA propia (migrada verbatim, existía desde <=27.1) matcheando la firma de cierre de su disidencia — NO «vía colector de desconocidos» (desconocidos de 1847 publicaba VACÍO); el ciclo real = 4 filas nuevas + 4 ensanches invertidos, no «sumar los 5».** Ciclo: PoC `poc_b154bis_conjueces.py` v0.1 (H202/, adaptación post-externalización de poc_b153: A/B = CSV-vigente vs CSV-propuesto, réplica parse_firma L1191-1204 + loader espejo L865-874 LEÍDOS) — E0 0/5703 · E1 == espec · flip-set 1 (3070 vía Leal de Ibarra invertido en firma_raw; **límite declarado patrón H191: 1847/2752 recuperan vía FRONTERA, no PoC**). Consciente adjudicado COMPLETO: casos.csv SOLO {1847 nj 1→5 unanime→mixed calificadores TP · 2752 nj 0→4 sin_firma→unanime · 3070 nj 1→5}, **0 flips outcome/decisión corpus-wide**; votos 27.834→**27.846** (+12 = 4+4+4 exacto); zonas 137.979→**137.988** (+9, contabilidad COMPLETA vía diff alineado H192: 6 casos = 3 TP testigos [mayoría 1074-1076 wc20 + Caballero 1337 en 1847 · firma 473-474 en 2752 · extensión 284 en 3070] + **3 FP zona-label clase letrado-Rivera(h)** [334_p38 «Dr. Julio César Rivera (h).» LEÍDO · 339_p194 idx237 · 344_p782 idx339, líneas del grep verbatim + contención de rango verificada] aceptados con constancia patrón H192 — daño canónico CERO: casos/textos intactos en los 3, firma real intacta, marker de epílogo queda, partes sostuvo 3897; mecanismo = título+nombre-de-juez+«(h)» sobrevive el residuo-guard B148, engorda pool B148/B155, discriminador candidato «Dr./Dres. pre-nombre» = unidad futura). Blind byte-idéntica (M20 ausente de git status) · regolden [CLEAN] · manifest **[CLEAN] 64** re-sellado — sha casos 265883cb5cd0… / textos 463172ca4c04… / votos 7da36587ba5b… / zonas 30ce7cdc76ee… / editorial 30a6da652e3a… (sin cambio). Regresión propia post-regolden: **convergencia total** (E1 0/0/0 · E0 0 diffs · flip-set VACÍO; baseline renombrado). **(iii) Paso 5 — gate M55 ESTRENADO: pool 48→46, bajas exactas {1847, 3070}, 0 altas.** **(iv) DESTAPE GRAVE — corrección al candado de decisión H201: el flip de 344_p1102 «outcome lee el dispositivo real (desestima→rechaza)» leyó el dispositivo de la DISIDENCIA de Rosenkrantz** (último performativo del bloque, pegado a su firma solitaria que da nj=1); la MAYORÍA (firma de 5 titulares L928-930, Rosatti concurrente en igual sentido) dice «se hace lugar a la queja… se revoca» → outcome publicado INCORRECTO, ambos valores del flip lo eran → **B166 nuevo** (clase mayoría-vs-disidencia; 1102 NO sana con B154-bis, queda en pool M55 adjudicado). Micro-destape: filtro anti-dup de `desconocidos` (parse_firma L1238) usa nombre_canonico como substring → canónicos con inicial («Rivera J.C.», «Torres V.N.») dejan pasar el token completo como desconocido (ruido cosmético 1847/2752, columna de auditoría — nota en B155). Pendientes siguen: D1b · D3 · D4/B165 · B152 · B155 · B156-B158 · B160 · B161 (+1928) · B163 · B164 · **B166 (nuevo)** · M44 · M47-M51 (**M51 destacada: operador fatigado del flag --ignorar-corpus-drift**) · M53(a) · M54 · M56 (PAUSADA) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H201 — **B147/M45 sub-frente D, unidad D2 CERRADA (parser v33.0→34.0, MAJOR): guard-con-fallback en Pista 1 de `detectar_fin_real` (vista FIN de la frontera); B018 comp. 2 cerrado en AMBOS lados con ella.** Camino en dos PoC con el patrón H200: **v0.1 = rechazo duro (espejo literal de D1) MUERTO con dato** (patrón M52/B067: el flip-set adjudicado mata el diseño antes de implementar) — 96 flips / 46 caídas de pista; 6 testigos `.md` leídos: la caída amputa contenido PROPIO (341_p868/339_p599: Pista 4 ancla el «FALLO DE LA CORTE SUPREMA» propio pasado el lfc → sentencia+firma afuera; 334_p763: firma_actual en la firma de mayoría → el VOTO entero de Highton afuera; 343_p2135 y ~10 hermanos: epílogo propio huérfano; causa de los FP: la carátula genuina del siguiente no pasa `_es_caratula_v2` en la línea del token — wrapeada con conector en línea 2 [geometría D1b] o mixta institucional). Adjudicaciones colaterales de v0.1: 330_p5251 = TP del duro perdido con constancia (token wrapeado en prosa del dictamen ajeno) · 340_p660 sin flip CORRECTO → **corrección de constancia al diag H199: la sub-clase solape<0 mezcla truncamientos con GAPS DE BANNER benignos** (660 = gap 4 líneas). **v0.2 = fallback:** k_plain (ancla v33.0 exacta) + k_forma (no-firma incondicional ∧ `_es_caratula_v2`); ancla = k_forma ∨ fallback k_plain — cero caída de pista inducida; candados E0 5894/5894 + **E1 = 0** (todo flip c→c con k_forma, por construcción). **FLIP-SET SELLADO 50** (`poc_b147_d2_v02_baseline.csv`), **50/50 TP-o-mejora adjudicados desde el propio CSV** (columnas ancla_plain/ancla_forma): 33 ancla-en-EPÍLOGO-propio (el fin avanza +3..+13 y el epílogo entra al bloque) + 16 prosa (incl. 330_p1135 el testigo H199 y 341_p2015 fin a mitad del dispositivo) + 1 firma versal (329_p1301 Boggiano +32); deltas +1..+32, delta<0 = 0; sub-clase acoplada **D1b-en-FIN = 3** (1762/6071/1259): 2 con bleed CERO (línea 1 all-caps la come `retroceder_frontera`), 1259 absorbe 1 línea mixta — sana con D1b. X-ref solape<0 9/14 + 5 misses adjudicados (660 gap · 4811 interleave/D5 · 1303/3218/3221 Boggiano-D4). **Corrección de constancia al PROMPT_H201: el costo-bleed de las caídas-a-catalogo de D1 NO es Pista 1** — los previos reales (329_p2731, 331_p570, 333_p1784) anclan por `sumario_siguiente` (Pista 3; 570/1784 con solape POSITIVO +4/+11) → fuera del alcance de D2 por diseño, residual con clase identificada. **Ciclo consciente con perímetro COMPLETO programático** (`diff_perimetro_d2` v0.2, field_size_limit + invariante fino `_ancla_*`): casos 50/50 ⊆ set 0 fuera · **candado de decisión 22 flips: 21/22 TP + 1 regresión de metadata aceptada (1847)** — 330_p4365 sin_dispositivo→desestima con panel 0→4 · **333_p1442 `sumario_editorial`→`fallo` (espejo INVERSO del 345_p715 de H200: un fallo entero dado de baja vuelve al corpus — hace_lugar, unánime, full bench 5, is_merit 0→1)** · 341_p2015 firma de 5 recuperada · 344_p1102 outcome lee el dispositivo real (desestima→rechaza) · 342_p1847 frontera TP + **regresión de metadata aceptada con constancia y sucesor** (patrón H178/B165; corrección intra-sesión de la adjudicación, PDF oficial leído: García Lema es CONJUEZ del tribunal íntegro de conjueces de la saga art. 110 — panel real 5/mixed, golden 0/sin_firma y v34 1/unanime ambos mal → **ciclo de dato B154-bis**, ver B154) · textos 6 ⊆ set · votos 27.818→**27.834** (+16 = 4+5+5+1+1, tres fallos mudos ganan panel completo) · zonas 137.905→**137.979** (+74) ⊆ set, 0 vecinos-por-solape. `status_localizacion`/`tipo_entrada` adjudicadas como derivadas del contenido del bloque (no freno; el invariante fino es el componente `_ancla_*` + `linea_inicio`, ambos 0 flips). Constancia B161: 329_p1928 absorbe la nota «(*) Dicha sentencia dice así» (Halper) al avanzar el fin — variante hermana del marcador. Ripple derivers: partes recurrente_ok 3885→**3897** · mérito **2690/2969 = 90,6%** (universo +4). Candado BLIND: clave n300 **byte-idéntica** (git status vacío). Regolden [CLEAN] · invariante (c) sostenido · manifest **[CLEAN] 64** — sha casos eb688bf81bb7… / textos 6afc4bce6d14… / votos 0039201b129f… / zonas cff2f828af56… / editorial 30a6da652e3a… (sin cambio). Regresión propia post-regolden con `--out` propio (regla nueva ESTRENADA, baseline intacto): E0 5894/5894 / E1 0 / **flip-set VACÍO** (ambos brazos convergen — la réplica guarded ES v34.0). Micro-items H200 saldados: cierre constatado (`git log`: 3 commits en origin, sin `a51a912`) · baseline-pisado documentado + regla al skill (texto entregado) · micro-fix `--out` de poc_d1 encolado para cuando se toque ese .py. Pendientes siguen: **D1b · D3 (dato nuevo: «Autos» 334_p763 confirma la clase) · D4/B165** · B152 · B155 · **B154-bis (conjueces saga art. 110, 5 nombres sellados + 54 causas gemelas — ciclo de dato chico, rinde potencial alto)** · B156-B158 · B160 · B161 (+1928) · B163 · B164 · M44 · M47-M51 · M53(a) · M54 · **M55 (invariante quórum n_jueces≥3, 2 testigos)** · M56 (overlay curado — PAUSADA, último recurso) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1104 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H200 — **B147/M45 sub-frente D, unidad D1 CERRADA (parser v32.1→33.0, MAJOR): guards de forma en los tiers exact/prefix de `refinar_inicio_por_titulo`; B018 componente 2 lado-CABEZA cerrado con ella.** Camino de sellado en dos PoC: v0.2 (calibración del discriminador: flip-set candidato 84, testigos 11/12, destapó que CAE_DE_BASE era artefacto del instrumento — el fix real cae a Tier 4/vistos/catalogo — y el bug regex «c/» a fin de línea en 339_p1048) → **v0.3 = réplica VERBATIM de la función completa con y sin guards** (candados E0 real==publicado y E0'' réplica==real, ambos **5894/5894**): **FLIP-SET SELLADO 93** (base→base 84 / →t4a 4 / →catalogo 4 / →vistos 1), fall-through medido salva title-case (MARINCCIONI, TELECOM SpA caps-ratio 0.5) y 2 de 3 Boggiano juez-parte (re-anclan idéntico vía T4 sin guard firma). Adjudicación: clase dominante = ancla publicada en EPÍLOGO del previo → carátula real con conector (el veredicto «962 BENIGNA» de H199 era sub-muestreo: ~13 TP latentes ahí) + clase a (firmas versales: 1898/2478 → ZAVALIA/SAN JUAN) + clase c (mixtas/anonimizadas vía conector) + 7 cabezas leídas en dump (`dump_cabezas_h200`): 329_p5691 «FISCAL» = carátula propia (no rubro), catalogo-falls 2733/583/1789 = recuperación de cabeza propia (ARGÜELLO/CAJAL/carát-wrapeada) con costo de bleed conocido (enfermedad D → D2), 330_p2584 corregido: era V-wrap TP (el «considerando propio» de H199 era bleed del previo), 330_p224 = familia B161 nota-al-pie (explica la fecha imposible de B153/H191). **Ciclo consciente adjudicado con perímetro COMPLETO programático** (`diff_perimetro_d1` v0.1, patrón H196/H197): casos 93/93 ⊆ set, 0 fuera · votos identidad INTACTA (27.818, 0 filas ±; 44 denormalizadas ⊆ set) · zonas 93 ⊆ set (137.979→**137.905**, −74 merges) · textos 13 ⊆ set. **Candado de decisión: 2 flips, ambos TP adjudicados** — 329_p4815 outcome otro→rechaza (la caída a catalogo recuperó el «Por ello» completo) · 345_p715 fallo→sumario_editorial con outcome/voting a ∅ (sus 337 palabras eran ÍNTEGRAMENTE bleed B161: dejó de fabricar un fallo). **Balance 91/93 TP-o-mejora / 2 regresiones de metadata ACEPTADAS con constancia y sucesor (patrón H178) → B165:** 329_p1303 (guard firma mata la carátula «ANTONIO BOGGIANO» del juez-PARTE y una cita posterior con «s/» pasa el conector → Δ32, date/apertura/status degradan) y 329_p1930 (flip a «Vistos» saltea apertura/fecha). Candado BLIND: `build_m20` → clave n300 modificada en **1 caso ⊆ flip-set** (intersección esperada — textos cambiaba en ⊆{93}; nota para M43). Regolden [CLEAN] · invariante (c) sostenido · manifest **[CLEAN] 64** — sha casos f1ffc9ec6af0… / textos c9fc2dea9bd5… / votos cbee28f6e566… / zonas b65f77520cd4… / editorial 30a6da652e3a… (sin cambio). Regresiones propias post-regolden: `poc_b147_d1_v03 --esperar-version 33.0` → E0 5894/5894 / E0'' mismatch = **93 EXACTOS** (réplica unguarded ES v32.1 — esperado) / flip-set VACÍO; `poc_m52_literales` E1-E4 sin FRENOS (5.4x). Destapes menores: la corrida de regresión PISÓ el baseline del flip-set (restaurado como `poc_b147_d1_v03_baseline.csv`; lección → skill cierre: regresiones post-fix con `--out` propio) · residual **D1b** = ancla en línea 2 de carátula wrapeada, 6 casos (ver B147) · **M54** nueva (auditoría firmas × vigencia: 9 anomalías Boggiano/Bossert/Nazareno en tomos 329-330). Micro-items H200: `__pycache__/` ya estaba en .gitignore (append duplicado revertido) · explorador v8 adjudicado (duplicado de raíz idéntico, borrado; commit del explorador PENDIENTE). Pendientes siguen: **D1b · D2 (vista FIN) · D3 (tokens B018-1) · D4/B165 (juez-parte)** · B152 · B155-B158 · B160 · B161 · B163 · B164 · M44 · M47-M51 · M53(a) · M54 · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H199 — **Sesión de DIAGNÓSTICO: sub-frente D de B147/M45 adjudicado (vista CABEZA) — B018 RESUCITADA con el dato que le faltaba; fix NO implementado por decisión, partido en unidades D1-D5** (ver entrada B147). Pipeline INTOCADO (0 scripts de la cadena, 0 `__version__`; parser v32.1 sin cambio; único artefacto tocado = re-sello de `_manifest.json`). **Micro-items H198 saldados:** (1) invariante de procedencia: `_manifest.json` registraba `parser.py: 32.0` con disco en 32.1 (el ciclo H198 fue byte-idéntico y el orquestador no re-selló) → re-sello [OK] con sha **5/5 IDÉNTICOS al sello H197** (casos 71586cb1fd95… / textos 7bac60b39d64… / votos bac640565cfd… / zonas dc1522e5c7f1… / editorial 30a6da652e3a…), derivers verificados (materia v3.2 / recursos v0.6 / epilogo v0.4 / partes v0.18), commit propio; (2) `_tmp/` de H196 adjudicado (los 5 CSV de la corrida de perfil H198, vía 1 del contrato triple; sha ya sellados en la constancia) y PURGADO; (3) cierre H198 constatado: 3 commits en origin/main (`git log` a la vista). **Mecanismo del sub-frente D adjudicado por lectura de 7 extractos `.md` + código:** el tier base de `refinar_inicio_por_titulo` (parser L2470-2478/2486-2491) toma el PRIMER match del token del título SIN ningún guard — `_es_texto_corriente`, stoplist y retry existen SOLO en el Tier 4 — → **falso-match-temprano** sobre el material del previo en la cabeza: «Banco» en «Banco de la Ciudad de Bue-» = cola de Pontoriero (329_p2645), «Mendoza» en «Provincia de Mendoza» = dispositivo de Lavado c/ Mendoza (330_p1158, **el Mendoza REAL del pool — saga Riachuelo, resolución de terceros**), «Nuevo» re.I en «un nuevo fallo» (329_p2179, disidencia entera de Argibay de Hendi en la cabeza, confirma H194). **El MISMO token rompe el lado FIN:** la Pista 1 de `detectar_fin_real` matchea «Mendoza» dentro del dispositivo del PREVIO y lo trunca a mitad de oración (330_p1135 lfr=44304 «…a la Suprema Corte de la ⏎»; `_es_texto_corriente` no atrapa el arranque en mayúscula «Provincia…») → la sub-clase solape<0 (14/32 del diag de apertura) = **previo truncado + cola huérfana heredada**, NO orden OCR revuelto. Sub-clase divergencia índice/cuerpo en la CABEZA (espejo «Hurting/HURTIG» H190): «Melchiori»→«MELCHORI» (OCR pierde una i) → todos los tiers fallan → `_ancla_catalogo`, recorte 0 (329_p3444). **CORRECCIÓN DE CONSTANCIA H194: 329_p3444 NO es Mendoza/Riachuelo — es Melchiori c/ Provincia de Santa Fe**; su cabeza trae la cola de Ferrari de Grand (= 329_p3403, el de B135c), cuyo propio epílogo quedó FUERA de su rango; las «~46 líneas antes de la carátula» son ~21 (el bloque entero mide 46). **329_p4815 (Lago Espejo) = clase INTERLEAVE OCR real** (familia B152/329_p4140): el cuerpo del caso vive físicamente ANTES del banner de su página, en un gap de 64 líneas que ningún bloque posee (tras el fin correcto de García 329_p4811); bloque publicado = 8 líneas de cola de dispositivo (`refinar` ancló en el «Lago» del wrap) — fuera del alcance de frontera-fina. **Convergencia: B018 componentes 1+2** — la entrada dormía desde H068 por «sin señal medible desde el CSV»; la señal existía en la gramática de zonas (el D-87 de H194). **PoC corpus-wide** (`poc_b147_d_cabeza` v0.1, scripts/diagnostico/H199/; importa refinar/cargar_localizados/construir_bloque/_parece_caratula REALES): **candado E0 5894/5894** (li_catalogo + offset == li_publicado; clave: reusar `cargar_localizados`, que MUTA linea_inicio en los `pagina_no_en_mapa`); anclas: titulo 5850 / catalogo 40 / vistos 4; **flip-set candidato FLIP_TITULO_PROSA = 105 casos** (∩ D-frontera 19/32; delta_recorte 1/7/114 min/p50/max; tokens top: Restitución 12, Banco 7, Luis 6, Asociación 6, Aires 5, Cámara 4…). **Adjudicación por muestra seed-199 (13 D-sin-flip + 10 + 10 + 8):** los 13 D sin flip = 3 sub-clases explicadas — (a) ancla en FIRMA-versales del previo que `_parece_caratula` acepta, con «Santiago»/«Juan» matcheando NOMBRES DE JUECES (329_p1898, 330_p2478 — el MISMO FP que reventó el PoC v0.2 de H190, 958 casos); (b) vecinos HOMÓNIMOS (4 Boggiano consecutivos: el token no discrimina la carátula propia de la hermana — la clase que rompió extraer_caso v1 con «los Mendoza de ejecución»); (c) carátula propia mixta/anonimizada que el detector de forma del PoC no reconoce (334_p965, 345_p905…). Flips nuevos ≈6 TP (anclas en EPÍLOGO del previo: «Tribunal de origen: Cámara…», «interpuesto por la Asociación…») / ≈4 FP del instrumento: ancla en la carátula REAL anonimizada («R. P., C. A. c/ M. O., N. D. R. s/ Restitución…») con k_forma = RUBRO temático en caps — **un fix ingenuo que avance al k_forma amputaría la carátula verdadera**; peor aún 330_p2584 (ancla en considerando propio «7º) Sentado…»). Clase TITULO_PROSA_SIN_FORMA_POST (962) adjudicada **BENIGNA** (carátula real mixta/anonimizada, ancla correcta) — descartada como bug, con constancia: **`_parece_caratula` NO sirve como discriminador de carátula** (fue diseñado para otra cosa, H111). CAT_FORMA_SIN_TOKEN = 37 (clase Melchiori dimensionada: inicio sin refinar, ancla en el banner de página). **Plan D1-D5 sellado en la entrada B147.** Pendientes siguen: **frontera-D → D1 (H200)** · B152 · B155-B158 · B160 · B161 · B163 · B164 · M44 · M47-M51 · M53(a) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H198 — **M52 CERRADO (parser v32.0→32.1, MINOR): prefiltro de literales obligatorios para JUECES_CONOCIDOS — refactor byte-idéntico, la etapa parser baja de ~208 s a 107,8 s.** FRENO al diseño candidato de DEUDA adjudicado con dato ANTES de implementar: la unión de alternación única rinde **1.0x** en el caso negativo dominante (`re` stdlib no optimiza alternaciones grandes — mismo O(87·n) que el loop; sandbox, equivalencia 0 mismatches). Diseño enmendado: literal obligatorio por patrón derivado mecánicamente del árbol de parseo (`re._parser`, fallback `sre_parse`) del MISMO CSV — fuente única, cero drift; `hay_juez_conocido()` = etapa 1 substring-en-C → etapa 2 loop intacto; 6 sitios de existencia pura reemplazados, 3 de extracción de nombre intactos; patrón futuro sin literal ≥4 → chequeo incondicional (hoy 0/87); literal genérico único «ctor» (Méndez) documentado. Verificación en capas: sandbox (v32.0 vs v32.1 importados contra CSV real: 0 mismatches en 9933 líneas sobre `hay_juez_conocido`/`linea_es_firma_de_juez`/`collect_firma_lines`/`_firma_nucleo`; anclas H190-b preservadas) → disco `poc_m52_literales` v0.1 **E3: 0 mismatches / 2.207.636 líneas / 50 `.md`** (positivos 26.356 ≈ 1,2%) → contrato byte-idéntico TRIPLE: 5/5 sha del perfil `_tmp` == producción · gate [CLEAN] · invariante (c) golden==producción, sha idénticos al sello H197 (casos 71586cb1fd95… / textos 7bac60b39d64… / votos bac640565cfd… / zonas dc1522e5c7f1… / editorial 30a6da652e3a…) · manifest [CLEAN] 64. **Perf medida:** `re.Pattern.search` 133,8M→10,6M (−92%) · `linea_es_firma_de_juez` 162,4→66,1 s cum · perfil 218,8→195,6 s · etapa parser del orquestador **107,8 s**. Correcciones de constancia: el «~74» de M52/H196 estaba stale desde H192/B154 (tabla=87); margen futuro documentado en M52: genexpr del prefiltro 109,7M llamadas / 21 s (micro-opt loop plano, unidad propia). **Micro-items de la cola SALDADOS:** (1) housekeeping H195 → unificado en H196/ (7 extractos B159 + parser.prof v30 + poc_b159_{superficie,flipset} .py/.csv, verificado con `dir`; H195/ eliminado); (2) `dir archivo\` corrido — destapó bak huérfano `parser_v27.1_bak.py` viviendo en `scripts/pipeline/`, movido → archivo/ queda {v27.1, v31.0, v32.0}; (3) cierre H197 constatado: 3 commits pusheados a origin/main (`git log` a la vista). Constancia de método: DOS corridas de perfil quemadas contra v32.0 porque el copy Descargas→scripts/pipeline no se había ejecutado — el pin del orquestador (`[ABORT] pin de versión`) y el E1 del PoC frenaron exactamente como debían; verificación barata pre-corrida (`Select-String __version__` en DESTINO) adoptada como reflejo. Pendientes siguen: B147-1C + frontera-D (30+Mendoza) · B152 · B155-B158 · B160 · B161 · B163 · B164 · M44 · M47-M51 · M53(a) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H197 — **B162 CERRADO (parser v31.0→32.0, MAJOR): {en_consecuencia, atento_a} salen de T1 incondicional a `RE_DISPOSITIVO_VARIANTES_ZONIF_PERF` — perf-gated (RE_PERF en cola+wrap) SOLO en el zonificador (`detectar_apertura_dispositivo` +1 kwarg `zonif=False`, único call-site `zonif=True` = Pasada 1); en el RESOLUTOR siguen INCONDICIONALES.** Corrección de constancia sobre el alcance: el micro-item p1952 L923 (leído sobre el `.md`) adjudicó que el ancla del segmento 923-972 era **atento_a** (wrap del OCR «atento el carácter nacional…», minúscula, prev abierta), NO en_consecuencia — la clase es «variantes T1 FP-narrativas», con constancia madre **H041** (BITACORA L4028/L4055: trío {de_conformidad, en_consecuencia, atento_a} ya excluido del Tier 2 mid-line en mayo; línea-inicial quedó incondicional hasta hoy). Superficie corpus-wide (`poc_b162_superficie` v0.2, 4607 matches / 16 variantes, testigos 4/4): en_consecuencia 1411 matches / 471 anclas / 10 picks + atento_a 74/30/5 = perfil B067; **gate de resolutor MUERTO con dato** — el performativo vive ADENTRO del chunk, no en la línea del ancla (por_los_fund 342/342 picks sinPerfL, de_conformidad 212; 5 extractos leídos: 341_p774 revoca CORRECTO con perf wrapeado perfW=1/perfL=0 — falsifica la arquitectura H194-A2 pura; 330_p2520 «lo que así se ⏎ resuelve» perf a 5 líneas; 329_p2985 «hágase saber» ENCLÍTICO fuera de RE_PERF + doble pick = colisión del proxy 40-chars [el sumario duplica el dispositivo]; 346_p1117 costas genuino; 347_p109 → B164). Diseño adjudicado: zonificador-solo + red A1 de H194 (los genuinos PICKEADOS que pierden el ancla recuperan la zona vía el relabel del pick — medido: 4 a1_fired + 9 ancla==pick sin flip, incl. 329_p3493 = FN del proxy adjudicado por construcción). Flip-set SELLADO (`poc_b162_flipset` v0.1→v0.2, réplica fiel v31 CON relabel A1, candado E0 **5703/5703**, contrato leído del dump de superficie, no hardcodeado): **423 casos, 0 flips outcome/por_ello_idx/por_ello_text**, transiciones dispositivo→cuerpo/sumario/firma/residuo (máx 1428 líneas 329_p3235); **1 flip vecino-por-solape adjudicado TP** (330_p2122: el ancla caída del vecino 330_p2115 vive en las 16 líneas compartidas por `fin_extendido_pag_compartida`; el dump atribuye la línea al primer rango que la contiene) → contrato real: flips ⊆ {423} ∪ vecinos-por-solape. Ciclo consciente adjudicado con **perímetro COMPLETO programático** (`diff_perimetro_b162` v0.1, patrón H196): casos.csv 17 casos, columnas SOLO {word_count, wc_mayoria}, candado de decisión (outcome/is_merit/is_originaria/es_queja/voting_pattern/n_jueces) **0 flips**; votos.csv 27.818 filas idénticas en número, SOLO la denormalizada wc_mayoria en los mismos 17 (corrección de constancia: el contrato decía «votos sin cambio» pensando en identidad de filas y olvidó la columna denormalizada — identidad de voto intacta); zonas 423 casos ⊆ flip-set, 138.078→**137.979** (−99, merge de segmentos espurios). Mecanismo del wc adjudicado y es TP puro: los 17 son la clase `dispositivo→residuo_caso_anterior` y el residuo se EXCLUYE del word_count (H055/B083) → el golden contaba bleed del caso anterior como mayoría (339_p704 wc 2210→583 con 164 líneas de bleed; 340_p549 408) = **clase M50 parcialmente autocorregida**. textos.csv **byte-idéntico** (sha 7bac60b39d64 sin cambio) → candado blind por construcción; recursos byte-idéntico (57dca1d14947); editorial sin cambio. Regolden + manifest **[CLEAN] 64** — sha casos 71586cb1fd95… / votos bac640565cfd… / zonas dc1522e5c7f1…. Regresión propia post-fix: `poc_b162_flipset` v0.2 detecta layout v32 → E0 5703/5703 / **flip-set VACÍO**. **Absorbe M53(b)**: header del módulo reescrito (estaba clavado en «v17 beta», 15 versiones stale; ahora sin número, no puede envejecer); M53(a) NO se toca. Destapes → **B164** (347_p109: bloque con comentario DOCTRINAL «podríamos decir, conforme Carrió», outcome=revoca fabricado de narración — clase de entrada, no de anclas) · constancia 329_p4815 (pick en b0: el bloque arranca a mitad del dispositivo del anterior — familia frontera B147/M45). Micro-item 2 de H196 PARCIAL: commit pusheado ✓, .py en H196/ ✓, pero H195/ sigue vivo (7 extractos + parser.prof + superficie.csv + _tmp) y el `dir archivo\` no se corrió — decisión del operador pendiente. Pendientes siguen: B147-1C + frontera-D (30+Mendoza) · B152 · B155-B158 · B160 · B161 · B163 · B164 (nuevo) · M44 · M47-M53(a) · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H196 — **B159 clase B CERRADO (parser v30.0→31.0, MAJOR): `RE_DICT_HDR` pasa de prefijo-abierto a FORMA-TÍTULO LAXA — el «dictamen sin cierre» de H194 era el síntoma; la causa era un FP NARRATIVO del detector.** Causa raíz LEÍDA sobre los 7 testigos `.md` extraídos: **6/7** = el wrap del OCR deja «dictamen de la/del Procura…» a inicio de línea y `re.I` lo matcheaba → `dictamen_inicio` espurio → guarda H052 engulle dispositivo/firma/votos (334_p109, 337_p166, 337_p1006, 339_p662, 344_p1952 [el wrap cruza el banner de página], 344_p2123); **1/7** = clase distinta → **B161** (dictamen genuino como NOTA AL PIE «(*) Dicho dictamen dice así», intercalado a pie de página, nunca cierra — 332_p2418 + 5 hermanos corpus-wide). Calibración del discriminador sobre el universo COMPLETO (`poc_b159_superficie` v0.1: 3804 matches / 50 archivos): **capitalización à la H139 MUERTA** (8 títulos genuinos en minúscula = versalitas-OCR de 336.1, tomo hoy excluido pero futuro) · **prev_abierta MUERTA** (565 títulos genuinos con línea previa abierta) · **forma-título laxa GANA: quedan 3789 / caen 15 / 0 pérdidas** (slot de 1 token tolera títulos OCR-dañados «Geberal» 336.1 / «Genera» 338.1). Los 15 FP = los 6 testigos + 9 nuevos (329_p1638, 338_p1009, 340_p1542, 342_p1735, 344_p2307, 344_p3249, 347_p1944, 348_p763) — los 9 = **NO-OP adjudicado con dato** (la línea FP cae DENTRO de dictamen genuino, `dictamen_inicio` exento en Pasada 2; mina latente desactivada gratis). Flip-set SELLADO (`poc_b159_flipset` v0.2, réplica fiel v30.0 CON relabel A1, **candado E0 5703/5703, 0 mismatch**): **7 casos, 7/7 en contrato, 0 flips outcome, 0 por_ello_idx**. Ciclo consciente adjudicado con perímetro COMPLETO (diff programático casos.csv y zonas.csv contra golden: 7/7 ids EXACTOS, ningún 8vo) → corolario medido: **radio fin_real/frontera VACÍO** (los FP no anclaban el fin de ningún vecino). Adjudicaciones puntuales: `tipo_cuestion_federal` arbitrariedad→mixto 334_p109 TP (considerando destapado con ambas señales) · `dictamen_presente` True→False ×2 TP (334_p109, 340_p691) · votos SIN +filas (27.818 idéntico) — se recupera CONTENIDO, no cardinalidad (texto_voto/wc_voto/tipo_voto_sep poblados: votos Petracchi-Argibay y Maqueda de Editorial Perfil) · **is_merit_decision 0 flips** (verificado contra golden v30.0 vía git) · blind n300 byte-idéntica · zonas 138.037→**138.078** (+41). Regolden + manifest **[CLEAN] 64** — sha casos b27ca03940dd… / textos 7bac60b39d64… / votos aae443cdd1fb… / zonas 71359e8fec79… / editorial 30a6da652e3a… (sin cambio). Regresión propia post-regolden: flip-set VACÍO / E0 0 mismatch (pre-regolden da e0_mismatch=7 == flip-set, esperado, no FRENO); `poc_b159_superficie` queda como baseline histórico (regex vieja hardcodeada por diseño). **Destapes → B162** (dispositivo sobre-extendido en votos: `en_consecuencia` T1 argumental SIN guard performativo — 344_p1952 L1586 ~360 líneas · 344_p2123 L1237 [wrap en minúscula] y L1596; p1952 L923 ancla sin identificar, lectura pendiente) · **B163** (334_p109: el dictamen real de Righi zonificado como `sumario` — título no línea-inicial en el OCR, preexistente, quedó a la vista en el diff). **Apertura de sesión: perfil de performance v30.0** (cProfile 208,5 s / 301M llamadas: `zonificar_bloque` 65%; `linea_es_firma_de_juez` 1.701.762 llamadas / 114,7 s = **55% del runtime**, ~74 `re.search` de JUECES_CONOCIDOS por llamada ≈ 134M searches / 93 s) → **M52** (prefiltro de alternación única) + **M53** (consistencia RUIDO_FIRMA-vs-M46 + docstring de cabecera clavado en «v17 beta»). Constancia de método: Gate 1 VIOLADO por el asistente en apertura (DEUDA/BITACORA/MAPA/correr_pipeline estaban en uploads desde el inicio y se pidieron igual — el `dir` de inventario no se corrió); detectado por el operador al cierre. Pendientes siguen: B147-1C + frontera-D (30+Mendoza) · B152 · B155-B158 · B160 · B161-B163 (nuevos) · M44 · M47-M53 · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse (espera M43) · **M43 ÚLTIMA**.)

**Anterior:** 2026-07-12 (H193 — **B148 CERRADO (parser v28.0→29.0, MAJOR): guards del detector de firma — `linea_es_firma_de_juez` deja de disparar sobre atribuciones editoriales de sumario y cuerpo denso en nombres.** Espec calibrada por PoC iterado a nivel línea corpus-wide (`poc_b148_flipset` v0.1→v0.3, importa el parser real, scripts/diagnostico/H193/): v0.1 (espec H192 tal cual) tenía DOS clases de FP sistemáticas que los controles atraparon ANTES del fix — 521 firmas reales con calificador partido por el wrap («…NOLASCO (según su ⏎ voto)») y 71 continuaciones de firma con «)» colgante («cia) — LORENZETTI…»): la clase FRENO v27.0 a escala. Espec v2/v3: (i) RE_ATRIBUCION_SUMARIO con plurales y palabra intermedia; (ii) NÚCLEO de firma = strip de paréntesis balanceados SIN juez (cubre calificadores fuera de catálogo: «según mi voto», «ampliación de fundamentos», soft-hyphen — RE_CALIFICADOR intacta) + corte de fragmentos parentéticos wrapeados, y el match de JUECES_CONOCIDOS debe SOBREVIVIR en el núcleo; (iii) residuo-prosa sobre el núcleo (conjueces desconocidos preservados; enumeración 5317 sobrevive por diseño). **Flip-set SELLADO 3799 líneas / 1303 casos** (g1 1671 / gU 1401 / g2 727); adjudicado: clase-1 15/15, clase-2 8/9, NO-B148 17/17 TP (el control «esperado 0» era expectativa errada: kills en bleed son TP), hdr_sumario 0 (L2029 sin efecto). Regresión propia post-fix: flip-set 0 / viejo=True 19930→16131 (−3799 EXACTO). **Ciclo consciente adjudicado 100% TP:** contrato 0 flips outcome/voting_pattern/is_originaria/is_full_bench/is_merit_decision · votos 27818 byte-idéntico en identidad · zonas −649 filas / 552 casos, **552/552 ⊆ flipset, 0 ripple externo**, 0 casos sin firma · casos.csv 94 (word_count/wc_mayoria a la BAJA = evidencia nueva M50: el sumario etiquetado firma inflaba el conteo) · textos 2 filas (considerando 340_p204/345 descontaminados) · **2 linea_fin_real = reparación de FRONTERA de rebote** (337_p505, 340_p1070, adjudicados en .md: soltaron carátula+sumario del caso siguiente cuya atribución era el ancla falsa del fin — sub-clase frontera-por-atribución de la familia B147, no encolada, reparada gratis). Blind [CLEAN] · golden re-congelado · manifest [CLEAN] 64 · sha casos 06054f05b274 / textos 226671eb4134 / votos 0e1270a8f71d / zonas fda8e6045c80. **Corrección de constancia H192:** firma_raw de 346_p965 NO se reparó (la línea semilla «1°) Declarar que la Dra. Figueroa…» no menciona juez del set → el veneno es del COLECTOR, no del detector; las zonas de 346_p965 sí quedaron reparadas) → evidencia a B149-familia. **Residuo del pool: 217/398 → 101/125** (A>200 48→5 · B 21→1 [5317 por diseño] · C 18→8 · D 130→87 [FP-A M45, fuera de alcance]); a leer H194: 329_p4140, 339_p270, 339_p323, 348_p1751 (A) + 329_p4446, 331_p2363, 331_p364 (C) — esa lectura diseña la unidad siguiente. Pendientes siguen: B147-1C · B149 (evidencia nueva) · B152 · B155-B158 · M44 · M47-M51 · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · materia sin_ancla 1102 · CODEBOOK/Dataverse · M43 ÚLTIMA.)

**Anterior:** 2026-07-12 (H192 — **B154 CERRADO (ciclo de DATO, parser v28.0 sin cambio de código): tabla de jueces 74→87** (+13 conjueces: Müller, Aranguren B.E., Irurzun, Lozano, Boldú, Sánchez A.G., Barreiro, Sotelo de Andreau, Bejas, Candisano Mera, Llorens, Moltini, González R.L.; +2 ensanches: Leal de Ibarra inicial «M.», Tazza OCR «Alejando»). La adjudicación por lectura de Aranguren/Irurzun destapó el cluster de paneles con conjueces t.348-349 (Tabacalera Sarandí) incl. órdenes INVERTIDOS «Apellido Nombre» (348_p563/569/716/755); descartes con constancia: Juan José Aranguren (ministro PEN, bleed 339_p1223, persona distinta de Beatriz Estela) y Barreiro Deymonnaz (letrado, bleed 330_p2527). Flip-set convergido en 3 iteraciones: **24 casos / +45 jueces / 0 pérdidas / 0 full_bench / 0 fuera del pool adjudicado**; contrato verificado con diff ALINEADO por caso_id (instrumentos nuevos `diff_casos_b154.py`/`diff_zonas_b154.py` — el diff del gate es posicional y se corta en 25): 1 flip de decisión TP (344_p1557 voting_pattern segun_su_voto→mixed = calificadores Irurzun/Sotelo recuperados). Ripple zonas +10 = 2 TP + 5 FP clase-B148 aceptados con constancia (329_p5317, 348_p569, 346_p1564, 348_p61, 348_p841 — daño canónico CERO verificado; pasan al pool B148). Corrección de constancia: el word_count +5 de 338_p1433 es cola de firma del caso ANTERIOR reclasificada residuo→firma (clase FP-A M45), no ripple TP. Candado blind intacto POR CONSTRUCCIÓN (textos.csv byte-idéntico al sello H191). **Además: DIAGNÓSTICO B148 COMPLETO** — `linea_es_firma_de_juez` (L1842-1876) leída ENTERA por primera vez + Pasadas 1-3 de `zonificar_bloque` + `linea_es_header_sumario` + `RE_HEADER_VOTO_DISIDENCIA`: dos causas raíz exactas verificadas en código (el `^` de RE_HEADER_VOTO_DISIDENCIA no tolera guión/paréntesis de las atribuciones editoriales; linea_es_header_sumario exige «./:» que las voces caps no tienen → `_en_sumario` inerte); pool medido `poc_b148_cardinalidad` v0.1 = 217 casos / 398 tramos firma-pre-dispositivo (A>200wc 48 ≈ los 49 BUG-1 de M45); adjudicación por lectura de 34 casos / 99 tramos (`dump_b148_tramos.md`): 15 SUMARIO-atribución + 9 CUERPO-denso + 5 no-B148; firma_raw mayormente DESACOPLADO del daño de zona (5/6; excepción 346_p965 envenenado). **Fix A diseñado** (guard de atribución + predicado residuo-forma-de-nombre, en el detector, causa raíz); **opción B (pasada correctiva por umbral wc) DESCARTADA como parche, no encolada**. Implementación → H193 (PROMPT armado). Destapes: evidencia B149 (330_p3801) · evidencia B155 GRAVE (348_p1553 cuenta al letrado Belluscio como juez) · M50 (wc incluye zona firma) · M51 (exclusiones corpus-drift como dato). Pendientes siguen: B147-1C · B148 (H193) · B149 · B152 · B155-B158 · M44 · M47/M48/M49/M50/M51 · residuo B089-B096 · B146 · Hotesur 348:18047-18076 · diagnóstico materia sin_ancla 1102 · CODEBOOK/Dataverse · M43 ÚLTIMA.)

**Anterior:** 2026-07-11 (H191 — **B153 CERRADO (parser v27.1→28.0, MAJOR): `JUECES_CONOCIDOS` externalizado a DATO (`_meta/jueces/jueces_csjn.csv`, 74 entradas: 56 migradas verbatim + 18 nuevas + 2 ensanches) + columna `jueces_desconocidos` RE-CONECTADA** (estaba muerta por construcción: `conocido=True` hardcodeado + filtro `not conocido` en el writer = vacía desde siempre; la lista real solo iba al print). Sesión doble: **(a) Unidad B — auditoría de derivers post-B147-1A (read-only):** 0 degradación — partes recurrente_ok 3882→3885/3886 (mérito 90,3% plano), materia 77,2→77,0% (composición: originaria 546→596 == is_originaria del parser, 0 mismatch), gate es_revision_fondo == is_merit 2967; headroom nuevo → M48; 2 discrepancias PROMPT-vs-disco documentadas (split tipo_entrada; votos sello 27724 vs golden 27712). **(b) B153:** PoC con triple candado (E0 réplica==publicado 0 diffs/5703 · E1 CSV==espec · E2 código instalado==espec, corrido sandbox + disco), flip-set 35 casos / +48 jueces / 0 pérdidas / 0 FP fuera del pool; adjudicación de 5 descartes con constancia (RICARDO LUIS=truncamiento upstream → B158; HIGTHON ya contada; ASOCIART/DARIMAR=bleed → B155). Ciclo consciente: contrato verificado RETROACTIVO (outcome 0 diffs distribución completa · is_merit 2967=2967 · is_originaria 596=596; voting_pattern 2 flips TP unanime→mixed = calificadores recuperados 329_p3221/3235); **ripple de frontera MAYOR que el PoC y adjudicado TP**: reconocer conjueces extiende `collect_firma_lines` → firma_raw recupera texto (1303 nj 1→5, 1305 2→6, 2830/3221/3235 ganan nombres; votos +61 vs cota +48; el «Otero sin LUIS» era artefacto de truncamiento, la firma completa dice LUIS CÉSAR OTERO). Destapes del ciclo → **B154** (Müller nuevo conjuez + Leal de Ibarra inicial «M.» + Aranguren candidata — la columna re-conectada ya detecta), **B156** (is_full_bench ==5 no period-aware; FP aceptado 330_p224), **B157** (330_p224 fecha imposible 2007/panel 1998-2003), **M47** (períodos de jueces en la tabla → validador n_jueces-mínimo + full_bench period-aware). golden re-congelado, manifest [CLEAN] 64, sha casos 031b5759912b… v28.0. Constancia de método: el regolden corrió pegado al consciente por bloque de comandos copiable (error de armado del asistente, no del operador); adjudicación ejecutada retroactiva ANTES del commit, contrato verificado. Candado blind PENDIENTE de verificar (textos.csv cambió en 5 filas firma_raw; correr build_m20 + git status — esperado byte-idéntico, la clave no lee firma_raw). Pendientes siguen: B147-1C · B148 · B149 · B152 · B154-B158 (nuevos) · M47/M48 (nuevos) · residuo B089-B096 · M44 · B146 · CODEBOOK/Dataverse N=5894 · M43 ÚLTIMA.)

**Anterior:** 2026-07-11 (H190 — **B147-1A CERRADO (parser v26.1→27.1): retroceso de frontera fina en `detectar_fin_real`, corrección de cardinalidad 51→1866.** Mecanismo adjudicado sobre 8 testigos `.md` que CORRIGE el modelo H188: Pista 1 corta en carátula−1 pero deja colgando el material PRE-carátula del siguiente (rótulos/banners/apertura de dictamen); Pistas 3/4 anclan en el DICTAMEN del siguiente y absorben carátula+sumario ENTERO (perfil causado por token corto «Lumi»<5 o divergencia OCR índice/cuerpo «Hurting»/«HURTIG» → fix independiente del token). PoC v0.1→v0.4 (`scripts/diagnostico/H190/`, flip-set 1866/5542, B 91/91 TP, anclas 5/5): guards firma-versales + header-voto + nombre-propio salidos de la adjudicación en disco. **FRENO intermedio documentado:** el consciente de v27.0 violó el contrato (votos −42, `firma_raw` truncada ~34: el fragmento final de firma wrapeada «LORENZETTI.» no matchea `JUECES_CONOCIDOS` nombre+apellido) → guard continuación-de-wrap (v27.1) verificado y re-ciclado; 329_p4506 (conjuez Fernández) reparado de rebote. Ciclo sellado: regolden + manifest [CLEAN] + regresión propia del PoC = 0 recortes corpus-wide. Colaterales: 3 FP de la bandera-1 del diag H188 verificados en `.md` (345_p683/330_p2892/330_p3126, frontera perfecta) · 3 candidatos apéndice-1C flageados (339_p1648/340_p1993/345_p1138, detector `b_descarto_propio`) · under-trim residual 345_p1219 (≤1 línea, carátula mixta wrapeada). Pendientes siguen: B147-1C · B148 · B149 · B152 · B153 · residuo B089-B096 · M44 · B146 · CODEBOOK/Dataverse a N=5894 · M43 ÚLTIMA.)

**Anterior:** 2026-07-11 (H189 — **B147 fase 2 ADJUDICADA + B151 CERRADO + M46 suplemento editorial: los 4 fallos fantasma RECUPERADOS, N 5890→5894.** Adjudicación de los 46 candidatos por lectura (lote extraído + cruce en disco): 43 FP (24 solape / 13 bleed editorial / 6 multi-resolución) — la cota «27-46 ausentes» se corrige a 4. Causa raíz de los 2 pipeline leída en código: RE_ANCLA exige ':p.' juntos y el OCR degrada de a un token → entrada pegada a la siguiente → página sin fila (B151, construir_catalogo v1.01→v1.04, PoC lado-índice 10/14.406=0,07%). Los 2 editoriales (Lombardi 333:1966, Mercante 349:43) NO están en el índice oficial → suplemento editorial curado (_meta/catalogo_suplemento_editorial.csv, M46). Dos ciclos --consciente/--regolden sellados; reparaciones colaterales: Tedesco/Parques/Décima descontaminados (F002 cerrado), Bergés 2218 panel 1→6, Chabán 2221 quimera resuelta (procedente→desestima adjudicado). Destapes nuevos: B152 (Figueiredo, colisión de página → schema sub-página) y B153 (conjueces Lozano/Rodríguez Basavilbaso no reconocidos en firma). Pendientes siguen: B147-1A/1C · B148 · B149 · residuo B089-B096 · M44 · B146 · M43 ÚLTIMA.)

**Anterior:** 2026-07-11 (H188 — **M45 fase 1 ADJUDICADA (sesión de diagnóstico, pipeline INTOCADO**: 0 scripts de pipeline, 0 outputs canónicos, 0 `__version__` de la cadena; manifest vigente [CLEAN] 64 sin re-sello — Paso 2 del cierre N/A; blind N/A). Instrumento validado en su **primer uso en disco** (pendiente H186/H187): las dos banderas de la gramática de zonas del explorador v8 reproducen EXACTO sobre `zonas.csv` real con la lógica textual de `compute_zona_metrics._flags` (154 y 179). Veredicto: **ninguna es detector limpio de mis-zonificación**. **Bandera 2 (firma-antes-de-dispositivo, 179):** FP-A 64 (firma del caso previo en la cola-residuo, wc≤30; confirmado 4/4 por lectura: 329_p2179, 333_p9, 337_p346, 341_p2019) + residuo-miss 14 (330_p1927) + BUG-1 49 (`residuo`+`firma` etiquetan la cabeza del propio caso: 334_p1461, 333_p385) + BUG-2 52 (`firma` dentro del cuerpo: excusaciones/nombres densos 329_p3649/339_p1371 · miss de dispositivo «Que por lo expuesto…» 329_p2596) → **mis-zonificación genuina 101/179 = 56%** (el pase estructural inicial sobre-estimaba el FP; el discriminador real es wc + posición del tramo respecto del residuo, salió de LEER). **Bandera 1 (epílogo-no-terminal, 154):** es un **detector de bleed de frontera de caso**, no de zonificación; partición reproducida en disco (`diag_frontera_b1.py` v0.3) = 51 carátula-suelta-1A + 27 fantasma-1B-fuerte + 19 fantasma-1B-ambiguo + 21 solape-1B' + 13 apéndice-1C + 23 epílogo-previo-FP. 4 findings del parser localizados en su capa real por LECTURA de `zonificar_bloque` (~2746-2969), `detectar_fin_real` (~2477-2650) y el acople en `procesar_archivo` (3572-3610). **Hallazgo mayor: la familia B012/B045 (fallos ausentes del corpus) dimensionada por primera vez = 27-46 candidatos (~0,5-0,8% de 5697), concentrados en tomos 329-331.** Findings nuevos → entradas B147/B148/B149 abajo; M45 marcado ADJUDICADO. Scripts: `scripts/diagnostico/H188/diag_frontera_b1.py` v0.3 (read-only, validador del finding 1). Pendientes encolados siguen vigentes: adjudicar 27+19 fantasmas → recuperación al catálogo · residuo B089-B096 · M44 · B146 · audit B137 · B144 · B126 · Hotesur real · M43 ÚLTIMA.)

**Anterior:** 2026-07-11 (H187 — **B145 CERRADO (derivar_partes v0.17→v0.18)**: `RE_MARK_REC` = gramática v2 portada de `RE_PIE_START` (extraer_epilogos v0.4 / parser 26.1) + guard «contra» pre-verbo. PoC escalera E0→E3 sobre epilogo.csv v0.4 real (poc_b145_mark_rec v0.1): universo ok 4381 == sello, E0 match 3722, fix recupera **50 / pierde 0 / 4 clause_movido** — la magnitud real no era «y fundado» (3) sino el **«por:» de tomos viejos (35/50)**, gap H161 nunca medido. Guard «contra» (tempered dot): superficie corpus-wide = 1 línea exacta (el FP 340_p437, cita queja OIT, sub-clase M44 «contra pre-verbo»), 0 genuinos afectados — divergencia DELIBERADA vs RE_PIE_START porque acá el marcador CAPTURA. «Por libre» (rama 5) DIFERIDO → **B146** (sub-clase «interpuesto a favor de X por su defensor», parte pre-«por»). Diff en disco adjudicado 52/52 (diff_partes_b145 v0.1): 34 GANA + 8 CAMBIA_FUENTE + 10 MOVIDO (todos mejoras/neutrales; eyeball 344_p645 contra el `.md`: el pie nombra a Omint = SUCESORA por fusión de la ejecutada — el pie más preciso que la carátula, doctrina de cascada vindicada) + **PIERDE 0**. Efecto: recurrente_ok 3848→**3882**, mérito **2677/2965 = 90,3%** (+25), epilogo_sin_marcador mérito 188→163. Colaterales documentados: 3 roles perdidos caratula→epilogo (población M33) + micro-gap RE_MULTI (señal plural en la línea del marcador, fuera del clause: 341_p1727 multi si→no). Parser [CLEAN] 5/5 sin re-golden (flip en deriver, fuera del harness — instancia M36); manifest re-sellado [CLEAN] 64 (partes.csv sha 6ef71c06167a… v0.18). Candado blind N/A. Pendientes encolados siguen vigentes: 18 outlier_epi · residuo B089-B096 · M44 · M45 · audit B137 · B144 · B126 · B146 (nuevo) · Hotesur real · M43 ÚLTIMA por decisión H185/H186.)

**Anterior:** 2026-07-06 (H186 — **Explorador v8 (M16 CERRADO)**: sesión de herramienta, pipeline INTOCADO (0 scripts de pipeline, 0 outputs canónicos, 0 `__version__`; manifest vigente [CLEAN] 64 sin re-sello — Paso 2 del cierre N/A). `scripts/explorador/exploradorv8.py` + README: joins graceful de los 4 sidecars del deriver sobre casos.csv (recursos con `causa_inadmisibilidad` recuperada en la UI — muerta en el explorador desde H148 —, partes, epilogo sin cargar texto, materia con capa/fuente), métricas por zona en namespace `wcz_*`/`nseg_*` (fix post-smoke: `wc_dictamen` del pivot colisionaba con la columna homónima del parser; namespace blinda contra futuras `wc_*`), **gramática de zonas** (instrumento NUEVO, 0 antecedentes por grep en DEUDA/BITACORA): secuencia colapsada por caso + 14 banderas calibradas sobre los CSVs reales H185 (sin firma 20 · sin dispositivo 49 · firma ≥4 seg 453 · firma >200 wc 142 [wc firma p50=20 / p95=71 / max=18.353]; la gramática modela el patrón multi-voto para no fabricar FP), tab Auditoría (banderas click-para-filtrar + muestreo reproducible por seed + marcado TP/FP/dudoso con export CSV) que cierra el pendiente M16 «modo auditoría-de-precisión», y panel inline de considerando/por_ello/firma completos desde textos.csv (H113) que cierra el otro pendiente M16. **Poblaciones NUEVAS SIN ADJUDICAR → M45 (nuevo):** epílogo-no-terminal = 154 · firma-antes-de-dispositivo = 179 (señal adjudicable, NO bug demostrado). **DECISIÓN DE SESIÓN: madurar el pipeline antes del siguiente κ** — reafirma la postergación de M43 decidida en H185. Los pendientes encolados de H185 (18 outlier_epi residuales · residuo B089-B096 · B145 · M44 · audit B137 · B144 · B126 · Hotesur real) NO se tocaron, siguen vigentes.)

**Constancia H184 (encabezado histórico):** B117 F2 EJECUTADA Y CERRADA (parser 25.0→26.0→26.1, MAJOR; golden re-congelado, manifest [CLEAN] 64) — el detalle completo vive en la constancia H184 de la entrada B117: `RE_EPILOGO_MARKER` nueva = escalera v2 consolidada, SOLO en el sitio del marker (`RE_DATOS_PARTES` INTACTA para A001) · regresión del fix EXACTA (markers vivos 9882+1, 34/34 testigos, cae 0) · **hallazgo del dump: clase «Queja/Causa» FUERA del universo F1** — la regex vieja no anclaba `Queja` y exigía `Causa:` pegado → 104 markers nuevos, adjudicados por lectura **104/104 espurios**: 103 narrativa «causa …(Fallos: …» matada en **26.1** (rama `(?i:^Causa\s*:)` anclada verbatim vieja, 0 pérdidas del universo F1 por construcción; 87/87 líneas únicas mueren, 21 controles sin diff) + 1 FP ACEPTADO documentado (340_p437 «Queja contra el Gobierno…» = cita de queja OIT caso 2240/informe 332, leída en .md; sub-clase M44 «contra pre-verbo») · ciclo --consciente x2 (26.0 y 26.1): **casos/textos/votos/editorial byte-idénticos → 0 flips de decisión/outcome/mérito, M43 no contaminada · materia/recursos hash-idénticos al pre-fix → 0 ripple** · único CSV del parser que cambia: zonas (−992 segmentos) · **corrección de constancia: el «920 (86+834)» de F1 era marker-level; efecto real zona-level = 728 casos (68+1 caída entera + 655 parcial), conciliado EXACTO en disco (conciliar_f1_h184: 920 − 19 todos_caen-sin-zona-por-guarda-dictamen − 173 mixtos-con-markers-redundantes = 728, anomalías 0)** · 470.005 wc de cuerpo recuperados / 655.469 wc de epílogo espurio descartado; Mazzeo 330_p3248 epi 19.962→56 · corrección de constancia 2: casos.csv NO tiene columnas wc_cuerpo/wc_epilogo/wc_residuo (viven en zonas.csv; el contrato del PROMPT sobre-predijo) · **residuo B089/B096 INDEPENDIENTE de B117 demostrado** (selección wc_residuo>300 recomputada = 793: 0 bajan de 300, 0 bajan algo) · epilogo ok 4402→4377 (via_firma 98→100) / partes recurrente_ok 3848 (67,5%; mérito 2652/2965 = 89,4%). Scripts: dump_diff_h184.py + conciliar_f1_h184.py + pocs postfix (scripts/diagnostico/H184/). Candado blind N/A (clasificador e insumos n300 intactos; casos/textos byte-idénticos). PENDIENTE H185: **M43** (re-κ ciego del eje unificado 2965, pre-Dataverse v2) · **residuo B089-B096** (adjudicar corrida gemela H182, con independencia de B117 probada) · RE_PIE_START ensanche con la gramática v2 (unidad downstream opcional, fuente única) · M44 (+sub-clase «contra pre-verbo», testigo 340_p437) · audit B137 · B144 · B126 · Hotesur real.)


<!-- H233:agregado:inicio -->
## Secciones históricas de DEUDA_TECNICA.md (hasta H232)

Lo que sigue es el texto que `DEUDA_TECNICA.md` tenía fuera de las entradas cuando se migró en H233. Está sin cambios y en el orden en que estaba. Incluye el título y la convención vieja, el estado del corpus (con cifras de H079), el tablero que se escribía a mano (sin las filas que pasaron a un archivo de `deuda/`), los títulos de sección, el mapeo de IDs históricos y el resumen ejecutivo. Es historia. El tablero vigente es `DEUDA_TECNICA.md`, que se genera.
<!-- H233:agregado:fin -->

# Deuda Técnica

Lista canónica de bugs del pipeline corpus-csjn y de la herramienta auditora
(`scripts/auditoria/auditar_fallo.py`). Una entrada por bug. Las entradas con
referencia §X.Y apuntan a `archivo/docs/PIPELINE_v1.md` (deprecado H062) para
contexto histórico del diagnóstico original; el estado vivo de cada bug está
en este archivo.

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
| csjn_casos_textos | separar texto pesado (desbloquea materia capa 2) | pendiente, PRIORITARIO |
| M20 | refactor `outcome`→disposición+parte (molde SCDB, unidad parte×recurso) | **VALIDADO H120** (n=300 completo): disposición 0,857 (confirma tesis), reenvía 0,773 (cruce valida codebook: deja_sin_efecto reenvía 71% vs revoca 44%), parte_ganadora 0,788, **certiorari criollo queja 95% vs concedido 68%**. Falta: `derivar_recursos.py` + re-golden + merge. **NUEVO campo:** vía ordinario/extraordinario (interactúa con dictamen). **H165:** el golden se armó sobre el universo que EXCLUYE originaria-de-fondo (guard #1 de B119, premisa SCDB falsa → **B136**); ampliar `is_merit` a las 167 originarias-de-fondo (153 con Estado) obliga a re-codificar partyWinning para ellas + re-κ |
| M19 | kappa / doble codificación + sección reliability del CODEBOOK | titular n=300 hecho; **κ(parser↔gold) cerrado H139** (5 vars, IC bootstrap, `kappa_confiabilidad.py` v1.0); **gate limpio H140 (0,813 [0,741–0,873] held-out de facto, vs 0,933 in-sample)**; doble-codificación + sección CODEBOOK + muestra fresca gate (M20-b) pendientes |
| M25 | `parte_ganadora`: detector real del texto (hoy derivada de disposición, techo 0,889) | **DESCARTADO H158 (lockeado)** — historial previo, vigente hasta H157: diseñado H140; banco 15 casos (8 parcial + 7 inversiones de rol). **Gold listo H151** (`parcial`→binario SCDB, bycatch blanqueado, `planilla_M20_57GOLD_parte_limpia.xlsx`, 134 fondo / 110 gana / 24 pierde); κ recomputado **H151: 0,784** [.632–.908] (n=134, acuerdo 0,933, sustancial; sube de 0,653 por el colapso de parcial; techo = 7 inversiones de rol). **Output binarizado H153** (`clasificador_disposicion` v1.09, `modifica→gana`, `parcial` fuera del OUTPUT, `recursos.csv` {2335/537/3018}, κ 0,784 sin cambio). **DESBLOQUEADO H156** — M29 ya deriva `recurrente_rol` (el insumo que pedía la entrada de M25); el detector de las 7 inversiones de rol puede construirse. MATIZ: rol poblado solo en ~1276/3749 (penal 466 / demandada 369 / actora 343 / etc; sin_rol 2473) → refina partyWinning donde hay rol, medir cuántas inversiones caen en cobertura antes de prometer el salto de κ. Detector de texto pendiente. **H157:** validado gate A (eyeball) + fix de rol masculino (v0.6) → **rol procesal usable sobre mérito 32,1%→38,0% (+169)**; las 7 inversiones del gold tienen partes nombradas (no caen en los defectos del eyeball) → el detector puede construirse ya. Insumo: `csjn_casos_partes.csv` v0.6 + `recursos.csv` (parte_ganadora) + gold `planilla_M20_57GOLD_parte_limpia.xlsx`. **H158 — DESCARTADO y LOCKEADO:** probadas las dos rutas determinísticas (cruce rol; marcador de disposición), ambas over-firean; la señal de inversión es de mérito, no patrón → detector inviable. Sin cambios canónicos. No reabrir sin evidencia nueva. |
| M26 | refactor admisión/mérito: de-interleave de `outcome` en dos canales canónicos (`admision` + `disposicion` multiclass + eje coarse fondo/procedimiento/originaria) | **DISEÑADO H141 + Fase 1 A/B CERRADA H142** (175/153 reproducido en disco; doctrina admisión/mérito LOCKED; canal admisión = `queja_resultado`+`procedente`/`admisible`; perillas grant_remand/originaria con sensibilidad +16/+22/+32); Fase 2 = cirugía parser [próxima]; reabre κ + republica Dataverse; handoff `PROMPT_H143_cirugia_parser.md`. **Paso 3 (H147) scopeado:** `outcome`→legacy congelada; gate swap; detectores caducidad 13/13 + desistimiento 10/10; abstracto=admisibilidad (no relocaliza); causa al deriver. **Paso 3 (H148) IMPLEMENTADO + CERRADO:** `clasificador_causa.py` NUEVO (gate=inadmite); parser v22.0 sin columna causa; B133 cerrado; detectores caducidad 13/13 + desistimiento 10/10 + abstracta (guard disposicion∉fondo); A/B 134 deltas; invariante causa⟺inadmite (1107); manifest 64. **Pendiente paso 4:** re-golden full + recomputar todos los κ + camelCase + republicar Dataverse. **Paso 4 (H149) PARCIAL:** κ v22.0 recomputado (in-sample, sellado); `admisibilidad`=SÍNTESIS (sin κ independiente, confiabilidad compositiva); κ-causa diferido; **camelCase DESCARTADO**; cadena sin cambios (manifest 64). Sigue → M27 (PROMPT_H150) |
| M27 | vocabulario canónico de `causa_inadmisibilidad` sobre el tratado de la Secretaría de Jurisprudencia (`documento__37_.md`) | **ABIERTO H147** — mapeo verificado (8 causas ✓; 5 gaps: interposición incorrecta / tribunal superior de la causa / relación directa / CF oportuna / salto de instancia); ~95/429 del cajón SIN_CAUSAL recuperables; valida polisemia caducidad (§2.6.1/§2.6.2); un detector por causal con disciplina holding-vs-antecedente, commit separado. **Próximo H150 (idea Guillermo):** parsear el tratado como 2do corpus → `causal → [casos_id] → fraseo` = gold EXTERNO case-level (supervisión a distancia, las citas de la Secretaría son las etiquetas); handoff PROMPT_H150 |
| M35 | `csjn_editorial_indice_partes.csv` = output **FÓSIL** (productor muerto H061; manifest L115 mal atribuido a `parser_editorial`) — demover | **APLICADO H167 (①②③ de 4)** — ① fuera del set canónico: `generar_manifiesto.py` v1.7→v1.8, `OUTPUTS` 10→9, `--verify [CLEAN] 64`, `check_regresion [CLEAN]` 5890; ② preservado **trackeado** en `archivo/fosiles/` (insumo B115/M32); ③ redundancia **reproducida en disco** (crosscheck EXTRA-vs-`catalogo` v.H167): 478/478 EXTRA + **358/358 SOSPECHOSOS** en catalogo con `nombres_indice`, 0 fuera. Productor-muerto confirmado (grep: único writer `H061/crosscheck`). **④ PENDIENTE H168:** de-publicar de Dataverse (doi:10.7910/DVN/TJTVKW) + subir manifest v1.8 — a mano, irreversible; publicado quedó atrás (10 outputs). Registro: el commit no fue `git mv` (fósil untracked, ya relocado de antes 23/5); `scripts/auditoria/` gitignored → crosscheck one-shot, no commiteado |
| M36 | harness de regresión cubre solo los 5 CSV del parser; los derivers **SIN golden** | **NUEVO H166** — confirmado. **Actualizado H167:** tras M35 son **4** derivers sin red (partes/materia/recursos/epilogo); el `indice` fósil salió del set canónico. Extender golden a los 4 derivers o englobar en M24 |
| M29 | capa de partes (petitioner/respondent): recurrente/recurrido + rol del epílogo editorial | **capa 1 (epílogo) CERRADA H154** — `extraer_epilogos.py` v0.2 + `derivar_partes.py` v0.2. **PASO 4 (carátula) CERRADO H156** — `derivar_partes.py` v0.5: fallback desde `case_name_cuerpo` cuando falla el epílogo, aditivo puro, 0 regresión (diff 169 filas). **recurrente_ok 3641→3749** (+108 nombre vía carátula) + `caratula_rol_sin_nombre` 61; **cobertura mérito 88,4%→90,5%** (91,8% nombre-o-rol). Manifest [CLEAN] 65. Hallazgo: DOS ejes — Eje B recurrente/recurrido (=petitioner) ≠ Eje A actor/demandado. **Pendiente: validar 91,8% (eyeball) + capa-cuerpo tail (~235 mérito, carátula plana, ver B-tail) + frente 3 arrastre de zona (~103)**. Desbloquea M25 (rol disponible). **H157:** eyeball (gate A, 30 casos) → **parte 96,7% correcto** + 91,8% conteo confirmado real; **fix de rol masculino v0.6** (rol +242, 191 nombres limpiados, 0 regresión). `recurrente_ok 3749→3745`, `caratula_rol_sin_nombre 61→65`. Tail (~235) y frente parse_parte (ticket consolidado) siguen pendientes. **H160 — Capa 2 (parseo) CERRADA + capa CARÁTULA nueva (`derivar_partes` v0.7→v0.11):** frente `parse_parte` CERRADO (ver fila propia: MP `mp_fiscal`/`mp_defensa`, representado, penal, `por_derecho_propio`, fix `Dr.`). **Capa carátula — recuperación de NOMBRE del `rol_sin_nombre`:** `rol_causa` (el token actora/demandada del marcador "deducido por la actora EN LA CAUSA X c/ Y" elige el lado de la causa: actora→X izq, demandada→Y der; sigue Eje B, la causa solo provee el nombre del lado ya señalado) **recupera 66 nombres** (41 actora + 25 demandada, **0 swaps** validados contra el lado de `c/`) + name-match letrado↔carátula normal "X c/ Y" (≥2 tokens apellido+nombre → `por_derecho_propio`, p.ej. Szelagowski/Gil Domínguez, 2) + fallback `solo_letrado`→`derivar_de_caratula` (PASO 4 también cuando el epílogo solo nombra al letrado, preservando el recurrido del traslado). **`NAME_RECOVERED` 43→106, `solo_letrado` 47→9** (los 9 residuales = letrado de parte no nombrada ni en epílogo ni en carátula, sentinel correcto). Capa 0 deshifenización soft-hyphen (3079 epílogos afectados, 420 nombres limpios). Validado vs 10 fallos enteros extraídos (Szelagowski/Gil Domínguez→pdp, Torre/Benegas/Laitán→actora con nombre, Zubiri/Castellucci, 329_p1541→Torres/penal). **H161 — recupero del pie perdido (`extraer_epilogos` v0.3 + `derivar_partes` v0.13, filas propias):** fallback `sin_zona` + fix colisión terminador-Norma → **cobertura mérito `recurrente_ok` 91,9%→92,8% (2637→2664, +27)**; overall 3806→3845. Distribución de fuente (3836 con nombre): epílogo 3690 (`recurso` 2618 + `+traslado` 1072 + `nombre_recurrente` 8) · carátula 125 · carátula_vía_letrado 13. **H162 — handler de INVERSIÓN (`derivar_partes` v0.14, ver fila parse_parte L184):** 146 recurrente + 4 recurrido + 2 correcciones; `recurrente_ok` 3845; sha `f2894294…`. **H163 — cruce NOMBRE-desde-índice (`derivar_partes` v0.15):** `_partes_desde_indice`+`_refinar_nombre_desde_caratula` cruzan `case_name_indice` "X c/ Y" anclado a `c/` para los rol-conocido-sin-nombre → **42 nombres** (eyeball 42/42); `recurrente_ok` 3845→3846 (calidad, no conteo); sha `8b5eb721…` v0.15, `[CLEAN] 65`. **Capa de adjudicación manual v0.16 CONSTRUIDA y REVERTIDA** (override pisa el regex y tapa los fallos; no escala a 60k). **Gold congelado fuera del pipeline:** `partes_gold_nombre.csv` (72: 42 `caratula_c/`/regex-OK + 27 `pipe_editorial` + 3 `cuerpo_caption`/regex-NO); cobertura regex-vs-gold **42/72**. **Pendiente H164:** ¿`csjn_editorial_indice_partes.csv` conserva el `c/` que el índice colapsado perdió? → cruce vs gold (27 `pipe`) + caption del cuerpo (3) → medir, no parchear. |
| B135 | `is_originaria` SUBDETECTA (señal de demanda originaria disponible pero no usada en el gate) | **(a)+(b) CERRADO H172** — cableado a parser v23.1 (mask RE_RUNNING_HEAD antes de _unhyphenate + 5ª señal «competencia originaria» pelada con 4 guards por-match local/apelada/precedente/provincial W=120). Flip-set 43 (PoC poc_b135_flips v0.1→v0.3, anclas A1-A6 [OK]) = 39 TP + 4 FP-F5 aceptados 0,07% (349_p163/347_p2146/347_p2286/334_p1842). is_originaria 546→589; ripple is_merit 3003→3006 (+6/−3, B136). Divergencia M39 234→219, M1-parser=0. Ensanche art.117 RECHAZADO (0TP/1FP). M1 15→14 (337_p901=Duarte FP-CIDH). **(c) señal compuesta PENDIENTE** (case_name+corroboración+ausencia recurso; precisión case_name-solo ≈11% H156). Paso 1 de M39 EJECUTADO. **H178 (paso 3): 3 originarias no capturadas (329_p3403, 344_p3476, 348_p473) quedaron is_merit=0 como costo documentado — (c) las recupera de punto único vía la rama originaria del gate, lo que le sube el ROI**. **(c) CERRADO H181** — señal 6 compuesta (case_name ensanchado-invertida ∧ pelada-con-guards sobre ventana Resulta, parser v24.1); flip-set 6=6TP/0FP; orig 589→595, merit +5 vía gate (+1 Equística vía v1.16). Corrección H178: los «3 autorreparables» eran 2+1 espurio (348_p473 = fila fantasma → B045). **B135 COMPLETO** |
| M32 | clasificador de TIPO SCDB (petitioner/respondent): mapear el NOMBRE del recurrente (M29) a la taxonomía categórica de Spaeth (~200-300 clases: Estado federal / provincial / empresa / particular / imputado / agencia) | **NUEVO H156** — capa nueva, NO fix. M29 da nombre + rol procesal; el TIPO no está en el texto (es conocimiento del mundo) → requiere clasificación inteligente, NO regex. Complicaciones: misma entidad mil grafías (AFIP/DGI), ambigüedad real, cola larga (empresas/personas). Opciones: (1) diccionario+reglas (determinístico, auditable, techo bajo); (2) LLM (cubre cola larga, ROMPE determinismo REE/Dataverse); (3) **híbrido rec.** (80% determinístico + residuo a modelo con revisión, salidas congeladas + κ). Llena el gap "petitioner/respondent prospectivo" del CODEBOOK §10. Va DESPUÉS de M25. Antes: verificar la lista exacta de códigos del codebook de Spaeth para fijar el crosswalk. **NOTA H157 (vínculo con `materia` v3.2):** M32 y `materia` son el MISMO tipo de problema (clasificación semántica, no extracción de patrón → híbrido determinístico+clasificador, gold nuevo, validación REE con discusión del no-determinismo) — conviene encararlos con el mismo molde arquitectónico. **Decisión de taxonomía PENDIENTE (M32):** ¿adoptar la taxonomía de Spaeth tal cual (crosswalk 1:1, comparabilidad directa con SCDB) o una adaptada al sistema argentino (Estado nacional/provincial/municipal / ente autárquico / empresa / particular / imputado…; más fiel, rompe comparabilidad)? Misma tensión comparable-vs-fiel que el camelCase descartado. No resolver hasta llegar a M32. **NOTA H159 (flag adyacente `parte_anonimizada`):** en casos de menores la parte va anonimizada a iniciales punteadas ("E. G. P. B.", "M. V. C.", "K. A. M."). Detectable por patrón (nombre = puras iniciales punteadas) → flag derivado barato: un anonimizado es SIEMPRE `particular` para M32 (no entidad-tipo) y NUNCA hay que intentar entity-linking entre casos. Además marca la clase familia/menores. Aditivo, capa de partes. |
| terminador over-capture (Traslados plural / línea siguiente) | `RE_MARK_REC`/`RE_MARK_TRA` no frenan ante "Traslado**s**" plural ni cierran el traslado → se comen la línea siguiente | **NUEVO H157.** `RE_MARK_REC` termina en `\bTraslado\b` (singular) → ante "Traslados contestados" (plural) no frena y over-captura la cola del traslado (`340_p1775` Milagro Sala: el rol se leyó de la cola, penal→querellante en v0.6, ninguno limpio). También `348_p1334`: `RE_MARK_TRA` se comió la línea "Recurso de queja interpuesto por el Fisco…" siguiente. Fix: terminador `\bTraslados?\b` + cierre del traslado en la línea. Toca el recurrido/over-capture, no el recurrente con nombre. Bajo volumen, pero ensucia rol cuando dispara. **→ TARGET v0.8 (H159):** terminador `\bTraslados?\b` + cierre del traslado en línea. Medido en disco (H159): de 47 over-capture en `RE_MARK_TRA` + 64 con "Traslados" en el clause de `RE_MARK_REC`, la **corrupción REAL son ~3** (`348_p1334`, `330_p298`, `345_p549`); el resto es cosmético — `parse_parte` recupera el nombre al recortar en el primer marcador de rol. Los "corruptos" restantes de `RE_MARK_REC` (~8) son **multi-recurrente** ("; y por X"), no terminador → fila de arriba (decisión pendiente). **CERRADO H161 (`derivar_partes` v0.13) — 2º defecto del terminador (colisión nombre-vs-footer):** los terminadores del lookahead (`\bTraslados?\b|\bTribunal\b|\bProfesional|\bNorma\b`) estaban SIN anclar → matcheaban dentro del clause del recurrente cuando una parte se llamaba "Norma X" (nombre de pila) o contenía "Tribunal"/"Profesional" ("Superior **Tribunal** de Justicia", "Consejo **Profesional** de…"), truncando a vacío/parcial. Fix: anclar a inicio de línea (`^Traslados?\b|^Tribunal(?:es)?\b|^Profesional|^Normas?\b`) — el footer editorial SIEMPRE arranca línea; bonus: `^Tribunal(?:es)?` agarra el plural "Tribunales que intervinieron". **+6 nombres recuperados** (`329_p4524`/`332_p2146`/`333_p68`/`334_p223`/`346_p193` ya rotos en baseline + `346_p811` destapado por el fallback de B) **+14 correcciones** (de-trunca / de-basura `.Tribunal` / abogado→parte: `329_p2614` Coriolano→Lourtau, `331_p2449` Gavernet→Lima/penal). Validado: diff v0.12→v0.13 = 6 GANA, **0 PIERDE**, 14 CAMBIA (todas mejoras), 0 regresión sobre los 3806. NOTA: `recurrente_ok` no sube (los Norma ya contaban como ok con captura vacía) → mejora de CALIDAD, no de conteo. |
| `RE_MARK_REC` — marcador `por:` (dos puntos) | el ancla del marcador exige `…por\s+` → el formato viejo "interpuesto **por:** X" (sin espacio antes de `:`) no matchea | **NUEVO H161 — confirmado_caso_testigo.** `337_p948` ("Fisco Nacional (AFIP-DGI)") tiene el pie recuperado por el fallback de B pero `parse_parte` cae a `sin_marcador_recurso` porque `RE_MARK_REC` pide `por\s+` y "por:" no calza. Toca la gramática compartida (`RE_MARK_REC`, los 3845). **Estado del fix:** no diseñado (candidato: `por[:\s]\s*`). Dimensionar corpus-wide antes (¿cuántos "interpuesto por:" hay?). Bump propio de `derivar_partes`. Bajo ROI individual; +1 confirmado, magnitud real sin medir. |
| M39 | eje de mérito BICAPA divergente: `is_merit` ⟺ `es_revision_fondo` — **234→219 mismatches** tras paso 1 (H172) | **NUEVO H170 (entrada madre de D1); PASO 1 EJECUTADO H172.** Desglose original: M1 15 (→B135) · M2A 98 (gate ok) · M2B 18 (MIXTO: →B139 + outcome) · M2C 13 (4 originarias + B139b) · M3 44 (gate ok) · M4 24 asides B129 + 3 (→B140 ×2 + variante) · M5 19 (→B138). ORDEN LOCKEADO: **B135 (✓ H172)** → guards del gate (B138/B139/B140) → extender B136 corpus-wide. Post-B135: divergencia 219, M1 convergió (14 salieron; el «1» residual es ruido de la regex amplia del diagnóstico sin guards, no del parser). **PASO 2 SUSTANCIALMENTE EJECUTADO H175** (B138 ✓ v1.12 · B140b ✓ v1.13 · B140a documentado-sin-guard): divergencia 219→208→**216** (los 9 de B140b EXPUESTOS = residuo lado parser, se absorben en paso 3). Próximo: B139 (re-estratificar post-B141), luego paso 3. **H176: B139 re-estratificado/adjudicado/diferido + v1.14 (impugnación): is_merit 3010 · gate=si 2950 · divergencia 216 sin cambio (flip bicapa simétrico). ~7 aciertos-del-gate nuevos adjudicados = insumo directo del paso 3. **H178: PASO 3 EJECUTADO Y CERRADO — is_merit derivado del gate (parser v24.0, fuente única); divergencia 0 POR CONSTRUCCIÓN; D1 RETIRADO (límite: coincide-en-error → B142/M43). M39 CERRADA**|
| M40 | backlog auditoría REE H170: D2 (INOFICIOSO divergido) · D3 (_FONDO 4 copias, 1 divergente) · D4 (280/ac4 duplicada, dedup antes de post-B010) · D5 (normalización asimétrica — RE-JERARQUIZADO: condición previa de M39 paso 1) · D6 (doble gramática pie sin test de contrato) · R2 (=audit B137) · R3 (writers upstream sin lineterminator → CRLF) · R4 (columnas sin REQUIRED en derivar_recursos) · R5 (merge sin assert) · E1 (changelogs inline ~9k) · E2 (fuente CRLF) | **NUEVO H170** — confirmado_caso_testigo (líneas citadas en BITACORA H170). Triage por ROI pendiente; D5 sube por M39/B135(b) |
| M66 | sjconsulta como segundo codificador externo (votos, secretaría, sentido, citas posteriores) | **NUEVO H221** — votos 2006-2026: 10171/10281 posiciones (98,9%), κ 0,960 [0,950; 0,969] reproducible (`kappa_sjconsulta.py`); 2016-2026 censo (cobertura completa salvo 05/2023), 2006-2015 codificación parcial de SJ; secretaría solo desde ~2015 |
| M67 | `mayoria` = voto que encabeza aunque tenga una sola firma: derivar el tamaño del bloque encabezante | **NUEVO H221** — medido: 295/5732 fallos con voto de cabeza sin mayoría absoluta (H230, v45.0; H221 daba 298/5703); entre los no unánimes, 303/2194 = 13,8% sin mayoría absoluta; sensible al tamaño del tribunal |

**Integración de materia capa 1 (pendiente):**

| Ítem | Qué | Estado |
|------|-----|--------|
| CODEBOOK | documentar `materia` / `materia_capa` / `materia_fuente` (tributario = capa 2) | pendiente |


**Cola larga sin triar:** las secciones `Deuda ACTIVA — Parser/Auditor` (B014–B099, M0x, VIS, A0x) tienen entradas viejas SIN marcador de estado — dormidas/superadas en su mayoría. Requieren un pase de triage de LECTURA para confirmar estado; NO están en este tablero hasta triarlas (escalón 2 del reordenamiento de DEUDA).



## Deuda CERRADA

Bugs resueltos en commit con validación. Quedan documentados acá para
trazabilidad histórica; el diagnóstico técnico vive en PIPELINE.md.

## Deuda EN VALIDACIÓN

---

## Deuda ACTIVA — Catálogo (Etapa 2)

---

## Deuda ACTIVA — Cruzador (Etapa 3)

---

## Deuda ACTIVA — Parser (Etapa 4)

---

## Deuda ACTIVA — Auditor (`auditar_fallo.py`)

Bugs de la herramienta de diagnóstico. No afectan el corpus producido,
pero afectan la calidad de las auditorías que se usan para diagnosticar
bugs del pipeline.

---

## Deuda METODOLÓGICA

Pendientes que no son bugs concretos sino mejoras de proceso o
arquitectura. No usan ID `B0NN`.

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


---

