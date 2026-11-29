# S2. Complete search strategies

All query strings in this section are copied from the saved search records of the review; none is reconstructed from memory. The machine-readable file `PHASE4D2_SEARCH_STRATEGIES.csv` holds every search, one row each, with the fields database_or_source, search_family, query_id, date_searched, coverage_dates, exact_query, filters, result_count, export_or_access_status, role_in_review and source_record.

## S2.1 Sources and their role

| Source | Role in the review | Date searched / last consulted | Records |
|---|---|---|---|
| Scopus | Primary database; PRISMA identification via databases | 10 September 2026 | 1,268 unique records (P ∪ T1–T5) |
| IEEE Xplore, ACM Digital Library, ScienceDirect, SpringerLink | Supplemental databases; PRISMA identification via databases; deduplicated against the complete Scopus retrieval | 11 September 2026 | 1,471 records matching the concept (6,272 unique native records) |
| Web of Science Core Collection | **Not searched**: no document-search entitlement was available through the institutional or personal Clarivate session (not bypassed). No result count is reported; it is not a zero result. | access attempted 9 September 2026 | — |
| Venue-first repositories (CVF Open Access, OpenReview, ACL Anthology, AAAI Digital Library, ECCV proceedings lists), known-paper checks, Google Scholar and citation searching | PRISMA identification via other methods: known works documented in these sources and absent from the database records (S2.5) | harvested 9–10 September 2026; archival-status lookups last consulted 12 September 2026 | 168 rows → 167 distinct works |
| Scopus, IEEE Xplore, ACM DL, ScienceDirect, SpringerLink, CVF, OpenReview, ACL Anthology, AAAI, ECCV lists, Google Scholar, general web index | Competitor (prior-review) audit and novelty check; contributed no primary studies directly (S2.6) | 8–10 September 2026 | see S2.6 |
| Semantic Scholar; DBLP search API; arXiv | Not used (Semantic Scholar); not executed, bot-check page not bypassed (DBLP); not a literature source, identifiers used only to link versions (arXiv) | — | — |

## S2.2 Concept structure

The formal search combined two concept families, taken as a union rather than an intersection, so that studies not using trust vocabulary were retrieved:
- **Population family P** = forensic-domain block (DOM) AND foundation-model block (FM) AND forensic-task block (TASK).
- **Trust-targeted family T** = DOM AND FM AND one of five trust sub-blocks, T1–T5: T1 evidence, reasoning, explanation, grounding, faithfulness and hallucination; T2 uncertainty, confidence, calibration and abstention; T3 verification, retrieval, RAG, agents and tools; T4 human evaluation, oversight and auditability; T5 robustness, generalisation, open-world and in-the-wild.
- Candidate set = P ∪ T1 ∪ … ∪ T5 = DOM ∧ FM ∧ (TASK ∨ T1 ∨ … ∨ T5), searched in titles, abstracts and keywords, years 2023–2026. Because every family contains DOM ∧ FM, a complete retrieval of DOM ∧ FM is a superset of every family. Where an interface could not express the full query, a native DOM ∧ FM superset was retrieved and the third clause applied locally to the exported title, abstract and keywords.

## S2.3 Scopus (primary database), searched 10 September 2026

Field TITLE-ABS-KEY; Documents tab only (the Preprints tab was not searched); no document-type or language restriction in the query. Scopus cannot express a day-level cutoff in the query, so the 10 September 2026 cutoff was enforced by the search and export date. Each family was exported natively (CSV, all information, truncation off). Known noise from case-insensitive matching (e.g., CLIP, SAM or DINO matching ordinary words) was removed at screening, never by editing the query.

**SCOPUS-P-20260910** (P (population); native count 1,102)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic* OR verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery)) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-T1-20260910** (T (trust-targeted), sub-family T1; native count 309)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR reasoning OR rationale OR explanation OR explainability OR evidence)) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-T2-20260910** (T (trust-targeted), sub-family T2; native count 82)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction")) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-T3-20260910** (T (trust-targeted), sub-family T3; native count 431)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool)) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-T4-20260910** (T (trust-targeted), sub-family T4; native count 15)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND ("human evaluation" OR "human oversight" OR auditability)) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-T5-20260910** (T (trust-targeted), sub-family T5; native count 382)

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (robustness OR generalization OR generalisation OR "unseen generator" OR "open world" OR "in the wild")) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-TUNION-20260910** (T union (count check only); native count 878 (= local union of T1–T5 by EID))

```
TITLE-ABS-KEY(("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image" OR "AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery" OR "facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "multimodal large language model" OR LLM OR "large language model" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND ((grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR reasoning OR rationale OR explanation OR explainability OR evidence) OR (uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction") OR (verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool) OR ("human evaluation" OR "human oversight" OR auditability) OR (robustness OR generalization OR generalisation OR "unseen generator" OR "open world" OR "in the wild"))) AND PUBYEAR > 2022 AND PUBYEAR < 2027
```

**SCOPUS-KNOWNPAPER-20260910** (Known-paper title check (diagnostic); native count 5 documents)

```
TITLE("AIGI-Holmes") OR TITLE("Bridging the Gap Between Ideal and Real-world Evaluation") OR TITLE(T2Agent) OR TITLE("Common Sense Reasoning for Deep Fake Detection") OR TITLE("Common Sense Reasoning for Deepfake Detection") OR TITLE("Secretly Achieve SOTA Accuracy") OR TITLE(TriDF) OR TITLE("Omni-Fake") OR TITLE("Reasoning-Aligned Representation") OR TITLE(Agent4FaceForgery) OR TITLE("Pixels Don't Lie")
```

Raw P = 1,102; raw T (union of T1–T5) = 878; P ∩ T = 712; **P ∪ T = 1,268 unique records**.

## S2.4 Supplemental databases, searched 11 September 2026

The concept blocks and logical structure of the Scopus search were held constant; only the syntax was adapted, and no term was removed because of a length limit. Records first published after 10 September 2026 were removed per record (IEEE Online Date; ACM CSL issued date; ScienceDirect availableOnlineDate; SpringerLink RIS date, else the Crossref online date). Supplemental records were deduplicated against the complete Scopus retrieval (1,268 records) before screening, so each supplemental database contributed only works that Scopus had not returned.

| Database | Field searched | Adaptation and interface limits |
|---|---|---|
| IEEE Xplore | All Metadata (a superset of title, abstract and keywords) | P and T1–T5 executed natively. Quoted phrases are exact in IEEE, so the plural of each multi-word phrase was added. Single-word quoted terms entered unquoted so native stemming covers plurals. At most 10 wildcards per search (TASK uses exactly 10). A deterministic four-way split of P reproduced the unsplit result set exactly (828 = 828). |
| ACM Digital Library | Title, Abstract, Author Keyword (ACM Full-Text Collection) | Native truncation proved incomplete (e.g., Title:detect* 8,539 vs Title:detection 11,602), so DOM ∧ FM was executed natively as a superset (336 records) and family membership = native hits ∪ local third-clause derivation. Plurals added as for IEEE. Metadata via the per-record CSL-JSON citation export (Basic Edition). |
| ScienceDirect | Title, abstract or author-specified keywords (tak) | At most 8 Boolean connectors per field and no wildcards: DOM split into 4 groups and FM into 5 groups, giving 20 native sub-queries whose union equals DOM ∧ FM (125 unique records); the TASK / T clause applied locally to the RIS title, abstract and keywords. Plurals are automatic in ScienceDirect. |
| SpringerLink | Keywords (all indexed text including full text; no title/abstract field exists) | The unsplit P query failed (the interface returned its generic search page with no count); it is recorded as a failed execution, not as zero, and P was re-run as two TASK halves. DOM ∧ FM was retrieved as a full-text superset (4,888 records, exported in year and sort batches because of the 1,000-row export cap), and the full DOM ∧ FM ∧ (TASK ∨ T1–T5) conjunction was applied locally to title + official abstract (Springer RIS has no keyword field). 127 records without an abstract were held as undetermined and resolved, not dropped. |

| Database | Unique native records | Outside the concept on local derivation (superset excess) | Undetermined, no abstract (held) | Records matching the concept |
|---|---|---|---|---|
| IEEE Xplore | 923 | 0 | 0 | 923 |
| ACM DL | 336 | 57 | 0 | 279 |
| ScienceDirect | 125 | 14 | 0 | 111 |
| SpringerLink | 4,888 | 4,603 | 127 | 158 |
| **Total** | **6,272** | **4,674** | **127** | **1,471** |

Source: `SUPPLEMENTAL_DATABASE_CONTRIBUTION_COUNTS.csv` and `FINAL_SEARCH_AND_SCREENING_ACCOUNTING.md` §2.1. The superset excess and the undetermined records are query-equivalence filtering, not screening decisions.

### S2.4.1 Exact supplemental query strings

**IEEE-P-20260911** (IEEE Xplore; P; result count 828)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":detect* OR "All Metadata":classif* OR "All Metadata":forensic* OR "All Metadata":localiz* OR "All Metadata":attribut* OR "All Metadata":authentic* OR "All Metadata":verif* OR "All Metadata":explain* OR "All Metadata":reason* OR "All Metadata":evidence OR "All Metadata":manipulat* OR "All Metadata":forgery)
```

**IEEE-T1-20260911** (IEEE Xplore; T1; result count 191)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":grounding OR "All Metadata":grounded OR "All Metadata":faithfulness OR "All Metadata":faithful OR "All Metadata":hallucination OR "All Metadata":"unsupported claim" OR "All Metadata":"unsupported claims" OR "All Metadata":reasoning OR "All Metadata":rationale OR "All Metadata":explanation OR "All Metadata":explainability OR "All Metadata":evidence)
```

**IEEE-T2-20260911** (IEEE Xplore; T2; result count 63)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":uncertainty OR "All Metadata":confidence OR "All Metadata":calibration OR "All Metadata":calibrated OR "All Metadata":abstention OR "All Metadata":abstain OR "All Metadata":"selective prediction")
```

**IEEE-T3-20260911** (IEEE Xplore; T3; result count 281)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":verification OR "All Metadata":verifiable OR "All Metadata":retrieval OR "All Metadata":RAG OR "All Metadata":agent OR "All Metadata":agentic OR "All Metadata":tool)
```

**IEEE-T4-20260911** (IEEE Xplore; T4; result count 9)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":"human evaluation" OR "All Metadata":"human evaluations" OR "All Metadata":"human oversight" OR "All Metadata":auditability)
```

**IEEE-T5-20260911** (IEEE Xplore; T5; result count 328)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":robustness OR "All Metadata":generalization OR "All Metadata":generalisation OR "All Metadata":"unseen generator" OR "All Metadata":"unseen generators" OR "All Metadata":"open world" OR "All Metadata":"in the wild")
```

**IEEE-P-VAL01-20260911** (IEEE Xplore; P_validation_split; result count 214)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos") AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models") AND ("All Metadata":detect* OR "All Metadata":classif* OR "All Metadata":forensic* OR "All Metadata":localiz* OR "All Metadata":attribut* OR "All Metadata":authentic* OR "All Metadata":verif* OR "All Metadata":explain* OR "All Metadata":reason* OR "All Metadata":evidence OR "All Metadata":manipulat* OR "All Metadata":forgery)
```

**IEEE-P-VAL02-20260911** (IEEE Xplore; P_validation_split; result count 537)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos") AND ("All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":detect* OR "All Metadata":classif* OR "All Metadata":forensic* OR "All Metadata":localiz* OR "All Metadata":attribut* OR "All Metadata":authentic* OR "All Metadata":verif* OR "All Metadata":explain* OR "All Metadata":reason* OR "All Metadata":evidence OR "All Metadata":manipulat* OR "All Metadata":forgery)
```

**IEEE-P-VAL03-20260911** (IEEE Xplore; P_validation_split; result count 102)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models") AND ("All Metadata":detect* OR "All Metadata":classif* OR "All Metadata":forensic* OR "All Metadata":localiz* OR "All Metadata":attribut* OR "All Metadata":authentic* OR "All Metadata":verif* OR "All Metadata":explain* OR "All Metadata":reason* OR "All Metadata":evidence OR "All Metadata":manipulat* OR "All Metadata":forgery)
```

**IEEE-P-VAL04-20260911** (IEEE Xplore; P_validation_split; result count 210)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":detect* OR "All Metadata":classif* OR "All Metadata":forensic* OR "All Metadata":localiz* OR "All Metadata":attribut* OR "All Metadata":authentic* OR "All Metadata":verif* OR "All Metadata":explain* OR "All Metadata":reason* OR "All Metadata":evidence OR "All Metadata":manipulat* OR "All Metadata":forgery)
```

**IEEE-TUNION-20260911** (IEEE Xplore; T_union_count_only; result count 647)

Filters: Year range 2023-2026 (ranges=2023_2026_Year); no content-type, publisher or language filter; matchBoolean=true; sort = relevance (membership unaffected)

```
("All Metadata":deepfake OR "All Metadata":"deep fake" OR "All Metadata":"deep fakes" OR "All Metadata":"synthetic media" OR "All Metadata":"AI-generated image" OR "All Metadata":"AI-generated images" OR "All Metadata":"AI generated image" OR "All Metadata":"AI generated images" OR "All Metadata":"AI-generated video" OR "All Metadata":"AI-generated videos" OR "All Metadata":"AI generated video" OR "All Metadata":"AI generated videos" OR "All Metadata":"synthetic image" OR "All Metadata":"synthetic images" OR "All Metadata":"synthetic video" OR "All Metadata":"synthetic videos" OR "All Metadata":"face forgery" OR "All Metadata":"face forgeries" OR "All Metadata":"facial forgery" OR "All Metadata":"facial forgeries" OR "All Metadata":"facial manipulation" OR "All Metadata":"facial manipulations" OR "All Metadata":"image forgery" OR "All Metadata":"image forgeries" OR "All Metadata":"video forgery" OR "All Metadata":"video forgeries" OR "All Metadata":"image manipulation" OR "All Metadata":"image manipulations" OR "All Metadata":"media forensics" OR "All Metadata":"multimedia forensics" OR "All Metadata":AIGC) AND ("All Metadata":"foundation model" OR "All Metadata":"foundation models" OR "All Metadata":"vision-language model" OR "All Metadata":"vision-language models" OR "All Metadata":"vision language model" OR "All Metadata":"vision language models" OR "All Metadata":VLM OR "All Metadata":LVLM OR "All Metadata":MLLM OR "All Metadata":LMM OR "All Metadata":"large multimodal model" OR "All Metadata":"large multimodal models" OR "All Metadata":"multimodal large language model" OR "All Metadata":"multimodal large language models" OR "All Metadata":LLM OR "All Metadata":"large language model" OR "All Metadata":"large language models" OR "All Metadata":CLIP OR "All Metadata":BLIP OR "All Metadata":LLaVA OR "All Metadata":DINO OR "All Metadata":DINOv2 OR "All Metadata":SAM OR "All Metadata":"multimodal reasoning") AND ("All Metadata":grounding OR "All Metadata":grounded OR "All Metadata":faithfulness OR "All Metadata":faithful OR "All Metadata":hallucination OR "All Metadata":"unsupported claim" OR "All Metadata":"unsupported claims" OR "All Metadata":reasoning OR "All Metadata":rationale OR "All Metadata":explanation OR "All Metadata":explainability OR "All Metadata":evidence OR "All Metadata":uncertainty OR "All Metadata":confidence OR "All Metadata":calibration OR "All Metadata":calibrated OR "All Metadata":abstention OR "All Metadata":abstain OR "All Metadata":"selective prediction" OR "All Metadata":verification OR "All Metadata":verifiable OR "All Metadata":retrieval OR "All Metadata":RAG OR "All Metadata":agent OR "All Metadata":agentic OR "All Metadata":tool OR "All Metadata":"human evaluation" OR "All Metadata":"human evaluations" OR "All Metadata":"human oversight" OR "All Metadata":auditability OR "All Metadata":robustness OR "All Metadata":generalization OR "All Metadata":generalisation OR "All Metadata":"unseen generator" OR "All Metadata":"unseen generators" OR "All Metadata":"open world" OR "All Metadata":"in the wild")
```

**ACM-DxF-20260911** (ACM Digital Library; DxF_superset; result count 336)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning"))
```

**ACM-P-20260911** (ACM Digital Library; P; result count 212)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:(detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic* OR verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery) OR Abstract:(detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic* OR verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery) OR Keyword:(detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic* OR verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery))
```

**ACM-T1-20260911** (ACM Digital Library; T1; result count 94)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:(grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR "unsupported claims" OR reasoning OR rationale OR explanation OR explainability OR evidence) OR Abstract:(grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR "unsupported claims" OR reasoning OR rationale OR explanation OR explainability OR evidence) OR Keyword:(grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR "unsupported claims" OR reasoning OR rationale OR explanation OR explainability OR evidence))
```

**ACM-T2-20260911** (ACM Digital Library; T2; result count 15)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:(uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction") OR Abstract:(uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction") OR Keyword:(uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction"))
```

**ACM-T3-20260911** (ACM Digital Library; T3; result count 125)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:(verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool) OR Abstract:(verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool) OR Keyword:(verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool))
```

**ACM-T4-20260911** (ACM Digital Library; T4; result count 6)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:("human evaluation" OR "human evaluations" OR "human oversight" OR auditability) OR Abstract:("human evaluation" OR "human evaluations" OR "human oversight" OR auditability) OR Keyword:("human evaluation" OR "human evaluations" OR "human oversight" OR auditability))
```

**ACM-T5-20260911** (ACM Digital Library; T5; result count 100)

Filters: E-Publication Date 01/01/2023-31/12/2026 (AfterYear=2023&BeforeYear=2026); no content-type filter; pageSize=50; sort = relevance/default (membership unaffected)

```
(Title:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Abstract:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) OR Keyword:(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)) AND (Title:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Abstract:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") OR Keyword:("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")) AND (Title:(robustness OR generalization OR generalisation OR "unseen generator" OR "unseen generators" OR "open world" OR "in the wild") OR Abstract:(robustness OR generalization OR generalisation OR "unseen generator" OR "unseen generators" OR "open world" OR "in the wild") OR Keyword:(robustness OR generalization OR generalisation OR "unseen generator" OR "unseen generators" OR "open world" OR "in the wild"))
```

**SD-DxF-01-20260911** (ScienceDirect; DxF_superset_subquery; result count 10)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image") AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model")
```

**SD-DxF-02-20260911** (ScienceDirect; DxF_superset_subquery; result count 4)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image") AND (VLM OR LVLM OR MLLM OR LMM)
```

**SD-DxF-03-20260911** (ScienceDirect; DxF_superset_subquery; result count 17)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image") AND ("large multimodal model" OR "multimodal large language model" OR LLM OR "large language model")
```

**SD-DxF-04-20260911** (ScienceDirect; DxF_superset_subquery; result count 17)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image") AND (CLIP OR BLIP OR LLaVA OR DINO)
```

**SD-DxF-05-20260911** (ScienceDirect; DxF_superset_subquery; result count 6)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("deepfake" OR "deep fake" OR "synthetic media" OR "AI-generated image" OR "AI generated image") AND (DINOv2 OR SAM OR "multimodal reasoning")
```

**SD-DxF-06-20260911** (ScienceDirect; DxF_superset_subquery; result count 16)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery") AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model")
```

**SD-DxF-07-20260911** (ScienceDirect; DxF_superset_subquery; result count 7)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery") AND (VLM OR LVLM OR MLLM OR LMM)
```

**SD-DxF-08-20260911** (ScienceDirect; DxF_superset_subquery; result count 17)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery") AND ("large multimodal model" OR "multimodal large language model" OR LLM OR "large language model")
```

**SD-DxF-09-20260911** (ScienceDirect; DxF_superset_subquery; result count 15)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery") AND (CLIP OR BLIP OR LLaVA OR DINO)
```

**SD-DxF-10-20260911** (ScienceDirect; DxF_superset_subquery; result count 6)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("AI-generated video" OR "AI generated video" OR "synthetic image" OR "synthetic video" OR "face forgery") AND (DINOv2 OR SAM OR "multimodal reasoning")
```

**SD-DxF-11-20260911** (ScienceDirect; DxF_superset_subquery; result count 5)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation") AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model")
```

**SD-DxF-12-20260911** (ScienceDirect; DxF_superset_subquery; result count 0)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation") AND (VLM OR LVLM OR MLLM OR LMM)
```

**SD-DxF-13-20260911** (ScienceDirect; DxF_superset_subquery; result count 2)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation") AND ("large multimodal model" OR "multimodal large language model" OR LLM OR "large language model")
```

**SD-DxF-14-20260911** (ScienceDirect; DxF_superset_subquery; result count 11)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation") AND (CLIP OR BLIP OR LLaVA OR DINO)
```

**SD-DxF-15-20260911** (ScienceDirect; DxF_superset_subquery; result count 2)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("facial forgery" OR "facial manipulation" OR "image forgery" OR "video forgery" OR "image manipulation") AND (DINOv2 OR SAM OR "multimodal reasoning")
```

**SD-DxF-16-20260911** (ScienceDirect; DxF_superset_subquery; result count 6)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision language model")
```

**SD-DxF-17-20260911** (ScienceDirect; DxF_superset_subquery; result count 5)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("media forensics" OR "multimedia forensics" OR AIGC) AND (VLM OR LVLM OR MLLM OR LMM)
```

**SD-DxF-18-20260911** (ScienceDirect; DxF_superset_subquery; result count 28)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("media forensics" OR "multimedia forensics" OR AIGC) AND ("large multimodal model" OR "multimodal large language model" OR LLM OR "large language model")
```

**SD-DxF-19-20260911** (ScienceDirect; DxF_superset_subquery; result count 8)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("media forensics" OR "multimedia forensics" OR AIGC) AND (CLIP OR BLIP OR LLaVA OR DINO)
```

**SD-DxF-20-20260911** (ScienceDirect; DxF_superset_subquery; result count 1)

Filters: Year(s) 2023-2026 (date=2023-2026); no article-type filter; show=100

```
("media forensics" OR "multimedia forensics" OR AIGC) AND (DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-P-20260911** (SpringerLink; P; result count NOT_EXECUTED_INTERFACE_ERROR)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic* OR verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery)
```

**SPR-DIAG-DOM-20260911** (SpringerLink; DIAGNOSTIC; result count 17250)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC)
```

**SPR-DxF-20260911** (SpringerLink; DxF_superset; result count 4888)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DxF-Y2023-20260911** (SpringerLink; DxF_superset_batch; result count 315)

Filters: Date published custom 2023; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DxF-Y2024-20260911** (SpringerLink; DxF_superset_batch; result count 840)

Filters: Date published custom 2024; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DxF-Y2025-NEW-20260911** (SpringerLink; DxF_superset_batch; result count 1701)

Filters: Date published custom 2025; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DxF-Y2025-OLD-20260911** (SpringerLink; DxF_superset_batch; result count 1701)

Filters: Date published custom 2025; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DxF-Y2026-20260911** (SpringerLink; DxF_superset_batch; result count 2032)

Filters: Date published custom 2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DaxF-Y2026-NEW-20260911** (SpringerLink; DxF_superset_batch; result count 1716)

Filters: Date published custom 2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos") AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DaxF-Y2026-OLD-20260911** (SpringerLink; DxF_superset_batch; result count 1716)

Filters: Date published custom 2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos") AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-DbxF-Y2026-20260911** (SpringerLink; DxF_superset_batch; result count 529)

Filters: Date published custom 2026; no content-type/language/access filter; sort as stated

```
("face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning")
```

**SPR-P-a-20260911** (SpringerLink; P_split; result count 4586)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (detect* OR classif* OR forensic* OR localiz* OR attribut* OR authentic*)
```

**SPR-P-b-20260911** (SpringerLink; P_split; result count 4567)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (verif* OR explain* OR reason* OR evidence OR manipulat* OR forgery)
```

**SPR-T1-20260911** (SpringerLink; T1; result count 3443)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (grounding OR grounded OR faithfulness OR faithful OR hallucination OR "unsupported claim" OR "unsupported claims" OR reasoning OR rationale OR explanation OR explainability OR evidence)
```

**SPR-T2-20260911** (SpringerLink; T2; result count 2320)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (uncertainty OR confidence OR calibration OR calibrated OR abstention OR abstain OR "selective prediction")
```

**SPR-T3-20260911** (SpringerLink; T3; result count 3604)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (verification OR verifiable OR retrieval OR RAG OR agent OR agentic OR tool)
```

**SPR-T4-20260911** (SpringerLink; T4; result count 690)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND ("human evaluation" OR "human evaluations" OR "human oversight" OR auditability)
```

**SPR-T5-20260911** (SpringerLink; T5; result count 2836)

Filters: Date published custom 2023-2026; no content-type/language/access filter; sort as stated

```
(deepfake OR "deep fake" OR "deep fakes" OR "synthetic media" OR "AI-generated image" OR "AI-generated images" OR "AI generated image" OR "AI generated images" OR "AI-generated video" OR "AI-generated videos" OR "AI generated video" OR "AI generated videos" OR "synthetic image" OR "synthetic images" OR "synthetic video" OR "synthetic videos" OR "face forgery" OR "face forgeries" OR "facial forgery" OR "facial forgeries" OR "facial manipulation" OR "facial manipulations" OR "image forgery" OR "image forgeries" OR "video forgery" OR "video forgeries" OR "image manipulation" OR "image manipulations" OR "media forensics" OR "multimedia forensics" OR AIGC) AND ("foundation model" OR "foundation models" OR "vision-language model" OR "vision-language models" OR "vision language model" OR "vision language models" OR VLM OR LVLM OR MLLM OR LMM OR "large multimodal model" OR "large multimodal models" OR "multimodal large language model" OR "multimodal large language models" OR LLM OR "large language model" OR "large language models" OR CLIP OR BLIP OR LLaVA OR DINO OR DINOv2 OR SAM OR "multimodal reasoning") AND (robustness OR generalization OR generalisation OR "unseen generator" OR "unseen generators" OR "open world" OR "in the wild")
```

## S2.5 Identification via other methods

After database screening, a source-coverage audit compared the database records with papers documented in the review's own novelty searches and known-paper checks. It found 168 rows (167 distinct works) of potentially eligible archival studies absent from every database record, many from 2026 proceedings that the databases had not indexed at the cutoff. These works were screened under the same criteria as a separate PRISMA 2020 arm. Lookups in this arm were limited to verifying the archival status and date of known works; no topic search, recommendation query or citation-network expansion was run.

| PRISMA source label | Works (multi-label, of 167) | Where the works were documented | Date |
|---|---|---|---|
| Venue-first repositories | 118 | CVF Open Access index, OpenReview public API harvest, ACL Anthology bulk metadata, AAAI OJS / OAI-PMH, ECVA ECCV 2024 index, Springer ECCV 2026 volume lists | harvested 10 September 2026 |
| Known-paper discovery | 78 | Phase 1B candidate seed list (N01–N196), the Phase 2B candidate master and project known-paper checks | 9–10 September 2026 |
| Google Scholar / citation searching | 38 | Google Scholar supplementary sweep with bounded forward and backward citation chaining | 10 September 2026 |
| Archival-status lookups (all works) | 120 lookups | Crossref DOI and known-title records, OpenReview note records, official conference and workshop sites, IEEE Xplore, CVF | last consulted 12 September 2026 |

The individual lookups (known title, source checked, purpose, result, date) are listed in `PHASE4D2_OTHER_METHODS_LOOKUPS.csv`. The queries that originally surfaced these works are the competitor searches in S2.6.

## S2.6 Prior-review (competitor) and novelty searches

These searches, run before corpus screening (8–10 September 2026), served the competitor audit that informs Section 2 of the manuscript and the prior-survey comparison in S9. They restricted results to surveys, reviews and SoKs (families S1–S3) or to trust vocabulary (S4), and none contributed primary studies directly. Records found in them reached the review only through the other-methods arm (S2.5). The complete saved record of each search, including the executed URL or string, fields, year limits, sub-query decompositions and export route, is reproduced verbatim in the exact_query column of the CSV.

| Query ID | Source | Date | Result count (as recorded) | Access / export status |
|---|---|---|---|---|
| WOS-S1 | Web of Science Core Collection | NOT SEARCHED (access attempted 2026-09-09) | NOT SEARCHED (not zero) | No document-search entitlement through the institutional or personal Clarivate session; not bypassed |
| WOS-S2 | Web of Science Core Collection | NOT SEARCHED (access attempted 2026-09-09) | NOT SEARCHED (not zero) | No document-search entitlement through the institutional or personal Clarivate session; not bypassed |
| WOS-S3 | Web of Science Core Collection | NOT SEARCHED (access attempted 2026-09-09) | NOT SEARCHED (not zero) | No document-search entitlement through the institutional or personal Clarivate session; not bypassed |
| WOS-S4 | Web of Science Core Collection | NOT SEARCHED (access attempted 2026-09-09) | NOT SEARCHED (not zero) | No document-search entitlement through the institutional or personal Clarivate session; not bypassed |
| SCOPUS-S1 | Scopus | 2026-09-09 | 211 | Editor did not accept input; page reported No search terms entered; specialized editor fill/type attempts failed; Export button shows: To us |
| SCOPUS-S2 | Scopus | 2026-09-09 | 189 | None. Select all information; truncation off; single batch.; Same personal-account export gate.; User reported sign-in complete; Export stil |
| SCOPUS-S3 | Scopus | 2026-09-09 | 62 | None. Select all information; truncation off; single batch.; Same personal-account export gate. |
| SCOPUS-S4-TRUST | Scopus | 2026-09-09 | 5 | None. Select all information; truncation off; single batch.; Same personal-account export gate. |
| IEEE-S1 | IEEE Xplore | 2026-09-09 | 126 (Conferences 95; Journals 25; Books 3; Early Access 3) | None for the search. Export via the native Export > Results > Download dialog succeeded (one CSV, 126 rows). |
| IEEE-S2 | IEEE Xplore | 2026-09-09 | 139 (Conferences 111; Journals 22; Early Access 3; Books 2; Magazines 1) | Native Export dialog opened but Chrome did not save the file after the first export (a browser-side download block on repeated site-initiate |
| IEEE-S3 | IEEE Xplore | 2026-09-09 | 74 (Conferences 56; Journals 14; Early Access 2; Books 1; Magazines 1) | Same export route as S2 (native export endpoint captured from the authenticated page). |
| IEEE-S4-TRUST | IEEE Xplore | 2026-09-09 | 9 (Conferences 6; Journals 3) | Same export route as S2. |
| ACM-S1 | ACM Digital Library | 2026-09-09 | 83 (per-record content types: research-article 63; short-paper 6; poster 4; survey 2; keyn | Native export unavailable (Premium feature). Capture holds DOI, type, date, title, authors, venue, pages, ~250-char abstract snippet, citati |
| ACM-S2 | ACM Digital Library | 2026-09-09 | 78 (Content Type facet: Research Article 54; Short Paper 8; Extended Abstract 4; Poster 4; | Same as ACM-S1. |
| ACM-S3 | ACM Digital Library | 2026-09-09 | 16 (Content Type facet: Research Article 13; Abstract 1; Poster 1; Survey 1) | Same as ACM-S1. |
| ACM-S4-TRUST | ACM Digital Library | 2026-09-09 | 2 (Content Type facet: Poster 1; Research Article 1) | Same as ACM-S1. |
| SD-S1 | ScienceDirect | 2026-09-09 | 35 raw rows over 24 sub-queries -> 21 unique records (sub-query counts: see searches/phase | Decomposed into 24 sub-queries (max 8 connectors each; union equals the full query by Boolean distributivity). All 24 executed natively. |
| SD-S2 | ScienceDirect | 2026-09-09 | 51 raw rows over 12 sub-queries -> 38 unique records | Decomposed into 12 sub-queries; all 12 executed natively (two of them re-run after a transient platform error page). |
| SD-S3 | ScienceDirect | 2026-09-09 | INCOMPLETE: 16 of 40 sub-queries executed (1 raw row -> 1 unique record); sub-queries 17-4 | Platform rate block: from sub-query 17 onward the search endpoint returned the Elsevier/Cloudflare page "There was a problem providing the c |
| SD-S4-TRUST | ScienceDirect | 2026-09-09 | NOT EXECUTED (0 of 64 sub-queries): platform rate block (see SD-S3). Not a zero result. | See SD-S3. |
| SD-SUPERSET-A | ScienceDirect | 2026-09-10 | 137 results (2 pages) | RIS carries title, authors, journal, volume/issue/pages, year/date, ISSN, DOI, PII URL, author keywords, abstract; article type and open-acc |
| SD-SUPERSET-B | ScienceDirect | 2026-09-10 | 2,345 results (24 pages; facet: Review articles 938, Research articles 964, Encyclopedia 5 | Bare "forensics"/"forgery" pull in forensic medicine and document forgery; noise removed by the local derivation, not by native filters. |
| SD-SUPERSET-C | ScienceDirect | 2026-09-10 | n/a | NOT EXECUTED: the Elsevier/Cloudflare block appeared on the Superset B page-24 export request before Superset C was submitted; per the stop  |
| SPR-S1 | SpringerLink | 2026-09-09 | 1,107 (Chapter 626; Article 481; Research article 384; Conference paper 295; Review articl | Keywords scope is full text (superset of title/abstract/keywords); export cap 1,000 per download. |
| SPR-S2 | SpringerLink | 2026-09-09 | 2,618 (Chapter 1,440; Article 1,178; Research article 864; Conference paper 544; Review ar | As SPR-S1; the 2026 slice exceeded the export cap and was recovered with two opposite date sorts. |
| SPR-S3 | SpringerLink | 2026-09-09 | 843 (Chapter 431; Article 411; Research article 297; Conference paper 192; Review article  | As SPR-S1. |
| SPR-S4-TRUST | SpringerLink | 2026-09-09 | 342 (Chapter 184; Article 158; Research article 104; Conference paper 48; Review article 4 | As SPR-S1. |
| CVF-S1 | CVF Open Access | 2026-09-10 | Title level: 0; title + abstract (229-record shortlist): 23 (all primary studies; "state o | Title-level counts are NOT equivalent to TITLE-ABS-KEY; abstracts exist only for the 229 shortlist records fetched from official pages. |
| CVF-S2 | CVF Open Access | 2026-09-10 | Title level: 0; title + abstract (shortlist): 0 | As above. |
| CVF-S3 | CVF Open Access | 2026-09-10 | Title level: 0; title + abstract (shortlist): 0 | As above. |
| CVF-S4-TRUST | CVF Open Access | 2026-09-10 | Title level: 0; title + abstract (shortlist): 0 | As above. |
| OR-S1 | OpenReview | 2026-09-10 | 251 (all sources; mostly primary studies matching "state of the art") | Superset pool is term-based, not exhaustive; keyword field present only on native submissions. |
| OR-S2 | OpenReview | 2026-09-10 | 76 | As above. |
| OR-S3 | OpenReview | 2026-09-10 | 14 | As above. |
| OR-S4-TRUST | OpenReview | 2026-09-10 | 8 | As above. |
| ACL-S1 | ACL Anthology | 2026-09-10 | 8 | Title+abstract only (no keyword field). |
| ACL-S2 | ACL Anthology | 2026-09-10 | 2 | Title+abstract only. |
| ACL-S3 | ACL Anthology | 2026-09-10 | 0 (search executed successfully; no record satisfies all four clauses) | Title+abstract only. |
| ACL-S4-TRUST | ACL Anthology | 2026-09-10 | 1 (C01) | Title+abstract only. |

Google Scholar: 98 queries on 10 September 2026 (approximate visible counts only; first page inspected; the sweep stopped at a bot check, which was not bypassed). AAAI Digital Library: 38 native / derived searches. ECCV proceedings title lists: 23 title-pattern checks. Phase 1 general web discovery (8 September 2026): 12 batches whose exact syntax is **EXACT_QUERY_NOT_RECOVERABLE**, because the discovery tool recorded query summaries and no result totals; the summaries are given in the CSV.

## S2.7 Access log and caveats

- **Web of Science:** not searched (no entitlement). Prepared TS= queries for the competitor searches are kept for provenance only and are listed as NOT SEARCHED, never as zero results.
- **ScienceDirect, competitor searches (9–10 September 2026):** partially executed. S1 and S2 ran in full through sub-queries; S3 ran 16 of 40 sub-queries and S4 none of 64 before the platform returned an access block, which was not bypassed. Superset A ran; Superset B was exported except its last page, whose records were captured from the results page; Superset C was not executed. These gaps affect only the competitor audit. The formal ScienceDirect search on 11 September 2026 ran in full (20 of 20 sub-queries).
- **SpringerLink:** full-text scope only; local title + abstract derivation without keywords, so a work matching the concept only through keywords could be missed. The failed unsplit P query is recorded as failed.
- **ACM Digital Library:** incomplete native truncation, handled by the DOM ∧ FM superset and local derivation.
- **IEEE Xplore:** the All Metadata field is broader than title, abstract and keywords. 411 of 923 records matched only through metadata not in the export (407 of them were among the records ready for screening). They were retained as native results, and screening removed the noise.
- **Scopus:** the day-level cutoff was enforced by the export date; case-insensitive matching noise was removed at screening.
- **Google Scholar and DBLP:** bot checks were met and not bypassed; searching stopped. Semantic Scholar, listed in the protocol, was not used.
- **arXiv:** not a literature source; arXiv/CoRR identifiers link versions only.

Sources: `PHASE1B_DATABASE_ACCESS_LOG.csv`, `SUPPLEMENTAL_DATABASE_SEARCH_LOG.csv`, `PHASE2D1_DATABASE_QUERY_TRANSLATIONS.md`, `SEARCH_SOURCE_ROLE_AUDIT.csv` and `D-20260909-01`.
