# Reproducibility scope

## 1. Two kinds of reproduction

**1. Downstream numerical reproduction (provided).** Starting from the released coded records, `run_analysis.py` recomputes:
- the reported headline counts;
- the numerical tables of the manuscript (Tables 3, 5 and 6);
- the values plotted in Figs. 3–6;
- the Supplementary S7 tables and the S8 sensitivity analysis;
- the PRISMA arithmetic;
- the further numbers stated in the manuscript text that the records determine.

It compares each value with the frozen value. This shows that the reported numbers follow from the released records under the stated definitions.

**2. Reproduction of the review process (not provided).** The release does not re-run the steps that produced the records:
- the searches;
- de-duplication;
- screening;
- full-text eligibility assessment;
- data extraction;
- coding;
- second-pass review;
- adjudication.

These steps were carried out by large language model agents on full texts and native database exports, which cannot be redistributed. The prompts and agent instructions are not part of the release. Repeating these steps, even with the same models, would not be expected to return identical records.

The records can be audited:
- every claim record carries the evaluation procedure, the actual measurement target, a written rationale for its category, the evidence location in the study, and a coding-confidence label;
- the codebook and the adjudication rules are included.

## 2. What the verification shows, and what it does not

**Mechanical consistency.** The checks in `validation/` are mechanical:
- recomputed values are compared with frozen values;
- each record file is compared with the other record files.

A passing run shows two things:
1. the released files are internally consistent;
2. they reproduce the reported results.

A passing run does not independently verify the original classifications. The classifications themselves are AI-generated and marked `NOT_HUMAN_VERIFIED`. No inter-rater reliability statistic is reported. The manuscript (Sections III-F and VIII) and Supplementary Material S6 describe the quality-control and adjudication workflow and its limits.

## 3. Coverage of the checks

| Group | What is recomputed | Source of the frozen value |
|---|---|---|
| A | 24 headline counts | `validation/acceptance_targets.json` (values in the V3 manuscript) |
| B | Data behind manuscript Figs. 3–6 (property states; claiming → in-construct → directly aligned studies; measurement-validity composition; verdict versus explanation robustness under shift) | `results/reference_frozen/figure_data/` (Phase 4B figure data) |
| C | Manuscript Tables 3, 5 and 6; per-study partition of the 134 claiming studies | `results/reference_frozen/table_data/`, `results/reference_frozen/metrics/` |
| D | 458 rows of the Supplementary S7 tables | `results/supplementary_tables/PHASE4D2_S7_TABLES_LONG.csv` |
| E | 48 rows of the Supplementary S8 sensitivity analysis (counts and differences) | `results/sensitivity/PHASE4D2_S8_SENSITIVITY.csv` |
| F | 25 PRISMA 2020 arithmetic identities, plus checks of PRISMA counts against the coded data and the exclusion and not-retrieved lists (31 checks) | `data/prisma/PHASE4D2_PRISMA_COUNTS.csv` |
| G | 22 cross-file consistency checks (identifiers, labels against codes, states against claim records, evidence links, weights, verification status) | the released files themselves |
| H | 35 further numbers stated in the manuscript text (Sections III, V, VI, VIII and IX; Table 3 note) | `MANUSCRIPT_EXPECTED` in `validation/verify.py`: the values printed in the V3 manuscript, which the project's own numeric validator also checked |
| I | Every plotted value and text string of the regenerated Figs. 2–6 | `results/reference_frozen/figures/PLOTTED_VALUES_IEEE_ACCESS_V3.json` |

**Totals.** 1,227 checks with figures; 1,215 without (group I is skipped).

## 4. Not reproducible with the released materials

| Item | Reason |
|---|---|
| The 755 first-pass records and the reconciliation 755 − 48 + 4 − 4 = 707 (Supplementary S6.7) | First-pass coding files and the provenance crosswalk are not released; they contain verbatim quotations and coder metadata. No reported result depends on them. |
| Process counts in Section III-F: 14 calibration studies, 72 review questions in 50 studies, 48 disagreements, 14 reassigned records, 10 state changes, 145 of 145 checks | Calibration, quality-control and first-pass records are not released. |
| "12 of the 39" robustness records with an in-distribution comparison (Sections VI-F and VIII-B) | No coded field holds this distinction; it rests on the free-text descriptions that are not released. |
| Search result counts per database query | Native database exports are not redistributed. The counts are recorded in `methodology/search_strategies/` and `data/prisma/`, but cannot be recomputed. |
| Title-and-abstract and full-text screening decisions | Records are listed with their reasons in `data/prisma/`; the decisions cannot be re-derived without the full texts. |
| Rendered figure pixels | Pixel output depends on the installed fonts. The check compares plotted values and text strings instead. In the tested environments the regenerated figures were also pixel-identical to the manuscript figures (see section 7). |
| Manuscript Figs. 1–2 and Tables 1, 2 and 7 (Fig. 1 in the manuscript is a re-typeset version of `data/prisma/PHASE4D2_PRISMA_FLOW.tex`) | Not numerical outputs of the dataset: the PRISMA diagram, a conceptual figure, a prior-review comparison, framework definitions and evaluation guidance. Their sources are in `data/prisma/`, `data/prior_reviews/` and `codebook/`. Fig. 1 counts are covered by group F. |
| Manuscript Table 4 (16 representative systems) | An editorial selection of studies. Its category codes come from the released records (`data/coded/PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`), but the script does not check the table cell by cell. |
| The `material_change` flag of S8 | Not re-derived. Its rule, from the frozen denominator policy, is: a change of at least 1.0 percentage point of the 322 studies, on unrounded values. |

## 5. Definitions that matter for the headline numbers

**Claiming studies (134).** Studies with at least one claim record for F01–F10. Claim strength is implicit, explicit or strong.

**Study-level category.** Taken over all specific claim records of a study:
- **43** have at least one directly aligned record;
- **42** have a partial-proxy record but no directly aligned record;
- **49** have neither.

**Claim-level categories (347).**

| Category | Records |
|---|---|
| Directly aligned | 66 |
| Partial proxy | 111 |
| Construct-mismatched | 59 |
| No empirical evaluation | 111 |

The 6 measurements without a claim are excluded (`Not applicable`).

**Localization- and rationale-based grounding.** F01 claim records with subtype `LOCALIZATION_EVIDENCE` (82; 56 directly aligned) or `RATIONALE_EVIDENCE` (76; 0 directly aligned). One further F01 claim record concerns cited external evidence.

**Explanation–Decision Faithfulness.** All F02 claim records, both subtypes: 51, of which 0 are directly aligned.

**Verdict shift (272 of 322).** Studies with `YES` on at least one of the six verdict-level shift flags.

**Explanation or evidence robustness (20 of 121).** The denominator is the 121 studies whose `explanation_component_present` is `YES_SYSTEM_OUTPUT`. The numerator counts those whose F10 state is in-construct: 18 claimed and evaluated in-construct, plus 2 measured, not claimed.
- **18 versus 20.** Table 5 counts claim records only, so it reports 18 F10 studies with an in-construct claim record. The 20 adds the two studies in the state "measured, not claimed".
- **121 and 272.** Do not read 121 as a subset of 272.

**Included reports (323).** 322 studies plus one documented second archival report (DFM-0237, recorded in the `notes` field of `PHASE4D2_INCLUDED_STUDIES.csv`). This equals PRISMA count C50.

**Ambiguous faithfulness terminology (8).** F02 claim records whose `term_collision_status` is `AMBIGUOUS_TERMINOLOGY` or `POTENTIAL_CONSTRUCT_COLLISION`.

**State-based study counts in S7.** Some study counts in S7 are based on property states, not on claim records:
- `ANY_FAMILY_STATE_CLAIMED`: a study has at least one of the ten properties in a claimed state (claimed without in-construct evaluation, claimed and evaluated in-construct, or independently verified);
- `ANY_FAMILY_IN_CONSTRUCT_MEASURED`: a study has at least one property in an in-construct state (measured, not claimed; claimed and evaluated in-construct; or independently verified).

The S7.5 year profile therefore counts 86 studies with an in-construct evaluation, whereas Table 5 counts 85 claiming studies with an in-construct claim record. The difference is one study (DFM-0021), whose only in-construct measurement has no claim.

## 6. Figure annotations

The figure code reproduces the V3 figures. Some annotations and axis limits are fixed text from those figures, for example "of 322" and "All 20 explanation-robustness studies are also among the 272". If the records are re-coded, the figure data are recomputed, but these labels must be updated by hand.

## 7. Tested environments

The release was executed from fresh extractions of the release archives on Windows 11:

| Python | matplotlib | Command | Checks | Result |
|---|---|---|---|---|
| 3.8.2 | 3.7.5 | `python run_analysis.py` | 1,227 | All pass. The regenerated figure PNGs were byte-identical to the V3 figure files. |
| 3.12.5 (fresh virtual environment from `requirements.txt`; `constraints-tested.txt`) | 3.7.5 | `python run_analysis.py` | 1,227 | All pass. The figures were pixel-identical to the V3 figures. |
| 3.14.10 | not installed | `python run_analysis.py` | 1,215 | All pass. Figures were skipped and reported. |
| 3.8.2 (run from another working directory) | not used | `--no-figures` | 1,215 | All pass. |

A fault-injection test changed one localization-grounding claim record from directly aligned to partial proxy. The script then reported 15 failed checks and exited with status 1.
