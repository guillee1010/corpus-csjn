# output/parser/

Outputs canónicos del parser y de los derivers. Un CSV por dimensión del dataset;
el sello de hashes / filas / versión-de-generador de la última corrida vive en
`_manifest.json`.

| Archivo | Registros | Descripción |
|---------|-----------|-------------|
| `csjn_casos.csv` | 5.894 | Dataset a nivel caso (43 columnas): carátula (índice y cuerpo), fecha, tomo, `apertura_tipo`, `outcome` (legacy), `voting_pattern`, `is_merit_decision`, `is_originaria`, `es_queja`, `queja_resultado`, `tipo_cuestion_federal`, word counts por zona, jueces, posiciones, `tribunal_origen`, localización |
| `csjn_casos_textos.csv` | 5.894 | Blobs de texto crudos por caso (`considerando_text`, `por_ello_text`, `firma_raw`), espejo 1:1, sin truncar |
| `csjn_casos_votos.csv` | 28.169 | Dataset a nivel voto: un registro por juez por caso, con posición, `texto_voto`, `tipo_voto_sep`, `fragmenta_ratio`, `punto_divergencia` (`is_merit` denormalizado) |
| `csjn_casos_zonas.csv` | 138.120 | Zonas de texto por caso: `zona` (dictamen, considerando, dispositiva, firma, voto, etc.), `segmento`, rangos de línea, word count |
| `csjn_casos_editorial.csv` | 152 | Zonas editoriales por tomo: `subtipo`, rangos de línea y word count |
| `csjn_casos_epilogo.csv` | 5.737 | Texto crudo de la zona epílogo por fallo (deriver, M29) |
| `csjn_casos_partes.csv` | 5.894 | Recurrente / recurrido + rol (deriver, M29) |
| `csjn_casos_voces.csv` | 12.293 | Voces de los sumarios impresos en el tomo: `orden`, `voz`, `detalle` |
| `csjn_casos_materia.csv` | 5.894 | Materia inferida (deriver: capa 1 tribunal→fuero + capa 2 sobre considerando) |
| `csjn_casos_recursos.csv` | 5.894 | Ejes M26 (deriver): `disposicion`, `admisibilidad`, `causa_inadmisibilidad`, `via_recurso`, `es_revision_fondo`, `reenvia`, `parte_ganadora` |
| `csjn_casos_dictamen.csv` | 5.894 | Uso del dictamen (deriver): `dictamen_dispositivo`, `uso_dictamen`, `resultado_vs_dictamen` |
| `csjn_casos_inconstitucionalidad.csv` | 157 | Solo los fallos en que la Corte declara o confirma la inconstitucionalidad de una norma (deriver): `inconstitucionalidad`, `inconst_fuente`, `inconst_nivel`, `inconst_norma`, `inconst_frase` |
| `csjn_casos_arbitrariedad.csv` | 5.894 | Si la Corte deja sin efecto la sentencia por arbitraria (deriver): `arbitrariedad`, `arb_fuente`, `arb_senal`, `arb_frase` |
| `_manifest.json` | — | Sello de provenance: hashes, filas y versión de cada generador (77 artefactos) |

## Cómo se producen (`_manifest.json`, schema v6)

```
corpus/ (46 vols, 329–349 excl. 335–336)
  ├─ construir_catalogo    → output/catalogo/{catalogo,secciones}    ┐ intermedios
  ├─ detectar_paginas      → output/mapa/mapa_paginas.csv            │ regenerables
  └─ cruzar_catalogo_y_mapa→ output/localizacion/fallos_localizados  ┘ (gitignored)
corpus + localizacion
  └─ parser.py 55.1        → csjn_casos · _textos · _votos · _zonas · _editorial
csjn_casos (+ derivers)
  ├─ extraer_epilogos 0.5                          → csjn_casos_epilogo
  ├─ derivar_partes 0.18   (+ epilogo)             → csjn_casos_partes
  ├─ extraer_voces 1.0     (+ localizacion, corpus) → csjn_casos_voces
  ├─ derivar_materia 6.1    (+ _textos, _normas, _voces, vocab)     → csjn_casos_materia
  ├─ derivar_recursos 1.1  (+ epilogo, clasificador_*)      → csjn_casos_recursos
  ├─ derivar_dictamen 1.0  (usa recursos)          → csjn_casos_dictamen
  ├─ derivar_inconstitucionalidad 2.0  (usa recursos, localizacion, corpus) → csjn_casos_inconstitucionalidad
  └─ derivar_arbitrariedad 1.0  (usa recursos, dictamen, voces) → csjn_casos_arbitrariedad
```

`parser_editorial.py` es librería importada por `parser.py` (sin `__main__`); su CSV
histórico (`csjn_editorial_indice_partes.csv`) quedó fósil, fuera de los canónicos
(H167/M35). Ver `MAPA.md` para el DAG completo y el orden de ejecución.

## Convenciones

- **Encoding:** UTF-8.
- **Versionado:** sin sufijos de versión en los nombres — git versiona; el sello de
  hashes / filas / versión-de-generador vive en `_manifest.json`.
- **Cobertura:** volúmenes 329–349, **excluyendo 335–336** (OCR pendiente; ver CODEBOOK §11).
