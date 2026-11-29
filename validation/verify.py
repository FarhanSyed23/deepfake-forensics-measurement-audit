"""Compare recomputed results with the frozen values.

Each check compares a value computed by analysis/audit.py from data/ with a frozen value from
validation/acceptance_targets.json, results/reference_frozen/, results/supplementary_tables/,
results/sensitivity/ or data/prisma/. A mismatch is reported, never corrected.
"""
import json
from collections import OrderedDict

from analysis import audit
from analysis.common import path, read_csv


def _cmp(name, computed, expected, group):
    return OrderedDict([("group", group), ("check", name), ("computed", computed), ("expected", expected),
                        ("ok", computed == expected)])


def acceptance(ds):
    with open(path("validation", "acceptance_targets.json"), encoding="utf-8") as f:
        tg = json.load(f)["targets"]
    h = audit.headline(ds)
    return [_cmp(t["id"], h.get(t["id"], "NOT COMPUTED"), t["value"], "A. frozen headline counts") for t in tg]


def _num(v):
    return v if isinstance(v, int) else (int(v) if str(v).strip().lstrip("-").isdigit() else str(v))


def compare_rows(group, generated, reference, key, cols):
    gen = {tuple(str(r[k]) for k in key): r for r in generated}
    out = []
    for r in reference:
        k = tuple(str(r[x]) for x in key)
        g = gen.get(k)
        for c in cols:
            out.append(_cmp("%s %s" % ("/".join(k), c), _num(g[c]) if g else "MISSING", _num(r[c]), group))
    extra = set(gen) - {tuple(str(r[x]) for x in key) for r in reference}
    if extra:
        out.append(_cmp("generated rows absent from the frozen file", sorted(extra), [], group))
    return out


def figure_and_table_data(ds):
    out = []
    fd = audit.figure_data(ds)
    ref = lambda f: read_csv(("results", "reference_frozen", "figure_data", f))
    out += compare_rows("B. figure data (Fig. 3: property states)", fd["FIG02_PROPERTY_STATES_DATA.csv"],
                        ref("FIG02_PROPERTY_STATES_DATA.csv"), ["property_code", "state_code"], ["n_studies", "denominator_studies", "pct_of_studies"])
    out += compare_rows("B. figure data (Fig. 4: claiming to directly aligned)", fd["FIG03_CLAIM_TO_EVALUATION_DATA.csv"],
                        ref("FIG03_CLAIM_TO_EVALUATION_DATA.csv"), ["row_code"],
                        ["studies_claiming", "studies_in_construct_evaluation", "studies_directly_aligned_evaluation", "low_n_property_le14_claiming"])
    out += compare_rows("B. figure data (Fig. 5: measurement validity)", fd["FIG04_MEASUREMENT_VALIDITY_DATA.csv"],
                        ref("FIG04_MEASUREMENT_VALIDITY_DATA.csv"), ["row_code"],
                        ["claim_records", "directly_aligned", "partial_proxy", "construct_mismatched", "no_empirical_evaluation",
                         "pct_directly_aligned", "pct_partial_proxy", "pct_construct_mismatched", "pct_no_empirical_evaluation",
                         "not_applicable_records_excluded", "property_records_all"])
    out += compare_rows("B. figure data (Fig. 6: shift robustness)", fd["FIG05_SHIFT_ROBUSTNESS_DATA.csv"],
                        ref("FIG05_SHIFT_ROBUSTNESS_DATA.csv"), ["panel", "item_code"], ["n_studies", "denominator_studies", "pct"])
    tref = lambda f: read_csv(("results", "reference_frozen", "table_data", f))
    out += compare_rows("C. Table 5 (claims and evidence profile)", audit.table5(ds), tref("TABLE03_CLAIM_EVALUATION_PROFILE.csv"),
                        ["row_code"], ["studies_claiming", "studies_in_construct_evaluation", "studies_directly_aligned_evaluation",
                                       "claim_records", "directly_aligned_claim_records", "partial_proxy_claim_records",
                                       "construct_mismatched_claim_records", "no_empirical_evaluation_claim_records",
                                       "low_n_le14_claiming_studies"])
    spec = tref("TABLE02_CORPUS_LANDSCAPE.csv")
    t3 = audit.table3_landscape(ds, spec)
    for g, r in zip(t3, spec):
        out.append(_cmp("%s | %s" % (r["characteristic"], r["category"]), [g["studies"], g["denominator_studies"], g["pct_of_studies"]],
                        [int(r["studies"]), int(r["denominator_studies"]), r["pct_of_studies"]], "C. Table 3 (corpus characteristics)"))
    t6 = {(r["property_code"], r["measurement_validity"], r["substitution_pattern"]): r for r in audit.table6_substitutions(ds)}
    for r in tref("TABLE04_MEASUREMENT_SUBSTITUTIONS.csv"):
        _, al, fam, tok = r["source"].split(" ")
        g = t6.get((fam, al, tok))
        out.append(_cmp("%s %s %s" % (fam, al, tok), [g["claim_records"], g["studies"]] if g else "MISSING",
                        [int(r["claim_records"]), int(r["studies"])], "C. Table 6 (measurement substitutions)"))
    part = audit.partition(ds.claim_records())
    pref = read_csv(("results", "reference_frozen", "metrics", "PHASE4B_CLAIMING_STUDY_PARTITION_134.csv"))
    bad = [r["DFM_ID"] for r in pref if r["DFM_ID"] not in part or any(
        str(part[r["DFM_ID"]][c]) != r[c] for c in ("partition_group", "core_claim_records", "directly_aligned_claim_records",
                                                       "partial_proxy_claim_records", "construct_mismatched_claim_records",
                                                       "no_empirical_evaluation_claim_records"))]
    out.append(_cmp("per-study partition of the 134 claiming studies (group and record counts)",
                    {"studies": len(part), "mismatched_studies": bad}, {"studies": len(pref), "mismatched_studies": []},
                    "C. study-level partition"))
    return out


def supplementary(ds):
    out = []
    spec = read_csv(("results", "supplementary_tables", "PHASE4D2_S7_TABLES_LONG.csv"))
    for g, r in zip(audit.s7_tables(ds, spec), spec):
        name = "%s | %s | %s" % (r["table"].split(" ")[0], r["field"], r["value"])
        if g["computable_from_release"] != "YES":
            out.append(OrderedDict([("group", "D. Supplementary S7 tables"), ("check", name), ("computed", "NOT COMPUTABLE"),
                                    ("expected", [int(r["n_studies"]), int(r["denominator"])]), ("ok", None)]))
            continue
        out.append(_cmp(name, [g["n_studies"], g["denominator"], g["pct"]], [int(r["n_studies"]), int(r["denominator"]), r["pct"]],
                        "D. Supplementary S7 tables"))
    s8 = {(r["scenario"], r["metric"]): r for r in audit.s8_sensitivity(ds)}
    for r in read_csv(("results", "sensitivity", "PHASE4D2_S8_SENSITIVITY.csv")):
        g = s8.get((r["scenario"], r["metric"]))
        out.append(_cmp("%s | %s" % (r["scenario"], r["metric"]), [g["n_studies"], g["denominator"], g["delta_n"]] if g else "MISSING",
                        [int(r["n_studies"]), int(r["denominator"]), int(r["delta_n"])], "E. Supplementary S8 sensitivity"))
    for r in audit.prisma_checks(ds):
        out.append(_cmp("%s (%s)" % (r["check"], r["count_id"]), r["recomputed"], r["recorded"], "F. PRISMA accounting"))
    for r in audit.consistency_checks(ds):
        out.append(OrderedDict([("group", "G. cross-file consistency of the released records"), ("check", r["check"]),
                                ("computed", r["detail"]), ("expected", "consistent"), ("ok", r["ok"])]))
    return out


# Numbers stated in the V3 manuscript text beyond the headline targets (Sections III, V, VI, VIII, IX; Table 3 note).
# They are the quantities checked by the project's numeric validator for the manuscript (checks 5, 7 and 8).
MANUSCRIPT_EXPECTED = OrderedDict([
    ("deficit_claim_records_and_studies", [27, 23]),
    ("third_party_in_construct_records_directly_aligned_studies", [16, 6, 13]),
    ("localization_DA_records_with_threat_flags_internal_inconsistency_test_set_tuning_records_studies", [26, 18, 6, 5]),
    ("faithfulness_claim_records_with_ambiguous_terminology", 8),
    ("faithfulness_ambiguous_confidence_levels", ["LOW", "MEDIUM"]),
    ("excluding_low_confidence_localization_DA_of_records", [56, 81]),
    ("excluding_low_confidence_rationale_DA_of_records", [0, 62]),
    ("excluding_low_confidence_faithfulness_DA_of_records", [0, 41]),
    ("arm_DB_studies", 254), ("arm_OM_studies", 68),
    ("arm_DB_claiming_DA_PPonly_none_NErecords_records", [89, 29, 22, 38, 81, 200]),
    ("arm_OM_claiming_DA_PPonly_none_NErecords_records", [45, 14, 20, 11, 30, 147]),
    ("arm_DB_localization_DA_of_records", [35, 55]), ("arm_OM_localization_DA_of_records", [21, 27]),
    ("arm_DB_rationale_DA_of_records", [0, 37]), ("arm_OM_rationale_DA_of_records", [0, 39]),
    ("arm_DB_faithfulness_DA_of_records", [0, 32]), ("arm_OM_faithfulness_DA_of_records", [0, 19]),
    ("F10_claiming_studies_by_explanation_status", {"ANALYSIS_VISUALIZATION_ONLY": 4, "YES_SYSTEM_OUTPUT": 24}),
    ("explanation_types_among_explanation_producing_NL_saliency_localization", [87, 20, 48]),
    ("evidence_grounding_property_records", 160),
    ("evidence_grounding_claim_records_localization_plus_rationale", 158),
    ("evidence_grounding_cited_external_claim_records", 1),
    ("evidence_grounding_measurements_without_claim", 1),
    ("F10_property_records_claim_records_without_claim", [39, 36, 3]),
    ("studies_with_only_non_specific_trust_claims", 70),
    ("explanation_layer_claim_records_rationale_faithfulness_unsupported", [76, 51, 28]),
    ("studies_without_specific_claim", 188),
    ("studies_claiming_each_property", {"F01": 93, "F02": 42, "F03": 21, "F04": 7, "F05": 12, "F06": 5, "F07": 7, "F08": 12,
                                        "F09": 14, "F10": 28}),
    ("F10_claim_record_categories_DA_PP_CM_NE", [4, 21, 1, 10]),
    ("zero_property_record_studies", 117),
    ("all_ten_properties_not_present_studies", 138),
    ("independently_verified_cells", 0),
    ("main_text_cited_studies", 66),
    ("database_arm_title_abstract_exclusions_scopus_plus_supplemental", 1297),
])


def manuscript_text(ds):
    m = audit.manuscript_numbers(ds)
    return [_cmp(k, json.loads(json.dumps(m.get(k, "NOT COMPUTED"))), v, "H. numbers stated in the manuscript text")
            for k, v in MANUSCRIPT_EXPECTED.items()]


def plotted_ledger(generated_ledger_path):
    """Compare the plotted-value ledger of regenerated figures with the V3 ledger (numbers and every text string)."""
    with open(path("results", "reference_frozen", "figures", "PLOTTED_VALUES_IEEE_ACCESS_V3.json"), encoding="utf-8") as f:
        ref = json.load(f)
    with open(generated_ledger_path, encoding="utf-8") as f:
        gen = json.load(f)
    out = []
    for fig in sorted(k for k in ref if not k.startswith("_")):
        for part in sorted(ref[fig]):
            out.append(_cmp("%s %s" % (fig, part), gen.get(fig, {}).get(part, "MISSING"), ref[fig][part],
                            "I. regenerated figures vs V3 plotted-value ledger"))
    return out


def run_all(ds, ledger_path=None):
    res = acceptance(ds) + figure_and_table_data(ds) + supplementary(ds) + manuscript_text(ds)
    if ledger_path:
        res += plotted_ledger(ledger_path)
    return res
