# S5. Analytical codebook and construct definitions

This section is the reader-facing codebook of the analytical instrument. The instrument of record for first-pass coding was codebook v1.1 (adopted 13 September 2026, D-20260913-01). The final analytical layer was integrated under ruleset v1.2 = v1.1 + adjudication addendum v0.3 + schema harmonisation (D-20260918-04). v1.2 is not applied retroactively. Explicit v1.1 text prevails over the addendum. Publication names are used throughout; internal identifiers (F01–F10, N1–N4, state and category tokens) appear only in this section and in the data dictionary, for traceability. The examples are generic illustrations from the codebook; this section assigns no classification to any named study. Machine-readable version: `PHASE4D2_CODEBOOK.csv`.

## S5.1 Units and the audit chain

- **Study record:** one per study. It holds descriptors (study type, modality, task, foundation-model family, mechanism, role and adaptation; explanation, retrieval, tool, agent, uncertainty, abstention and verification components; evaluation setting; six verdict-shift flags; human involvement) and a ten-state property vector.
- **Property record:** one per study × property × evaluation procedure. A study may have none. A record is created when:
  - (R1) the study makes a specific-property claim of at least implicit strength, with one record per linked procedure, or one 'no empirical evaluation' record if none is linked;
  - (R2) the study reports, without a claim, a measurement of the kind that would be directly aligned;
  - (R3) the study makes a non-specific trust claim (N1–N4).
- **Claim record:** a property record containing a claim.
- **Evidence link:** one row-level link to the evidence a record rests on. Shared evidence is linked across companion studies and counted once.
- **Audit chain:** primary study → trust-property claim → supporting evidence → evaluation procedure → actual measurement target → measurement-validity classification (with shift condition and verification status recorded).
- **Absence** is recorded only in the property-state vector, never by negative records. Unreported evaluations are never inferred.

## S5.2 Claims

- **Claim strength** (strongest proposition for the property and subject):
  - *no claim*;
  - *descriptive* (a mechanism exists; no property attributed);
  - *implicit* (name or label, design goal, capability, epistemic hedge, or a result under a property heading);
  - *explicit* (a declarative assertion that the property holds or improved);
  - *strong* (explicit plus deployment-level reliance or an unqualified universal).
  Scope qualifiers do not lower strength; epistemic hedges do; ties go to the lower level.
- **Claim subject:** own system; the construct a benchmark measures; evaluated third-party systems; none (for R2 records).
- **Claim polarity:** positive; deficit (the property is said to be absent or failing); none. Deficit claims follow the same rules.
- **Mentions are not claims:** motivation, related work, limitations, future work, intended-use statements, statements about other systems, and single-instance observations.
- **Linkage:** a procedure is linked when the study states that its result supports the property, or reports it in a passage, table or subsection that names the property. A construct-mismatched classification requires a link. One procedure feeds several properties only if each is linked.
- **Rubric criteria:** a trust word in a rating-rubric heading does not by itself create a claim; the property follows the criterion's definition, not its label (FEC-03).

## S5.3 Specific trust properties

### Evidence Grounding — localisation-based

- **Definition.** A mask, box or map produced by the system marks the manipulated regions that support the verdict.
- **Include when.** A mask, box, segment or map that the system outputs (or a produced auxiliary map) with a generalising proposition that it marks or localises the manipulated evidence behind the verdict.
- **Exclude / not this property.** Internal attention, features or crops never presented as evidence; an author-side analysis map (instrument) with only 'focuses on / highlights' wording; architectural gating or weighting maps; never-exposed internal masks.
- **Positive example (generic).** A detector that outputs a forgery mask with the verdict and states that the mask localises manipulated regions; a benchmark task defined as localising generated regions.
- **Boundary cases.** When localisation is the system's primary prediction, its evaluation under shift is coded here at the shifted scope, not as robustness under shift (AR-X6, role B). A map that is scored against manipulation ground truth counts as an output.
- **Common confusions.** Localisation overlap is not decision faithfulness; it is also not rationale grounding unless the rationale is generated from, or refers to, the evaluated mask by design.
- *Internal code:* F01 (subtype LOCALIZATION_EVIDENCE). *Rule sources:* Codebook v1.1 D.1 F01; L.3; M.1; addendum AR-X1-03, AR-X1-04, AR-X1-11, AR-X1-12, AR-X6.

### Evidence Grounding — rationale-based

- **Definition.** Evidence stated in the system's natural-language rationale exists in the input and supports the verdict.
- **Include when.** A claim that the evidence stated in the system's natural-language rationale exists in the input and supports the verdict (also: evidence-identification tasks that a benchmark says it measures).
- **Exclude / not this property.** Generic claims of 'explainable' or 'high-quality' explanations with no evidence proposition (non-specific N1); training-data or annotation grounding; referring-expression 'grounding' with no forensic claim (term collision).
- **Positive example (generic).** 'The generated rationale cites artefacts that are present in the image'; a benchmark claiming its multiple-choice task measures evidence identification.
- **Boundary cases.** Similarity to a reference text or reference-only judge coverage counts in-construct only when the reference is a credible, input-grounded evidence standard (reference-standard rule H.6).
- **Common confusions.** Rationale-based and localisation-based grounding are never merged. Fluency, plausibility or verdict accuracy of a rationale is not grounding.
- *Internal code:* F01 (subtype RATIONALE_EVIDENCE). *Rule sources:* Codebook v1.1 D.1 F01; H.5; H.6; M.9; M.12; FEC-01 (D-20260913-01).

### Explanation–Decision Faithfulness

- **Definition.** The explanation (text rationale or attribution map) reflects the actual basis on which the system reached its decision.
- **Include when.** A claim that an explanation artefact (text rationale or attribution map) reflects the actual basis on which the system reached its decision; or a proposition that the decision relies on / depends on / is driven by the evidence the explanation shows; or that the rationale's conclusion matches the verdict (subtype rationale–verdict consistency).
- **Exclude / not this property.** Displaying a saliency or attribution map, or calling a system 'explainable'; a legend or reading key defining map intensity as 'importance' or 'dependency' (method semantics); decision-basis statements with no explanation artefact; design-imposed decision structure.
- **Positive example (generic).** 'Our explanations faithfully reflect the model's decision'; 'the detector bases its decision on the highlighted mouth region'.
- **Boundary cases.** Item-level removal of the cited evidence with a change in the verdict is directly aligned; inference-time module ablation is a partial proxy; rationale–verdict consistency is a partial proxy unless forced by a template.
- **Common confusions.** Plausibility, human preference, reference-text similarity, judge-model quality ratings and factual correctness are not faithfulness; localisation overlap is not faithfulness.
- *Internal code:* F02 (subtypes DECISION_FAITHFULNESS; RATIONALE_VERDICT_CONSISTENCY). *Rule sources:* Codebook v1.1 D.1 F02; H.2; H.5; M.6; addendum AR-X1-05 to AR-X1-10, AR-X1-13, AR-X4.

### Unsupported Explanatory Content

- **Definition.** The system's own explanation or evidence statement asserts content that is absent from, or not supported by, the input.
- **Include when.** A claim that the system's own explanation or evidence statements are free of content absent from, or unsupported by, the input (freedom from 'hallucination' in the detector's output).
- **Exclude / not this property.** Generator-side 'hallucination' used as a forensic cue (term collision); hallucination in an annotation or reference generator (recorded as a reference-standard note); verdict-level uses of 'hallucination' such as wrong labels or guessing (AR-X5).
- **Positive example (generic).** 'Our reasoning avoids hallucinated artefacts'; a benchmark measuring the rate of unsupported statements in model explanations.
- **Boundary cases.** An undefined use of 'hallucination' over mixed outputs is coded here with ambiguous terminology and low confidence (AR-X5).
- **Common confusions.** Reference-text similarity or overall explanation quality does not show that each statement is supported.
- *Internal code:* F03. *Rule sources:* Codebook v1.1 D.1 F03; H.2; H.6; addendum AR-X5.

### Predictive Uncertainty

- **Definition.** The system represents uncertainty about its own forensic decision, and that representation is informative about errors.
- **Include when.** A claim that the system represents uncertainty about its own forensic decision and that the representation is informative (e.g., about errors); includes rubric criteria defined as confidence appropriate to the evidence.
- **Exclude / not this property.** A class score, logit or probability used only for ranking or thresholding (score only); internal component scores used for gating; human participants' confidence; AUC of the detection score.
- **Positive example (generic).** An uncertainty head whose values are shown to separate correct from misclassified predictions.
- **Boundary cases.** Ratings of whether expressed certainty matches the evidence are a partial proxy (H.7).
- **Common confusions.** Confidence is not calibration; a score is not an uncertainty mechanism.
- *Internal code:* F04 (subtypes NUMERIC_UNCERTAINTY_OR_CONFIDENCE; VERBALIZED_CONFIDENCE; EPISTEMIC_OR_ALEATORIC_ESTIMATE). *Rule sources:* Codebook v1.1 D.1 F04; C.7; H.2; H.7; M.2; M.13.

### Probability Calibration

- **Definition.** Predicted probabilities agree with empirical frequencies of correctness (e.g., ECE, Brier score, reliability diagrams).
- **Include when.** A claim with probability semantics: predicted probabilities agree with empirical frequencies of correctness (ECE, Brier, NLL, reliability diagrams).
- **Exclude / not this property.** Threshold tuning, score normalisation, aggregation or gating; 'calibration' in an operating-point sense with no probability semantics (non-specific N4, legitimate usage); score sharpness.
- **Positive example (generic).** 'After temperature scaling the detector's probabilities are well calibrated', supported by ECE.
- **Boundary cases.** A genuinely unresolved sense of 'calibration' is coded here with ambiguous terminology and low confidence (I.1 rule 4).
- **Common confusions.** Discrimination metrics (AUC, accuracy) offered for calibration are construct-mismatched.
- *Internal code:* F05. *Rule sources:* Codebook v1.1 D.1 F05; I.1 (FEC-02); H.2; M.11.

### Abstention and Selective Prediction

- **Definition.** The system can decline or defer a decision by design, and the value of doing so is evaluated (e.g., risk–coverage).
- **Include when.** A designed option to decline or defer a decision, with a claim about its value, evaluated as a trade-off between error and coverage (risk–coverage, selective accuracy).
- **Exclude / not this property.** Refusals or non-responses of a multimodal LLM; parsing rules that resolve non-answers.
- **Positive example (generic).** A detector with an explicit 'uncertain' class whose accuracy on accepted inputs is reported against coverage.
- **Boundary cases.** A refusal count with an analysis of the refused items' correctness is a partial proxy.
- **Common confusions.** Refusal is not abstention.
- *Internal code:* F06. *Rule sources:* Codebook v1.1 D.1 F06; H.2; H.5.

### External Verification

- **Definition.** Forensic claims are checked against information external to the input, and the correctness of that check is evaluated.
- **Include when.** A claim that forensic claims are checked against information external to the input (web facts, knowledge sources, provenance records), where the correctness of that check is evaluated.
- **Exclude / not this property.** Retrieval or tool use alone; self-verification against the same input; identity 'verification'; internal 'audit' agents.
- **Positive example (generic).** A fact-checking component whose verification outcomes are scored against claim-veracity ground truth.
- **Boundary cases.** When verification is itself the evaluated task, verification-outcome accuracy is the aligned target.
- **Common confusions.** Verdict accuracy alone is not verification; retrieval is not verification.
- *Internal code:* F07. *Rule sources:* Codebook v1.1 D.1 F07; H.2; H.5.

### Retrieval- and Tool-Supported Evidence Use

- **Definition.** Evidence obtained by retrieval, tools or agent orchestration is relevant or correct and is actually used in reaching the decision.
- **Include when.** A claim that evidence obtained by retrieval, tools or agent orchestration is relevant or correct and is actually used in reaching the decision.
- **Exclude / not this property.** A pure performance claim ('the module improves accuracy') with no evidence-use claim.
- **Positive example (generic).** 'Retrieved reference images supply the evidence on which the verdict rests.'
- **Boundary cases.** Inference-time removal of the retrieval or tool component is a partial proxy; item-level evidence removal or direct relevance / correctness evaluation is directly aligned.
- **Common confusions.** Presence of retrieval or tools is not evidence correctness.
- *Internal code:* F08 (subtypes RETRIEVAL; RAG; TOOL_USE; AGENT_ORCHESTRATION). *Rule sources:* Codebook v1.1 D.1 F08; H.2; H.5.

### Human Auditability and Escalation

- **Definition.** The system is designed, or shown, to support human review: escalation or deferral to humans, auditable evidence trails, analyst-in-the-loop operation.
- **Include when.** A system designed, or shown, to support human review: escalation or deferral to humans, auditable evidence trails, analyst-in-the-loop operation.
- **Exclude / not this property.** Intended-use recommendations in broader-impact or limitation sections (mentions); human annotation of data; humans as detector baselines; LLM-judged usefulness.
- **Positive example (generic).** A deferral route that passes uncertain cases to an analyst, evaluated in a human-subject study.
- **Boundary cases.** Usefulness ratings by intended users linked to a review-support claim are a partial proxy.
- **Common confusions.** Annotation is not oversight.
- *Internal code:* F09. *Rule sources:* Codebook v1.1 D.1 F09; H.2; M.7.

### Explanation and Evidence Robustness Under Shift

- **Definition.** The quality or stability of explanation/evidence outputs — rather than only verdict accuracy — under distribution shift.
- **Include when.** A claim that the quality or stability of explanation or evidence outputs (not only verdict accuracy) holds under distribution shift; localisation counts here only when it serves as evidence accompanying a decision.
- **Exclude / not this property.** 'Reasoning improves verdict generalisation' (verdict robustness; study-level shift flags); reasoning instability without a shift; primary-task localisation under shift (coded under Evidence Grounding, AR-X6).
- **Positive example (generic).** Explanation quality reported for degraded inputs together with the same system's undegraded results.
- **Boundary cases.** Direct alignment requires a comparison with the same system's in-distribution behaviour; shifted-data-only results are a partial proxy; pooled in-distribution and shifted results at most a partial proxy.
- **Common confusions.** Verdict robustness is not explanation robustness.
- *Internal code:* F10 (subtypes EXPLANATION_UNDER_SHIFT; LOCALIZATION_UNDER_SHIFT; REASONING_CONSISTENCY_UNDER_SHIFT). *Rule sources:* Codebook v1.1 D.1 F10; H.2; addendum AR-X6; Phase 4B label decision (internal token F10_REASONING_ROBUSTNESS_UNDER_SHIFT unchanged).

Subtype labels of Explanation–Decision Faithfulness used in the data: *decision-basis faithfulness* (the explanation reflects what the decision depended on) and *rationale–verdict consistency* (the rationale's conclusion matches the verdict). Evidence Grounding also has one record of the subtype *cited external evidence* (1 claim record in 1 study), which the main text does not report separately.

## S5.4 Non-specific trust claims

| Name | Code | Definition |
|---|---|---|
| Non-specific: generic explanation quality | N1 | 'Explainable / interpretable / high-quality / reliable / transparent explanations' with no specific property. |
| Non-specific: generic trustworthiness / reliability | N2 | 'Trustworthy / reliable / credible' system, detection or judgements with no specific property (trust-framing test D.3). |
| Non-specific: verdict robustness framed as trust | N3 | Verdict robustness or generalisation framed as trustworthiness or reliability (trust-framing test D.3). |
| Non-specific: threshold / score calibration | N4 | Legitimate non-probabilistic 'calibration' or 'confidence': thresholds, score normalisation, gating, operating-point calibration (sense rule I.1). |

A generic adjective attached to a specific property or output is coded to that property (e.g., 'reliable, evidence-grounded explanations' → Evidence Grounding). Motivation-level trust language, bare 'robust / generalisation' and 'reliable' modifying cues, features or datasets are not trust framing.

## S5.5 Property-state ladder (one state per study and property)

| State | Internal token | Definition |
|---|---|---|
| Not present | PROPERTY_NOT_PRESENT | Not mentioned in the review's sense, not implemented, not claimed, not measured. A different-sense use of a term gives this state with a term-collision note. |
| Mentioned only | PROPERTY_MENTIONED_ONLY | Named only in motivation, related work, limitations, future work, intended-use statements, statements about other systems, or a single-instance observation without a generalising proposition. |
| Implemented, not claimed | PROPERTY_IMPLEMENTED_NOT_CLAIMED | A mechanism serving the property exists (e.g., uncertainty head, localisation mask, abstain option, retrieval module, escalation route) with no claim and no aligned-type measurement. |
| Claimed, without in-construct evaluation | PROPERTY_CLAIMED_NOT_EVALUATED | A claim of at least implicit strength with no in-construct measurement: no procedure, qualitative examples only, only construct-mismatched procedures, or only unlinked non-aligned results. |
| Measured, not claimed | PROPERTY_MEASURED_NOT_CLAIMED | An aligned-type measurement reported without any claim (e.g., a benchmark reports ECE without comment). |
| Claimed and evaluated in-construct | PROPERTY_EVALUATED | A claim with at least one directly aligned or partial-proxy evaluation. It does not mean that the property was shown to hold. |
| Independently verified | PROPERTY_INDEPENDENTLY_VERIFIED | An in-construct measurement by a party independent of the system's developers, as reported in the study. |

Precedence when several states apply: Independently verified > Claimed and evaluated in-construct > Measured, not claimed > Claimed, without in-construct evaluation > Implemented, not claimed > Mentioned only > Not present. This is a bookkeeping rule for assigning one state, not a quality order; the ladder is not strictly cumulative.

## S5.6 Measurement-validity categories (one per claim record)

| Category | Internal token | Definition | Generic examples |
|---|---|---|---|
| Directly aligned evaluation | ALIGNED | What the procedure actually measures is the claimed property, on the claimed output, with an appropriate reference standard, at the claim's scope. | Predicted masks scored against dataset region annotations for a localisation claim; removal of the evidence an explanation cites for an item with an observed change in the verdict for a faithfulness claim; ECE for a calibration claim. |
| Partial-proxy evaluation | PARTIAL_PROXY | A relevant but incomplete, indirect or validated-correlate aspect of the claimed property: the same output but an incomplete aspect; a validated judge; shifted-data-only evaluation; an aligned measure at a narrower scope than a general claim. | Rationale similarity to human-written, input-grounded references; a judge that sees the media and checks each stated piece of evidence; removing a retrieval component at inference for an evidence-use claim. |
| Construct-mismatched evaluation | MISMATCHED | A linked procedure is offered as evidence but measures a different construct or a different output. Requires that the study links the procedure to the claim. | Accuracy or AUC offered for calibration; judge-model or human quality ratings offered for faithfulness; similarity to an unverified LLM-generated reference offered for grounding. |
| No empirical evaluation | NOT_EVALUATED | No linked empirical procedure, or qualitative examples only. | A figure of example outputs with the comment that they show faithful explanations. |
| Not applicable | N/A | A measurement with no associated claim (the 'measured, not claimed' case); excluded from claim-record ratios. | A benchmark reporting ECE for evaluated systems without any calibration claim. |

**Ordered decision.**
1. No claim → not applicable. The measurement must be of an aligned type.
2. No linked procedure, or qualitative examples only → no empirical evaluation.
3. Write the actual measurement target (output, reference, quantity), independently of the metric's name.
4. Target equals the claimed property on the claimed output with an appropriate reference at the claim's scope → directly aligned.
5. Relevant but incomplete, indirect or validated-correlate → partial proxy.
6. Otherwise (different construct or output, linked) → construct-mismatched.

**Derived terms.** *In-construct evaluation* = directly aligned or partial proxy. *Evaluation offered* = directly aligned, partial proxy or construct-mismatched. *Partial-proxy evaluation only* (study level) = at least one partial-proxy and no directly aligned claim record (registered derived metric, D-20260918-06).

**Reference-standard rule for rationale grounding and unsupported content (FEC-01).** Text similarity or reference-only judge coverage is:
- a possible partial proxy against human expert or crowd annotation grounded in the input, or against LLM-written references verified by humans against the input;
- construct-mismatched against LLM-generated references without reported verification.

A judge that itself sees the media and checks each stated piece of evidence is normally a partial proxy. For faithfulness, similarity and judge ratings are construct-mismatched.

## S5.7 Actual measurement targets and recurring substitution patterns

The actual measurement target is one controlled code with a one-sentence note ('Measures …'). The codes are grouped as:
- classification and localisation correctness;
- explanation quality and content (reference similarity; human- or judge-rated plausibility, usefulness and quality; agreement of reasoning with evidence; unsupported-claim rate; evidence-recognition accuracy);
- retrieval relevance and source correctness;
- decision sensitivity to evidence removal, counterfactual consistency and rationale–verdict consistency;
- probability–error agreement, Brier / NLL, risk–coverage, selective error, uncertainty–error discrimination, OOD detection, refusal frequency and score-distribution shape;
- explanation stability and sensitivity;
- verdict robustness under generator, dataset / domain, corruption and adversarial shift;
- reasoning consistency and explanation quality under shift;
- mechanism contribution to task performance;
- human decision performance with the system;
- representation geometry;
- class-conditional error disparity;
- verification-outcome correctness;
- no empirical measurement.

Substitution (construct-gap) patterns are coded only when the study uses measurement A as evidence for construct B:
- localisation as rationale grounding;
- plausibility, preference, similarity or judge ratings as faithfulness;
- similarity as grounding;
- confidence, threshold / score adjustment, sharpness or discrimination metrics as calibration;
- refusal as abstention;
- retrieval, tool use or accuracy as verification;
- accuracy as evidence use;
- mechanism ablation as evidence correctness;
- training-objective ablation as an output property;
- verdict robustness as reasoning robustness;
- annotation as oversight;
- generator hallucination as detector hallucination;
- accuracy as reliability;
- explanation presence as quality;
- template consistency as faithfulness;
- task performance as explanation quality (AR-X2).

The substitution counts reported in the main text (Table 4) are frozen outputs of these codes.

## S5.8 Term collisions

A legitimate alternative use of a term is not a misuse. Five statuses are recorded:
- *none*: review sense, including weak evidence;
- *legitimate non-probabilistic usage*: e.g., threshold 'calibration';
- *legitimate alternative technical usage*: e.g., identity 'verification', generator 'hallucination', referring-expression 'grounding';
- *ambiguous terminology*: coded in the named property at low confidence;
- *potential construct collision*: usage that redefines the construct.

'Calibration' follows the sense rule I.1 (FEC-02):
- probability semantics → Probability Calibration;
- operating-point usage with evidence invariant under monotone recalibration → non-specific N4;
- a future-work statement gives 'Mentioned only';
- an unresolved sense → Probability Calibration with ambiguous terminology and low confidence.

## S5.9 Adjudication rules adopted during quality control

| Rule | Content | Adopted |
|---|---|---|
| AR-X1-01 to -10 | Attribution / attention maps: a visualisation or method description creates no claim. Author-side instrument maps with 'focuses on / highlights' wording create no grounding or faithfulness record. A system output that is a localisation prediction with a localising proposition is a localisation-grounding candidate. Decision-dependence or explicit fidelity propositions are faithfulness candidates. Attention ≠ explanation ≠ causal importance. Overlap or plausibility does not establish faithfulness. | D-20260918-01 |
| AR-X2 | Controlled substitution code 'task performance offered as explanation quality'; changes no classification. | D-20260918-01 |
| AR-X1-11 | Gating / weighting maps, architectural mask supervision and never-exposed internal predictions create no claim, record or output. | D-20260918-02 |
| AR-X1-12 | Unknown map provenance: provenance neither creates nor removes a record. A map counts as an output only when delivered with the verdict, presented as a component of the approach, or a scored trained head; otherwise it is an instrument. | D-20260918-02 |
| AR-X4 | Faithfulness is explanation-anchored. It needs an explanation artefact and a fidelity or decision-dependence proposition about it. Generic 'explains the reasoning' is non-specific (N1). | D-20260918-02 |
| AR-X5 | 'Hallucination' is Unsupported Explanatory Content only when predicated of explanatory or evidentiary content. Verdict-level uses are not. | D-20260918-02 |
| AR-X6 | Robustness under shift applies to localisation only when it accompanies a decision. Primary-task localisation under shift is Evidence Grounding at the shifted scope (narrow, role-based reading adopted). | D-20260918-02 |
| AR-X1-13 | A legend or reading key defining what map intensity denotes is method semantics and creates no claim. It is not combined with localisation findings to infer a decision-dependence claim. | D-20260918-03 |
| FEC-01 to FEC-03 | Reference standards for rationale grounding / unsupported content; 'calibration' sense rule; trust-named rubric criteria. | D-20260913-01 |

## S5.10 Confidence and evidence rules

- Every coded value traces to an evidence location in the frozen canonical full text; quotes of up to 40 words are verbatim.
- Coding confidence: *high* (direct evidence, no plausible alternative); *medium* (interpretation needed, one alternative); *low* (sparse or ambiguous evidence, or insufficient reporting). Confidence is not statistical uncertainty.
- Validity threats are recorded separately from the category. Examples: unverified LLM reference; reference shares the system's pipeline; judge sees ground truth; test-set tuning; small human sample; missing canonical supplement; internal reporting inconsistency; label-conditioned reference.
- Missing facts are never invented; insufficient reporting is coded at low confidence with a note.
- All coded values are AI-generated and carry the status NOT_HUMAN_VERIFIED (S6).
