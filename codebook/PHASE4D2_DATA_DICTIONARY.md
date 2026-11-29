# S10.2 Data dictionary

Files: `PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv` (one row per property record; 707 rows, of which 353 concern the ten specific trust properties and 347 of those contain a claim — the claim records); `PHASE4D2_STUDY_PROPERTY_STATES.csv` (322 studies × 10 properties = 3,220 study–property cells); `../study_bibliography/PHASE4D2_INCLUDED_STUDIES.csv` (S10.1). All rows derive read-only from the frozen Revision 1 dataset (instrument v1.2). All coding is AI-generated and NOT_HUMAN_VERIFIED.

Verbatim claim quotes, coder identifiers, coding rounds, provenance crosswalk fields and coder notes are not exported. They remain in the project record.

| Field | Content | Source field (Revision 1) |
|---|---|---|
| DFM_ID | Study identifier; joins to S10.1 | DFM_ID |
| property_record_id | Internal record identifier (traceability) | property_row_id |
| citation_key | Author–year key where the study is cited in the main text; otherwise 'S10.1 DFM-xxxx' | S10.1 main_text_cited |
| property | Publication name of the property (and subtype for Evidence Grounding and Faithfulness) | trust_property_family; property_subtype |
| property_scope | Specific trust property (F01–F10) or non-specific trust claim (N1–N4) | trust_property_family |
| property_state | The study's state for this property on the property-state ladder | study-level ps_F01..ps_F10 |
| claim_present | YES for claim records; NO for measurements without a claim | claim_strength |
| claim_strength / claim_subject / claim_polarity | Codebook F.1–F.3 | same |
| system_output | Output that carries the property | target_output |
| evaluation_present | YES when an empirical procedure other than qualitative examples is linked | evaluation_procedure |
| evaluation_procedure_short | Evaluation procedure (reader label) | evaluation_procedure |
| measurement_target_code / measurement_target_short | Actual measurement target code and its one-sentence description ('Measures …') | actual_measurement_target; actual_measurement_target_note |
| measurement_validity | Measurement-validity category (S5.6) | measurement_validity_alignment |
| reference_standard | Reference the output was compared with | reference_standard |
| shift_tested | Shift under which this property was evaluated | shift_condition |
| substitution_pattern | Construct-gap pattern (internal tokens; S5.7) | construct_gap_pattern |
| validity_threat_flags | Validity threats, recorded separately from the category | validity_threat_flags |
| coding_confidence | high / medium / low (not statistical uncertainty) | coding_confidence |
| evidence_family / evidence_overlap / evidence_weight | Shared-evidence linkage and 1/k weight (all weights equal 1) | evidence_family_id; evidence_overlap_status; independent_evidence_weight |
| notes | Written rationale for the measurement-validity category | alignment_rationale |
| human_verification_status | Always NOT_HUMAN_VERIFIED | human_verification_status |

**Internal-code crosswalk (traceability only).**

| Internal code | Publication name |
|---|---|
| F01_EVIDENCE_GROUNDING | Evidence Grounding |
| F02_RATIONALE_DECISION_FAITHFULNESS | Explanation–Decision Faithfulness |
| F03_UNSUPPORTED_CLAIMS_HALLUCINATION | Unsupported Explanatory Content |
| F04_PREDICTIVE_UNCERTAINTY | Predictive Uncertainty |
| F05_PROBABILISTIC_CALIBRATION | Probability Calibration |
| F06_ABSTENTION_SELECTIVE_PREDICTION | Abstention and Selective Prediction |
| F07_EXTERNAL_VERIFICATION | External Verification |
| F08_RETRIEVAL_TOOL_AGENT_EVIDENCE_USE | Retrieval- and Tool-Supported Evidence Use |
| F09_HUMAN_AUDITABILITY_ESCALATION | Human Auditability and Escalation |
| F10_REASONING_ROBUSTNESS_UNDER_SHIFT | Explanation and Evidence Robustness Under Shift |
| N1_EXPLANATION_QUALITY_GENERIC | Non-specific: generic explanation quality |
| N2_GENERIC_TRUSTWORTHINESS_RELIABILITY | Non-specific: generic trustworthiness / reliability |
| N3_VERDICT_ROBUSTNESS_AS_TRUST_CLAIM | Non-specific: verdict robustness framed as trust |
| N4_THRESHOLD_OR_SCORE_CALIBRATION | Non-specific: threshold / score calibration |
| PROPERTY_NOT_PRESENT | Not present |
| PROPERTY_MENTIONED_ONLY | Mentioned only |
| PROPERTY_IMPLEMENTED_NOT_CLAIMED | Implemented, not claimed |
| PROPERTY_CLAIMED_NOT_EVALUATED | Claimed, without in-construct evaluation |
| PROPERTY_MEASURED_NOT_CLAIMED | Measured, not claimed |
| PROPERTY_EVALUATED | Claimed and evaluated in-construct |
| PROPERTY_INDEPENDENTLY_VERIFIED | Independently verified |
| ALIGNED | Directly aligned evaluation |
| PARTIAL_PROXY | Partial-proxy evaluation |
| MISMATCHED | Construct-mismatched evaluation |
| NOT_EVALUATED | No empirical evaluation |
| N/A | Not applicable |

**Unit reminders.**
- Localisation-based grounding has 83 property records but 82 claim records.
- Probability Calibration has 17 property records and 15 claim records.
- Explanation and Evidence Robustness Under Shift has 39 property records and 36 claim records.
- Ratios never mix units (manuscript §3.7).
