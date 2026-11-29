# From Claim to Measurement: A Systematic Audit of Trust-Property Evaluation in Foundation-Model Deepfake Forensics

**Data and reproducibility materials, release 1.0.0**

This repository holds the analytical dataset, codebook, methodological records and analysis code of a systematic review. The review is reported in the manuscript of the same title, prepared for *IEEE Access*. The manuscript has not been peer reviewed or published, and no DOI has been assigned to it.

## Authors

1. Syed Mohammed Farhan
2. Ravi Prasad
3. Souhail Chakkour
4. Sujan Kumar Reddy Challa
5. Sravan Yella
6. Charan Gudla

**Corresponding author:** Syed Mohammed Farhan, Mississippi State University (sm3955@msstate.edu)

## Scope

Foundation-model deepfake detectors increasingly return more than a verdict. They mark manipulated regions, write natural-language rationales, retrieve evidence and report confidence. Each such output invites a claim about a trust property, for example that a rationale reflects the evidence the system used. The review asks whether published evaluations measure the trust properties their authors claim.

**Corpus.** 322 primary studies published in peer-reviewed archival venues from 1 January 2023 to 10 September 2026. Peer-review status was assessed under the review's eligibility criteria. The studies come from 323 included reports; one study (DFM-0237) has two archival reports.

| Identification arm | Studies |
|---|---|
| Database searches (Scopus, plus supplemental IEEE Xplore, ACM Digital Library, ScienceDirect and SpringerLink searches) | 254 |
| Other methods (PRISMA 2020) | 68 |

**Audit unit.** Each claim about one of ten specific trust properties is paired with the evaluation procedure offered for it. The resulting claim record is classified by what the procedure actually measures.

## Analytical units

| Unit | Definition | N |
|---|---|---|
| Study (U1) | One included primary study, identified by `DFM_ID` | 322 |
| Property record (U2) | One study × property × evaluation-procedure record | 707 |
| … specific trust properties | Records for properties F01–F10 | 353 |
| … … claim records | Specific records containing a claim | 347 |
| … … measurements without a claim | Specific records with no claim | 6 |
| … non-specific trust claims | Records for N1–N4 (generic explanation quality, generic trustworthiness, verdict robustness framed as trust, threshold or score "calibration") | 354 |
| Evidence link (U3) | One record-level evidence link: 707 primary links plus 6 links recording merged source records | 713 |
| Study–property cell (U4) | One study × one specific trust property | 3,220 |

Counts in different units are never combined in one ratio.

## Classification framework

**Ten specific trust properties.**

| Code | Property |
|---|---|
| F01 | Evidence Grounding (localization-based, rationale-based; one record concerns cited external evidence) |
| F02 | Explanation–Decision Faithfulness |
| F03 | Unsupported Explanatory Content |
| F04 | Predictive Uncertainty |
| F05 | Probability Calibration |
| F06 | Abstention and Selective Prediction |
| F07 | External Verification |
| F08 | Retrieval- and Tool-Supported Evidence Use |
| F09 | Human Auditability and Escalation |
| F10 | Explanation and Evidence Robustness Under Shift |

**Property-state ladder.** Each study–property cell holds one of seven states:
- not present;
- mentioned only;
- implemented, not claimed;
- claimed, without in-construct evaluation;
- measured, not claimed;
- claimed and evaluated in-construct;
- independently verified.

**Measurement-validity categories.** Each claim record receives one of four categories:

| Category | The evaluation measures |
|---|---|
| Directly aligned | The claimed property, on the claimed output, against an appropriate reference standard, at the claim's scope |
| Partial proxy | A relevant but incomplete or indirect aspect of the property |
| Construct-mismatched | A different construct or a different output |
| No empirical evaluation | Nothing: there is no linked procedure, or only qualitative examples |

"In-construct" means directly aligned or partial proxy.

**Study-level category.** Each claiming study is placed in one of three groups:
- at least one directly aligned evaluation;
- partial proxy at best;
- no in-construct evaluation.

The full definitions and decision rules are in `codebook/`.

## How the records were produced

Searches, title-and-abstract and full-text screening, data extraction and coding were performed by large language model agents (Anthropic Claude models operated through Claude Code). They worked under the protocol, eligibility criteria, codebook and decision rules adopted by the authors. These rules were first drafted by the agents (Supplementary Material S6.1).

- **Searches.** As recorded in `methodology/search_strategies/`, the agents operated the native database interfaces, in database sessions signed in through institutional or personal accounts of the research team. These records also give the access context of each session.
- **Review and adjudication.** Isolated second-pass review and rule-based adjudication were also performed by agents.

The manuscript (Section III-F and the Acknowledgment) and Supplementary Material S6 describe the workflow, the models and the stages in detail.

**Verification status.**
- Every coded record is marked `NOT_HUMAN_VERIFIED`, either in its own `human_verification_status` column or, for the study-level files, in `PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv` (joined on `DFM_ID`).
- No inter-rater reliability statistic is reported.
- Coding confidence labels are coder-assigned, not statistical uncertainty: `HIGH` / `MEDIUM` / `LOW`, lowercase in `PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`. Study-level confidence is `HIGH` or `MEDIUM`.

The analysis code (`analysis/`, `validation/`, `run_analysis.py`) and the release documentation were prepared with the assistance of an AI system (Claude, Anthropic) under the authors' direction. The figure code in `visualization/` is the archived figure code of the manuscript.

## Repository structure

```
deepfake-forensics-measurement-audit/
├── README.md
├── CITATION.cff
├── MANIFEST.sha256                 SHA-256 of every file in the release
├── .gitattributes                  keeps file bytes unchanged in Git (manifest hashes stay valid)
├── .gitignore
├── requirements.txt                optional dependency (figures only)
├── constraints-tested.txt          full package versions of the tested figure environment
├── run_analysis.py                 single entry point
├── data/
│   ├── included_studies/           bibliographic metadata of the 322 studies; studies cited in the main text
│   ├── coded/                      study-level fields, study-property states, property/claim records, evidence links
│   ├── prisma/                     PRISMA 2020 counts, flow diagram, exclusions, not-retrieved reports, checklists
│   ├── prior_reviews/              comparison with prior reviews
│   └── construct_provenance/       sources and measurement means for each trust property
├── codebook/                       codebook of record (v1.1), adjudication addendum (v0.3), instrument v1.2,
│                                   controlled vocabularies, data dictionaries, publication label map
├── methodology/
│   ├── protocol/                   working protocol and dated amendments
│   ├── search_strategies/          exact search strings and other-methods lookups
│   ├── novelty_audit/              search for competing reviews
│   └── source_verification/        full-text verification of cited claims (no excerpts)
├── analysis/                       recomputation of the results from data/ (standard library only)
├── validation/                     acceptance targets and comparison with the frozen values
├── visualization/                  figure code of the manuscript (matplotlib)
├── results/
│   ├── supplementary_tables/       Supplementary S7 tables (frozen)
│   ├── sensitivity/                Supplementary S8 sensitivity analysis (frozen)
│   └── reference_frozen/           frozen figure data, table data, study partition and plotted-value ledger
└── docs/                           reproducibility scope, supplement file map, provenance, licensing status
```

`results/generated/` is created by `run_analysis.py` and is not part of the release.

## Data files

| File | Unit | Rows | Content |
|---|---|---|---|
| `data/included_studies/PHASE4D2_INCLUDED_STUDIES.csv` | study | 322 | authors, year, title, venue, identifiers, bibliographic verification status |
| `data/included_studies/V3_MAIN_TEXT_CITED_STUDIES.csv` | study | 66 | studies cited in the manuscript body, with citation keys |
| `data/coded/V3_STUDY_LEVEL_CODED_FIELDS.csv` | study | 322 | arm, year, study type, foundation-model family, mechanism, role and adaptation, modality, task, system components, verdict-level shift flags, human involvement |
| `data/coded/PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv` | study | 322 | evaluation setting, external evidence source, study-level coding confidence and verification status, auxiliary foundation-model use (presence) |
| `data/coded/PHASE4D2_STUDY_PROPERTY_STATES.csv` | study × property | 322 × 10 | property state of every study for each specific trust property |
| `data/coded/PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv` | property record | 707 | publication-labelled record: claim, output, evaluation procedure, measurement target, measurement-validity category, reference standard, shift, substitution pattern, validity threats, coding confidence, written rationale |
| `data/coded/PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv` | property record | 707 | the same records with their internal controlled-vocabulary codes (31 fields) |
| `data/coded/PUBLIC_V1_EVIDENCE_LINKAGE.csv` | evidence link | 713 | link identifiers, record identifiers, evidence locations (section, table, page), evaluation procedure, shared-procedure and evidence-family fields, independent-evidence weight |

**The three `PUBLIC_V1_*` files** are column subsets of the frozen analytical dataset. They were added in this release so that the reported numbers can be recomputed. One field, `auxiliary_fm_use_present`, is a presence flag derived from a free-text field that is not released.

**All other files** are copies of the frozen project records. `docs/SOURCE_TO_RELEASE_INVENTORY.csv` gives the source and both SHA-256 values for every file, and records every change:
- the redactions in two supplementary files;
- one metadata field of the plotted-value ledger;
- the adapted figure code;
- the files written for the release.

**The Supplementary Material data package.** Its 32 files are listed with their submitted SHA-256 values in `docs/SUPPLEMENT_V3_DATA_MANIFEST.csv`. Thirty are byte-identical here. Two carry public-copy redactions: `methodology/search_strategies/PHASE4D2_SEARCH_STRATEGIES.csv` and `methodology/novelty_audit/NOVELTY_AUDIT_REPORT.md`.

**Field definitions:**
- `codebook/PHASE4D2_DATA_DICTIONARY.md` (the publication-labelled files);
- `codebook/PUBLIC_V1_DATA_DICTIONARY_ADDENDUM.md` (the added files, the study-level coded fields, the included-studies file, and notes on the frozen dictionary);
- `codebook/PHASE3_FINAL_CONTROLLED_VOCABULARIES_v1.2.csv` (every code value).

The map from Supplementary Material sections to repository paths is in `docs/SUPPLEMENT_FILE_MAP.md`. Frozen documents sometimes refer to project-internal paths (for example `searches/phase3/...`) that are not part of the release. They are kept unchanged as provenance.

## Installation

**Python.**
- **Numerical reproduction:** Python 3.8 or later, standard library only. Tested with 3.8, 3.12 and 3.14.
- **Figure regeneration:** Python 3.8–3.12, because the pinned matplotlib 3.7.5 provides wheels only for those versions. Tested with 3.8 and 3.12.

Set up the figure environment with:

```
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

`constraints-tested.txt` lists every package version of the tested Python 3.12 figure environment. Install with `pip install -r requirements.txt -c constraints-tested.txt` to reproduce it exactly.

No GPU, network access, API key or paid service is used.

## Reproducing the analysis

From the repository root:

```
python run_analysis.py                # recompute, regenerate figures, verify
python run_analysis.py --no-figures   # numerical reproduction only (no matplotlib needed)
```

**The script:**
1. loads the released records;
2. recomputes:
   - the headline counts;
   - Tables 3, 5 and 6;
   - the data behind Figures 3 to 6;
   - the Supplementary S7 tables and the S8 sensitivity analysis;
   - the PRISMA arithmetic and the other numbers stated in the manuscript text that the released records determine;
3. regenerates Figures 2 to 6;
4. compares every value with the frozen values.

It exits with status 0 only if every comparison passes. If matplotlib is not installed, the figures are skipped without error. `VERIFICATION_SUMMARY.md` then reports the skip, and 1,215 rather than 1,227 checks run.

**Expected outputs** (`results/generated/`):

| Output | Content |
|---|---|
| `VERIFICATION_SUMMARY.md`, `verification_summary.json`, `verification_results.csv` | Per-check results and the input SHA-256 values. Expected: 1,227 checks with figures (1,215 without), 0 failed. |
| `headline_counts.json` | Recomputed headline counts. Expected: 322, 254, 68, 323, 3,220, 707, 713, 347, 6, 354, 134 = 43 + 42 + 49, 66 / 111 / 59 / 111, 56 of 82, 0 of 76, 0 of 51, 272 of 322, 20 of 121; the frozen values are in `validation/acceptance_targets.json`. |
| `table3_corpus_characteristics.csv`, `table5_claims_and_evidence_profile.csv`, `table6_measurement_substitutions.csv` | Manuscript Tables 3, 5 and 6 |
| `figure_data/` | Data behind manuscript Figs. 3 to 6 |
| `figures/` | Figs. 2 to 6 as PDF and PNG, with a ledger of every plotted value and text string |
| `supplement_S7_tables_recomputed.csv`, `supplement_S8_sensitivity_recomputed.csv` | The supplementary tables and sensitivity analysis |
| `prisma_accounting_checks.csv`, `record_consistency_checks.csv`, `study_partition_134.csv`, `manuscript_text_numbers.json` | Supporting checks |

**Archive numbering and manuscript numbering.** The frozen files in `results/reference_frozen/` keep their archive numbering. The files generated in `results/generated/` use manuscript numbers.

| Archive file | Manuscript |
|---|---|
| `FIG01_AUDIT_CHAIN` | Fig. 2 |
| `FIG02_PROPERTY_STATES` | Fig. 3 |
| `FIG03_CLAIM_TO_EVALUATION` | Fig. 4 |
| `FIG04_MEASUREMENT_VALIDITY` | Fig. 5 |
| `FIG05_SHIFT_ROBUSTNESS` | Fig. 6 |
| `TABLE02_CORPUS_LANDSCAPE` | Table 3 |
| `TABLE03_CLAIM_EVALUATION_PROFILE` | Table 5 |
| `TABLE04_MEASUREMENT_SUBSTITUTIONS` | Table 6 |

Manuscript Fig. 1 (the PRISMA flow diagram) is a re-typeset version, with the same counts, of `data/prisma/PHASE4D2_PRISMA_FLOW.tex` and its rendered PDF. Rendered figure files can differ slightly between platforms when fonts differ. The verification therefore compares the plotted values and text strings, not pixels.

## Reproducibility scope and limitations

**What is reproduced.** Downstream numerical reproduction. The headline counts, the numerical tables (Tables 3, 5 and 6), the figure values, the supplementary tables and the sensitivity results are recomputed from the released coded records. `docs/REPRODUCIBILITY_SCOPE.md` lists what is covered and what is not. For example, Table 4 is not checked cell by cell, and the process counts of Section III-F (calibration, quality control, first-pass records) depend on records that are not released.

**What is not reproduced.** This release does not reproduce the process that produced those records:
- the database searches;
- screening and eligibility decisions;
- data extraction;
- coding and adjudication.

Those steps were performed by language-model agents on full texts that cannot be redistributed. The prompts and agent instructions are not part of the release. Re-running the agents would not be expected to produce identical records.

The released records allow the classifications to be inspected, re-coded or contested study by study. Agreement between the recomputed and frozen values shows that the reported numbers follow from the released records. It does not independently validate the classifications themselves.

**Other limitations.**
- **Protocol.** The working protocol (v0.2) was not prospectively registered. Amendments are listed with dates in `methodology/protocol/PHASE4D2_PROTOCOL_AMENDMENTS.csv`.
- **Bibliographic verification.** Bibliographic metadata were checked against an online record for 83 studies (78 complete, 5 partial). For 238 studies they come from the project's own records without that check, and one record is unresolved. See `bibliographic_status` in `PHASE4D2_INCLUDED_STUDIES.csv`.
- **First-pass coding.** The first-pass coding records (755 records) and the reconciliation 755 → 707 are documented in the Supplementary Material, but are not released. They are not needed for the reported results.
- **Spelling.** Property labels in the frozen data files use British spelling ("localisation"); the manuscript uses "localization".

## What is included and what is not

**Included free text.** The coded records contain short descriptions written during coding, and some short verbatim quotations from the studies, used to identify claims and evidence locations:
- in `evidence_location` of `PUBLIC_V1_EVIDENCE_LINKAGE.csv`;
- in `notes` of `PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`.

These quotations are up to about 23 words each.

**Not included:**
- full texts of the included or excluded studies, extracted text, and longer passages from them;
- the frozen verbatim-claim field (`paper_claim_text_or_concise_paraphrase`), coder identifiers, coding rounds and coder notes;
- native exports from bibliographic databases (only identifiers and titles derived from them are kept);
- prompts, agent instructions, session logs and internal working files;
- the manuscript source and the cover letter.

## Licence

Original executable software is licensed under MIT (`LICENSE-CODE`); original analytical data and documentation are licensed under CC BY 4.0 (`LICENSE-DATA`), to the extent of the rights held by the licensors. Third-party bibliographic metadata, quotations and other separately governed materials are excluded from these grants. See `LICENSE.md` for scope and `docs/LICENSING_STATUS.md` for redistribution status. Public release is pending clearance of third-party material.

## Reporting errors

Please report errors, or contest a classification, through the repository's issue tracker or by e-mail to the corresponding author. Give the `DFM_ID` and `property_row_id` concerned. Corrections will be issued as new versioned releases; released versions are not rewritten.

## How to cite

Please cite these materials using the metadata in `CITATION.cff`. Once the manuscript is published, please cite it together with these materials; its citation and DOI will be added here.

> Farhan, S. M., Prasad, R., Chakkour, S., Challa, S. K. R., Yella, S., and Gudla, C. *From Claim to Measurement: A Systematic Audit of Trust-Property Evaluation in Foundation-Model Deepfake Forensics. Data and reproducibility materials*, version 1.0.0, 2026. https://github.com/FarhanSyed23/deepfake-forensics-measurement-audit

## Contact

Syed Mohammed Farhan, Mississippi State University, sm3955@msstate.edu
