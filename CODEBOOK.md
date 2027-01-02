# CODEBOOK — corpus-csjn Dataset

## 1. Dataset Overview

**corpus-csjn** is a structured dataset of rulings issued by the Argentine Supreme Court of Justice (*Corte Suprema de Justicia de la Nación*, CSJN), parsed from the official digitized compilation *Colección de Fallos de la Corte Suprema de Justicia de la Nación*.

The dataset covers volumes (tomos) 329 through 349, excluding volumes 335 and 336 (not included in this release: their vote signatures are images that OCR corrupts; see §11). This spans rulings from February 2006 through March 2026, comprising 19 annual terms of the Court, distributed across 46 source markdown files.

Each ruling is decomposed into case-level metadata, a recourse-and-disposition layer, individual judicial votes, and fine-grained textual zones, enabling quantitative analysis of admissibility decisions, dispositional outcomes, voting patterns, argumentative effort, and coalition formation within the Court.

The dataset was constructed automatically by a Python pipeline from OCR-digitized markdown source files, with iterative validation against the original volumes. Variable extraction is algorithmic. The main validation is a census against the Court's own summaries database (sjconsulta), an independent external coder, covering every matched ruling (§9.1); an earlier hand-coded sample of 300 rulings is reported in §9.

### Key Figures

| Dimension | Count |
|---|---|
| Cases (total entries) | 5,894 |
| Full rulings (*fallos*) | 5,737 |
| Editorial summaries with link (`sumario_con_link`) | 136 |
| Editorial summaries (`sumario_editorial`) | 21 |
| Individual votes | 28,169 |
| Text zones | 138,121 |
| Volumes (tomos) covered | 19 (329–334, 337–349) |
| Source files | 46 |
| Temporal span | Feb 2006 – Mar 2026 |
| Distinct judge names in `csjn_casos_votos.csv` | 100 (17 without the `(conjuez)` suffix, 83 conjueces). The 17 include the sitting justices of the period and justices of earlier benches who appear only in older rulings transcribed or published late. |

---

## 2. File Descriptions

The dataset consists of sixteen CSV files, sealed by `_manifest.json` (SHA-256, row counts and generator version of each file). All files are UTF-8 encoded with comma separators and are keyed on `caso_id_canonico` where a case-level key applies. Counts as of parser v58.0.

### Ready-to-use files

| File | Unit of observation | Rows | Columns | Description |
|---|---|---|---|---|
| `csjn_base_por_caso.csv` | Ruling | 5,737 | 75 | One row per ruling, with the columns of seven of the files below. |
| `csjn_base_por_juez.csv` | Judge × Ruling | 28,169 | 84 | One row per judge per ruling: how the judge voted, followed by every column of `csjn_base_por_caso.csv`. |

These two files hold no new variable. `construir_bases.py` builds them from the other fourteen, which remain the source, and `scripts/tests/check_bases.py` checks cell by cell that they equal them. Every column has the name, the values and the meaning that it has in its file of origin (§3, §4, §6, §7 and §8), so they are not documented again. The rule is this.

- **`csjn_base_por_caso.csv`** takes the rulings of `csjn_casos.csv` (`tipo_entrada = fallo`) and joins by `caso_id_canonico` the columns of `csjn_casos.csv`, `csjn_casos_recursos.csv`, `csjn_casos_materia.csv`, `csjn_casos_partes.csv`, `csjn_casos_dictamen.csv`, `csjn_casos_arbitrariedad.csv` and `csjn_casos_inconstitucionalidad.csv`. The entries that are not rulings are only in the files of origin.
- **`csjn_base_por_juez.csv`** has the rows of `csjn_casos_votos.csv`. After `caso_id_canonico` come the columns of that file that describe the judge (those that `csjn_casos.csv` does not have), and then the rest of the case file in the same order.
- **Left out.** `outcome`, an internal signal of the parser (§3), and `texto_voto`, the text of each separate vote, which stays in `csjn_casos_votos.csv`. The full texts, the cited statutes, the headings, the epilogue and the zones also stay in their own files.
- **Empty cells.** `csjn_casos_inconstitucionalidad.csv` has only the rulings that declare a norm unconstitutional or affirm such a declaration. In its five columns an empty cell means that the ruling is not in that file. In the other columns an empty cell means what it means in the file of origin.
- **Yes and no.** The files of origin write yes and no in three ways, and the two files keep them as they are. `1` and `0`: `es_queja`, `is_originaria`, `is_merit_decision`, `is_full_bench`, `division_por_cuestiones` and `arbitrariedad`, and in `csjn_base_por_juez.csv` also `es_conocido`, which is always `1`. `si` and `no`: `reenvia`, `multi_recurso`, `es_revision_fondo`, `acceso_mixto` and `multi_recurrente`. `True` and `False`: `dictamen_presente`, and in `csjn_base_por_juez.csv` also `fragmenta_ratio`, which has a third value, `parcial`. `is_full_bench`, `acceso_mixto`, `multi_recurrente` and `fragmenta_ratio` also have empty cells, which are not a no. `is_merit_decision` and `es_revision_fondo` carry the same information, one as `1` and `0` and the other as `si` and `no`.
- **Order of the columns.** Sixteen columns that are often needed come first, and the others follow in the order of their files. `es_queja`, which is in two files with the same values, appears once.
- **Counting.** In `csjn_base_por_juez.csv` the data of the ruling repeat in the row of each judge. To count rulings use `csjn_base_por_caso.csv`. Two pairs of names are easy to confuse: `wc_voto` counts the words of this judge's separate vote and `wc_votos` those of all the separate votes of the ruling; `posicion` is the vote of this judge and `posiciones` lists those of all of them.

### Primary files

| File | Unit of observation | Rows | Columns | Description |
|---|---|---|---|---|
| `csjn_casos.csv` | Case | 5,894 | 43 | Case-level metadata: parties, date, voting configuration, word counts, judge panel, jurisdiction, localization within source files, and the legacy `outcome` field (see §3). |
| `csjn_casos_recursos.csv` | Case (recourse layer) | 5,894 | 13 | The M26 recourse-and-disposition layer: the orthogonal admissibility / disposition / merit-review / party-winning / remand axes plus `via_recurso`, `multi_recurso`, `causa_inadmisibilidad`, `es_queja`, `acceso_mixto`, `via_fuente` and `causa_fuente`. Keyed 1:1 to `csjn_casos.csv`. This is the canonical layer for outcome analysis (see §4). |
| `csjn_casos_votos.csv` | Judge × Case | 28,169 | 20 | One row per judge per case. Records each justice's voting position and, where applicable, the text and classification of their separate opinion. Includes denormalized case-level fields for analytical convenience. |
| `csjn_casos_zonas.csv` | Text zone × Case | 138,121 | 8 | Segmentation of each ruling into structural zones (opinion body, dictamen, operative clause, signature block, separate votes, etc.) with line references and word counts. |

### Auxiliary files

| File | Unit of observation | Rows | Columns | Description |
|---|---|---|---|---|
| `csjn_casos_textos.csv` | Case | 5,894 | 5 | Full-text fields extracted per case: `considerando_text`, `por_ello_text`, `firma_raw`, `dictamen_text`. Keyed 1:1 by `caso_id_canonico`. |
| `csjn_casos_materia.csv` | Case | 5,894 | 4 | Subject-matter (*materia*) sidecar, keyed 1:1. Under active development; see §7 and §8. |
| `csjn_casos_partes.csv` | Case | 5,894 | 8 | Appellant (*recurrente*) and respondent (*recurrido*) with their procedural role, derived from the editorial epilogue and the caption. See §7. |
| `csjn_casos_normas.csv` | Case × statute × scope | 15,187 | 5 | Statutes cited ("ley N") per case and per scope (caption, *considerando*, dictamen, operative clause, separate votes), 4,187 cases with at least one. See §7. |
| `csjn_casos_voces.csv` | Case × heading | 12,293 | 4 | Headings (*voces*) of the editorial summaries printed before each ruling, as assigned by the Court's *Secretaría de Jurisprudencia*. See §7. |
| `csjn_casos_dictamen.csv` | Case | 5,894 | 4 | How the ruling uses the opinion of the Procuración General (*dictamen*): what the operative clause says, whether the Court adopts its reasons, and whether the result follows it. See §7 and §8. |
| `csjn_casos_inconstitucionalidad.csv` | Ruling | 157 | 6 | Only the rulings in which the Court declares a norm unconstitutional or affirms such a declaration; where it says so, whose norm it is, what kind of norm it is, and the sentence. See §7 and §8. |
| `csjn_casos_arbitrariedad.csv` | Case | 5,894 | 5 | Whether the Court sets the appealed decision aside as arbitrary, where the ruling says so, what signal shows it and the sentence. See §7, §8 and §9.1. |
| `csjn_casos_epilogo.csv` | Ruling | 5,737 | 7 | Raw text of the editorial epilogue after the signature (appeal and filing notes, counsel, court of origin), input of `csjn_casos_partes.csv`. See §7. |
| `csjn_casos_editorial.csv` | Editorial section | 152 | 7 | Non-judicial editorial content in the volumes: indexes (by parties, by subject, by legislation), *acordadas* (administrative resolutions), and miscellaneous texts. |

`csjn_editorial_indice_partes.csv`, published in earlier versions, is no longer produced by the pipeline and was removed (M35).

---

## 3. Variable Dictionary — `csjn_casos.csv`

43 columns. **Note:** as of the M26 refactor (parser v22.0), the full-text fields (`considerando_text`, `por_ello_text`, `firma_raw`) live in `csjn_casos_textos.csv`, and `causa_inadmisibilidad` lives in `csjn_casos_recursos.csv`. They are no longer columns of this file.

### Identification

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Unique case identifier. Format: `{tomo}_p{page}`, where `page` is the starting page in the volume (e.g., `329_p5`). |
| `tomo` | integer | Volume number in the Colección de Fallos series. Range: 329–349 (excluding 335–336). |
| `case_name_indice` | string | Case name(s) as listed in the volume's alphabetical party index. Multiple variants separated by ` \| `. May be null for entries not found in the index. |
| `case_name_cuerpo` | string | Case name extracted from the ruling's header in the body text. Typically the full procedural caption (*carátula*). |
| `case_name_cuerpo_legacy` | string | Earlier extraction of the body case name, retained for backward compatibility. |
| `case_name_cuerpo_fuente` | string | Provenance of `case_name_cuerpo` (since parser v42.0, H218): `v1` (3,849) extracted from the ruling's header; `fallback` (1,167) the header extractor did not find the caption and the old fallback, which returned the whole procedural record, was removed, so `case_name_cuerpo` is empty (the old value stays in `case_name_cuerpo_legacy`); `vacio` (878) no caption found. `case_name_indice` is never empty. |
| `source_file` | string | Source markdown file from which the case was extracted (e.g., `LibroVol329.1.md`). |
| `linea_inicio` | integer | Start line (0-indexed) within the source file. |
| `linea_fin` | integer | Projected end line within the source file. |
| `linea_fin_real` | integer | Actual end line after boundary adjustments. |

### Temporal and jurisdictional

| Variable | Type | Description |
|---|---|---|
| `date` | string | Date of the ruling in Spanish natural-language format (e.g., `7 de febrero de 2006`). Null for 160 entries (3 rulings and the 157 entries that are not rulings) where no date marker was detected. The day is kept as printed, so the first of the month reads `1º` or `1°` (e.g., `1º de julio de 2008`). |
| `date_iso` | string | The date of `date` written as `YYYY-MM-DD`. The parser converts it with the same reading of the date that `is_full_bench` uses (since parser v57.0, H270); `date` itself is not changed. Empty when `date` is empty: 3 rulings (B034) and the 157 entries that are not rulings. The year is the one printed with the ruling, not the year of the volume: 11 rulings carry another year, nine precedents transcribed inside another ruling and listed by the index as entries of their own (B186), and two rulings of 2014 and 2018 printed in volume 346 (346_p921, 346_p931). |
| `tribunal_origen` | string | Name of the lower court whose decision is being reviewed. Null for original-jurisdiction cases and entries where detection failed (157 null; 1,814 rows carry the text `SIN_TRIBUNAL_ORIGEN`). Free text; not normalized. |
| `tribunal_origen_status` | string | Detection status for the lower court. See [Coded Values](#tribunal_origen_status). |
| `is_originaria` | integer (0/1) | Whether the case falls under the Court's original jurisdiction (*competencia originaria*, Art. 117 of the Constitution). Broad criterion: it includes the rulings in which the Court declines that jurisdiction. Read from the text: the ruling says so, or the caption names a province, the federal State or the City of Buenos Aires, no appeal or lower court is mentioned and the Court decides at first hand. A ruling whose operative clause decides an appeal is never counted. 780 cases; up to parser v50.0 there were 601 (M82). |
| `es_queja` | integer (0/1) | Whether the case arises from a *recurso de queja* (complaint appeal filed after a denied extraordinary appeal). 2,351 cases. Also published, denormalized, in `csjn_casos_recursos.csv`. |
| `queja_resultado` | string | Outcome of the *queja*, where applicable. See [Coded Values](#queja_resultado). Null for non-queja cases and quejas with no recorded result. |
| `tipo_cuestion_federal` | string | Type of federal question raised in the extraordinary appeal. See [Coded Values](#tipo_cuestion_federal). Null where none was detected. |

### Outcome (legacy) and voting

| Variable | Type | Description |
|---|---|---|
| `apertura_tipo` | string | Type of ruling opening marker detected: `fallo`, `sentencia`, or null (179 null). |
| `outcome` | string | **Internal signal of the parser. Do not use it to analyze results.** Single-axis reading of the *por ello* clause. For results use the axes in `csjn_casos_recursos.csv` (§4). The classifiers read it as an input: `derivar_recursos.py` passes it to `clasificador_admision.py` and `clasificador_causa.py`, and `derivar_dictamen.py` uses it to compare the result with the *dictamen*. Since parser v58.0 it is only in this file (§6). See [Coded Values](#outcome). |
| `voting_pattern` | string | Voting configuration of the panel. See [Coded Values](#voting_pattern). |
| `n_jueces` | integer | Total number of judges who signed the ruling. |
| `n_titulares` | integer | Number of permanent (*titular*) justices among the signatories. |
| `n_votos_svoto` | integer | Number of *según su voto* (concurring with separate reasoning) votes. Counts vote headers, not judges (sum over the file: 1,311). |
| `n_disidencias` | integer | Number of dissenting votes. Counts vote headers, not judges (sum over the file: 1,591; judges in dissent: 2,345). |
| `is_full_bench` | integer (0/1) | 1 when every titular justice in office on the date of the ruling signed it. The periods come from `_meta/jueces/jueces_csjn.csv` (oath and last day in office, each with its source; M47). *Conjueces* do not count, a vacancy lowers the number required, and a new justice counts from the first *acuerdo* after the oath (an *acuerdo* is a date on which the corpus has rulings). A ruling without a date takes the composition of the dated rulings before and after it in the same volume when both agree. Empty when the composition cannot be known, when no signature was read (`n_jueces` = 0), when a titular signs outside the period in the table (a misread signer or a wrong date), or when the entry is listed in `_meta/jueces/is_full_bench_vacio.csv` (a precedent transcribed inside another ruling, B186, or a signature read from another ruling or from the operative part, B206 and B205). Since parser v46.1 (H243, decision D30); before that it was `n_titulares == 5`. Values: `1` 2,466 · `0` 3,258 · empty 13 (rulings). An absent justice is not explained: abstention, recusal and leave look the same. See `titulares_ausentes` and Known Limitations (B156). |
| `is_merit_decision` | integer (0/1) | Whether the ruling addresses the merits of the case (as opposed to procedural dismissals). 3,059 cases. |
| `dictamen_presente` | boolean | Whether the ruling includes an embedded *dictamen* from the Procurador General or Fiscal. `True` 3,574 · `False` 2,163 · `0` 157 (editorial entries). Up to parser v49.0, 94 rulings that print more than one *dictamen* read `False` and counted those words as the Court's (B217). Up to v50.0, 27 *dictámenes* that the volume prints without their heading were missing or incomplete; one still is (334_p1063). |

### Word counts

| Variable | Type | Description |
|---|---|---|
| `word_count` | integer | Word count of the ruling as written by the judges: `wc_mayoria` + `wc_votos`. Leaves out the *dictamen* and, since parser v47.15 (H246), the editorial epilogue (parties, counsel, court of origin). The signature block is counted. **Counts up to parser v49.1 also included the publisher's summaries printed before most rulings and must not be used to compare years** (B024, H250; see `wc_mayoria`). Counts up to v47.14 included the epilogue and are not comparable: 4,337 rulings changed, median 53 words. At parser v56.0 (H267, B214) another 388 rulings lost an epilogue that no known label announced (median 27 words). |
| `wc_mayoria` | integer | Word count of the text before the first separate vote, signature included; without separate votes, of the whole ruling. Leaves out the *dictamen* and, since parser v47.15, the epilogue. Since parser v49.2 (H250, B024) it also leaves out the publisher's summaries printed before the ruling, which earlier versions counted in most of the older volumes and only in part in the newer ones: 35% of the words in volume 329 and 2% in volume 338. Page headers are still counted (about 4%). |
| `wc_votos` | integer | Aggregate word count of all separate votes (*votos separados*), counted on the ruling's text from the first separate-vote header to the epilogue (to the end of the ruling up to parser v47.14); each vote is counted once regardless of how many justices sign it. `word_count` = `wc_mayoria` + `wc_votos` in every ruling. |
| `wc_considerando` | integer | Word count of the *considerando* section (legal reasoning). |
| `wc_dictamen` | integer | Word count of the *dictamen*, if present. In five rulings (329_p879, 329_p3089, 329_p4032, 332_p1963, 332_p2418) it includes the *dictamen* of another case that the volume prints as a footnote ("(*) Dicho dictamen dice así"), because the ruling refers to it. Until parser v53.0 that footnote swallowed part of the ruling: 332_p1963 (Arriola) had no text for its five separate opinions and `outcome` = `otro` (B161, H254). |

### Panel composition

| Variable | Type | Description |
|---|---|---|
| `firma_raw` | string | *(Moved.)* Raw signature-block text now lives in `csjn_casos_textos.csv`. |
| `jueces` | string | Pipe-separated (`\|`) list of judges who signed the ruling, in order of appearance. |
| `jueces_conocidos` | string | Pipe-separated list of judges matched to the canonical list of known CSJN justices and conjueces. |
| `jueces_desconocidos` | string | Names in the signature block not matched to any known justice, separated by ` | `. Null when signature detection failed entirely. Up to parser v55.1 it also listed parties and counsel from the epilogue, in 95 of the 153 rulings that had a value; since v56.0 (H267, B155) the 58 rulings with a value hold pieces of real signatures that the table of judges does not read (mostly *conjueces*). |
| `titulares_ausentes` | string | Titular justices in office on the date of the ruling who did not sign it, separated by ` | `, in the order of `_meta/jueces/jueces_csjn.csv`. Empty when none is missing (`is_full_bench` = 1) and when `is_full_bench` is empty. Same periods and rules as `is_full_bench` (since parser v46.1, H243). |
| `division_por_cuestiones` | integer (0/1) | 1 when the Court splits the decision into questions and every judge votes on each of them, including the one who lost on the previous one (e.g. 341_p1063: Maqueda is outvoted on which fee statute applies and then votes on the interest under the statute he had rejected). The parser sets it when the common opinion names every signing judge in two or more considerandos. 5 rulings: 331_p843, 341_p1063, 342_p1170, 343_p1923 and 348_p1435. It is a floor: a division carried out in separate opinions is not detected. What was decided on each question, and by whom, is in `output/validacion/division_por_cuestiones.csv`, with two related rulings that do not meet the rule (331_p2745 and 332_p1671). Null for editorial entries. New in parser v53.0 (H253, B179). |
| `posiciones` | string | JSON dictionary mapping each judge's name to their voting position (e.g., `{"Petracchi": "mayoria", "Fayt": "en disidencia", "Lorenzetti": "en disidencia parcial"}`). Vocabulary: `mayoria`, `según su voto`, `en disidencia`, `en disidencia parcial` (see `posicion`). Source: the qualifier printed after the judge's name in the signature block; since parser v43.3 (H226, B180 (b)), a judge whose signature carries no qualifier but who heads a separate vote or dissent in the ruling (header "Voto del…" / "Disidencia (parcial) del…") is published with the position the header states, under four guards (header after the dispositive clause, judge in the signature, non-empty vote text, no other signed panel between the dispositive clause and the header). 11 positions in 10 rulings moved at v43.3. |

### Pipeline metadata

| Variable | Type | Description |
|---|---|---|
| `tipo_entrada` | string | Entry type. See [Coded Values](#tipo_entrada). |
| `status_localizacion` | string | Result of the case-localization process. See [Coded Values](#status_localizacion). |
| `status_fin` | string | Method used to detect the ruling's end boundary. See [Coded Values](#status_fin). |
| `pista_fin` | string | Specific textual clue used for end detection. See [Coded Values](#pista_fin). |

---

## 4. Variable Dictionary — `csjn_casos_recursos.csv`

The **recourse-and-disposition layer** introduced in the M26 refactor (parser v22.0; deriver `derivar_recursos.py` + the M26 classifiers). It decomposes what the legacy single `outcome` field conflated into a set of **orthogonal axes**: the access decision is separated from the merit verb, the merit verb from who prevailed, and the remand decision from all of the above. Keyed 1:1 to `csjn_casos.csv` by `caso_id_canonico`. **This is the canonical layer for outcome analysis.**

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `admisibilidad` | string | The **access decision**: whether the Court admitted the recourse. See [Coded Values](#admisibilidad). Values: `admite` 3,008 · `sin_marcador` 1,280 · `inadmite` 831 · `no_aplica` 775. |
| `disposicion` | string | The **merit verb** (≈ SCDB *caseDisposition*): how the Court disposed of the case on review or, when it decides a claim itself, whether it granted or rejected the claim. See [Coded Values](#disposicion). |
| `es_revision_fondo` | string (si/no) | Whether the ruling reviews the merits (*fondo*) as opposed to deciding on procedural/access grounds only. The same information as `is_merit_decision`. An order to go ahead with the enforcement of a debt (*mandar llevar adelante la ejecución*) is not merits (D44, H312). `no` 2,835 · `si` 3,059. Gates the domain of `parte_ganadora`. |
| `parte_ganadora` | string | **Party-winning** (SCDB *partyWinning* convention): whether the *recurrente* obtained a favorable disposition or, in original-jurisdiction cases, whether the plaintiff (*actor*) won. Petitioner-centric and binary. See [Coded Values](#parte_ganadora). |
| `reenvia` | string (si/no) | Whether the Court **remands** to the lower court (*reenvía*) rather than resolving the controversy itself. `no` 4,073 · `si` 1,821. **Reliability pending (B130); κ not yet reportable** — see Reliability. |
| `via_recurso` | string | Procedural avenue of access, read in the ruling and, when it does not say it, in the editorial epilogue, the caption and `es_queja`. See [Coded Values](#via_recurso). `recurso_extraordinario` 3,680 · `recurso_ordinario` 390 · `salto_de_instancia` 11 · null 1,813. |
| `multi_recurso` | string (si/no) | Text flag that marks candidates for more than one recourse. It does not count recourses. See [Coded Values](#multi_recurso). `no` 5,528 · `si` 366. |
| `causa_inadmisibilidad` | string | Specific ground for inadmissibility. Non-null **iff** `admisibilidad = inadmite` (the invariant below). See [Coded Values](#causa_inadmisibilidad). |
| `es_queja` | integer (0/1) | Whether the case arises from a *queja* (denormalized from `csjn_casos.csv`). |
| `acceso_mixto` | string (si/no) | For a *queja*: whether the ruling also resolves an extraordinary appeal granted by the lower court. Null if not a *queja*. See [Coded Values](#acceso_mixto). |
| `via_fuente` | string | Where `via_recurso` comes from. See [Coded Values](#via_fuente). Null when there is no avenue. |
| `causa_fuente` | string | Whether `causa_inadmisibilidad` was read in the ruling or in the *dictamen* it refers to. See [Coded Values](#causa_fuente). Null when there is no ground. |

> **Invariant (verified on disk).** `causa_inadmisibilidad ≠ "" ⟺ admisibilidad = "inadmite"`. Exactly **831 = 831**: every inadmissibility decision carries a ground, and no admitted case does. `causa_inadmisibilidad` is the **reason** for declining access; `admisibilidad` is the **access decision**; `disposicion` is the **merit verb**. Analyses of inadmissibility grounds should use `causa_inadmisibilidad`; analyses of the access decision should use `admisibilidad`.

---

## 5. Variable Dictionary — `csjn_casos_textos.csv`

Full-text fields, one row per case, keyed 1:1 by `caso_id_canonico`.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `considerando_text` | string | Full text of the *considerando* section (legal reasoning of the majority). |
| `por_ello_text` | string | Full text of the *por ello* clause (the dispositional section where the Court states its operative decision), up to the signature. Since parser v50.0 (H250, B218) this also holds when the clause is not numbered; earlier versions stopped at the first period or after six lines, so 2,247 rulings had only the beginning and whatever the Court decided afterwards was missing. In a few volumes a footnote that transcribes a *dictamen* sits in the middle of the clause; those rulings keep the short text. Since parser v49.0 (H248, B215) a numbered clause is published with all its points, up to the signature; earlier versions stopped at the end of the first sentence, so 308 rulings had only the beginning. Until parser v57.4 (H313, B105), when the clause was so long that the signature was more than 40 lines away, the field could start in the *considerandos*; five rulings were corrected (329_p4789, 331_p1622, 338_p1216, 343_p1457, 344_p3636). The ones that remain are in §11, limitation 24. When point I decides the case, `outcome` and `disposicion` describe that point; when it is only a preliminary step (admitting the appeal, declaring one claim moot), they describe the rest. |
| `firma_raw` | string | Raw text of the signature block as extracted from the source. Since parser v56.0 (H267, B155) it ends where the editorial epilogue begins; in 100 rulings earlier versions carried the first lines of the epilogue (parties and counsel) after the names of the judges. |
| `dictamen_text` | string | Full text of the opinion of the Procuración General (*dictamen*) embedded in the ruling, empty if none. |

---

## 6. Variable Dictionary — `csjn_casos_votos.csv`

One row per judge per case. Includes denormalized case-level fields for direct analytical use without joins.

### Judge-level fields

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `tomo` | integer | Volume number (denormalized). |
| `date` | string | Ruling date (denormalized). |
| `juez` | string | Judge name. Conjueces are suffixed with `(conjuez)`. 100 unique values (17 without suffix, 83 conjueces). |
| `posicion` | string | Voting position. See [Coded Values](#posicion). |
| `es_conocido` | integer (0/1) | Whether the judge is in the canonical list of known CSJN justices. All published rows = 1. |

### Separate vote analysis

| Variable | Type | Description |
|---|---|---|
| `texto_voto` | string | Text of the judge's separate vote (header included), in full since parser v47.15 (H246); earlier versions kept only the beginning of each vote and carried the editorial epilogue at the end of the last vote of the ruling. From v47.15 to v55.1 the last vote still carried the epilogue when no known label announced it; since parser v56.0 (H267, B214) it ends at the last signature, and 129 rows in 86 rulings lost that text (see `zona`). Spreadsheet programs cut long cells: 99 of 3,866 rows exceed the 32,767 characters that Excel accepts, so read this file with R, Python or similar. Null for judges voting with the majority without a separate opinion. **Since parser v45.0 (H229, B193) a separate vote signed jointly by several judges (header "Voto de los señores ministros X e Y") carries the same text in the row of each signer**; up to v44.1 it was attached to one of them only and the co-signers had empty `texto_voto` and `wc_voto` 0 (950 judge rows in 761 rulings gained their text at v45.0). Use `voto_firmantes` to count each vote once. |
| `wc_voto` | integer | Word count of the judge's separate vote. 0 for majority-only votes. Every signer of a joint vote carries the full count of that vote: summing `wc_voto` over all rows of a ruling counts a joint vote once per signer. Summed over distinct votes (one row per `caso_id_canonico` × `voto_firmantes`) it equals `wc_votos` in 2,194 of the 2,201 rulings with separate votes; in the other 7 a vote is attributed to no row and the sum is lower, never higher. |
| `tipo_voto_sep` | string | Classification of the separate vote. Coded A–E or `indeterminado`; null for judges without a separate vote (24,303 null). Co-signers of a joint vote share its classification. See [Coded Values](#tipo_voto_sep). |
| `fragmenta_ratio` | string | Category of the separate vote text: `False` (2,931), `True` (731), `parcial` (204). Empty for majority-only votes. |
| `punto_divergencia` | string | Where the separate vote diverges from the majority: `dispositivo` (813), `considerando N` (118), or empty for majority-only votes and rows without data. |
| `voto_firmantes` | string | Justices who sign this row's separate vote, as named in the vote header, in printed order, joined by ` | ` (e.g. `Lorenzetti | Highton de Nolasco | Argibay`). Identical in the row of every signer; a single-signer vote lists that judge alone. Empty when the row has no `texto_voto`. **A vote is a distinct value of `voto_firmantes` within a ruling**: 3,866 rows with text are 2,896 distinct votes (2,072 signed by one justice, 628 by two, 156 by three, 4 by four). Names come from the header and follow the judge table; a co-signer the table does not read in the header is missing from the list (9 joint headers, B188), and in one ruling (329_p4804) the list names a justice with no row in the published panel. New in parser v45.0 (H229, B193). |
| `remision_en_texto` | string | The sentence of the common opinion in which this judge refers to a vote, a dissent or an opinion given elsewhere (e.g. "La jueza Argibay se remite a su disidencia de Fallos: 328:3340"), copied by the parser with line breaks and page headers removed. Filled in 67 rows; empty means none was found. It says what the ruling says. A reference to a dissent also sets `posicion` (since parser v55.0, see [`posicion`](#posicion)); a reference to a concurring vote or an opinion does not. New in parser v48.0 (H247, B179). |

### Denormalized case-level fields

`voting_pattern`, `is_originaria`, `is_full_bench`, `is_merit_decision`, `wc_mayoria`, `wc_votos`, `dictamen_presente` — all carried over from `csjn_casos.csv` for convenience.

**Removed.** Since parser v58.0 (H318) this file no longer has `outcome`, which was a copy of the column of `csjn_casos.csv` in every row. The other 20 columns keep their names, order and values. Version 6.0 of the dataset on Dataverse (parser v47.0) still has it. To study results by judge use `csjn_base_por_juez.csv`, which has the axes of §4 in the row of each judge. Code that needs `outcome` can join `csjn_casos.csv` by `caso_id_canonico`.

---

## 7. Variable Dictionary — auxiliary files

### `csjn_casos_zonas.csv`

One row per contiguous text zone per case. A single ruling may have dozens of zone rows, since zones are segmented at page boundaries.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `tomo` | integer | Volume number. |
| `zona` | string | Zone type. See [Coded Values](#zona). |
| `segmento` | integer | Segment number within the case for this zone type (1-indexed). |
| `linea_ini` | integer | Start line (0-indexed) within the ruling's line range. |
| `linea_fin` | integer | End line within the ruling's line range. |
| `n_lineas` | integer | Number of lines in this segment. |
| `wc` | integer | Word count of this segment. |

### `csjn_casos_materia.csv`

Subject-matter sidecar. Keyed 1:1 by `caso_id_canonico`. See [Coded Values](#materia). **Under active development.**

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `materia` | string | Derived subject matter. Null for unclassified cases (570). |
| `materia_capa` | string | Classification tier (how the case was classified). See [Coded Values](#materia). |
| `materia_fuente` | string | The specific signal(s) that fired (e.g. `regla` for capa1; `objeto`, `norma`, `parte`, `kw`, `coocur:{rule}` for capa2; `sin_ancla` / `conflicto_capa2:{m1}/{m2}` for the residual). |

### `csjn_casos_editorial.csv`

| Variable | Type | Description |
|---|---|---|
| `tomo` | integer | Volume number. |
| `source_file` | string | Source markdown file. |
| `subtipo` | string | Type of editorial section: `indice_partes` (46), `indice_general` (46), `indice_legislacion` (20), `acordadas` (20), `indice_materias` (19), `discurso` (1). |
| `linea_ini` | integer | Start line in source file. |
| `linea_fin` | integer | End line in source file. |
| `n_lineas` | integer | Number of lines. |
| `wc` | integer | Word count. |

### `csjn_casos_partes.csv`

Appellant and respondent, keyed 1:1 by `caso_id_canonico`. The appellant comes only from the appeal marker of the editorial epilogue ("Recurso … interpuesto por X"), which ties who appealed to their procedural role; the caption is used as a fallback for the name, never to decide who appealed.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `recurrente` | string | Appellant (the party, not counsel). Empty when no appeal marker was found. |
| `recurrente_rol` | string | Procedural role of the appellant: `actora`, `demandada`, `codemandada`, `coactora`, `penal`, `querellante`, `mp_fiscal`, `mp_defensa`, `por_derecho_propio`, `solo_letrado`; empty if unknown. In multi-appellant rulings, the role of the first appellant. |
| `recurrido` | string | Respondent, from the reply-to-appeal marker (*traslado contestado por*). Often empty. |
| `recurrido_rol` | string | Procedural role of the respondent (same values). |
| `multi_recurrente` | string | `si` / `no` (more than one appellant); empty when no appellant was identified. |
| `partes_capa` | string | Layer that produced the row: `epilogo`, `caratula`, `sin_epilogo`, `no_aplica` (editorial entries). |
| `partes_fuente` | string | Specific source within the layer (e.g. `epilogo:recurso`, `epilogo:recurso+traslado`, `caratula:recurso`, `sin_zona`, `sin_marcador_recurso`). |

### `csjn_casos_normas.csv`

Statutes cited, one row per case × statute × scope. Only "ley N" citations are extracted (`tipo = ley`); decrees, resolutions and *acordadas* are not yet covered, and citations without a number (codes, constitutional articles) are out of scope.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `tipo` | string | Type of norm. Currently always `ley`. |
| `norma` | string | Statute number as cited (e.g. `24557`, `1285`). |
| `ambito` | string | Where it is cited: `caratula`, `considerando`, `dictamen`, `dispositivo` (*por ello*), `voto` (separate votes, aggregated per case; a vote signed by several justices is counted once, by `voto_firmantes`, since extraer_normas v1.2). The `voto` scope reads `texto_voto`, complete since parser v47.15; up to v47.14 laws cited late in a long vote were missed (B210). `materia` does not use this scope. |
| `n_menciones` | integer | Number of mentions in that scope. |

### `csjn_casos_voces.csv`

Headings (*voces*) of the editorial summaries that each volume prints before the ruling, one row per distinct heading of each ruling. The headings are assigned by the Court's *Secretaría de Jurisprudencia*. 5,375 rulings have at least one, and there are 1,204 distinct headings. **Only the headings are published, not the text of the summaries.** Produced by `extraer_voces.py`, which reads the volume between the caption and the start of the opinion or decision. A few rows may be the name of a party printed in capitals.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `orden` | integer | Position of the heading among those of the ruling, as printed (1-indexed). |
| `voz` | string | Heading, in capitals and without accents (e.g. `EXTRADICION`, `IMPUESTO DE SELLOS`). |
| `detalle` | string | Subheading printed after the colon (e.g. `Competencia ordinaria. Por la materia. Cuestiones penales.`). Volumes 329–334 only, in practice; empty in the newer ones. |

### `csjn_casos_dictamen.csv`

How the ruling uses the opinion of the Procuración General (*dictamen*), one row per entry (M81, since H250). It reads the majority's text only: a dissent that adopts the opinion does not count.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `dictamen_dispositivo` | string | What the operative clause says about it. See [Coded Values](#dictamen_dispositivo). |
| `uso_dictamen` | string | How the majority uses it. See [Coded Values](#uso_dictamen). |
| `resultado_vs_dictamen` | string | Whether the result goes in the direction the opinion asked for. It compares results, not reasons. See [Coded Values](#resultado_vs_dictamen). |

### `csjn_casos_inconstitucionalidad.csv`

The rulings in which the Court holds a norm unconstitutional, one row per ruling (M87, since H258). Since H260 the file has only those rulings. For a 0/1 variable, a ruling in the file is 1 and any other ruling is 0. The derivation reads the operative clause, then the *considerandos* and the summaries printed in the volume, always for the majority only: what a party, the lower court or a dissent says does not count. When the Court decides by referring to a precedent or to the *dictamen*, the summary is what transcribes the holding. In 329_p473 the ruling only refers to "Aquino" (Fallos: 327:3753), and its summary states that art. 39, inc. 1, of the Labor Risks Act is unconstitutional.

What counts is that the Court itself decides on the constitutionality. A ruling that rejects the appeal as inadmissible or insufficiently argued is not in the file, even if the declaration made by the lower court becomes final. Rulings that set aside such a declaration or reject the challenge are not in the file either.

A regulatory omission declared unconstitutional counts as a norm. Tax claims held "improper", the nullity of an individual act and a norm set aside without calling it unconstitutional do not count. The number of the statute or decree is not a separate column; it is in `inconst_frase`.

The rule alone is not enough. The rulings it marked were read, together with other candidates found through the summaries and through the mark in sjconsulta, and the ones it gets wrong are fixed by a table (`_meta/inconstitucionalidad/lecturas_inconstitucionalidad.csv`), which keeps what the rule gave. See §9.1 for how much each part contributes.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `inconstitucionalidad` | string | What the Court does. See [Coded Values](#inconstitucionalidad). |
| `inconst_fuente` | string | Where the ruling says so. See [Coded Values](#inconst_fuente). |
| `inconst_nivel` | string | Whose norm it is: national, provincial or municipal. See [Coded Values](#inconst_nivel). |
| `inconst_norma` | string | What kind of norm it is (since H259). Several kinds are separated by `\|`. See [Coded Values](#inconst_norma). |
| `inconst_frase` | string | The sentence the value comes from, for checking. |

### `csjn_casos_arbitrariedad.csv`

Whether the Court applies the doctrine of arbitrary decisions (*doctrina de la arbitrariedad*), a judge-made ground that opens the extraordinary appeal when the decision below is not a reasoned application of the law to the facts (M90, since H308). It is not the same as `tipo_cuestion_federal`, which says that arbitrariness is mentioned, also when only a party alleges it and the Court rejects it.

The rule has three steps. The case comes by extraordinary appeal, granted or by *queja* (`via_recurso`). The operative clause sets the decision aside or reverses it (`disposicion` is `deja_sin_efecto`, `revoca` or `grant_remand_implicito`). And one of five formulas appears in the *considerandos*, or in the *dictamen* when the Court refers to it (`uso_dictamen` starts with `remite`), or the summary printed in the volume carries the heading of arbitrary decision. Sentences of the *considerandos* that mention arbitrariness because a party alleges it, because the appeal was denied on that ground or because it is examined together with the federal question do not count. If the only relevant heading is a federal question, the value is 0.

The formulas were found by comparing the rulings that SJ marks as arbitrary in sjconsulta with the ones it does not. No SJ mark enters the file. The rule makes mistakes (§9.1): use it to compare years or subject matters, not to state that a given ruling is about arbitrariness without reading it.

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `arbitrariedad` | integer (0/1) | 1 when the Court sets the decision aside as arbitrary. Null for the entries that are not rulings. |
| `arb_fuente` | string | Where it is said. See [Coded Values](#arb_fuente). |
| `arb_senal` | string | The signals found, separated by `\|`: `descalifica` ("descalificar el fallo", "acto jurisdiccional válido"), `doctrina` ("doctrina de la arbitrariedad", "sentencia arbitraria"), `derivacion` ("derivación razonada del derecho vigente"), `garantias` ("garantías constitucionales que se invocan como vulneradas"), `excepcion` ("aunque remite a cuestiones de hecho o de derecho común, ello no es óbice cuando…") and `voz` (the heading of the summary). |
| `arb_frase` | string | The sentence of the first signal, for checking. Null when the only signal is `voz`. |

### `csjn_casos_epilogo.csv`

One row per ruling (`tipo_entrada = fallo`).

| Variable | Type | Description |
|---|---|---|
| `caso_id_canonico` | string | Foreign key to `csjn_casos.csv`. |
| `tomo` | integer | Volume number. |
| `source_file` | string | Source markdown file. |
| `epilogo_status` | string | `ok` (4,736) or `sin_zona` (1,001, no epilogue zone found). |
| `n_seg` | integer | Number of epilogue segments joined. |
| `wc` | integer | Word count. |
| `epilogo_text` | string | Raw epilogue text (soft hyphens removed). In 18 rulings the zone holds text that is not an epilogue (see Known Limitations). |

---

## 8. Coded Values

### `admisibilidad` {#admisibilidad}

The access decision in the recourse layer. **This axis is a synthesis** of the disposition and access signals, not an independent detector; it has no standalone κ (see Reliability).

| Value | N | Description |
|---|---|---|
| `admite` | 3,008 | The Court admitted the recourse (access granted; merits or competence reached). |
| `sin_marcador` | 1,280 | No decision on access to an appeal: conflicts of jurisdiction, interlocutory matters (reconsideration, exemption from the deposit, recusal, nullity, fees), suspension of the proceedings, complaints for delay, or no marker in the text. |
| `inadmite` | 831 | The Court declined to admit the recourse. The object of the rejection must be an appeal or a *queja*. Carries a `causa_inadmisibilidad` (the invariant). |
| `no_aplica` | 775 | Access axis does not apply (e.g. original jurisdiction, editorial entries). |

### `disposicion` {#disposicion}

The merit verb (≈ SCDB *caseDisposition*). Distribution across 5,894 cases:

| Value | N | Description |
|---|---|---|
| `no_fondo` | 1,699 | No merit disposition (resolved on access/procedural grounds). |
| `deja_sin_efecto` | 1,390 | Prior decision set aside (*deja sin efecto*). |
| `revoca` | 944 | Lower court decision reversed (*revoca*). |
| `no_revision_competencia` | 612 | No merit review; jurisdictional-competence resolution. |
| `confirma` | 554 | Lower court decision affirmed. |
| `no_revision_procesal` | 393 | No merit review; procedural resolution. |
| `hace_lugar_demanda` | 116 | The Court itself decides the claim and grants it, in whole or in part, or against some of the defendants. |
| `rechaza_demanda` | 80 | The Court itself decides the claim and rejects it. |
| `nulidad` | 49 | Lower court decision annulled. |
| `nulidad_concesion` | 43 | Annulment of the grant of the appeal (*nulidad de la concesión*). |
| `grant_remand_implicito` | 10 | Implicit grant-and-remand disposition. |
| `modifica` | 4 | Decision modified. |

> **Claims decided by the Court (25.0).** `hace_lugar_demanda` and `rechaza_demanda` replace `no_revision_demanda`, whose name and description suggested that the Court had not reached the merits, when it had in most of those rulings. The new names are those the *Secretaría de Jurisprudencia* uses ("HACE LUGAR A LA DEMANDA", "RECHAZA LA DEMANDA"). `es_revision_fondo` says whether the merits were decided: a claim rejected *in limine* is `rechaza_demanda` with `es_revision_fondo = no`. Every original-jurisdiction ruling that decides the merits (169) has one of the two values, even if it also annuls an act. Twelve rulings with these values are not original jurisdiction, and six of them have an error in this or another field (B230). The change is not only of names: 28 original-jurisdiction rulings had `es_revision_fondo = si` with `no_fondo` or `no_revision_procesal`. Seven of them decide the claim and now say so. The other 21 are enforcement proceedings and no longer count as merits.

### `es_revision_fondo` {#es_revision_fondo}

| Value | N | Description |
|---|---|---|
| `no` | 2,835 | The ruling does not review the merits. |
| `si` | 3,059 | The ruling reviews the merits. |

> **Enforcement proceedings (25.0, D44).** In 21 original-jurisdiction rulings the Court rejects the defendant's objections and orders the enforcement to go ahead. Up to CODEBOOK 24.2 they counted as merits. Three of them enforce fees or a judgment already decided (329_p2312, 329_p2726, 329_p5352). The others are summary collection proceedings, in which the Court says that it cannot review how the debt came about (329_p2757, 329_p4383, 339_p452, 342_p860). The cost of a single criterion is that in two of them the Court does discuss whether the debt exists (339_p267, 340_p76).

### `parte_ganadora` {#parte_ganadora}

Party-winning under the SCDB *partyWinning* convention: **binary and petitioner-centric** — the *recurrente* either obtains a favorable disposition (`recurrente_gana`) or does not (`recurrente_pierde`). In original-jurisdiction cases nobody appeals, so the party that asks is the plaintiff (`actor_gana`, `actor_pierde`). Defined only on merit-review cases (`es_revision_fondo = "si"`).

| Value | N | Description |
|---|---|---|
| `no_aplica` | 2,778 | Axis undefined (no merit review, or no identifiable petitioner outcome). |
| `recurrente_gana` | 2,393 | The *recurrente* obtained a favorable disposition. Following SCDB, partial victories (`disposicion = modifica`) and reversal-and-remand are coded as wins: any favorable element to the *recurrente* is a win. |
| `recurrente_pierde` | 554 | The *recurrente* did not prevail. |
| `actor_gana` | 114 | Original jurisdiction: the claim is granted, in whole or in part (`hace_lugar_demanda`). |
| `actor_pierde` | 55 | Original jurisdiction: the claim is rejected (`rechaza_demanda`). |

> **Derivation and limitation.** `parte_ganadora` is derived from `disposicion` by a fixed rule (revoca / deja_sin_efecto / nulidad / modifica / grant_remand → `recurrente_gana`; confirma → `recurrente_pierde`; in original jurisdiction, hace_lugar_demanda → `actor_gana` and rechaza_demanda → `actor_pierde`). In an appeal the rejection of the claim does not say who won, because the appellant may be the defendant (337_p1174), so the six such rulings that decide the merits keep `no_aplica` (B230). For `modifica`, the win coding is guaranteed by the prohibition of *reformatio in pejus* — a petitioner cannot be left worse off by its own appeal — so a modification it obtained is favorable or neutral, never adverse. The rule assigns relative to a single *recurrente* of reference; in the rare case of genuinely reciprocal appeals (both parties appeal: `multi_recurso = si`) this reference may not match the party an analyst would pick. This imprecision is transversal to all disposition verbs, not specific to `modifica`. The granularity of *who* wins among identified parties (petitioner vs. respondent) is out of scope here and belongs to the prospective party-typing layer (§10).

### `reenvia` {#reenvia}

| Value | N | Description |
|---|---|---|
| `no` | 4,073 | The Court resolves the controversy itself (no remand). |
| `si` | 1,821 | The Court remands to the lower court (*reenvía*). |

> Reliability is **not yet reportable** for this axis (κ = 0.778 on a provisional gold, which has only 6 negatives; B130 pending manual recoding). Before CODEBOOK 12.0 the axis missed 427 remands, because the order that sends the case back was cut off (B218). Sending the file back without saying what for does not count as a remand, except after setting aside or annulling. Use with caution.

### `via_recurso` {#via_recurso}

| Value | N | Description |
|---|---|---|
| `recurso_extraordinario` | 3,680 | Access via the federal extraordinary appeal (REX, Art. 14 Law 48). Includes the *queja* with no other indication. |
| `recurso_ordinario` | 390 | Access via the ordinary appeal to the Court. Includes extradition (Art. 33 Law 24,767). |
| `salto_de_instancia` | 11 | Extraordinary appeal *per saltum* (Art. 257 bis CPCCN). Only when the operative clause or the editorial epilogue names it; mentions in the body are not used, because the 12 found there refer to another case or stage. |
| *(null)* | 1,813 | Avenue not detected / not applicable. |

### `via_fuente` {#via_fuente}

| Value | N | Description |
|---|---|---|
| `fallo` | 3,729 | Read in the ruling (operative clause or, failing that, *considerandos*). |
| `queja` | 254 | **Assumed, not read.** The ruling is a *queja* and does not say of which appeal; it is taken as a denied extraordinary appeal. SJ agrees in 218 of the 220 it codes. |
| `epilogo` | 85 | Read in the editorial epilogue ("Recurso ordinario interpuesto por …"). |
| `extradicion` | 13 | By law: extradition reaches the Court by ordinary appeal (Art. 33 Law 24,767). |
| *(null)* | 1,813 | No avenue. |

To use only what was read, keep `fallo` and `epilogo`.

### `acceso_mixto` {#acceso_mixto}

| Value | N | Description |
|---|---|---|
| `si` | 119 | The ruling resolves a *queja* and also an extraordinary appeal that the lower court had granted (in part, or to another party). |
| `no` | 2,232 | *Queja* only. |
| *(null)* | 3,543 | Not a *queja*. |

SJ codes these rulings as a granted extraordinary appeal in 88 of the 99 for which it records a type.

### `multi_recurso` {#multi_recurso}

| Value | N | Description |
|---|---|---|
| `si` | 366 | The *por ello* or the considerando has a plural of *recursos extraordinarios* or *ordinarios*, or names both types. |
| `no` | 5,528 | Neither mark is present. |

The flag is not a count of recourses and does not say whether results differ. In 174 of the 366 flagged rulings the mark only appears once the considerando is read. A ruling marked `si` may decide a single recourse (333_p1885, where the plural comes from a citation of case law). A ruling marked `no` may decide several with different results (342_p609).

### `causa_inadmisibilidad` {#causa_inadmisibilidad}

Specific ground for inadmissibility. Derived in the recourse layer (`clasificador_causa.py`, single source) and published in `csjn_casos_recursos.csv`. Computed **only when `admisibilidad == "inadmite"`** (the invariant). Grounds are detected from the *por ello* and considerando text and, when the Court refers to the *dictamen*, from the *dictamen* (see `causa_fuente`), with the controlled vocabulary grounded in the Secretaría de Jurisprudencia's *Recurso Extraordinario* treatise.

| Value | N | Description |
|---|---|---|
| `ART_280` | 220 | Rejected under Art. 280 CPCCN (discretionary certiorari). |
| `SIN_CUESTION_FEDERAL` | 119 | No sufficient federal question: matters of fact, procedure, ordinary or local law, no direct relation to the federal provisions invoked, arbitrariness not shown, or, in the impeachment of judges, no violation of due process shown. |
| `CUESTION_ABSTRACTA` | 89 | Rejected because the question became moot. Restricted to genuine mootness: cases that also decide the merits are recorded as `admite`. |
| `FALTA_SENTENCIA_DEFINITIVA` | 86 | Rejected for absence of a final judgment (a prerequisite for the REX), including incomplete judgments. |
| `FALTA_FUNDAMENTACION_AUTONOMA` | 60 | The appeal lacks the required autonomous grounds or does not rebut those of the judgment (Art. 15, Law 48). |
| `ACORDADA_4_2007` | 25 | Rejected for non-compliance with the formal requirements of *Acordada* 4/2007. |
| `QUEJA_IMPROCEDENTE` | 26 | The *queja* is not the proper avenue: no extraordinary appeal was filed and denied, or it challenges some other decision. |
| `FUERA_DE_TERMINO` | 26 | Appeal filed out of time. |
| `RECURSO_ORDINARIO_SIN_REQUISITOS` | 22 | Ordinary appeal (Art. 24.6, Decree-Law 1285/58) without its requirements: minimum amount, interest of the Nation, or a final judgment under its stricter standard. |
| `RECURSO_ORDINARIO_DESIERTO` | 16 | Ordinary appeal declared abandoned because the brief contains no concrete criticism of the judgment (Art. 280, second paragraph, CPCCN, unrelated to certiorari). |
| `CADUCIDAD_INSTANCIA` | 15 | Dismissed for lapse of instance (treatise §2.6). |
| `DEPOSITO_PREVIO` | 14 | Rejected in connection with the prior-deposit requirement (Art. 286 CPCCN), including late deposits and lapsed deferrals. |
| `DESISTIMIENTO` | 12 | Withdrawal — predominantly default on the deposit requirement (art. 286 CPCCN), not voluntary termination (treatise §2.1.11). |
| `CUESTION_FEDERAL_NO_INTRODUCIDA` | 13 | The federal question was not raised in time or was not maintained. |
| `FALTA_FIRMA_O_PERSONERIA` | 11 | The filing is not signed by the party, or whoever signs it does not prove representation in time. |
| `INTERPOSICION_INCORRECTA` | 12 | Filed before the wrong court: a REX not filed before the court that issued the judgment (treatise §1.2.2), or a *queja* not filed directly before the Supreme Court. |
| `PAGO_SIN_RESERVA` | 11 | Tacit waiver: the appellant paid or complied without reservation. |
| `INADMISIBLE_SIN_CAUSAL_EXPLICITA` | 9 | Residual. The ruling does state a reason, but the detectors do not recognize it. It must not be read as a rejection without reasons. |
| `SUPERIOR_TRIBUNAL_DE_LA_CAUSA` | 9 | The judgment does not come from the highest court of the case. |
| `FALTA_GRAVAMEN` | 7 | The grievance is not the appellant's own, does not exist or is conjectural. |
| `SALTO_DE_INSTANCIA_SIN_REQUISITOS` | 6 | *Per saltum* appeal without its requirements (Art. 257 bis CPCCN). |
| `RECURRENTE_PROFUGO` | 5 | The appellant is a fugitive. |
| `RECURSO_CONDICIONADO` | 4 | Filed conditionally, subsidiarily to another appeal, or by adhesion to another party's. |
| `CASO_NO_JUSTICIABLE` | 5 | No case or controversy, or a non-justiciable question. |
| `INADMISIBLE_REMITE_DICTAMEN` | 2 | The Court refers to the Procurador General's *dictamen* and no ground for rejection was read there. |
| `REMITE_PRECEDENTE` | 3 | Resolved by reference to a precedent. |
| `LAUDO_IRRECURRIBLE` | 2 | Arbitral award whose review the parties had waived. |
| `SUPERINTENDENCIA` | 2 | Administrative (*superintendencia*) decision, not a case under Art. 14, Law 48. |
| *(null)* | 5,063 | `admisibilidad ≠ inadmite` (not applicable). |

> **Change in CODEBOOK 10.0.** Until 9.1 the residual `INADMISIBLE_SIN_CAUSAL_EXPLICITA` had 484 cases and was described as "discretionary/silent". All 484 were read (operative part of every one, closing reasoning of those that reject an appeal, and in full the 27 doubtful ones). Only 245 reject an appeal, and all 245 state a reason or refer to a *dictamen* or precedent that does. The other 239 were interlocutory matters, merits decisions or original-jurisdiction rulings wrongly counted as `inadmite`. The reading is in `scripts/validacion/lectura_rechazos_484.csv` and `acuerdo_rechazos.py` compares it with the published values. `RESOLUCION_NO_RECURRIBLE` no longer has cases: they were motions for reconsideration of the Court's own rulings, not appeals.

### `causa_fuente` {#causa_fuente}

| Value | N | Description |
|---|---|---|
| `fallo` | 701 | The Court states the ground itself. |
| `dictamen` | 130 | The Court refers to the *dictamen* and the ground was read there. |
| *(null)* | 5,063 | No ground (`admisibilidad ≠ inadmite`). |

Referring to the *dictamen* is a way of grounding the rejection, not a ground. Until 10.0 these rulings were all coded `INADMISIBLE_REMITE_DICTAMEN` (152). The ground read in the *dictamen* is less certain than the one the Court states, because a *dictamen* often adds up several. The 152 were read: the published value is the main ground in 140 and one of those the *dictamen* gives in 144. On 86 other *dictámenes*, read before seeing the output of the program, it gave the main ground in 56 and one of the grounds in 70, so future volumes will need checking. `SIN_CUESTION_FEDERAL` and `FALTA_FUNDAMENTACION_AUTONOMA` are the pair most often confused. To use only what the Court states, keep `causa_fuente = fallo`.

> **Two uses of "se desestima" (11.1).** The Court uses the same verb to reject an appeal that does not meet its requirements and to turn down an appellant who is wrong on the question raised, which leaves the judgment appealed from standing. The verb does not tell them apart: of the 152 rejections that refer to a *dictamen*, "mal concedido" and "inadmisible" always mean the former, but "desestima" and "rechaza" are used for both. The reasons do. Eleven rulings answer the question, seven of them by reference to a *dictamen* and one (337_p637) by reference to precedents. They are coded `admite`: nine as `disposicion = confirma`, with `es_revision_fondo = si` and `recurrente_pierde`, and two as `no_revision_competencia`. In those nine, "confirma" is the effect and not the word of the Court; `outcome` keeps the literal reading (`desestima`, `rechaza`, `improcedente`). When the Court itself writes that the appeal is inadmissible, its word is kept (331_p2545).

> **How much of this was read (12.0).** Every `inadmite` that existed before 12.0 has now been read. Of the 457 that had not been, 429 were right, 7 were not inadmissibilities and 21 had the wrong ground. The rules now give the reading in 456; the other one (338_p706) remains wrong. The formulaic ones were read whole, the long ones at the beginning, the end and the operative clause, and further when in doubt. Two of the 181 dismissals coded `sin_marcador` were wrong and are corrected. The reading was done by Claude and is in `scripts/validacion/lectura_rechazos_resto.csv`.

### `outcome` (internal signal of the parser) {#outcome}

> **Internal signal of the parser.** Do not use it to analyze results; use the axes of §4. Since parser v58.0 it is only in `csjn_casos.csv` (§6). The classifiers read it. In 1,858 of the 5,737 rulings it holds a value that enters the admissibility rule (772 `procedente`, 967 a rejection value, 119 `abstracto`). Distribution across 5,894 cases:

| Value | N |
|---|---|
| `hace_lugar` | 1,420 |
| `competencia` | 958 |
| `desestima` | 822 |
| `procedente` | 772 |
| `revoca` | 371 |
| `confirma` | 359 |
| `otro` | 303 |
| `rechaza` | 286 |
| *(null)* | 157 |
| `abstracto` | 119 |
| `deja_sin_efecto` | 91 |
| `nulidad` | 44 |
| `mal_concedido` | 42 |
| `nulidad_concesion` | 31 |
| `inadmisible_280` | 24 |
| `inadmisible` | 23 |
| `improcedente` | 23 |
| `caducidad` | 17 |
| `desierto` | 12 |
| `desistimiento` | 10 |
| `cautelar` | 6 |
| `inadmisible_acordada_4` | 4 |
| `sin_dispositivo` | 0 |

### `tipo_cuestion_federal` {#tipo_cuestion_federal}

| Value | N | Description |
|---|---|---|
| `cuestion_federal` | 1,309 | Ordinary federal question (*cuestión federal* in the strict sense). |
| `arbitrariedad` | 889 | Arbitrariness doctrine invoked (*arbitrariedad de sentencia*), by the Court or by a party. For the rulings in which the Court applies it, use `arbitrariedad` in `csjn_casos_arbitrariedad.csv`. |
| `mixto` | 677 | Both an ordinary federal question and arbitrariness. |
| *(null)* | 3,019 | No federal-question type detected. |

### `queja_resultado` {#queja_resultado}

Outcome of the *recurso de queja*, where `es_queja = 1`.

| Value | N |
|---|---|
| *(null)* | 3,706 |
| `hace_lugar` | 1,237 |
| `desestima` | 510 |
| `procedente` | 206 |
| `admisible` | 103 |
| `agreguese` | 70 |
| `suspendida` | 18 |
| `abstracta` | 17 |
| `rechaza` | 15 |
| `desistida` | 10 |
| `inadmisible` | 1 |
| `nula` | 1 |

### `voting_pattern` {#voting_pattern}

| Value | N | Description |
|---|---|---|
| `unanime` | 3,508 | All judges joined a single opinion. |
| `disidencia` | 1,151 | At least one judge dissented from the majority disposition. |
| `segun_su_voto` | 766 | All judges agreed on the disposition but at least one filed separate concurring reasoning. |
| `mixed` | 312 | Combination of dissents and concurrences. |
| *(null)* | 157 | Not available (editorial entries). |
| `sin_firma` | 0 | No judicial signatures could be extracted. |

Counts as of parser v58.0. The pattern is derived from the signature block (and, since v43.3, from vote headers; see `posicion`). Positions a judge states only inside the common opinion (e.g., "la jueza X se remite a su disidencia en…") change the pattern when they refer to a dissent (since v55.0, see `posicion`) or when the position was read in the volume and is in `_meta/jueces/correcciones_posiciones.csv`; references to a concurring vote do not, see `remision_en_texto` and Known Limitations.

### `tipo_entrada` {#tipo_entrada}

| Value | N | Description |
|---|---|---|
| `fallo` | 5,737 | Full ruling with complete text. |
| `sumario_con_link` | 136 | Summary entry with a cross-reference to another volume. |
| `sumario_editorial` | 21 | Editorial summary without full ruling text. |

### `posicion` (in `csjn_casos_votos.csv`) {#posicion}

| Value | N | Description |
|---|---|---|
| `mayoria` | 24,224 | Judge voted with the majority. |
| `según su voto` | 1,600 | Judge concurred in the result but filed separate reasoning. Since parser v43.1 (H225, B178) this also covers the signature variant "(por su voto)" (8 positions). |
| `en disidencia` | 2,055 | Judge dissented from the majority disposition. |
| `en disidencia parcial` | 290 | Judge dissented in part, as marked in the signature block "(en disidencia parcial)". A vote header "Disidencia parcial" does not override a printed "(en disidencia)" by rule; where the two disagree, each position was read in the volume (B198, H244). Since parser v47.3 the 14 positions where header and signature disagree and the volume corrects the signature (13 between full and partial dissent, 1 printed "según su voto" under a dissent header) are published as the volume reads them, from `_meta/jueces/correcciones_posiciones.csv`; the other 15 disagreements stay as printed, each with its reading in `output/validacion/b198_conocidas.csv`. Counts as a dissent for `voting_pattern`. Since parser v43.0 (H225, B177). |

Source of the position: the qualifier printed in the signature block. Since parser v43.3 (H226, B180 (b)), when the signature carries no qualifier for a judge who heads a separate vote or dissent in the text, the position stated by that header is published instead (never overriding a printed qualifier). Since parser v47.3 (H244-22, B198) the table `_meta/jueces/correcciones_posiciones.csv` overrides the position in 60 cases read in the volume (14 of B198, 9 of B025 and 37 of B179); it keeps the printed position (`posicion_firma`) beside the published one (`posicion_tomo`), so the parser's own reading can always be rebuilt, and the agreement with sjconsulta (§9.1) is computed on that reading, not on the corrected one. Since parser v55.0 (H256, B179), a judge who signs without a qualifier and "se remite" to a dissent inside the common opinion is `en disidencia`, or `en disidencia parcial` when the sentence limits the reference to one point ("con respecto al alcance de la movilidad, se remiten a sus respectivas disidencias"). From v52.0 to v54.1 this applied only when the operative part said *por mayoría* (B025). The rule sets 29 positions in 17 rulings; the table then corrects six of them, in 330_p1718 (same result as the majority), 330_p1947 and 332_p591 (partial dissents) and 332_p370 (three judges; the text does not allow telling, and they stay as signed), and adds one the rule does not see, in 332_p1082. The rule does not apply to rulings that say which judges decide each point, nor to a reference to one *considerando* of a dissent (347_p1434). Since parser v55.1 (H257) the table also covers six rulings (331_p2166, 331_p2353, 331_p2538, 333_p71, 333_p78 and 334_p210) that refer on one point, costs, to "Flagello" (Fallos: 331:1873), "votos concurrentes y disidencias", without naming anyone: the judges who dissented there and sign here are `en disidencia parcial` (15 positions). The six positions of 331_p2745, the only ruling where each judge votes in turn ("El señor Ministro doctor don Carlos S. Fayt dijo:"), also come from the table, and so do 18 positions in the six rulings where the common opinion says which judges decide each point: the five with `division_por_cuestiones` = 1 and 332_p523 (H253). These judges have no `texto_voto`, because there is no separate opinion; the sentence is in `remision_en_texto`. Counts as of parser v58.0 (28,044 rows at parser v44.0; 11 positions in 10 rulings moved from `mayoria` at v43.3; 2 more at v45.0, when co-signers of a joint vote became visible to the header rule: 330_p4399 and 344_p2441).

### `tipo_voto_sep` (in `csjn_casos_votos.csv`) {#tipo_voto_sep}

Classification of separate votes by their structural relationship to the majority. Applied to every row with a separate-vote text (3,866 judge rows, which are 2,896 distinct votes; null for the remaining 24,303 rows). Counts below are judge rows: a vote signed by three justices counts three times. Up to parser v44.1 only one signer per vote was classified (2,858 rows). **Schema A–E under development.**

| Value | N | Description |
|---|---|---|
| `indeterminado` | 1,860 | Could not be classified into a defined category. |
| `B` | 855 | The vote rejects the appeal under art. 280 of the Civil and Commercial Procedure Code (certiorari-like discretion) and decides nothing else: 300 words or fewer, a citation of art. 280, and an operative part that admits no claim. A vote that applies art. 280 to one claim and decides the others is not `B`; the 26 judge rows of up to 300 words are in `output/validacion/votos_280_un_agravio.csv` (since parser v57.3, H307, B227). |
| `D` | 731 | *To be documented.* |
| `A` | 216 | *To be documented.* |
| `C` | 122 | *To be documented.* |
| `E` | 82 | *To be documented.* |
| *(null)* | 24,303 | Rows with no separate-vote text. |

### `zona` (in `csjn_casos_zonas.csv`) {#zona}

| Value | N (segments) | Description |
|---|---|---|
| `header_pagina` | 44,816 | Page header inserted by the publisher. Not part of the ruling. |
| `cuerpo` | 25,566 | Body of the majority opinion (*considerandos* and reasoning). |
| `dictamen` | 17,824 | Opinion of the Procurador General or Fiscal, embedded before the Court's decision. |
| `dispositivo` | 11,387 | Operative section (*por ello* clause). |
| `firma` | 8,793 | Signature block listing the judges' names. Since parser v56.0 (H267) the last line of a signature split in two ("… — Ricardo Luis" / "Lorenzetti.") is `firma`; it was read as a summary header in 143 rulings. Since parser v56.1 (H275, B223) the lines of a vote title that carry only judges' names ("Disidencia de la señora" / "ministra doctora doña Carmen M. Argibay") are not `firma`: 860 titles in 736 rulings were read that way, and in 43 votes the whole text of the vote sat in this zone. In 29 rulings the zone still holds 1,142 lines that are not a signature (annexed *acordadas* and resolutions, prose read as a signature; B223, B186, B160). |
| `sumario` | 7,558 | Intended for the editorial summaries printed before the ruling. **Not reliable for that purpose** (see Known Limitations). |
| `epilogo` | 5,219 | Editorial footer printed after the last signature: who filed the appeal or the claim, counsel, court of origin. It starts at a known label ("Recurso … interpuesto por", "Tribunal de origen:", "Nombre del actor:") or, since parser v56.0 (H267, B214), at the first line after the last signature that cannot be part of a signature (it has a colon or lower-case prose), whatever its label, provided nothing of the ruling follows it (a vote header, *Considerando*, the operative clause, a date). The second condition keeps the rule silent when the last signature is not read. Up to v55.1 the footers with other labels ("Nombre de la actora:", "Actor:", "Parte ejecutante:", "Demanda interpuesta por", most of them in original-jurisdiction cases of volumes 329 and 330) stayed in `firma`. |
| `residuo_caso_anterior` | 7,594 | Residual text belonging to the preceding case on a shared page. |
| `apertura` | 5,827 | Opening section: case caption, date, initial procedural framing. |
| `voto_separado` | 3,531 | Separate opinion (concurrence or dissent) by an individual judge. |
| `intersticio` | 6 | Lines assigned to no other zone. As of parser v58.0 all the segments are one footnote in 334_p419 (pp. 421–427) that reproduces the opinion of the *Defensor Oficial*. The parser rule for such footnotes (B161, `parser.py`) tags them `dictamen` only if they carry the heading of a *dictamen* of the *Procuración* or "Suprema Corte:". This one has neither, so it is not counted as that opinion. |

Counts as of parser v58.0. `linea_ini` and `linea_fin` are offsets relative to the case block: the absolute line in the source file is `linea_inicio` + offset + 1.

### `tribunal_origen_status` {#tribunal_origen_status}

| Value | N | Description |
|---|---|---|
| `apelado_detectado` | 3,911 | Lower court identified from the *Tribunal de origen* marker. |
| `sin_marcador` | 1,046 | No marker found; populated from other heuristics or left as free text. |
| `originaria` | 780 | Original-jurisdiction case (no lower court). |
| *(null)* | 157 | Not available. |

### `status_localizacion` {#status_localizacion}

| Value | N | Description |
|---|---|---|
| `ok` | 5,650 | Standard localization via page map and opening markers. |
| `ok_sin_marcador_apertura` | 172 | Located without the standard opening marker. |
| `ok_ancla_catalogo` | 23 | Located using the volume catalog as anchor. |
| `fallo_cruza_archivos` | 27 | Ruling spans two source files. |
| `ok_cortado_en_indice` | 19 | Case spans a page boundary indicated in the index. |
| `ok_sin_marcador_apertura_ancla_catalogo` | 2 | Compound: no opening marker +  catalog anchor. |
| `ok_sin_marcador_apertura_ancla_vistos` | 0 | Compound: no opening marker + *vistos* anchor. |
| `ok_ancla_vistos` | 1 | Located using the *vistos* clause as anchor. |

### `status_fin` {#status_fin}

| Value | N | Description |
|---|---|---|
| `fin_extendido_pag_compartida` | 5,699 | End extended to accommodate a shared page with the next ruling. |
| `fin_por_firma_actual` | 114 | End determined by the ruling's own signature block. |
| `fin_por_editorial` | 46 | End determined by the start of an editorial section. |
| `fin_dentro_bloque` | 9 | End falls within the ruling's allocated block. |
| `fin_no_detectado` | 26 | End boundary could not be detected reliably. |

### `pista_fin` {#pista_fin}

| Value | N | Description |
|---|---|---|
| `caratula_siguiente` | 5,204 | Next ruling's case caption found. |
| `sumario_siguiente` | 332 | Next ruling's editorial summary found. |
| `marcador_apertura_siguiente` | 172 | Next ruling's opening marker found. |
| `firma_actual` | 114 | Current ruling's own signature block used. |
| `editorial_siguiente` | 46 | Start of editorial content found. |
| `fallback_catalogo` | 26 | Catalog-based fallback used. |

### `dictamen_dispositivo` (in `csjn_casos_dictamen.csv`) {#dictamen_dispositivo}

What the operative clause says about the opinion of the Procuración.

| Value | N | Description |
|---|---|---|
| `conformidad` | 1,919 | The Court decides in agreement with the opinion (*de conformidad con lo dictaminado* and variants). |
| `oido` | 1,152 | The clause only states that the Procuración was heard (*oído el señor Procurador*, *habiendo dictaminado*). |
| `inoficioso` | 29 | The clause states that an opinion is unnecessary. |
| *(null)* | 2,794 | The clause does not mention it, or editorial entry. |

### `uso_dictamen` (in `csjn_casos_dictamen.csv`) {#uso_dictamen}

How the majority uses the opinion.

| Value | N | Description |
|---|---|---|
| `remite` | 1,201 | Adopts the reasons of the opinion and adds little of its own (150 words or fewer). |
| `remite_parcial` | 384 | Adopts them on some point: excludes passages, names sections, or adds its own reasons. |
| `remite_dispositivo` | 509 | No reasons of its own; the operative clause decides in agreement with the opinion. |
| `conformidad` | 590 | Decides in agreement and gives its own reasons. |
| `oido` | 1,084 | Only states that the Procuración was heard. |
| `inoficioso` | 28 | States that an opinion is unnecessary. |
| `menciona` | 25 | Refers to it only for the facts, disagrees, or cites an opinion given in another case. |
| *(null)* | 2,073 | None of the above, or editorial entry. |

### `resultado_vs_dictamen` (in `csjn_casos_dictamen.csv`) {#resultado_vs_dictamen}

The result the opinion asked for (for or against the appellant), compared with the Court's.

| Value | N | Description |
|---|---|---|
| `coincide` | 1,674 | Same direction. |
| `se_aparta` | 381 | Opposite direction. |
| *(null)* | 3,839 | Not comparable: no printed opinion, a mixed request, or a decision with no direction (jurisdictional conflicts, among others). |

### `arbitrariedad` (in `csjn_casos_arbitrariedad.csv`) {#arbitrariedad}

| Value | N | Description |
|---|---|---|
| `1` | 1,302 | The Court sets the decision aside or reverses it as arbitrary. |
| `0` | 4,435 | It does not. |
| *(null)* | 157 | Entries that are not rulings. |

### `arb_fuente` (in `csjn_casos_arbitrariedad.csv`) {#arb_fuente}

| Value | N | Description |
|---|---|---|
| `considerandos` | 662 | The Court's own reasoning. |
| `dictamen` | 526 | The opinion of the Procuración, when the Court refers to it. |
| `sumario` | 114 | Only the heading of the summary printed in the volume. |
| *(null)* | 4,592 | `arbitrariedad` is 0 or null. |

### `inconstitucionalidad` (in `csjn_casos_inconstitucionalidad.csv`) {#inconstitucionalidad}

Every row is a ruling in which the Court holds a norm unconstitutional.

| Value | N | Description |
|---|---|---|
| `declara` | 116 | The Court declares a norm unconstitutional, for the case or in general. |
| `confirma` | 41 | It affirms the decision that had declared it unconstitutional. |

### `inconst_fuente` (in `csjn_casos_inconstitucionalidad.csv`) {#inconst_fuente}

| Value | N | Description |
|---|---|---|
| `dispositivo` | 71 | The operative clause. |
| `considerandos` | 49 | The *considerandos*, or the summary that restates them. |
| `precedente` | 19 | The precedent to which the Court refers. |
| `dictamen` | 18 | The opinion of the Procuración to which the Court refers. |

### `inconst_nivel` (in `csjn_casos_inconstitucionalidad.csv`) {#inconst_nivel}

| Value | N | Description |
|---|---|---|
| `nacional` | 99 | A national norm. |
| `provincial` | 52 | A norm of a province or of the City of Buenos Aires. |
| `municipal` | 6 | A municipal norm. |

### `inconst_norma` (in `csjn_casos_inconstitucionalidad.csv`) {#inconst_norma}

The kind is read in `inconst_frase`. When the sentence does not name the norm, or names only one of several, it was read in the ruling and is in `_meta/inconstitucionalidad/lecturas_tipo_de_norma.csv`. A decree of necessity and urgency is coded `decreto`, although it has the rank of a statute.

| Value | N | Description |
|---|---|---|
| `ley` | 78 | A statute, a code or a *decreto-ley*. |
| `decreto` | 27 | A decree of the executive. |
| `resolucion` | 18 | A resolution, *disposición*, *acordada* or administrative regulation. |
| `ordenanza` | 6 | A municipal ordinance or tax code. |
| `constitucion` | 2 | A provincial constitution. |
| `convenio` | 2 | A collective bargaining agreement or an agreement between the Nation and a province. |
| `omision` | 1 | The regulation the executive failed to issue. |
| `ley\|decreto` | 8 | A statute and a decree. |
| `ley\|resolucion` | 7 | A statute and a resolution. |
| `decreto\|resolucion` | 3 | A decree and a resolution. |
| `constitucion\|ley` | 1 | A provincial constitution and a statute. |
| `ley\|decreto\|resolucion` | 1 | A statute, a decree and a resolution. |
| *(null)* | 3 | The ruling does not identify the norm. |

### `materia`, `materia_capa`, `materia_fuente` (in `csjn_casos_materia.csv`) {#materia}

> **Under active development.** Subject-matter is derived from `csjn_casos` and `csjn_casos_textos` by a standalone, deterministic, layered stage (`derivar_materia.py`), re-runnable without re-parsing. Counts below are a snapshot.

> **Original jurisdiction (13.0).** Until CODEBOOK 12.0 original-jurisdiction cases had an empty `materia` and `materia_capa = originaria`. Original jurisdiction is the procedure and not the subject, so they now go through the same stages; `is_originaria` keeps the procedural fact. Three common signals say nothing in these cases (a province as a party, an action for a declaration of unconstitutionality, and collection by tax enforcement), so a vocabulary of their own reviews them (`vocab_originarias.csv`). Claims for damages are `civil_comercial`, as in the rest of the corpus; contributions owed to union health funds and to the teachers' supplementary pension fund are `previsional`. A blind reading by Claude of 70 of them, drawn at random, agreed in 67; two of the three errors were then corrected. Of the 87 that say nothing about their subject, 63 are `procedimiento` and 24 stay empty, most of them decisions on whether the Court has original jurisdiction.

> **`procedimiento` (13.0) is not a subject.** It marks rulings that do not say what the case is about because they only settle a question of the proceedings: lapse of the case, recusal, fees, clarification, evidence, assessment of the amount due. `materia_fuente` says which one: `procedimiento:caducidad` (lapse, 28 rulings), `procedimiento:revocatoria` (reconsideration, 30), `procedimiento:recusacion` and so on; `procedimiento:otro_planteo` when the ruling does not say. A claim rejected as time-barred is `procedimiento:prescripcion` when the ruling says nothing else about its subject. It is not called a mere formality, because a lapse ends the case. It is a last resort, for the whole corpus: when the subject is known, the subject is given. Leave it out of any count by subject. Rulings on the claim, the appeal or jurisdiction are never `procedimiento`.

`materia_capa` (how the case was classified; values renamed in M49, H210, from the earlier `capa1` / `capa2` / `pendiente_capa2` / `capa1_refinado`):

| Value | N | Description |
|---|---|---|
| `lectura_tribunal` | 2,213 | Derived from the specialized court of origin (`tribunal_origen` → fuero → materia). Highest precision. (Formerly `capa1`.) |
| `lectura_texto` | 2,486 | Derived from the ruling's text: cited statutes, parties, case object, keywords, co-occurrence engine and, as a last resort for `penal` and `civil_comercial`, a count of legal terms in the ruling and the *dictamen* (`vocab_terminos.csv`, `materia_fuente = terminos(n)`). Where the ruling also has a subject heading, the terms agree with it in 449 of 462 rulings. (Formerly `capa2`.) |
| `sin_clasificar` | 399 | Not classifiable with available signals (no anchor or unresolved tie). Not all of them are missing data: 291 do not reach the merits (`es_revision_fondo = no` in `csjn_casos_recursos.csv`), such as rejections under Art. 280, unpaid deposits or jurisdictional conflicts, and in them the Court says nothing about the subject. The other 108 do decide the merits and are the actual gap. (Formerly `pendiente_capa2`.) |
| `no_aplica` | 157 | Editorial-summary entries. |
| `lectura_tribunal_refinada` | 253 | A `lectura_tribunal` label overridden by an explicit signal: a tax authority as a party (→ `tributario`) or, since H250, the parties or the object stated in the caption (→ `salud`, `tributario`, `previsional`, `consumo`, `penal`). Tax and customs crimes and extradition are `penal`. (Formerly `capa1_refinado`.) |
| `lectura_voz` | 292 | Derived from the headings of the printed summaries (`csjn_casos_voces.csv` with `vocab_voces.csv`): it fills cases with no other signal and corrects four pairs in which the *secretaría* sided with the heading (H250). |
| `lectura_dictamen` | 80 | Derived from the Procuración's opinion (statutes and keywords), only for cases with no anchor in the ruling's own text. |
| `sui_generis` | 8 | Impeachment juries and judicial councils. |
| `residual` | 6 | Arbitral tribunals and OCR/anaphora artifacts. |

`materia` values (when classified): `civil_comercial` (1,179), `contencioso_administrativo` (999), `penal` (1,077), `laboral` (522), `previsional` (396), `tributario` (583), `ambiental` (142), `constitucional` (52), `electoral` (58), `consumo` (68), `salud` (105), `cambiario` (8), `lesa_humanidad` (4), `penal_tributario` (2), `penal_cambiario` (3); `procedimiento` (126; not a subject, see above); null (570).

`materia_fuente` records the specific signal that fired (e.g. `regla:…` for the court-of-origin rule, `objeto(n)`, `norma`, `provincia:…`, `dictamen:norma:N`, `sin_ancla`). Its values are implementation labels, kept for auditability.

**Check against the *secretaría* (H250).** `materia` was compared with `secretaria_sj` (§9.2), which the pipeline does not read, in the rulings of the specialized *secretarías* that have a `materia`:

| *Secretaría* | Expected `materia` | N | Agreement |
|---|---|---|---|
| Nº 3 | `penal` and its variants | 482 | 96% |
| Nº 1 | `civil_comercial` | 408 | 88% |
| Nº 2 | `previsional` | 98 | 85% |
| Nº 6 | `laboral`, `salud` | 406 | 85% |
| Nº 4 | `contencioso_administrativo` | 460 | 72% |
| Nº 7 | `tributario`, `cambiario` | 289 | 73% |
| Juicios Ambientales | `ambiental` | 55 | 58% |
| Relaciones de Consumo | `consumo` | 116 | 26% |

**These are lower bounds, not error rates.** A *secretaría* distributes work and `materia` describes the subject. Nº 6 also handles reparations under law 24.043; Nº 4, damages claims against the State, public employment and elections; Nº 7, banks, the Central Bank and insolvency claims by the tax authority. The main source of difference is that `materia` follows the court of origin first: a damages claim against the State that comes from a civil court is `civil_comercial`, although Nº 4 handles it. *Relaciones de Consumo* also handles jurisdictional conflicts on any subject (69 of its 125 rulings), and its consumer cases are identified by the consumer association named in the caption, so individual claims are under-detected (M80). The other *secretarías* have no single expected subject. The *secretaría* is recorded from late 2010 on; for 2006–2009 (2,536 rulings) the only external check of `materia` is the headings of the printed summaries. `materia` is not completed from the *secretaría*, so that both can be used and one can check the other.

---

## 9. Reliability — inter-rater Cohen's κ (recourse-layer axes)

The primary validation of the dataset is the census against the Court's summaries database (§9.1), which compares every ruling that can be matched and whose votes or outcome SJ coded. For the votes, coverage is low before 2015 (§9.1). The hand-coded κ below (a sample of 300, counted over its 298 rulings) is kept as the earlier, sample-based validation; no new hand-coded round is planned.

The M26 recourse-layer axes were validated against a hand-coded gold standard by computing Cohen's κ between the pipeline prediction and the human coding (`kappa_confiabilidad.py`; bootstrap 95% CI, B = 5,000). This measures agreement corrected for chance between parser and gold — it is **not** a double-coding (codebook-reproducibility) κ.

| Axis | N | Agreement | κ | 95% CI | Landis–Koch |
|---|---|---|---|---|---|
| `es_revision_fondo` | 298 | 0.933 | **0.866** | [0.807, 0.919] | almost perfect |
| `via_recurso` | 135 | 0.985 | **0.946** | [0.858, 1.000] | almost perfect |
| `disposicion` | 138 | 0.949 | **0.922** | [0.858, 0.976] | almost perfect |
| `parte_ganadora` | 133 | 0.940 | **0.804** | [0.654, 0.923] | almost perfect |
| `reenvia` | 74 | 0.959 | 0.778 | [0.468, 1.000] | substantial — **not reportable** |

Recomputed in H312 (parser v57.3). In H312 `es_revision_fondo` goes from 0.859 to 0.866 because of one ruling, 331_p846, an enforcement proceeding that no longer counts as merits (D44); the gold codes every original-jurisdiction ruling `no`, so this rise proves little. In H251 `es_revision_fondo` goes from 0.873 to 0.859 because two more rulings of the sample are now recognized as original jurisdiction and decide the claim (329_p1862, 331_p846); the gold codes every original-jurisdiction ruling `no`, and since H169 the corpus codes `si` the ones that decide the claim. In H250 (parser v50.0) `reenvia` rises from 0.457 to 0.778 (63 to 71 of 74): the remand order comes at the end of the operative clause, which the parser used to cut (B218). The rule was changed by reading the corpus, not the gold. Four more `es_revision_fondo` disagreements appeared since v47.0 (329_p4178, 343_p412, 343_p595, 349_p95). In the first three the coding sheet showed the wrong text, because the parser of that time cut the operative clause short or took that of a ruling transcribed inside it, and the clause now published does decide the merits. In 349_p95 the sheet showed the full clause, which declares one extradition request moot and reverses the other on the merits; it was coded "no". The gold file is not changed. Recomputed in H224 against the then current `csjn_casos_recursos.csv` (gold `golds/planilla_M20_57GOLD_parte_limpia.xlsx`; output `output/validacion/kappa_resultados_parte.csv`). The previous published values (0.940 / 0.943 / 0.912 / 0.784 / 0.408) predate the unification of the merit gate (H178). The gold was coded before the decision to count original-jurisdiction rulings decided on the merits as merit decisions, following the SCDB (B136, H169): 8 of the 15 `es_revision_fondo` disagreements counted at parser v47.0 are such rulings (`disposicion = no_revision_demanda` at the time), coded "no" in the gold and "si" by the pipeline. This is a difference of criterion, not a parser error. `parte_ganadora` and `reenvia` have no SJ counterpart, so for them this table remains the only reliability estimate. The sample was drawn among the rulings (M19: a simple random sample with a fixed seed over parser v18.15; entries that were not rulings were dropped), and `kappa_confiabilidad.py` (v0.2) applies the same rule with the current parser: it counts only gold rows that are `tipo_entrada = fallo` in `csjn_casos.csv`. Since parser v47.0 two of the 300, 345_p154 and 346_p1241, are summaries with no printed ruling (B206). Both entered the sample because earlier parser versions attached them to the end of the previous ruling, and the coding sheet showed that ruling's operative clause; the coder flagged the first one as a summary in the notes and coded both. The gold file is unchanged. Counted over all 300 with parser v47.0, the values are 0.893 / 0.943 (n = 131) / 0.902 / 0.784 / 0.432; with parser v46.1 both rows counted as agreements and the 298-row values are the same as above (H244).

> **Notes.** (a) `admisibilidad` is a synthesis of the disposition/access signals (≈99.9% relabel-consistent), not an independent detector, so it carries no standalone κ. (b) `parte_ganadora` is binary on both sides: the pipeline derives `recurrente_gana`/`recurrente_pierde` with no `parcial` value (`modifica → gana`), and the gold's original three-value coding (gana / parcial / pierde) was collapsed to the same binary scheme; the three-value gold is retained in the repository so the collapse is auditable. The κ remains capped below 1.0 by seven residual role-inversions preserved as genuine disagreements. (c) `reenvia` κ is **not reportable** although it is substantial: the reversal universe requires manual recoding (B130, in progress) before a reliable estimate over the full reversal set can be published.

### 9.1 External validation against the Court's summaries database (sjconsulta)

The Court's Secretaría de Jurisprudencia (SJ) publishes a summaries database (`sjconsulta.csjn.gov.ar`) in which its staff code, for each ruling, the votes of each justice, the outcome (`sentido`) and the type of appeal (`tipo_recurso`). SJ coding is independent of this pipeline, so it works as a large external second coder. Rulings are matched by volume and page (`caso_id_canonico`); entries with several SJ rulings on the same page and rulings with *conjueces* are excluded. Figures as of parser v57.0, except `disposicion` and `es_revision_fondo`, recomputed in H313 (H269; first computed at parser v45.0, H235), computed from the published SJ table of §9.3, so they can be repeated from a clone; bootstrap 95% CI, B = 2,000. Up to H274 they were computed from the SJ cache on the operator's disk. With the parser of each publication the published table gives the same counts and κ; the intervals change in the fourth decimal because the bootstrap draws the rulings in another order.

| Variable | SJ field | N | Agreement | κ | 95% CI |
|---|---|---|---|---|---|
| `posicion` (justice × ruling) | vote blocks | 10,359 positions in 2,492 rulings (2006–2026) | 0.997 | **0.987** | [0.982, 0.993] |
| `posicion`, strict (a justice in one source only is a disagreement) | vote blocks | 10,367 positions | 0.996 | **0.985** | [0.978, 0.990] |
| `es_queja` | `recurso_tipo_sj` = queja | 4,914 | 0.946 | **0.891** | [0.877, 0.904] |
| `disposicion` | `sentido` | 3,140 | 0.953 | **0.936** | [0.926, 0.946] |
| `es_revision_fondo` (merit / non-merit) | `sentido` | 2,999 | 0.977 | **0.947** | [0.934, 0.959] |
| `via_recurso` | `recurso_tipo_sj` | 3,836 | 0.965 | **0.933** | [0.921, 0.944] |
| `is_originaria` | `competencia_sj`, `recurso_tipo_sj` | 5,086 | 0.994 | **0.971** | [0.961, 0.981] |
| `inconstitucionalidad` (a norm ends up declared unconstitutional) | `inconstitucional` | 5,244 | 0.994 | **0.898** | [0.860, 0.933] |
| `arbitrariedad` | `sentencia_arbitraria` | 5,075 | 0.924 | **0.792** | [0.771, 0.811] |

> **Notes.** (a) `posicion`: SJ's first UNANIMIDAD / VOTO CONJUNTO block is `mayoria`, other non-dissenting blocks are `según su voto`, DISIDENCIA (PARCIAL) blocks are `en disidencia (parcial)`; the bootstrap resamples rulings, since positions within a ruling are not independent. Of the 35 remaining disagreements, 16 are SJ VOTO PROPIO vs corpus `mayoria`, the pattern of a known definitional difference (a heading opinion signed by fewer than a majority is `mayoria` in the corpus and VOTO PROPIO in SJ; not read one by one), and the 5 read in H224 were SJ errors (e.g., "(en disidencia parcial)" printed in the signature, coded as full dissent by SJ). Five more, in 330_p2414 and 331_p549, are justices who refer to their own dissent inside the common opinion: the corpus publishes them as dissenting (B179, §5) and SJ codes them with the majority. They are the reason why this κ was 0.989 before H252. The first `posicion` row compares the justices present in both sources, and the strict row counts a justice found in only one of them as a disagreement. The panel (the set of justices) is the same in 2,484 rulings and differs in 8 (M69). Coverage depends on the period, because before 2015 SJ coded the votes of few rulings. From 2006 to 2014, 234 of 3,123 rulings are compared (7.5%); from 2015 to 2021, 1,534 of 1,791 (85.7%); from 2022 to 2026, 722 of 806 (89.6%), per `output/validacion/kappa_sjconsulta_cobertura.csv`. Left out are 59 rulings with *conjueces* and 15 rulings whose page SJ shares with another ruling. Scripts: `scripts/validacion/kappa_sjconsulta.py` and `kappa_sjconsulta_posiciones.py` (same logic; it also lists the positions that changed since the first measurement, H221). Both read the published table; `kappa_sjconsulta.py --cache` still reads the SJ cache, and `comparar_fuentes_sjconsulta.py` runs every κ of this section with both sources side by side. (b) `disposicion`, `via_recurso`, `es_queja`: the mapping between SJ labels and corpus values is set at the top of `scripts/validacion/kappa_disposicion_via_sj.py` (six disposition classes; jurisdiction rulings, DECLARA (IN)COMPETENCIA, count as non-merit, the same criterion as the hand-coded gold; original-jurisdiction rulings on the claim are left out of the merit / non-merit row; 144 rulings with SJ labels outside the mapping, e.g. PROCEDIMIENTO or ADMITE, are excluded). (c) Against SJ's analysis field `tipo_recurso` (`kappa_disposicion_via_sj.py`, not in the table), `via_recurso` has κ 0.841; 21 rulings where the corpus detects no appeal type and SJ records an extraordinary (20) or ordinary (1) appeal are a recall gap, not a confusion between types. Before H250 they were 187. (d) This is agreement with an external coder over the whole overlap, not a blind κ against a hand-coded gold standard (table above). (e) The `posicion` rows measure the parser: since parser v47.3 the scripts undo the 14 corrections of `_meta/jueces/correcciones_posiciones.csv` (B198) before comparing, so these figures do not change with the table. The agreement of the corrected dataset is a separate figure, written by `kappa_sjconsulta.py --dataset` to `kappa_dataset_sjconsulta*.csv`; it is not reported here. One of the 14 corrected positions (340_p1433, Rosenkrantz) was first found as a disagreement with SJ (H221); the others came from the vote-header check (M68, B198).

**Use of the *dictamen* (H250).** `uso_dictamen` was checked against two sources the script does not read. The notes the publisher prints under the summaries say that the Court adopted the opinion in 1,971 rulings; the variable has one of the three `remite` values in 1,893 of them (96%). SJ codes a full reference in 756 rulings; the variable agrees in 723 (96%). At least one of the two confirms 1,948 of the 2,094 rulings coded `remite`. A formula of the "heard" type (`oido`) usually marks disagreement: where the direction can be compared, the result departs from the opinion in 325 of 539 rulings (60%), against 34 of 1,459 (2%) for the `remite` values and `conformidad` taken together. `resultado_vs_dictamen` was read in 28 rulings, with one error (a jurisdictional conflict).

**Original jurisdiction (H251).** Before parser v51.0 the κ was 0.810: 167 rulings that SJ records as original were not marked and 24 were marked in excess. Now 22 and 10. No SJ value enters the pipeline, but SJ was used to find the gap and to try out the rule, so this κ is not independent. The check that does not depend on SJ is the reading of the 49 new rulings that have no SJ record: all 49 are original-jurisdiction cases. Most of the 22 that remain are procedural orders (fees, court taxes, recusals) whose text does not say where the case comes from.

**Unconstitutionality (H258).** The row compares the rulings in which a norm ends up declared unconstitutional (`declara` or `confirma`) with SJ's mark. The two agree on 132 rulings; 21 are only in the corpus and 8 only in SJ, and every one of these differences was read in the volume. It was computed again in H260, after adding three rulings that SJ does not mark. This κ is not independent, because SJ's mark was also used to find rulings to read. No SJ value enters the pipeline.

The rule alone, before the table of readings, has a κ of 0.771, and that is what to expect in a volume nobody has read.

**Arbitrariness (H308).** Of the rulings the rule marks, SJ marks 81.0%; of the ones SJ marks, the rule finds 87.7%. Both mark 1,024 rulings; 241 are only in the corpus and 144 only in SJ. This κ is not independent, because SJ's mark was used to find the formulas. On the half of the rulings that was not used for that, the κ is 0.796 (N 2,543); that half was looked at more than once while the rule was adjusted, so the figure may be somewhat high. Without the signal `voz`, whose heading is written by SJ too, it is 0.754. The parser field `tipo_cuestion_federal` (`arbitrariedad` or `mixto`) has 0.580 against the same mark, because it also counts what a party alleges.

SJ's mark is not a perfect standard either. Of 14 disagreements read in which the rule says 1 and SJ says 0, the ruling supports the rule in 8, SJ in 4, and 2 are doubtful. Of 14 in the other direction, 6 are misses of the rule, 1 is an SJ error and 7 are doubtful. A language model read them, not a person. Some of the misses set the decision aside for incongruity or *res judicata* without any of the formulas; how many has not been measured.

**Avenue and *queja* (H250).** These two rows come from `kappa_via_sjconsulta.py`, which reads only published files (`csjn_casos_recursos.csv` and `recurso_tipo_sj`, §9.2). Before H250 the κ of `via_recurso` against the same field was 0.834, because of empty values and not of wrong ones. Leaving out the avenues assumed from the *queja* (`via_fuente = queja`), the κ is 0.933 (N 3,725). SJ data do not enter the pipeline, but they were looked at to choose the rules that fill the gaps, so this κ is not fully independent; the hand-coded gold, not used for that, has 4 of the filled rulings and agrees in the 4. `recurso_tipo_sj` describes the case file and the corpus describes the decision: a motion for reconsideration filed within a *queja* is a *queja* for SJ and not here, and SJ records a single avenue when a ruling resolves both a granted extraordinary appeal and a *queja* (`acceso_mixto`). The κ of `es_queja` is therefore a lower bound.

### 9.2 Companion file: what SJ codes for each ruling

`output/externos/csjn_casos_sjconsulta.csv` (5,737 rows, 6 columns, one row per ruling, key `caso_id_canonico`) carries five fields as SJ codes them in sjconsulta. It is an **external source**: it does not come from the text of the volumes, the pipeline cannot regenerate it, and it is not one of the sixteen files sealed by `_manifest.json`. No value of the dataset is taken from it.

| Variable | Rulings with a value | Description |
|---|---|---|
| `secretaria_sj` | 2,928 | *Secretaría* of the Court recorded for the ruling. Available from September–October 2010 on. |
| `competencia_sj` | 3,421 | Type of jurisdiction (original, extraordinary appeal, jurisdictional conflict, etc.). |
| `recurso_tipo_sj` | 5,074 | Type of appeal or proceeding. |
| `sentido_sj` | 3,295 | Direction of the decision. |
| `remision_sj` | 990 | Whether the ruling refers to the Procuración's *dictamen* (in full or in part) or to the Court's precedents. |

**An empty cell means that sjconsulta has no value, not that the answer is no**, and nothing is filled in by inference. Most earlier rulings were loaded in bulk in June 2012 with MIGRACION in place of the *secretaría*, and 646 rulings have no SJ record that can be matched. Five rulings that share a page with another one are left empty because the caption does not decide the match. `secretaria_sj` is a single value; a case may have passed through more than one *secretaría*. SJ knows things that the text does not say, such as the *secretaría* in charge of the case.

### 9.3 Companion files: SJ's table of rulings from 2006 on

`output/externos/csjn_sjconsulta_fallos.csv` (8,128 rows, 77 columns) has one row for each ruling that SJ loaded in sjconsulta with a date from 2006 on, whether or not the ruling is in the corpus. `output/externos/csjn_sjconsulta_cobertura.csv` (one row per year) counts, column by column, the rows that carry a value. Like §9.2, both are **external sources**: they come from SJ's records and not from the volumes, the pipeline cannot regenerate them, they are not sealed by `_manifest.json`, and no value of the dataset is taken from them. `output/externos/csjn_sjconsulta_fallos_historico.csv` (85,903 rows, same 77 columns) and `csjn_sjconsulta_cobertura_historico.csv` cover 1863 to 2005, with no year missing; 2,735 rows are rulings with SJ's analysis and 83,168 are summaries without analysis. Most of those older rows have only volume, page, date, caption and, in part of them, headings; the date is the year alone in 73,025 rows, which are practically all of them until 1986. Votes, *secretaría* and direction are almost absent there: of the 50,380 rows before 1971, 303 have vote blocks, 4 have a direction, and the 315 with a *secretaría* say MIGRACION. A summary that the site returns in more than one month is counted once.

**Votes, 1983 to 2026.** `output/externos/csjn_sjconsulta_votos.csv` (one row per ruling) says how each justice voted, as SJ records it. SJ records votes in three ways, and `fuente` says which one a row comes from: `sumario` (1990 to 2006, the lists written in each summary, which the tables above only count in `n_sumarios_con_votos`), `por_ministro` (2006 to 2011, one letter per justice in `votos_ministro_json`) and `bloques` (a few rulings every year and all of them from 2017, `votos_json`). When a ruling has more than one, the order is `sumario`, `bloques`, `por_ministro`. `mayoria_sj`, `voto_sj`, `disidencia_sj`, `disidencia_parcial_sj` and `abstencion_sj` are the names under each heading; in `sumario` rows they are the text as SJ writes it. Blocks are read with the rule of §9.1. `posiciones` gives the position of each justice as JSON, with the vocabulary of `csjn_casos.csv` plus `no firma`, and `patron` uses that of `voting_pattern`. `n_firmantes` and `n_conjueces` count those who sign. `revisar` says why a row needs a second look (a justice listed in two positions, a label inside another field, or summaries of the same ruling that disagree).

A ruling is a volume, a page and a case file; the same caption loaded with two case files on one page is one ruling. `csjn_sjconsulta_votos_anios.csv` counts, for each year, the rulings that SJ lists and those with votes. The votes cover almost every ruling from 1991 to 2011 and from 2017 on, 38 % of them in 1990, between 17 % and 37 % from 2012 to 2016, and very few before 1990. In the years with partial coverage the rulings with votes are not a random sample. Partial dissents are told apart only in `bloques`, and `bloques` does not say who did not sign. SJ calls every absence an abstention. The names are read with `_meta/jueces/jueces_sjconsulta.csv`; a name that is not there, or is outside the years given there, counts as a substitute justice. Checked against the corpus on the rulings in both sources, 5,240 rulings from 2006 on: 99.1 % of 25,923 positions agree (99.7 % in `sumario`, 98.5 % in `por_ministro` and 99.6 % in `bloques`).

**What is left out.** The local download keeps the whole record the site sends (D28). Before the table is built, `scripts/validacion/sjconsulta_sin_funcionarios.py` removes the staff who created and last modified each element (every key named `usuario…` and every object shaped like a person) and the internal captions (`caratulaLex`, `caratula` and `caratulaFallo`). The table has no text of the summaries, and the copy of the ruling in PDF that older records carry is not read. The script builds the table twice, from the original records and from the cleaned ones, and compares them field by field. The only difference is the staff codes inside the catalogue entries of `normas_json` (866 rows); the norm, its issuer and its jurisdiction are the same. The cross-match and the κ of §9.1 computed from the cleaned cache are identical to those computed from the original (run on the operator's disk on 27 December 2026, D10).

**Unit.** `tipo_registro` = `fallo` (7,504 rows) is a ruling with SJ's documentary analysis, keyed by `id_fallo_sj`. `sumarios_sin_analisis` (624 rows, 460 of them from 2006) groups the summaries that have no analysis by their own document and case file (`id_documento_sj`, `id_expediente_sj`); they have volume, page, caption and per-justice votes, but no *secretaría*, direction or subject matter. Data of the analysis repeat in every summary of a ruling and are taken from the first; counts, marks and headings are added over all its summaries.

| Columns | What they hold |
|---|---|
| `tipo_registro`, `id_fallo_sj`, `id_analisis_sj`, `id_documento_sj`, `id_expediente_sj` | Kind of row and SJ's identifiers. |
| `caso_id_canonico`, `en_corpus`, `fallos_sj_misma_pagina` | Key to the corpus (`{volume}_p{page}`, empty when SJ gives no volume and page), whether the corpus has that entry (1/0), and how many SJ rulings share the page. |
| `tomo`, `pagina`, `pagina_fallo`, `fecha`, `anio` | Where and when, as SJ records them. `anio` is the year of `fecha`. |
| `autos`, `caratula_web`, `alias` | Public captions and the popular name of the case. |
| `expediente`, `expediente_analisis`, `recurso_clave`, `expediente_fuero`, `expediente_fuero_abrev`, `objeto_juicio` | Case file. `expediente_fuero` is the prefix of the file number, not the court of origin; until 2014 it is always CSJ. |
| `n_sumarios`, `link_documento`, `fecha_entrada_sj`, `analisis_fecha_carga`, `analisis_fecha_modificacion` | Summaries of the ruling, the link to the ruling on the Court's site and loading dates. |
| `secretaria`, `secretaria_web` | *Secretaría*. `secretaria` says MIGRACION for the records loaded in bulk (2006 to 2010), and `secretaria_web` is empty there. |
| `sentido`, `tipo_recurso`, `recurso_tipo`, `competencia`, `remision`, `tipo_accion` | Direction of the decision, type of appeal (of the analysis and of the case file), jurisdiction, reference to the *dictamen* or to precedents, and type of action. |
| `materia_sj`, `materias_sj`, `materia_tema`, `cuestiones_federales`, `voces_analisis`, `voces_sumarios` | Subject matter (of the *secretaría*, from 2011; and an older thematic catalogue), federal questions and headings. Lists are joined with " \| ". |
| `n_normas`, `normas_json` | Norms cited in the analysis, as JSON. |
| `sentencia_arbitraria`, `inconstitucional`, `inconstitucional_analisis` | 1/0 marks: arbitrariness and unconstitutionality in some summary, and unconstitutionality in the analysis. |
| `destacado`, `destacado_relevancia`, `destacado_novedad`, `amicus_curiae`, `art11_acordada4`, `art16_ley48`, `audiencia_publica`, `cambia_jurisprudencia`, `cita_doctrina`, `cita_extranjera`, `sentencia_modelo`, `chequeo_voto` | SJ's marks (S/N, or 1/0 for `destacado`). |
| `votos_fuente`, `n_bloques_voto`, `votos_sj`, `votos_json` | Vote blocks of the analysis (type, justices, public type and page), complete from 2017; the field used in §9.1. |
| `n_votos_ministro`, `votos_ministro_fuente`, `votos_ministro_json` | One vote per justice (justice and type letter), 2006 to 2011. |
| `texto_mayoria`, `texto_voto`, `texto_disidencia`, `texto_disidencia_parcial`, `texto_abstencion`, `n_sumarios_con_votos` | The vote strings of the analysis, as delivered. |
| `recus_excus`, `formulas`, `n_enlaces`, `n_referencias`, `n_citas_posteriores`, `n_notas` | Recused or excused justices, standard formulas (e.g. art. 280 CPCCN), and counts of links, references, later citations and notes. |

**Cautions.** An empty cell means that sjconsulta has no value. What SJ codes varies by period: the vote blocks are complete from 2017, the per-justice votes cover 2006 to 2011, the *secretaría* and its subject matter start in 2010–2011, and the yearly coverage file says how many rows carry each column. The equivalence between the per-justice type letters and the corpus positions is not measured, and this table does not apply it. `analisis_fecha_carga` and `analisis_fecha_modificacion` are the days on which the analysis was loaded and last modified, as the site records them. Many rulings carry a date in 2012 regardless of when they were decided (3,080 rows from 2006 on and 2,286 of the historical file), so the loading date is not a proxy for the date of the analysis in those rows. Names in the table are those of the justices and of the parties, as published; there is no data about the staff who load the database.

### 9.4 Companion files: every ruling signed on each agreement date, 2015 to 2026

`output/externos/csjn_sjconsulta_acuerdos_fallos.csv` (115,290 rows, 34 columns) has one row for each ruling that sjconsulta lists under a date of its calendar of agreements (*consulta de acuerdos*), from 3 February 2015 to 22 December 2026. It is the whole output of the Court on those dates and not only what the Court chooses to print: the rulings published in the *Colección de Fallos* and the ones that are not (inadmissible appeals, rulings that refer to a precedent, jurisdictional conflicts, fees). `output/externos/csjn_sjconsulta_acuerdos_fechas.csv` (570 rows, 7 columns) has one row for each agreement, with its date and the number of rulings signed in it. Like §9.2 and §9.3, both are **external sources**: they come from SJ's records and not from the volumes, the pipeline cannot regenerate them, they are not sealed by `_manifest.json`, and no value of the dataset is taken from them.

**How they were obtained.** `scripts/validacion/descargar_acuerdos_sjconsulta.py` asks the site for the same pages its calendar shows (the list of dates and, for each date, the list of rulings) and keeps the whole record of each ruling in a local folder. `scripts/analisis/tabla_acuerdos_sjconsulta.py` turns that folder into the tables. Downloaded on 28 and 29 December 2026. The site cannot deliver one ruling of 12 July 2016 (position 34 of 171 answers with a server error), so that date has 170 rows.

**What is left out.** The list carries two captions. `caratula`, the caption of the case file as the case-management system writes it, is in every ruling and is **not published** (D35, in line with D28): of the 246 rulings that the printed volume captions with initials, about 47 carry the full name there. `caratula_fallo`, the caption used for publication, is kept: it is filled in for 4,292 rulings, equals `autos` of §9.3 in 1,511 of the 1,519 rulings that are in both tables, and carries initials wherever the volume does. Also left out are `cabecilla` (a short digest in HTML, in 2,278 rulings) and `html_relevancia` (replaced by `relevancia_asteriscos`). `titulo` is emptied in the 6 rulings where it carries a piece of a caption. No other field of the site is removed, including the ones that never vary.

| Columns | What they hold |
|---|---|
| `fecha_iso`, `anio`, `fecha` | Date of the agreement (ISO and as SJ writes it) and its year. |
| `id_analisis`, `numero_id`, `codigo` | SJ's identifiers. `id_analisis` is the same identifier as `id_analisis_sj` of §9.3: 3,749 rulings are in both tables and all of them agree on volume and page. |
| `identificador_expediente`, `anio_fallo` | Case-file number and year of the ruling. |
| `tomo_pagina`, `tomo`, `pagina`, `caso_id_canonico`, `en_corpus` | Volume and page of the *Colección de Fallos* as SJ records them ("Fallos: 338:29"), split, the key to the corpus (`{volume}_p{page}`) and whether the corpus has that entry (1/0). Empty when the ruling has no volume and page: 2,961 rulings have one (2.6%). |
| `materia_secretaria` | *Secretaría* in charge, in 15 values (Penal, Competencia, Previsional, Laboral and so on; two of them, Civil and Resolución, in 8 rulings). It is filled in for all but 32 rulings. Competencia, Honorarios and Originarios name a kind of proceeding and not a subject. |
| `inadmisible_competencia` | SJ's label for the kind of decision: `Inadmisible` (73,975), `Remisión` (15,309), a few procedural labels, or empty (23,991). |
| `caratula_fallo`, `alias`, `titulo`, `materia` | Caption used for publication, popular name of the case, title and older subject heading. Almost only in published rulings. |
| `relevancia_asteriscos` | How many filled asterisks SJ gives the ruling (1 to 3); empty in most. |
| `sentencia_arbitraria`, `inconstitucional`, `digital`, `tiene_votos`, `tiene_chequeo_voto` | 1/0 marks, as SJ records them. |
| `hijos`, `con_referidos` | Number of other case files that the same ruling decides (H309: with one per ruling added, the total comes within 1.4% of the Court's count of decided case files) and whether the ruling has referred ones (S/N). |
| `analisis_publico`, `tipo_dictamen`, `fecha_modificacion`, `novedad`, `privado`, `tiene_control`, `resumen` | Fields of the site that never vary in this download (always `S`, always 0 or always empty). Kept so that nothing is dropped unseen. |

The table of dates has `fecha_iso`, `anio`, `dia_semana`, `n_fallos`, `n_con_tomo_pagina`, `n_en_corpus` and `n_que_el_sitio_no_entrega`.

**Cautions.** An empty cell means that sjconsulta has no value. An empty `inadmisible_competencia` does not mean a decision on the merits: those rulings have not been read. `tiene_votos` is general only from 2017 on (377 rulings carry it in 2015 and 2016), and `digital` is 1 only between 2020 and 2023. Not every date of the calendar is an ordinary agreement: 59 of the 570 dates have fewer than 15 rulings, many of them a single one; 295 dates are Tuesdays and 207 are Thursdays. Volume and page are assigned after the ruling, so the latest months have fewer than they will. The key matches 2,739 of the 2,756 corpus entries of volumes 338 to 349 (99.4%). Of the 17 unmatched entries, 11 carry in SJ a date that is not in the calendar (see below), 1 is a ruling of 2014 printed in volume 346, 1 is listed without volume and page, 1 is listed on another page (342:1632 for `342_p1625`), 1 has a date of the calendar and is not listed, and 2 are editorial summaries with no SJ record. SJ also gives a page of its own to 6 rulings that the corpus holds inside the entry of another ruling (345:208, 345:214, 345:395, 346:486, 346:543 and 347:1764).

**The calendar does not hold every ruling.** Of the 3,762 rulings with SJ's analysis dated 2015 or later in §9.3, 13 are not in this table, and 12 of them were signed on a day that is not in the calendar, at most four days away from an agreement day: 343:1096 (29 September 2020), 343:1457 (3 November 2020), 344:653 and 344:660 (19 and 20 April 2021), 344:1831 (16 July 2021), 345:191 and 345:197 (18 April 2022), 345:281 (16 May 2022), a ruling of 29 March 2023 with no volume, 347:614 (6 June 2024), 347:1673 (30 October 2024) and 348:443 (4 June 2025). Their identifiers do not appear under any later date, so they were not added to a later agreement in this list. They are few (0.3%), but they include some of the most visible rulings of those years. For the rulings that are not published there is no second list to measure what is missing, but the totals can be checked against the Court's statistics.

**The totals agree with the Court's statistics (H309).** The Court's Statistics Office (*Oficina de Estadísticas*, SO) publishes yearly and half-yearly counts of decided cases. Each cell gives this table first and SO second:

| Measure | 2024 | 2025 | Jan–Jun 2025 | Jan–Jun 2026 |
|---|---|---|---|---|
| Agreement dates (`acuerdos`) | 47 / 47 | 46 / 46 | 22 / 22 | 19 / 19 |
| Rulings (`fallos`) | 12,517 / 12,521 | 15,649 / 15,652 | 5,409 / 5,409 | 6,977 / 6,978 |
| Case files decided, once per ruling (`decisiones`) | 20,177 / 20,464 | 28,849 / 28,882 | 7,732 / 7,749 | 15,832 / 15,806 |
| Case files, each once in SO (`casos`) | 20,177 / 20,237 | 28,849 / 28,471 | 7,732 / 7,698 | 15,832 / 15,619 |
| Inadmissible (`inadmisibles`) | 13,848 / 13,686 | 20,993 / 20,823 | 5,657 / 5,621 | 13,332 / 13,033 |
| Social security (`previsionales`) | 6,741 / 6,720 | 14,357 / 14,338 | 2,412 / 2,410 | 9,189 / 9,098 |
| Norm declared unconstitutional (`inconstitucionalidad`) | 68 / 68 | 24 / 24 | 20 / 20 | 24 / 24 |

Rulings differ by 4 at most, and agreement dates and declarations of unconstitutionality are the same in the four periods. A case file is one per ruling plus its `hijos`. This table does not carry the numbers of the `hijos`, so a file with two rulings in the period counts twice, as in the third row of SO. SO counts inadmissible and social security files only among the decisions that close the case, which this table does not separate, and takes social security from the files of *Secretaría Judicial* Nº 2. SO's labels suggest that both come from the same database. The match shows that the download lost no rulings. It does not show that SJ classified them well, nor that the list holds everything the Court signed. Of the rulings outside the calendar listed above, 347:614, 347:1673 and 348:443 seem to be missing from SO too, because its counts for those three weeks equal the ones of this table. SO publishes totals and not rulings, so no κ can be computed. Computed by `scripts/validacion/cruce_anuario_acuerdos.py`; results in `output/validacion/cruce_anuario_acuerdos.csv`.

---

## 10. Crosswalk to the Supreme Court Database (SCDB)

For analysts familiar with the U.S. Supreme Court Database, the recourse-layer axes map approximately as follows. The mapping is **conceptual, not identical** — the CSJN's procedural architecture differs from SCOTUS's.

| corpus-csjn (Spanish) | SCDB analogue | Notes |
|---|---|---|
| `parte_ganadora` | *partyWinning* | Same petitioner-centric binary convention, in which the party that asks is the appellant or, in original jurisdiction, the plaintiff. Partial victories coded as wins. SCDB fills it in all its original-jurisdiction cases (167 in the 2026 Release 01, case-centered by citation, terms 1946–2025); here only when the merits are decided. |
| `disposicion` | *caseDisposition* | The merit verb. Value sets differ (CSJN has *competencia*, *deja sin efecto*, etc.). In original jurisdiction SCDB leaves it empty unless a motion is granted or a petition denied (empty in 135 of the same 167 cases), because there is no lower court decision to affirm or reverse. To compare with SCDB, leave out `disposicion` in those cases and use `parte_ganadora`. |
| `is_originaria` | *jurisdiction* = 9 | Broader here: it includes the rulings in which the Court declines original jurisdiction. |
| `es_revision_fondo`, `is_merit_decision` | — | No SCDB equivalent. Gates the domain of `parte_ganadora`. |
| `via_recurso` | (jurisdiction/avenue) | Federal extraordinary vs. ordinary appeal. |
| `reenvia` | (remand outcome) | Whether the Court remands rather than resolving itself. |
| `inconstitucionalidad` | *declarationUncon* | Since H258. Every ruling in the file is a declaration, made by the Court or affirmed by it (SCDB does not say how it treats an affirmance). SCDB value 2, act of Congress: `inconst_nivel = nacional` and `inconst_norma` includes `ley`. SCDB leaves out national administrative regulations unless the statute they rest on falls too; here they are kept, as `decreto` or `resolucion`. Value 3, state law or regulation: `provincial`. Value 4, local ordinance: `municipal`. Value 1, no declaration: every ruling that is not in the file. |
| `arbitrariedad` | — | No SCDB equivalent. The doctrine is a creation of the Argentine Court. |
| `recurrente`, `recurrido` and their roles (`csjn_casos_partes.csv`) | *petitioner* / *respondent* | Partial. SCDB codes the type of party (individual, business, state, agency); here there is the name and the procedural role (`actora`, `demandada`, etc.), not the type. The appellant is known only when the volume says it, and the respondent is often empty (§7). Without the type of party a `decisionDirection`-style analysis is not possible. |
| `materia` (`csjn_casos_materia.csv`) | *issueArea* | SCDB codes it by hand; here it is inferred, mainly from the court of origin and the text. Value sets differ. |
| `norma` (`csjn_casos_normas.csv`) | *lawType* / *lawSupp* | SCDB records the legal provisions the Court considered in deciding; here, every norm the ruling cites. |
| `posicion` (`csjn_casos_votos.csv`) | *vote* | Also in `csjn_base_por_juez.csv`. One row per justice and ruling, as in SCDB's justice-centered data. Value sets differ. |
| — | *majOpinWriter* / *majOpinAssigner* | **Dropped — category error for the CSJN.** The Court rules predominantly *per curiam*; there is no single majority-opinion author or assigner analogous to SCOTUS opinion assignment. |

---

## 11. Known Limitations

### Data quality

1. **Legacy `outcome` residual (`otro`: 303).** The legacy `outcome` field retains an unclassified residual. This field is superseded by the §4 axes and is not the recommended basis for outcome analysis.
2. **`reenvia` reliability pending (B130).** κ for the remand axis (0.778) is not yet reportable, because the gold has only 6 negatives. Figures computed before CODEBOOK 12.0 missed 427 remands (B218); manual recoding of the reversal universe is in progress. Treat `reenvia` as provisional.
3. **Party type not derived.** `csjn_casos_partes.csv` gives the name and the procedural role of the parties when the volume says them (§7), but not their type (individual, business, state, etc.). This precludes a `decisionDirection`-style analysis (which party type the Court favors). See §10.
4. **Missing signatures (`sin_firma`: 0 rulings, 0.0%).** None since parser v47.6; when it appears, it comes from OCR artifacts or non-standard formatting.
5. **Missing dispositional clause (`sin_dispositivo` in legacy `outcome`: 0 cases).** No extractable *por ello* clause. Since B090 was closed, a fifth tier finds the decision when it sits inside the *considerando* or opens with "Por lo tanto", and no ruling is left without one.
6. **Dates in natural language.** `date` is Spanish free text, not ISO. 160 entries (2.7%) have no date. `date_iso` gives the same date as `YYYY-MM-DD` (since parser v57.0, H270) and is empty in the same entries.
7. **Where the ruling ends and the editorial footer begins (B214, B155; parser v56.0, H267).** The footer is found by its position after the last signature. Read case by case, 375 of the 393 rulings that changed at v56.0 gained their footer; in 18 the `epilogo` zone holds something else that the volume prints after the signature: an index page of the volume (9), the caption or the summaries of the next case (8) or, in 330_p4879, two footnotes of Zaffaroni's vote, which therefore left `texto_voto`. In six of the 375 the text of the next case follows the footer inside the zone. Two footers are still inside a vote: 329_p3027 (a ruling transcribed in a note, with its own footer in the middle of the block) and 340_p1982 ("NOMBRE DEL ACTOR:" in capitals, read as a summary header). In 334_p1504 the votes of Fayt and Argibay still carry a judgment of the Inter-American Court transcribed in a note (B224). When the last signature is not read the rule does nothing, and the ruling stays as in v55.1; hiding the last signature of every ruling, it stayed silent in 5,732 of 5,737 and cut text of the ruling in 5.

### Coverage

7. **Volumes 335–336 not included.** The text comes from OCR, but the vote signatures are images (handwritten), which Tesseract corrupts, so the votes cannot be extracted. The four `.md` files of these volumes are in `corpus/` in the GitHub repository and are not distributed in the Dataverse package. How they are left out: `detectar_paginas.py` skips them, so the page map has no row for either volume; `construir_catalogo.py` does read them when they are on disk and lists 255 index entries of volume 335 (it finds no index in volume 336); `cruzar_catalogo_y_mapa.py` marks those 255 entries as `pagina_no_en_mapa` and the parser produces no row for them. The ten CSV files have no row of volumes 335–336, with or without the four files on disk. Rescanning the printed volumes does not recover them, because the printed copies also carry the signatures as images (checked in H242). They cover parts of the 2012–2013 terms.
8. **Non-normalized lower courts.** 1,046 entries have `sin_marcador` status; even where detected, court names are not normalized.
9. **No *secretaría letrada* information.** The dataset does not identify which law-clerk office drafted each ruling; this is absent from the published volumes.

### Methodological

10. **OCR-dependent source text.** Source markdown was produced by OCR digitization of printed volumes; residual OCR errors may affect extraction accuracy.
11. **`materia` under development.** Coverage and taxonomy of the subject-matter sidecar are not final (see §8).
12. **Separate-vote typology (A–E) under development.** `tipo_voto_sep` uses a provisional schema; 1,365 of 2,896 distinct separate votes (47.1%) are `indeterminado` (1,860 of 3,866 judge rows, 48.1%). `D` requires 1,500 words or more, so a vote close to that line changes class when its count changes: at parser v56.0 four rows went from `D` to `indeterminado` because the text that had been carried at the end of the vote (an epilogue, or the caption of the next case) took them above it.
13. **Editorial entries.** 157 entries (`tipo_entrada ≠ fallo`) are summaries/cross-references with null analytical fields; filter via `tipo_entrada = 'fallo'` for ruling-level analysis.
14. **Concurring votes stated inside the common opinion do not count as positions (B179, D13).** `posicion`, `posiciones` and `voting_pattern` come from the signature block and vote headers. When a judge signs the common opinion without a qualifier but the text says that he or she "se remite a su disidencia" in a precedent, the position is a dissent (since parser v55.0, H256, see §5). When the reference is to a concurring vote or an opinion, `posicion` stays `mayoria`; since parser v48.0 the sentence is in `remision_en_texto`. Other wordings are not detected ("deja a salvo su opinión", rulings decided question by question). All the known cases, 119 positions in 65 rulings, are in `output/validacion/votos_embebidos.csv` (H252), one row per judge, with the sentence, its form (`remision`, `remision_colectiva`, `por_cuestiones`, `por_punto`, `funda_aparte`, `deja_a_salvo`, `uno_por_uno`), the position read in the volume and the published one. 16 of those rulings are published as `unanime`: the judges reach the same result in 15, and in 332_p370 the text does not allow telling. In all 65, 41 positions read as concurring are published as `mayoria`.
15. **`zona = sumario` does not capture the printed summaries (B190).** The editorial summaries printed before each ruling largely fall in unlabeled stretches or in `residuo_caso_anterior`, and the `sumario` label also covers other material (volume front matter, *acordadas*, opinions). Do not use `zona = sumario` to recover the summaries or their attribution to a vote. Their headings are in `csjn_casos_voces.csv`.
16. **Rulings not indexed in the catalog (B192).** Six printed rulings of 2022–2024 have no row of their own because the volume index does not list them: they sit inside the block of another entry (346_p542, 347_p1763, 345_p204, 345_p386). Four of them are signed only by *conjueces*. Their panel is not published, and in 345_p386 the text of one of them is counted with the ruling of the entry.
17. **`is_full_bench` and `titulares_ausentes` depend on the date and the signature (B156, period-aware since parser v46.1).** They are as good as `date` and the signer list. A signature cut short at the last line can make a full bench read as incomplete (one case found, 329_p5493, B158). Twenty-four rulings are left empty: eight with no signature read, nine precedents transcribed inside another ruling (B186), four listed in `_meta/jueces/is_full_bench_vacio.csv` because the signature read was not theirs (329_p2063 and 331_p1468, B206; 339_p270, prose of the recusal read as a signature, B169; 347_p520, B205), one with the date of the *dictamen* (340_p169, B035) and two with a misread signer (329_p1092, 329_p3148); 348_p1553 left the list at parser v56.0, when counsel named in the epilogue stopped being read as a signer. The volume does not tell abstention from recusal or leave. Against sjconsulta, where a letter per justice marks the one who does not sign (votes coded per justice, mostly 2006–2016), the set of absent titular justices is the same in 2,259 of 2,304 rulings (computed at parser v47.0, H244). At parser v46.1 it was 2,256 (H243), and the 48 differences were read in the volume: 18 have *conjueces*, and SJ does not mark the excused titular; in 29 the printed signature supports the corpus against SJ's letters; one was a parser error (329_p3917, Fayt read instead of Argibay), the signature of the previous ruling (B206), fixed in parser v47.0. With parser v47.0, three of those 48 agree with SJ; which two besides 329_p3917 is not recorded, and none of the 16 entries of B206 is among the 45 differences left. A ruling whose start the catalog places on a page where the previous ruling still ends could take a signature that was not its own (B206). Measured in H244, 16 entries read the signature of the previous ruling: nine had no printed ruling (only the summaries and a note pointing to the Court's website) and were counted as rulings; seven were rulings. Since parser v47.0 the nine are summaries and six of the seven read their own signature; 331_p1468 is left without a signature and stays empty. No ruling took a full signature from the next one.
18. **Joint separate votes (B193, fixed in parser v45.0).** A separate vote signed by several justices carries the same `texto_voto` and `wc_voto` in the row of each signer, and `voto_firmantes` identifies the vote (see §6): per-justice counts need no adjustment, per-ruling sums must take one row per `voto_firmantes`. Residue: 9 joint votes have a co-signer whose name the judge table does not read in the header (B188), who keeps the right `posicion` but no text; 57 of 3,945 non-majority positions have no text. The printed volume sometimes contradicts itself between a vote header and the signature block (B198): the signature qualifier prevails, so 330_p4399 is published with four dissenters out of seven, and 24 positions differ from their vote header only in the word "parcial".
19. **Signers not recognized by the judge table.** The panel is read against a table of name patterns (`_meta/jueces/jueces_csjn.csv`, 110 rows). Since parser v44.1 (H228) the table reads surname-first signatures of *conjueces* (the volume sometimes transcribes the digital-signature stamp, "Borinsky Mariano Hernan"), the compound surname printed with a dash ("García—Mansilla"), 18 *conjueces* that had no row, and five printed variants taken as name variants of a known judge, each with its ruling as witness: "Carlos Maqueda" (346_p319), "Lorenzett." (343_p1762), "Rosatti Horacio" (348_p708, the only occurrence of a sitting justice printed surname-first), "Borinski" (347_p863) and "María Inés Catalano" (348_p1435). 29 rulings changed; the three rulings where a printed qualifier was attributed to the previous justice (B195) are corrected. The panels were read in the volume and checked against the Secretaría de Jurisprudencia records (sjconsulta) in 31 rulings, with no contradiction. Known residue: in 339_p323 one signer ("Jorge Morán") is not in the table because his identity could not be confirmed (5 of 6 signers published); a *conjuez* who is not in the table is missing from `posiciones`, and his printed qualifier is no longer given to another judge; since parser v47.13 (B188) the header of a separate vote also reads the name variants in the column `patron_encabezado` ("Abel Sánchez Torres" for the *conjuez* who signs "Sánchez Abel Guillermo"), which the signature does not use, so these *conjueces* have their `texto_voto`.
20. **Printed rulings classified as summaries (B207).** Some entries whose block the parser cuts too early are published as `sumario_editorial` although the volume prints the ruling after the summaries (opening, reasoning, operative part and signature). Measured in H244 with `scripts/validacion/medir_b207.py`: 14 candidates, three read in the volume and confirmed (329_p324, 330_p5292, 344_p325). Their panel and outcome are not published, and the ruling is missing from the 5,737 rulings.
21. **Limits of `inconstitucionalidad` (M87).** It depends on the wording. A ruling that refers to a precedent without saying what was unconstitutional is caught only if the summary of the volume says so. The file does not say in how many rulings a challenge was raised and failed. A new volume has to be read (`derivar_inconstitucionalidad.py --revisar`), because the rule alone misses some declarations and marks others in excess.
22. **Limits of `arbitrariedad` (M90).** It is a rule and it was not corrected by reading. About one in five rulings it marks is not marked by SJ, and it misses about one in eight of those SJ marks (§9.1). It says whether the Court applied the doctrine, not whether a party invoked it. When arbitrariness is examined together with the federal question because they cannot be separated, it is 0 unless the Court also sets the decision aside for that reason. Those rulings (74 with 0, and 9 with 1 whose only signal is the heading) are to be read again one by one; the list is in the technical debt record M90.
23. **Claims decided in an appeal, and one rejected on procedure (B230).** Of the twelve rulings with `hace_lugar_demanda` or `rechaza_demanda` that are not original jurisdiction, 337_p548 and 338_p113 decide the merits and have `es_revision_fondo = no`; 343_p1259 and 348_p895 reject the claim on procedural grounds and have `si`; 330_p3160 and 332_p2237 decide no claim. Among the original-jurisdiction ones, 338_p927 rejects the claim because several claims could not be brought together, without saying whether the tax was constitutional. `rechaza_demanda` and `actor_pierde` are right; `es_revision_fondo = si` is not.
24. **Operative clause taken from the wrong place (B105, B166).** Measured in H313 over the 5,737 rulings: every ruling with a sign of the problem was read, the rest were not. In seven, `por_ello_text` is the clause of a separate opinion and not the one that decides. Three are dissents (330_p3141, 332_p2237, 343_p300) and four are concurring votes (330_p3801, 332_p5, 340_p204, 344_p757). The only `disposicion` this makes wrong is that of 332_p2237, which says `rechaza_demanda` although the Court asked the MERCOSUR court for an advisory opinion. In 343_p1024 the volume prints no clause for the majority, and the text is that of Rosenkrantz's vote. In four, the text starts inside the *considerandos*: in 344_p2307 the decision is missing, and `disposicion` says `no_fondo` although the Court affirms; in 337_p921, 342_p509 and 347_p329 the decision is at the end of the text. In 331_p1622 the text is right since parser v57.4, but `disposicion` says `no_revision_procesal` although the Court decided the claim.

---

## 12. Pipeline Methodology

The dataset is produced by a staged Python pipeline (`scripts/pipeline/`; dependency graph and run order in `MAPA.md`):

0. **`scripts/auxiliares/pdf_to_md_v2.py`** (before the chain, not part of it) — Converted the PDF volumes of the *Colección de Fallos* into the source markdown files of `corpus/`, one volume at a time, with PyMuPDF 1.27.2.3. It takes the text layer of each page as PyMuPDF returns it in blocks, writes the left column first on two-column pages and does no OCR. With this recipe the four files of volume 329 come out identical to the distributed ones once Windows line endings are turned into Unix ones (H261). With PyMuPDF 1.28 or later 205 to 247 lines per file change and three rulings of volume 329 can no longer be located, so the version is pinned in `requirements.txt`. The distributed `corpus/*.md` files are the input of the chain; reproducing the dataset does not require converting them again.
1. **`construir_catalogo.py`** — Parses the volume indexes to produce a catalog of expected cases (`catalogo.csv`, `secciones_indices.csv`), with a curated errata supplement (`_meta/catalogo_suplemento_editorial.csv`).
2. **`detectar_paginas.py`** — Reads the OCR-digitized markdown source files and builds a page map (`mapa_paginas.csv`). It requires the catalog of step 1, which it uses to infer the headers of pages that open a section; without the catalog it exits with an error.
3. **`cruzar_catalogo_y_mapa.py`** — Cross-references catalog and page map to produce a localization table (`fallos_localizados.csv`).
4. **`parser.py`** (v58.0) — The main extraction engine. Detects case openings, extracts caption, date, judges (`_meta/jueces/jueces_csjn.csv`), voting positions (with the corrections of `_meta/jueces/correcciones_posiciones.csv`), and the full text of each structural zone. Produces `csjn_casos.csv`, `csjn_casos_votos.csv`, `csjn_casos_zonas.csv`, `csjn_casos_textos.csv` and `csjn_casos_editorial.csv` (with `parser_editorial.py`).
5. **`extraer_epilogos.py`** and **`extraer_normas.py`** — Epilogue text and cited statutes (`csjn_casos_epilogo.csv`, `csjn_casos_normas.csv`).
6. **Derivers** — `derivar_recursos.py` plus the M26 classifiers (`clasificador_disposicion.py`, `clasificador_via.py`, `clasificador_admision.py`, `clasificador_causa.py`) produce `csjn_casos_recursos.csv`; `derivar_dictamen.py` and `derivar_inconstitucionalidad.py` (which read it) produce `csjn_casos_dictamen.csv` and `csjn_casos_inconstitucionalidad.csv`; `derivar_arbitrariedad.py` (which reads the recourse, *dictamen* and headings files) produces `csjn_casos_arbitrariedad.csv`; `derivar_partes.py` produces `csjn_casos_partes.csv`; `extraer_voces.py` produces `csjn_casos_voces.csv`; `derivar_materia.py` (which reads it, with the vocabularies in `_meta/vocab_materia/`) produces `csjn_casos_materia.csv`.
7. **`construir_bases.py`** (v1.0) — Joins the files of steps 4 to 6 into the two ready-to-use files, `csjn_base_por_caso.csv` and `csjn_base_por_juez.csv` (§2). It computes nothing new.
8. **`generar_manifiesto.py`** — Seals the outputs, inputs, corpus, vocabularies and `_meta/` tables in `_manifest.json`. It does not seal if one of those files has Windows line endings (see “Line endings of the sealed files” below).

The steps run in this order; step 2 depends on step 1 and step 3 on both. The exact command of each stage, with its arguments, is in the repository's `README.md` (“Cómo reproducir el dataset”) and in the README of the Dataverse package (“Reproducing the dataset”). `correr_pipeline.py` runs steps 4–8 in order with version checks, a regression check against a frozen golden copy and the manifest verification; its default run never seals and stops with an error if the files on disk do not match the manifest. It needs `scripts/tests/`, which is in the GitHub repository only. Steps 1–3 are run by hand when volumes are added. Reliability validation lives in `scripts/validacion/` (`kappa_sjconsulta.py`, `kappa_disposicion_via_sj.py`, `kappa_confiabilidad.py`).

### Line endings of the sealed files

`_manifest.json` stores, for each sealed file, the plain SHA-256 of its bytes. The repository (`.gitattributes`) and the Dataverse package keep every text file with Unix line endings (LF), so a hash is the same on every disk only if the file had Unix line endings on the disk where the seal was made. Since H237 three things enforce it:

- every stage writes its files with Unix line endings on every operating system. The parser and the derivers already did; the first three stages do since `construir_catalogo.py` v1.05, `detectar_paginas.py` v1.03 and `cruzar_catalogo_y_mapa.py` v1.1;
- `generar_manifiesto.py` (v1.21) checks the 80 files before sealing. If any of them contains a Windows line ending (CR LF) it does not seal, names the file and exits with code 3. It only reads and converts nothing;
- `scripts/auxiliares/normalizar_fin_de_linea.py` (GitHub repository only) lists the versioned files that have Windows line endings on a disk and, with `--convertir`, rewrites those whose content is otherwise identical to the repository's, printing a check of each file before and after.

A manifest sealed by a `generar_manifiesto.py` earlier than v1.10 (the field `manifest_generator_version` tells) was sealed before this rule. The one distributed with parser v45.0 up to H236 stores, for the 46 `corpus/*.md` files and for `catalogo.csv`, `secciones_indices.csv` and `fallos_localizados.csv`, hashes computed on a copy with Windows line endings. Those 49 hashes do not match the distributed files, although the content is the same (M70).

### Which files the seal covers

The seal covers the 80 files that the dataset is made from or consists of: the 46 `corpus/*.md` files, the eight vocabularies, the three tables of `_meta/jueces/`, the two tables of readings of `_meta/inconstitucionalidad/`, the catalog errata (`_meta/catalogo_suplemento_editorial.csv`, since H310), the four intermediate files and the sixteen CSV files. The list was checked in H310 by recording every file that the chain opens. The first three stages also open the four files of volumes 335 and 336, which are not sealed because no case of the dataset comes from them. The external tables in `output/externos/` (sjconsulta, the Court's Statistics Office, *acordadas* and *resoluciones*) are not made from the volumes and have a seal of their own since H310, `output/externos/_manifest.csv`, with the rows, bytes and SHA-256 of each CSV file. It is written and checked by `scripts/auxiliares/sellar_externos.py` (GitHub repository only) and tells whether a table changed since it was sealed, not whether it equals what the source site shows today. The reliability results in `output/validacion/` and the documentation tables are outside both seals. `--verify` fails if a sealed file differs, and since `generar_manifiesto.py` v1.20 also if the code declares a file that the seal does not have, or the other way round.

### What the manifest says about the code

`git.commit` is the commit that was checked out when the seal was made, that is, the code that produced the data. The manifest is committed afterwards, so the commit that carries a given manifest is a later one, normally its child. `git.dirty` is `true` when the working tree had uncommitted changes or untracked files at that moment. It is `true` whenever the seal follows a run that changed the outputs, because they are committed together with the seal, and also when the disk holds any file that is not in the repository, so `dirty` alone does not tell whether a script was modified. The `__version__` of each script of the chain, recorded in `pipeline_scripts` and in the `generator_version` of each generated file, is the cross-check. The manifest does not store a hash of the scripts.

### Versioning

Pipeline scripts carry embedded `__version__` strings, recorded in `_manifest.json`. This dataset was produced with **parser.py v58.0**. The full version history and bug registry are in the repository's `BITACORA.md` (session journal), `CHANGELOG.md` and `DEUDA_TECNICA.md` (open technical-debt and bug tracker, with an index of closed entries) and `DEUDA_CERRADA.md` (closed entries).

---

## 13. Source and Legal

**Source:** *Colección de Fallos de la Corte Suprema de Justicia de la Nación*, volumes 329–349 (excluding 335–336). Digitized versions available at [https://sjconsulta.csjn.gov.ar](https://sjconsulta.csjn.gov.ar).

**Legal status of source material:** The rulings of the Argentine Supreme Court are official public documents and are not subject to copyright. The editorial summaries (*sumarios*) included in the *Colección de Fallos* are authored by the publisher and may be subject to separate copyright. They are part of the source volumes (`corpus/*.md`) distributed for reproducibility; the dataset does not claim authorship over them. `zona = "sumario"` does not reliably delimit them (see §11).

**Dataset license:** CC-BY 4.0 International.
**Code license:** MIT.

---

## 14. Suggested Citation

> Rubinetti, Guillermo. *corpus-csjn: A Structured Dataset of Argentine Supreme Court Rulings (Volumes 329–349)*. Harvard Dataverse, 2026. https://doi.org/10.7910/DVN/TJTVKW. Licensed under CC-BY 4.0.

```bibtex
@misc{rubinetti_corpus_csjn_2026,
  author    = {Rubinetti, Guillermo},
  title     = {corpus-csjn: A Structured Dataset of Argentine Supreme Court Rulings (Volumes 329--349)},
  year      = {2026},
  publisher = {Harvard Dataverse},
  doi       = {10.7910/DVN/TJTVKW},
  license   = {CC-BY-4.0},
  note      = {Covers volumes 329--349 (excluding 335--336), Feb 2006 -- Mar 2026}
}
```

---

*Codebook version: 27.1 — corpus-csjn parser v58.0 (H320). Version 27.1 (H320): text only, no data change. Three tables of §8 now list every value in the data: `zona` adds `intersticio`, `tipo_voto_sep` adds the empty value, and in `inconst_norma` the `several` row is replaced by one row for each combination. Version 27.0 (H318): `csjn_casos_votos.csv` no longer has `outcome` and goes from 21 to 20 columns (§2, §3, §6, §8). It was a copy of the column of `csjn_casos.csv`, which stays. No other file changes. Version 26.0 (H317): two new files, `csjn_base_por_caso.csv` and `csjn_base_por_juez.csv`, join the others and are ready to use (§2). The other fourteen do not change. §3 said that `csjn_casos.csv` has 41 columns and it has 43. Version 25.2 (H316): text only, no data change. The descriptions of `multi_recurso` (§4, §8) and `outcome` (§3, §6, §8) are rewritten, and stale counts of `outcome`, `queja_resultado` and limitation 1 are corrected, and the tables of those two fields in §8 are now single-column. Version 25.1 (H313): `por_ello_text` and `considerando_text` change in five rulings whose operative clause is longer than 40 lines (§5), and with them nine of the fourteen files. `disposicion` changes in three, and `is_merit_decision` and `es_revision_fondo` go from 3,057 to 3,059 (338_p1216 and 343_p1457). In 329_p4789 the legacy `outcome` gets worse (`rechaza`), and `disposicion` stays right. Version 25.0 (H312): in `csjn_casos_recursos.csv`, `hace_lugar_demanda` and `rechaza_demanda` replace `no_revision_demanda`, and `parte_ganadora` has two new values for original jurisdiction, `actor_gana` and `actor_pierde`; 21 enforcement proceedings stop counting as merits, so `is_merit_decision` and `es_revision_fondo` go from 3,078 to 3,057 (§4, §8, §9, §10, §11). One value of `resultado_vs_dictamen` becomes empty (339_p1172). Version 24.2 (H310): no change in the dataset; the seal goes from 77 to 78 files, with the catalog errata; the external tables get their own seal; §12 says which files each one covers. Version 24.1 (H309): no change in the dataset; the totals of the agreements table are checked against the Court's statistics, and the description of `hijos` is more precise (§9.4). Version 24.0 (H308): new file `csjn_casos_arbitrariedad.csv`, whether the Court sets the decision aside as arbitrary (§7, §8, §9.1, §11). The other thirteen files do not change. Version 23.0 (H307): `tipo_voto_sep` changes in 52 judge rows of 38 rulings. `B` now reads the citation of art. 280 when the volume splits the word and takes votes of up to 300 words instead of 250 (35 rows in), and leaves out the votes that apply art. 280 to one claim and decide the others, and one that cites it for the ordinary appeal procedure (17 rows out); its description is in §8. `fragmenta_ratio` does not change. New curated table `output/validacion/votos_280_un_agravio.csv`. Version 22.9 (H302): no change in the dataset; two new companion files, the votes that SJ records for the rulings of 1983 to 2026 and their yearly coverage (§9.3). Version 22.8 (H298): no change in the data; §11 item 13 gives the current number of editorial entries, 157 (it still said 171). Version 22.7 (H293): no change in the data; §10 adds the parties, subject matter, norms and votes to the SCDB crosswalk, §11 says that the parties are identified and their type is not, and §9.4 says that each row of the table of agreements is an agreement. Version 22.6 (H291): no change in the data; §9.4 says what the unmatched entries are and that the calendar of agreements leaves out the rulings signed outside the agreement days. Version 22.5 (H290): no change in the dataset; two new companion files, the rulings of every agreement date from 2015 to 2026 and the table of those dates (§9.4). Version 22.4 (H286): no change in the dataset; the historical companion file of §9.3 starts in 1863 instead of 1971, and its `anio` is filled in when SJ gives only the year (it was empty in 22,868 of the rows already published). Version 22.3 (H276): no change in the data; parser 57.2 processes the volume files in several processes at once and writes the same bytes. Version 22.2 (H272): no change in the data; parser 57.1, `construir_catalogo.py` 1.07 and `detectar_paginas.py` 1.04 only drop code that nothing used. Version 22.1 (H269): no change in the data; the κ against SJ in §9.1 are computed from the published table of §9.3, with the same counts and κ as the cache (numbered 21.5 before H270 took 22.0). Version 22.0 (H270): schema change, new column `date_iso` at the end of `csjn_casos.csv` (43 columns), the date of `date` as `YYYY-MM-DD`; no other column or file changes, §2, §3 and §11 item 6. Version 21.4 (H273): no change in the schema; one shared rule joins words split by a line-end hyphen in the parser, the classifiers and the derivers (`scripts/pipeline/comunes.py`), so "decreto-ley" keeps its hyphen in `inconst_frase` (332_p2250, 338_p724) and 339_p658 changes `causa_inadmisibilidad` from `INADMISIBLE_REMITE_DICTAMEN` to `FALTA_SENTENCIA_DEFINITIVA`, §8. Version 21.3 (H275): only `csjn_casos_zonas.csv` changes; the lines of a vote title are no longer zone `firma` (B223), §8. Version 21.2 (H274): no change in the data; the κ against sjconsulta are recomputed on parser v56.0, §9.1. Version 21.1 (H266): no change in the thirteen sealed files; `analisis_fecha_carga` and `analisis_fecha_modificacion` of the two sjconsulta tables give the real dates (they all read 1976 or 1970), §9.3. Version 21.0 (H267): the `epilogo` zone has a new definition, by position after the last signature and no longer only by a closed list of labels (B214), and `firma_raw` ends where the epilogue begins (B155); §3, §5, §6, §8 (`zona`) and §11 say what moved: `word_count` in 388 rulings, `texto_voto` and `wc_voto` in 129 rows, `firma_raw` in 100 rulings, `jueces_desconocidos` from 153 rulings with a value to 58, `epilogo_status` `sin_zona` from 1,293 to 1,001. Version 20.3 (H263): no change in the thirteen sealed files; §9.3 adds the historical companion files `csjn_sjconsulta_fallos_historico.csv` and `csjn_sjconsulta_cobertura_historico.csv`, 1971 to 2005. Version 20.2 (H262): no change in the thirteen sealed files; §9.3 documents the companion files `csjn_sjconsulta_fallos.csv` and `csjn_sjconsulta_cobertura.csv`, SJ's table of rulings from 2006 on without the data of its staff (D10, D29). Version 20.1 (H261): no change in the data; §12 documents how `corpus/*.md` was converted from the PDF volumes (`pdf_to_md_v2.py`, PyMuPDF 1.27.2.3). Version 20.0 (H260): `csjn_casos_inconstitucionalidad.csv` has only the rulings in which the Court declares or affirms the unconstitutionality of a norm; the values `revoca` and `rechaza` are gone and three rulings are added, §2, §7, §8, §10 and §11 (M87). Version 19.0 (H259): new column `inconst_norma`, §7 and §8; the SCDB equivalence of `inconstitucionalidad` is corrected, §10. Version 18.0 (H258): new file `csjn_casos_inconstitucionalidad.csv`, §2, §7, §8, §9.1, §10 and §11 (M87). Version 17.1 (H257): fifteen partial dissents in six rulings that refer to "Flagello", "votos concurrentes y disidencias" (B179), §5, §11; five of them stop being `unanime`. Version 17.0 (H256): no new columns. A judge who refers to a dissent inside the common opinion is published as dissenting, whether or not the ruling says *por mayoría* (B179), §5, §11; three positions change, in 332_p591 and 332_p2108. Version 16.1 (H255): six positions in four rulings published as `unanime` become dissents read in the volume (B179), §5, §11. Version 16.0 (H254): no new columns. The *dictamen* of another case printed as a footnote no longer absorbs the ruling (B161): six rulings, among them 332_p1963 (Arriola), which recovers five separate opinions, and 329_p3089 (Badaro); three of them change `outcome` and become merits decisions, §3, §4. Two dissents with an unusual heading are read (329_p2037, 329_p5741; B168) and a citation split over two lines is no longer taken for a heading (348_p728; B170), §5. Version 15.0 (H253): new column `division_por_cuestiones` in `csjn_casos.csv` (41 columns), §3. `voting_pattern` loses `por_mayoria`, added in version 14.0: any ruling with a dissent is decided by majority, so it did not name a different pattern. Its six rulings were read and are now `disidencia` (4) or `mixed` (2), §8. Version 14.0 (H252): no new columns. `voting_pattern` gains the value `por_mayoria`, for rulings every judge signs without a qualifier while the operative part says *por mayoría*; in ten of the sixteen the position of the judge who stands apart is published and the pattern follows it, and 331_p2745, voted judge by judge, is no longer `unanime` (B025). Votes stated inside the common opinion are listed in `output/validacion/votos_embebidos.csv`. A list of judges cited in the text is no longer taken for the signature when a real one follows: six rulings (B169), §5. Version 13.0 (H251): no new columns, but `materia_capa` loses a value (see below); `is_originaria` rises from 601 to 780 (194 rulings marked, 15 that came by appeal unmarked), and with it `admisibilidad` becomes `no_aplica` in 190 rulings, `es_revision_fondo` changes in 36 (M82). Original-jurisdiction cases now have a `materia`, `materia_capa` loses the value `originaria` and `materia` gains `procedimiento` (126 rulings) (D33), §8. 27 *dictámenes* printed without a heading, or lost to a footnote, are recovered (B163), and nine operative clauses get their `outcome` (B216), §3, §4, §9. Version 12.0 (H250): no new columns, but `por_ello_text` now reaches the signature in every ruling (B218, 2,247 texts) and `reenvia` changes in 434 rulings, 427 of them from `no` to `si`. 24 rulings change `es_revision_fondo`, `queja_resultado` changes in 100 and `disposicion` in 67. The 638 rejections not read before were read: 25 change `admisibilidad` or `causa_inadmisibilidad` (M27), §4, §8, §9 and §11. Version 11.1 (H250): no change in the schema; ten rulings that dismiss an appeal after answering the question it raises leave `inadmite` (852 to 842): eight become merits decisions (`is_merit_decision`, `es_revision_fondo`) and two are competence (M27), §4 and §8. Version 11.0 (H250): schema change, new column `causa_fuente` in `csjn_casos_recursos.csv`; the ground of the rulings that refer to the *dictamen* is now read there: 141 rulings change `causa_inadmisibilidad` and `INADMISIBLE_REMITE_DICTAMEN` falls from 152 to 11 (M27), §4 and §8. Version 10.0 (H250): no new columns, but `admisibilidad` and `causa_inadmisibilidad` change meaning (M27), §4 and §8. A rejection counts as `inadmite` only when what is rejected is an appeal or a *queja*: 324 rulings change, 300 of them leave `inadmite`, which falls from 1,136 to 852. `causa_inadmisibilidad` gains 16 values and its residual falls from 484 to 12. Version 9.1 (H250): no change in the schema; the caption also settles ties and legal terms are used as a last resort: 134 rulings gain or change `materia` and unclassified rulings fall from 572 to 439 (M80). Version 9.0 (H250): schema change, new column `via_fuente` in `csjn_casos_recursos.csv` (M23); no other value changes. Version 8.0 (H250): schema change, new column `acceso_mixto` in `csjn_casos_recursos.csv` and new value `salto_de_instancia` in `via_recurso`; 356 rulings gain or change their avenue and 11 become *quejas* (M23), §4, §8 and §9. Version 7.0 (H250): schema change, new file `csjn_casos_voces.csv` (M86) and new value `lectura_voz` in `materia_capa`, §2, §7 and §8; the headings fill or correct `materia` in 296 rulings. Version 6.2 (H250): no change in the schema; caption indicators learned from the *secretaría* correct or fill `materia` in 253 rulings, and unclassified rulings fall from 1,030 to 830 (M80). Version 6.1 (H250): no change in the schema; corrects `materia` in 173 rulings (health-care, tax, provincial pensions and unclassified criminal cases) and §8 adds the check against the *secretaría* (M80). Version 6.0 (H250): schema change, new file `csjn_casos_dictamen.csv` (M81, decision D11), §2, §7, §8 and §9.1; the other ten files do not change. Version 5.22 (H250): no change in the schema; parser v49.2 leaves the publisher's summaries printed before the ruling out of `wc_mayoria` and `word_count` (B024): 3,941 entries change, and the median `wc_mayoria` per ruling drops from 706 to 436. No other column changes. Version 5.21 (H250): no change in the schema; parser v49.1 also reads the heading of the *dictamen* in the plural ("Dictámenes de la Procuración General"), so 94 rulings that print more than one gain `dictamen_text` and lose those words from `wc_mayoria` and `word_count` (B217). Votes, signatures, outcomes and dispositions do not change. Version 5.20 (H249): no change in the ten sealed files; §9.2 documents the companion file `csjn_casos_sjconsulta.csv` (D29). Version 5.19 (H248): no change in the schema; parser v49.0 publishes the numbered operative clauses in full (B215, 308 rulings), and with them `is_merit_decision` changes in 17 rulings (16 now review the merits), `outcome` in 10 and `disposicion` in 71, most of them from `no_fondo` to `no_revision_procesal`. Version 5.18 (H247): new column `remision_en_texto` at the end of `csjn_casos_votos.csv` (B179); no other value changes. Version 5.17 (H246): no change in the schema; parser v47.15 publishes `texto_voto` in full (B210), ends the last separate vote where the editorial epilogue begins, and leaves the epilogue out of `wc_voto`, `wc_votos`, `wc_mayoria` and `word_count`. `csjn_casos_normas.csv` gains 806 rows of the `voto` scope and loses 16 that came from the epilogue or the next case; `tipo_voto_sep` changes in 34 rows, because the epilogue inflated the length of short votes. "causa:" in lower case no longer opens an epilogue (330_p5345). Positions, outcomes, recourse, parties and subject matter do not change. Version 5.16 (H244-32): no change in the schema; parser v47.14 reads the operative clause of 30 rulings of volume 343 whose first numbered point only enables non-working days and hours, so the decision of the second point sets `outcome` (B211); stops 35 entries of volumes 337 to 347 before the mixed-case caption and the summaries of the next case (B212); and no longer reads "resultando inoficioso que dictamine el señor Procurador General" as a moot question, so 26 rulings that decide the merits leave `abstracto` (B213). Version 5.15 (H244-31): no change in the data schema; `_meta/jueces/jueces_csjn.csv` gains the column `patron_encabezado`, name variants that parser v47.13 reads only in the header of a separate vote or dissent ("Carlos Rosenkrantz", "Ricardo L. Lorenzetti", "Elena Highton de Nolasco" without the initial, "Raúl E. Zaffaroni", nine *conjueces* without the middle name) (B188). The signature does not use them, because outside the header they read parties and text as signatures. 20 rulings change only in `csjn_casos_votos.csv` and `csjn_casos_normas.csv`: 20 votes gain their text and 12 joint votes list the co-signer in `voto_firmantes`. Version 5.14 (H244-30): no change in the schema; parser v47.12 reads the date of 61 of the 64 rulings that had none (B034): when the first opening of the block is the heading "SENTENCIA DE LA CORTE SUPREMA" of a summary, the date is sought under the later openings, then up to 40 lines after the last one, and "Buenos Aires,5" is read without the space. 340_p169 replaces the date of the *dictamen* with its own. Version 5.13 (H244-29): no change in the schema; parser v47.11 finds the operative clause of short rulings that state the decision inside the *considerando* or open it with "Por lo tanto" (B090): a fifth tier runs only when the other four found none, so it displaces no operative clause; `sin_dispositivo` drops from 15 to 0. The `caducidad` pattern also reads *perención* and no longer reads the warning "evitar que se declare la caducidad". Version 5.12 (H244-28): no change in the schema; parser v47.10 starts a ruling at its own opening when the page printed the caption, the opening and the first *considerando* before the page header and the rest of the caption, the summary and the date after it; that displaced summary is zoned as `sumario` and kept out of the *considerando*. Three rulings recover their opening, two of them also their first *considerando*; no date changes. Version 5.11 (H244-27): no change in the schema; parser v47.9 keeps inside the ruling a separate vote or dissent printed after the majority signature, and starts an entry at its own caption when the caption follows right after the end of the previous ruling (B206); eight rulings gain a vote or dissent and seven entries now start at their printed caption. Version 5.10 (H244-26): no change in the schema; parser v47.8 recovers eleven printed rulings that were cut before their own `FALLO DE LA CORTE SUPREMA` and published as `sumario_editorial` (B207): when an entry has no opening of its own, its end moves to the signature of the next opening, unless the caption of the next case comes first (rulings 5,726 → 5,737). Version 5.9 (H244-25): no change in the schema; parser v47.7 reads a judge's name when the OCR prints a comma instead of the period after an initial ("E, RAÚL ZAFFARONI"); one ruling gains a justice (329_p324). Version 5.8 (H244-24): no change in the schema; parser v47.6 searches for the end of a ruling only after the end of the previous one (B207), retries one page further when the index gives the next case the wrong page, and sends entries without a signature or an opening of the Court to `sumario_editorial` (B164); two rulings recover their signature, three printed rulings stop being summaries and an editorial article leaves the rulings (rulings 5,724 → 5,726). Version 5.7 (H244-23): no change in the schema; parser v47.5 gives seven rulings cut short by the note that transcribes a cited precedent (B186) their own operative clause, signature, votes and footer, and the seven precedents the index lists as entries of their own lose them (14 entries change; 330_p222 becomes a ruling, 5,723 → 5,724; rulings without a signature 9 → 3). Version 5.6 (H244-22): no change in the schema; parser v47.3 publishes 14 positions in 10 rulings as the volume reads them (B198), from a table that keeps the printed position beside the corrected one; the seal adds the three tables in `_meta/jueces/` (68 files); the agreement with sjconsulta stays the parser's. Version 5.5 (H244-18): no change in the schema or the data; §11 item 14 gives the B179 counts of the H244 re-read. Version 5.4 (H244-16): no change in the schema; parser v47.2 reads dates whose day carries an ordinal (`1º de julio de 2008`), so 67 rulings gain a date (B034) and rulings without a date drop from 133 to 66; `csjn_casos_normas.csv` documents the 5,000-character cut of `texto_voto` (B210). Version 5.3 (H244-15): no change in the schema; parser v47.1 starts four rulings at their own caption when the printed caption differs from the index (B209: 330_p69, 329_p4862, 331_p1592 and 334_p1193 recover their opening, two of them their date), and stops without writing any CSV when a volume is missing, empty or fails (B208); counts updated. Version 5.2 (H244): no change in the schema; parser v47.0 fixes the shifted start of 28 entries (B206): nine entries without a printed ruling become summaries (5,723 rulings), six rulings read their own signature and twelve lose the end of the previous ruling; counts updated, §3 and §11 items 13, 17 and 20. Version 5.1 (H243): no change in the schema; five rulings whose signature was read from another ruling or from the operative part leave `is_full_bench` and `titulares_ausentes` empty (B206, B205), §3 and §11 item 17. Version 5.0 (H243): schema change, new column `titulares_ausentes` in `csjn_casos.csv`, and `is_full_bench` measured against the justices in office on each date (B156, M47, decision D30); §3 and §11 item 17. Version 4.3 (H242): no change in the data; §11 item 7 no longer gives rescanning the printed volumes as the planned solution for volumes 335–336. Version 4.2 (H237): no change in the data; §12 adds how line endings are kept out of the seal and what the manifest records about the code. Version 4.1 (H236): no change in the data; §12 fixes the run order of the first three stages and points to the exact commands, and §11 item 7 describes how volumes 335–336 are left out. Version 4.0 (H229): schema change, new column `voto_firmantes` in `csjn_casos_votos.csv`.*
