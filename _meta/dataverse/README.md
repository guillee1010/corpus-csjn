# corpus-csjn: A Structured Dataset of Argentine Supreme Court Rulings, Volumes 329–349 (2006–2026)

**Version 6.0** · parser v47.0 · December 2026
**Author:** Guillermo Rubinetti
**DOI:** [10.7910/DVN/TJTVKW](https://doi.org/10.7910/DVN/TJTVKW) · **License:** data CC-BY 4.0, code MIT
**Source code and history:** <https://github.com/guillee1010/corpus-csjn>

A structured dataset of the rulings of the Argentine Supreme Court (*Corte Suprema de Justicia de la Nación*, CSJN) published in the official *Colección de Fallos*, volumes 329 to 349 (February 2006 to March 2026, excluding volumes 335–336). It is modelled on the U.S. Supreme Court Database (SCDB) and built for quantitative research on admissibility, outcomes and voting in the Court. It was produced as part of a Master's thesis in Legal Argumentation (Universidad de Buenos Aires), *Diseño institucional y coordinación judicial. Un análisis comparado de los mecanismos de formación de mayorías en la Corte Suprema argentina frente al modelo estadounidense*.

The full variable dictionary, coded values, validation and known limitations are in **`dataverse/CODEBOOK.md`**. Start there.

## Contents

| Folder | Files | What it is |
|---|---|---|
| `dataverse/` | 4 | This README, the CODEBOOK, `MAPA.md` (pipeline dependency graph and run order) and `requirements.txt` (Python dependencies). |
| `output/parser/` | 15 | **The dataset.** Fourteen CSV files and `_manifest.json`, which seals each file's SHA-256, row count and generator version. |
| `output/externos/` | 7 | What the Court's Secretaría de Jurisprudencia codes (sjconsulta), outside the seal: for each ruling of the corpus, its table of rulings from 2006 on and from 1863 to 2005, and every ruling of each agreement date from 2015 on (CODEBOOK §9.2 to §9.4). |
| `output/validacion/` | 12 | Reliability results cited in CODEBOOK §9 and §11 (κ tables, confusion matrices, read adjudications of disagreements). |
| `corpus/` | 46 | Source text of the volumes (OCR-digitized markdown), needed to reproduce the pipeline. |
| `output/mapa/`, `output/catalogo/`, `output/localizacion/` | 4 | Pipeline inputs built from the volumes (page map, case catalog, localization table). |
| `_meta/` | 14 | Reference tables used by the pipeline (justices and their periods in office, rulings left out of `is_full_bench`, catalog errata, readings on unconstitutionality, subject-matter vocabularies). |
| `scripts/pipeline/` | 20 | The pipeline code. |

### The fourteen CSV files

| File | Rows | Unit |
|---|---|---|
| `csjn_casos.csv` | 5,894 | Case: caption, date, panel, voting pattern, positions, full bench and absent titular justices, merit, *queja*. |
| `csjn_casos_recursos.csv` | 5,894 | Case: disposition, merit review, admissibility and its cause, appeal type, party winning, remand. **Use this layer for outcomes.** |
| `csjn_casos_dictamen.csv` | 5,894 | Case: how the ruling uses the opinion of the Procuración (*dictamen*). |
| `csjn_casos_inconstitucionalidad.csv` | 157 | Ruling: only those in which the Court declares a norm unconstitutional or affirms the declaration. Where the ruling says so, whose norm it is, what kind of norm it is and the sentence. |
| `csjn_casos_arbitrariedad.csv` | 5,894 | Case: whether the Court sets the decision aside as arbitrary (*doctrina de la arbitrariedad*), where the ruling says so and the sentence. |
| `csjn_casos_votos.csv` | 28,169 | Justice × case: position and separate-opinion text. A vote signed by several justices repeats its text in each signer's row; `voto_firmantes` identifies the vote. |
| `csjn_casos_voces.csv` | 12,293 | Heading (*voz*) of each editorial summary printed before the ruling. |
| `csjn_casos_materia.csv` | 5,894 | Case: inferred subject matter (under development). |
| `csjn_casos_partes.csv` | 5,894 | Case: appellant and respondent with procedural role. |
| `csjn_casos_normas.csv` | 15,187 | Case × statute × scope: statutes cited ("ley N"). |
| `csjn_casos_textos.csv` | 5,894 | Case: full text of the reasoning, operative clause, signature block and the Procuración's opinion. |
| `csjn_casos_zonas.csv` | 138,546 | Text zone × case, with line ranges. |
| `csjn_casos_epilogo.csv` | 5,737 | Ruling: editorial epilogue text. |
| `csjn_casos_editorial.csv` | 152 | Editorial section of each volume (indexes, *acordadas*). |

All files are UTF-8, comma-separated, keyed on `caso_id_canonico` (`{volume}_p{first page}`, e.g. `344_p174`). Of the 5,894 entries, 5,737 are full rulings and 157 are editorial summaries; filter on `tipo_entrada = 'fallo'` for ruling-level analysis.

## Validation

The main validation is a census against the Court's own summaries database (sjconsulta, kept by its Secretaría de Jurisprudencia), an external coder independent of the pipeline, over every ruling that could be matched and that SJ coded. Cohen's κ with 95% bootstrap intervals:

| Variable | N | Agreement | κ |
|---|---|---|---|
| Position of each justice | 10,359 positions in 2,492 rulings | 99.7% | **0.987** |
| Position of each justice, strict | 10,367 positions | 99.6% | **0.985** |
| Merit review (yes / no) | 2,999 | 97.7% | **0.947** |
| Disposition | 3,140 | 95.3% | **0.936** |
| *Queja* (yes / no) | 4,914 | 94.6% | **0.891** |
| Appeal type | 3,836 | 96.5% | **0.933** |
| Original jurisdiction | 5,086 | 99.4% | **0.971** |
| Norm declared unconstitutional | 5,244 | 99.4% | **0.898** |
| Decision set aside as arbitrary | 5,075 | 92.4% | **0.792** |

The first position row compares the justices present in both sources, and the strict row counts a justice found in only one of them as a disagreement. The panel (the set of justices) is the same in 2,484 rulings and differs in 8. Coverage depends on the period, because before 2015 SJ coded the votes of few rulings. From 2006 to 2014, 234 of 3,123 rulings are compared (7.5%); from 2015 to 2021, 1,534 of 1,791 (85.7%); from 2022 to 2026, 722 of 806 (89.6%). Left out are 59 rulings with *conjueces* and 15 rulings whose page SJ shares with another ruling (CODEBOOK §9.1). Figures computed at parser v57.0 (those of merit review and disposition, recomputed in H312) from `csjn_sjconsulta_fallos.csv`, one of the companion files below, so anyone can repeat them (CODEBOOK §9.1). The lower value for appeal type comes from rulings where the pipeline finds no appeal type and SJ records one, not from confusion between types. Party winning and remand have no SJ counterpart; for them, the earlier hand-coded sample of 300 entries applies, counted over its 298 rulings (κ 0.804 and 0.778, the latter not reportable). Details in CODEBOOK §9.

### What SJ codes, as companion files

`output/externos/` has seven files built from sjconsulta, the database the Court's Secretaría de Jurisprudencia (SJ) keeps. They are external sources: no value of the dataset is taken from them and they are not sealed by `_manifest.json`. `csjn_casos_sjconsulta.csv` gives five fields for each ruling of the corpus (CODEBOOK §9.2). `csjn_sjconsulta_fallos.csv` has one row for each ruling SJ loaded with a date from 2006 on, in the corpus or not, with what SJ codes about it: *secretaría*, direction of the decision, type of appeal, subject matter, norms, marks and the votes of each justice. `csjn_sjconsulta_cobertura.csv` counts, year by year, the rows that carry each column (CODEBOOK §9.3). `csjn_sjconsulta_fallos_historico.csv` and `csjn_sjconsulta_cobertura_historico.csv` do the same for 1863 to 2005, where most rows are summaries without SJ's analysis. The data of the staff who load the database and SJ's internal captions are removed, and a field-by-field comparison with the original records shows that nothing else changes. `csjn_sjconsulta_acuerdos_fallos.csv` has one row for each ruling signed on each date of SJ's calendar of agreements from February 2015 to December 2026, published in the *Colección de Fallos* or not, with the *secretaría*, SJ's label for the kind of decision (inadmissible, reference to a precedent), volume and page when it has one, and whether it is in the corpus; `csjn_sjconsulta_acuerdos_fechas.csv` has one row for each of those dates (CODEBOOK §9.4). The caption of the case file is not published.

## Quick start

```python
import pandas as pd
casos = pd.read_csv("output/parser/csjn_casos.csv")
recursos = pd.read_csv("output/parser/csjn_casos_recursos.csv")
votos = pd.read_csv("output/parser/csjn_casos_votos.csv")

fallos = casos[casos.tipo_entrada == "fallo"].merge(recursos, on="caso_id_canonico")
merito = fallos[fallos.es_revision_fondo == "si"]
```

## Reproducing the dataset

These steps rebuild the fourteen CSV files of `output/parser/` from the `corpus/*.md` files and check that they come out byte-for-byte identical to the published ones. They were tested on Linux with Python 3.13.18 and pandas 3.1.2, on the package exactly as published. The whole chain takes about two minutes.

Download the whole dataset keeping its folder structure, with the CSV files in **original format** (Harvard Dataverse converts CSV files to its tabular format on upload). Run every command from the root folder of the dataset, which is the folder that contains `corpus/`, `scripts/`, `output/` and `dataverse/`. Run them in the order given. Each command is a single line. If your interpreter is called `python3`, use that name instead of `python`.

**Step 1. Dependencies.** The chain uses the Python standard library and pandas.

```
pip install -r dataverse/requirements.txt
```

**Step 2. Catalog.** Reads the volume indexes and lists the expected rulings.

```
python scripts/pipeline/construir_catalogo.py --input-dir corpus --output-catalogo output/catalogo/catalogo.csv --output-secciones output/catalogo/secciones_indices.csv --suplemento _meta/catalogo_suplemento_editorial.csv
```

**Step 3. Page map.** It needs the catalog from step 2. Without the catalog it exits with an error and writes nothing.

```
python scripts/pipeline/detectar_paginas.py corpus output/mapa/mapa_paginas.csv output/catalogo/catalogo.csv
```

**Step 4. Localization.** Locates each catalog entry in the page map.

```
python scripts/pipeline/cruzar_catalogo_y_mapa.py output/catalogo/catalogo.csv output/mapa/mapa_paginas.csv corpus output/localizacion/fallos_localizados.csv output/catalogo/secciones_indices.csv
```

**Step 5. Parser.** The longest step, about one minute. It writes `csjn_casos.csv`, `csjn_casos_textos.csv`, `csjn_casos_votos.csv`, `csjn_casos_zonas.csv` and `csjn_casos_editorial.csv`.

```
python scripts/pipeline/parser.py --localizados output/localizacion/fallos_localizados.csv --mapa output/mapa/mapa_paginas.csv --corpus corpus --output output/parser/csjn_casos.csv
```

**Step 6. Epilogues.**

```
python scripts/pipeline/extraer_epilogos.py --zonas output/parser/csjn_casos_zonas.csv --casos output/parser/csjn_casos.csv --corpus-dir corpus --output output/parser/csjn_casos_epilogo.csv
```

**Step 7. Parties.**

```
python scripts/pipeline/derivar_partes.py --casos output/parser/csjn_casos.csv --epilogo output/parser/csjn_casos_epilogo.csv --output output/parser/csjn_casos_partes.csv
```

**Step 8. Statutes and summary headings.** Two commands.

```
python scripts/pipeline/extraer_normas.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --votos output/parser/csjn_casos_votos.csv --output output/parser/csjn_casos_normas.csv
```

```
python scripts/pipeline/extraer_voces.py --casos output/parser/csjn_casos.csv --output output/parser/csjn_casos_voces.csv
```

**Step 9. Subject matter.** It uses both files from step 8.

```
python scripts/pipeline/derivar_materia.py --input output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --normas output/parser/csjn_casos_normas.csv --voces output/parser/csjn_casos_voces.csv --output output/parser/csjn_casos_materia.csv --vocab-dir _meta/vocab_materia
```

**Step 10. Recourse layer.**

```
python scripts/pipeline/derivar_recursos.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --epilogo output/parser/csjn_casos_epilogo.csv --out output/parser/csjn_casos_recursos.csv
```

**Step 11. Dictamen, unconstitutionality and arbitrariness.** They use the recourse file from step 10. The third also uses the *dictamen* file, so it goes last.

```
python scripts/pipeline/derivar_dictamen.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --output output/parser/csjn_casos_dictamen.csv
```

```
python scripts/pipeline/derivar_inconstitucionalidad.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --output output/parser/csjn_casos_inconstitucionalidad.csv
```

```
python scripts/pipeline/derivar_arbitrariedad.py --casos output/parser/csjn_casos.csv --textos output/parser/csjn_casos_textos.csv --recursos output/parser/csjn_casos_recursos.csv --dictamen output/parser/csjn_casos_dictamen.csv --voces output/parser/csjn_casos_voces.csv --output output/parser/csjn_casos_arbitrariedad.csv
```

**Step 12. Check.** Computes the SHA-256 of the fourteen rebuilt CSV files and compares it with the one recorded in the published seal (`output/parser/_manifest.json`).

```
python -c "import hashlib,json;m=json.load(open('output/parser/_manifest.json',encoding='utf-8'))['outputs'];[print('SAME     ' if hashlib.sha256(open(v['path'],'rb').read()).hexdigest()==v['sha256'] else 'DIFFERENT',k) for k,v in sorted(m.items())]"
```

It must print fourteen lines, all of them starting with `SAME`. If any line says `DIFFERENT`, the run did not reproduce the dataset.

**Step 13. Full verification.** It compares the 78 sealed files with the seal. They are the 46 `corpus/*.md` files, the eight vocabularies, the three tables in `_meta/jueces/` that the parser reads, the two tables of readings in `_meta/inconstitucionalidad/`, the catalog errata (`_meta/catalogo_suplemento_editorial.csv`), the four intermediate files of steps 2 to 4 and the fourteen CSV files.

```
python scripts/pipeline/generar_manifiesto.py --verify
```

On the package as downloaded, before rebuilding anything, it must print `[CLEAN] 76 artefactos coinciden con el manifiesto.` Each hash is the plain SHA-256 of the file and every stage writes Unix line endings on every system, so the result does not depend on the operating system. It was checked on Linux and on the Windows disk where the seal was made (H237). After rebuilding with steps 2 to 10 it reports three files, `catalogo.csv`, `secciones_indices.csv` and `fallos_localizados.csv`, for the reason given in the first point below, and the other 73 match.

Three things to keep in mind.

- Volumes 335–336 are not distributed (see Known limitations). The published `catalogo.csv` and `fallos_localizados.csv` were built with those volumes on disk and carry 255 index entries of volume 335, none of which is localized or parsed. Rebuilt from this package, both files come out without those 255 rows (and `secciones_indices.csv` without 8). The thirteen CSV files are the same either way.
- If a file ends up on your disk with Windows line endings (for instance, rewritten by another tool), `--verify` reports it as different and says that it has Windows line endings.
- The orchestrator `correr_pipeline.py` is the project's maintenance tool. It needs the regression check and the frozen golden copy, which live in the GitHub repository (`scripts/tests/`) and are not part of this package, so it does not run here. Use the commands above.

## Known limitations

The full list is in CODEBOOK §11. The main ones are:

- Volumes 335–336 are not included, and their source files are not distributed (CODEBOOK §11, item 7).
- Six printed rulings of 2022–2024 are not indexed in the volume catalog and have no row of their own (CODEBOOK §11, item 16).
- `is_full_bench` compares the signatures with the titular justices in office on the date of each ruling, and `titulares_ausentes` names those who did not sign. They are as good as the date and the signer list, and the printed volume does not tell abstention from recusal or leave. Against sjconsulta's per-justice coding, the set of absent titular justices is the same in 2,259 of 2,304 rulings, computed at parser v47.0 (CODEBOOK §3 and §11, item 17).
- A separate vote signed jointly by several justices repeats its text in each signer's row; `voto_firmantes` identifies the vote (CODEBOOK §6).
- Positions that a justice states only inside the common opinion (for example "se remite a su disidencia" in a precedent) are not coded; a lower-bound review finds 56 such positions in 38 rulings.
- `materia` is incomplete (9.7% of entries unclassified) and its taxonomy is not final.
- The appeal type is missing for part of the rulings (see Validation).
- Text comes from OCR; residual OCR errors exist.

## Source, rights and personal data

The source is the *Colección de Fallos de la Corte Suprema de Justicia de la Nación*. The rulings are official public documents. The editorial summaries (*sumarios*) printed in the volumes, which are part of `corpus/*.md`, are authored by the publisher and may be subject to separate copyright; the dataset does not claim authorship over them.

The dataset contains the names of the justices and of the parties as they appear in the published rulings. The validation uses only the votes and outcomes recorded in sjconsulta; no data about the court staff who load that database is included.

## Changes in version 6.0

Version 6.0 is produced with parser v47.0. `is_full_bench` is now 1 when every titular justice in office on the date of the ruling signed it. Until version 5.0 it was 1 when five titular justices signed, whatever the size of the Court. The periods in office come from `_meta/jueces/jueces_csjn.csv`, which now gives the first and last day of each of the 17 titular justices with its source. The new column `titulares_ausentes` in `csjn_casos.csv` names the titular justices in office who did not sign. The value changes in 2,689 rulings, and 25 rulings are left empty (CODEBOOK §3). The copy of `is_full_bench` in `csjn_casos_votos.csv` changes with it. The new table `_meta/jueces/is_full_bench_vacio.csv` lists the rulings that are left out: precedents transcribed inside another ruling and rulings whose signature read is not their own. Parser v47.0 also fixes the start of 28 entries whose first page is shared with the previous ruling (B206). Nine entries that print only the summaries and a note pointing to the Court's website were counted as rulings with the signature of the previous ruling; they are now summaries, so the dataset has 5,723 rulings instead of 5,732. Six rulings now read their own signature, and twelve no longer include the end of the previous ruling. Apart from `is_full_bench`, its copy in `csjn_casos_votos.csv` and the new column `titulares_ausentes`, only these 28 entries change.

## Earlier versions

Version 3.0 was produced with parser v18.15. Version 4.0 and version 5.0 (published on 23 November and 7 December 2026, with parsers v43.3 and v45.0) added the recourse layer (disposition, merit review, admissibility and its cause, appeal type, party winning, remand), the subject-matter, parties, statutes and epilogue files, the Procuración's opinion text, partial dissent as its own position, many corrections to signatures and positions, the source corpus and inputs for reproduction, and the census validation against sjconsulta. The file `csjn_editorial_indice_partes.csv` is no longer produced and was removed. The README published with version 4.0 and version 5.0 gave the number of the version before it (version 3.0 and version 4.0).

## Citation

> Rubinetti, Guillermo (2026). *corpus-csjn: A Structured Dataset of Argentine Supreme Court Rulings, Volumes 329–349 (2006–2026)*. Version 6.0. Harvard Dataverse. https://doi.org/10.7910/DVN/TJTVKW
