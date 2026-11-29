# Map from the Supplementary Material to this repository

The Supplementary Material (version 3) cites 32 machine-readable companion files by section, for example `S10_2_data/PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`. Each is included here under the same file name. The SHA-256 values in `SUPPLEMENT_V3_DATA_MANIFEST.csv` match 30 of them byte for byte. Two carry public-copy redactions, described in `docs/LICENSING_STATUS.md` and recorded in `docs/SOURCE_TO_RELEASE_INVENTORY.csv`: `PHASE4D2_SEARCH_STRATEGIES.csv` and `NOVELTY_AUDIT_REPORT.md`.

Frozen documents refer to project-internal paths, for example `searches/phase3/...`, `05_decisions.md` or palette documents in figure-code docstrings. These paths are not part of the release; they are kept unchanged as provenance.

| Supplement folder | Content | Repository folder |
|---|---|---|
| `S1_protocol/` | Working protocol (v0.2, not registered) and dated amendments | `methodology/protocol/` |
| `S2_searches/` | Complete search strategies (Markdown and CSV), other-methods lookups | `methodology/search_strategies/` |
| `S3_prisma/` | PRISMA 2020 counts, flow diagram (TeX and PDF), full-text exclusions by reason, studies excluded with reasons, reports not retrieved, PRISMA checklists | `data/prisma/` |
| `S5_codebook/` | Codebook of record v1.1, adjudication addendum v0.3, publication codebook (Markdown and CSV) | `codebook/` |
| `S7_tables/` | Supplementary descriptive tables (long format) | `results/supplementary_tables/` |
| `S8_sensitivity/` | Sensitivity analysis | `results/sensitivity/` |
| `S9_prior_reviews/` | Prior-review comparison and matrix | `data/prior_reviews/` |
| `S10_1_included_studies/` | The 322 included studies; studies cited in the main text | `data/included_studies/` |
| `S10_2_data/` | Data dictionary | `codebook/` |
| `S10_2_data/` | Study–property evidence records, study–property states, study-level coded fields | `data/coded/` |
| `S11_construct_provenance/` | Trust-property construct provenance | `data/construct_provenance/` |
| `S12_novelty/` | Novelty audit report and search log | `methodology/novelty_audit/` |
| `S14_source_verification/` | Full-text verification of cited claims (verbatim excerpts removed) | `methodology/source_verification/` |

## Files not in the Supplementary Material data package

| File | Content |
|---|---|
| `data/coded/PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv` | Coded fields of the 707 property records, as internal codes |
| `data/coded/PUBLIC_V1_EVIDENCE_LINKAGE.csv` | The 713 evidence links |
| `data/coded/PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv` | Study-level fields used in S7 that are not in `V3_STUDY_LEVEL_CODED_FIELDS.csv` |
| `codebook/PHASE3_FINAL_ANALYTIC_INSTRUMENT_v1.2.md` | Final analytical ruleset: codebook v1.1, addendum v0.3 and the vocabulary harmonizations |
| `codebook/PHASE3_FINAL_CONTROLLED_VOCABULARIES_v1.2.csv` | Every controlled-vocabulary value with its definition |
| `codebook/PHASE4B_PUBLICATION_LABEL_MAP.csv` | Map from internal codes to the publication labels used in the manuscript |
| `codebook/PUBLIC_V1_DATA_DICTIONARY_ADDENDUM.md` | Dictionary of the files above |
| `results/reference_frozen/` | Frozen project outputs (figure data, table data, study partition, plotted-value ledger) used as comparison targets |
| `validation/acceptance_targets.json` | Frozen headline values used as acceptance targets |
| `docs/` (except `SUPPLEMENT_V3_DATA_MANIFEST.csv`), `README.md`, `CITATION.cff` | Release documentation |
| `analysis/`, `validation/verify.py`, `visualization/`, `run_analysis.py`, `requirements.txt`, `constraints-tested.txt` | Code (full release only) |

`docs/SOURCE_TO_RELEASE_INVENTORY.csv` records the provenance of every file:
- the project record it was copied from;
- the SHA-256 of the source and the release copy;
- any change made.
