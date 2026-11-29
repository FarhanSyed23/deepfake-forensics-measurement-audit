# Data dictionary addendum (public release V1)

`PHASE4D2_DATA_DICTIONARY.md` describes the files of the Supplementary Material data package. This addendum covers what that dictionary does not:
- the three files added for the public release, which are column subsets of the frozen analytical dataset (Revision 1, instrument v1.2) with values copied unchanged, except one derived presence flag described below;
- the study-level coded fields;
- the included-studies file;
- notes on the frozen dictionary.

- **Internal codes.** All values are internal controlled-vocabulary codes. Their definitions are in `PHASE3_FINAL_CONTROLLED_VOCABULARIES_v1.2.csv`; codebook sections are cited in `PHASE3_FINAL_CODING_CODEBOOK_v1.1.md`. Vocabulary keys mostly equal column names, with three exceptions:
  - subtypes are keyed per family, e.g. `property_subtype[F01_EVIDENCE_GROUNDING]`;
  - the record-level overlap status is keyed `evidence_overlap_status_row`;
  - `NOT_REPORTED`, `UNCLEAR` and `NOT_APPLICABLE` are listed under `UNIVERSAL_MISSING_CODES`.
- **Multi-valued fields.** Values are separated by `; `.
- **`OTHER_SPECIFY` entries.** These carry a short description written by the coder. They are not quotations from the study. A description may itself contain `;`.
- **Verification status.** Every record in these files has `human_verification_status = NOT_HUMAN_VERIFIED`.

## `data/coded/PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv`

707 rows, one per final property record. It joins to `PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv` on `property_row_id = property_record_id`, and to the study files on `DFM_ID`.

| Field | Content |
|---|---|
| `DFM_ID` | Study identifier |
| `property_row_id` | Final property-record identifier: `<DFM_ID>-<short family code>-<nn>`, e.g. `DFM-0008-F01-01`, `DFM-0001-N2-01`. A `C` before the number marks a record converted between families by adjudication; a `P` marks a record proposed by adjudication. |
| `trust_property_family` | Full internal token, e.g. `F01_EVIDENCE_GROUNDING`, `N2_GENERIC_TRUSTWORTHINESS_RELIABILITY`. The prefix `F01`–`F10` marks the specific trust properties; `N1`–`N4` marks the non-specific trust claims. |
| `property_subtype` | Subtype within the family, e.g. `LOCALIZATION_EVIDENCE`, `RATIONALE_EVIDENCE`, `CITED_EXTERNAL_EVIDENCE` (F01); `DECISION_FAITHFULNESS`, `RATIONALE_VERDICT_CONSISTENCY` (F02) |
| `target_output` | System output that carries the property |
| `claim_subject` | Whose output the claim concerns: own system, evaluated third-party systems, benchmark construct, none |
| `claim_strength` | `NO_CLAIM`, `IMPLICIT_PROPERTY_CLAIM`, `EXPLICIT_PROPERTY_CLAIM`, `STRONG_TRUSTWORTHINESS_CLAIM`. Claim records are those with implicit or stronger claims. |
| `claim_polarity` | `POSITIVE`, `NEGATIVE_DEFICIT`, `NONE` |
| `state_ladder_level` | `CLAIMED` (claim not measured in-construct) or `EVALUATED` (in-construct measurement, including measurements without a claim). No record is `INDEPENDENTLY_VERIFIED`. |
| `evaluation_procedure` | Evaluation procedure linked to the claim |
| `reference_standard` | Reference the output was compared with |
| `procedure_validation_status` | Validation of the procedure: standard metric, direct human judgement, validated against humans, human comparison without an agreement statistic, none, not applicable (full list in the controlled vocabularies) |
| `actual_measurement_target` | What the reported number actually tracks (`AMTnn_*` codes) |
| `evaluation_scope` | Breadth of the evaluation (single benchmark, multiple benchmarks, case examples, ...) |
| `shift_condition` | Distribution shift under which this property was evaluated |
| `external_verification_present`, `human_evaluation_present`, `ablation_present`, `counterfactual_present`, `causal_intervention_present` | Procedure features (`YES` / `NO` / `UNCLEAR`) |
| `claim_evidence_link` | Strength of the link between the claim and the evidence offered |
| `term_collision_status` | Whether the study's term for the property collides with another construct |
| `measurement_validity_alignment` | `ALIGNED` (directly aligned), `PARTIAL_PROXY`, `MISMATCHED` (construct-mismatched), `NOT_EVALUATED` (no empirical evaluation), `N/A` (measurement without a claim) |
| `construct_gap_pattern` | Substitution pattern: what was measured in place of the claimed property |
| `validity_threat_flags` | Validity threats, recorded separately from the category |
| `shared_procedure_group` | Group of records evaluated by one shared procedure within a study (`SPG-nn`) |
| `evidence_family_id`, `evidence_overlap_status`, `independent_evidence_weight` | Shared-evidence linkage across related studies. All weights are 1, so raw and weighted counts coincide. |
| `coding_confidence` | `HIGH` / `MEDIUM` / `LOW`: coder-assigned, not statistical uncertainty |
| `human_verification_status` | Always `NOT_HUMAN_VERIFIED` |

**Omitted from the frozen table:**
- verbatim paper terms and claim quotations;
- free-text descriptions of the construct, mechanism, inputs, outputs, metrics, reported results, baselines and limitations;
- free-text notes on the measurement target and rationale (their publication versions are `measurement_target_short` and `notes` in `PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`);
- coder identifiers, rounds, dates and notes.

## `data/coded/PUBLIC_V1_EVIDENCE_LINKAGE.csv`

713 rows, one per evidence link: all 14 columns of the frozen evidence-linkage table.

| Field | Content |
|---|---|
| `evidence_link_id` | Link identifier |
| `DFM_ID` | Study identifier |
| `final_property_row_id` | Property record the link supports; joins to `property_row_id` |
| `link_role` | `PRIMARY_ROW_EVIDENCE` (one per property record, 707). The 6 further links record first-pass F10 records merged or rescoped into F01 localization records under codebook rule B.4 and adjudication rule AR-X6 of addendum v0.3: `MERGED_FROM_ROW (B.4, AR-X6)` (4) and `RESCOPED_PART_MERGED_FROM_ROW (B.4, AR-X6)` (2). |
| `source_row_id` | First-pass record from which the link was carried; `NONE (added)` for records added by adjudication |
| `evidence_location` | Where the evidence is in the study (section, table, figure, page) |
| `claim_evidence_link`, `evaluation_procedure`, `shared_procedure_group` | As in the property-level file |
| `evidence_family_id`, `evidence_overlap_status`, `shared_evidence_unit_id`, `independent_evidence_weight` | Shared-evidence linkage. All weights are 1. |
| `human_verification_status` | Always `NOT_HUMAN_VERIFIED` |

## `data/coded/PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv`

322 rows, one per study. It joins to `V3_STUDY_LEVEL_CODED_FIELDS.csv` on `DFM_ID`. It contains coded study-level fields used in Supplementary S7 that are not in `V3_STUDY_LEVEL_CODED_FIELDS.csv`.

| Field | Content |
|---|---|
| `evaluation_setting` | Evaluation settings used, e.g. in-distribution, held-out shift protocol, zero-shot, benchmark of existing models, human-subject evaluation, in-the-wild |
| `external_evidence_source_present` | Whether the system consults an evidence source external to the input at inference (`YES` / `NO`) |
| `coding_confidence` | Study-level coding confidence (`HIGH` / `MEDIUM`) |
| `human_verification_status` | Always `NOT_HUMAN_VERIFIED` |
| `auxiliary_fm_use_present` | Derived in this release from the free-text field `auxiliary_fm_uses`, which is not released. `NO` if that field is empty or begins with `NONE`; `YES` otherwise. This is the presence rule of the frozen Phase 3C analysis (Supplementary S7.4). |

## `data/coded/V3_STUDY_LEVEL_CODED_FIELDS.csv`

322 rows, one per study: 30 coded columns of the frozen study-level table. The values are internal codes defined in `PHASE3_FINAL_CONTROLLED_VOCABULARIES_v1.2.csv`. Multi-valued fields are separated by `; `.

| Field | Content |
|---|---|
| `DFM_ID`, `year` | Study identifier; publication year. 2026 is a partial year, up to 10 September 2026. |
| `source_arm` | PRISMA identification arm: `DATABASE_SEARCH` (254: Scopus and the supplemental database searches) or `OTHER_METHODS` (68: identification via other methods). Not in the vocabulary file; defined here. |
| `study_type_harmonized`, `study_type_secondary` | Primary and secondary study type |
| `modality`, `forensic_task` | Media modality; forensic task |
| `FM_family`, `mechanism_codes`, `FM_role`, `FM_adaptation_status`, `FM_required_at_inference` | Foundation-model family, mechanism (`P1`–`P8_TEXT_LLM`), role, adaptation, and whether the model is needed at inference |
| `reasoning_component_present`, `reasoning_system_type`, `explanation_component_present`, `explanation_system_type` | Reasoning and explanation components. `explanation_component_present = YES_SYSTEM_OUTPUT` defines the 121 explanation-producing studies. |
| `retrieval_present`, `RAG_present`, `tool_use_present`, `agent_present`, `uncertainty_component_present`, `abstention_component_present`, `external_verification_component_present` | System components |
| `generator_shift_tested`, `dataset_shift_tested`, `domain_shift_tested`, `corruption_shift_tested`, `adversarial_shift_tested`, `other_shift_tested` | Verdict-level shift flags (`YES`, `NO`, `UNCLEAR`, `NOT_APPLICABLE`). A study with `YES` on any of them counts among the 272 studies that test verdicts under shift. |
| `human_study_present` | Human involvement (annotation only, humans rate outputs, humans as detector baseline, humans use the system, none) |

The study-level verification status (`NOT_HUMAN_VERIFIED`) and coding confidence are in `PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv`.

## `data/included_studies/PHASE4D2_INCLUDED_STUDIES.csv`

322 rows: bibliographic metadata of the included studies. Columns: `DFM_ID`, `authors`, `year`, `title`, `venue`, `volume`, `issue`, `pages_or_article`, `doi`, `canonical_url_or_identifier`, `modality`, `mechanism_family` (reader labels), `main_text_cited` (citation shown in the manuscript body, or `NO`), `notes`.

`bibliographic_status` takes four values:

| Value | Studies | Meaning |
|---|---|---|
| `VERIFIED_COMPLETE` | 78 | Checked against an online authoritative record |
| `VERIFIED_PARTIAL` | 5 | Checked against an online authoritative record, partly |
| `LOCAL_METADATA_ONLY` | 238 | Taken from the project's own records without an online check |
| `UNRESOLVED` | 1 | Unresolved |

A second archival report of a study is recorded in `notes` ("Second archival report of the same study: ..."; DFM-0237).

## Notes on `PHASE4D2_DATA_DICTIONARY.md` (frozen copy, unchanged)

- Its path `../study_bibliography/PHASE4D2_INCLUDED_STUDIES.csv` refers to `data/included_studies/PHASE4D2_INCLUDED_STUDIES.csv` in this repository.
- For measurements without a claim, `claim_present` has the value `NO (measured, not claimed)`.
- Its reference "manuscript §3.7" uses the section numbering of an earlier working draft. The denominator rules are summarized in `docs/REPRODUCIBILITY_SCOPE.md`.
- Property labels in the frozen files use British spelling ("localisation"); the manuscript uses "localization".
