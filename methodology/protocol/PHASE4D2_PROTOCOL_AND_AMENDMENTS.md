# S1. Review protocol and research questions

## S1.1 Status of the protocol

- A written review protocol was developed before screening. Version 0.1 is dated 8 September 2026; version 0.2, a minimal amendment, is dated 10 September 2026, before formal title/abstract screening began on 10 September 2026.
- **The review was not registered.** The protocol records itself as a "working protocol; not yet preregistered or final", and its §15 names optional preregistration on OSF, which was not carried out. No registration record (OSF, PROSPERO or other) exists.
- The protocol is reproduced in S1.5 exactly as version 0.2 stands, including the v0.1 statements that v0.2 marks as superseded. It is labelled here as a *working protocol, not registered*.
- Changes made after the protocol was written are listed in S1.4 as dated amendments, with their reason, their effect on the review and the decision-log entry that records them. The protocol text itself was not rewritten; later decisions are recorded in the dated decision log (`05_decisions.md`, identifiers D-YYYYMMDD-NN).

## S1.2 Review objective, scope and plan (summary of the protocol)

| Element | As specified in protocol v0.2 | Section |
|---|---|---|
| Objective | Identify and systematically characterise foundation-model-based deepfake forensic systems, with attention to whether their forensic claims, explanations and reasoning are grounded, faithful, free of unsupported claims, calibrated, verifiable / auditable and reliable under distribution shift; test whether the proposed survey gap is defensible without assuming novelty. | §1 |
| Population | Primary studies of deepfake / synthetic-media forensics in which a foundation model, VLM, LMM, language model, retrieval system, LLM-coordinated tool or agentic system materially participates in detection, localisation, attribution, evidence extraction, explanation, reasoning, verification, reporting, uncertainty or analyst support. | §2 |
| Date range | 2023-01-01 through the final search date; earlier work as Tier-2 background only. | §2 |
| Modalities | Image, face manipulation, video, audiovisual; standalone audio excluded unless part of audiovisual / multimodal reasoning. | §3 |
| Publication criteria | Peer-reviewed journal and conference papers, technically substantial archival findings / workshop papers, benchmark / challenge papers, empirical audits; the arXiv frontier stratum is superseded by the archival rule (v0.2). | §4, §13 |
| Corpus definition | Deduplicate(P ∪ T), not P ∩ T: absence of trust evaluation is a coded result. | §6 |
| Search strategy | Family S (competitor surveys), Family P (broad population), Family T (trust-targeted); listed formal, supplementary and venue-first sources. | §6, §7 |
| Deduplication | DOI, arXiv identifier, normalised title, fuzzy title + first author + year; archival version canonical; ambiguous merges logged. | §8 |
| Screening plan | Title/abstract (include / exclude / maybe; controlled exclusion reasons), then full text; LLM pre-screening may assist but not replace human screening. | §9 |
| Extraction / coding plan | Mechanism (P1–P7), claim type, trust criteria, stress condition; evidence type as metadata; quality / reproducibility fields. | §10, §11 |
| Analytical plan | Competitor matrix, PRISMA flow, verified corpus, paper × mechanism × claim × trust × stress matrix, gap heatmaps, evaluation taxonomy; optional empirical audit; narrowly worded novelty statement only. | §12, §14, §16 |

How each element was implemented, and where it changed, is given in S1.4. The eligibility criteria as applied are in S4, the exact search strategies in S2, and the coding instrument in S5.

## S1.3 Research questions: protocol wording and manuscript restatement

The research questions were fixed in the protocol before screening and were not changed. The manuscript (§3.1) states them in the terms of the analytical framework. The two wordings are:

| RQ | Protocol v0.2 (§5) | Manuscript (§3.1) |
|---|---|---|
| RQ1 | How are foundation models, VLMs, LMMs, reasoning models, retrieval systems, forensic tools, and agents incorporated into modern deepfake-forensic pipelines? | How are foundation models, including vision–language encoders, multimodal LLMs, reasoning-trained models, retrieval, tools and agents, incorporated into deepfake-forensic systems? |
| RQ2 | What forensic claims and forms of supporting evidence do these systems produce beyond binary authenticity prediction? | Which trust properties do studies claim for their systems' outputs beyond the authenticity verdict, and what evidence do they offer for those claims? |
| RQ3 | How do existing studies evaluate whether generated explanations and reasoning are grounded in observable forensic evidence, faithful to the forensic decision, and free from unsupported claims? | How do studies evaluate claims that explanations and evidence outputs are grounded in the input, faithful to the decision and free of unsupported content, and what do those evaluations actually measure? |
| RQ4 | How are uncertainty, confidence calibration, abstention, external verification, and human oversight incorporated into foundation-model deepfake forensics? | How are predictive uncertainty, probability calibration, abstention, external verification, the use of retrieved or tool-supplied evidence, and human oversight claimed and evaluated? |
| RQ5 | How do forensic verdicts and explanations behave under unseen generators, open-world conditions, and real-world distribution shifts? | How often are forensic verdicts, and separately explanation and evidence outputs, evaluated under distribution shift? |

The restatement names the constructs defined in the analytical framework (trust properties, in-construct evaluation, explanation and evidence outputs) and adds no new question. RQ5 in the manuscript separates verdicts from explanation and evidence outputs, which the protocol's "verdicts and explanations" already covers.

## S1.4 Amendments and implementation changes

Each row states the original plan, what was actually done, when and why the change was made, its effect on the review, and the project record that documents it. **Original protocol** entries quote or summarise `01_protocol.md` v0.2 and the governance plan adopted with it. **Later amendments / implementation changes** are the dated decision-log entries.

Two changes matter most for interpreting the review:
1. **Screening and coding procedure (A10, A11).** The protocol and the governance plan adopted with it planned human screening and coding, with LLM prelabels as assistance and an intra-rater reliability sample. The review was instead conducted with AI-led screening, eligibility assessment, extraction and coding under written rules; no record-level human verification took place and no reliability statistic was computed. The manuscript reports this in §3.4, §3.6 and §7, and S6 describes the process.
2. **Sources (A05–A09).** Web of Science could not be searched; ScienceDirect and SpringerLink were searched as formal supplemental databases; the venue-first repositories contributed only through the separately reported other-methods arm, which repaired documented known-paper recall gaps.

| ID | Protocol element | Original plan | Implemented process | Date / stage changed | Reason | Effect on review | Source record |
|---|---|---|---|---|---|---|---|
| A01 | Registration | Protocol §15: before formal screening, freeze the protocol and "optionally preregister on OSF". Status line of v0.1/v0.2: "Working protocol; not yet preregistered or final". | The review was not registered with OSF, PROSPERO or any other register. The written protocol (v0.2) was kept as a working protocol and is supplied in S1. | Not a dated amendment: registration was optional in the protocol and was not carried out. | No registration was made; project records contain no registration record. | No change to the conduct of the review. The manuscript states that the protocol was developed before screening and was not registered (PRISMA 2020 items 24a, 24b). | 01_protocol.md (status line; §15); Phase 4D-1 registration/protocol wording record |
| A02 | Protocol version | v0.1 dated 2026-09-08. | v0.2 (minimal amendment of v0.1), dated 2026-09-08, amended 2026-09-10. v0.2 records the source policy (arXiv excluded), the archival eligibility rule and the novelty freeze; research questions, population, modalities, coding axes and deliverables unchanged. Superseded v0.1 statements are kept in place and marked. | 2026-09-10 (Phase 1B closure; before formal screening) | Advisor source policy and archival rule (D-20260910-01, D-20260910-02); novelty freeze (D-20260910-03). | v0.2 is the protocol version in force when formal screening began. | 01_protocol.md header; D-20260910-01 to D-20260910-04 |
| A03 | Information sources: arXiv | §4: arXiv/preprint studies could form a separately labelled "frontier stratum"; §7 lists arXiv as a supplementary source. | arXiv is not a literature source. arXiv/CoRR identifiers returned by other sources are kept only as aliases for version resolution. arXiv-only works are excluded from the analytic evidence base. | 2026-09-10 | Advisor-defined source policy. | No preprint-only work is in the corpus; archival versions are canonical. Limitation reported in §7 (Corpus and search coverage). | D-20260910-01; D-20260910-02; 01_protocol.md §4, §7 (marked superseded) |
| A04 | Eligibility: publication status | §4 include list: peer-reviewed journal and conference papers; archival findings/workshop papers when technically substantial; benchmark/challenge papers; empirical audits. Frontier preprint stratum allowed. | Formal archival eligibility rule (E1): preprints without an archival peer-reviewed version (arXiv/CoRR, SSRN, TechRxiv, Preprints.org, OpenReview submissions without an accept decision) are excluded and kept on a watchlist. | 2026-09-10 (frozen before formal Phase 2 screening) | Reproducible operationalisation of the source policy. | Criterion E1 of the screening manual; later substance test for short/workshop formats (D-20260911-08 Decision 1). | D-20260910-02; PHASE2_SCREENING_MANUAL.md v0.3.4 §1 E1 |
| A05 | Information sources: Web of Science | §7 lists Web of Science among the "formal or near-formal database searches". | Not searched: no Web of Science Core Collection document-search entitlement was available through the institutional or personal Clarivate session. Prepared TS= queries are kept for provenance; no result count is reported. | 2026-09-09 (Phase 1B) | No access (entitlement not available; not bypassed). | One protocol-listed database was not searched. Reported in §3.2 and §7; S2 lists it as NOT SEARCHED, never as zero results. | D-20260909-01; PHASE1B_DATABASE_ACCESS_LOG.csv rows WOS-ACCESS-ATTEMPT-20260909, WOS-ACCESS-ROUTE-CHECK-20260909, WOS-STAGE-CLOSED-20260909 |
| A06 | Information sources: ScienceDirect and SpringerLink | §7 lists ScienceDirect and SpringerLink among the supplementary / venue-first searches (Scopus and IEEE Xplore / ACM DL as formal or near-formal). | Scopus was searched as the primary database (2026-09-10). IEEE Xplore, ACM DL, ScienceDirect and SpringerLink were searched as formal supplemental databases on 2026-09-11 with the Scopus concept blocks translated to each interface, and deduplicated against the complete Scopus retrieval. | 2026-09-10 to 2026-09-11 (Phase 2C-1; Phase 2D-1) | Formal search specification (D-20260910-06; PHASE2_FORMAL_SEARCH_SPEC.md) and the Phase 2D-1 supplemental search protocol. | Five formal database searches instead of the protocol's source grouping. Their exact strings are in S2. | PHASE2_FORMAL_SEARCH_SPEC.md; supplemental_search/PHASE2D1_SUPPLEMENTAL_SEARCH_PROTOCOL.md; PHASE2D1_DATABASE_QUERY_TRANSLATIONS.csv |
| A07 | Information sources: venue-first repositories | §7 lists CVF Open Access, ACL Anthology, OpenReview and the AAAI Digital Library as supplementary / venue-first searches; the formal search specification classed them as reusable "with local P/T derivation". | These sources were used for the Phase 1B competitor (novelty) audit and to compile a known-paper list. From Phase 2C-1 onward only Scopus and the four supplemental databases entered formal screening; no decision recorded this change of role at the time. The Phase 2D-5A source-coverage audit found 168 potentially eligible known papers (167 works) absent from the formal records; they were then screened as a separate PRISMA 2020 'identification via other methods' arm (A08). | Change of role from Phase 2C-1 (2026-09-10); identified and repaired 2026-09-12 (Phase 2D-5A; D-20260912-02). | The executed pipeline screened only the formal database records; the coverage audit exposed the resulting known-paper recall gap. | Venue-first repositories contribute to the review only through the other-methods arm, which repairs documented recall gaps and is not a systematic search of those venues (§3.2). | PHASE2D5A_SEARCH_SOURCE_COVERAGE_AUDIT_COMPLETE.md; SEARCH_SOURCE_ROLE_AUDIT.csv; SEARCH_SOURCE_REPORTING_RECOMMENDATION.md (limitation L1); D-20260912-02 |
| A08 | Identification: other-methods arm | Not in the protocol. | A separate PRISMA 2020 'identification via other methods' arm over exactly the 168 potential-gap rows (167 distinct works) found by the coverage audit, screened under the same manual (v0.3.4) and cutoff. Lookups in the arm were limited to verifying the archival status of known works; no topic search, recommendation query or citation-network expansion. No other-methods work was added to any database count. | 2026-09-12 (author approval after Phase 2E-1A) | Transparent repair of documented known-paper recall gaps instead of silently extending the database arms. | 68 studies (DFM-0255..DFM-0322) entered the corpus through this arm; 0 cross-arm duplicates (Phase 2E-4). | D-20260912-02; D-20260912-03; other_methods_arm/; REVISED_SEARCH_AND_SCREENING_ACCOUNTING.md §2–§3 |
| A09 | Information sources: citation-linking services | §7: DBLP / OpenAlex / Semantic Scholar for citation chaining and duplicate/version linking. | Semantic Scholar was not used. The DBLP search API was not executed (bot-check page; not bypassed); DBLP-imported OpenReview records were used only for version resolution. OpenAlex, Unpaywall, HAL and PubMed Central were used only as full-text acquisition routes. Google Scholar citation chaining (bounded) was part of the Phase 1B competitor sweep. | 2026-09-10 (Phase 1B closure) | Access limits; the formal database searches replaced citation chaining as the primary-study route. | No primary study was identified through these services except via the known-paper list screened in the other-methods arm. | SEARCH_SOURCE_ROLE_AUDIT.csv; PHASE1B_DATABASE_ACCESS_LOG.csv (CLOSURE-DBLP-20260910, GS-* rows) |
| A10 | Screening procedure | §9: title/abstract then full-text screening with controlled exclusion reasons; "LLM pre-screening may assist but must not be represented as the sole human systematic-review screening process". §15: define the human screening procedure and a second-screener / calibration subset. D-20260908-07: LLM-assisted screening must be human-adjudicated. Governance plan v1.0 (D-20260910-06 (g)–(i)): the author as sole human screener and coder of record, LLM prelabels only, intra-rater test–retest reliability on 10–15% samples. | Title/abstract screening, full-text eligibility assessment and flag adjudication in all three arms were AI-led: LLM agents applied the written screening manual to titles, abstracts and canonical full texts. No record was screened by a human, no human verification of individual decisions took place, and no intra- or inter-rater reliability was computed. The author decided the screening rules (dated decision-log entries), which is governance, not record-level verification. | Stated 2026-09-12 (D-20260912-02 governance clarification: all screening to date AI-led and NOT_HUMAN_VERIFIED); earlier stage records already carried NOT_HUMAN_VERIFIED labels (D-20260910-06 (i)). | The planned human screening and reliability sample were not carried out; the project records the AI-led process truthfully rather than as human screening. | Screening decisions are AI decisions under written rules. Disclosed in §3.4, §3.6 and §7 (Classification uncertainty); no reliability statistic is reported. S6 describes the process and model provenance. | 01_protocol.md §9, §15; D-20260908-07; D-20260910-06; PHASE2_GOVERNANCE_PLAN.md v1.0; D-20260912-02 (governance clarification) |
| A11 | Data extraction and coding procedure | Governance plan v1.0 §4: the LLM proposes property rows; the human coder verifies every quote and location and sets 'human_verified'; unverified rows are excluded from analysis. §5: blind human re-coding of 15% (minimum 20) with kappa targets. | Phase 3 extraction and coding were AI-led (isolated AI coders, validators, independent AI review and AI adjudication under written rules). All records carry NOT_HUMAN_VERIFIED. No human intra- or inter-rater reliability estimate. The Phase 3A two-pass exercise is reported as instrument calibration, not reliability. | 2026-09-13 (D-20260913-01 item I; Phase 3 governance addendum) | The planned human coder-of-record step was not performed; the addendum records the AI-led process and the reporting rules that follow from it. | Analyses use AI-coded records labelled NOT_HUMAN_VERIFIED. Disclosed in §3.6 and §7; no error rate estimated. | D-20260913-01 (item I); searches/phase3/PHASE3_GOVERNANCE_ADDENDUM.md §1–§5 |
| A12 | Coding framework | §10: four-axis coding (mechanism P1–P7; claim type; trust criteria; stress condition), with evidence type as metadata (D-20260908-05). | Analytic core frozen as a claim-level measurement-validity audit (D-20260910-03). Coding form v2 adopted (D-20260910-06); calibrated codebook v1.1 (ten specific trust properties, property-state ladder, measurement-validity categories; D-20260913-01); final analytical ruleset v1.2 = v1.1 + adjudication addendum v0.3 + schema harmonisation (D-20260918-04). Mechanism code P8 (text-only LLM) added for coding only. | 2026-09-10 to 2026-09-18 | The novelty audit fixed the analytic core; the Phase 2A pilot and Phase 3A calibration exposed under-specified rules. | The four axes are implemented through mechanism codes, claim records, trust properties and shift fields; S5 gives the full codebook. RQ1–RQ5 unchanged. | D-20260908-05; D-20260910-03; D-20260910-04 (superseded); D-20260910-06; D-20260913-01; D-20260918-04 |
| A13 | Construct and adjudication rules | Not specified in the protocol beyond the trust criteria list. | Construct-boundary rulings FEC-01 to FEC-03 (reference standards; 'calibration' sense; trust-named rubric criteria); adjudication rules X1 / X2 (attribution maps; task performance offered as explanation quality), AR-X1-11, AR-X1-12, AR-X4, AR-X5, AR-X6 and AR-X1-13, each adopted before it was applied and swept across the corpus. | 2026-09-13 to 2026-09-18 | Recurrent boundary cases found during calibration and quality control. | Record-level outcomes follow written rules; the rules are in S5 and S6. | D-20260913-01; D-20260918-01; D-20260918-02; D-20260918-03; PHASE3B_ADJUDICATION_ADDENDUM_v0.3.md |
| A14 | Population boundaries | §2–§4 population, modality and study-type definitions. | Clarifications adopted before or during screening and applied retroactively to already-screened records: multimodal misinformation, post-hoc evaluation methods, document forgery, benchmarks (D-20260910-06 (d)); scientific-image integrity, E4 label tie-break, proactive/provenance systems, author-pretrained domain FMs (D-20260910-07); short/workshop substance test, identification floor, executed-FM requirement, distillation, auxiliary FM signal, label precedence, general image manipulation, face morphing, AIGC implausibility, adversarial audits, face anti-spoofing (D-20260911-08, D-20260911-09); audio/audio-visual encoders (D-20260911-10); repurposed generative models and publisher removal notices (D-20260911-11); task-specific encoder self-labelling and frozen named-FM framing (D-20260912-01). | 2026-09-10 to 2026-09-12 | Under-specified boundaries reported by screening agents and flag adjudication. | No change to E1–E5 wording or RQs; decisions changed individual eligibility outcomes where stated in each entry. Full rules in S4. | D-20260910-06; D-20260910-07; D-20260911-08 to D-20260911-11; D-20260912-01; PHASE2_SCREENING_MANUAL.md v0.3.4 |
| A15 | Search date and updates | Primary window 2023-01-01 through the final search date; later literature not specified. | Final literature search date / scientific cutoff frozen at 2026-09-10 (Scopus 2026-09-10; supplemental databases 2026-09-11 with records first published after 2026-09-10 removed). Later literature only through the update / watchlist rule; no update search has been run. | 2026-09-10 (D-20260910-06 (f)) | Fixed cutoff for a rapidly changing literature. | 2026 is a partial year (reported in §3.1 and §7). | D-20260910-06 (f); PHASE2_SCREENING_MANUAL.md §7 |
| A16 | Quality / reproducibility fields | §11: record code repository, released weights, dataset availability, split clarity, unseen-generator protocol, leakage controls, annotation source, human evaluation, calibration and operating-point metrics, compute cost. | No separate reproducibility item set was coded. The final instrument records, per evaluation: reference standard, evaluation scope, shift condition, validity-threat flags and coding confidence; and, per study, evaluation setting and shift flags. No study-level risk-of-bias tool was applied. | 2026-09-10 to 2026-09-13 (coding form v2; codebook v1.1) | The analytic core concerns claim–evaluation correspondence rather than effect estimates. | PRISMA items 11 and 18 are reported as not applicable in their classic form (S3 checklist). | 04_coding_form_v2.csv; PHASE3_FINAL_CODING_CODEBOOK_v1.1.md Part G; PHASE3C tables T29, T30 |
| A17 | Empirical component | §14: a bounded empirical audit of reproducible systems was "a goal, not yet a commitment". | Not undertaken. The review audits reported claims and evaluations only. | Not a dated amendment (optional in the protocol). | Outside the frozen analytic core. | The review makes no claim about system behaviour (§1; §7 Descriptive scope). | 01_protocol.md §14; D-20260910-03 |
| A18 | Quantitative synthesis | §16: gap heatmaps, evidence maps and bibliometric analyses "where useful". | A written analysis plan and denominator policy were locked (SHA-256 recorded) before any result was computed; deviations D1–D5 were logged without changing the plan. Descriptive counts and percentages only; no inferential tests or meta-analysis. | 2026-09-18 (Phase 3C plan lock) | Pre-specification of the synthesis. | None of the logged deviations affects a headline result (S8). | PHASE3C_ANALYSIS_PLAN.md; PHASE3C_DENOMINATOR_POLICY.md; provenance/PHASE3C_PLAN_LOCK.txt; PHASE3C_PLAN_DEVIATIONS.md |
| A19 | Post-freeze correction of the analytical dataset | Not in the protocol. | Post-freeze consistency revision 1: 12 property-state cells audited under existing rules; 10 changed from 'Mentioned only' to 'Not present'. No claim record, evidence link or instrument version changed. Revision 1 is the analysed dataset; Freeze 1 is preserved. | 2026-09-18 (D-20260918-05) | A state-level inconsistency observed at the freeze (OBS-3B3-01). | Two remaining readings are tested in the sensitivity analysis (S8). | D-20260918-05; phase3b3a_postfreeze_mention_audit/ |
| A20 | Research questions | RQ1–RQ5 as written in §5. | Unchanged in wording and substance. The manuscript restates them in the terms of the analytical framework (§3.1); the correspondence is given in S1.3. | — | — | None. | 01_protocol.md §5; D-20260910-03 (RQs retained unchanged); manuscript §3.1 |

Machine-readable version: `PHASE4D2_PROTOCOL_AMENDMENTS.csv` (same columns).

## S1.5 Protocol version 0.2 (verbatim)

*Working protocol, not registered. Reproduced without alteration; struck-through text and italic notes are the protocol's own records of superseded v0.1 statements. File references inside the text point to project records of the time.*

---

#### Working Systematic-Review Protocol

**Version:** 0.2 (minimal amendment of 0.1)  
**Date:** 2026-09-08; amended 2026-09-10 (Phase 1B closure; decisions D-20260910-01/02/03/04)  
**Status:** Working protocol; not yet preregistered or final. Amendment log: v0.2 records only the advisor source policy (arXiv excluded), the formal archival eligibility rule and the Phase 1B novelty freeze; RQs, population, modalities, coding axes and deliverables are unchanged. Superseded v0.1 statements are kept in place and marked.

##### 1. Objective

Identify and systematically characterize modern foundation-model-based deepfake forensic systems, with particular attention to whether their generated forensic claims, explanations, and reasoning are:

1. grounded in observable evidence;
2. faithful to the decision;
3. resistant to hallucinated/unsupported claims;
4. appropriately calibrated for uncertainty;
5. verifiable/auditable;
6. reliable under real-world and open-world distribution shift.

This protocol is deliberately designed to test whether the proposed survey gap is defensible. It must not assume novelty in advance.

##### 2. Working review population

Primary studies of deepfake/synthetic-media forensics in which a foundation model, pretrained vision-language model, large multimodal model, language model, retrieval system, external forensic tool coordinated by a language model, or agentic system materially participates in:

- detection;
- localization;
- attribution;
- evidence extraction;
- explanation;
- reasoning;
- verification;
- structured forensic reporting;
- uncertainty / confidence;
- analyst support.

###### Primary publication window
2023-01-01 through the final search date.

###### Tier-2 background
Important pre-2023 work may be cited for historical lineage but is not necessarily part of the quantitative primary corpus.

##### 3. Modalities

Primary:
- image;
- facial manipulation / face forgery;
- video;
- audiovisual.

Standalone audio-only detection is excluded from the primary corpus unless it is integrated into audiovisual/multimodal forensic reasoning.

Rationale: speech-deepfake detection has a large specialist anti-spoofing literature and benchmark ecosystem that would substantially broaden the review beyond the central visual/multimodal reasoning question.

##### 4. Study types

###### Include
Peer-reviewed:
- journal articles;
- full conference papers;
- archival findings/workshop papers when technically substantial;
- benchmark/challenge papers;
- empirical audit papers.

Frontier:
- ~~arXiv/preprint studies may be included in a separately labelled frontier stratum when they materially define the 2026 research frontier.~~ *Superseded by later Phase 1B decision D-20260910-01/D-20260910-02 (2026-09-10): preprints that lack an archival peer-reviewed version are excluded from the analytic corpus and retained only in a supplementary competitor/watchlist for novelty monitoring and version resolution.*

###### Exclude from primary corpus
- purely generation-only papers;
- text-only fake-news / misinformation papers without synthetic-media forensic analysis;
- classic task-specific CNN/ViT detectors with no meaningful foundation-model component, unless included as a comparator or historically essential baseline;
- active watermarking/provenance papers when there is no connection to post-hoc forensic reasoning;
- theses, posters-only abstracts, patents, blogs, vendor marketing pages;
- secondary sources used as evidence for scientific contribution claims.

##### 5. Review questions

RQ1: How are foundation models, VLMs, LMMs, reasoning models, retrieval systems, forensic tools, and agents incorporated into modern deepfake-forensic pipelines?

RQ2: What forensic claims and forms of supporting evidence do these systems produce beyond binary authenticity prediction?

RQ3: How do existing studies evaluate whether generated explanations and reasoning are grounded in observable forensic evidence, faithful to the forensic decision, and free from unsupported claims?

RQ4: How are uncertainty, confidence calibration, abstention, external verification, and human oversight incorporated into foundation-model deepfake forensics?

RQ5: How do forensic verdicts and explanations behave under unseen generators, open-world conditions, and real-world distribution shifts?

##### 6. Search strategy

Run three complementary search families:

###### Family S — novelty-killer survey search
Purpose: identify surveys/reviews/SoKs capable of invalidating the proposed novelty claim.

###### Family P — broad population search
Purpose: retrieve foundation/VLM/LMM-based deepfake forensic systems even if they never use "faithfulness", "grounding", or "calibration" terminology.

###### Family T — trustworthiness-targeted search
Purpose: retrieve studies explicitly focused on explanations, reasoning, grounding, hallucination, uncertainty, calibration, verification, RAG, tools, agents, and related trustworthy-forensics issues.

Final candidate corpus is approximately:

`Corpus = deduplicate(P union T)`

NOT `P intersection T`.

The absence of trustworthiness evaluation in a foundation-model forensic paper is itself a meaningful coded result.

##### 7. Databases / sources

Formal or near-formal database searches:
- Scopus;
- Web of Science;
- IEEE Xplore;
- ACM Digital Library.

Supplementary / venue-first searches:
- CVF Open Access;
- ACL Anthology;
- OpenReview;
- AAAI Digital Library;
- ScienceDirect;
- SpringerLink;
- ~~arXiv;~~ *(superseded by D-20260910-01: arXiv is not used as a literature source; arXiv identifiers are kept only as aliases for version resolution)*
- DBLP/OpenAlex/Semantic Scholar for citation chaining and duplicate/version linking.

Google Scholar may be used as supplementary discovery, not as the sole systematic source.

##### 8. Deduplication

1. Exact DOI match.
2. Exact arXiv ID match.
3. Normalize title: lowercase, punctuation stripped.
4. Fuzzy title + first author + year candidate detection.
5. Merge arXiv and archival publication when they are clearly the same work.
6. Canonical record should normally be the final peer-reviewed version.
7. Preserve earliest public date and arXiv alias as metadata.
8. Log ambiguous merges in `05_decisions.md`.

##### 9. Screening

###### Stage 1: title/abstract
Decision:
- Include
- Exclude
- Maybe

Every exclusion must use a controlled reason.

###### Stage 2: full text
Confirm:
- genuine deepfake/synthetic-media forensic scope;
- foundation-model participation;
- sufficient methodological detail;
- modality and task;
- publication status.

LLM pre-screening may assist but must not be represented as the sole human systematic-review screening process.

##### 10. Coding framework

###### Mechanism
P1 Foundation visual encoder
P2 VLM
P3 LMM/MLLM
P4 Reasoning-optimized
P5 RAG
P6 Tool-augmented
P7 Agentic/multi-agent

###### Claim type
Verdict; manipulation type; localization; attribution; evidence statement; rationale; report; confidence; abstention/escalation.

###### Trust criteria
Correctness; grounding; faithfulness; completeness; hallucination; stability; calibration; uncertainty; abstention; verification; human auditability; human usefulness.

###### Stress
Unseen generator; cross-dataset; cross-domain; temporal drift; compression; re-encoding; resizing/cropping; social-media laundering; adversarial; open-world; modality corruption.

##### 11. Quality / reproducibility fields

Record:
- official code repository;
- released weights;
- dataset availability;
- train/test split clarity;
- unseen-generator protocol;
- leakage/confound controls;
- explanation/evidence annotation source;
- human evaluation;
- calibration metrics;
- operating-point metrics;
- compute/inference cost if reported.

##### 12. Novelty claim policy

*Amendment 2026-09-10 (D-20260910-03): the novelty wording is frozen in PHASE1B_FINAL_GO_NOGO.md §15; the analytic core is the measurement-validity audit (claimed property vs actual measurement target), implemented through the coding framework (proposed v2, D-20260910-04) without changing RQ1–RQ5.*

Do not state:
- "first survey";
- "no prior survey exists";
- "the literature has never examined X"

until the competitor audit and formal search support a narrowly worded statement.

Preferred wording:

> "In our searches through [date], we did not identify a peer-reviewed systematic survey whose central object of analysis is [precise scope]."

The final sentence must be supported by the competitor coverage matrix.

##### 13. Publication-status policy

Every record must be labelled:
- journal;
- conference;
- findings/workshop;
- accepted/in-press;
- preprint.

Do not silently upgrade an arXiv work to a conference publication.

##### 14. Empirical component

A bounded empirical audit is a **goal, not yet a commitment**.

Candidate study:
- evaluate a small set of reproducible foundation-model forensic systems;
- use evidence-annotated datasets;
- compare original versus transformed/laundered media;
- measure verdict correctness plus evidence/reasoning quality;
- human-audit a subset.

Possible outcome classes:
1. correct verdict + grounded rationale;
2. correct verdict + unsupported rationale;
3. incorrect verdict + persuasive rationale;
4. abstention / appropriately low confidence.

Exact models and datasets must not be frozen until access, licenses, code, and evidence annotations are verified.

##### 15. Pre-registration / review governance

Before formal screening:
- freeze this protocol;
- optionally preregister on OSF;
- define human screening procedure;
- define second-screener/calibration subset;
- record any later protocol amendments in `05_decisions.md`.

##### 16. Deliverables

1. Competitor survey matrix.
2. PRISMA flow.
3. Verified primary corpus.
4. Paper × mechanism × claim × trust × stress matrix.
5. Gap heatmaps.
6. Benchmark/evaluation taxonomy.
7. Bibliometric/evidence-map analyses where useful.
8. Optional empirical audit.
9. Manuscript and auditable public companion dataset if approved.
