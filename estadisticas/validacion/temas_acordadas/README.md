# Cuánto acierta el tema de las acordadas (H304)

El sitio de la Corte no carga el tema de las acordadas. `tabla_temas_acordadas.py` lo pone con los patrones de `_meta/acordadas/temas.csv`, comparados con el resumen. Acá se mide cuánto coincide con una lectura.

## Muestra

- 200 de las 4.676 acordadas, al azar con la semilla 20261230. Quedaron afuera las 404 de las dos muestras con que se armaron los patrones. Al armarlos se miraron además listas de ejemplos por tema, que no se apartaron, así que alguna puede repetirse.
- `muestra.csv` trae el tema leído de cada una. **La lectura la hizo un modelo, Claude, y no una persona.** La hizo sobre el resumen, sin abrir el PDF y sin ver el tema que había puesto el programa. Es el mismo modelo que armó los patrones, así que la medida puede ser optimista.

## Resultado

- **La medida es 171 de 200 (85,5 %, intervalo del 95 % entre 80,0 y 89,7).** Se tomó antes de corregir nada.
- Después se corrigieron siete reglas que fallaban en esta muestra. Por ejemplo, “a partir del primer día hábil de mayo” iba a Feria. Con esas correcciones coinciden 180 de 200, pero ese número no mide el error, porque las reglas se corrigieron con estos mismos casos.

| Tema, antes de corregir | Leídas | Puestas por el programa | Coinciden |
|---|---|---|---|
| Personal, cargos y obra social | 50 | 53 | 44 |
| Feria y días inhábiles | 36 | 39 | 36 |
| Organización de los tribunales | 27 | 20 | 18 |
| Sueldos, presupuesto y montos | 22 | 20 | 20 |
| Conjueces y subrogancias | 18 | 17 | 17 |
| Honores y adhesiones | 16 | 16 | 16 |
| Reglamentos y trámite | 13 | 17 | 10 |
| Otros | 10 | 11 | 5 |
| Presidencia de la Corte y otros poderes | 8 | 7 | 5 |

Feria, Sueldos, Conjueces y Honores son confiables. Los desacuerdos están sobre todo entre Personal, Organización y Reglamentos, en acordadas que tratan de dos cosas a la vez, como la que suprime una secretaría y designa a su titular.

```
python scripts/analisis/tabla_temas_acordadas.py medir
```
