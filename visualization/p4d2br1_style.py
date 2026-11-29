"""Phase 4D-2B-R1 style: the frozen Phase 4D-2B style system with the palette swapped for a candidate colour system.

Typography, geometry, spacing and export settings are imported unchanged from the frozen module
(../../scripts/p4d2b_figure_style.py). Only the colours change, and HATCH is None everywhere: no figure carries a pattern.
`make("A"|"B"|"C")` returns a style object that the generated builder uses exactly as it used the frozen one.
"""
import importlib.util, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import p4d2br1_palettes as P

# Public release V1: the frozen style module is shipped next to this file (path changed; nothing else).
FROZEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p4d2b_figure_style.py")
_spec = importlib.util.spec_from_file_location("p4d2b_figure_style", FROZEN)
F = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(F)


class Style(object):
    """Same API surface as the frozen style module (attribute access + apply/xgrid/patch/seg_label/save)."""

    def __init__(self, cand):
        pal = P.CANDIDATES[cand]
        self.CANDIDATE, self.PALETTE = cand, dict(pal)
        # ---- semantic roles (the builder refers only to these names)
        self.DIRECT, self.PROXY, self.WARM, self.NONE = pal["direct"], pal["proxy"], pal["warm"], pal["none"]
        self.VIOLET, self.LIGHT, self.BAND = pal["violet"], pal["light"], pal["band"]
        self.BASE, self.BASE_EDGE = pal["base"], pal["base_edge"]
        self.SHIFT_HI, self.SHIFT_LO = pal["shift_hi"], pal["shift_lo"]
        self.PANELB_VERDICT = pal["panelB_verdict"]
        self.PANELB_MID, self.PANELB_HI = pal["panelB_mid"], pal["panelB_hi"]
        self.INK, self.INK2, self.WHITE, self.GRID = P.INK, P.INK2, P.WHITE, pal["grid"]
        self.HATCH = None                      # no patterns in any main figure
        self.LABEL_INK = P.label_ink(pal)
        # ---- everything non-colour is inherited verbatim from the frozen style
        for k in ("FONT", "FS_TITLE", "FS_TITLE_F1", "FS_LABEL", "FS_TICK", "FS_VALUE", "FS_NOTE", "FS_BODY",
                  "FIG_W", "BAR_H", "GAP_LW", "AX_LW", "GRID_LW", "LINE_LW", "WRAP", "EXPORT_DPI"):
            setattr(self, k, getattr(F, k))

    def apply(self):
        F.apply()
        plt.rcParams.update({"axes.edgecolor": self.INK2, "xtick.color": self.INK2, "ytick.color": self.INK,
                             "axes.labelcolor": self.INK})

    def xgrid(self, ax):
        ax.xaxis.grid(True, color=self.GRID, lw=self.GRID_LW)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0, pad=4)
        ax.spines["left"].set_visible(False)

    def patch(self, fc, label, hatch=None, ec=None, lw=0.0):
        return Patch(fc=fc, ec=self.WHITE if ec is None else ec, hatch=None, lw=lw, label=label)

    def seg_label(self, ax, x, y, text, fc, hatched=False, size=None):
        ax.text(x, y, text, ha="center", va="center", fontsize=size or self.FS_VALUE,
                color=self.LABEL_INK.get(fc, self.INK), zorder=6)      # no hatch backing: every fill is solid

    def save(self, fig, out_vector_stem, out_png_stem):
        meta = {"Creator": "p4d2br1_build_figures.py (matplotlib)", "Producer": None, "CreationDate": None}
        fig.savefig(out_vector_stem + ".pdf", metadata=meta)
        fig.savefig(out_png_stem + ".png", dpi=self.EXPORT_DPI, facecolor=self.WHITE)
        plt.close(fig)


def make(cand):
    return Style(cand)
