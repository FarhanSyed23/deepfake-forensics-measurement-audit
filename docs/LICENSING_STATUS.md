# Licensing and redistribution status

**Status: no licence has been applied.** The authors have not yet chosen a licence for the data, the documentation or the code. Until a `LICENSE` file is added, no reuse rights are granted beyond those provided by law and by the hosting platform's terms of service. Please contact the corresponding author for any other reuse.

## What the release contains

**Author-created derived materials.** These are the review's own work:
- coding records and property states;
- the codebook and data dictionaries;
- search strategies and PRISMA accounting;
- the protocol and its amendments;
- aggregate tables and the analysis code.

**Short descriptive text written during coding.** Found in `measurement_target_short`, `notes` and the `OTHER_SPECIFY` entries.

**Short verbatim quotations from the reviewed studies.** Up to about 23 words each, used to locate claims and evidence:
- in `evidence_location` of `data/coded/PUBLIC_V1_EVIDENCE_LINKAGE.csv`;
- in `notes` of `data/coded/PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv`.

**Bibliographic metadata of the included and excluded studies.** Authors, titles, venues and identifiers, including Scopus record identifiers.

## What the release deliberately excludes

- **Third-party full texts.** Article PDFs, extracted full texts and longer passages from them. The S14 source-verification file is released with its excerpt column removed.
- **Native database exports.** Exports from Scopus, IEEE Xplore, ACM Digital Library, ScienceDirect and SpringerLink, which carry abstracts and indexing fields. Only record identifiers and titles derived from them are kept.
- **The frozen verbatim-claim field** of the coding records.
- **Coder metadata and process files.** Coder identifiers, coding rounds and coder notes; prompts, agent instructions, session logs and working files.

## Public-copy redactions

Two of the 32 Supplementary Material data files differ from the submitted supplement copy. Each change is recorded in `docs/SOURCE_TO_RELEASE_INVENTORY.csv`.

| File | Change |
|---|---|
| `methodology/search_strategies/PHASE4D2_SEARCH_STRATEGIES.csv` | Removed an institutional IP address, a Cloudflare reference number and an institutional library customer ID from access-context notes. V1.1: the same original values were also removed from `docs/SOURCE_TO_RELEASE_INVENTORY.csv`, where V1 had recorded them in its change log. |
| `methodology/novelty_audit/NOVELTY_AUDIT_REPORT.md` | Omitted an unconfirmed identification of the authors of an anonymous journal submission. Reworded a contrast ("not human-adjudicated claim records") that could be read as implying human adjudication in this review. |

## Items for the authors to confirm before a licence is applied

1. **Choice of licence.** A data and documentation licence, and a code licence.
2. **Bibliographic records from database exports.** Whether redistributing titles and identifiers taken from database exports is consistent with the institutional subscription terms. This applies to:
   - `data/included_studies/PHASE4D2_INCLUDED_STUDIES.csv`;
   - `data/prisma/PHASE4D2_STUDIES_EXCLUDED_WITH_REASONS.csv`;
   - `data/prisma/PHASE4D2_NOT_RETRIEVED.csv`;
   - `methodology/search_strategies/`.
3. **Short quotations.** Whether the short verbatim quotations in `evidence_location` and `notes` may remain. They are brief and serve identification and criticism, but this is the authors' judgement.
4. **Access-context notes in the search records.** `methodology/search_strategies/PHASE4D2_SEARCH_STRATEGIES.csv` records, for each database session:
   - whether an institutional or a personal account was signed in (account names are redacted as `[ACCOUNT HOLDER]`);
   - how the agent sessions were run (browser-driven result pages, pauses for the account holder, rate limits).

   The authors should confirm that these notes may remain public.
5. **Process notes in the frozen records.** For example, a note "Author check before submission" in `PHASE4D2_INCLUDED_STUDIES.csv` (DFM-0211), and the first-person working style of `NOVELTY_AUDIT_REPORT.md`. These are kept as provenance. The authors may prefer to resolve the note or to exclude the memo.
6. **Third-party files.** None are bundled. The figure code uses matplotlib, which is installed separately and is not redistributed here.

## Proposed licences (V1.1, not activated)

Proposed (pending rights-holder authorization): CC BY 4.0 for original data and documentation, MIT for executable software (`analysis/`, `validation/`, `visualization/`, `run_analysis.py`). Bibliographic metadata, titles, identifiers and short quotations taken from third-party works are outside the proposed scope. Draft texts and scope statement are in the separate `PROPOSED_LICENSES/` folder of the V1.1 delivery. **No `LICENSE` file is part of this release and no licence applies until the authors confirm.**
