"""Figures 2-6 of the manuscript (version 3; archive files FIG01-FIG05): plotting code of the archived V3 builder.

Public release V1 adaptation of figure_sources/build_figures_ieee_access.py from the V3 manuscript package.
Changes are limited to file locations and the entry point:
  * the style and palette modules are imported from this folder instead of absolute project paths;
  * figure data are read from a folder given by the caller (run_analysis.py passes the figure data it has just
    recomputed from data/), and the publication labels from codebook/PHASE4B_PUBLICATION_LABEL_MAP.csv;
  * outputs go to a folder given by the caller; build() replaces the former __main__ block.
The plotting functions fig01()-fig05() are unchanged. Figure numbering: FIG01 = manuscript Fig. 2 (audit chain),
FIG02 = Fig. 3, FIG03 = Fig. 4, FIG04 = Fig. 5, FIG05 = Fig. 6; manuscript Fig. 1 (PRISMA flow) is a LaTeX/TikZ source
in data/prisma/PHASE4D2_PRISMA_FLOW.tex.

History of the archived builder (kept for provenance): derived from the frozen Phase 4D-2B-R1 builder (candidate
C_PLUS); American spelling via US(); legends of Figures 2-3 moved above the plot; Figure 5 Panel B drawn as two
separate denominator bars (322 studies; 121 explanation-producing studies); V3 removed em dashes from figure text.
Figure annotations and axis limits are those of the V3 figures (for example "of 322", "All 20 ... among the 272").
They are fixed text, not computed: figures drawn from re-coded data need these labels updated by hand.
Requires matplotlib (tested with the version in requirements.txt).
"""
import sys
sys.dont_write_bytecode = True
import csv, json, os, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.text import Text
import p4d2br1_style

S = p4d2br1_style.make("C_PLUS")
S.apply()
REPO = os.path.dirname(HERE)
FD = os.path.join(REPO, "results", "generated", "figure_data") + os.sep   # replaced by build()
OUT = os.path.join(REPO, "results", "generated", "figures") + os.sep      # replaced by build()
LEDGER = {}

US_MAP = [("localisation", "localization"), ("Localisation", "Localization"), ("colour", "color"),
          ("organis", "organiz"), ("behaviour", "behavior")]


def US(t):
    for a, b in US_MAP:
        t = t.replace(a, b)
    # Phase 4D-6: no em dashes in labels: 'Evidence Grounding <em dash> localization-based' -> 'Evidence Grounding (localization-based)'
    if ' \u2014 ' in t:
        head, tail = t.split(' \u2014 ', 1)
        t = head + ' (' + tail + ')'
    return t


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


LM = {r["internal_code"]: r for r in rd(os.path.join(REPO, "codebook", "PHASE4B_PUBLICATION_LABEL_MAP.csv"))}
LAB = lambda c: US(LM[c]["publication_label"])
FAMS = ["F01", "F02", "F03", "F04", "F05", "F06", "F07", "F08", "F09", "F10"]


def wrap(t, n=S.WRAP):
    return textwrap.fill(t, n, break_on_hyphens=False)


def record(fig_id, fig):
    LEDGER.setdefault(fig_id, {}).setdefault("texts", [])
    for t in fig.findobj(Text):
        s = t.get_text()
        if s and t.get_visible():
            LEDGER[fig_id]["texts"].append(s)


def bar(fig_id, ax, key, y, w, left=0.0, **kw):
    ax.barh(y, w, left=left, **kw)
    LEDGER.setdefault(fig_id, {}).setdefault("bars", []).append({"key": key, "width": float(w), "left": float(left)})


def save(fig, stem):
    meta = {"Creator": "visualization/build_figures.py (matplotlib)", "Producer": None, "CreationDate": None}
    fig.savefig(OUT + stem + ".pdf", metadata=meta)
    fig.savefig(OUT + stem + ".png", dpi=S.EXPORT_DPI, facecolor=S.WHITE)
    plt.close(fig)


# ============================================================================ FIGURE 1 (geometry unchanged)
F1_TOP = [("Primary study", "A foundation-model\ndeepfake-forensic\nsystem or benchmark"),
          ("Trust-property claim", "A property attributed to\nthe system's output, e.g.\n'the explanation reflects\nthe evidence used'"),
          ("Supporting evidence", "What the study offers\nfor the claim: none,\nqualitative examples, or\na linked procedure"),
          ("Evaluation procedure", "e.g. localization vs\nreference masks; judge\nrating; text similarity;\ncomponent ablation"),
          ("Actual measurement target", "What the reported\nnumber actually tracks,\ne.g. region overlap;\nagreement with a text")]
F1_CLASS = ("Measurement-validity classification",
            "Does what is measured match what is claimed (on the claimed output,\nwith an appropriate reference standard, at the claim's scope)?")
F1_OUT = [("Directly aligned\nevaluation", "The claimed property is\nmeasured on the claimed\noutput against an\nappropriate reference", S.DIRECT),
          ("Partial-proxy\nevaluation", "A relevant but incomplete\nor indirect aspect of the\nclaimed property is\nmeasured", S.PROXY),
          ("Construct-mismatched\nevaluation", "The procedure offered\nmeasures a different\nconstruct or a different\noutput", S.WARM),
          ("No empirical\nevaluation", "No linked procedure,\nor qualitative examples\nonly", S.NONE)]
F1_COMPARE = "compare claimed property with measured target"
F1_ROUTE = "no evidence, or qualitative examples only"
F1_INCON = "In-construct evaluation = directly aligned or partial-proxy evaluation."
F1_EX = [("Example (localization-based grounding): ", "claim 'masks mark manipulated regions' → mask overlap with dataset masks → directly aligned."),
         ("Example (explanation–decision faithfulness): ", "claim 'the rationale reflects the decision basis' → judge-rated quality score → construct-mismatched.")]


def fig01():
    W, H = S.FIG_W, 4.22
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    lc = S.INK2
    LH_T = 0.135

    def box(x, y, w, h, title, body, fc=S.WHITE, ec=lc, lw=S.LINE_LW):
        tc = S.LABEL_INK.get(fc, S.INK)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.05", fc=fc, ec=ec, lw=lw, zorder=2))
        nt = title.count("\n") + 1
        ax.text(x + w / 2, y + h - 0.08, title, ha="center", va="top", fontsize=S.FS_TITLE_F1, weight="bold", color=tc,
                linespacing=1.12, zorder=4)
        if body:
            ax.text(x + w / 2, y + h - 0.08 - LH_T * nt - 0.07, body, ha="center", va="top", fontsize=S.FS_BODY,
                    color=tc, linespacing=1.2, zorder=4)

    def arrow(x0, y0, x1, y1, ls="-"):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=3,
                    arrowprops=dict(arrowstyle="-|>", lw=S.LINE_LW, color=lc, linestyle=ls, shrinkA=0, shrinkB=0,
                                    mutation_scale=7.5))

    ytop, xe = H - 0.07, W - 0.07
    n, g, x0, xr = 5, 0.14, 0.05, W - 0.22
    w = (xr - x0 - (n - 1) * g) / n
    ht = 0.95
    yt = H - 0.30 - ht
    xs = [x0 + i * (w + g) for i in range(n)]
    for x, (t, b) in zip(xs, F1_TOP):
        box(x, yt, w, ht, t.replace("Actual measurement target", "Actual measurement\ntarget"), b)
    for i in range(n - 1):
        arrow(xs[i] + w, yt + ht / 2, xs[i + 1], yt + ht / 2)
    yb = yt - 0.25
    c2, c5 = xs[1] + w / 2, xs[4] + w / 2
    ax.plot([c2, c2, c5, c5], [yt, yb, yb, yt], color=lc, lw=S.LINE_LW, zorder=1)
    xm = (c2 + c5) / 2
    ax.text(xm, yb + 0.04, F1_COMPARE, ha="center", va="bottom", fontsize=S.FS_NOTE, style="italic", color=S.INK2)
    cw, ch = 4.40, 0.52
    cx, cy = xm - cw / 2, yb - 0.19 - ch
    arrow(xm, yb, xm, cy + ch)
    box(cx, cy, cw, ch, F1_CLASS[0], F1_CLASS[1], fc=S.BAND)
    oh, og = 0.98, 0.13
    ow = (xe - 0.20 - x0 - 3 * og) / 4
    ybus = cy - 0.13
    oy = ybus - 0.17 - oh
    oxs = [x0 + i * (ow + og) for i in range(4)]
    for x, (t, b, fc) in zip(oxs, F1_OUT):
        box(x, oy, ow, oh, t, b, fc=fc, ec=fc, lw=0.0)
    ax.plot([xm, xm], [cy, ybus], color=lc, lw=S.LINE_LW)
    ax.plot([oxs[0] + ow / 2, max(xm, oxs[2] + ow / 2)], [ybus, ybus], color=lc, lw=S.LINE_LW)
    for x in oxs[:3]:
        arrow(x + ow / 2, ybus, x + ow / 2, oy + oh)
    sx = xs[2] + w / 2
    dash = (0, (3.2, 2.0))
    ax.plot([sx, sx, xe, xe], [yt + ht, ytop, ytop, oy + oh / 2], color=lc, lw=S.LINE_LW, ls=dash)
    arrow(xe, oy + oh / 2, oxs[3] + ow, oy + oh / 2, ls=dash)
    ax.text((sx + xe) / 2, ytop - 0.03, F1_ROUTE, ha="center", va="top", fontsize=S.FS_NOTE, style="italic", color=S.INK2)
    yk = oy - 0.06
    xa, xb = oxs[0] + 0.03, oxs[1] + ow - 0.03
    ax.plot([xa, xa, xb, xb], [yk + 0.035, yk, yk, yk + 0.035], color=lc, lw=S.LINE_LW)
    ax.text((xa + xb) / 2, yk - 0.03, F1_INCON, ha="center", va="top", fontsize=S.FS_NOTE, color=S.INK)
    ye = yk - 0.23
    ax.plot([x0, xe], [ye + 0.04, ye + 0.04], color=S.GRID, lw=0.6)
    colw = (xe - x0) / 2
    for i, (lead, rest) in enumerate(F1_EX):
        xx = x0 + i * (colw + 0.05)
        ax.text(xx, ye - 0.02, lead.strip(), ha="left", va="top", fontsize=S.FS_NOTE, color=S.INK, weight="bold")
        ax.text(xx, ye - 0.02 - 0.135, textwrap.fill(rest, 66), ha="left", va="top", fontsize=S.FS_NOTE, color=S.INK2,
                linespacing=1.2)
    record("FIG01", fig)
    save(fig, "FIG01_AUDIT_CHAIN")


# ============================================================================ FIGURE 2 (legend moved above the plot)
STATE_ORDER = ["MO", "INC", "CNE", "MNC", "EV"]
STATE_FILL = {"MO": S.NONE, "INC": S.VIOLET, "CNE": S.WARM, "MNC": S.PROXY, "EV": S.DIRECT}


def fig02():
    rows = rd(FD + "FIG02_PROPERTY_STATES_DATA.csv")
    d = {(r["property_code"], r["state_code"]): int(r["n_studies"]) for r in rows}
    fig = plt.figure(figsize=(S.FIG_W, 3.50))
    ax = fig.add_axes([0.245, 0.112, 0.575, 0.705])
    at = fig.add_axes([0.825, 0.112, 0.172, 0.705], sharey=ax)
    ys = list(range(len(FAMS)))[::-1]
    for y, f in zip(ys, FAMS):
        left = 0
        for s in STATE_ORDER:
            n = d[(f, s)]
            if n:
                fc = STATE_FILL[s]
                bar("FIG02", ax, "%s|%s" % (f, s), y, n, left, height=S.BAR_H, color=fc, edgecolor=S.WHITE,
                    linewidth=S.GAP_LW)
                if n >= 6:
                    S.seg_label(ax, left + n / 2, y, str(n), fc)
            left += n
        at.text(0.25, y, str(d[(f, "NP")]), ha="center", va="center", fontsize=S.FS_VALUE, color=S.INK)
        at.text(0.70, y, str(d[(f, "IV")]), ha="center", va="center", fontsize=S.FS_VALUE, color=S.INK)
        LEDGER["FIG02"].setdefault("columns", []).append({"property": f, "NP": d[(f, "NP")], "IV": d[(f, "IV")],
                                                          "row_total": sum(d[(f, s)] for s in STATE_ORDER) + d[(f, "NP")] + d[(f, "IV")]})
    ax.set_yticks(ys); ax.set_yticklabels([wrap(LAB(f)) for f in FAMS], linespacing=1.0)
    ax.set_xlim(0, 140); ax.set_xticks(range(0, 141, 20)); ax.set_ylim(-0.55, len(FAMS) - 0.45)
    ax.set_xlabel("Number of studies (of 322) in each state other than 'Not present'", labelpad=3)
    S.xgrid(ax)
    at.set_xlim(0, 1); at.axis("off")
    for x, t in ((0.25, "Not\npresent"), (0.70, "Independently\nverified")):
        at.text(x, len(FAMS) - 0.47, t, ha="center", va="bottom", fontsize=S.FS_NOTE, color=S.INK2, linespacing=1.0,
                clip_on=False)
    at.plot([0.02, 0.02], [-0.5, len(FAMS) - 0.5], color=S.GRID, lw=0.8, clip_on=False)
    handles = [S.patch(STATE_FILL[s], US(LM[s]["publication_label"])) for s in STATE_ORDER]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.012, 0.995), ncol=3, fontsize=S.FS_LABEL,
               title="Property state (bar segments, left to right)", title_fontsize=S.FS_NOTE, alignment="left",
               frameon=False, handlelength=1.4, columnspacing=1.3, handletextpad=0.5, labelspacing=0.35)
    record("FIG02", fig)
    save(fig, "FIG02_PROPERTY_STATES")


# ============================================================================ FIGURE 3 (legend moved above the plot)
def fig03():
    rows = rd(FD + "FIG03_CLAIM_TO_EVALUATION_DATA.csv")
    fig = plt.figure(figsize=(S.FIG_W, 3.80))
    ax = fig.add_axes([0.245, 0.104, 0.505, 0.715])
    at = fig.add_axes([0.755, 0.104, 0.24, 0.715], sharey=ax)
    ys = list(range(len(rows)))[::-1]
    for y, r in zip(ys, rows):
        c, e, a = int(r["studies_claiming"]), int(r["studies_in_construct_evaluation"]), int(r["studies_directly_aligned_evaluation"])
        assert c >= e >= a, r
        if r["low_n_property_le14_claiming"] == "YES":
            for axx in (ax, at):
                axx.axhspan(y - 0.5, y + 0.5, color=S.BAND, zorder=0, lw=0)
        bar("FIG03", ax, r["row_code"] + "|claiming", y, c, height=0.74, color=S.BASE, edgecolor=S.BASE_EDGE,
            linewidth=0.7, zorder=2)
        bar("FIG03", ax, r["row_code"] + "|in_construct", y, e, height=0.50, color=S.PROXY, linewidth=0, zorder=3)
        bar("FIG03", ax, r["row_code"] + "|directly_aligned", y, a, height=0.26, color=S.DIRECT, linewidth=0, zorder=4)
        for x, v in zip((0.17, 0.50, 0.83), (c, e, a)):
            at.text(x, y, str(v), ha="center", va="center", fontsize=S.FS_VALUE, color=S.INK)
    for x, t, fc in ((0.17, "Claiming", S.BASE), (0.50, "In-construct", S.PROXY), (0.83, "Directly\naligned", S.DIRECT)):
        at.add_patch(Rectangle((x - 0.09, len(rows) - 0.40), 0.18, 0.13, fc=fc, ec=S.BASE_EDGE if fc == S.BASE else fc,
                               lw=0.6 if fc == S.BASE else 0, clip_on=False))
        at.text(x, len(rows) - 0.20, t, ha="center", va="bottom", fontsize=S.FS_NOTE, color=S.INK2, linespacing=1.0,
                clip_on=False)
    at.set_xlim(0, 1); at.axis("off")
    ax.set_yticks(ys); ax.set_yticklabels([wrap(US(r["row_label"])) for r in rows], linespacing=1.0)
    ax.set_xlim(0, 60); ax.set_xticks(range(0, 61, 10)); ax.set_ylim(-0.55, len(rows) - 0.45)
    ax.set_xlabel("Number of studies", labelpad=3)
    S.xgrid(ax)
    handles = [S.patch(S.BASE, "Studies claiming the property", ec=S.BASE_EDGE, lw=0.6),
               S.patch(S.PROXY, "… of which: with in-construct evaluation"),
               S.patch(S.DIRECT, "… of which: with directly aligned evaluation"),
               S.patch(S.BAND, "Shaded row: property claimed by ≤ 14 studies (read as counts)", ec=S.NONE, lw=0.4)]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.012, 0.995), ncol=2, fontsize=S.FS_LABEL,
               title="Nested bars: each inner bar is a subset of the bar around it", title_fontsize=S.FS_NOTE,
               alignment="left", frameon=False, handlelength=1.4, columnspacing=1.6, handletextpad=0.5,
               labelspacing=0.35)
    record("FIG03", fig)
    save(fig, "FIG03_CLAIM_TO_EVALUATION")


# ============================================================================ FIGURE 4 (spelling only)
ALIGN = [("directly_aligned", "ALIGNED", S.DIRECT), ("partial_proxy", "PARTIAL_PROXY", S.PROXY),
         ("construct_mismatched", "MISMATCHED", S.WARM), ("no_empirical_evaluation", "NOT_EVALUATED", S.NONE)]


def fig04():
    rows = rd(FD + "FIG04_MEASUREMENT_VALIDITY_DATA.csv")
    fig = plt.figure(figsize=(S.FIG_W, 3.44))
    ax = fig.add_axes([0.245, 0.113, 0.66, 0.79])
    ys = list(range(len(rows)))[::-1]
    for y, r in zip(ys, rows):
        n = int(r["claim_records"]); left = 0.0
        assert sum(int(r[k]) for k, _, _ in ALIGN) == n, r
        for k, tok, fc in ALIGN:
            v = int(r[k]); wdt = 100.0 * v / n
            if v:
                bar("FIG04", ax, "%s|%s" % (r["row_code"], k), y, wdt, left, height=S.BAR_H, color=fc,
                    edgecolor=S.WHITE, linewidth=S.GAP_LW)
                if wdt >= 6:
                    S.seg_label(ax, left + wdt / 2, y, str(v), fc)
            LEDGER["FIG04"].setdefault("counts", []).append({"row": r["row_code"], "category": k, "count": v, "n": n})
            left += wdt
        ax.text(101.5, y, "n = %d" % n, ha="left", va="center", fontsize=S.FS_VALUE, color=S.INK, clip_on=False)
    ax.set_yticks(ys); ax.set_yticklabels([wrap(US(r["row_label"])) for r in rows], linespacing=1.0)
    ax.set_xlim(0, 100); ax.set_xticks(range(0, 101, 20)); ax.set_ylim(-0.55, len(rows) - 0.45)
    ax.set_xlabel("Share of the property's claim records (%); segment labels are claim-record counts", labelpad=3)
    S.xgrid(ax)
    ax.xaxis.grid(False)
    handles = [S.patch(fc, LM[tok]["short_label"]) for k, tok, fc in ALIGN]
    ax.legend(handles=handles, loc="lower left", bbox_to_anchor=(-0.005, 1.005), ncol=4, fontsize=S.FS_LABEL,
              handlelength=1.6, columnspacing=1.6)
    record("FIG04", fig)
    save(fig, "FIG04_MEASUREMENT_VALIDITY")


# ============================================================================ FIGURE 5 (Panel B redrawn)
def fig05():
    rows = rd(FD + "FIG05_SHIFT_ROBUSTNESS_DATA.csv")
    by = {r["item_code"]: r for r in rows if r["panel"] == "B"}
    pa = [r for r in rows if r["panel"] == "A"]
    fig = plt.figure(figsize=(S.FIG_W, 3.62))
    axA = fig.add_axes([0.285, 0.545, 0.55, 0.395])
    axB = fig.add_axes([0.285, 0.115, 0.55, 0.200])
    # ---- Panel A (unchanged)
    ys = list(range(len(pa)))[::-1]
    for y, r in zip(ys, pa):
        fc = S.SHIFT_HI if r["item_code"] == "ANY_SHIFT_TESTED" else S.SHIFT_LO
        bar("FIG05", axA, "A|" + r["item_code"], y, int(r["n_studies"]), height=0.66, color=fc, lw=0)
        axA.text(int(r["n_studies"]) + 5, y, "%s (%s%%)" % (r["n_studies"], r["pct"]), va="center", fontsize=S.FS_VALUE, color=S.INK)
    axA.set_yticks(ys); axA.set_yticklabels([r["item_label"] for r in pa])
    axA.set_ylim(-0.6, len(pa) - 0.4)
    # ---- Panel B: two separate populations, each drawn as its own denominator bar with its numerator inside
    allr, shift, expl, f10 = by["ALL_STUDIES"], by["ANY_SHIFT_TESTED"], by["EXPLANATION_SYSTEM_OUTPUT"], by["F10_IN_CONSTRUCT_AMONG_EXPLANATION"]
    assert int(f10["denominator_studies"]) == int(expl["n_studies"]) and int(shift["denominator_studies"]) == int(allr["n_studies"])
    spec = [("Verdict tested under shift\n(all reviewed studies)", int(allr["n_studies"]), int(shift["n_studies"]),
             S.PANELB_VERDICT, "%s of %s studies (%s%%)" % (shift["n_studies"], allr["n_studies"], shift["pct"])),
            ("Explanation or evidence output\nevaluated under shift, in-construct\n(explanation-producing studies)",
             int(expl["n_studies"]), int(f10["n_studies"]), S.PANELB_HI,
             "%s of %s explanation-producing studies (%s%%)" % (f10["n_studies"], expl["n_studies"], f10["pct"]))]
    ysb = [1, 0]
    for y, (lab, den, num, fc, txt) in zip(ysb, spec):
        bar("FIG05", axB, "B|denominator|" + str(den), y, den, height=0.62, color=S.LIGHT, edgecolor=S.BASE_EDGE, linewidth=0.6)
        bar("FIG05", axB, "B|numerator|" + str(num), y, num, height=0.62, color=fc, lw=0)
        if num >= 0.6 * den:      # wide numerator: label inside it, ink chosen for contrast with the fill
            axB.text(6, y, txt, va="center", fontsize=S.FS_VALUE, color=S.LABEL_INK.get(fc, S.INK), zorder=6)
        else:                     # narrow numerator: label after the population bar
            axB.text(den + 5, y, txt, va="center", fontsize=S.FS_VALUE, color=S.INK, zorder=6)
    axB.set_yticks(ysb); axB.set_yticklabels([s[0] for s in spec], linespacing=1.0)
    axB.set_ylim(-0.55, 1.55)
    for a in (axA, axB):
        a.set_xlim(0, 322); a.set_xticks([0, 100, 200, 300]); a.set_xlabel("Studies", labelpad=2)
        S.xgrid(a)
    fig.text(0.012, 0.975, "A", fontsize=S.FS_TITLE + 1, weight="bold", va="top")
    fig.text(0.045, 0.975, "Verdict robustness: studies testing the verdict under each type of distribution shift (of 322)",
             fontsize=S.FS_TITLE, weight="bold", va="top")
    fig.text(0.012, 0.418, "B", fontsize=S.FS_TITLE + 1, weight="bold", va="top")
    fig.text(0.045, 0.418, "Verdict versus explanation robustness: different populations, each shown with its own denominator",
             fontsize=S.FS_TITLE, weight="bold", va="top")
    fig.text(0.045, 0.378, "Light bar = population; dark bar = studies meeting the criterion. "
             "All 20 explanation-robustness studies are also among the 272.",
             fontsize=S.FS_NOTE, color=S.INK2, va="top")
    record("FIG05", fig)
    LEDGER["FIG05"]["panelB_values"] = {"verdict": [int(shift["n_studies"]), int(allr["n_studies"])],
                                        "explanation": [int(f10["n_studies"]), int(expl["n_studies"])],
                                        "f10_among_shift_tested": int(by["F10_IN_CONSTRUCT_AMONG_SHIFT_TESTED"]["n_studies"])}
    save(fig, "FIG05_SHIFT_ROBUSTNESS")


def build(figure_data_dir, out_dir):
    """Draw all five figures from the CSV files in figure_data_dir; return the path of the plotted-value ledger."""
    global FD, OUT
    FD = os.path.join(figure_data_dir, "")
    OUT = os.path.join(out_dir, "")
    os.makedirs(OUT, exist_ok=True)
    LEDGER.clear()
    fig01(); fig02(); fig03(); fig04(); fig05()
    LEDGER["_meta"] = {"palette": "C_PLUS", "matplotlib": matplotlib.__version__, "python": sys.version.split()[0],
                       "source_data": "figure data recomputed from data/ by run_analysis.py"}
    p = OUT + "PLOTTED_VALUES.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(LEDGER, f, indent=1, ensure_ascii=False)
    return p


if __name__ == "__main__":
    print(build(sys.argv[1], sys.argv[2]) if len(sys.argv) == 3 else "usage: python build_figures.py FIGURE_DATA_DIR OUT_DIR")
