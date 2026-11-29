"""Recompute the review's quantitative results from the released data files.

Written for the public release. The definitions follow the frozen project analysis (Phase 3C synthesis and
Phase 4B publication assets; see docs/REPRODUCIBILITY_SCOPE.md). Nothing in this module reads an expected result:
every value is computed from the coded records in data/. Comparison with the frozen values happens in
validation/verify.py.
"""
from collections import Counter, OrderedDict, defaultdict

from analysis.common import (CLAIM_STRENGTHS, CLAIMED_STATES, CM, DA, FAMILIES, IN_CONSTRUCT_STATES, NA, NE, PP,
                             ROWS11, SHIFT_FLAGS, STATE_ABBR, STATES, SUBTYPE_OF_ROW, pct, read_csv, tokens)


# ====================================================================== loading
class Dataset(object):
    """All released analytical records, joined on DFM_ID and property_row_id."""

    def __init__(self):
        self.included = read_csv("included_studies")
        self.cited = read_csv("cited_studies")
        self.evidence = read_csv("evidence")
        self.states_raw = read_csv("states")
        study = read_csv("study_fields")
        extra = {r["DFM_ID"]: r for r in read_csv("study_fields_extra")}
        self.study = OrderedDict()
        for r in study:
            row = dict(r)
            row.update({k: v for k, v in extra[r["DFM_ID"]].items() if k != "DFM_ID"})
            self.study[r["DFM_ID"]] = row
        self.extra_ids = set(extra)
        self.records = read_csv("property_fields")
        for r in self.records:
            fam = r["trust_property_family"]
            r["fam"] = fam[:3] if fam.startswith("F") else fam[:2]
            r["specific"] = fam.startswith("F")
            r["claim"] = r["claim_strength"] in CLAIM_STRENGTHS
            r["align"] = r["measurement_validity_alignment"]
        self.links = read_csv("evidence_links")
        self.prisma = OrderedDict((r["count_id"], r) for r in read_csv("prisma_counts"))
        self.labels = read_csv("label_map")
        lab = defaultdict(dict)
        for r in self.labels:
            lab[r["layer"]][r["internal_code"]] = r
        self.lab = lab
        # study-property states: publication labels -> internal codes
        prop_by_label = {lab["property"][f]["publication_label"]: f for f in FAMILIES}
        state_by_label = {lab["state"][STATE_ABBR[s]]["publication_label"]: s for s in STATES}
        self.state_columns = [c for c in self.states_raw[0] if c != "DFM_ID"]
        self.states = OrderedDict()
        self.unknown_state_cells = []
        for r in self.states_raw:
            cell = {}
            for c in self.state_columns:
                code = state_by_label.get(r[c])
                if code is None:
                    self.unknown_state_cells.append((r["DFM_ID"], c, r[c]))
                cell[prop_by_label[c]] = code
            self.states[r["DFM_ID"]] = cell
        self.ids = [r["DFM_ID"] for r in self.included]

    # ---- record subsets
    def specific_records(self):
        return [r for r in self.records if r["specific"]]

    def claim_records(self, rows=None):
        rows = self.specific_records() if rows is None else rows
        return [r for r in rows if r["specific"] and r["claim"]]

    def row_subset(self, code, rows=None):
        rows = self.specific_records() if rows is None else rows
        fam = code[:3]
        st = SUBTYPE_OF_ROW.get(code)
        return [r for r in rows if r["fam"] == fam and (st is None or r["property_subtype"] == st)]

    def label(self, layer, code):
        return self.lab[layer][code]["publication_label"]

    def short(self, layer, code):
        return self.lab[layer][code]["short_label"]


def any_shift(study_row):
    return any(study_row[c].upper().startswith("Y") for c in SHIFT_FLAGS)


def da_of(rows):
    return sum(r["align"] == DA for r in rows), len(rows)


def study_sets(rows):
    """(claiming, in-construct, directly aligned) study sets from claim records (Phase 3C definition)."""
    c = {r["DFM_ID"] for r in rows if r["claim"]}
    e = {r["DFM_ID"] for r in rows if r["claim"] and r["align"] in (DA, PP)}
    a = {r["DFM_ID"] for r in rows if r["claim"] and r["align"] == DA}
    return c, e, a


def partition(claims):
    """Study-level evaluation category over all specific claim records of each claiming study.

    Group codes follow the frozen partition file: G1 = at least one directly aligned record; G3 = partial proxy at
    best (a partial-proxy record, no directly aligned record); G2 = no in-construct record.
    """
    by = defaultdict(list)
    for r in claims:
        by[r["DFM_ID"]].append(r)
    out = OrderedDict()
    for d in sorted(by):
        al = {r["align"] for r in by[d]}
        grp = "G1_GE1_DIRECTLY_ALIGNED" if DA in al else ("G3_PARTIAL_PROXY_ONLY" if PP in al else "G2_NO_IN_CONSTRUCT")
        cnt = Counter(r["align"] for r in by[d])
        out[d] = {"partition_group": grp, "core_claim_records": len(by[d]), "directly_aligned_claim_records": cnt[DA],
                  "partial_proxy_claim_records": cnt[PP], "construct_mismatched_claim_records": cnt[CM],
                  "no_empirical_evaluation_claim_records": cnt[NE]}
    return out


# ====================================================================== headline counts
def headline(ds):
    m = OrderedDict()
    ids = ds.ids
    m["included_primary_studies"] = len(set(ids))
    m["database_identification_arm_studies"] = sum(r["source_arm"] == "DATABASE_SEARCH" for r in ds.study.values())
    m["other_methods_identification_arm_studies"] = sum(r["source_arm"] == "OTHER_METHODS" for r in ds.study.values())
    # second reports of an included study are documented in the notes field of the included-studies file
    # ("Second archival report of the same study: <DOI>"); there is no separate coded field
    m["included_reports"] = len(set(ids)) + sum("Second archival report" in r["notes"] for r in ds.included)
    m["specific_trust_properties"] = len(ds.state_columns)
    m["study_property_states"] = sum(1 for d in ds.states for f in FAMILIES if ds.states[d].get(f))
    m["final_property_records"] = len(ds.records)
    m["evidence_links"] = len(ds.links)
    spec = ds.specific_records()
    claims = ds.claim_records()
    m["specific_property_records"] = len(spec)
    m["specific_claim_records"] = len(claims)
    m["measurements_without_a_claim"] = sum(not r["claim"] for r in spec)
    m["non_specific_property_records"] = sum(not r["specific"] for r in ds.records)
    part = partition(claims)
    g = Counter(v["partition_group"] for v in part.values())
    m["studies_claiming_specific_trust_properties"] = len(part)
    m["studies_with_at_least_one_directly_aligned_evaluation"] = g["G1_GE1_DIRECTLY_ALIGNED"]
    m["studies_partial_proxy_at_best"] = g["G3_PARTIAL_PROXY_ONLY"]
    m["studies_no_in_construct_evaluation"] = g["G2_NO_IN_CONSTRUCT"]
    a = Counter(r["align"] for r in claims)
    m["claim_records_directly_aligned"] = a[DA]
    m["claim_records_partial_proxy"] = a[PP]
    m["claim_records_construct_mismatched"] = a[CM]
    m["claim_records_no_empirical_evaluation"] = a[NE]
    m["localization_grounding_directly_aligned_of_claim_records"] = list(da_of(ds.row_subset("F01-LOC", claims)))
    m["rationale_grounding_directly_aligned_of_claim_records"] = list(da_of(ds.row_subset("F01-RAT", claims)))
    m["explanation_decision_faithfulness_directly_aligned_of_claim_records"] = list(da_of(ds.row_subset("F02", claims)))
    m["verdict_shift_tested_of_studies"] = [sum(any_shift(r) for r in ds.study.values()), len(ds.study)]
    expl = [d for d, r in ds.study.items() if r["explanation_component_present"] == "YES_SYSTEM_OUTPUT"]
    m["explanation_robustness_in_construct_of_explanation_producing_studies"] = [
        sum(ds.states[d]["F10"] in IN_CONSTRUCT_STATES for d in expl), len(expl)]
    return m


# ====================================================================== Table 5 (claims and evidence profile)
def table5(ds):
    spec = ds.specific_records()
    claims = ds.claim_records()
    rows = []
    for code in ROWS11:
        sub = ds.row_subset(code, spec)
        cl = [r for r in sub if r["claim"]]
        c, e, a = study_sets(sub)
        n = Counter(r["align"] for r in cl)
        layer = "property_subtype" if code in SUBTYPE_OF_ROW else "property"
        rows.append(OrderedDict([("row_code", code), ("property", ds.label(layer, code)),
                                 ("low_n_le14_claiming_studies", "YES" if len(c) <= 14 else "NO"),
                                 ("studies_claiming", len(c)), ("studies_in_construct_evaluation", len(e)),
                                 ("studies_directly_aligned_evaluation", len(a)), ("claim_records", len(cl)),
                                 ("directly_aligned_claim_records", n[DA]), ("partial_proxy_claim_records", n[PP]),
                                 ("construct_mismatched_claim_records", n[CM]),
                                 ("no_empirical_evaluation_claim_records", n[NE]),
                                 ("not_applicable_records_excluded", sum(not r["claim"] for r in sub)),
                                 ("property_records_all", len(sub))]))
    part = partition(claims)
    g = Counter(v["partition_group"] for v in part.values())
    n = Counter(r["align"] for r in claims)
    rows.append(OrderedDict([("row_code", "ALL_CORE"), ("property", "All specific trust properties"),
                             ("low_n_le14_claiming_studies", "NO"), ("studies_claiming", len(part)),
                             ("studies_in_construct_evaluation", g["G1_GE1_DIRECTLY_ALIGNED"] + g["G3_PARTIAL_PROXY_ONLY"]),
                             ("studies_directly_aligned_evaluation", g["G1_GE1_DIRECTLY_ALIGNED"]),
                             ("claim_records", len(claims)), ("directly_aligned_claim_records", n[DA]),
                             ("partial_proxy_claim_records", n[PP]), ("construct_mismatched_claim_records", n[CM]),
                             ("no_empirical_evaluation_claim_records", n[NE]),
                             ("not_applicable_records_excluded", sum(not r["claim"] for r in spec)),
                             ("property_records_all", len(spec))]))
    return rows


# ====================================================================== figure data (same schema as the frozen files)
PANEL_A = OrderedDict([("dataset_shift_tested", "Dataset shift"), ("generator_shift_tested", "Generator shift"),
                       ("corruption_shift_tested", "Corruption / post-processing"), ("domain_shift_tested", "Domain shift"),
                       ("other_shift_tested", "Other shift"), ("adversarial_shift_tested", "Adversarial shift")])


def figure_data(ds):
    N = len(ds.study)
    src_states = "recomputed from data/coded/PHASE4D2_STUDY_PROPERTY_STATES.csv"
    fig02 = []
    for f in FAMILIES:
        cnt = Counter(ds.states[d][f] for d in ds.states)
        for s in STATES:
            ab = STATE_ABBR[s]
            fig02.append(OrderedDict([("property_code", f), ("property_label", ds.label("property", f)),
                                      ("short_label", ds.short("property", f)), ("state_code", ab),
                                      ("state_label", ds.label("state", ab)), ("n_studies", cnt[s]),
                                      ("denominator_studies", N), ("pct_of_studies", pct(cnt[s], N)), ("unit", "studies"),
                                      ("source", src_states)]))
    t5 = {r["row_code"]: r for r in table5(ds)}
    fig03, fig04 = [], []
    for code in ROWS11:
        r = t5[code]
        layer = "property_subtype" if code in SUBTYPE_OF_ROW else "property"
        fig03.append(OrderedDict([("row_code", code), ("row_label", ds.label(layer, code)), ("short_label", ds.short(layer, code)),
                                  ("studies_claiming", r["studies_claiming"]),
                                  ("studies_in_construct_evaluation", r["studies_in_construct_evaluation"]),
                                  ("studies_directly_aligned_evaluation", r["studies_directly_aligned_evaluation"]),
                                  ("low_n_property_le14_claiming", r["low_n_le14_claiming_studies"]), ("unit", "studies"),
                                  ("source", "recomputed from claim records (PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv)")]))
        n = r["claim_records"]
        fig04.append(OrderedDict([("row_code", code), ("row_label", ds.label(layer, code)), ("short_label", ds.short(layer, code)),
                                  ("claim_records", n), ("directly_aligned", r["directly_aligned_claim_records"]),
                                  ("partial_proxy", r["partial_proxy_claim_records"]),
                                  ("construct_mismatched", r["construct_mismatched_claim_records"]),
                                  ("no_empirical_evaluation", r["no_empirical_evaluation_claim_records"]),
                                  ("pct_directly_aligned", pct(r["directly_aligned_claim_records"], n)),
                                  ("pct_partial_proxy", pct(r["partial_proxy_claim_records"], n)),
                                  ("pct_construct_mismatched", pct(r["construct_mismatched_claim_records"], n)),
                                  ("pct_no_empirical_evaluation", pct(r["no_empirical_evaluation_claim_records"], n)),
                                  ("not_applicable_records_excluded", r["not_applicable_records_excluded"]),
                                  ("property_records_all", r["property_records_all"]), ("unit", "claim records"),
                                  ("source", "recomputed from claim records (PUBLIC_V1_PROPERTY_LEVEL_CODED_FIELDS.csv)")]))
    shift_ids = [d for d, r in ds.study.items() if any_shift(r)]
    expl = [d for d, r in ds.study.items() if r["explanation_component_present"] == "YES_SYSTEM_OUTPUT"]
    f10 = {d: ds.states[d]["F10"] for d in ds.states}

    def row5(panel, code, label, n, den, p, den_label):
        return OrderedDict([("panel", panel), ("item_code", code), ("item_label", label), ("n_studies", n),
                            ("denominator_studies", den), ("pct", p), ("denominator_label", den_label),
                            ("source", "recomputed from data/coded/"), ("unit", "studies")])

    fig05 = [row5("A", "ANY_SHIFT_TESTED", "Any of the six shift types", len(shift_ids), N, pct(len(shift_ids), N), "all reviewed studies")]
    counts = [(c, sum(ds.study[d][c].upper().startswith("Y") for d in ds.study)) for c in PANEL_A]
    for c, n in sorted(counts, key=lambda t: -t[1]):
        fig05.append(row5("A", c, PANEL_A[c], n, N, pct(n, N), "all reviewed studies"))
    f10_expl = sum(f10[d] in IN_CONSTRUCT_STATES for d in expl)
    f10_shift = sum(f10[d] in IN_CONSTRUCT_STATES for d in shift_ids)
    f10_claim_expl = sum(f10[d] in CLAIMED_STATES for d in expl)
    fig05 += [row5("B", "ALL_STUDIES", "All reviewed studies", N, N, pct(N, N), "all reviewed studies"),
              row5("B", "ANY_SHIFT_TESTED", "Test verdicts under at least one shift", len(shift_ids), N, pct(len(shift_ids), N), "all reviewed studies"),
              row5("B", "EXPLANATION_SYSTEM_OUTPUT", "Produce a system-output explanation", len(expl), N, pct(len(expl), N), "all reviewed studies"),
              row5("B", "F10_IN_CONSTRUCT_AMONG_EXPLANATION",
                   "In-construct Explanation and Evidence Robustness Under Shift evaluation", f10_expl, len(expl),
                   pct(f10_expl, len(expl)), "explanation-producing studies"),
              row5("B", "F10_IN_CONSTRUCT_AMONG_SHIFT_TESTED",
                   "In-construct Explanation and Evidence Robustness Under Shift evaluation", f10_shift, len(shift_ids), "",
                   "shift-testing studies (count only; many do not produce explanations)"),
              row5("B_note", "F10_CLAIMED_AMONG_EXPLANATION", "Claim Explanation and Evidence Robustness Under Shift",
                   f10_claim_expl, len(expl), pct(f10_claim_expl, len(expl)), "explanation-producing studies")]
    return {"FIG02_PROPERTY_STATES_DATA.csv": fig02, "FIG03_CLAIM_TO_EVALUATION_DATA.csv": fig03,
            "FIG04_MEASUREMENT_VALIDITY_DATA.csv": fig04, "FIG05_SHIFT_ROBUSTNESS_DATA.csv": fig05}


# ====================================================================== study-level field counts (Table 3, S7)
def count_token(ds, field, token, ids=None):
    ids = list(ds.study) if ids is None else ids
    return sum(token in tokens(ds.study[d][field]) for d in ids)


def table3_landscape(ds, spec_rows):
    """Manuscript Table 3. Row definitions (field and code) are read from the frozen table; counts are recomputed."""
    out = []
    for r in spec_rows:
        field, token = r["source"].split(" ", 1)[1].split("=", 1)
        n = count_token(ds, field, token)
        out.append(OrderedDict([("characteristic", r["characteristic"]), ("category", r["category"]), ("field", field),
                                ("token", token), ("studies", n), ("denominator_studies", len(ds.study)),
                                ("pct_of_studies", pct(n, len(ds.study)))]))
    return out


S7_FIELDS = {  # S7 field label -> study-level column (single- or multi-valued)
    "Study type (primary)": "study_type_harmonized", "Study type (secondary; multi-valued)": "study_type_secondary",
    "Foundation-model family (multi-valued)": "FM_family", "Foundation model required at inference": "FM_required_at_inference",
    "Mechanism (multi-valued)": "mechanism_codes", "Foundation-model role (multi-valued)": "FM_role",
    "Foundation-model adaptation (multi-valued)": "FM_adaptation_status", "Modality (multi-valued)": "modality",
    "Forensic task (multi-valued)": "forensic_task", "Reasoning component present": "reasoning_component_present",
    "Reasoning type (multi-valued)": "reasoning_system_type", "Explanation component present": "explanation_component_present",
    "Explanation type (multi-valued)": "explanation_system_type", "Retrieval present": "retrieval_present",
    "Retrieval-augmented generation present": "RAG_present", "Tool use present": "tool_use_present",
    "Agent present": "agent_present", "Uncertainty component": "uncertainty_component_present",
    "Abstention option by design": "abstention_component_present",
    "External-verification component": "external_verification_component_present",
    "External evidence source at inference": "external_evidence_source_present",
    "Human involvement (multi-valued)": "human_study_present",
}


def s7_value(ds, r):
    """Recompute one row of the supplementary S7 long table. Returns (n, denominator) or None if not computable."""
    t, f, v, tok = r["table"], r["field"], r["value"], r["internal_token"]
    N = len(ds.study)
    if f in S7_FIELDS:
        return count_token(ds, S7_FIELDS[f], tok), N
    if f.startswith("Auxiliary foundation-model uses"):
        want = "NO" if tok == "NONE" else "YES"
        return sum(ds.study[d]["auxiliary_fm_use_present"] == want for d in ds.study), N
    if t.startswith("S7.5"):
        yr = v[:4]
        ids = [d for d, s in ds.study.items() if s["year"] == yr]
        claims = ds.claim_records()
        fn = {"STUDIES_IN_CORPUS": None,
              "ANY_CORE_CLAIM_ROW": lambda d: d in {c["DFM_ID"] for c in claims},
              "ANY_FAMILY_IN_CONSTRUCT_MEASURED": lambda d: any(ds.states[d][x] in IN_CONSTRUCT_STATES for x in FAMILIES),
              "ANY_CORE_ALIGNED_CLAIM_ROW": lambda d: d in {c["DFM_ID"] for c in claims if c["align"] == DA},
              "ANY_SHIFT_TESTED": lambda d: any_shift(ds.study[d]),
              "EXPLANATION_COMPONENT_YES_SYSTEM_OUTPUT": lambda d: ds.study[d]["explanation_component_present"] == "YES_SYSTEM_OUTPUT",
              "MECHANISM_P1": lambda d: "P1" in tokens(ds.study[d]["mechanism_codes"]),
              "MECHANISM_P3": lambda d: "P3" in tokens(ds.study[d]["mechanism_codes"])}
        if tok not in fn:
            return None
        if fn[tok] is None:
            return len(ids), N
        return sum(bool(fn[tok](d)) for d in ids), len(ids)
    if t.startswith("S7.6"):
        fam = {ds.label("property", x): x for x in FAMILIES}[f]
        return sum(ds.states[d][fam] == tok for d in ds.states), N
    if f.startswith("SHIFT_FLAG / "):
        col = f.split(" / ", 1)[1]
        return sum(ds.study[d][col] == v for d in ds.study), N
    if f.startswith("ANY_SHIFT_TESTED"):
        return sum(any_shift(s) for s in ds.study.values()), N
    if f.startswith("N_SHIFT_TYPES_YES"):
        return sum(sum(s[c].upper().startswith("Y") for c in SHIFT_FLAGS) == int(v) for s in ds.study.values()), N
    if f.startswith("EVALUATION_SETTING"):
        return count_token(ds, "evaluation_setting", v), N
    if f.startswith("ROW_SHIFT_CONDITION / ") or f.startswith("ROW / "):
        grp = f.split(" / ", 1)[1]
        rows = record_group(ds, grp)
        if f.startswith("ROW / "):
            return sum(r["coding_confidence"] == tok for r in rows), len(rows)
        return sum(v in tokens(r["shift_condition"]) for r in rows), len(rows)
    if f == "STUDY / ALL":
        if tok.startswith("human_verification_status="):
            return sum(s["human_verification_status"] == tok.split("=", 1)[1] for s in ds.study.values()), N
        return sum(s["coding_confidence"] == tok for s in ds.study.values()), N
    if t.startswith("S7.8"):
        ids = [d for d in ds.study if v in tokens(ds.study[d]["mechanism_codes"])]
        st = CLAIMED_STATES if f == "ANY_FAMILY_STATE_CLAIMED" else IN_CONSTRUCT_STATES
        return sum(any(ds.states[d][x] in st for x in FAMILIES) for d in ids), len(ids)
    return None


def record_group(ds, grp):
    if grp == "ALL_ROWS":
        return ds.records
    if grp == "ALL_CORE_F01_F10":
        return [r for r in ds.records if r["specific"]]
    if grp == "ALL_NONCORE_N1_N4":
        return [r for r in ds.records if not r["specific"]]
    return [r for r in ds.records if r["fam"] == grp]


def s7_tables(ds, spec_rows):
    out = []
    for r in spec_rows:
        res = s7_value(ds, r)
        o = OrderedDict((k, r[k]) for k in ("table", "field", "value", "internal_token"))
        o["n_studies"], o["denominator"] = (res if res else ("", ""))
        o["pct"] = pct(res[0], res[1]) if res else ""
        o["computable_from_release"] = "YES" if res else "NO"
        out.append(o)
    return out


# ====================================================================== Table 6 (measurement substitutions)
def table6_substitutions(ds):
    out = []
    spec = ds.specific_records()
    for al in (CM, PP):
        for f in FAMILIES:
            rows = [r for r in spec if r["fam"] == f and r["align"] == al]
            by = defaultdict(list)
            for r in rows:
                for t in tokens(r["construct_gap_pattern"]):
                    by[t].append(r)
            for t, rs in by.items():
                if t in ("NONE", "OTHER_SPECIFY"):
                    continue
                out.append(OrderedDict([("property_code", f), ("measurement_validity", al), ("substitution_pattern", t),
                                        ("claim_records", len(rs)), ("studies", len({r["DFM_ID"] for r in rs}))]))
    return out


# ====================================================================== S8 sensitivity (state reassignment)
S8_SCENARIOS = OrderedDict([("S0_BASELINE_AUTHORITATIVE", {}), ("S1_DFM0035_F01_MO", {"DFM-0035": "PROPERTY_MENTIONED_ONLY"}),
                            ("S2_DFM0168_F01_MO", {"DFM-0168": "PROPERTY_MENTIONED_ONLY"}),
                            ("S3_BOTH_F01_MO", {"DFM-0035": "PROPERTY_MENTIONED_ONLY", "DFM-0168": "PROPERTY_MENTIONED_ONLY"})])


def s8_sensitivity(ds):
    """Non-destructive: Evidence Grounding states of DFM-0035 / DFM-0168 reassigned in memory only."""
    out = []
    zero = set(ds.study) - {r["DFM_ID"] for r in ds.records}
    eg = ds.label("property", "F01")
    base = {}
    for sc, ch in S8_SCENARIOS.items():
        st = {d: dict(v) for d, v in ds.states.items()}
        for d, s in ch.items():
            st[d]["F01"] = s
        allnp = [d for d in st if all(st[d][f] == STATES[0] for f in FAMILIES)]
        res = OrderedDict()
        for s in STATES:
            res["%s: %s" % (eg, ds.label("state", STATE_ABBR[s]))] = sum(st[d]["F01"] == s for d in st)
        res["%s: any state other than Not present" % eg] = sum(st[d]["F01"] != STATES[0] for d in st)
        res["Studies with any property present"] = len(st) - len(allnp)
        res["Studies with all ten properties Not present"] = len(allnp)
        res["Studies with zero property records (invariant)"] = len(zero)
        res["Studies claiming %s (invariant)" % eg] = sum(st[d]["F01"] in CLAIMED_STATES for d in st)
        for k, v in res.items():
            if sc.startswith("S0"):
                base[k] = v
            out.append(OrderedDict([("scenario", sc), ("metric", k), ("n_studies", v), ("denominator", len(st)),
                                    ("delta_n", v - base[k])]))
    return out


# ====================================================================== numbers stated in the manuscript text
def manuscript_numbers(ds):
    """Quantities stated in the V3 manuscript text beyond the headline set (frozen validator checks 5, 7, 8)."""
    spec = ds.specific_records()
    S = [r for r in spec if r["align"] != NA]   # claim records
    claims = ds.claim_records()
    arm = {d: ("OM" if s["source_arm"] == "OTHER_METHODS" else "DB") for d, s in ds.study.items()}
    m = OrderedDict()
    neg = [r for r in S if r["claim_polarity"] == "NEGATIVE_DEFICIT"]
    m["deficit_claim_records_and_studies"] = [len(neg), len({r["DFM_ID"] for r in neg})]
    tp = [r for r in S if r["claim_subject"] == "EVALUATED_THIRD_PARTY_SYSTEMS" and r["align"] in (DA, PP)]
    m["third_party_in_construct_records_directly_aligned_studies"] = [len(tp), sum(r["align"] == DA for r in tp), len({r["DFM_ID"] for r in tp})]
    locda = [r for r in ds.row_subset("F01-LOC", S) if r["align"] == DA]
    thr = [r for r in locda if r["validity_threat_flags"].strip() not in ("", "NONE")]
    tun = [r for r in locda if "TEST_SET_TUNING" in r["validity_threat_flags"]]
    m["localization_DA_records_with_threat_flags_internal_inconsistency_test_set_tuning_records_studies"] = [
        len(thr), sum("INTERNAL_REPORTING_INCONSISTENCY" in r["validity_threat_flags"] for r in thr), len(tun), len({r["DFM_ID"] for r in tun})]
    f2 = ds.row_subset("F02", S)
    amb = [r for r in f2 if r["term_collision_status"] in ("AMBIGUOUS_TERMINOLOGY", "POTENTIAL_CONSTRUCT_COLLISION")]
    m["faithfulness_claim_records_with_ambiguous_terminology"] = len(amb)
    m["faithfulness_ambiguous_confidence_levels"] = sorted({r["coding_confidence"] for r in amb})
    hi = [r for r in S if r["coding_confidence"].upper() != "LOW"]
    m["excluding_low_confidence_localization_DA_of_records"] = list(da_of(ds.row_subset("F01-LOC", hi)))
    m["excluding_low_confidence_rationale_DA_of_records"] = list(da_of(ds.row_subset("F01-RAT", hi)))
    m["excluding_low_confidence_faithfulness_DA_of_records"] = list(da_of(ds.row_subset("F02", hi)))
    for a in ("DB", "OM"):
        sa = [r for r in S if arm[r["DFM_ID"]] == a]
        part = partition([r for r in claims if arm[r["DFM_ID"]] == a])
        g = Counter(v["partition_group"] for v in part.values())
        m["arm_%s_studies" % a] = sum(v == a for v in arm.values())
        m["arm_%s_claiming_DA_PPonly_none_NErecords_records" % a] = [len(part), g["G1_GE1_DIRECTLY_ALIGNED"], g["G3_PARTIAL_PROXY_ONLY"],
                                                                      g["G2_NO_IN_CONSTRUCT"], sum(r["align"] == NE for r in sa), len(sa)]
        m["arm_%s_localization_DA_of_records" % a] = list(da_of(ds.row_subset("F01-LOC", sa)))
        m["arm_%s_rationale_DA_of_records" % a] = list(da_of(ds.row_subset("F01-RAT", sa)))
        m["arm_%s_faithfulness_DA_of_records" % a] = list(da_of(ds.row_subset("F02", sa)))
    f10ids = {r["DFM_ID"] for r in ds.row_subset("F10", S)}
    m["F10_claiming_studies_by_explanation_status"] = dict(sorted(Counter(ds.study[d]["explanation_component_present"] for d in f10ids).items()))
    expl = [d for d, s in ds.study.items() if s["explanation_component_present"] == "YES_SYSTEM_OUTPUT"]
    ex = Counter(t for d in expl for t in tokens(ds.study[d]["explanation_system_type"]))
    m["explanation_types_among_explanation_producing_NL_saliency_localization"] = [
        ex["NATURAL_LANGUAGE_RATIONALE"], ex["SALIENCY_OR_ATTRIBUTION_MAP"], ex["LOCALIZATION_MASK_OR_BOX"]]
    f01 = [r for r in spec if r["fam"] == "F01"]
    m["evidence_grounding_property_records"] = len(f01)
    m["evidence_grounding_claim_records_localization_plus_rationale"] = len(ds.row_subset("F01-LOC", claims)) + len(ds.row_subset("F01-RAT", claims))
    m["evidence_grounding_cited_external_claim_records"] = sum(r["claim"] and r["property_subtype"] == "CITED_EXTERNAL_EVIDENCE" for r in f01)
    m["evidence_grounding_measurements_without_claim"] = sum(not r["claim"] for r in f01)
    f10 = [r for r in spec if r["fam"] == "F10"]
    m["F10_property_records_claim_records_without_claim"] = [len(f10), sum(r["claim"] for r in f10), sum(not r["claim"] for r in f10)]
    nons = {r["DFM_ID"] for r in ds.records if not r["specific"] and r["claim"]}
    spc = {r["DFM_ID"] for r in claims}
    m["studies_with_only_non_specific_trust_claims"] = len(nons - spc)
    m["explanation_layer_claim_records_rationale_faithfulness_unsupported"] = [
        len(ds.row_subset("F01-RAT", claims)), len(ds.row_subset("F02", claims)), len(ds.row_subset("F03", claims))]
    m["studies_without_specific_claim"] = len(ds.study) - len(spc)
    m["studies_claiming_each_property"] = OrderedDict((f, len({r["DFM_ID"] for r in claims if r["fam"] == f})) for f in FAMILIES)
    m["F10_claim_record_categories_DA_PP_CM_NE"] = [sum(r["align"] == x for r in ds.row_subset("F10", claims)) for x in (DA, PP, CM, NE)]
    m["zero_property_record_studies"] = len(set(ds.study) - {r["DFM_ID"] for r in ds.records})
    m["all_ten_properties_not_present_studies"] = sum(all(ds.states[d][f] == STATES[0] for f in FAMILIES) for d in ds.states)
    m["independently_verified_cells"] = sum(ds.states[d][f] == STATES[6] for d in ds.states for f in FAMILIES)
    m["main_text_cited_studies"] = len(ds.cited)
    c = {k: int(v["count"]) for k, v in ds.prisma.items()}
    m["database_arm_title_abstract_exclusions_scopus_plus_supplemental"] = c["C04"] + c["C18"]
    return m


# ====================================================================== PRISMA accounting
PRISMA_IDENTITIES = [  # (description, left-hand count id, expression over count ids)
    ("Scopus: identified - removed = screened", "C03", ["C01", "-C02"]),
    ("Scopus: screened - excluded = sought", "C05", ["C03", "-C04"]),
    ("Scopus: sought - not retrieved = assessed", "C07", ["C05", "-C06"]),
    ("Scopus: assessed - excluded = included", "C09", ["C07", "-C08"]),
    ("Supplemental: identified + held - removed = screened", "C17", ["C10", "C11", "-C12", "-C13", "-C14", "-C15", "-C16"]),
    ("Supplemental: screened - excluded = sought", "C19", ["C17", "-C18"]),
    ("Supplemental: sought - not retrieved = assessed", "C21", ["C19", "-C20"]),
    ("Supplemental: assessed - excluded = included", "C23", ["C21", "-C22"]),
    ("Database arm: screened = Scopus + supplemental", "C24", ["C03", "C17"]),
    ("Database arm: sought", "C25", ["C05", "C19"]),
    ("Database arm: not retrieved", "C26", ["C06", "C20"]),
    ("Database arm: assessed", "C27", ["C07", "C21"]),
    ("Database arm: excluded at full text", "C28", ["C08", "C22"]),
    ("Database arm: reports included", "C29", ["C09", "C23"]),
    ("Database arm: studies = reports - second report", "C31", ["C29", "-C30"]),
    ("Other methods: identified - removed - not screened = screened", "C37", ["C32", "-C33", "-C34", "-C35", "-C36"]),
    ("Other methods: screened - excluded = sought", "C39", ["C37", "-C38"]),
    ("Other methods: sought - not retrieved = assessed", "C41", ["C39", "-C40"]),
    ("Other methods: assessed - excluded = included", "C43", ["C41", "-C42"]),
    ("Both arms: sought", "C45", ["C25", "C39"]),
    ("Both arms: not retrieved", "C46", ["C26", "C40"]),
    ("Both arms: assessed", "C47", ["C27", "C41"]),
    ("Both arms: excluded at full text", "C48", ["C28", "C42"]),
    ("Both arms: reports of included studies", "C50", ["C29", "C43"]),
    ("Both arms: studies = database studies + other-methods studies - cross-arm duplicates", "C51", ["C31", "C44", "-C49"]),
]


def prisma_checks(ds):
    c = {k: int(v["count"]) for k, v in ds.prisma.items()}
    out = []
    for desc, lhs, expr in PRISMA_IDENTITIES:
        val = sum(-c[t[1:]] if t.startswith("-") else c[t] for t in expr)
        out.append(OrderedDict([("check", desc), ("count_id", lhs), ("recorded", c[lhs]), ("recomputed", val), ("ok", c[lhs] == val)]))
    h = headline(ds)
    for desc, lhs, val in [("Studies in PRISMA = studies in the coded data", "C51", h["included_primary_studies"]),
                           ("Database-arm studies in PRISMA = coded source_arm DATABASE_SEARCH", "C31", h["database_identification_arm_studies"]),
                           ("Other-methods studies in PRISMA = coded source_arm OTHER_METHODS", "C44", h["other_methods_identification_arm_studies"]),
                           ("Reports in PRISMA = studies + documented second reports", "C50", h["included_reports"])]:
        out.append(OrderedDict([("check", desc), ("count_id", lhs), ("recorded", c[lhs]), ("recomputed", val), ("ok", c[lhs] == val)]))
    nr = read_csv(("data", "prisma", "PHASE4D2_NOT_RETRIEVED.csv"))
    out.append(OrderedDict([("check", "Rows of PHASE4D2_NOT_RETRIEVED.csv = reports not retrieved (both arms)"), ("count_id", "C46"),
                            ("recorded", c["C46"]), ("recomputed", len(nr)), ("ok", len(nr) == c["C46"])]))
    ex = read_csv(("data", "prisma", "PHASE4D2_FULLTEXT_EXCLUSIONS_BY_REASON.csv"))
    tot = sum(int(r["total"]) for r in ex)
    out.append(OrderedDict([("check", "Sum of full-text exclusion reasons = reports excluded at full text (both arms)"), ("count_id", "C48"),
                            ("recorded", c["C48"]), ("recomputed", tot), ("ok", tot == c["C48"])]))
    return out


# ====================================================================== cross-file consistency of the released records
def consistency_checks(ds):
    out = []

    def add(name, ok, detail=""):
        out.append(OrderedDict([("check", name), ("ok", bool(ok)), ("detail", detail)]))

    ids = ds.ids
    add("DFM_ID unique in included-studies file", len(ids) == len(set(ids)), "%d rows" % len(ids))
    for nm, other in (("study-level coded fields", list(ds.study)), ("additional study-level fields", sorted(ds.extra_ids)),
                      ("study-property states", list(ds.states))):
        add("same 322 study IDs in %s" % nm, set(other) == set(ids), "%d IDs" % len(set(other)))
    add("every study-property cell holds a known state label", not ds.unknown_state_cells, str(ds.unknown_state_cells[:3]))
    ev = {r["property_record_id"]: r for r in ds.evidence}
    pf = {r["property_row_id"]: r for r in ds.records}
    add("property-record IDs unique", len(ev) == len(ds.evidence) and len(pf) == len(ds.records))
    add("evidence file and coded-fields file contain the same property records", set(ev) == set(pf), "%d / %d" % (len(ev), len(pf)))
    add("property-record study IDs agree", all(ev[k]["DFM_ID"] == pf[k]["DFM_ID"] for k in pf))
    add("all property records belong to included studies", all(r["DFM_ID"] in ds.study for r in ds.records))
    al_label = {k: ds.lab["alignment"][k]["publication_label"] for k in (DA, PP, CM, NE, NA)}
    bad = [k for k in pf if ev[k]["measurement_validity"] != al_label[pf[k]["align"]]]
    add("measurement-validity labels agree between the two record files", not bad, ", ".join(bad[:5]))
    bad = [k for k in pf if (ev[k]["claim_present"] == "YES") != pf[k]["claim"]]
    add("claim presence agrees between the two record files", not bad, ", ".join(bad[:5]))
    bad = [k for k in pf if (ev[k]["property_scope"] == "specific trust property") != pf[k]["specific"]]
    add("property scope agrees between the two record files", not bad, ", ".join(bad[:5]))
    bad = [k for k in pf if ev[k]["coding_confidence"] != pf[k]["coding_confidence"].lower()]
    add("coding confidence agrees between the two record files", not bad, ", ".join(bad[:5]))
    bad = [k for k in pf if not ev[k]["property"].startswith(
        ds.label("property", pf[k]["fam"]) if pf[k]["specific"] else "Non-specific")]
    add("property names agree between the two record files", not bad, ", ".join(bad[:5]))
    sl = {s: ds.label("state", STATE_ABBR[s]) for s in STATES}
    bad = [k for k in pf if pf[k]["specific"] and ev[k]["property_state"] != sl[ds.states[pf[k]["DFM_ID"]][pf[k]["fam"]]]]
    add("study-property state on each record equals the study-property state file", not bad, ", ".join(bad[:5]))
    linked = Counter(l["final_property_row_id"] for l in ds.links if l["link_role"] == "PRIMARY_ROW_EVIDENCE")
    add("every property record has exactly one primary evidence link", all(linked[k] == 1 for k in pf) and len(linked) == len(pf))
    add("every evidence link points to a released property record", all(l["final_property_row_id"] in pf for l in ds.links))
    add("evidence-link study IDs agree with their property records", all(pf[l["final_property_row_id"]]["DFM_ID"] == l["DFM_ID"] for l in ds.links))
    add("all independent-evidence weights equal 1 (raw = weighted counts)",
        all(l["independent_evidence_weight"] == "1" for l in ds.links) and all(r["independent_evidence_weight"] == "1" for r in ds.records))
    add("all records marked NOT_HUMAN_VERIFIED", all(r["human_verification_status"] == "NOT_HUMAN_VERIFIED" for r in ds.records)
        and all(r["human_verification_status"] == "NOT_HUMAN_VERIFIED" for r in ds.evidence))
    # claimed states vs claim records: the state ladder is assigned per study and property, so these should coincide
    c_all = {(r["DFM_ID"], r["fam"]) for r in ds.claim_records()}
    st_claim = {(d, f) for d in ds.states for f in FAMILIES if ds.states[d][f] in CLAIMED_STATES}
    add("study-property cells in a claimed state = cells with at least one claim record", c_all == st_claim,
        "%d cells with claim records; %d cells in a claimed state; symmetric difference %d" % (len(c_all), len(st_claim), len(c_all ^ st_claim)))
    e_all = {(r["DFM_ID"], r["fam"]) for r in ds.claim_records() if r["align"] in (DA, PP)}
    st_ev = {(d, f) for d in ds.states for f in FAMILIES if ds.states[d][f] in ("PROPERTY_EVALUATED", "PROPERTY_INDEPENDENTLY_VERIFIED")}
    add("cells 'claimed and evaluated in-construct' = cells with an in-construct claim record", e_all == st_ev,
        "%d / %d; symmetric difference %d" % (len(e_all), len(st_ev), len(e_all ^ st_ev)))
    return out
