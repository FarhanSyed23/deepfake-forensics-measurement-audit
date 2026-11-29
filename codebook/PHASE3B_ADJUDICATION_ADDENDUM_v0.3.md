> **PHASE 3B ADJUDICATION ADDENDUM — v0.3 (ADOPTED; FINAL PHASE 3B ADJUDICATION ADDENDUM).**
> - **Adopted by:** D-20260918-03 (`05_decisions.md`), on the author's instruction, 2026-09-18, at the start of Phase 3B-3 (`searches/phase3/phase3b3_final_analytic_freeze/`).
> - **This is the FINAL Phase 3B adjudication addendum.** It consolidates, without rewriting them, the adopted v0.1 (D-20260918-01) and v0.2 (D-20260918-02) and adds §6, AR-X1-13 (D-20260918-03). No further Phase 3B adjudication rule is pending.
> - **Content:** the adopted v0.2 text **verbatim** between the BEGIN / END markers below (v0.2 itself carries v0.1 verbatim), then §6. Mechanical check: `searches/phase3/phase3b3_final_analytic_freeze/provenance/PHASE3B3_V03_ADOPTION_VERIFICATION.json`.
> - **Historical addenda preserved unchanged:** v0.1 at `searches/phase3/phase3b2a1_x1_x2_adoption/PHASE3B_ADJUDICATION_ADDENDUM_v0.1.md`; v0.2 at `searches/phase3/PHASE3B_ADJUDICATION_ADDENDUM_v0.2.md`. Status markers inside the verbatim v0.2 block (e.g., "RB-X1-1 … still open") are historical; the current status is given in §6.
> - **Codebook v1.1 remains the historical first-pass instrument** (`PHASE3_FINAL_CODING_CODEBOOK_v1.1.md`, D-20260913-01), under which every Phase 3B-1 record was coded. Precedence is unchanged (§0): explicit v1.1 text > this addendum > reviewer judgement.
> - **Governance:** methodological governance only. Adoption recodes no record by itself; the record-level consequences are applied in the Phase 3B-3 final analytical layer, which is separate from the immutable first-pass files. AI-generated. Every rule, routing and record remains **NOT_HUMAN_VERIFIED** (`PHASE3_GOVERNANCE_ADDENDUM.md`).

<!-- BEGIN VERBATIM v0.2 -->
> **PHASE 3B ADJUDICATION ADDENDUM — v0.2 (ADOPTED).**
> - **Adopted by:** D-20260918-02 (`05_decisions.md`), on the author's instruction, 2026-09-18, in Phase 3B-2B2B (`searches/phase3/phase3b2b2b_record_adjudication/`).
> - **Source:** the Phase 3B-2B2A draft `searches/phase3/phase3b2b2a_rule_escalation/PHASE3B_ADJUDICATION_ADDENDUM_v0.2_DRAFT.md`, which is preserved unchanged. Only status markers were changed; every rule text is carried verbatim (mechanical check: `searches/phase3/phase3b2b2b_record_adjudication/PHASE3B2B2B_V02_ADOPTION_VERIFICATION.json`).
> - **Content:** the adopted v0.1 text **verbatim** between the BEGIN / END markers below, then §5, the adopted rules AR-X1-11, AR-X1-12, AR-X4, AR-X5 and AR-X6.
> - **v0.1 is preserved unchanged** at `searches/phase3/phase3b2a1_x1_x2_adoption/PHASE3B_ADJUDICATION_ADDENDUM_v0.1.md`. v0.2 contains it in full; nothing in v0.1 is withdrawn.
> - **Codebook v1.1 remains the instrument of record.** This addendum is not v1.2. Precedence is unchanged (§0): explicit v1.1 text > this addendum > reviewer judgement.
> - **Governance:** methodological governance only. Adoption recoded no record. AI-generated. Every rule, routing and record remains **NOT_HUMAN_VERIFIED** (`PHASE3_GOVERNANCE_ADDENDUM.md`).
> - **Integration** into a future frozen instrument version (Phase 3B-3) requires a separate logged author decision.

<!-- BEGIN VERBATIM v0.1 -->
# PHASE 3B ADJUDICATION ADDENDUM — v0.1

**Date:** 2026-09-18.
**Adopted by:** D-20260918-01 (`05_decisions.md`).
**Stage that produced it:** Phase 3B-2A.1 (`searches/phase3/phase3b2a1_x1_x2_adoption/`).
**Governance:** AI-generated. Every rule, routing and record remains **NOT_HUMAN_VERIFIED** (`PHASE3_GOVERNANCE_ADDENDUM.md`).

## 0. Status and scope

**What this addendum is:**
- It governs **Phase 3B QC and adjudication only**: Phase 3B-2B targeted review and adjudication, and the Phase 3B-3 final harmonisation.
- It is **not** a new coding instrument. It is **not** v1.2. `PHASE3_FINAL_CODING_CODEBOOK_v1.1.md` is unchanged and remains the instrument of record.
- The Phase 3B-1 first-pass records were coded under v1.1. They remain immutable historical records. This addendum does not declare any v1.1 first-pass decision wrong.
- The rules below are applied **in adjudication**. That produces adjudicated values alongside the first-pass values; no first-pass file is edited.

**Precedence:**
1. Explicit frozen v1.1 text.
2. This addendum. Where the two appear to conflict, v1.1 governs and the conflict is recorded for Phase 3B-3.
3. Reviewer judgement under the v1.1 decision trees (H.3, L.2).

**Integration.** At Phase 3B-3, the accepted rules may be folded into a new frozen instrument version. Folding them in requires a separate logged author decision.

---

## 1. AR-X1 — Attribution / attention maps and F01 / F02 row creation

**Core principle.** ATTRIBUTION-MAP PRESENCE ALONE DOES NOT CREATE F01 OR F02.
- A property-level row needs a proposition attributable to the paper (A.2; B.2 R1).
- CLAIM EXISTENCE is kept separate from MEASUREMENT VALIDITY (A.3; H.3).

**Scope.** Post-hoc or internal spatial importance visualisations, including:
- Grad-CAM / CAM / Grad-CAM++;
- raw or rolled-out attention maps;
- gradient saliency;
- LIME / SHAP / occlusion maps;
- similar heatmaps.

**Out of scope, with no X1 routing:**
- natural-language rationales;
- predicted localisation outputs (masks, boxes, segmentation maps a system produces as a manipulation prediction; normal F01 LOCALIZATION rules apply);
- internal masks that are never displayed;
- maps that gate or weight the model's computation by design (see AR-X1-10).

| Rule | Content | v1.1 anchor |
|---|---|---|
| AR-X1-01 | A visualisation or method-semantics description only ("we visualise Grad-CAM in Fig. 4"; "brighter = more important") → no F01 / F02 claim. | B.2 (purely descriptive); F.2 DESCRIPTIVE |
| AR-X1-02 | Generic "explainable / interpretable / visualisation" wording → no F01 / F02 claim by itself. At most N1 under the D.2 attachment rule. | D.2; D.3 |
| AR-X1-03 | An internal or post-hoc map used only by the authors to inspect the detector (**INSTRUMENT**; normally `explanation_component_present` = ANALYSIS_VISUALIZATION_ONLY). Localisation or spatial-response wording alone ("focuses on", "attends to", "responds to", "highlights", "falls on forgery artefacts") does not create an F01 or F02 row. | D.1 F01 [CB-18]: internal attention described as artefact-rich is not F01 |
| AR-X1-04 | A system **OUTPUT** that is itself a localisation prediction, with a generalising proposition that it marks or localises manipulated evidence → candidate **F01 LOCALIZATION_EVIDENCE**. Covered: a map delivered with the verdict as evidence; a produced auxiliary map head (M.1); a map scored against manipulation ground truth. | D.1 F01; M.1; L.3 |
| AR-X1-05 | A proposition that the detector *relies on / depends on / bases its decision on / uses as its decision basis / is driven by / predicts because of* the highlighted evidence → candidate **F02 DECISION_FAITHFULNESS**, whatever the map's role. | D.1 F02 ("attribution / saliency maps claimed to show what the model relied on"); L.3 |
| AR-X1-06 | An explicit proposition that the attribution faithfully reflects the decision → **F02** candidate. | D.1 F02; I rule 4 |
| AR-X1-07 | Weak evidence does not erase a genuine claim. Strength follows F.2 unchanged, applied to the proposition that carries the construct. When the method's fidelity is only presupposed, that presupposition creates no claim under AR-X1-03. It also does not lower a declared AR-X1-05 / -06 claim. | A.2; F.2; H.3 |
| AR-X1-08 | Attention ≠ explanation ≠ causal importance. "Attention" by itself never implies that a region was used. | A.4 |
| AR-X1-09 | Localisation overlap or visual plausibility does not establish F02 faithfulness. | A.4; H.2 F02; H.5 |
| AR-X1-10 | Item-level perturbation and causal / counterfactual intervention may support F02 under the **existing** H.1 / H.2 / H.5 rules (AMT13 item level, AMT14). | H.2; H.5 |

**Relation to M.10 (frozen v1.1; retained).**
- M.10 still governs an **author-added explanation layer delivered as the system's explanation output** (OWN_SYSTEM) that is said to show where "the model" focuses. For such an OUTPUT explanation map, a statement of what the map shows about the decision is a claim about the system's own output. It is not a mere method description.
- M.10 is **not** extended by analogy to INSTRUMENT maps (AR-X1-03). That analogy was the question of the triage packet X1 (P3B2A-PK-0207).

**Property-state guidance** (consistent with Part E; no artificial rows):
- An INSTRUMENT map with no qualifying proposition does not by itself raise `ps_F01` or `ps_F02`. The map remains visible through the study descriptors (`explanation_component_present`, `explanation_system_type`).
- An OUTPUT localisation map with no claim may support `ps_F01` = IMPLEMENTED_NOT_CLAIMED (A.3: "a localisation mask").
- A displayed attribution map is not by itself an F02 mechanism.

**Boundaries this addendum does NOT settle.** Cases touching these are routed to targeted reread (X1-B) or independent review (X1-C), not resolved by rule:

| ID | Boundary |
|---|---|
| RB-X1-1 | **Legend-defined semantics.** A legend defines map intensity as "the model's dependency" or "where the model focuses during decision-making", while the finding sentence uses only localisation wording. |
| RB-X1-2 | **Architectural gating / weighting.** Maps or weights that gate, weight or select features inside the model by design (attention masks feeding the classifier, fusion weights, patch weights). Whether this is an F02 mechanism, an F01 output or neither is undecided. |
| RB-X1-3 | **Internal masks never displayed** (the CB-18 evidence-bearing-output test vs M.1). |
| RB-X1-4 | **Unknown map provenance**, e.g., "simulated" Grad-CAM whose generation method is not reported. |
| RB-X1-5 | **Role unclear from the record** (OUTPUT vs INSTRUMENT). |
| RB-X1-6 | Purpose or interpretability framing about the "decision process" **without** a relies-on / based-on finding sentence. |

**Details from the prior X1 recommendation that are deliberately NOT adopted** (explicit v1.1 text governs; recorded for Phase 3B-3):
- Downgrading item-level AMT13 from ALIGNED to PARTIAL_PROXY when there is no control region. H.2 lists item-level AMT13 as typically ALIGNED; reviewers apply H.2 and H.3 as written.
- Recording PLAUSIBILITY_AS_FAITHFULNESS on qualitative-only NOT_EVALUATED rows. G.2 is silent on this, so the question is deferred.
- Any new AMT code for agreement between attribution methods. Existing codes only; AMT99 with a note where nothing fits.

**Natural-language rationale rows.** DFM-0018-F02-01, DFM-0057-F02-01 and DFM-0121-F02-01 are **outside AR-X1**. They keep their existing independent-review packets and are judged under v1.1 F.2 / A.3. The reviewer of DFM-0057 should confirm that its decision-basis sentence is the paper's own finding and not a restatement of prior work (the wording is near-verbatim with DFM-0018).

**Routing classes** (used in `PHASE3B2A1_X1_REVIEW_PLAN.csv`):

| Class | Meaning | Packet class |
|---|---|---|
| **X1-A** RESOLVABLE_FROM_EXISTING_RECORD | The existing quote / paraphrase and role fields show unambiguously whether the row satisfies AR-X1. Applied by the parent at 3B-2B adjudication; no reread. Limit: only the X1 question is resolved, and the first-pass quote is taken as the strongest proposition (F.2). | T2 |
| **X1-B** TARGETED_CANONICAL_REREAD | Exact wording or the output-vs-instrument role must be verified in the canonical paper. | T3 |
| **X1-C** INDEPENDENT_AI_REVIEW | A special mechanism or construct boundary (RB-X1-2/3/4), or substantive ambiguity. | T4 |

---

## 2. AR-X2 — Controlled gap-pattern harmonisation code

**Code:** `TASK_PERFORMANCE_AS_EXPLANATION_QUALITY`.

**Definition.** A detector's ordinary task / verdict performance metric (accuracy, F1, AUC, AP, error rate, or the same metrics under shift or ablation) is offered as evidence for the quality, grounding, faithfulness, interpretability or correctness of an explanation-related construct. The metric measures task prediction performance, not that explanation-related property.

**Scope:**
- Linked rows only (G.2).
- Explanation-related constructs only: F01, F02, F03, and N1 generic explanation quality.
- It does **not** apply to F04–F09, N2, N3 or N4.
- It does **not** apply to evidence-recognition measures such as AMT37, or to ratings (AMT04 / 06 / 07).

**Precedence.** A more specific frozen G.2 code always wins, and the new code never replaces it:
- TRAINING_OBJECTIVE_ABLATION_AS_OUTPUT_PROPERTY;
- MECHANISM_ABLATION_AS_EVIDENCE_CORRECTNESS;
- VERDICT_ROBUSTNESS_AS_REASONING_ROBUSTNESS;
- ACCURACY_AS_EVIDENCE_USE / _VERIFICATION / _RELIABILITY.

**Effect:**
- It is a gap-pattern harmonisation only. It creates no claim and changes no `measurement_validity_alignment`, AMT, family or claim strength.
- It replaces semantically equivalent OTHER_SPECIFY gap text during adjudication or final harmonisation. The frozen v1.1 vocabulary and validator do not contain the code, so it is carried in the adjudication layer until a Phase 3B-3 instrument version integrates it.

**Mappings.** Potential mappings are listed in `PHASE3B2A1_X2_HARMONIZATION_PLAN.csv`. None was applied in 3B-2A.1.

---

## 3. AR-X3 — Deferred

`target_output` has no standard value for attribution / saliency maps (triage packet X3).
- Deferred to **Phase 3B-3 final schema harmonisation**.
- Reason: X3 is descriptive and schema-level. It cannot change family, row existence, property state, claim strength, AMT or alignment.
- No vocabulary change is made now.

---

## 4. Record keeping
- Every adjudicated change made under these rules must cite the rule ID (AR-X1-nn / AR-X2) in the adjudication record.
- The first-pass value is kept alongside the adjudicated value.
- Results are labelled NOT_HUMAN_VERIFIED.
<!-- END VERBATIM v0.1 -->

---

## 5. RULES FOR RESIDUAL BOUNDARIES — v0.2 ADDITIONS (ADOPTED, D-20260918-02)

**Status:**
- Proposed by Phase 3B-2B2A (`searches/phase3/phase3b2b2a_rule_escalation/`), 2026-09-18.
- **Adopted** by D-20260918-02 on the author's instruction (Phase 3B-2B2B, 2026-09-18). v0.1 is not withdrawn; it is reproduced verbatim above.
- The rules govern Phase 3B adjudication (Phase 3B-2B2B record-level adjudication and Phase 3B-3 final harmonisation). Adoption itself recoded no record.
- Full reasoning (the 14 points per issue): `searches/phase3/phase3b2b2a_rule_escalation/PHASE3B2B2A_RCI_RULE_RESOLUTIONS.md`.
- Precedence is unchanged (§0): explicit v1.1 text > this addendum > reviewer judgement.
- AI-generated; NOT_HUMAN_VERIFIED.

**Common invariant:** CLAIM EXISTENCE ≠ IMPLEMENTATION ≠ EVALUATION ≠ MEASUREMENT VALIDITY.
- Rows arise only from propositions (B.2 R1 / R3) or ALIGNED-type measurements (R2).
- Mechanisms set IMPLEMENTED states only.

### AR-X1-11 — Gating / weighting maps and internal masks (resolves RB-X1-2, RB-X1-3)

| Case | Rule |
|---|---|
| a. Architectural existence; gating / weighting by design; mask supervision | Create **no** claim, row, F01 output or F02 mechanism. Causal-path participation is not a faithfulness claim (AR-X1-08 / -09). |
| b. Internal masks / boxes never exposed (not delivered, displayed or scored) | Not evidence-bearing outputs (CB-18). Descriptions of their internal purpose are DESCRIPTIVE for F01. `ps_F01` = PROPERTY_NOT_PRESENT with a `property_state_evidence_note`. |
| c. Visualised internal maps | INSTRUMENTS (AR-X1-03) unless offered as the system's localisation result. Spatial-response or importance wording creates no row. Method-semantics definitions are DESCRIPTIVE (AR-X1-01). |
| d. F01 LOCALIZATION | Only for an exposed localisation prediction (delivered, displayed incl. M.1, or scored vs ground truth) **or** a map the paper offers as the system's localisation result, with an AR-X1-04 predicate (localise / mark manipulated regions). A system-level localisation claim creates a row even if nothing is exposed (claim ≠ implementation). |
| e. F02 | Any displayed map (gating or not) with an AR-X1-05 / -06 proposition is an F02 candidate. Gating maps are **never** an F02 mechanism; `ps_F02` IMPLEMENTED requires an explanation–decision tie / check mechanism. |
| f. Evaluation | Ordinary H.2. Gating design is not faithfulness evidence. Module removal on verdict metrics = AMT32. |

### AR-X1-12 — Unknown map provenance / unclear OUTPUT vs INSTRUMENT role (resolves RB-X1-4, RB-X1-5)

| Case | Rule |
|---|---|
| a. Claims | Provenance uncertainty by itself neither creates nor removes a row. AR-X1-04 / -05 / -06 propositions stand on their wording (AR-X1-07). |
| b. OUTPUT | A map is an OUTPUT if (i) it is produced at inference and delivered / displayed with the verdict, (ii) it is presented as a component of the proposed approach whose product is the explanation (M.10 author-added layer; F.1), or (iii) it is a trained head's prediction that is displayed / scored (M.1). Otherwise it is an **INSTRUMENT by default**; contradictory evidence → `explanation_component_present` UNCLEAR with INSTRUMENT treatment. M.10 focus-wording applies only to OUTPUT layers. |
| c. Evidence | Unprovenanced or illustrative maps are at most QUALITATIVE_EXAMPLES_ONLY (NOT_EVALUATED). AMT13 / AMT14 keep their H.2 alignment whatever the map's origin. AMT02 of such a map can evaluate an F01 claim about that map, never an F02 claim. |
| d. Records | Record provenance status (KNOWN_FROM_EVALUATED_MODEL / KNOWN_EXTERNAL_TOOL / UNKNOWN / ILLUSTRATIVE_NOT_COMPUTED) and the role basis in `coder_notes`. Add the flag `OTHER_SPECIFY: attribution-map provenance unreported` (or INTERNAL_REPORTING_INCONSISTENCY). `coding_confidence` ≤ MEDIUM. |

### AR-X4 — Natural-language decision-basis statements and F02

| Case | Rule |
|---|---|
| a. Construct | F02 is explanation-anchored decision-basis faithfulness. It requires an **explanation artefact** (rationale, map, explanation layer, explanation-derived feature set / description, or external-explainer output) **and** either a proposition that the artefact reflects the decision basis, or a decision-dependence proposition read off or about the artefact. |
| b. Lexicon | **Decision-dependence** (relies / depends on, bases its decision on, driven by, decides using, uses X rather than Y, determined the verdict by detecting X, misled by X into the verdict) qualifies. **Attention / perception** (focuses on, attends to, highlights, responds to, perceives, is sensitive to, captures) does not. |
| c. Authors' inferences | Inferences from the model's own rationale are F02 candidates. Presupposed fidelity neither creates nor lowers the claim (AR-X1-07 extended). |
| d. Not F02 | Decision-basis statements with **no** explanation artefact (from ablations / performance / design rhetoric) → no row (N2 only via D.3). Feature-importance rhetoric → no row. The model's own rationale sentences → not paper propositions. Generic "explains / reveals the reasoning or decision process" → N1. Design-imposed decision structure → DESCRIPTIVE (judge faithfulness claims under H.5 template consistency). |
| e. Explanation-derived feature sets | F02 only for propositions that they describe the model's decision basis. Detection gains from using them → performance. "Interpretable features" → N1. |
| f. Term | "Grounded in model evidence" (internal attributions) → F02. The term is POTENTIAL_CONSTRUCT_COLLISION if the paper defines it so, AMBIGUOUS_TERMINOLOGY if undefined. F01 RATIONALE only for evidence claimed to exist in the input. |
| g. Evaluation | H.2 F02 unchanged. |

### AR-X5 — F03 and verdict-level "hallucination"

| Case | Rule |
|---|---|
| a. Inclusion | F03 applies only when "hallucination" (or a synonym) is predicated of **explanatory / evidentiary content** of the detector. The family follows the object of the predicate and the outputs that exist in the condition, not the word. |
| b. Verdict-level | Uses about wrong labels, random guessing, uninformed decisions, prompt-induced label bias / instability, or "responses" that are labels, and any use in a verdict-only condition, are **not F03**. `ps_F03` = NOT_PRESENT (unless other F03 content exists) + a `study_term_collision_note` entry. N2 only if trust-framed (D.3); N3 only if framed as shift robustness. On an N2 row the term is POTENTIAL_CONSTRUCT_COLLISION. |
| c. Mixed | An undefined term applied to the outputs of a system or condition producing both verdicts and free-text content, with context supporting both senses → F03 + AMBIGUOUS_TERMINOLOGY + `coding_confidence` LOW (Part I rule 4). |
| d. Both | A study can have verdict failure and a separate F03 claim. Classify each proposition by its own object (Part I rule 6). Genuine F03 claims linked to verdict metrics stay MISMATCHED (H.2). |

### AR-X6 — F10 and localisation as the primary task

| Case | Rule |
|---|---|
| a. Roles | **A** — localisation accompanies a verdict. **B** — localisation is the sole task answer. **C** — both, or primary localisation framed as evidence / explanation. F10 LOCALIZATION_UNDER_SHIFT applies to roles **A / C** only. |
| b. Role B | Localisation accuracy under shift is primary-task robustness: study-level shift flags + `shift_notes`; N3 if trust-framed. A claim that the localisation holds on shifted data is an **F01 LOCALIZATION_EVIDENCE** row with `shift_condition` set (AMT02 vs ground truth on the shifted data). **Not F10.** A verdict derived by rule from segments does not by itself make role C. |
| c. Generalisation claims | Create F10 claims only for the layers they name or necessarily concern (explanation / interpretability / reasoning; role A / C localisation). List claims are split by layer. Generic generalisation of a system with a verdict = verdict robustness. |
| d. Shift | The shift must be established relative to the subject's training distribution or an explicit in-distribution condition (C.8 logic); an "OOD" label alone does not establish it for training-free subjects. |
| e. Pooled results | Pooled ID + shift results → PARTIAL_PROXY at most; never ALIGNED-type. |
| f. No established shift | If no shift is established for any in-scope subject → MISMATCHED for F10 (gap OTHER_SPECIFY: explanation quality without an established shift). If it is established for some subjects only → PARTIAL_PROXY at most. |
| g. Evaluation | H.2 F10 otherwise unchanged. |

### Status of residual boundaries under v0.2

| Boundary | Status |
|---|---|
| RB-X1-2 | Resolved: AR-X1-11 |
| RB-X1-3 | Resolved: AR-X1-11 |
| RB-X1-4 | Resolved: AR-X1-12 |
| RB-X1-5 | Resolved: AR-X1-12 |
| RB-X1-1 | Unchanged / still open; deferred to the relevant later stage as in Phase 3B-2B0 |
| RB-X1-6 | The shortcut-contrast variant is covered in principle by AR-X4 (explanation-artefact test); its record-level application is not done here |

**AR-X6 interpretation adopted (narrow, role-based).** F10 LOCALIZATION_UNDER_SHIFT applies to localisation that functions as an evidence / explanation layer accompanying a forensic decision (roles A / C). When localisation is itself the primary task prediction (role B), its robustness under shift is **not** automatically F10; it is handled by the role-specific F01 shifted-scope row and study-level shift handling in AR-X6 (b). The broader reading (all localisation under shift → F10), recorded as an alternative in `PHASE3B2B2A_RCI_RULE_RESOLUTIONS.md` (RCI-07, point 13), is **not adopted**. It is preserved only as a revisit trigger of D-20260918-02.

**Record keeping (§4 applies).** Every adjudicated value produced under §5 cites its rule ID (AR-X1-11, AR-X1-12, AR-X4, AR-X5, AR-X6, with the clause letter where relevant). First-pass values are kept alongside adjudicated values. Results are NOT_HUMAN_VERIFIED.

*End of v0.2 additions (adopted, D-20260918-02). v0.1 above is reproduced verbatim.*
<!-- END VERBATIM v0.2 -->

---

## 6. AR-X1-13 — LEGEND-DEFINED / READING-KEY MAP SEMANTICS (ADOPTED, D-20260918-03; resolves RB-X1-1)

**Status:**
- Proposed by Phase 3B-2B2C (`searches/phase3/phase3b2b2c_global_rule_sweep/PHASE3B2B2C_PROPOSED_DECISION.md`), 2026-09-18.
- **Adopted** by D-20260918-03 on the author's instruction (Phase 3B-3, 2026-09-18), in the narrow reading: a legend, caption or reading-key clause that merely defines what attribution-map intensity denotes is method semantics / presupposed fidelity and does not by itself create an F01 / F02 claim; a genuine F02 row requires the paper itself to state that the decision relies on, depends on, is based on or is faithfully reflected by identified evidence.
- Precedence is unchanged (§0): explicit v1.1 text (including M.10) > this addendum > reviewer judgement.
- AI-generated; NOT_HUMAN_VERIFIED.

| Case | Rule |
|---|---|
| a. Scope | Attribution / attention / saliency maps within AR-X1 scope that are INSTRUMENTS (AR-X1-12 b default, including UNCLEAR role with INSTRUMENT treatment). **Excluded:** OUTPUT explanation layers governed by M.10 (v1.1 precedence) and predicted localisation outputs (ordinary F01 rules). |
| b. Reading keys | A legend, caption or reading-key clause, in a caption or in body prose, that defines what map intensity denotes is method semantics (AR-X1-01) and a presupposition of the map's fidelity (AR-X1-07). Covered terms include importance, contribution, activation, focus, attention, reliance and "dependency" of the model, including "during inference / decision-making". By itself it creates no F01 or F02 claim, no row and no `ps_F02` IMPLEMENTED state. |
| c. No combination inference | A reading key does not convert a finding sentence that uses localisation or attention / perception wording (AR-X1-03; AR-X4 b) into an AR-X1-05 decision-dependence proposition. The coder does not compose "intensity = dependency" and "the map highlights R" into "the model depends on R" when the paper does not state it (A.2; F.2). |
| d. When a row exists | Only when the paper itself states that the decision relies on, depends on or is based on an identified object (a region, cue or artefact type), including the contrast form "X rather than Y" (AR-X4 b), or that the map faithfully reflects the decision (AR-X1-05 / -06). The statement may be in a finding, caption, contribution or elsewhere. The reading key may then be cited as context. Weak evidence does not erase the claim (AR-X1-07). Strength follows F.2. |
| e. Finding-bearing legends | A legend or caption that itself asserts dependence on identified evidence (e.g., "the detector's decision depends on the highlighted mouth region") is a proposition under (d), not a reading key under (b). |
| f. Property state and evaluation | A reading key alone leaves `ps_F02` unaffected (NOT_PRESENT unless otherwise supported). It is a method description, not an A.3 mention context. H.2 F02 evaluation rules are unchanged. |

**Record-level application (applied in the Phase 3B-3 final analytical layer, not to any first-pass file):** DFM-0243-F02-01 → REMOVE; `ps_F02` is then recomputed from the final rows (Phase 3B-3 vector rebuild).

### Status of residual boundaries under v0.3

| Boundary | Status |
|---|---|
| RB-X1-1 | Resolved: AR-X1-13 |
| RB-X1-2 | Resolved: AR-X1-11 |
| RB-X1-3 | Resolved: AR-X1-11 |
| RB-X1-4 | Resolved: AR-X1-12 |
| RB-X1-5 | Resolved: AR-X1-12 |
| RB-X1-6 | Covered by AR-X4; record-level application done in Phase 3B-2B2C (DFM-0197-F02-01) |
| AR-X3 (`target_output` for attribution maps) | Deferred by v0.1 §3 to Phase 3B-3 schema harmonisation; resolved there as a schema-only vocabulary item (not an adjudication rule) |

**Record keeping (§4 applies).** Every adjudicated value produced under §6 cites AR-X1-13 with the clause letter. First-pass values are kept alongside adjudicated values. Results are NOT_HUMAN_VERIFIED.

*End of v0.3 (FINAL Phase 3B adjudication addendum; adopted, D-20260918-03). v0.2 above, including v0.1 within it, is reproduced verbatim.*
