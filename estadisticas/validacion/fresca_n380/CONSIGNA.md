# Consigna de codificación ciega (igual para todos los lotes)

Leés fallos de la Corte Suprema (Fallos, tomos 329 a 349). Cada paquete es el texto crudo del tomo, con marcas de dónde empieza y termina el fallo según la localización. Codificás cada fallo leyendo el texto. No abrís ningún otro archivo del proyecto, ningún CSV del dataset ni ninguna salida del programa, aunque los encuentres. Si el paquete no alcanza (el dispositivo está cortado o es otro fallo), lo anotás y no adivinás.

Cómo leer. Buscá primero quién recurre y qué pide (carátula, primeros considerandos, "Vistos los autos") y después el dispositivo de la mayoría ("Por ello", "se resuelve", los puntos numerados finales antes de las firmas). Los votos en disidencia no cuentan para el dispositivo. Si el fallo remite al dictamen del Procurador, leé lo que el dictamen propone y lo que la Corte hace con eso.

## Columnas (una fila por fallo)
1. caso_id: el del nombre del paquete.
2. paquete_ok: si (el fallo y su dispositivo están en el paquete), no (falta o es otro texto), dudoso.
3. es_originaria: si (competencia originaria de la Corte, art. 117 CN: demanda contra una provincia, etc.), no.
4. es_revision_fondo: si o no.
   - si: la Corte decide el mérito de la sentencia recurrida (la confirma, revoca, deja sin efecto, anula o modifica). Incluye rechazar el recurso o la queja después de examinar y contestar la cuestión planteada (por ejemplo, declara admisible y confirma, o "desestima" remitiendo a un dictamen que trata el fondo y le da la razón a la sentencia). En competencia originaria, si cuando la Corte decide la demanda (hace lugar o la rechaza, total o parcialmente).
   - no: art. 280 CPCCN, inadmisible, improcedente sin examen del fondo, mal concedido, nulidad de la concesión, desierto, falta de depósito, queja desestimada sin tratar el fondo, conflictos de competencia, abstracto, desistimiento, caducidad, recusaciones, aclaratorias, reposiciones, honorarios, cautelares y demás cuestiones procesales. En originaria, todo lo que no decide la demanda.
5. disposicion: solo si es_revision_fondo = si; si no, vacío.
   - revoca: la Corte usa "revoca" (o deja sin efecto y resuelve ella misma el fondo, sin reenvío).
   - deja_sin_efecto: la Corte usa "deja sin efecto" (típico de arbitrariedad) y reenvía.
   - nulidad: declara nula la sentencia o lo actuado.
   - confirma: confirma la sentencia, o rechaza el recurso o la queja por infundados después de tratarlos.
   - modifica: modifica en parte (monto, pena, alcance) sin revocar ni confirmar en bloque.
   - no_revision_demanda: originaria en que la Corte decide la demanda.
   Seguí el verbo que usa la Corte. Solo si usa los dos o ninguno claro, decidí por el reenvío (reenvío lleva a deja_sin_efecto). Si es ilegible o falta, vacío y nota.
6. verbo_literal: el pedazo del dispositivo con el verbo, copiado tal cual, hasta 15 palabras. Vacío si es_revision_fondo = no.
7. reenvia: solo si es_revision_fondo = si. si cuando manda volver los autos para que se dicte un nuevo pronunciamiento (o para que siga el trámite tras dejar sin efecto o anular). no cuando la Corte resuelve en forma definitiva. "Devuélvase" solo, sin decir para qué, no cuenta, salvo después de dejar sin efecto o anular.
8. recurrente: quién llevó el caso a la Corte y qué pedía, en pocas palabras (por ejemplo "la demandada (ANSES), pide que se rechace el reajuste"). En la queja, quien la interpuso. En originaria, "no_aplica".
9. multi_recurso: si cuando recurren las dos partes (o más de una) con pretensiones opuestas y la Corte resuelve sobre más de un recurso; no en otro caso.
10. parte_ganadora: solo si es_revision_fondo = si; si no, vacío. Leela del resultado, no la derives del verbo. Pregunta guía: el recurrente obtuvo lo que pedía.
    - recurrente_gana / recurrente_pierde / parcial (obtuvo una parte) / reenvio_sin_resultado (vuelve abajo y el ganador de fondo todavía no está determinado) / no_aplica (originaria, multi_recurso con resultados distintos para cada recurrente, o no se puede atribuir; explicalo en notas).
11. confianza: alta, media o baja, sobre el conjunto de la fila.
12. notas: dudas, texto cortado, por qué elegiste un valor difícil. Breve.

## Formato
CSV en UTF-8 con encabezado exacto:
caso_id,paquete_ok,es_originaria,es_revision_fondo,disposicion,verbo_literal,reenvia,recurrente,multi_recurso,parte_ganadora,confianza,notas
Campos con comas o comillas entre comillas dobles. Una fila por paquete, en el orden de la lista.
