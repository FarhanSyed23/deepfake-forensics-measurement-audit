"""Shared constants and file access for the release analysis (Python standard library only).

All paths are relative to the repository root, so the analysis runs from any checkout location.
"""
import csv
import hashlib
import os

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def path(*parts):
    return os.path.join(REPO, *parts)


DATA = {
    "included_studies": ("data", "included_studies", "PHASE4D2_INCLUDED_STUDIES.csv"),
    "cited_studies": ("data", "included_studies", "V3_MAIN_TEXT_CITED_STUDIES.csv"),
    "evidence": ("data", "coded", "PHASE4D2_STUDY_PROPERTY_EVIDENCE.csv"),
    "states": ("data", "coded", "PHASE4D2_STUDY_PROPERTY_STATES.csv"),
    "study_fields": ("data", "coded", "V3_STUDY_LEVEL_CODED_FIELDS.csv"),
    "study_fields_extra": ("data", "coded", "PUBLIC_V1_STUDY_LEVEL_ADDITIONAL_CODED_FIELDS.csv"),
    "property_fields": ("data", "coded", "PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv"),
    "evidence_links": ("data", "coded", "PUBLIC_V1_EVIDENCE_LINKAGE.csv"),
    "prisma_counts": ("data", "prisma", "PHASE4D2_PRISMA_COUNTS.csv"),
    "label_map": ("codebook", "PHASE4B_PUBLICATION_LABEL_MAP.csv"),
}

# ten specific trust properties (internal family codes) and the eleven reporting rows of Table 5 / Figs. 4-5
FAMILIES = ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "F09", "F10"]
ROWS11 = ["F01-LOC", "F01-RAT", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "F09", "F10"]
SUBTYPE_OF_ROW = {"F01-LOC": "LOCALIZATION_EVIDENCE", "F01-RAT": "RATIONALE_EVIDENCE"}

# property-state ladder (codebook v1.1, section on property states)
STATES = ["PROPERTY_NOT_PRESENT", "PROPERTY_MENTIONED_ONLY", "PROPERTY_IMPLEMENTED_NOT_CLAIMED",
          "PROPERTY_CLAIMED_NOT_EVALUATED", "PROPERTY_MEASURED_NOT_CLAIMED", "PROPERTY_EVALUATED",
          "PROPERTY_INDEPENDENTLY_VERIFIED"]
STATE_ABBR = dict(zip(STATES, ["NP", "MO", "INC", "CNE", "MNC", "EV", "IV"]))
CLAIMED_STATES = {"PROPERTY_CLAIMED_NOT_EVALUATED", "PROPERTY_EVALUATED", "PROPERTY_INDEPENDENTLY_VERIFIED"}
IN_CONSTRUCT_STATES = {"PROPERTY_MEASURED_NOT_CLAIMED", "PROPERTY_EVALUATED", "PROPERTY_INDEPENDENTLY_VERIFIED"}

# measurement-validity categories (claim-record level)
DA, PP, CM, NE, NA = "ALIGNED", "PARTIAL_PROXY", "MISMATCHED", "NOT_EVALUATED", "N/A"
CLAIM_STRENGTHS = {"IMPLICIT_PROPERTY_CLAIM", "EXPLICIT_PROPERTY_CLAIM", "STRONG_TRUSTWORTHINESS_CLAIM"}

SHIFT_FLAGS = ["generator_shift_tested", "dataset_shift_tested", "domain_shift_tested", "corruption_shift_tested",
               "adversarial_shift_tested", "other_shift_tested"]


def read_csv(key_or_parts):
    parts = DATA[key_or_parts] if isinstance(key_or_parts, str) and key_or_parts in DATA else key_or_parts
    p = path(*parts) if isinstance(parts, (tuple, list)) else parts
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(p, rows, fields=None):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fields = fields or (list(rows[0].keys()) if rows else [])
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def tokens(value):
    """Split a multi-valued coded field on ';'. Free-text OTHER_SPECIFY entries collapse to the token OTHER_SPECIFY."""
    out = []
    for t in str(value).split(";"):
        t = t.strip()
        if not t:
            continue
        if t.startswith("OTHER_SPECIFY"):
            t = "OTHER_SPECIFY"
        if t not in out:
            out.append(t)
    return out


def pct(n, d):
    """Percentage rounded to one decimal place for display (unrounded values are never compared after rounding)."""
    return "" if not d else "%.1f" % round(100.0 * n / d, 1)
