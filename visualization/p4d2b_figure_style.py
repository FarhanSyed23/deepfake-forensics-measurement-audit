"""Phase 4D-2B master figure style: the ONE style system used by Figures 1-5.

Palette = RECOVERED_ORIGINAL_PALETTE (PALETTE_A): the Phase 3C figure palette
(searches/phase3/phase3c_quantitative_synthesis/scripts/p3c_figures.py), which Phase 4B replaced with a single blue
ordinal ramp (Phase 4B design decision D8, recorded as reversible). Its hues are the dataviz reference categorical
palette (slots 1-4 and 7) plus that palette's blue sequential ramp and ink tokens; the two warm neutrals (#a8a6a0,
#e4e2dc) are Phase 3C's own. Accessibility changes (palette/PHASE4D2B_ACCESSIBILITY_CHECK.md): redundant hatching on the
orange tier, and the warm grey lightened one step (#a8a6a0 -> #bdbbb4) so that it separates from aqua for protan/deutan
readers and in grayscale. No other hex value was changed.

Semantic mapping (identical wherever the concept recurs; see palette/PHASE4D2B_PUBLICATION_VISUAL_STYLE_GUIDE.md):
  tier 1  BLUE    Directly aligned evaluation (Fig 1, 3, 4) | state "Claimed and evaluated in-construct" (Fig 2)
  tier 2  AQUA    Partial-proxy evaluation (Fig 1, 4) | in-construct evaluation, studies (Fig 3, 5) | "Measured, not claimed" (Fig 2)
  tier 3  ORANGE  Construct-mismatched evaluation (Fig 1, 4) | "Claimed, without in-construct evaluation" (Fig 2) |
                  studies claiming the property (Fig 3 outer bar, whose exposed part = claims without in-construct evaluation)
  tier 4  GREY    No empirical evaluation (Fig 1, 4) | "Mentioned only" (Fig 2)
  other   VIOLET  "Implemented, not claimed" (Fig 2 only)
          LIGHT   absence / context: "Not present" (Fig 2), all reviewed studies (Fig 5B)
          NAVY    verdict-level shift testing, aggregate (Fig 5A "any", Fig 5B 272); BLUE_LT individual shift types (Fig 5A)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# ------------------------------------------------------------------ palette (hex, provenance in PHASE4D2B_PALETTE_AUDIT.md)
BLUE = "#2a78d6"      # p3c ALIGNED / EVALUATED
AQUA = "#1baf7a"      # p3c PARTIAL_PROXY / MEASURED_NOT_CLAIMED
ORANGE = "#eb6834"    # p3c MISMATCHED / CLAIMED_NOT_EVALUATED
GREY_P3C = "#a8a6a0"  # p3c NOT_EVALUATED / MENTIONED_ONLY (original step)
GREY = "#bdbbb4"      # same warm grey, one lightness step lighter: the ONLY accessibility change (aqua/grey CVD dE 5.3 -> 9.6)
LIGHT = "#e4e2dc"     # p3c NOT_PRESENT (also p3c grid)
VIOLET = "#4a3aa7"    # p3c IMPLEMENTED_NOT_CLAIMED
AMBER = "#eda100"     # p3c N/A (reserved: not-applicable records are excluded from every main figure)
NAVY = "#0d366b"      # p3c FIG07 "ANY shift" / heatmap ramp end
BLUE_LT = "#86b6ef"   # p3c heatmap ramp step
INK = "#0b0b0b"       # p3c primary ink
INK2 = "#52514e"      # p3c secondary ink
GRID = "#e4e2dc"      # p3c grid
BAND = "#f0efec"      # dataviz reference neutral (diverging midpoint): low-n row shading, classification box fill
WHITE = "#ffffff"

HATCH = "////"        # redundant encoding on the ORANGE tier only (grayscale / print)

# fill -> (label ink, needs solid backing because the fill is hatched)
LABEL_INK = {BLUE: WHITE, AQUA: INK, ORANGE: INK, GREY: INK, LIGHT: INK, VIOLET: WHITE, NAVY: WHITE, BLUE_LT: INK, AMBER: INK}

# ------------------------------------------------------------------ typography (pt, at 100 % print size)
FONT = ["Arial", "Liberation Sans", "Helvetica", "DejaVu Sans"]  # metric-compatible chain; text is embedded (Type 42)
FS_TITLE = 8.5        # panel titles
FS_TITLE_F1 = 8.0     # Figure 1 box titles (five boxes per 7.1-in row)
FS_LABEL = 8.0        # category (y) labels, axis labels, legend
FS_TICK = 7.5         # tick labels
FS_VALUE = 7.5        # segment / value labels
FS_NOTE = 7.5         # secondary annotations (minimum intentional size)
FS_BODY = 7.5         # Fig 1 box bodies

# ------------------------------------------------------------------ geometry
FIG_W = 7.1           # in; IEEEtran journal \textwidth = 516 pt = 7.14 in -> printed at ~100.6 %
BAR_H = 0.70          # stacked-bar thickness (data units per row)
GAP_LW = 0.9          # white separator between stacked segments (pt)
AX_LW = 0.6
GRID_LW = 0.5
LINE_LW = 0.8         # Fig 1 box / arrow lines
WRAP = 30             # characters per line for long property names (every name fits in <= 2 lines)

EXPORT_DPI = 300


def apply():
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": FONT, "font.size": FS_LABEL,
        "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
        "axes.linewidth": AX_LW, "axes.edgecolor": INK2, "axes.labelcolor": INK, "axes.labelsize": FS_LABEL,
        "xtick.color": INK2, "ytick.color": INK, "xtick.labelsize": FS_TICK, "ytick.labelsize": FS_LABEL,
        "xtick.major.width": AX_LW, "xtick.major.size": 2.5, "ytick.major.size": 0,
        "axes.spines.top": False, "axes.spines.right": False,
        "legend.frameon": False, "legend.fontsize": FS_LABEL, "legend.handlelength": 1.4, "legend.handleheight": 0.9,
        "legend.borderaxespad": 0.2, "legend.columnspacing": 1.3, "legend.handletextpad": 0.5,
        "hatch.linewidth": 0.7, "figure.dpi": 100, "savefig.dpi": EXPORT_DPI, "svg.hashsalt": "p4d2b",
        "pdf.compression": 6,
    })


def xgrid(ax):
    ax.xaxis.grid(True, color=GRID, lw=GRID_LW)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, pad=4)
    ax.spines["left"].set_visible(False)


def patch(fc, label, hatch=None, ec=WHITE, lw=0.0):
    return Patch(fc=fc, ec=ec, hatch=hatch, lw=lw, label=label)


def seg_label(ax, x, y, text, fc, hatched=False, size=FS_VALUE):
    """Value label centred on a filled segment; hatched fills get a solid backing in their own colour."""
    ax.text(x, y, text, ha="center", va="center", fontsize=size, color=LABEL_INK[fc],
            bbox=dict(fc=fc, ec="none", pad=0.6) if hatched else None, zorder=6)


def save(fig, out_vector_stem, out_png_stem):
    """PDF (vector, embedded TrueType) + SVG (text kept as text) + 300 dpi PNG preview. Fixed metadata for reproducibility."""
    meta = {"Creator": "p4d2b_build_figures.py (matplotlib)", "Producer": None, "CreationDate": None}
    fig.savefig(out_vector_stem + ".pdf", metadata=meta)
    fig.savefig(out_vector_stem + ".svg", metadata={"Date": None})
    fig.savefig(out_png_stem + ".png", dpi=EXPORT_DPI, facecolor=WHITE)
    plt.close(fig)
