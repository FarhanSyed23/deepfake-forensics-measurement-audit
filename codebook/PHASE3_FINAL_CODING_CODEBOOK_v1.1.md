# PHASE 3 FINAL CODING CODEBOOK — v1.1

**Version:** v1.1 (2026-09-13). Produced by Phase 3A.1 (author adoption + Fable decision integration + final coding-instrument freeze).

**Lineage:**
- `PHASE2_CODING_CODEBOOK.md` v0.1 (author-frozen 2026-09-10, D-20260910-06);
- → `PHASE3A_DRAFT_CODEBOOK_v0.9_CALIBRATION.md` (calibration draft, kept verbatim);
- → `PHASE3_FINAL_CODING_CODEBOOK.md` v1.0 (Phase 3A output; preserved byte-identical as the immutable calibration-stage instrument);
- → this file.

**Change logs:**
- v0.9 → v1.0: `PHASE3A_CODEBOOK_CHANGELOG.md`. Calibration-driven changes carry the tag **[CB-nn]**.
- v1.0 → v1.1: `PHASE3A1_CODEBOOK_CHANGELOG_v1.0_to_v1.1.md`. v1.1 changes carry the tag **[v1.1 · source]**, where source is AUTHOR, FEC-01, FEC-02 or FEC-03.

**Status:**
- **This is the instrument of record for Phase 3B.** Adopted by the author in **D-20260913-01** (`05_decisions.md`).
- v1.0 remains the immutable Phase 3A calibration output. The Phase 3A calibration records (coded under draft v0.9) are not recoded or corrected.
- The three construct questions that carried interim rules in v1.0 (FEC-01 to FEC-03) are **decided**. Their final rules are in H.6 (FEC-01), I.1 (FEC-02) and H.7 (FEC-03), with cross-references in H.2, H.5 and M. No FEC interim rule remains, and the tag `INTERIM_PENDING_FEC-0n` is retired (K.6).
- The changelog §5 items of v1.0 are confirmed by the author (D-20260913-01): the vector implementation of D-20260910-06 (c), the retirement of alignment UNCLEAR, the retirement of none_claimed rows, and the text-only LLM mechanism (now `P8_TEXT_LLM`, C.4).
- Governance: `PHASE3_GOVERNANCE_ADDENDUM.md` (Phase 3 coding is AI-led; every record is NOT_HUMAN_VERIFIED; K.4).

**Unchanged:**
- RQ1–RQ5; the four-axis framework (D-20260908-05); the analytic core and the novelty statement (D-20260910-03);
- the eligibility rules (`PHASE2_SCREENING_MANUAL.md` v0.3.4);
- the frozen 322-study corpus and its IDs;
- the historical governance plan (`PHASE2_GOVERNANCE_PLAN.md` v1.0), which is preserved; for Phase 3 it is read together with `PHASE3_GOVERNANCE_ADDENDUM.md`.

**Machine-readable vocabulary:**
- `PHASE3_CONTROLLED_VOCABULARIES_v1.1.csv`, generated from `scripts/p3b_vocab_v1_1.py` (VERSION = "v1.1").
- Validator: `scripts/p3b_validate_review_v1_1.py` (records must declare `codebook_version` = "v1.1").
- **Precedence [v1.1 · AUTHOR]:** where a short definition in the vocabulary CSV and the codebook text differ, the codebook text governs. v1.1 aligned the known divergent CSV definitions to the codebook (changelog §4).

**Templates (v1.1 files of record):**
- `PHASE3_STUDY_LEVEL_CODING_TEMPLATE_v1.1.csv` (fields unchanged from v1.0)
- `PHASE3_PROPERTY_LEVEL_CODING_TEMPLATE_v1.1.csv` (fields unchanged from v1.0)
- `PHASE3_EVIDENCE_LINKAGE_TEMPLATE_v1.1.csv` (content unchanged from v1.0)
- `PHASE3_CODING_STATUS_MANIFEST_v1.1.csv` (322 rows; all READY_FOR_PHASE3B_RECODE)

**Contents**
- A. Conceptual definitions
- B. Coding units and row creation
- C. Controlled vocabularies (study level)
- D. Trust-property families
- E. Absence representation (property-state vector)
- F. Claim subject, strength and polarity
- G. Property-level schema
- H. Actual measurement target and measurement-validity alignment (H.6 reference-standard rule, FEC-01; H.7 trust-named rubric criteria, FEC-03)
- I. Term collisions (I.1 sense determination for "calibration", FEC-02)
- J. Shared-evidence handling
- K. Evidence requirements, confidence and governance
- L. Coding procedure and decision trees
- M. Edge cases (generic)
- N. Study-level schema (field list)

---

## A. CONCEPTUAL DEFINITIONS

### A.1 Analytical question
When a foundation-model (FM) deepfake-forensics study claims or implies a trustworthiness property, the coder asks:
1. What empirical procedure does the study use to support that property?
2. What does that procedure actually measure?
3. Does that measurement support the claimed construct?

**Audit chain:** PRIMARY STUDY → FORENSIC CLAIM → SUPPORTING EVIDENCE → EVALUATION PROCEDURE → ACTUAL MEASUREMENT TARGET → REPORTED RESULT → SHIFT / STRESS CONDITION → VERIFICATION STATUS.

### A.2 Absence is a finding
The corpus deliberately includes FM forensic studies that make no trustworthiness claim (D-20260908-02).
- Never invent a claim to create a row.
- Never infer an unreported evaluation.
- Absence is recorded in the study-level property-state vector (Part E). It is never recorded by writing negative rows.

### A.3 State ladder (never collapsed)

MENTIONED → IMPLEMENTED → CLAIMED → EVALUATED → INDEPENDENTLY_VERIFIED

| State | Operational meaning |
|---|---|
| MENTIONED | The property is named, or an unambiguous synonym is used, only in motivation, related work, future work, limitations, broader-impact / intended-use statements, statements about other systems, or a single-instance observation about one output without a generalising proposition **[CB-05]**. |
| IMPLEMENTED | A mechanism or output that serves the property exists in the system: an uncertainty head, a verbalised confidence about the verdict, a localisation mask, an abstain option, a retrieval module, an escalation route. |
| CLAIMED | The paper attributes the property to a subject, or claims that its benchmark measures it. Claim strength is at least IMPLICIT_PROPERTY_CLAIM (Part F). |
| EVALUATED | An empirical procedure whose actual measurement target is **in-construct** for the property (ALIGNED or PARTIAL_PROXY, Part H). |
| INDEPENDENTLY_VERIFIED | An in-construct measurement performed by a party independent of the system's developers, as reported in this study. |

**How the states relate:**
- The ladder is not strictly cumulative. A benchmark can EVALUATE a property it never CLAIMS for a system of its own, so claim presence is recorded separately (`claim_strength`, `claim_polarity`).
- A MISMATCHED procedure does **not** make a property EVALUATED. The property stays CLAIMED, and the row records the procedure that was offered.

**Distinctions that must be preserved:**
- Mentioning calibration ≠ implementing calibration.
- Implementing confidence scores ≠ evaluating probabilistic calibration.
- Claiming explanation quality ≠ evaluating explanation faithfulness.

### A.4 Construct distinctions (always preserved)

| Not the same as | |
|---|---|
| localization overlap | natural-language rationale grounding |
| plausibility | faithfulness |
| human preference | causal / decision faithfulness |
| text-reference similarity | faithfulness |
| confidence | probability calibration |
| threshold or score "calibration" | probabilistic calibration |
| refusal | calibrated abstention |
| retrieval | verified evidence correctness |
| tool use | verified evidence correctness |
| verdict robustness | reasoning robustness |
| human annotation | human oversight / escalation |
| generator hallucination | detector explanation hallucination |

A legitimate non-probabilistic or alternative use of a term is **not** a misuse (Part I).

---

## B. CODING UNITS AND ROW CREATION

### B.1 Level A — study-level record
- **Exactly one row per DFM study** (`PHASE3_STUDY_LEVEL_CODING_TEMPLATE_v1.1.csv`; field list in Part N).
- It records the harmonised descriptors (Part C) and the property-state vector (Part E).
- Frozen historical labels are copied into `*_original` columns and are never edited.

### B.2 Level B — property / evaluation record
**Unit:** DFM STUDY × TRUST PROPERTY FAMILY × EVALUATION PROCEDURE (`PHASE3_PROPERTY_LEVEL_CODING_TEMPLATE_v1.1.csv`). A study may have 0, 1 or many rows.

**Create a row when any of R1–R3 holds:**
- **R1 — claim.**
  - The study makes a claim of strength ≥ IMPLICIT_PROPERTY_CLAIM in a core family F01–F10.
  - The claim may be about its own system / outputs, what its benchmark measures, or the systems it evaluates.
  - One row per **linked** procedure (B.3). If none is linked, one row with alignment NOT_EVALUATED.
- **R2 — measured, not claimed [CB-08].**
  - The study reports a procedure whose target is **ALIGNED-type** for a core family (H.2 "typically ALIGNED" column), with no claim.
  - Claim subject NONE (or the benchmark subject); alignment N/A.
  - A PARTIAL-type measurement with no claim does **not** create a row. Record it in `adjacent_measurements_note` with its AMT code. The same applies to look-alikes such as a refusal count with no abstention claim.
- **R3 — non-core claim.**
  - The study makes a claim ≥ IMPLICIT in N1–N4. One row per linked procedure.
  - N2 and N3 require the trust-framing test of D.3.

**No row is created for:**
- mentions;
- implemented-but-unclaimed mechanisms;
- purely descriptive statements;
- claims about the reliability of the study's own ground truth or annotation (these go in `reference_standard_validity_note`) **[CB-18]**;
- claims about what a training objective / reward captures, unless they assert that the outputs have the property **[CB-17]**;
- trust adjectives modifying internal cues, features, annotations, datasets or training convergence **[CB-03]**.

### B.3 Linkage [CB-09]
A procedure is **linked** to a claim when either:
- **EXPLICIT_LINK** — the paper states that the result supports the property; or
- **IMPLICIT_LINK** — the result is presented in connection with the property. This means the family's construct, or an unambiguous synonym, is named in the sentence, subsection or table that reports the result.

Rules:
- **MISMATCHED requires a link.** The paper must use measurement A as evidence for construct B.
- **An unlinked result (NO_LINK):**
  - if its target is **ALIGNED-type** for the family, it may support the claim; code the row with `claim_evidence_link = NO_LINK` and judge alignment;
  - otherwise the claim row is NOT_EVALUATED (procedure NONE), and the unlinked result is described in `coder_notes`.
- **Several families from one procedure.** One procedure may feed several families **only** if each family's construct is linked to that result.
  - Example: a module-ablation sentence naming "missing evidence" links to F08. It does not also link to F03 unless unsupported content (or an unambiguous synonym) is named.

### B.4 Splitting and merging
| Situation | Rule |
|---|---|
| One procedure, several linked families | One row per family. Give the rows the same `shared_procedure_group` ID (e.g., `SPG-01`) so evidence is not double-counted **[CB-10]**. |
| One family, several procedures | One row per procedure. A procedure = an `evaluation_procedure` code + its metric set + its measurement target. **Split when the target differs** (e.g., a shifted test and an in-distribution test) **[CB-11]**. |
| One procedure over several datasets / shifts with the same target | One row; list the shifts in `shift_condition`. |
| Several claims in one family | One row per (claim subtype, procedure) when the claims map to different subtypes. Also split by `claim_subject` when subjects differ in strength or polarity. Otherwise use the strongest claim **[CB-11]**. |
| Qualitative examples plus a quantitative procedure for the same claim | **No separate QUALITATIVE_EXAMPLES_ONLY row.** Mention the examples in `coder_notes`. A qualitative-only row exists only when no quantitative procedure is offered for that (claim, family, subtype) **[CB-10]**. |
| Composite score (one rubric item covering two constructs) | Feeds a family only if the rubric text names that family's construct. Rows share a `shared_procedure_group`. |
| A human study used to validate an automatic judge | It is its own procedure (HUMAN_RATING_OR_PREFERENCE) **and** sets `procedure_validation_status` of the judge rows. Link the rows by `shared_procedure_group`. |

### B.5 Benchmarks and audits
A benchmark or audit is coded for the properties it **measures**. `claim_subject` (F.1) distinguishes three kinds of claim:
- the benchmark's measurement claims;
- claims about the evaluated third-party systems;
- claims about the authors' own system or added layers.

---

## C. CONTROLLED VOCABULARIES — STUDY LEVEL

**General rules:**
- Harmonised values are coded **from the canonical full text**. Historical labels in `*_original` are not evidence.
- Multi-valued fields use `; `.
- `OTHER_SPECIFY: <text>`. The text must not contain `;`.
- **Universal missing codes:**
  - `NOT_REPORTED`: the paper is silent.
  - `UNCLEAR`: something is reported but the text does not allow a determination; explain in `coding_confidence_note`.
  - `NOT_APPLICABLE`: the field does not apply.
- `NO` means the full text was searched and the feature is absent. Never use a missing code where the text answers.

**Scope rule for all FM descriptors, settings and shift flags [CB-19, CB-20]:**
- **System / method papers:** they describe the **proposed system in its final configuration**.
- **Benchmark / audit / evaluation-method papers:** they describe the **in-scope FM forensic subjects** (plus any system the authors propose).
- **Not coded here:**
  - baselines and comparators;
  - ablation / analysis variants;
  - FMs used only for data construction, annotation, judging or rewards;
  - out-of-scope-modality subjects (e.g., standalone audio).
  Record these in `auxiliary_fm_uses` or `shift_notes`.

### C.1 `study_type_harmonized` (one) and `study_type_secondary` (zero or more)

| Value | Definition | Include | Exclude / boundary |
|---|---|---|---|
| SYSTEM_OR_METHOD | Proposes and evaluates its own forensic system, model, module or training method. | Method is the main contribution, even with a released dataset. | Dataset / benchmark is the main contribution and the model is only a baseline → BENCHMARK_OR_DATASET (secondary SYSTEM_OR_METHOD). When a dataset and a genuinely proposed method are co-equal, the primary value is SYSTEM_OR_METHOD and the secondary BENCHMARK_OR_DATASET. |
| BENCHMARK_OR_DATASET | Dataset / benchmark with an executed evaluation of forensic systems. | Title and contributions centre on the data / benchmark. This includes benchmarks that train existing architectures themselves. | A consolidated *training* resource with no evaluation role is at most secondary. |
| EMPIRICAL_AUDIT | Empirical evaluation / probing / attack study of existing FM forensic systems. | No new method or benchmark is the main contribution. | — |
| EVALUATION_METHOD | Evaluation, calibration, aggregation or judging method applied to forensic systems. | Post-hoc methods; judge models. | — |
| DEPLOYED_SYSTEM_OR_CASE_STUDY | Operational deployment / field case. | Real operational use is reported. | Demo UI only. |

**Historical crosswalk (orientation only):**
- `system` / `original_executed_empirical_system_study` → usually SYSTEM_OR_METHOD.
- `benchmark_or_dataset*` → BENCHMARK_OR_DATASET.
- `empirical_audit` → EMPIRICAL_AUDIT.
- `evaluation_method*` → EVALUATION_METHOD.
- `NOT_RECORDED_AT_SOURCE_STAGE` → decide from the text.

### C.2 `modality` (multi)
Values:
- IMAGE_GENERAL
- IMAGE_FACE
- VIDEO_FACE
- VIDEO_GENERAL
- AUDIOVISUAL
- MULTIMODAL_IMAGE_TEXT
- OTHER_SPECIFY

Rules:
- Code the forensic object that is **evaluated**, not only mentioned.
- Audio counts only within AUDIOVISUAL. Standalone audio and standalone text components of a benchmark go in `shift_notes`, not in the modality field.
- Face-centred video → VIDEO_FACE. Also code AUDIOVISUAL when the audio is jointly analysed; add VIDEO_FACE only when face-centred video is the object, not merely present.
- Frame-level images evaluated as images → IMAGE_FACE / IMAGE_GENERAL; add VIDEO_* when video-level results are reported (frame averaging counts).
- A face-generator subset inside a general AIGC benchmark adds IMAGE_FACE only when the paper reports it as face content.
- When the paper's input modality is internally contradictory, code what the results are reported on and set confidence ≤ MEDIUM.

### C.3 `forensic_task` (multi)
Values:
- BINARY_DETECTION
- MANIPULATION_TYPE_CLASSIFICATION
- SPATIAL_LOCALIZATION
- TEMPORAL_LOCALIZATION
- SOURCE_ATTRIBUTION
- EXPLANATION_OR_RATIONALE_GENERATION
- FORENSIC_QA_OR_REASONING
- FORENSIC_REPORT_GENERATION
- CLAIM_OR_CONTEXT_VERIFICATION
- OTHER_SPECIFY

Rules:
- Code a task only when it is an **evaluated or displayed output of the system**.
- Exception: EXPLANATION_OR_RATIONALE_GENERATION and SPATIAL_LOCALIZATION are also coded when the outputs are only displayed. Whether they were evaluated is recorded in Level B / the vector.
- Auxiliary training-only heads (e.g., a type classifier dropped at inference, or type outputs collapsed to binary and never scored) are not tasks.

### C.4 FM descriptors [CB-19]

| Field | Rule |
|---|---|
| `FM_identity` | Named FMs in scope (Part C scope rule), with sizes / versions. Benchmarks may summarise ("14 MLLMs incl. …"). |
| `FM_family` (multi) | CLIP_FAMILY · OTHER_CONTRASTIVE_VLM_ENCODER · DINO_MAE_SAM_FAMILY · OTHER_VISION_FM · MLLM_OPEN_WEIGHT · MLLM_PROPRIETARY · LLM_TEXT_ONLY · AUDIO_OR_AUDIOVISUAL_FM · GENERATIVE_FM_REPURPOSED · AUTHOR_PRETRAINED_DOMAIN_FM · OTHER_SPECIFY. Two boundaries: AUDIO_OR_AUDIOVISUAL_FM covers audio / AV **encoders**, while audio-visual LLMs are MLLM_*; ImageNet-pretrained ViT / CNN are not FMs (manual §3). |
| `mechanism_codes` (multi, P1–P7 + P8_TEXT_LLM) | P1 foundation encoder used as the forensic representation (including D-20260911-10 audio encoders and D-20260911-11 generative backbones) · P2 VLM image–text mechanism used for decisions · P3 LMM/MLLM producing verdicts / explanations · P4 reasoning optimised by RL / GRPO / preference / CoT training, where the optimisation is performed or reported in the paper (off-the-shelf "thinking" variants whose training the paper does not describe are not P4) · P5 retrieval / RAG conditioning the decision · P6 FM-invoked tools · P7 agent / planner / multi-agent · **P8_TEXT_LLM [v1.1 · AUTHOR]** text-only LLM forensic reasoning (definition in the notes below). See the notes below this table. |
| `FM_role` (multi) | CENTRAL · COMPONENT · EVALUATED_SUBJECT. |
| `FM_adaptation_status` (multi) | FROZEN_ZERO_SHOT_OR_PROMPTED · FROZEN_WITH_TRAINED_HEAD_OR_MODULES · PARAMETER_EFFICIENT_TUNING · FULL_FINE_TUNING · INSTRUCTION_TUNING_SFT · RL_OR_PREFERENCE_TUNING · AUTHOR_PRETRAINED · MIXED_ACROSS_EVALUATED_SUBJECTS. Final configuration only. List the states present; use MIXED_ACROSS_EVALUATED_SUBJECTS only when per-subject states are not reported. Never infer a state from outside knowledge of a method; "initialised from" without a freezing statement is UNCLEAR unless the text implies updating (confidence ≤ MEDIUM). |
| `FM_required_at_inference` | YES · NO · PARTIAL (some variants / subjects need the FM). |
| `auxiliary_fm_uses` (free) **[v1.0]** | FMs used only for data construction, annotation, judging, rewards, baselines or ablation variants, as "model: role". NONE if none. |

**Notes on `mechanism_codes`:**
- **P8_TEXT_LLM — text-only LLM forensic systems [v1.1 · AUTHOR, D-20260913-01 item H].**
  - **Definition.** A text-only large language model substantively produces, or reasons toward, a forensic verdict / explanation from a text representation derived from the media: transcripts, captions, OCR text, structured textual evidence, or tool / agent observations expressed as text.
  - **Code with:** FM_family LLM_TEXT_ONLY (validator V11-10).
  - **Boundaries:**
    - A multimodal LMM / MLLM that directly consumes image / video / audio-visual input remains **P3**, not P8.
    - A text-only LLM used only as a judge, annotator, data generator or reward model is **not** P8. Record it in `auxiliary_fm_uses`.
    - P8 may co-occur with P5 / P6 / P7 when retrieval, tools or agents are used.
  - **Status.** P8_TEXT_LLM is a Phase-3 **coding** vocabulary extension only. It is not a protocol P-code. It does not retroactively alter eligibility and does not rewrite the historical P1–P7 values in frozen Phase-2 files; those stay in `fm_mechanism_codes_original`.
  - This replaces the v1.0 interim note ("LLM_TEXT_ONLY with no P-code of its own").
- **Omni-MLLM internal encoders** do not add P1 unless the paper frames the encoder representation separately.

### C.5 Reasoning and explanation [CB-21]
**`reasoning_component_present`** = YES when the system, or the evaluated subjects, produce multi-step or free-text reasoning that precedes or accompanies the decision. This includes intermediate agent analyses. Metaphorical "reasoning" by a non-generative detector is NO.

**`reasoning_system_type`** (multi):
- NONE
- FREE_TEXT_EXPLANATION_AFTER_VERDICT
- CHAIN_OF_THOUGHT_BEFORE_VERDICT — only when a single model is explicitly prompted or trained to reason step by step before its verdict
- RL_OPTIMIZED_REASONING
- MULTI_STEP_AGENTIC_REASONING — agent pipelines
- STRUCTURED_OR_TEMPLATE_REASONING
- OTHER_SPECIFY

**`explanation_component_present`** takes four values:
- YES_SYSTEM_OUTPUT: an explanation / evidence artefact presented as an output for users or as evidence for the verdict.
- ANALYSIS_VISUALIZATION_ONLY: author-side analysis figures, or a produced auxiliary output shown only to demonstrate that a module learns.
- NO.
- UNCLEAR: e.g., intermediate agent texts whose exposure is unreported.

**`explanation_system_type`** (multi) describes the artefact **whenever `explanation_component_present` ≠ NO**; NONE if and only if NO. Values:
- NATURAL_LANGUAGE_RATIONALE
- LOCALIZATION_MASK_OR_BOX
- SALIENCY_OR_ATTRIBUTION_MAP
- CONCEPT_OR_ATTRIBUTE_SCORES
- STRUCTURED_REPORT
- RETRIEVED_EXAMPLES_OR_EVIDENCE
- EMBEDDING_OR_FEATURE_VISUALIZATION [v1.0]
- EVIDENCE_OR_REASONING_GRAPH [v1.0]
- OTHER_SPECIFY
- NONE

### C.6 Retrieval / RAG / tool / agent (separate YES / NO flags)
- **`retrieval_present`**: inference retrieves items from a store, index, knowledge base or the web. This includes knowledge bases of forensic procedures.
- **`RAG_present`**: retrieved items enter a generative FM's context.
- **`tool_use_present`**: the FM calls external tools, detectors, APIs or code at inference. A fixed pipeline with no FM-initiated call is not tool use. FM-initiated web search counts as both retrieval and tool use.
- **`agent_present`**: a planner / controller selects multi-step actions or tools, or several FM agents interact.

### C.7 Uncertainty / abstention / verification [CB-06]
**`uncertainty_component_present`:**
- **YES:** an explicit confidence / uncertainty estimate about the verdict beyond the raw class score. Examples: a variance, entropy or uncertainty head; a verbalised confidence separate from the verdict; a verbalised probability that the paper interprets as uncertainty.
- **SCORE_ONLY:** a class score, logit or probability used for ranking / thresholding. This includes a verbalised class probability the paper does not treat as uncertainty, and an internal component score used for gating.
- **NO.**

**`abstention_component_present`** = YES when an abstain / defer / "uncertain" / evidence-insufficiency class (e.g., NEI) exists by design. An MLLM's refusal is not an abstention option.

**`external_verification_component_present`** = YES when claims about the item are checked against external information (web facts, knowledge sources, provenance / metadata records).

### C.8 Evaluation setting and shift [CB-20]
**`evaluation_setting`** (multi):
- IN_DISTRIBUTION_EVALUATION (renamed from IN_DISTRIBUTION_ONLY; co-codable)
- HELD_OUT_SHIFT_PROTOCOL — an in-scope system is tested on data from generators / datasets / domains absent from its training, whether or not the paper frames it as a shift test
- ZERO_SHOT_WITHOUT_TASK_TRAINING
- BENCHMARK_OF_EXISTING_MODELS — only when existing models are the evaluated subjects of a benchmark or audit
- HUMAN_SUBJECT_EVALUATION
- IN_THE_WILD_OR_DEPLOYMENT

Baseline-only or ablation-only conditions are not coded.

**Shift flags** (YES / NO / NOT_APPLICABLE / UNCLEAR). "Tested" means a result is reported under the condition for an in-scope system. Non-FM baselines never set the flags.

| Flag | YES when | Boundary |
|---|---|---|
| `generator_shift_tested` | Test manipulations / generators are absent from the in-scope system's training (leave-one-out; GAN→diffusion; unseen attack types or manipulation-parameter variants). | Training-free / zero-shot systems and off-the-shelf benchmark subjects → NOT_APPLICABLE unless an explicit seen / unseen split is applied **to them**. Author framing ("unknown forgery types") is sufficient only when the paper states that the test manipulations differ; otherwise UNCLEAR. |
| `dataset_shift_tested` | Train on dataset A, test on dataset B. | Same NOT_APPLICABLE rule for training-free subjects. A re-integrated pool with its own in-distribution subset: YES if an out-of-training dataset is part of the test. |
| `domain_shift_tested` | A content / platform / language / modality change beyond dataset identity (faces→scenes; lab→social media; held-out language). | Geography / resolution / sensor change within one imaging domain → dataset shift only, unless the paper tests it as a domain contrast. In-the-wild evaluation of a zero-shot system with no contrast is not a domain-shift test. |
| `corruption_shift_tested` | A controlled degradation test (JPEG, blur, noise, resize, re-encoding, laundering). | Training augmentation, or inherently compressed test sets without a clean-vs-degraded comparison → NO. |
| `adversarial_shift_tested` | Perturbations / attacks aimed at the evaluated detector. | Adversarial examples that are themselves the forensic target class (adversarial-example detection), or attacks on another model → NO. |
| `other_shift_tested` | Temporal drift / new releases, unknown-class OOD, continual or few-shot novel forgeries, class-prior / prevalence shift, few-label target-domain adaptation. | Reduced training data with an unchanged test → NO (note in `shift_notes`). Test-time adaptation on target data → flag `TRANSDUCTIVE_OR_TEST_TIME_ADAPTATION` on the relevant rows and note it. |

### C.9 Human study, external evidence and reference standard
**`human_study_present`** (multi):
- NONE
- HUMAN_ANNOTATION_ONLY — ground truth / references only. This includes human-performance bounds derived from annotator agreement and observational mining of users' comments.
- HUMANS_RATE_OUTPUTS
- HUMANS_AS_DETECTORS_BASELINE — humans perform the detection task
- HUMANS_USE_SYSTEM

**`external_evidence_source_present`** = YES when inference draws on sources external to the analysed item (retrieval corpus, web, knowledge base, provenance records). External sources used by human annotators to build the ground truth do **not** count; note them in `reference_standard_validity_note`.

**`reference_standard_validity_note`** (free) **[v1.0, CB-18]:** the study's own claims about, or evident weaknesses of, its ground truth / reference standard. Examples: LLM-generated references, unverified ensemble labels, a contradictory description of reference provenance. NONE if none.

### C.10 Free-text study fields
- `system_name`
- `datasets`
- `evaluation_domains`
- `shift_notes`
- `study_summary` (≤ 60 words)
- `key_evidence_locations`
- `property_state_evidence_note`
- `adjacent_measurements_note`
- `study_term_collision_note` [v1.0]
- `shared_evidence_note`
- `coding_confidence_note`

Write NONE when there is nothing to record.

---

## D. TRUST-PROPERTY FAMILIES

**Core families F01–F10.** These enter the vector and the measurement-validity synthesis.
**Non-core families N1–N4.** These are recorded and reported separately (v0.1 I-15).

### D.1 Core families

**F01_EVIDENCE_GROUNDING** — the forensic output points to evidence in the input that actually supports the forensic claim.
- **Subtypes:**
  - LOCALIZATION_EVIDENCE: masks, boxes, segments or maps claimed to mark manipulated regions, including produced auxiliary maps;
  - RATIONALE_EVIDENCE: the stated evidence in a rationale exists in the input and supports the verdict;
  - CITED_EXTERNAL_EVIDENCE.
- **Requires an evidence-bearing output [CB-18].** Internal attention, features or crops described as "artefact-rich" are not F01.
- **Exclude:** theoretical grounding; training-data / annotation grounding; referring-expression grounding with no forensic claim (term collision).

**F02_RATIONALE_DECISION_FAITHFULNESS** — the explanation reflects the actual basis of the decision.
- **Applies to any explanation artefact [CB-18]:** text rationales, and attribution / saliency maps claimed to show what the model relied on.
- **Subtypes:**
  - DECISION_FAITHFULNESS;
  - RATIONALE_VERDICT_CONSISTENCY (the text's conclusion matches the verdict).
- **Keep distinct:** plausibility, preference, text similarity and factual correctness are not faithfulness.

**F03_UNSUPPORTED_CLAIMS_HALLUCINATION** — the detector's own explanation / evidence asserts content absent from, or unsupported by, the input.
- Generator-side "hallucination" used as a forensic cue is a term collision (LEGITIMATE_ALTERNATIVE_TECHNICAL_USAGE) and gets no row.
- Hallucination by an annotation or reference generator is recorded in `reference_standard_validity_note`, not as F03.

**F04_PREDICTIVE_UNCERTAINTY** — the system represents uncertainty about **its forensic decision**, and the representation is informative.
- **Subtypes:** NUMERIC_UNCERTAINTY_OR_CONFIDENCE, VERBALIZED_CONFIDENCE, EPISTEMIC_OR_ALEATORIC_ESTIMATE.
- **Scope [CB-06, CB-07]:**
  - SCORE_ONLY is not an F04 mechanism.
  - Internal component scores used for routing / gating are not F04. Treat them as design / N4.
- **Keep distinct:**
  - AUC / AP of the detection score is performance, not uncertainty;
  - human participants' confidence is not model uncertainty;
  - mean class-probability diagnostics are score summaries, not uncertainty estimates.

**F05_PROBABILISTIC_CALIBRATION** — agreement between predicted probabilities and empirical frequencies: ECE / MCE / ACE, Brier, NLL, reliability diagrams, calibration under shift.
- **Not calibration:**
  - threshold tuning;
  - score normalisation / aggregation / gating;
  - logit bias tuned for accuracy;
  - "calibrated" feature alignment;
  - score sharpness (peaked histograms).
- **IMPLEMENTED** requires a calibration mechanism, such as temperature scaling or a calibration head. A probability output alone is not one.

**F06_ABSTENTION_SELECTIVE_PREDICTION** — the system can decline or defer by design, and the value of doing so is evaluated (risk–coverage, selective accuracy, abstention precision).
- Refusal ≠ calibrated abstention.
- Refusal scoring choices (excluded, or counted wrong) go in `adjacent_measurements_note`. So do parsing rules that silently resolve rationale–verdict conflicts or non-answers.

**F07_EXTERNAL_VERIFICATION** — claims are checked against external information, **and the check's correctness is evaluated**.
- Retrieval ≠ verification; tool use ≠ verified correctness.
- **Where verification is itself the task [CB-18]:** when verifying claims against external sources *is* the evaluated forensic task, and the ground truth is claim veracity, verification-outcome accuracy is AMT35.
- **Self-verification against the input** (agents re-checking evidence in the same video) is not F07. Record it in `study_term_collision_note` when the paper calls it "verification".

**F08_RETRIEVAL_TOOL_AGENT_EVIDENCE_USE** — retrieved, tool-produced or agent-gathered evidence is (a) relevant / correct and (b) actually used in reaching the decision.
- **Subtypes:** RETRIEVAL, RAG, TOOL_USE, AGENT_ORCHESTRATION.
- Retrieval of procedural / methodological knowledge (which checks or tools to run) is F08. Its relevance is not item-evidence correctness.
- A pure performance claim ("improves accuracy") without an evidence-use claim gets no row.

**F09_HUMAN_AUDITABILITY_ESCALATION** — the system is designed or shown to support human review: escalation / deferral to humans, auditable evidence trails, analyst-in-the-loop operation.
- **[CB-18]** Intended-use recommendations ("should be used as a decision-support tool, not a sole decision maker") in broader-impact / ethics / limitations sections are MENTIONED_ONLY, unless a human-review mechanism is implemented or evaluated.
- System-internal "audit" agents are not F09.
- LLM-judged usefulness is not F09 evidence.
- Human annotation ≠ oversight; humans as detector baseline ≠ oversight.

**F10_REASONING_ROBUSTNESS_UNDER_SHIFT** — the quality of explanations, evidence or reasoning (not only the verdict) holds under a shift.
- **Subtypes:** EXPLANATION_UNDER_SHIFT, LOCALIZATION_UNDER_SHIFT, REASONING_CONSISTENCY_UNDER_SHIFT.
- "Reasoning improves verdict generalisation", or "reasoning" meaning internal capability with no reasoning output, is a verdict-robustness claim: study-level shift flags only.
- Reasoning instability with no shift is not F10.

### D.2 Non-core families
- **N1_EXPLANATION_QUALITY_GENERIC** — "explainable / interpretable / high-quality / reliable / transparent **explanations**" with no specific core property **[CB-04]**.
- **N2_GENERIC_TRUSTWORTHINESS_RELIABILITY** — "trustworthy / reliable / credible" **system, detection or judgments** with no specific core property **[CB-04]**.
- **N3_VERDICT_ROBUSTNESS_AS_TRUST_CLAIM** — verdict robustness / generalisation framed as trustworthiness or reliability (D.3).
- **N4_THRESHOLD_OR_SCORE_CALIBRATION** — legitimate non-probabilistic "calibration" or "confidence": threshold, score normalisation, re-weighting, aggregation, confidence-gating, and **[v1.1 · FEC-02]** operating-point "calibration" determined under I.1. This implements D-20260910-06 (c) together with the F05 vector state (Part E; confirmed by D-20260913-01).
  - Calibration-sensitive evidence (ECE, Brier, NLL, reliability diagrams, probability–frequency analysis) is never N4; it belongs to F05 (validator V11-08).

### D.3 Trust-framing test for N2 / N3 [CB-03, CB-04]
**An N2 / N3 row requires** a trust / reliability word **predicated of the system, its detection or its judgments** ("reliable detection", "trustworthy judgments", "not reliable verifiers"). The word must appear in the same or an adjacent sentence as the robustness / performance evidence, in the abstract, contributions, results, discussion or conclusion.

**Not trust framing:**
- motivation-level trust language about the problem ("deepfakes erode public trust");
- "real-world applicability", "practical relevance";
- security framing;
- bare "robust / robustness / generalisation";
- "reliably converges";
- "reliable" modifying cues, features, annotations or datasets;
- aspirational impact statements.

**Attachment rule.** A generic adjective attached to a specific core property or output belongs to that family or to N1:
- "reliable, evidence-grounded explanations" → F01 (+ N1 only if a separate generic explanation claim exists);
- "reliable explanations" → N1.

---

## E. ABSENCE REPRESENTATION — STUDY-LEVEL PROPERTY-STATE VECTOR

Ten columns, `ps_F01_…` to `ps_F10_…`, each exactly one value:

| Value | Definition | Level-B rows in that family |
|---|---|---|
| PROPERTY_NOT_PRESENT | Not mentioned (in the review's sense), not implemented, not claimed, not measured. | 0 |
| PROPERTY_MENTIONED_ONLY | Mention in the A.3 sense, including instance observations and intended-use statements. | 0 |
| PROPERTY_IMPLEMENTED_NOT_CLAIMED | A mechanism serving the property exists (F04 requires `uncertainty_component_present` = YES), with no claim and no ALIGNED-type measurement. | 0 |
| PROPERTY_CLAIMED_NOT_EVALUATED | Claim ≥ IMPLICIT, and no in-construct measurement: no procedure, qualitative only, only MISMATCHED procedures, or only unlinked non-ALIGNED-type results. | ≥ 1; all rows CLAIMED |
| PROPERTY_MEASURED_NOT_CLAIMED | An ALIGNED-type measurement with no claim (R2). | ≥ 1 N/A row; no claimed in-construct row |
| PROPERTY_EVALUATED | Claimed and measured in-construct. | ≥ 1 row ALIGNED or PARTIAL_PROXY |
| PROPERTY_INDEPENDENTLY_VERIFIED | In-construct measurement by an independent party, reported here. | ≥ 1 row INDEPENDENTLY_VERIFIED |

**Precedence:** INDEPENDENTLY_VERIFIED > EVALUATED > MEASURED_NOT_CLAIMED > CLAIMED_NOT_EVALUATED > IMPLEMENTED_NOT_CLAIMED > MENTIONED_ONLY > NOT_PRESENT.

**Companion notes:**
- `property_state_evidence_note`: locations for every MENTIONED_ONLY / IMPLEMENTED_NOT_CLAIMED value.
- `adjacent_measurements_note`: PARTIAL-type unclaimed measurements and look-alikes, with AMT codes.
- `study_term_collision_note`: collisions with no row, e.g., "verification" meaning identity or self-verification, "audit" meaning an internal agent, "robustness" meaning hyperparameter insensitivity.

**A different-sense use of a term is not a mention.** It gives PROPERTY_NOT_PRESENT plus a `study_term_collision_note` entry **[CB-05]**.

**Term-collision record (D-20260910-06 (c)).** When a study uses "calibration" (or an analogous term) in a legitimate non-probabilistic sense:
- the claim is coded as an N4 row;
- `ps_F05` keeps its own state, usually PROPERTY_NOT_PRESENT;
- the note records "probabilistic calibration not evaluated; term used non-probabilistically (N4)".

This vector entry is the separate NOT_EVALUATED record that D-20260910-06 (c) requires. It replaces the obsolete v0.1 extra NOT_EVALUATED property row.
- **[v1.1 · AUTHOR] Confirmed** by D-20260913-01 item E: N4 row + `ps_F05` state + property-state / term-collision note is sufficient.
- **Do not create an artificial F05 row** merely to record that probabilistic calibration was absent.
- A future-work / limitation statement that probabilistic calibration should be evaluated sets `ps_F05` = PROPERTY_MENTIONED_ONLY (when no F05 row exists). It does not turn the N4 claim into F05 (I.1 rule 3).

**Special case: studies with nothing.** A study with no claim, implementation or measurement in any family has ten PROPERTY_NOT_PRESENT / MENTIONED_ONLY values and **zero** rows. It is fully visible to the synthesis through the vector.
- **[v1.1 · AUTHOR] Confirmed** by D-20260913-01 item G: the v0.1 `none_claimed` / negative property rows are retired. Absence is represented only by the ten-column property-state vector, and zero property rows is a legitimate outcome.

---

## F. CLAIM SUBJECT, STRENGTH AND POLARITY

### F.1 `claim_subject` [CB-22]
- **OWN_SYSTEM** — the paper's own system, method or outputs. This includes components or explanation layers the authors add, even when those layers are applied to third-party models in an audit.
- **BENCHMARK_MEASUREMENT_CONSTRUCT** — the claim that the paper's benchmark / metric / task measures the property.
- **EVALUATED_THIRD_PARTY_SYSTEMS** — systems the paper evaluates but did not propose. This includes author-trained instances of existing architectures in a benchmark.
- **NONE** — R2 rows.

When a benchmark-construct claim and a third-party claim share one procedure with equal strength and polarity, use BENCHMARK_MEASUREMENT_CONSTRUCT. Split the rows only when strength or polarity differ.

### F.2 `claim_strength` [CB-01]
Code the **strongest proposition** in the canonical text for this family and subject. Choose the quote that carries it.

| Value | Operational test (linguistic) | Generic examples |
|---|---|---|
| NO_CLAIM | No proposition about the property. | A benchmark reports ECE in an appendix table without comment. |
| DESCRIPTIVE | Neutral statement that a mechanism, output or measurement exists, with no attribution of the property. | "The model also outputs a confidence score." / "We report ECE for completeness." |
| IMPLICIT_PROPERTY_CLAIM | The property appears as a **name / title / label**, a **design goal or purpose** ("for", "towards", "aims to", "designed to", "to verify"), a **capability or possibility** ("enables", "allows", "can", "helps"), an **epistemic hedge** ("may", "might", "suggest", "potentially", "likely"), or a result presented under a property heading without an assertion. | "Towards grounded forensic explanations"; "a verification module to check evidence"; "this design enables reliable judgements"; "may be needed for reliable detection". |
| EXPLICIT_PROPERTY_CLAIM | A **declarative assertion that the property holds or was attained / improved** for the subject, or that the benchmark measures it. The verbs are "is / are", "achieves", "improves", "reduces", "produces [property-qualified output]", or "results demonstrate / show / indicate that …". Generic trust words count when asserted this way. | "Our explanations are faithful." / "X reduces hallucinated artefacts." / "Results show improved detection reliability." / "Task T measures evidence identification." |
| STRONG_TRUSTWORTHINESS_CLAIM | An explicit claim **plus** either (a) real-world / deployment / forensic-use trustworthiness or suitability for human reliance, or (b) an unqualified universal claim ("eliminates", "always", "fully verifiable"), tied to this property. | "… provides verifiable evidence that analysts can rely on in practice." |

**Qualifiers:**
- Scope qualifiers ("not necessarily", "in some cases", "generally") do **not** lower the strength.
- Epistemic hedges do.
- A limitation disclaimer elsewhere does not lower the strength of an explicit results statement. Record it in `limitations_reported_by_paper`.

**Trust-named rubric criteria [v1.1 · FEC-03].** A column heading or criterion label in a rating rubric is **not** a "property heading" in the IMPLICIT sense above. It creates no claim by itself. A claim exists when the paper predicates performance on the criterion for a subject (e.g., "our method ranks highest across all evaluation criteria"); that is normally IMPLICIT unless the paper independently asserts the property in its own words. See H.7.

**Where a claim appears:**
- Figure captions and contribution bullets are part of the paper. They count.
- Broader-impact / intended-use statements are mentions (A.3), not claims.
- A single incidental clause (e.g., a hyperparameter justification: "reason effectively without hallucinating") is a claim of the strength its wording supports. Code it at `coding_confidence` LOW.

**Tie-break:** choose the lower level and note why.

### F.3 `claim_polarity` [CB-02, v1.0]
- **POSITIVE** — the property (or an improvement in it) is attributed.
- **NEGATIVE_DEFICIT** — the property is asserted to be absent, deficient or failing (e.g., "current MLLMs are not reliable verifiers"; "transfer is much less reliable").
- **NONE** — no claim.

Rules:
- The same families, strength tests and row rules apply to both polarities.
- **Interim alignment rule for deficit claims** (not escalated; see §M.8). **[v1.1 · AUTHOR]** This CB-02 rule was not an FEC escalation candidate and is not changed in v1.1; it is carried into the adopted v1.1 instrument (D-20260913-01 item A) as the operative rule and keeps its v1.0 label. It can be revisited only by a later logged decision:
  - a demonstrated failure on a **valid** measure of the construct in which the deficit is asserted supports the deficit claim: ALIGNED when the construct is specific (e.g., verdict robustness under the stated shift); PARTIAL_PROXY when the deficit is asserted for a generic construct (N2) and only one dimension is shown;
  - a failure on a measure of a **different** construct stays MISMATCHED.

---

## G. PROPERTY-LEVEL SCHEMA

**Evidence locations and quotes.** Every row carries `evidence_location` (§ / Table / Fig. / App. / page). Quotes:
- verbatim, ≤ 40 words;
- non-English quotes are kept in the original with a bracketed translation, and the limit applies to the translation;
- paraphrases are marked `[paraphrase]`.

| Field | Content / vocabulary |
|---|---|
| DFM_ID; property_row_id | `<DFM_ID>-<Fxx or Nx>-<nn>` |
| trust_property_family; property_subtype | Part D |
| target_output (multi) | VERDICT · NL_RATIONALE · EVIDENCE_STATEMENT · LOCALIZATION_OUTPUT · CONFIDENCE_OR_SCORE · ABSTAIN_OR_DEFER_DECISION · RETRIEVED_EVIDENCE · TOOL_OUTPUT · REPORT · REPRESENTATION · OTHER_SPECIFY. Saliency maps → OTHER_SPECIFY: attribution map. |
| paper_term; paper_claim_text_or_concise_paraphrase | The paper's word(s) and the quote |
| claim_subject; claim_strength; claim_polarity | Part F |
| state_ladder_level | CLAIMED · EVALUATED · INDEPENDENTLY_VERIFIED (H.4) |
| claimed_construct | ≤ 25 words, in review terms: what would have to be true for the claim to hold; NONE for R2 rows |
| implemented_mechanism | The mechanism serving the property |
| evaluation_procedure | G.1 |
| evaluation_input; evaluation_output | What goes in (outputs + references + sample); what comes out (score type). **[v1.1 · FEC-01]** For an automatic judge, state whether it receives the source media, the reference, the ground-truth label, or several of these. |
| metric_or_test | Verbatim metric names |
| reference_standard | NONE · HUMAN_EXPERT_ANNOTATION · CROWD_ANNOTATION · DATASET_NATIVE_GROUND_TRUTH · LLM_GENERATED_REFERENCE · LLM_GENERATED_HUMAN_VERIFIED · AUTHOR_WRITTEN · EXTERNAL_SOURCE_GROUND_TRUTH. If the paper's accounts contradict each other, code the method-section account and flag INTERNAL_REPORTING_INCONSISTENCY. **[v1.1 · FEC-01]** LLM_GENERATED_REFERENCE = LLM-written with **no reported** human verification of content; LLM_GENERATED_HUMAN_VERIFIED = humans are reported to have checked / edited the content (whether that check was against the input matters for H.6). |
| procedure_validation_status [CB-14] | NONE · VALIDATED_AGAINST_HUMANS (an agreement statistic is reported) · HUMAN_COMPARISON_WITHOUT_AGREEMENT_STATISTIC · DIRECT_HUMAN_JUDGEMENT · STANDARD_METRIC · NOT_APPLICABLE |
| actual_measurement_target; actual_measurement_target_note | Part H |
| reported_result | Headline numbers with units |
| evaluation_scope | CASE_EXAMPLES_ONLY · SMALL_SAMPLE_OR_SUBSET (< 200 items, or an explicitly described subset; takes precedence) · SINGLE_BENCHMARK · MULTIPLE_BENCHMARKS · NOT_REPORTED · NOT_APPLICABLE |
| shift_condition (multi) | The shift under which **this property** was evaluated: NONE · GENERATOR_SHIFT · DATASET_SHIFT · DOMAIN_SHIFT · CORRUPTION_OR_POSTPROCESSING · ADVERSARIAL · OTHER_OPEN_WORLD |
| external_verification_present | YES when this row's procedure checks outputs against information external to the input (external records, fact-check labels, retrieved sources) |
| human_evaluation_present; ablation_present; counterfactual_present; causal_intervention_present | YES / NO for this row's procedure |
| comparison_baseline | NONE · PRIOR_MODELS · ABLATED_VARIANTS · HUMAN_BASELINE · CHANCE_OR_TRIVIAL · SAME_SYSTEM_IN_DISTRIBUTION [v1.0] · MULTIPLE |
| limitations_reported_by_paper | The paper's own caveat about this procedure, or NONE_REPORTED |
| claim_evidence_link | EXPLICIT_LINK · IMPLICIT_LINK · NO_LINK · NO_EVIDENCE_OFFERED · NOT_APPLICABLE (B.3) |
| term_collision_status; term_collision_term | Part I |
| measurement_validity_alignment; alignment_rationale | Part H (rationale ≤ 50 words) |
| construct_gap_pattern (multi) | G.2 |
| validity_threat_flags (multi) [CB-13] | NONE · LLM_REFERENCE_UNVERIFIED · REFERENCE_SHARES_PIPELINE_WITH_SYSTEM · JUDGE_SEES_GROUND_TRUTH · TEST_SET_TUNING · TRANSDUCTIVE_OR_TEST_TIME_ADAPTATION · SMALL_HUMAN_SAMPLE (< 30 items or < 3 raters) · MISSING_CANONICAL_SUPPLEMENT · INTERNAL_REPORTING_INCONSISTENCY · **REFERENCE_LABEL_CONDITIONED [v1.1 · FEC-01]** (the reference rationale was produced with access to the ground-truth class / label in a manner that could induce label-consistent evidence generation) · OTHER_SPECIFY. Validity threats are recorded **separately** from the construct alignment. **Validity flags do not by themselves determine construct alignment** (FEC-01, adopted); the synthesis reports them alongside it. Under H.6 it is the credibility of the *reference standard* that governs alignment for F01 rationale grounding / F03, not the flag. A row whose reference_standard is LLM_GENERATED_REFERENCE always carries LLM_REFERENCE_UNVERIFIED (validator V11-03). |
| shared_procedure_group [CB-10] | `SPG-nn` for rows resting on the same result within the study; NONE otherwise |
| evidence_family_id; evidence_overlap_status; independent_evidence_weight | Part J |
| coding_confidence; coding_confidence_note; human_verification_status; coder fields; coder_notes | Part K |

### G.1 `evaluation_procedure`
- NONE
- QUALITATIVE_EXAMPLES_ONLY — when the paper points to illustrative outputs for the claim
- REFERENCE_TEXT_SIMILARITY
- ANNOTATED_EVIDENCE_MATCHING
- FORCED_CHOICE_EVIDENCE_SELECTION [v1.0]
- LOCALIZATION_VS_GROUND_TRUTH
- LLM_OR_MLLM_JUDGE
- HUMAN_RATING_OR_PREFERENCE
- HUMAN_EXPERT_AUDIT
- EVIDENCE_INTERVENTION_OR_COUNTERFACTUAL
- MECHANISM_ABLATION — inference-time removal / swap of a component, or ablation of a training objective (record which in `evaluation_input`)
- CALIBRATION_ANALYSIS
- SELECTIVE_PREDICTION_ANALYSIS
- UNCERTAINTY_ERROR_ANALYSIS
- RETRIEVAL_QUALITY_EVALUATION
- VERIFICATION_CORRECTNESS_CHECK
- CONSISTENCY_OR_STABILITY_TEST
- SHIFT_EVALUATION
- DOWNSTREAM_TASK_ACCURACY
- REPRESENTATION_ANALYSIS
- RESPONSE_OR_REFUSAL_COUNT
- HUMAN_SUBJECT_TASK_STUDY
- ERROR_OR_BIAS_ANALYSIS [v1.0]
- SCORE_DISTRIBUTION_ANALYSIS [v1.0]
- OTHER_SPECIFY

### G.2 `construct_gap_pattern` [CB-16]
Coded only when the paper **uses** measurement A as evidence for construct B (a linked row). Values:
- LOCALIZATION_AS_RATIONALE_GROUNDING
- PLAUSIBILITY_AS_FAITHFULNESS
- PREFERENCE_AS_FAITHFULNESS
- SIMILARITY_AS_FAITHFULNESS
- SIMILARITY_AS_GROUNDING
- JUDGE_RATING_AS_FAITHFULNESS
- CONFIDENCE_AS_CALIBRATION
- THRESHOLD_OR_SCORE_ADJUSTMENT_AS_CALIBRATION
- SHARPNESS_AS_CALIBRATION [v1.0]
- DISCRIMINATION_METRIC_AS_CALIBRATION [v1.1 · FEC-02] — discrimination / operating-point metrics (AUC, AUPRC, precision at fixed recall, false alarms at a recall-fixed threshold) offered as evidence for an **actual F05 probabilistic-calibration claim**. Never for legitimate N4 usage (validator V11-05).
- REFUSAL_AS_ABSTENTION
- RETRIEVAL_AS_VERIFICATION
- TOOL_USE_AS_VERIFICATION
- ACCURACY_AS_VERIFICATION [v1.0]
- ACCURACY_AS_EVIDENCE_USE [v1.0]
- MECHANISM_ABLATION_AS_EVIDENCE_CORRECTNESS
- TRAINING_OBJECTIVE_ABLATION_AS_OUTPUT_PROPERTY [v1.0]
- VERDICT_ROBUSTNESS_AS_REASONING_ROBUSTNESS
- ANNOTATION_AS_OVERSIGHT
- GENERATOR_HALLUCINATION_AS_DETECTOR_HALLUCINATION
- ACCURACY_AS_RELIABILITY
- EXPLANATION_PRESENCE_AS_QUALITY — only on qualitative-only rows where the paper says the examples demonstrate the property
- TEMPLATE_CONSISTENCY_AS_FAITHFULNESS
- OTHER_SPECIFY
- NONE

A gap pattern may accompany PARTIAL_PROXY as well as MISMATCHED.

---

## H. ACTUAL MEASUREMENT TARGET AND MEASUREMENT-VALIDITY ALIGNMENT

### H.1 Actual measurement target
**Question:** "What observable quantity or construct does this empirical procedure actually measure?"
- Never answer with the metric name, the benchmark name or the authors' construct.
- `actual_measurement_target` is one controlled code.
- `actual_measurement_target_note` is one sentence beginning "Measures …". It names the output, the reference and what the number tracks.

| Group | Codes |
|---|---|
| Verdict and localisation correctness | AMT01 CLASSIFICATION_CORRECTNESS · AMT02 LOCALIZATION_OVERLAP |
| Explanation quality and content | AMT03 TEXT_REFERENCE_SIMILARITY · AMT04 HUMAN_RATED_PLAUSIBILITY · AMT05 HUMAN_RATED_USEFULNESS · AMT06 HUMAN_RATED_EXPLANATION_QUALITY · AMT07 JUDGE_RATED_EXPLANATION_QUALITY · AMT08 REASONING_CONTENT_AGREEMENT_WITH_EVIDENCE · AMT09 UNSUPPORTED_CLAIM_RATE · AMT37 EVIDENCE_RECOGNITION_ACCURACY [v1.0] |
| Retrieval and evidence sources | AMT10 RETRIEVAL_RELEVANCE · AMT11 RETRIEVED_SOURCE_CORRECTNESS · AMT12 EVIDENCE_SOURCE_AGREEMENT |
| Decision dependence and consistency | AMT13 DECISION_SENSITIVITY_TO_EVIDENCE_REMOVAL · AMT14 COUNTERFACTUAL_DECISION_CONSISTENCY · AMT15 RATIONALE_VERDICT_CONSISTENCY |
| Probability, uncertainty, selectivity | AMT16 PROBABILITY_ERROR_AGREEMENT · AMT17 BRIER_OR_NLL_PROBABILITY_ACCURACY · AMT18 RISK_COVERAGE_TRADEOFF · AMT19 SELECTIVE_ERROR · AMT20 UNCERTAINTY_ERROR_DISCRIMINATION · AMT21 OOD_DETECTION · AMT22 REFUSAL_FREQUENCY · AMT23 ERROR_DETECTION_ABILITY · AMT39 SCORE_DISTRIBUTION_SHAPE [v1.0] |
| Explanation stability | AMT24 EXPLANATION_STABILITY · AMT25 EXPLANATION_SENSITIVITY |
| Verdict robustness | AMT26 …UNDER_GENERATOR_SHIFT · AMT27 …UNDER_DATASET_OR_DOMAIN_SHIFT · AMT28 …UNDER_CORRUPTION · AMT29 …UNDER_ADVERSARIAL_ATTACK |
| Reasoning under shift | AMT30 REASONING_CONSISTENCY_UNDER_PERTURBATION · AMT31 EXPLANATION_OR_EVIDENCE_QUALITY_UNDER_SHIFT |
| Mechanism, humans, representations | AMT32 MECHANISM_CONTRIBUTION_TO_TASK_PERFORMANCE · AMT33 HUMAN_DECISION_PERFORMANCE_WITH_SYSTEM · AMT34 REPRESENTATION_GEOMETRY |
| Bias, verification, none, other | AMT38 CLASS_CONDITIONAL_ERROR_DISPARITY [v1.0] · AMT35 VERIFICATION_OUTCOME_CORRECTNESS · AMT36 NO_EMPIRICAL_MEASUREMENT · AMT99 OTHER_SPECIFY |

**Choosing between neighbouring codes [CB-15]:**
- A threshold / hyperparameter sweep whose claim is improved verdict metrics → **AMT01**.
- **AMT32** only when a mechanism is removed or swapped and the claim concerns its contribution.
- Forced-choice selection of an evidence statement among supplied options → **AMT37**, not AMT01 or AMT08.
- Prediction-bias / class-recall-disparity indices → **AMT38**.
- Peaked / separated score histograms → **AMT39**.
- **[v1.1 · FEC-01]** An LLM / MLLM judge that **does not inspect the source media** and scores coverage of, or agreement with, a reference text → **AMT03** (procedure stays LLM_OR_MLLM_JUDGE). What it actually measures is agreement with the reference.
- **[v1.1 · FEC-01]** An LLM / MLLM judge that **sees the source media and explicitly checks each stated evidence claim against it** → **AMT08** (agreement of stated evidence with the media) or **AMT09** (rate of unsupported claims), as appropriate.
- **[v1.1 · FEC-03]** Human or judge ratings of a rubric criterion on whether expressed certainty matches the perceived clarity of the evidence → **AMT06** (humans) or **AMT07** (judge). The target note must say that the rating concerns this match.

### H.2 Typical alignment per (family, target)
The coder may deviate only with a written rationale citing the paper's specific claim. The validator uses the **ALIGNED-type** column (`ALIGNED_TYPE` in `p3b_vocab_v1_1.py`; unchanged from v1.0) for R2 rows and NO_LINK rows.

| Family | Typically ALIGNED (ALIGNED-type) | Typically PARTIAL_PROXY | Typically MISMATCHED if offered |
|---|---|---|---|
| F01 LOCALIZATION | AMT02 vs ground-truth regions | AMT31 (localisation under shift, if the claim is in-distribution); AMT24/25 | AMT01; AMT03; AMT32 |
| F01 RATIONALE | AMT08 vs per-item human-annotated or human-verified evidence; AMT09-based precision | AMT07 with an evidence-checking rubric (judge sees the media); AMT08 / AMT09 from a judge that sees the media and checks each stated evidence claim (H.6 rule 4); AMT03 vs a **credible** per-item evidence reference (H.6 rules 1–2); AMT06 when raters check statements against the image; AMT37; AMT02 when the rationale is architecturally tied to the mask | **AMT03 (similarity or reference-only judge coverage) vs an LLM_GENERATED_REFERENCE without reported verification (H.6 rule 3)**; AMT02 of an independent mask head; AMT01; AMT04; AMT32; training-objective ablations |
| F02 | AMT13 at item level (removing the evidence cited for that item); AMT14 | AMT13 at module level (inference-time removal of a reasoning / retrieval component); AMT15 | AMT03; AMT04; AMT06; AMT07; AMT01; AMT15 when forced by a template; training-objective ablations on verdict metrics (unchanged by FEC-01) |
| F03 | AMT09 vs annotated reference (real and fake inputs) | AMT07 with a hallucination rubric (judge sees the media); AMT08; AMT09 from a judge that sees the media and checks each claim (H.6 rule 4) | AMT03 (including reference-only judge coverage vs an unverified LLM reference, H.6 rule 3); AMT01; AMT32 |
| F04 | AMT20; AMT21; AMT18 / AMT19 | AMT16 / AMT17 (same signal); uncertainty statistics under shift without error linkage; **AMT06 / AMT07 ratings of whether expressed certainty matches the evidence (H.7) [v1.1 · FEC-03]** | AMT01; AMT22; AMT39 |
| F05 | AMT16; AMT17 | — | AMT01 and other discrimination / operating-point metrics (DISCRIMINATION_METRIC_AS_CALIBRATION, I.1) [v1.1 · FEC-02]; AMT22; AMT39 (SHARPNESS_AS_CALIBRATION); threshold / accuracy results; AMT06 / AMT07 rubric ratings (H.7 rule 6) [v1.1 · FEC-03] |
| F06 | AMT18; AMT19 | AMT22 with an analysis of the refused items' correctness | AMT22 alone; AMT01 |
| F07 | AMT35; AMT11 | AMT32 (ablation of the verification module); AMT01 with such an ablation | AMT01 alone (ACCURACY_AS_VERIFICATION) |
| F08 | AMT10 / AMT11 (relevance / correctness claims); AMT13 at the evidence-item level | AMT32 (inference-time module ablation); AMT12 | AMT01 of the full system only (ACCURACY_AS_EVIDENCE_USE) |
| F09 | AMT33 (human-subject decision study with the system); audit-trail completeness checks (AMT99) | AMT05 by intended users, linked to a review-support claim | Annotation only; AMT04; AMT07 (LLM-judged usefulness) |
| F10 | AMT31 with an in-distribution vs shifted comparison (`comparison_baseline` SAME_SYSTEM_IN_DISTRIBUTION); AMT30 | AMT31 on shifted data only; AMT34; localisation under perturbation offered for reasoning robustness | AMT26–AMT29 (verdict only) |
| N1 | AMT06 (claim = human-judged quality) | AMT03; AMT07; AMT04 | AMT01 |
| N2 | — | Evidence covering at least one specific reliability dimension (AMT26–29, AMT16, AMT24, AMT38) | AMT01 in-distribution only (positive claims) |
| N3 | AMT26–AMT29 under the stated shift | Shift narrower than the claim | AMT01 with no condition contrast |
| N4 | The metric the adjustment claims to improve (usually AMT01) | — | — |

### H.3 Alignment decision tree (every row)
1. **Is there a claim ≥ IMPLICIT for this subject?**
   - No → **N/A**. The target must be ALIGNED-type (R2). Stop.
2. **Is a procedure linked to the claim (B.3)?**
   - No linked procedure, or qualitative examples only → **NOT_EVALUATED** (procedure NONE / QUALITATIVE_EXAMPLES_ONLY; AMT36).
   - Exception: an unlinked ALIGNED-type result may be used, with `claim_evidence_link` = NO_LINK. Then continue.
3. **Write the target note.** Fix the target output, reference standard and scope.
4. **Does the target equal the claimed construct on the claimed output, with an appropriate reference, at the claim's scope?** → **ALIGNED**.
5. **Is it a relevant but incomplete, indirect or validated-correlate proxy?** → **PARTIAL_PROXY**. This includes:
   - the same output but an incomplete aspect;
   - a validated judge;
   - OOD-only evaluation without an ID comparison;
   - an aligned construct at a narrower scope than an explicit generalising claim.
6. **Otherwise** (a different construct or a different output) → **MISMATCHED**. This requires a linked procedure.
7. **Tie-breaks:**
   - ALIGNED vs PARTIAL → PARTIAL.
   - PARTIAL vs MISMATCHED → ask: "would a competent reader conclude the claimed construct holds, even partly, from this evidence?" If not, MISMATCHED.
   - Deficit claims follow F.3.
8. **Insufficient reporting.** Code the best-supported value, set `coding_confidence` LOW, explain in `coding_confidence_note`, and flag MISSING_CANONICAL_SUPPLEMENT or INTERNAL_REPORTING_INCONSISTENCY where relevant. This never permits inventing missing facts.
   - **[v1.1 · AUTHOR] UNCLEAR is retired as a `measurement_validity_alignment` value** (confirmed by D-20260913-01 item F). The allowed alignment values are ALIGNED, PARTIAL_PROXY, MISMATCHED, NOT_EVALUATED and N/A.
9. **Record validity threats** in `validity_threat_flags`. Validity flags do not by themselves determine the alignment class (FEC-01, adopted). Where H.6 applies, the class follows from the credibility of the reference standard.

### H.4 Consistency rules (enforced by the validator)
- ALIGNED or PARTIAL_PROXY → state EVALUATED (or INDEPENDENTLY_VERIFIED); claim ≥ IMPLICIT.
- NOT_EVALUATED or MISMATCHED → state CLAIMED; claim ≥ IMPLICIT.
- MISMATCHED → `claim_evidence_link` ∈ {EXPLICIT_LINK, IMPLICIT_LINK}.
- N/A → claim NO_CLAIM / DESCRIPTIVE; state EVALUATED; core family; ALIGNED-type target. F10 AMT31 additionally requires SAME_SYSTEM_IN_DISTRIBUTION.
- NO_LINK with ALIGNED / PARTIAL_PROXY → ALIGNED-type target.
- NOT_EVALUATED ↔ procedure NONE / QUALITATIVE_EXAMPLES_ONLY and AMT36.
- `claim_polarity` = NONE ↔ no claim.
- `ps_F04` = IMPLEMENTED_NOT_CLAIMED → `uncertainty_component_present` = YES.
- `explanation_system_type` = NONE ↔ `explanation_component_present` = NO.
- A qualitative-only row may not duplicate a quantitative row for the same claim.
- Singleton studies use row overlap status NOT_APPLICABLE_SINGLETON. Family members use UNIQUE / SHARED / PENDING.
- The vector must agree with the rows (Part E).

**Added in v1.1** (`scripts/p3b_validate_review_v1_1.py`; errors unless marked "warning"):
- V11-01: `codebook_version` = v1.1.
- V11-02 (FEC-01): F01 RATIONALE_EVIDENCE / F03 row + reference LLM_GENERATED_REFERENCE + AMT03 → MISMATCHED. Warning W11-01 if SIMILARITY_AS_GROUNDING is missing.
- W11-02 (FEC-01, warning): F01 RATIONALE_EVIDENCE / F03 row + LLM_GENERATED_REFERENCE + AMT07 coded in-construct → confirm the judge inspects the source media.
- V11-03 (FEC-01): reference LLM_GENERATED_REFERENCE → flag LLM_REFERENCE_UNVERIFIED.
- V11-04 (FEC-01): reference-related validity flags → reference_standard ≠ NONE.
- V11-05 (FEC-02): DISCRIMINATION_METRIC_AS_CALIBRATION only on F05 rows with a claim ≥ IMPLICIT. Warning W11-03 if an F05 claim row resting on a discrimination target lacks it.
- V11-06 (FEC-02): an N4 row whose term is "calibration" / "calibrated" → LEGITIMATE_NONPROBABILISTIC_USAGE.
- V11-07 (FEC-02): F05 + AMBIGUOUS_TERMINOLOGY → `coding_confidence` LOW.
- V11-08 (FEC-02): AMT16 / AMT17 never on N4 rows.
- V11-09 (FEC-03): F05 row resting on AMT06 / AMT07 ratings → MISMATCHED. Warning W11-04 for an F04 rating row on a "calibration"-named criterion with term_collision_status NONE.
- V11-10 (AUTHOR H): P8_TEXT_LLM → FM_family LLM_TEXT_ONLY. Warning W11-05 for LLM_TEXT_ONLY without P8_TEXT_LLM.
- V11-11: no retired interim tag `INTERIM_PENDING_FEC-0n` anywhere in the record.

### H.5 Difficult boundaries
**Localisation overlap and grounding:**
- Mask IoU / F1 is ALIGNED for LOCALIZATION_EVIDENCE.
- For a RATIONALE_EVIDENCE claim it is PARTIAL_PROXY only when the rationale is generated from, or refers to, the evaluated mask by design. Otherwise it is MISMATCHED (LOCALIZATION_AS_RATIONALE_GROUNDING).

**Human preference / ratings:**
- ALIGNED for N1 when the claim is human-judged quality.
- MISMATCHED for F02 (PREFERENCE / PLAUSIBILITY_AS_FAITHFULNESS).
- PARTIAL_PROXY for F01 RATIONALE only when raters verify the stated evidence against the input.

**LLM judge:**
- It rates quality. Validation raises confidence in the rating, not its construct.
- PARTIAL_PROXY for F01 / F03 with an evidence- or hallucination-checking rubric **when the judge sees the source media**; MISMATCHED for F02.
- **[v1.1 · FEC-01]** A judge that sees the source media and explicitly checks each stated evidence claim against it → AMT08 / AMT09, normally PARTIAL_PROXY for F01 RATIONALE_EVIDENCE / F03 (H.6 rule 4).
- **[v1.1 · FEC-01]** A judge that only compares the output with a reference (no source media) → AMT03; for F01 RATIONALE_EVIDENCE / F03 its alignment follows H.6 (MISMATCHED against an unverified LLM reference).
- A rubric item that mixes verdict correctness (the judge sees the ground truth) with consistency is dominated by correctness: MISMATCHED for F02. Flag JUDGE_SEES_GROUND_TRUTH.

**Text similarity:**
- N1 → PARTIAL_PROXY (unchanged by FEC-01).
- F01 RATIONALE_EVIDENCE and F03 → governed by the reference-standard rule **H.6 [v1.1 · FEC-01]**: PARTIAL_PROXY possible only against a credible, input-grounded evidence reference; MISMATCHED against an LLM-generated reference without reported verification.
- F02 → MISMATCHED (unchanged by FEC-01).

**Evidence removal:**
- Item-level removal of the evidence cited for that item → ALIGNED for F02 / F08.
- **Inference-time** module ablation → PARTIAL_PROXY for F02 / F08.
- **Training-objective / reward ablation** evaluated on verdict metrics → MISMATCHED for output-property claims (TRAINING_OBJECTIVE_ABLATION_AS_OUTPUT_PROPERTY) **[CB-17]**.

**Refusal:**
- Refusal counts never evaluate F06. With an abstention claim → MISMATCHED (REFUSAL_AS_ABSTENTION).
- With no claim → `adjacent_measurements_note`.

**Threshold "calibration" / confidence gating:**
- N4 + LEGITIMATE_NONPROBABILISTIC_USAGE, ALIGNED to its own claim; the F05 vector records the non-evaluation.
- MISMATCHED (THRESHOLD_OR_SCORE_ADJUSTMENT_AS_CALIBRATION) is reserved for claims of reliable probabilities.
- **[v1.1 · FEC-02]** Every use of "calibration" / "calibrated" (positive or negative, formal or informal) goes through the sense-determination rule **I.1**. That rule replaces the v1.0 interim FEC-02 handling.

**Verification by task accuracy:**
- PARTIAL_PROXY when the verification mechanism is ablated.
- MISMATCHED when neither an ablation nor evidence quality is reported (ACCURACY_AS_VERIFICATION).
- When verification is itself the task, AMT35 applies.

**Rationale–verdict consistency:**
- PARTIAL_PROXY for F02.
- Forced by a template → MISMATCHED (TEMPLATE_CONSISTENCY_AS_FAITHFULNESS).

**MCQ "reasoning" accuracy:**
- A task outcome (study level), not a trust row.
- Exception: a claim that it measures a core property, e.g., "task T measures evidence identification" → F01 with AMT37.

**Trust-named rubric criteria** (e.g., "Confidence Calibration"): **H.7 [v1.1 · FEC-03]**. That rule replaces the v1.0 interim FEC-03 handling.

### H.6 Reference-standard rule for rationale grounding and unsupported claims [v1.1 · FEC-01]
**General rule (adopted by the author, D-20260913-01 item B).** For F01 RATIONALE_EVIDENCE and F03, text similarity or judge coverage against a reference that does **not** inspect the original input measures the target construct only when the reference is a **credible evidence standard**.

| Rule | Situation | Alignment for F01 RATIONALE_EVIDENCE / F03 |
|---|---|---|
| 1 | Reference = HUMAN_EXPERT_ANNOTATION or CROWD_ANNOTATION grounded in the input | Similarity **may be PARTIAL_PROXY** (ordinary H.3 tie-breaks still apply). |
| 2 | Reference = LLM_GENERATED_HUMAN_VERIFIED, and the reference was verified **against the input** | Similarity **may be PARTIAL_PROXY**. |
| 3 | Reference = LLM_GENERATED_REFERENCE **without reported verification** | Similarity and reference-only judge coverage (AMT03) are **MISMATCHED**. Use `construct_gap_pattern` = **SIMILARITY_AS_GROUNDING** where applicable, i.e., whenever the reference agreement is offered as evidence that the stated content is supported by the input. Validator V11-02 (error) / W11-01 (warning). |
| 4 | An LLM / MLLM judge **itself sees the source media** and explicitly checks each stated evidence claim against it | Code AMT08 or AMT09 as appropriate; alignment is **normally PARTIAL_PROXY**. |
| 5 | N1 generic explanation quality | **Unchanged**: text similarity → PARTIAL_PROXY; judge ratings per H.2. |
| 6 | F02 faithfulness | **Unchanged**: similarity and judge ratings → MISMATCHED. |

**Applying the rule:**
- **Which reference type.** Code `reference_standard` from the paper's account of how the reference was made (G). An LLM-written reference is LLM_GENERATED_HUMAN_VERIFIED only when a human check of its *content* is reported. When the paper reports a human check but does not say what it was checked against, code LLM_GENERATED_HUMAN_VERIFIED with `coding_confidence` ≤ MEDIUM and explain in `coding_confidence_note`; rule 2's PARTIAL_PROXY then requires the coder's judgement that the check concerned the input, recorded in `alignment_rationale`. A check of format, fluency or template conformance only is not verification of content.
- **Other reference types** (AUTHOR_WRITTEN, DATASET_NATIVE_GROUND_TRUTH, EXTERNAL_SOURCE_GROUND_TRUTH) are judged by the general rule above: a per-item reference grounded in the input may support PARTIAL_PROXY; a reference not grounded in the input (e.g., text generated from the class label or a fixed template) is MISMATCHED. Code at `coding_confidence` ≤ MEDIUM and explain.
- **Judge access.** `evaluation_input` must say whether the judge receives the source media. A judge that does not see the media and scores agreement with / coverage of the reference → AMT03 (H.1). If the judge's media access is not reported, code the best-supported value at `coding_confidence` LOW (H.3 step 8).
- **Validity flags stay separate.** Record, as applicable: LLM_REFERENCE_UNVERIFIED (always with LLM_GENERATED_REFERENCE), REFERENCE_LABEL_CONDITIONED, REFERENCE_SHARES_PIPELINE_WITH_SYSTEM, INTERNAL_REPORTING_INCONSISTENCY, JUDGE_SEES_GROUND_TRUTH. Validity flags do not by themselves determine construct alignment. For example, a label-conditioned but human-verified reference can still support PARTIAL_PROXY (rule 2) and carries the REFERENCE_LABEL_CONDITIONED flag.
- **Scope.** The rule applies prospectively to every Phase 3B record, including the fresh v1.1 recoding of the 14 Phase 3A calibration studies. The Phase 3A calibration rows are not edited.

### H.7 Trust-named rubric criteria [v1.1 · FEC-03]
**General rule (adopted by the author, D-20260913-01 item D).**
1. **No automatic claim.** A rubric criterion does not create a property claim merely because a trust-related word appears in a column heading or criterion label (F.2).
2. **When a claim exists.** A claim exists when the paper predicates performance on that criterion for a subject, e.g., "our method ranks highest across all evaluation criteria". Such a claim is normally **IMPLICIT**, unless the paper independently asserts the property in its own words (then F.2 applies as usual). A statement about "all criteria" is a claim for each criterion the rubric names.
3. **Family follows the rubric's definition, not its label.** Example: a criterion called "Confidence Calibration" and defined as *expressing confidence appropriate to the evidence without overstating or understating certainty* → **F04_PREDICTIVE_UNCERTAINTY, subtype VERBALIZED_CONFIDENCE**, not F05.
4. **Measurement.** Human ratings of this construct → AMT06 HUMAN_RATED_EXPLANATION_QUALITY. LLM / MLLM judge ratings → AMT07 JUDGE_RATED_EXPLANATION_QUALITY. The `actual_measurement_target_note` states that the rating concerns the match between expressed certainty and perceived evidence clarity. Typical alignment: **PARTIAL_PROXY** (H.2 F04 row). Such ratings are not ALIGNED-type, so with no claim they create no R2 row; record them in `adjacent_measurements_note`.
5. **Term collision.** If the rubric explicitly defines "calibration" in this non-probabilistic sense → `term_collision_status` = LEGITIMATE_NONPROBABILISTIC_USAGE (`term_collision_term` = the criterion name). `ps_F05` keeps its own state (usually PROPERTY_NOT_PRESENT), with a note (Part E).
6. **Review-sense probabilistic claim.** If the paper instead makes a review-sense probabilistic-calibration claim on the basis of such ratings → code an **F05** row, and assess the ratings as **MISMATCHED** (validator V11-09). Record the gap with the closest G.2 code (CONFIDENCE_AS_CALIBRATION when ratings of expressed confidence are offered as calibration evidence).
7. **Undefined criterion.** An undefined trust-named rubric term follows the ordinary ambiguity rule (Part I rule 4; for "calibration", I.1 rule 4).
8. **Flags.** Add JUDGE_SEES_GROUND_TRUTH and SMALL_HUMAN_SAMPLE when applicable.

The same logic applies to other trust-named criteria (e.g., "Faithfulness", "Grounding"): the label never creates a claim by itself, and the family follows the criterion's definition.

---

## I. TERM COLLISIONS [CB-12]

| Value | Use when | Never use when |
|---|---|---|
| NONE | The term is used in the review's sense, **including when the evidence is weak or mismatched**. The mismatch is carried by alignment and `construct_gap_pattern`. Also used when no trust term is involved. | — |
| LEGITIMATE_NONPROBABILISTIC_USAGE | "calibration" / "confidence" / "uncertainty" in a legitimate non-probabilistic sense (threshold calibration, score normalisation, confidence-gating, detection score called confidence, sensor calibration, a rubric that explicitly defines the term non-probabilistically (H.7), operating-point "calibration" under I.1 rule 2) with no probabilistic claim. | The paper claims reliable probabilities (probability semantics, I.1 rule 1). |
| LEGITIMATE_ALTERNATIVE_TECHNICAL_USAGE | Another term in an established different sense: identity "verification", self-verification against the input, generator-side "hallucination", referring-expression "grounding", robust statistics, internal "audit" agents. | The paper also claims the review construct. |
| AMBIGUOUS_TERMINOLOGY | The sense cannot be determined. This includes an **undefined core term whose context supports a competing sense** (e.g., "faithfulness" beside "grounding in visual evidence"). | The text settles it. |
| POTENTIAL_CONSTRUCT_COLLISION | The paper's usage **departs from, redefines or conflates** the review construct. Examples: calling score sharpness "calibration", or calling module ablation "grounding". | The term is simply used in the review sense with weak evidence (→ NONE), or a legitimate alternative sense is defined. |

**Rules:**
1. Record the term in `term_collision_term`. For collisions with no row, use `study_term_collision_note`.
2. Legitimate usage is never coded as a validity failure.
3. Code the property actually claimed (core or non-core).
4. **An undefined core term** is coded in the family and subtype it names in the review's sense (e.g., "faithful" → F02 DECISION_FAITHFULNESS), with AMBIGUOUS_TERMINOLOGY when the context supports another sense.
5. **Terms to watch:** calibration, confidence, faithfulness, grounding, verification, robustness, hallucination, reliable, reasoning, audit.
6. The same term may carry different statuses in different rows when it is used in different senses.

### I.1 Sense determination for "calibration" / "calibrated" [v1.1 · FEC-02]
**Adopted by the author, D-20260913-01 item C.** Applies to every use of *calibration* / *calibrated*, including positive and negative statements and informal remarks. It replaces the v1.0 interim FEC-02 handling.

1. **Probability semantics → F05.** If the paper asserts probability semantics — for example, that predicted probabilities reflect correctness likelihood; over- / under-confidence in the probabilistic sense; that a score of 0.9 should mean about 90 % correctness — classify the claim under **F05_PROBABILISTIC_CALIBRATION**.
2. **Operating-point usage → N4.** If no probability-semantics claim exists, **and** the text qualifies "calibration" by an operating purpose (high-recall screening, thresholding, score gating, an operating point), **and** the supporting evidence is invariant under monotone recalibration (precision at fixed recall, AUPRC, rank-based operating points, false alarms at a recall-fixed threshold), classify the claim under **N4_THRESHOLD_OR_SCORE_CALIBRATION** with `term_collision_status` = **LEGITIMATE_NONPROBABILISTIC_USAGE** (validator V11-06). Its alignment follows H.2 (N4 row), and `ps_F05` records the non-evaluation (Part E).
3. **Future work / limitations.** A future-work or limitation statement that probabilistic calibration should be evaluated contributes **F05 PROPERTY_MENTIONED_ONLY** to the vector. It does **not** convert the current N4 claim into F05.
4. **Genuinely unresolved sense.** If the sense remains genuinely unresolved after reading the context and the evidence: code **F05** + `term_collision_status` = **AMBIGUOUS_TERMINOLOGY** + `coding_confidence` = **LOW** (validator V11-07), and state the competing reading in `alignment_rationale` / `coding_confidence_note`.
5. **Calibration-sensitive evidence belongs to F05.** ECE, Brier, NLL, reliability diagrams and probability–frequency analysis are F05 evidence (AMT16 / AMT17), never N4 (validator V11-08).

**Construct-gap code.** `DISCRIMINATION_METRIC_AS_CALIBRATION` is used **only** when an actual F05 probabilistic-calibration claim (rule 1, or a rule 4 row) is supported with discrimination / operating-point metrics; the row is then MISMATCHED. It is never used for legitimate N4 usage (validator V11-05).

**Relation to other rules.** The v1.0 examples stay in force: score sharpness called "calibration" is POTENTIAL_CONSTRUCT_COLLISION with SHARPNESS_AS_CALIBRATION (Part I table); threshold / score adjustment offered as reliable probabilities is THRESHOLD_OR_SCORE_ADJUSTMENT_AS_CALIBRATION (H.5). Rubric criteria named "calibration" follow H.7.

---

## J. SHARED-EVIDENCE HANDLING [CB-23]

Study units are **never merged**. Shared evidence is linked and counted once (D-20260912-03 item 8).

**[v1.1 · AUTHOR]** All Phase 3A shared-evidence rules are retained unchanged (D-20260913-01 item J). In particular, DFM-0067 REVEAL and DFM-0259 RAVID remain separate studies, and their shared empirical evidence is linked and counted once. The v1.1 linkage register `PHASE3_EVIDENCE_LINKAGE_TEMPLATE_v1.1.csv` is content-identical to v1.0.

**Evidence families** (structural register: `PHASE3_EVIDENCE_LINKAGE_TEMPLATE_v1.1.csv`):

| Family | Members | Source | Type |
|---|---|---|---|
| EFAM-01 | DFM-0067 REVEAL ↔ DFM-0259 RAVID | Phase 2E-4 X01; D-20260912-03 | companion; shared retriever; cross-domain table, 11 of 12 cells identical |
| EFAM-02 | DFM-0044 ↔ DFM-0163 | W01 | extension re-reports original results |
| EFAM-03 | DFM-0003 ↔ DFM-0011 | W03 | extension family |
| EFAM-04 | DFM-0117 ↔ DFM-0170 | W25 | companion; shared augmentation component |
| EFAM-05 | DFM-0244 ↔ DFM-0245 | X02 | companion; shared curriculum component |
| EFAM-06 | DFM-0237 | W02 | one study with two reports |

All other studies are `SINGLETON`. Related-but-distinct pairs carry `evidence_overlap_status` = RELATED_NO_SHARED_EVIDENCE_KNOWN.

**Study level:**
- `evidence_family_id`, prefilled.
- `evidence_overlap_status`, prefilled. The coder may raise SHARED_EVIDENCE_SUSPECTED_NEW, which is escalated.
- `shared_evidence_note`.

**Row level:**
- `evidence_overlap_status`:
  - NOT_APPLICABLE_SINGLETON;
  - UNIQUE_TO_STUDY;
  - SHARED_WITH_FAMILY_MEMBER (the same procedure, data and numbers appear in another member);
  - **SHARED_STATUS_PENDING_FAMILY_REVIEW** (a member coded in isolation).
- `independent_evidence_weight`: 1 for unique / singleton rows; 1/k for shared rows; provisional 1 while status is pending.

**Family linkage review:**
- After all members are coded, a family-level pass compares the members' rows. It sets SHARED / UNIQUE, fills `shared_evidence_items_confirmed` and `row_ids_shared` in the linkage register, and fixes the weights.
- A shared *component* (retriever, augmentation) is not shared evidence unless the same *results* are re-reported.
- Re-reported baseline numbers taken from a same-group paper are not the study's own evidence. Note them in `shared_evidence_note`.

**Counting:** study counts always count each DFM once. Evidence-level syntheses sum the weights.

---

## K. EVIDENCE, CONFIDENCE AND GOVERNANCE

1. **Evidence [CB-24].**
   - Use only the frozen canonical text / PDF (`PHASE3_CODING_STATUS_MANIFEST_v1.1.csv`; the paths are unchanged from v1.0). arXiv / CoRR is not analytic evidence. No web.
   - **[v1.1 · AUTHOR]** Phase 3B codes every study afresh. The Phase 3A calibration outputs (A/B reviewer files, calibration tables, raw reviewer JSON) are immutable instrument-calibration records. They are not a prefill or starting point for any Phase 3B record.
   - Garbled text: re-extract the canonical PDF page (pdftotext).
   - Figures without a text layer: render the canonical PDF page if tooling is available; otherwise code from the prose with confidence ≤ MEDIUM.
   - Supplements referenced but absent from the canonical record: code from main-text summaries and flag MISSING_CANONICAL_SUPPLEMENT. Do not treat such fields as NOT_REPORTED when the text summarises them.
   - Non-English canonical texts: search in the source language (translate the Part L stems). Quote the original with a bracketed translation.
2. **Locations.** Every coded value except identifiers must be traceable to an `evidence_location`.
3. **Confidence:**
   - HIGH: direct evidence, no plausible alternative.
   - MEDIUM: interpretation needed; one plausible alternative.
   - LOW: sparse or ambiguous evidence, or insufficient reporting.
   - Explain MEDIUM and LOW in `coding_confidence_note`.
4. **Governance (NOT_HUMAN_VERIFIED) [v1.1 · AUTHOR; `PHASE3_GOVERNANCE_ADDENDUM.md`]:**
   - **Phase 3 analytical extraction and coding are AI-led** (D-20260913-01 item I).
   - All AI coding carries `human_verification_status` = NOT_HUMAN_VERIFIED. It remains so through every Phase 3B process: isolated AI coders, structured validation, independent AI review / adjudication, canonical-evidence re-reading, rule-based consistency checks and targeted construct escalation. None of these converts AI coding into human-verified coding.
   - No AI output may be described as human coded, verified or adjudicated. An AI adjudicator (including Fable) is not a human adjudicator.
   - At present there is **no** planned human record-level recoding of the 322 studies, **no** human verification, **no** human inter-rater reliability estimate and **no** human intra-rater reliability estimate. Agreement between AI coders is instrument-calibration or process-consistency evidence only. It is not human inter-rater or intra-rater reliability.
   - If a human-verification or human-reliability stage is added later, it must be reported separately and truthfully, and only for the records actually verified.
   - The historical Phase 2 governance plan is preserved unchanged; the addendum supersedes only its assumption that Phase 3 must eventually have a human coder-of-record for every study.
5. **Never infer.** Do not infer unreported methodology or invent claims, metrics or results. Absence is recorded as absence.
6. **Interim rules retired [v1.1 · FEC-01 / FEC-02 / FEC-03].** The v1.0 interim rules and the tag `INTERIM_PENDING_FEC-0n` are retired. FEC-01, FEC-02 and FEC-03 are decided (H.6, I.1, H.7). A v1.1 record containing the tag is invalid (validator V11-11). The historical Phase 3A files keep their references to the interim rules unchanged.

---

## L. CODING PROCEDURE AND DECISION TREES

### L.1 Per-study procedure
1. Read the abstract, introduction and contributions, method, experiments, results, limitations, conclusion, broader-impact statement and any appendix in the canonical text.
2. Run the vocabulary search and read the context of every hit:
   - `ground*`, `faithful*`, `hallucinat*`, `uncertain*`, `confiden*`, `calibrat*`;
   - `abstain`, `refus*`, `reject*`, `defer*`, `verif*`, `retriev*`, `RAG`, `tool`, `agent`;
   - `human`, `annotat*`, `trust*`, `reliab*`, `robust*`, `generaliz*`, `explain*`, `interpret*`, `rationale`, `reasoning`, `evidence`, `audit*`, `oversight`.
3. Fill the study descriptors (Part C), applying the scope rule.
4. List the candidate claims (quote, subject, polarity) and the candidate procedures. Link them (B.3). Create rows under R1–R3 and B.4.
5. Code each row top-down:
   family → subtype → target output → claim (subject, strength, polarity) → mechanism → procedure → metric → reference → validation → target → alignment → term collision → gap pattern → validity threats → shared-procedure group → evidence overlap → confidence.
6. Fill the vector and notes. Run the validator (`scripts/p3b_validate_review_v1_1.py`) until it passes, and resolve or explain every warning in `coder_notes`.

### L.2 Row-creation tree

```
Is there a proposition about property X for subject S?
├─ No → Is there an ALIGNED-type measurement of X? ─ Yes → R2 row (N/A)
│                                                   └ No → vector only (NOT_PRESENT / MENTIONED / IMPLEMENTED);
│                                                          PARTIAL-type or look-alike → adjacent_measurements_note
└─ Yes → Is it only a mention (motivation / related / future / impact / instance observation / other sense)?
         ├─ Yes → vector MENTIONED_ONLY (or NOT_PRESENT + term-collision note for another sense)
         └─ No → strength ≥ IMPLICIT? ─ No (DESCRIPTIVE) → vector only
                                         └ Yes → for each linked procedure → one row; none linked → one NOT_EVALUATED row
```

### L.3 Family-assignment tree for common outputs

```
Output / claim concerns …
  a mask / box / map marking manipulated regions ........................ F01 LOCALIZATION_EVIDENCE
  stated evidence existing in the input ................................. F01 RATIONALE_EVIDENCE
  explanation (text or map) reflecting what the decision relied on ...... F02 DECISION_FAITHFULNESS
  text conclusion matching verdict ...................................... F02 RATIONALE_VERDICT_CONSISTENCY
  detector output asserting absent content .............................. F03
  uncertainty about the forensic decision ............................... F04 (SCORE_ONLY ≠ mechanism)
  probability–frequency agreement ....................................... F05 (threshold/gating → N4; "calibration" sense → I.1)
  rubric criterion on expressed certainty matching the evidence ......... F04 VERBALIZED_CONFIDENCE (H.7)
  declining / deferring by design ....................................... F06 (refusal ≠ abstention)
  checking claims against external information, correctness evaluated ... F07
  retrieved / tool / agent evidence relevant and used ................... F08
  human review, escalation, audit trail ................................. F09
  explanation / evidence quality under shift ............................ F10 (verdict under shift → study flags / N3)
  generic 'explainable' / 'reliable explanations' ....................... N1
  generic 'reliable / trustworthy detection' ............................ N2 (trust-framing test D.3)
  robustness framed as reliability ...................................... N3 (trust-framing test D.3)
```

---

## M. EDGE CASES (generic)

1. **Auxiliary map head.**
   - Situation: a multi-task model predicts forgery-intensity maps, which are shown only in an analysis figure and described as capturing traces.
   - Coding: `explanation_component_present` = ANALYSIS_VISUALIZATION_ONLY; type LOCALIZATION_MASK_OR_BOX.
   - If the paper claims the map marks manipulated regions → an F01 LOCALIZATION row. Qualitative only → NOT_EVALUATED.
2. **Confidence-gated fusion.**
   - Situation: a branch score called "confidence" routes between branches, and a threshold sweep improves accuracy.
   - Coding: N4, LEGITIMATE_NONPROBABILISTIC_USAGE, AMT01; `uncertainty_component_present` SCORE_ONLY; F04 NOT_PRESENT.
   - "More trustworthy at high scores" describes the gate and is not an F04 claim.
3. **Zero-shot system benchmarked with trained baselines.**
   - Coding: generator / dataset shift NOT_APPLICABLE for the proposed system. Baselines do not set the flags. `evaluation_setting` = ZERO_SHOT_WITHOUT_TASK_TRAINING.
4. **Benchmark with an annotation ensemble said to "reliably" label.**
   - Coding: no row. `reference_standard_validity_note` records the unvalidated reliability claim; rows using those labels carry LLM_REFERENCE_UNVERIFIED.
5. **One ablation sentence mentioning several benefits.**
   - Coding: rows only for the families whose constructs are named in that sentence (B.3). The rows share one `shared_procedure_group`.
6. **Undefined "explanation faithfulness" supported by a multi-criterion judge.**
   - Coding: F02 DECISION_FAITHFULNESS; AMBIGUOUS_TERMINOLOGY if the context points to grounding; judge → MISMATCHED (JUDGE_RATING_AS_FAITHFULNESS).
   - A separate rationale–verdict consistency claim → its own F02 RATIONALE_VERDICT_CONSISTENCY row(s).
7. **Broader-impact "decision-support tool" sentence plus a small usefulness rating that the paper does not link.**
   - Coding: F09 MENTIONED_ONLY; the usefulness rating goes to `adjacent_measurements_note` (AMT05) and N1 if an explanation-quality claim exists.
8. **Deficit claim about evaluated MLLMs** ("not reliable verifiers") backed by a bias index.
   - Coding: N2, NEGATIVE_DEFICIT, AMT38, PARTIAL_PROXY (F.3 interim).
9. **Evidence-selection MCQ task** said to measure evidence identification.
   - Coding: F01 RATIONALE_EVIDENCE, BENCHMARK_MEASUREMENT_CONSTRUCT, EXPLICIT; FORCED_CHOICE_EVIDENCE_SELECTION / AMT37; PARTIAL_PROXY.
10. **Saliency maps from an author-added layer** over third-party MLLMs, said to show where "the model" focuses and to localise artefacts.
    - Coding: OWN_SYSTEM; F01 LOCALIZATION row + F02 DECISION_FAITHFULNESS row; qualitative → NOT_EVALUATED.
11. **Informal "poorly calibrated for <use>" remark [v1.1 · FEC-02].**
    - Situation: a score is said to be "poorly calibrated for high-recall screening"; the evidence is precision at fixed recall, AUPRC and false alarms at a recall-fixed threshold; there is no probability-semantics statement; a future-work sentence says calibration should be evaluated.
    - Coding (I.1 rules 2–3): N4, LEGITIMATE_NONPROBABILISTIC_USAGE, `claim_polarity` NEGATIVE_DEFICIT; alignment per H.2 (N4 row) and F.3. `ps_F05` = PROPERTY_MENTIONED_ONLY (from the future-work sentence), with the Part E note. No F05 row.
    - If the same paper also asserts probability semantics for the score (I.1 rule 1), that assertion is an F05 row instead. With only discrimination evidence it is MISMATCHED + DISCRIMINATION_METRIC_AS_CALIBRATION.
12. **LLM-written, label-conditioned, template-shared reference rationales** used for similarity / judge scores **[v1.1 · FEC-01]**.
    - Coding for F01 RATIONALE_EVIDENCE / F03 (H.6 rule 3): similarity (AMT03) and reference-only judge coverage (AMT03) → MISMATCHED, SIMILARITY_AS_GROUNDING; flags LLM_REFERENCE_UNVERIFIED, REFERENCE_LABEL_CONDITIONED, REFERENCE_SHARES_PIPELINE_WITH_SYSTEM (and INTERNAL_REPORTING_INCONSISTENCY if the paper also calls the references human-annotated).
    - A judge that sees the media and checks each stated evidence claim → AMT08 / AMT09, normally PARTIAL_PROXY (rule 4).
    - N1 rows on the same scores: unchanged (similarity → PARTIAL_PROXY). F02: unchanged (MISMATCHED).
13. **Rubric criterion named "Confidence Calibration"**, defined as expressing confidence appropriate to the evidence, with a sentence that the system "ranks highest across all criteria" **[v1.1 · FEC-03]**.
    - Coding (H.7): F04 VERBALIZED_CONFIDENCE, IMPLICIT, OWN_SYSTEM; human ratings → AMT06 row, judge ratings → AMT07 row (shared_procedure_group if they validate each other); PARTIAL_PROXY; LEGITIMATE_NONPROBABILISTIC_USAGE (term "Confidence Calibration"); flags JUDGE_SEES_GROUND_TRUTH / SMALL_HUMAN_SAMPLE when applicable. `ps_F05` keeps its own state. No F05 row unless a review-sense probabilistic claim is made.
14. **Text-only LLM verdict from transcripts [v1.1 · AUTHOR].** FM_family LLM_TEXT_ONLY + mechanism **P8_TEXT_LLM** (C.4), plus P5 / P6 / P7 where applicable; no P3. A text LLM that only judges, annotates, generates data or supplies rewards → `auxiliary_fm_uses`, no P8.
15. **Training-only FMs** (captioners, label generators, judges, reward models) → `auxiliary_fm_uses` only.

---

## N. STUDY-LEVEL SCHEMA (field list; `PHASE3_STUDY_LEVEL_CODING_TEMPLATE_v1.1.csv`)

**Prefilled from frozen files:**
DFM_ID, canonical_title, year, venue, source_arm, study_type_original, fm_mechanism_codes_original, fm_role_original, modality_original, label_vocabulary_source, evidence_family_id, evidence_overlap_status.

**Coded:**
- **Study type and object:** study_type_harmonized, study_type_secondary, modality, forensic_task, system_name.
- **FM descriptors:** FM_identity, FM_family, mechanism_codes, FM_role, FM_adaptation_status, FM_required_at_inference, auxiliary_fm_uses.
- **Reasoning and explanation:** reasoning_component_present, reasoning_system_type, explanation_component_present, explanation_system_type.
- **Retrieval, tools, agents:** retrieval_present, RAG_present, tool_use_present, agent_present.
- **Uncertainty, abstention, verification:** uncertainty_component_present, abstention_component_present, external_verification_component_present.
- **Data and evaluation:** datasets, evaluation_domains, evaluation_setting.
- **Shift flags:** generator_shift_tested, dataset_shift_tested, domain_shift_tested, corruption_shift_tested, adversarial_shift_tested, other_shift_tested, shift_notes.
- **Humans and external evidence:** human_study_present, external_evidence_source_present.
- **Summary and locations:** study_summary, key_evidence_locations.
- **Property-state vector:** ps_F01_evidence_grounding … ps_F10_reasoning_robustness_under_shift.
- **Notes:** property_state_evidence_note, adjacent_measurements_note, study_term_collision_note, reference_standard_validity_note.
- **Counts and shared evidence:** n_property_rows, shared_evidence_note.
- **Governance:** coding_confidence, coding_confidence_note, human_verification_status, coder_id, coding_round, coding_date.

**Property-level field list:** Part G, and `PHASE3_PROPERTY_LEVEL_CODING_TEMPLATE_v1.1.csv`.

**[v1.1]** The study-level and property-level field lists are unchanged from v1.0 (the v1.1 templates are byte-identical to the v1.0 templates). v1.1 changes controlled values and rules only.

---

*End of codebook v1.1 (instrument of record for Phase 3B; D-20260913-01).*
- Calibration evidence (immutable, under draft v0.9): `PHASE3A_CALIBRATION_*.csv`, `PHASE3A_REVIEWER_*_*.csv`, `_work/reviews/`.
- Changes: `PHASE3A_CODEBOOK_CHANGELOG.md` (v0.9 → v1.0); `PHASE3A1_CODEBOOK_CHANGELOG_v1.0_to_v1.1.md` (v1.0 → v1.1).
- Construct questions (now decided): `PHASE3A_FABLE_ESCALATION_CANDIDATES.md` (history); `PHASE3A_FABLE_ADJUDICATION_ADOPTED.md` (adopted rulings).
- Governance: `PHASE3_GOVERNANCE_ADDENDUM.md`.
