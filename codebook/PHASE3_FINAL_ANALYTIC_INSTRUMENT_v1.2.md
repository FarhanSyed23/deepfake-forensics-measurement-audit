# PHASE 3 FINAL ANALYTIC INSTRUMENT — v1.2 (final analytical adjudication ruleset; metadata package)

**Version:** v1.2 (2026-09-18). Produced by Phase 3B-3 (`searches/phase3/phase3b3_final_analytic_freeze/`) on the author's instruction; integration logged as **D-20260918-04**.
**Governance:** AI-generated. Every rule and record is **NOT_HUMAN_VERIFIED** (`PHASE3_GOVERNANCE_ADDENDUM.md`).

## 1. What v1.2 is — and is not

| | Instrument | Role |
|---|---|---|
| **FIRST-PASS INSTRUMENT** | `PHASE3_FINAL_CODING_CODEBOOK_v1.1.md` + `PHASE3_CONTROLLED_VOCABULARIES_v1.1.csv` + `scripts/p3b_validate_review_v1_1.py` (D-20260913-01) | The instrument under which every Phase 3B-1 first-pass record was coded. **Unchanged** (sha256 `eb2daaf3cfaa20b309ec1b3cbf6e29c4cbcfa7edacefe42f2edb7a7e51443431`). |
| **FINAL ANALYTICAL ADJUDICATION RULESET (v1.2)** | codebook v1.1 **+** `PHASE3B_ADJUDICATION_ADDENDUM_v0.3.md` (FINAL Phase 3B adjudication addendum: v0.1 + v0.2 + AR-X1-13; sha256 `3df7c695d770256693edf02bace0548611c3ac0548da156584f7bd3a83f12fa9`) **+** the approved controlled-vocabulary / schema harmonisations below (`PHASE3_FINAL_CONTROLLED_VOCABULARIES_v1.2.csv`) | The ruleset under which the frozen final analytical layer (`phase3b3_final_analytic_freeze/final/`) was integrated. |

- v1.2 does **not** rewrite codebook v1.1. v1.1 text is incorporated by reference and keeps its section numbering.
- **v1.2 is not applied retroactively to first-pass coding.** No first-pass record is claimed to have been coded under v1.2. The first-pass files remain immutable. The final layer is a separate, provenance-preserving layer.
- **Precedence (unchanged):** explicit v1.1 text > addendum v0.3 > reviewer judgement.

## 2. Components

1. **Codebook v1.1** (D-20260913-01): conceptual definitions, families, state ladder, schema, H.1–H.7, I.1, J, K, L, M.
2. **Addendum v0.3** (FINAL): AR-X1-01..10 and AR-X2 / AR-X3 (D-20260918-01); AR-X1-11, AR-X1-12, AR-X4, AR-X5, AR-X6 in the narrow role-based reading (D-20260918-02); AR-X1-13 (D-20260918-03).
3. **Approved controlled-vocabulary / schema harmonisations** (Phase 3B-3; schema-only unless marked):
   - `construct_gap_pattern` **TASK_PERFORMANCE_AS_EXPLANATION_QUALITY** (AR-X2) is a controlled value.
   - `target_output` **ATTRIBUTION_MAP** (AR-X3) replaces the v1.1 G convention "OTHER_SPECIFY: attribution map". The residual non-map part of a compound token stays OTHER_SPECIFY. Predicted masks / boxes stay LOCALIZATION_OUTPUT.
   - **J weight rule, clarified by the author (D-20260918-04):** k = the number of RETAINED FINAL ANALYTICAL study-level evidence uses that actually depend on the same shared evidence unit. Weight = 1/k for each such use; 1 otherwise. k is not the number of papers in a family.
   - **Final row IDs:** Retained first-pass rows keep their first-pass ID <DFM>-<Fxx|Nx>-<nn>. Rows whose FAMILY changed by adjudication get <DFM>-<new family>-C<nn> (C = converted; nn numbered per study and new family in first-pass row-ID order); the source first-pass ID is kept in the provenance crosswalk. Rows added by an adjudication layer keep the ID proposed by that layer, <DFM>-<family>-P<nn> (P = proposed by adjudication). Removed rows have no final ID.
   - **Final layer:** `SHARED_STATUS_PENDING_FAMILY_REVIEW` is not allowed, and "OTHER_SPECIFY: attribution map" variants are retired.
   - **Final record status:** `FINAL_ANALYTIC_FROZEN` (final manifest only).
   - **Final file set:**
     - `PHASE3_FINAL_STUDY_LEVEL.csv`, `PHASE3_FINAL_PROPERTY_LEVEL.csv` (v1.1 field lists unchanged);
     - `PHASE3_FINAL_PROPERTY_STATE_MATRIX.csv`;
     - `PHASE3_FINAL_EVIDENCE_LINKAGE.csv` (row-level links, incl. B.4 merged-evidence links);
     - `PHASE3_FINAL_EVIDENCE_FAMILY_WEIGHTS.csv`;
     - `PHASE3_FINAL_PROVENANCE_CROSSWALK.csv`;
     - `PHASE3_FINAL_CODING_STATUS_MANIFEST.csv`.
4. **Final validator:** `phase3b3_final_analytic_freeze/scripts/p3b3_validate_final.py`. It applies the v1.1 per-record rules (H.4, V11-01..11) to the final layer, plus the final-layer rules (FV-xx). The v1.1 validator is unchanged.

## 3. Property states in the final layer

- States are recomputed from scratch from the final rows (Part E ladder).
- A family with no final row takes:
  - the latest adjudicated non-row target; or
  - the first-pass non-row state, if the first pass had no row either.
- Every changed non-row state passed a MENTIONED_ONLY / IMPLEMENTED re-check (`validation/PHASE3B3_MENTIONED_ONLY_RECHECK.csv`). The re-check applies:
  - A.3 ("statements about other systems" are mentions);
  - v0.1 property-state guidance (an INSTRUMENT map with no qualifying proposition does not by itself raise ps_F01 / ps_F02);
  - AR-X1-13 (f) (a reading key is not an A.3 mention context).
- State tokens are exactly the seven v1.1 values. No new state token is introduced.

## 4. Traceability

Every difference from v1.1 is listed in `phase3b3_final_analytic_freeze/validation/PHASE3B3_INSTRUMENT_CHANGELOG.csv`. Each traces to one of:
- D-20260913-01 / D-20260918-01 / -02 / -03 / -04; or
- a schema-only Phase 3B-3 harmonisation.

The mechanical check is in `phase3b3_final_analytic_freeze/provenance/PHASE3B3_V12_TRACEABILITY_CHECK.json`.

*AI-generated; NOT_HUMAN_VERIFIED. Codebook v1.1 is unchanged. First-pass records were coded under v1.1 only.*
