# Resultados de la validación ciega de M20 y M19 (muestra fresca n = 380)

Codificación ciega hecha el 27/12/2026 entre las 21:38 y las 21:42 (hora de Buenos Aires), en 10 lotes en paralelo, y congelada antes de abrir el programa (CONGELADO.txt). Comparación contra output/parser/csjn_casos_recursos.csv de main e82c821 (parser 55.1). Protocolo en PROTOCOLO.md y consigna en CONSIGNA.md.

## κ del programa contra la codificación ciega

| Variable | n | Acuerdo | κ | IC 95% | Desacuerdos |
|---|---|---|---|---|---|
| es_revision_fondo | 380 | 0,955 | 0,910 | 0,867–0,947 | 17 |
| es_revision_fondo con el criterio del gold M20 (originaria = no) | 380 | 0,958 | 0,916 | 0,873–0,953 | 16 |
| disposicion (fondo en los dos) | 193 | 0,953 | 0,932 | 0,885–0,970 | 9 |
| reenvia (fondo en los dos) | 193 | 0,959 | 0,915 | 0,853–0,968 | 8 |
| parte_ganadora binaria (fondo en los dos, sin no_aplica) | 173 | 0,994 | 0,982 | 0,938–1,000 | 1 |

Sin los 115 fallos de la muestra que aparecen en otras lecturas del repo, los valores casi no cambian (kappa_n380.csv). IC por bootstrap, 5.000 réplicas, semilla 42.

La codificación ciega dio 204 revisiones de fondo sobre 380 (53,7%), igual que el agregado del programa.

## Quién se equivoca en cada desacuerdo (adjudicacion_n380.csv)

La relectura se hizo ya viendo lo que da el programa, así que no es ciega. El código ciego no se cambió.

| Variable | Programa | Codificador | Frontera o criterio |
|---|---|---|---|
| es_revision_fondo (17) | 7 | 2 | 8 |
| disposicion (9) | 4 | 0 | 5 |
| reenvia (8) | 6 | 0 | 2 |
| parte_ganadora (1) | 1 | 0 | 0 |

Errores del programa que se repiten y que valen como deuda nueva.
- Reposiciones contra resoluciones de la propia Corte y nulidades del auto de concesión marcadas como revisión de fondo (5 fallos).
- Deja sin efecto seguido solo de "devuélvase" no se cuenta como reenvío, aunque el CODEBOOK dice que cuenta (4 fallos).
- Originarias que deciden la demanda marcadas de fondo pero con disposición no_fondo en lugar de no_revision_demanda (3 fallos).
- Un caso en que revoca y rechaza la demanda de la actora recurrente y la regla del verbo da recurrente_gana (347_p1844).

Las 8 fronteras del gate son casi todas rechazos después de examinar el agravio o por remisión a un dictamen (CODEBOOK 11.1) y nulidades procesales con reenvío. Las decide el criterio, no la lectura.

## Límites
- Los κ cuentan todas las fronteras como desacuerdo, así que son conservadores para el programa.
- El codificador es un modelo de lenguaje parecido al que ayudó a escribir el programa, y sus errores pueden coincidir. No hay lectura humana de esta muestra.
- En parte_ganadora el codificador leyó el resultado en forma independiente, pero al pasar a binario (parcial y reenvío sin resultado cuentan como gana) la variable queda muy pegada al verbo, y el κ de 0,98 mide sobre todo eso.
- nulidad (3) y modifica (2) no se pueden validar con este n.
- Antes de codificar se vieron los κ agregados de M20, ningún valor por fallo.
