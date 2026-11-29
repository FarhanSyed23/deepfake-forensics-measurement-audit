"""Reproduce the downstream quantitative results of the review from the released data.

usage:
    python run_analysis.py                 # recompute, regenerate figures (if matplotlib is installed), verify
    python run_analysis.py --no-figures    # numerical reproduction only (Python standard library)
    python run_analysis.py --output-dir DIR

Outputs are written to results/generated/ (or DIR). The exit code is 0 only if every comparison with the frozen
values passes. The script reproduces counts, tables, figure data, sensitivity values and PRISMA arithmetic from the
coded records. It does not reproduce the searches, screening, or coding that produced those records
(see docs/REPRODUCIBILITY_SCOPE.md).
"""
import argparse
import json
import os
import platform
import sys
from collections import Counter, OrderedDict

sys.dont_write_bytecode = True
REPO = os.path.dirname(os.path.abspath(__file__))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

from analysis import audit                      # noqa: E402
from analysis.common import DATA, path, read_csv, sha256, write_csv   # noqa: E402
from validation import verify                   # noqa: E402

MIN_PY = (3, 8)


def main():
    ap = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    ap.add_argument("--no-figures", action="store_true", help="skip figure regeneration (no matplotlib needed)")
    ap.add_argument("--output-dir", default=os.path.join(REPO, "results", "generated"),
                    help="folder for all outputs (default: results/generated/)")
    a = ap.parse_args()
    if sys.version_info < MIN_PY:
        sys.exit("Python %d.%d or later is required." % MIN_PY)
    out = os.path.abspath(a.output_dir)
    os.makedirs(out, exist_ok=True)
    print("Loading released data from", os.path.join(REPO, "data"))
    ds = audit.Dataset()

    # ---------------------------------------------------------------- recomputed results
    h = audit.headline(ds)
    with open(os.path.join(out, "headline_counts.json"), "w", encoding="utf-8") as f:
        json.dump(h, f, indent=1)
    write_csv(os.path.join(out, "table5_claims_and_evidence_profile.csv"), audit.table5(ds))
    fd = audit.figure_data(ds)
    for name, rows in fd.items():
        write_csv(os.path.join(out, "figure_data", name), rows)
    spec3 = read_csv(("results", "reference_frozen", "table_data", "TABLE02_CORPUS_LANDSCAPE.csv"))
    write_csv(os.path.join(out, "table3_corpus_characteristics.csv"), audit.table3_landscape(ds, spec3))
    write_csv(os.path.join(out, "table6_measurement_substitutions.csv"), audit.table6_substitutions(ds))
    spec7 = read_csv(("results", "supplementary_tables", "PHASE4D2_S7_TABLES_LONG.csv"))
    write_csv(os.path.join(out, "supplement_S7_tables_recomputed.csv"), audit.s7_tables(ds, spec7))
    write_csv(os.path.join(out, "supplement_S8_sensitivity_recomputed.csv"), audit.s8_sensitivity(ds))
    write_csv(os.path.join(out, "prisma_accounting_checks.csv"), audit.prisma_checks(ds))
    write_csv(os.path.join(out, "record_consistency_checks.csv"), audit.consistency_checks(ds))
    write_csv(os.path.join(out, "study_partition_134.csv"),
              [OrderedDict([("DFM_ID", d)] + list(v.items())) for d, v in audit.partition(ds.claim_records()).items()])
    with open(os.path.join(out, "manuscript_text_numbers.json"), "w", encoding="utf-8") as f:
        json.dump(audit.manuscript_numbers(ds), f, indent=1)

    # ---------------------------------------------------------------- figures (optional)
    ledger, fig_note = None, "skipped (--no-figures)"
    if not a.no_figures:
        try:
            import matplotlib  # noqa: F401
        except ImportError:
            fig_note = "skipped: matplotlib is not installed (pip install -r requirements.txt)"
        else:
            from visualization import build_figures
            ledger = build_figures.build(os.path.join(out, "figure_data"), os.path.join(out, "figures"))
            fig_note = "regenerated with matplotlib %s" % matplotlib.__version__
    print("Figures:", fig_note)

    # ---------------------------------------------------------------- verification against frozen values
    res = verify.run_all(ds, ledger)
    write_csv(os.path.join(out, "verification_results.csv"),
              [OrderedDict((k, json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in r.items()) for r in res])
    groups = OrderedDict()
    for r in res:
        g = groups.setdefault(r["group"], Counter())
        g["pass" if r["ok"] is True else ("fail" if r["ok"] is False else "not computable")] += 1
    fails = [r for r in res if r["ok"] is False]
    env = OrderedDict([("python", sys.version.split()[0]), ("platform", platform.platform()),
                       ("figures", fig_note)])
    summary = OrderedDict([("environment", env), ("groups", groups), ("n_checks", len(res)), ("n_fail", len(fails)),
                           ("n_not_computable", sum(r["ok"] is None for r in res)),
                           ("input_sha256", OrderedDict((k, sha256(path(*v))) for k, v in sorted(DATA.items()))),
                           ("verdict", "PASS" if not fails else "FAIL")])
    with open(os.path.join(out, "verification_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    lines = ["# Verification summary", "", "Verdict: **%s** (%d checks, %d failed, %d not computable from the released fields)."
             % (summary["verdict"], len(res), len(fails), summary["n_not_computable"]), "",
             "Python %s on %s. Figures: %s." % (env["python"], env["platform"], fig_note), "",
             "| Check group | Pass | Fail | Not computable |", "|---|---|---|---|"]
    lines += ["| %s | %d | %d | %d |" % (g, c["pass"], c["fail"], c["not computable"]) for g, c in groups.items()]
    if fails:
        lines += ["", "## Failed checks", ""] + ["- %s: %s computed %s, expected %s" % (r["group"], r["check"], r["computed"], r["expected"]) for r in fails]
    with open(os.path.join(out, "VERIFICATION_SUMMARY.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[2:]))
    print("\nOutputs written to", out)
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
