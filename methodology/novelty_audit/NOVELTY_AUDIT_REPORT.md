# Novelty / Preemption Audit: "From Claim to Measurement"

**VERDICT: NO_PREEMPTION_FOUND.** This holds only if the manuscript acknowledges three 2026 works on evaluation validity and one 2026 PRISMA survey that it does not yet cite (Section f).

Audit date: 2026-11-12. Read-only audit; no manuscript file was edited. Search log: `NOVELTY_SEARCH_LOG.csv`, with about 60 logged actions in this folder.

## Scope note: a negative result, not proof of absence

I tried to disprove novelty with focused queries in the following sources:
- Google Scholar, IEEE Xplore (native), SpringerLink (native), arXiv (native advanced search), OpenReview and Crossref, all through Chrome or the API;
- the general web, through WebSearch and WebFetch.

ACM DL and SSRN blocked automated access with bot-verification pages. I did not bypass them. Semantic Scholar's API returned HTTP 429 twice. I did not search Scopus, Web of Science or ScienceDirect natively in this pass. Section (g) lists these gaps.

No work found maps each trust-property claim in primary studies through **claim -> supporting evidence -> evaluation procedure -> actual measurement target -> validity category**, for foundation-model, VLM or MLLM deepfake forensics or any adjacent forensic population. The closest works audit **evaluation practice at the field or benchmark level**, mainly for accuracy, robustness and reproducibility, or they state the **localisation ≠ faithfulness distinction prescriptively** without counting it per claim.

Two new 2026 items come closest in spirit and should be cited:
- M. Xu et al., Preprints.org 202609.1394;
- Kumar et al., *Algorithms* 19(11):942.

The manuscript must not claim to be the first audit of evaluation validity in deepfake detection. Its defensible novelty is narrower: the claim-level, trust-property-specific, measurement-target audit of foundation-model forensics.

---

## (a) Verdict

**NO_PREEMPTION_FOUND.** No exact or near-exact preemption (class 1) or major partial overlap (class 2) was found.

There are several class-3 evaluation-validity audits. All are 2026: two preprints, one workshop paper and one workshop poster. The manuscript's related-work and positioning text must name them, or reviewers may judge the novelty claim overstated.

---

## (b) Closest competitors, ranked

### 1. M. Xu et al. (2026): "Deepfake Detection Beyond Benchmark Accuracy: Generalization, Robustness, and Reproducibility" — Class 3 (related evaluation audit). NEW.

- **Authors:** Muduo Xu, Xingyu Shen, Yu Cheng, Ethan Traister, Tommy Duong, Karthik Subramanian, Siyu Zhang, Weidi Xia, Huaiyu Guo, Tyler Wu, Rath Hy, Jiaqi Wu, Yuchen Zhou, Dennis Ng, Simiao Ren.
  - This "M. Xu" is not the known "Xu et al. 2025" ACM CSUR AIGC-forensics SLR.
- **Venue/status:** Preprints.org v1. Submitted 14 Sep 2026, posted 16 Sep 2026. Not peer-reviewed.
- **DOI:** 10.20944/preprints202609.1394.v1 (verified via Crossref; posted-content, 2026-09-16).
- **Unit of analysis:** the paper. 1,410 papers (Jan 2018 – Jan 2026), mostly from arXiv plus Google Scholar, across 11 RQs. Includes 121 foundation-model papers. Uses LLM-assisted per-paper extraction with targeted human QC, described as "PRISMA-guided" rather than PRISMA-compliant.
- **Methodology relevant here:** per-paper audit of evaluation practice.
  - 72.6% of papers do no robustness testing beyond the training distribution.
  - 73.1% of the 1,091 papers with evaluation metadata omit the split strategy.
  - 47.3% claim state of the art despite heterogeneous protocols.
  - It concludes that the binding constraints are "evaluation validity, cross-generator generalization, and reproducible evidence".
- **Overlap:** field-level meta-research arguing that reported claims (SOTA, generalisation) are not supported by comparable or valid evaluation. This is the same genre of "claims vs. evaluation" critique, and it explicitly covers foundation-model detectors.
- **Remaining distinction:**
  - It audits accuracy, robustness, splits, code and terminology, not trust properties.
  - A JS keyword scan of the HTML full text found "faithful" ×1, "hallucinat" ×4, "calibrat" ×5 and no "grounding" or "abstention"; the trust-property mentions appear only in the open-challenges text.
  - It does not trace claim -> evidence -> procedure -> measurement target, and has no validity categories.
  - Its extraction is automated by LLM, and it does not produce claim records.
- **Where:** §1.3 contributions, §2.4–2.5 (extraction/QC), §3 RQ6–RQ7 (evaluation protocols/metrics), RQ10 open-challenges paragraph on explainability and hallucination.
- **Confidence:** high on the distinction.
- **Access:** full HTML available (about 301k characters). I read the first ~50k characters and scanned the rest by keyword.

### 2. Kumar et al. (2026): "Deepfake Generation and Detection Algorithms: A Comprehensive Survey of Multimodal Learning, Robustness, Explainability, and Trustworthy Synthetic Media Forensics" — Class 4 with conceptual overlap. NEW.

- **Authors:** Teerath Kumar, Raja Vavekanand, Muhammad Javed, Shevta Kumari, Sajjad Hussain Bhutto, Edward Curry, Muhammad Umair, Kislay Raj, Mamoona Naveed Asghar.
- **Venue/status:** *Algorithms* (MDPI) 19(11), 942. Received 23 Sep 2026, accepted 27 Oct 2026, published 30 Oct 2026.
- **DOI:** 10.3390/a19110942 (verified on the publisher page; doi.org resolves to mdpi.com/1999-4893/19/11/942).
- **Unit of analysis:** structured narrative synthesis with a PRISMA 2020 flow: 2,209 records, 400 full texts, 180 eligible primary studies, 2013 – 10 Oct 2026. Not FM-specific: a JS scan of the article text found **zero** occurrences of "large language", "vision-language", "VLM", "MLLM", "LLM" or "foundation model".
- **Overlap:**
  - §4.2.10 "Explainability and Interpretability Metrics" states that explanation evaluation distinguishes localisation agreement, faithfulness and stability. It adds that mask overlap "does not establish that the highlighted features caused the prediction".
  - §3.2.10 says explanations should be evaluated for faithfulness, "not only visual plausibility".
  - The abstract says it "separates demonstrated benchmark behaviour from proposed directions".
  - This is the same conceptual point as the manuscript's localisation ≠ faithfulness finding, but stated as guidance.
- **Remaining distinction:**
  - No per-study or per-claim coding of trust properties.
  - No counts of aligned or proxy evaluations.
  - No coverage of MLLM, VLM or rationale-based explanation, retrieval, tools or agents.
  - Calibration appears only as a metric definition (§4.2.8).
- **Confidence:** high.
- **Access:** full text read in Chrome (WebFetch was blocked with HTTP 403).

### 3. "Explainable Visual Forgery Detection: A Survey" (anonymous TMLR submissions) — Class 4. Known item; status now final for two cycles.

- **Status:**
  - TMLR Paper7354 (forum KdAbuKGN2m): posted 05 Feb 2026, **Rejected by TMLR** (modified 25 May 2026).
  - Resubmitted as TMLR Paper10657 (forum XPF3JQJ5x6): posted 19 Jul 2026, **Rejected by TMLR**. The AE decision on 19 Oct 2026 was "Recommendation: Reject".
  - Not published.
- **Unit of analysis:** 51 methods (up from 48) and 25 datasets, organised by Forgery Localization / Forgery Attribution / Forgery Judgment Basis.
- **Overlap:** §6.4 maps evaluation metrics to explainability dimensions. One reviewer (5kpN) notes that the paper itself acknowledges existing metrics measure plausibility rather than faithfulness. The same reviewer asks the authors to introduce a faithfulness vs. plausibility distinction and to address hallucinated LLM rationales, which shows the survey does not do this.
- **Remaining distinction:** method-taxonomy survey with no claim-to-measurement audit and no validity categories. Reviewers criticised its lack of an operational definition of explanation.
- [Public copy: an unconfirmed identification of the authors of this anonymous submission is omitted. It remains in the project record.]
- **Confidence:** high on status, medium on the SSRN identity.

### 4. Raza, Ho, M. Raza, Emmanouilidis (2026): "Generative Deepfake Videos in the Foundation-Model Era: A Timeline of Eroding Trust in Visual Evidence" — Class 3. Known item; status clarified.

- **Venue/status:** Proceedings of the 5th ACM International Workshop on Multimedia AI against Disinformation (MAD '26). Published 2026-06-15.
- **DOI:** 10.1145/3810988.3812659 (verified via Crossref).
- **Unit of analysis:** review article with a forensic-assumption framework (A1–A5). It audits **13 benchmarks** against a four-pillar protocol (generalisation, robustness, trustworthiness, deployment) and reports that trustworthiness and deployment readiness are measured less often.
- **Overlap:** shows that trustworthiness evaluation is under-measured, at **benchmark** level.
- **Distinction:** the unit is the benchmark, not primary-study claims. There is no claim -> measurement-target mapping and no per-property validity categories.
- **Correction to the prior audit:** Preprints.org 202608.1870 is **not a version** of this paper. It is a separate survey with a different title and authors:
  - "Deepfakes in the Foundation-Model Era: A Survey of Forensics, Generation and Distribution Across Social Media Lifecycle", by S. Raza, J. Ho, A. Y. Radwan and M. Hafez;
  - v1 posted 26 Aug 2026; DOI 10.20944/preprints202608.1870.v1 (verified via Crossref);
  - class 4, organised around five forensic assumptions plus a lifecycle view;
  - its posted abstract contains unresolved placeholders ("Ncorpus", "PctTail").
- **Access:** full text of the ACM paper not read (ACM DL bot-blocked; I did not try the PDF). I read the abstract of the Preprints survey.
- **Confidence:** medium-high.

### 5. Pagon, Shen, Asnani, Liu (2026): "What Do Deepfake Benchmarks Measure? An Audit Using Frozen Self-Supervised Representations" — Class 3. NEW.

- **Status:** arXiv preprint 2606.26384, 24 Jun 2026. DOI 10.48550/arXiv.2606.26384, per the Drexel Research Discovery record; I did not open the arXiv abs page.
- **Unit of analysis:** benchmarks across video, image and audio. Linear probes on frozen SSL features approach bespoke detectors, so benchmarks may reward general modality understanding rather than forensic understanding.
- **Overlap:** a construct-validity question ("what are these benchmarks actually measuring?") applied to deepfake detection.
- **Distinction:** accuracy construct only, benchmark-level, empirical. No trust properties and no primary-study claims.
- **Confidence:** high (abstract-level).

### 6. Ho, Khushu, Raza (2026): "Evaluating Deception, Not Just Deepfakes" — Class 3. NEW.

- **Status:** poster at the NeurIPS 2026 workshop "Can We Trust AI Evaluation? Robustness, Causality, and Risk in Modern AI Assessment". Page: neurips.cc/virtual/2026/178173; OpenReview id xOF4Bvmcpi. No DOI found.
- **Content:** a position on the external and consequential validity of deepfake-detection evaluation. Proposes interaction-level indicators and decision-aware metrics.
- **Distinction:** no audit of primary-study trust claims. Its Scholar snippet cites "prior work on benchmark and measurement validity", which is the same validity vocabulary as the manuscript.
- **Confidence:** medium (abstract only).

### 7. Boato, Montibeller, Delp, Verdoliva, Miorandi: "Don't Guess, Escalate: Towards Explainable Uncertainty-Calibrated AI Forensic Agents" — Class 5 (position/vision). Known item.

- **Status:** arXiv 2512.16614, still **v1 only** (18 Dec 2025). No journal-ref or comments. DOI 10.48550/arXiv.2512.16614.
- **Distinction:** argues for calibrated, abstaining forensic agents. Does not audit how primary studies evaluate these properties.

### 8. Other works checked and classified (no significant overlap)

- **Khaliq & Montanelli:** "Multimodal Deepfake Detection with Large Vision-Language Models: The State of the Art". Class 4. Known item; details in (c).
- **Zou et al.:** "Survey on AI-Generated Media Detection: From Non-MLLM to MLLM", arXiv 2502.05240. Still v2 (12 Feb 2025) with no journal-ref. Class 4: a taxonomy of non-MLLM vs. MLLM detectors with explainability and localisation as capabilities, not as audited claims.
- **Faiz & Jakobi:** "Towards Embedding Human-Centered Explainable AI in Deepfake Detection Pipelines: A Review of Intermediate Outputs in Contemporary Deepfake Detection Algorithms". SSRN preprint posted 16 Jun 2026, DOI 10.2139/ssrn.6950574 (verified via Crossref). Executes 28 open-source detector codebases and characterises the "evidential role" of intermediate outputs. Class 5: about pipeline artefacts, not claims vs. evaluation.
- **XAIGID-RewardBench:** Yang et al., arXiv 2511.12363 (v1 Nov 2025). Benchmarks MLLMs as judges of explanation quality for AI-generated image detection. Class 3, adjacent: it meta-evaluates one measurement instrument (the MLLM judge). It is a primary benchmark that may already sit in, or qualify for, the corpus; check against the frozen N = 322.
- **Lin et al.:** "Fit for Purpose? Deepfake Detection in the Real World", arXiv 2510.16556 (v2 30 Oct 2025). Class 5: an empirical real-world benchmark.

---

## (c) Status updates for previously known competitors

| Known work | Status found 2026-11-12 | Change since Sep 2026 | Claim-level evaluation audit section? |
|---|---|---|---|
| Rana et al. 2022, IEEE Access | Not re-checked (status cannot change) | None | No (prior audit) |
| Croitoru et al. | ACM Computing Surveys 2026, DOI 10.1145/3833867 (from the arXiv record); arXiv v-latest 31 Jul 2026 | None material | No; it re-benchmarks detectors OOD, which is empirical, not a claim audit |
| Xie et al. 2026 (face DFD, AIGC era) | Not re-located in this pass | Unknown | Prior audit: no |
| Xu et al. 2025 (AIGC forensics SLR) | ACM Computing Surveys 2025 (Scholar listing) | None | No (prior audit) |
| Mahara & Rishe | Computer Science Review 2026 (Scholar listing; arXiv 2502.15176 v2 Oct 2025) | None | No |
| Wang et al. 2024/2025 (reliability) | Not re-checked in detail | Unknown | Prior audit: no |
| Nguyen-Le et al. | "Deepfake detection across image, video, and audio: a comprehensive survey with empirical evaluation of generalization and robustness" (Springer, 2025, per Scholar) | None found | No; it re-measures accuracy |
| van Lierop et al. | "Interpol review of detection of AI-generated image and video deepfakes, 2022–2025", Forensic Science International 2026 (Scholar listing) | None | Prior audit: no |
| Raza et al. 2026 | ACM MAD '26, DOI 10.1145/3810988.3812659. Preprints 202608.1870 is a **separate** survey | **Correction** (see b4) | Benchmark-level only |
| Momin et al. 2025 | Image and Vision Computing 2025 (per web search) | None | No |
| Qian et al. 2025 | Cryptography (MDPI) 9(4):61, 2025 (from web search; Crossref record exists) | None | Reviews explanation metrics; no per-claim audit (prior audit) |
| Peng et al. 2026 (Chinese-language) | Not re-checked | Unknown | Prior audit: no |
| Hou et al. 2026 | ACL Findings 2026, DOI 10.18653/v1/2026.findings-acl.1613, pp. 32221–32255, arXiv 2607.10787 | Proceedings DOI confirmed | No (prior audit; not re-read) |
| Boato et al. | arXiv 2512.16614, still v1 | None | No |
| Khaliq & Montanelli | ICIAP 2025, LNCS vol. 16168, pp. 364–375; **published online 02 Jan 2026**; DOI 10.1007/978-3-032-10192-1_30 | Full text still **paywalled** (Springer preview only; AIR UniMi PDF restricted) | Cannot confirm from full text. The abstract and 38-item reference list point to a short conventional overview (CLIP/BLIP-2/LLaVA, datasets, challenges) with no trust-evaluation audit. Several references look unreliable (for example, BLIP-2 is listed three times with different venues). |
| "Explainable Visual Forgery Detection: A Survey" | **Rejected by TMLR twice** (Paper7354, May 2026; Paper10657, AE decision 19 Oct 2026) | Now final reject | No; reviewers note that it lacks faithfulness/plausibility analysis |

---

## (d) New works to cite or add to the prior-survey comparison table

Metadata was verified as noted. I invented no DOIs; where a DOI was not verified, I say so.

**Add to the comparison table (high priority):**
1. M. Xu et al. 2026, Preprints.org, DOI 10.20944/preprints202609.1394.v1. Preprint, not peer-reviewed. Crossref-verified.
2. T. Kumar et al. 2026, *Algorithms* 19(11):942, DOI 10.3390/a19110942. Publisher-verified.
3. S. Raza, J. Ho, A. Y. Radwan, M. Hafez 2026, Preprints.org, DOI 10.20944/preprints202608.1870.v1. Crossref-verified. List separately from the ACM MAD paper.
4. S. Raza, J. Ho, M. Raza, C. Emmanouilidis 2026, MAD '26, DOI 10.1145/3810988.3812659. Crossref-verified. Already known, but cite with the correct DOI.

**Cite in related work or discussion (evaluation validity in deepfake detection):**

5. S. Pagon, Y. Shen, V. Asnani, F. Liu 2026, arXiv 2606.26384, DOI 10.48550/arXiv.2606.26384 (from the repository record).
6. J. Ho, S. Khushu, S. Raza 2026, NeurIPS 2026 workshop poster ("Can We Trust AI Evaluation?"), OpenReview xOF4Bvmcpi. No DOI.
7. S. Faiz, T. Jakobi 2026, SSRN, DOI 10.2139/ssrn.6950574 (Crossref-verified). Optional.

**Optional, conventional 2026 surveys found (class 4; DOIs not verified, from Scholar or SpringerLink listings only):**
- S. Tyagi et al., "A comprehensive survey of deepfake generation and detection: techniques, trends, and challenges", Multimedia Tools and Applications, 11 Sep 2026.
- C. Duan et al., "Deepfake detection in the age of generative AI: a systematic review of techniques, challenges, and societal implications", Int. J. Data Science and Analytics, 04 Nov 2026.
- B. V. C. Moyo et al., Frontiers in AI 2026 (PRISMA, fake news and deepfakes; DOI prefix 10.3389/frai.2026.1737790 seen in a URL, not Crossref-checked).
- M. Mady et al., "AI-Generated Content Detection: A Cross-Modal Survey…", Research Square 2026.
- H. Li et al., "Explainable artificial intelligence for deepfake detection: Pipeline, open source and comparisons", Expert Systems 2026. An empirical pipeline that compares post-hoc explanation faithfulness, so it may be relevant as a primary or adjacent work.
- I. M. Qasim & F. A. Obaid, "Explainable Deep Learning for Digital Image Forgery Detection: A Systematic and Critical Review", IEEE conference 2026.

---

## (e) Cross-domain claim-vs-evaluation audits: methodological precedents to acknowledge

1. **Nauta, M., Trienes, J., Pathak, S., Nguyen, E., Peters, M., Schmitt, Y., Schlötterer, J., van Keulen, M., Seifert, C.** "From Anecdotal Evidence to Quantitative Evaluation Methods: A Systematic Review on Evaluating Explainable AI." *ACM Computing Surveys* 55(13s), 1–42, 2023. DOI 10.1145/3583558 (Crossref-verified).
   - **Closest methodological precedent.** It audits how 300+ XAI-method papers evaluate their explanations, using the Co-12 properties, and finds that about one in three rely only on anecdotal evidence.
   - **Distinction:** it audits method papers' evaluation type per explanation property. It does not trace each claim to its actual measurement target or apply validity categories, and it does not cover forensics or foundation models.
2. **Bean, A. M., et al.** "Measuring what Matters: Construct Validity in Large Language Model Benchmarks." NeurIPS 2025 Datasets & Benchmarks Track; arXiv 2511.04703; proceedings page at proceedings.neurips.cc (D&B track, hash 1967e0fc…). No DOI checked.
   - A systematic review of 445 LLM benchmarks for construct validity (phenomenon, task, metric).
   - **Precedent for the "actual measurement target vs. claimed construct" logic.**
3. **Ikhwantri, F., Marijan, D.** "Why and When to Use Statistical Significance in Explanation Evaluation: A Systematic Survey and Guidelines for Explainable NLP." EMNLP 2026, pp. 11571–11595. DOI as registered in Crossref: 10.18653/2026.emnlp-main.504. This string lacks the usual "v1/" segment; it was returned verbatim by Crossref, so recheck before typesetting.
   - 494 XNLP papers; 25.30% use hypothesis testing for evaluation claims.
   - A current audit of whether explanation-evaluation claims are inferentially supported.
4. **Jacovi, A., Goldberg, Y.** "Towards Faithfully Interpretable NLP Systems: How Should We Define and Evaluate Faithfulness?" ACL 2020. DOI 10.18653/v1/2020.acl-main.386 (Crossref-verified). Conceptual basis for faithfulness vs. plausibility.
5. **Lyu, Q., Apidianaki, M., Callison-Burch, C.** "Towards Faithful Model Explanation in NLP: A Survey." *Computational Linguistics* 50(2), 2024. DOI 10.1162/coli_a_00511 (Crossref-verified).
6. **Wallach, H., et al.** "Position: Evaluating Generative AI Systems Is a Social Science Measurement Challenge." ICML 2025, PMLR 267:82232–82251 (proceedings.mlr.press/v267/wallach25a.html). Measurement-theory framing (systematised concept -> instrument -> measurement validity).

Assessment: none of these is in the forensic domain, and none codes claim -> evidence -> procedure -> measurement target per claim record. Nauta et al. and Bean et al. are close enough in method that **not citing them would be a serious gap**. A reviewer could describe the manuscript as "Nauta et al.'s and Bean et al.'s audit logic applied to foundation-model forensics". The manuscript should say so itself, then state what it adds:
- per-claim records rather than per-paper evaluation type;
- an explicit "actual measurement target" field;
- trust properties specific to forensics (abstention, external verification, retrieval/tool evidence use, robustness of explanations under shift).

---

## (f) Recommended honest positioning sentences

Conservative; no "first ever".

- **Related-work positioning:** "Recent work has questioned whether deepfake-detection evaluations measure what they are taken to measure: at the level of field-wide evaluation practice [M. Xu et al. 2026], benchmark constructs [Pagon et al. 2026; Raza et al. 2026], and the external validity of detection for deception prevention [Ho et al. 2026]. Other work has argued prescriptively that localisation agreement, faithfulness and stability must be evaluated separately [Kumar et al. 2026]. In other areas of AI, systematic reviews have audited how explanation methods are evaluated [Nauta et al. 2023; Ikhwantri and Marijan 2026] and whether benchmarks have construct validity [Bean et al. 2025]."
- **Contribution claim:** "To our knowledge, and based on searches up to 12 November 2026, no prior review of foundation-model deepfake forensics has coded individual trust-property claims of primary studies against the procedure used to evaluate them and the quantity that procedure actually measures. This review contributes such a claim-level audit for ten trust properties across 322 studies."
- **Avoid:**
  - "first systematic audit of evaluation in deepfake detection" (contradicted by M. Xu et al. 2026);
  - "first to distinguish localisation from faithfulness" (contradicted by Kumar et al. 2026 and the general XAI literature);
  - "first claim-vs-evaluation audit" without the domain qualifier (contradicted by Nauta et al. 2023 and Bean et al. 2025).

---

## (g) Access limitations and what could not be checked

- **ACM Digital Library:** native search showed a bot-verification page. Not bypassed. ACM items were reached only through Crossref and Google Scholar. I did not read the ACM full text of Raza et al. (MAD '26).
- **SSRN:** bot-verification page. Not bypassed. Faiz & Jakobi metadata came from Crossref.
- **Semantic Scholar API:** HTTP 429 twice. Crossref was intermittently 429 but worked on retry.
- **Not searched natively in this pass:** Scopus, Web of Science, ScienceDirect. ScienceDirect was covered only through Google Scholar with a source filter. Per project rules, the Scholar and web searches are **not** equivalent to native database searches.
- **Khaliq & Montanelli:** full text paywalled (Springer and AIR UniMi both restricted). Assessed from the abstract and reference list only.
- **M. Xu et al. preprint:** about 50k of 301k characters read in full; the rest was keyword-scanned. Any detailed claim-level coding of explainability claims elsewhere in the text would have produced keyword hits, and it did not.
- **Not re-read in this pass (I relied on the 2026-09-23 audit):** Hou et al., Qian et al., Momin et al., Xie et al., Peng et al., Wang et al. Xie et al. and Peng et al. could not be re-located quickly by keyword. Any new versions of these posted after Sep 2026 are not excluded.
- **Language coverage:** searches were in English only. A Chinese-language claim-level audit would not have been found.
- **Search engine limits:** WebSearch summaries were used only for discovery. I took no classification decision from a search summary alone without opening the source (abstract page, publisher page or Crossref record), except for the optional conventional surveys listed in (d), which are flagged as unverified.
