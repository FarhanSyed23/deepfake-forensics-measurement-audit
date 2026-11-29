"""Phase 4D-2B-R1: three restrained candidate colour systems, defined by SEMANTIC ROLE (not per figure).

No hatching anywhere. Separation is carried by hue + a deliberate luminance ladder
(direct darkest -> proxy -> warm accent -> grey lightest), by white segment gaps, by a thin border where a fill is
near-white, and by the direct numeric labels the figures already print.

Roles
  direct      Directly aligned evaluation (Fig 1, 4); "Claimed and evaluated in-construct" (Fig 2); Fig 3 inner bar
  proxy       Partial-proxy evaluation (Fig 1, 4); "Measured, not claimed" (Fig 2); Fig 3 middle bar (in-construct)
  warm        Construct-mismatched evaluation (Fig 1, 4); "Claimed, without in-construct evaluation" (Fig 2)
  none        No empirical evaluation (Fig 1, 4); "Mentioned only" (Fig 2)
  violet      "Implemented, not claimed" (Fig 2 only)
  base        Fig 3 outer bar: the claiming BASE POPULATION (light fill + thin border; never the warm accent)
  base_edge   border of that base bar and of its legend swatch
  light       absence / context (Fig 5B "All reviewed studies")
  band        low-n row tint (Fig 3); Fig 1 classification box
  shift_hi    Fig 5A "any of the six shift types" / Fig 5B "test verdicts under at least one shift"
  shift_lo    Fig 5A individual shift types
  panelB_verdict  Fig 5B "test verdicts under at least one shift" (a mid blue: the deep tone stays reserved
                  for the in-construct finding, so the two bars are not the same colour)
  panelB_mid  Fig 5B explanation-producing studies
  panelB_hi   Fig 5B in-construct Explanation and Evidence Robustness Under Shift evaluation
  ink/ink2/grid  text and chrome (shared)
"""

INK, INK2, WHITE = "#0b0b0b", "#52514e", "#ffffff"

CANDIDATES = {
    # ---------------------------------------------------------------- A: MUTED EDITORIAL
    # The softest and warmest of the three, and the lowest in contrast. Mid-tone slate blue rather than an inky navy,
    # a soft sea-green teal, a clay terracotta and warm paper greys. Reads like a printed journal page; nothing is dark
    # enough to feel heavy, and the accent is a clay tone rather than a signal colour.
    "A": {"name": "MUTED EDITORIAL",
          "direct": "#2c5d86", "proxy": "#479389", "warm": "#d9a184", "none": "#d2cfc7", "violet": "#7a6f9e",
          "base": "#efece6", "base_edge": "#8a857d", "light": "#e9e6df", "band": "#f5f3ef",
          "shift_hi": "#2c5d86", "shift_lo": "#a8bfd2", "panelB_verdict": "#7d9fc0", "panelB_mid": "#479389", "panelB_hi": "#2c5d86",
          "grid": "#e4e2db"},
    # ---------------------------------------------------------------- B: COOL TECHNICAL
    # Cool throughout and instrument-like: deep navy, a desaturated steel-teal that leans blue rather than green,
    # a single restrained copper accent and cool near-neutral greys. The most monochrome of the three: one warm note
    # in an otherwise cool system, which makes construct mismatch the only warm thing on the page.
    "B": {"name": "COOL TECHNICAL",
          "direct": "#123f6b", "proxy": "#2b6f80", "warm": "#b58248", "none": "#c4c7ca", "violet": "#5a5a93",
          "base": "#e9ebee", "base_edge": "#7c828a", "light": "#e4e6e8", "band": "#f2f3f5",
          "shift_hi": "#123f6b", "shift_lo": "#93b3d1", "panelB_verdict": "#5b87b3", "panelB_mid": "#2b6f80", "panelB_hi": "#123f6b",
          "grid": "#e1e3e6"},
    # ---------------------------------------------------------------- C: MODERN FORENSIC
    # The highest-contrast of the three: a near-ink navy, a green-leaning teal, a dusty coral and stone greys.
    # The wide value range (L* 20 -> 80) makes the tiers read as a strong ladder, including in grayscale.
    "C": {"name": "MODERN FORENSIC",
          "direct": "#16324f", "proxy": "#2f8070", "warm": "#d2907f", "none": "#c9c5bd", "violet": "#574c7d",
          "base": "#eae8e3", "base_edge": "#847f78", "light": "#e5e2dc", "band": "#f2f0ec",
          "shift_hi": "#16324f", "shift_lo": "#96b2c9", "panelB_verdict": "#5f88ac", "panelB_mid": "#2f8070", "panelB_hi": "#16324f",
          "grid": "#e2e0da"},
    # ------------------------------------------------- C_PLUS: MODERN FORENSIC with ONE refinement (Part K)
    # Identical to C except the construct-mismatched accent: dusty coral #d2907f -> clay coral #cf8e77.
    # The nudge moves the accent a step away from pink/red (less "alarm" reading) without changing its family,
    # its luminance ladder position or any gate: teal protan dE 10.2 (was 10.8), grey protan 15.6 (was 14.6),
    # grayscale dL vs grey 14.7 (was 13.7), black label contrast 7.3:1.
    "C_PLUS": {"name": "MODERN FORENSIC + clay accent",
          "direct": "#16324f", "proxy": "#2f8070", "warm": "#cf8e77", "none": "#c9c5bd", "violet": "#574c7d",
          "base": "#eae8e3", "base_edge": "#847f78", "light": "#e5e2dc", "band": "#f2f0ec",
          "shift_hi": "#16324f", "shift_lo": "#96b2c9", "panelB_verdict": "#5f88ac", "panelB_mid": "#2f8070", "panelB_hi": "#16324f",
          "grid": "#e2e0da"},
}

def _rl(h):
    """WCAG relative luminance (duplicated here so the palette module has no import side effects)."""
    def c(v):
        v = int(h[1 + 2 * v:3 + 2 * v], 16) / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c(0), c(1), c(2)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast(a, b):
    la, lb = _rl(a), _rl(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def label_ink(pal):
    """Label colour per fill: whichever of black / white has the higher contrast (verified >= 4.5:1 in Part B)."""
    fills = [pal[r] for r in ("direct", "proxy", "warm", "none", "violet", "base", "light", "band", "shift_hi",
                              "shift_lo", "panelB_verdict", "panelB_mid", "panelB_hi")] + [WHITE]
    return {f: (WHITE if _contrast(f, WHITE) >= _contrast(f, INK) else INK) for f in fills}


# pairs that TOUCH in a figure, or whose identity must be read from the legend (drives the accessibility gates)
def pairs(pal):
    return {
        "Fig 1 / Fig 4 — measurement-validity categories (stack order)": [
            (pal["direct"], pal["proxy"]), (pal["proxy"], pal["warm"]), (pal["warm"], pal["none"]),
            (pal["direct"], pal["warm"]), (pal["proxy"], pal["none"]), (pal["direct"], pal["none"])],
        "Fig 2 — property states (stack order MO-INC-CNE-MNC-EV)": [
            (pal["none"], pal["violet"]), (pal["violet"], pal["warm"]), (pal["warm"], pal["proxy"]),
            (pal["proxy"], pal["direct"]), (pal["none"], pal["warm"]), (pal["violet"], pal["direct"]),
            (pal["none"], pal["proxy"])],
        "Fig 3 — nested bars (base population -> subsets)": [
            (pal["base"], pal["proxy"]), (pal["proxy"], pal["direct"]), (pal["base"], pal["direct"])],
        "Fig 5 — panel bars (not stacked; every bar is axis-labelled)": [
            (pal["shift_hi"], pal["shift_lo"]), (pal["light"], pal["shift_hi"]), (pal["panelB_mid"], pal["panelB_hi"]),
            (pal["light"], pal["panelB_mid"]), (pal["panelB_verdict"], pal["panelB_mid"]),
            (pal["panelB_verdict"], pal["panelB_hi"]), (pal["light"], pal["panelB_verdict"])],
    }


def border_pairs(pal):
    """The Fig 3 base bar is near-white, so its identity rests on a border, not on fill contrast.
    Gate: the border must reach 3:1 against both the low-n row tint and its own fill."""
    return [("base_edge vs low-n band tint", pal["base_edge"], pal["band"]),
            ("base_edge vs base fill", pal["base_edge"], pal["base"]),
            ("base_edge vs page white", pal["base_edge"], WHITE)]
