"""
Long-run T1D mortality trajectory plots (1950 -> 2026).

Visualizes Section 4.4 of evidence_brief_mortality.md as three publication
figures:

  Figure 1: Mortality multipliers (SMR / MRR / HR / aHR) on log-y, all eras
  Figure 2: Life expectancy and LE-loss vs general population
  Figure 3: Absolute mortality rates per 1,000 PY (T1D vs control), with
            2026 extrapolation cone

House style: 300 DPI, 8x6 in, gradient palette #4472C4 (blue) -> #70DD22 (lime).
Time-series adaptations: era shading, log-y for ratios, distinct markers per
metric; the gradient encodes ERA (oldest = blue, newest/AID = lime green).

Run from the repository root (requires matplotlib, numpy):
    python plots/mortality_trajectory_plots.py
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np


# =============================================================================
# CONFIG (house style: 300 DPI, 8x6 in, #4472C4 -> #70DD22)
# =============================================================================

PUBLICATION_STYLE = {
    "figure_dpi": 300,
    "font_size": 11,
    "title_size": 13,
    "label_size": 11,
    "tick_size": 10,
    "legend_size": 9,
    "figure_width": 8.0,
    "figure_height": 6.0,
    "line_width": 1.5,
}

COLOR_START = "#4472C4"   # blue   - oldest era
COLOR_END = "#70DD22"     # lime   - AID era
COLOR_ACCENT = "#C44472"  # accent for extrapolation / control series


def generate_color_palette(hex_start: str, hex_end: str, n_colors: int) -> list[str]:
    def h2r(h: str) -> tuple[float, float, float]:
        h = h.lstrip("#")
        return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore

    def r2h(rgb: Iterable[float]) -> str:
        r, g, b = list(rgb)
        return f"#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"

    a, b = h2r(hex_start), h2r(hex_end)
    if n_colors <= 1:
        return [hex_start]
    return [
        r2h(a[j] + (i / (n_colors - 1)) * (b[j] - a[j]) for j in range(3))
        for i in range(n_colors)
    ]


def apply_publication_style(ax, *, grid: bool = True) -> None:
    ax.tick_params(axis="both", which="major", labelsize=PUBLICATION_STYLE["tick_size"])
    ax.xaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    ax.yaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    if grid:
        ax.grid(True, axis="y", linestyle="--", alpha=0.25, linewidth=0.6)
        ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)


def add_source_footer(fig, text: str) -> None:
    """Small source line under the figure."""
    fig.text(0.01, -0.02, text, fontsize=6.5, color="#555", ha="left", va="top",
             linespacing=1.3, wrap=True)


def add_era_bands(ax) -> None:
    """Shade three regulatory/technology eras."""
    # pre-CGM (... -> 2016 G-BA Beschluss 2623)
    ax.axvspan(1948, 2016, color="#E8E8EE", alpha=0.35, zorder=0)
    # CGM era (2016 -> 2023 HMV PG 30 restructuring)
    ax.axvspan(2016, 2023, color="#D6E8F2", alpha=0.45, zorder=0)
    # AID era
    ax.axvspan(2023, 2030, color="#DEF2DC", alpha=0.55, zorder=0)
    # vertical guides
    for x, lbl in [(2016, "G-BA 2623"), (2023, "HMV PG 30")]:
        ax.axvline(x, color="#888", linestyle=":", linewidth=0.8, zorder=1)


# =============================================================================
# DATA (Section 4.4 of evidence_brief_mortality.md)
# =============================================================================

@dataclass
class Point:
    year: float          # midpoint of FU / dx era
    value: float
    metric: str          # SMR | MRR | HR | aHR | LE_birth | LE_loss20 | LE_loss25 | LE_at50 | rate_T1D | rate_ctrl
    cohort: str
    ci_lo: float | None = None
    ci_hi: float | None = None
    note: str = ""


# Mortality multipliers ratio table (panel 1), sorted by year.
RATIOS: list[Point] = [
    Point(1967, 9.3, "SMR", "Allegheny dx 1965-69 (Secrest 2010)"),
    Point(1972, 12.9, "SMR", "Japan dx 1965-79 (Asao 2003)"),
    Point(1972, 3.7, "SMR", "Finland dx 1965-79 (Asao 2003)"),
    Point(1972, 3.5, "SMR", "Finland 0-14y dx 1970-74 @20y (Harjutsalo 2011)"),
    Point(1977, 5.6, "SMR", "Allegheny dx 1975-79 (Secrest 2010)"),
    Point(1987, 4.0, "SMR", "Norway dx 1973-82, FU 2002 (Skrivarhaug 2006)"),
    Point(1987, 1.9, "SMR", "Finland 0-14y dx 1985-89 @20y (Harjutsalo 2011)"),
    Point(1995, 2.04, "SMR", "EURODIAB dx >=1989 (Patterson 2007)"),
    Point(1995, 3.7, "HR", "UK GPRD 1992-99 (Soedamah-Muthu 2006)"),
    Point(1996, 6.41, "SMR", "South Tees women 1994-99 (Roper 2001)"),
    Point(1996, 2.94, "SMR", "South Tees men 1994-99 (Roper 2001)"),
    Point(2003, 9.59 / 4.11, "MRR", "Sweden NDR 2002-04 (Hallstrom 2022)"),
    # DCCT/EDIC intensive vs conventional, 27y FU (2016); FU midpoint ~2003.
    Point(2003, 0.88, "SMR", "DCCT/EDIC intensive 27y (2016)", ci_lo=0.67, ci_hi=1.16),
    Point(2003, 1.31, "SMR", "DCCT/EDIC conventional 27y (2016)", ci_lo=1.05, ci_hi=1.65),
    Point(2010, 3.42, "SMR", "Scotland T1D <50y (O'Reilly 2020)", ci_lo=3.16, ci_hi=3.69),
    Point(2011, 1.71, "HR", "Sweden adult-onset 2001-22 (Wei 2025 EHJ)", ci_lo=1.60, ci_hi=1.84),
    Point(2018, 7.62 / 2.23, "MRR", "Sweden NDR 2017-19 (Hallstrom 2022)"),
    # Dropped: the "2011" MRR 3.4 point was the 2002-19 PERIOD AVERAGE plotted as
    # if it were a 2011 time-slice -- it created a false "flat 2011->2019" read.
    # The two genuine Swedish MRR windows remain: 2.33 (2002-04) and 3.42 (2017-19),
    # i.e. the ratio ROSE (controls improved faster than T1D). See §4 caveat note.
    # Kim 2026 aHR 0.38 / 0.44 are DELIBERATELY NOT plotted on this axis, and neither is any
    # chained "CGM subgroup" value (trend MRR x Kim aHR). Per ratio_reference.md the aHRs are
    # Family B (denominator = T1D CGM non-users), a different reference frame from every point
    # here (Family A, denominator = general population / matched controls); multiplying them
    # is an illustration (see evidence_brief_mortality.md 4.1c), not an observation, and a
    # figure is read without its caveats. The raw aHRs live in fig13 (kim_two_step).
    # 2026: no midpoint is plotted. The range 2.32-3.95 spans two assumptions about the
    # general-population rate (-1 %/yr and -4 %/yr; brief 4.5), drawn below as a cone.
]
# Life expectancy (panel 2) - heterogeneous reference points, plot with annotation.
# Sorted by year (LE_birth pair kept 1957->1972 for the ax1 line plot).
LE: list[Point] = [
    Point(1957, 53.4, "LE_birth", "Pittsburgh EDC dx 1950-64 (Miller 2012)"),
    Point(1972, 68.8, "LE_birth", "Pittsburgh EDC dx 1965-80 (Miller 2012)"),
    # Modern LE-loss at age 20 (years lost vs general pop)
    Point(2009, 11.1, "LE_loss20_men", "Scotland 2008-10 men (Livingstone 2015)",
          ci_lo=10.1, ci_hi=12.1),
    Point(2009, 12.9, "LE_loss20_women", "Scotland 2008-10 women (Livingstone 2015)",
          ci_lo=11.7, ci_hi=14.1),
    # LE at age 50 (Hoehn 2022)
    Point(2015, 22.2, "LE_at50_men", "Scotland T1D >=50y 2013-18 men (Hoehn 2022)"),
    Point(2015, 25.1, "LE_at50_women", "Scotland T1D >=50y 2013-18 women (Hoehn 2022)"),
    # Danish T1D LE-loss at age 25 (Carstensen 2021, Jan-2017 cells; printed in DDG 2025 ref [28])
    Point(2017, 8.1, "LE_loss25_men", "Denmark 2017 men (Carstensen 2021)"),
    Point(2017, 8.2, "LE_loss25_women", "Denmark 2017 women (Carstensen 2021)"),
]

# Absolute mortality rates per 1,000 PY (panel 3), sorted by year.
RATES: list[Point] = [
    Point(1987, 2.2, "rate_T1D", "Norway 1973-82 dx, FU 2002 (Skrivarhaug 2006)"),
    Point(1995, 8.0, "rate_T1D", "UK GPRD 1992-99 (Soedamah-Muthu 2006)"),
    Point(1995, 2.4, "rate_ctrl", "UK GPRD 1992-99 controls (Soedamah-Muthu 2006)"),
    Point(2003, 9.59, "rate_T1D", "Sweden NDR 2002-04 (Hallstrom 2022)"),
    Point(2003, 4.11, "rate_ctrl", "Sweden NDR 2002-04 controls (Hallstrom 2022)"),
    Point(2018, 7.62, "rate_T1D", "Sweden NDR 2017-19 (Hallstrom 2022)"),
    Point(2018, 2.23, "rate_ctrl", "Sweden NDR 2017-19 controls (Hallstrom 2022)"),
]
# 2026 extrapolation values
RATE_EXTRAP_2026 = {
    "lower": 6.49,
    "mid": 5.59,
    "upper": 4.81,
    "ctrl": 2.07,       # scenario A: controls -1 %/yr (assumption)
    "ctrl_B": 1.64,     # scenario B: controls -4 %/yr (Swedish controls 2002-19: 4.11 -> 2.23)
}


# Source footers (sources as named in the data tables above; details in
# evidence_brief_mortality.md and evidence/mortality_literature.md)
FOOTER_FIG1 = (
    "Sources: Secrest 2010; Asao 2003; Harjutsalo 2011; Skrivarhaug 2006; Patterson 2007 (EURODIAB); "
    "Soedamah-Muthu 2006; Roper 2001;\n"
    "Hallstrom 2022 (Sweden NDR); DCCT/EDIC 2016; O'Reilly 2020; Wei 2025 (EHJ). "
    "Reference populations differ between points (SMR vs matched controls).\n"
    "The 2026 range is a trend extrapolation under two assumptions for the control rate (modelled, not observed)."
)
FOOTER_FIG2 = (
    "Sources: Miller 2012 (Pittsburgh EDC, childhood-onset T1D); Livingstone 2015 (Scotland); "
    "Carstensen 2021 (Denmark, January-2017 cells; printed in DDG 2025).\n"
    "The 8.1 / 8.2 y gap is Danish data plotted at 2017; it is not a German estimate. "
    "Countries, ages and reference populations differ; dotted lines do not imply a time series."
)
FOOTER_FIG3 = (
    "Sources: Hallstrom 2022 (Sweden NDR); Soedamah-Muthu 2006 (UK GPRD); Skrivarhaug 2006 (Norway). "
    "2026 values: extrapolation of the Swedish trend, two control assumptions.\n"
    "Controls are study age/sex-matched comparison groups; rates are not comparable across cohorts or eras."
)


# =============================================================================
# FIGURE 1: Mortality multipliers (log-y)
# =============================================================================

MARKER_BY_METRIC = {
    "SMR": "o",
    "MRR": "s",
    "HR": "^",
}
LABEL_BY_METRIC = {
    "SMR": "SMR (T1D vs reference pop)",
    "MRR": "MRR (T1D vs matched controls)",
    "HR": "Hazard Ratio",
}


def fig_mortality_ratios(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )
    add_era_bands(ax)

    # Color encodes era: oldest -> blue, newest -> lime
    yrs = sorted({p.year for p in RATIOS})
    palette = generate_color_palette(COLOR_START, COLOR_END, len(yrs))
    color_for_year = dict(zip(yrs, palette))

    by_metric: dict[str, list[Point]] = {}
    for p in RATIOS:
        by_metric.setdefault(p.metric, []).append(p)

    # Plot each metric class
    for metric, pts in by_metric.items():
        marker = MARKER_BY_METRIC.get(metric, "o")
        for p in pts:
            color = color_for_year[p.year]
            yerr = None
            if p.ci_lo is not None and p.ci_hi is not None:
                yerr = [[p.value - p.ci_lo], [p.ci_hi - p.value]]
            ax.errorbar(
                p.year, p.value,
                yerr=yerr,
                marker=marker, markersize=8,
                color=color, ecolor=color, elinewidth=1.0, capsize=3,
                linestyle="None", alpha=0.9,
                markeredgecolor="black", markeredgewidth=0.4,
                zorder=3,
            )

    # 2026 extrapolation cone (range 2.32-3.95: T1D decline -2.1..-5.8 %/yr x control decline -1 / -4 %/yr)
    ax.fill_between([2024, 2028], [2.32, 2.32], [3.95, 3.95],
                    color=COLOR_ACCENT, alpha=0.18, zorder=2)
    ax.text(2026, 2.1, "2026\n2.3-4.0", fontsize=7.5, ha="center", va="top", color="#7a2a4a")
    # Reference line at 1.0 (= general population)
    ax.axhline(1.0, color="#666", linestyle="--", linewidth=0.8, zorder=1)
    ax.text(1961, 1.05, "general population (ratio = 1.0)",
            fontsize=8, color="#666", style="italic")

    # Trend annotation. Text sits in the empty upper-left corner of the
    # plot (x < first data point, y < the 1965-69 SMR cluster); arrow
    # points up-right to the 1972 Allegheny SMR 9.3 anchor.
    ax.annotate("~70% decline 1965-69 dx -> 2017-19 FU",
                xy=(1972, 9.3), xytext=(1961, 7),
                fontsize=9, color="#333",
                arrowprops=dict(arrowstyle="->", color="#888", lw=0.7))
    # Registry-reality caveat: rising CGM uptake does NOT show as a falling MRR
    # because (a) the MRR is a ratio and the general-population denominator
    # improved faster than T1D, (b) mortality lags CGM adoption by decades, and
    # (c) the CGM-subgroup projection is modelled, not an observed registry trend.
    ax.text(1963, 0.55,
            "2002\u201319: MRR rose 2.33\u21923.42 (controls 4.11\u21922.23 vs T1D 9.59\u21927.62 per 1,000 PY).\n"
            "2026 box: extrapolation under two control-rate assumptions (\u22121 / \u22124 %/yr), not observed; see brief \u00a74.5.",
            fontsize=7.0, color="#555", style="italic", ha="left", va="center", linespacing=1.25,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#bbb", alpha=0.85))

    ax.set_yscale("log")
    ax.set_xlim(1960, 2030)  # no data before 1960 (earliest point: Allegheny dx 1965-69 at x=1967)
    ax.set_ylim(0.3, 20)
    ax.set_xlabel("Year (FU midpoint or dx era)")
    ax.set_ylabel("Mortality multiplier vs reference / control (log scale)")
    ax.set_title("T1D mortality multiplier: 1960 -> 2026 trajectory",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=20)

    # Legend by metric type (one entry each)
    legend_handles = []
    from matplotlib.lines import Line2D
    for metric, label in LABEL_BY_METRIC.items():
        legend_handles.append(
            Line2D([0], [0], marker=MARKER_BY_METRIC[metric], color="#555",
                   linestyle="None", markersize=7,
                   markeredgecolor="black", markeredgewidth=0.4, label=label)
        )
    legend_handles.append(
        Line2D([0], [0], marker="s", color=COLOR_ACCENT, alpha=0.4,
               linestyle="None", markersize=10, label="2026 extrapolation range (two assumptions)")
    )
    ax.legend(handles=legend_handles, loc="upper right",
              fontsize=PUBLICATION_STYLE["legend_size"], framealpha=0.9)

    apply_publication_style(ax)
    plt.tight_layout()
    add_source_footer(fig, FOOTER_FIG1)

    out = os.path.join(output_dir, "fig1_mortality_ratios.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 2: Life expectancy
# =============================================================================

def fig_life_expectancy(output_dir: str, *, show: bool = False) -> None:
    fig, (ax1, ax2) = plt.subplots(
        1, 2,
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.4,
                 PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    # ---- Left: LE at birth (Pittsburgh EDC) ----
    add_era_bands(ax1)
    le_birth = [p for p in LE if p.metric == "LE_birth"]
    yrs = [p.year for p in le_birth]
    vals = [p.value for p in le_birth]
    ax1.plot(yrs, vals, marker="o", markersize=10,
             color=COLOR_START, linewidth=2.0,
             markeredgecolor="black", markeredgewidth=0.4)
    for p in le_birth:
        ax1.annotate(f"{p.value:.1f} y",
                     xy=(p.year, p.value), xytext=(8, 6),
                     textcoords="offset points", fontsize=9)
    # +15y improvement annotation
    ax1.annotate("", xy=(1972, 68.8), xytext=(1972, 53.4),
                 arrowprops=dict(arrowstyle="<->", color=COLOR_END, lw=1.5))
    ax1.text(1973, 60.5, "+15.4 y", fontsize=11, color=COLOR_END, weight="bold")

    ax1.set_xlim(1950, 2030)
    ax1.set_ylim(45, 80)
    ax1.set_xlabel("Diagnosis era (midpoint year)")
    ax1.set_ylabel("Life expectancy at birth (years)")
    ax1.set_title("LE at birth, Pittsburgh EDC childhood-onset T1D",
                  fontsize=PUBLICATION_STYLE["title_size"] - 1, weight="bold", pad=12)
    apply_publication_style(ax1)

    # ---- Right: LE-loss at fixed adult age (Scotland 20y, Denmark 25y) ----
    add_era_bands(ax2)
    palette = generate_color_palette(COLOR_START, COLOR_END, 4)

    sets = [
        ("LE_loss20_men", "Scotland age 20, men (Livingstone 2015)", palette[0]),
        ("LE_loss20_women", "Scotland age 20, women (Livingstone 2015)", palette[1]),
        ("LE_loss25_men", "Denmark age 25, men (Carstensen 2021)", palette[2]),
        ("LE_loss25_women", "Denmark age 25, women (Carstensen 2021)", palette[3]),
    ]
    for metric, label, color in sets:
        pts = [p for p in LE if p.metric == metric]
        for p in pts:
            yerr = None
            if p.ci_lo is not None and p.ci_hi is not None:
                yerr = [[p.value - p.ci_lo], [p.ci_hi - p.value]]
            ax2.errorbar(p.year, p.value, yerr=yerr,
                         marker="o", markersize=10,
                         color=color, ecolor=color, capsize=3,
                         linestyle="None",
                         markeredgecolor="black", markeredgewidth=0.4,
                         label=label)

    # connect Scotland(2009) -> Denmark(2017) for visual contrast (different countries,
    # so dashed/translucent to avoid implying time-series continuity)
    ax2.plot([2009, 2017], [11.1, 8.1], color=palette[0], linestyle=":",
             alpha=0.5, linewidth=1.0)
    ax2.plot([2009, 2017], [12.9, 8.2], color=palette[1], linestyle=":",
             alpha=0.5, linewidth=1.0)

    ax2.set_xlim(2005, 2030)
    ax2.set_ylim(0, 16)
    ax2.invert_yaxis()
    ax2.set_xlabel("Follow-up midpoint year")
    ax2.set_ylabel("Years of life lost vs general population")
    ax2.set_title("LE-loss at fixed adult age (lower = closer to gen. pop.)",
                  fontsize=PUBLICATION_STYLE["title_size"] - 1, weight="bold", pad=12)
    ax2.legend(loc="lower left", fontsize=PUBLICATION_STYLE["legend_size"] - 1,
               framealpha=0.9)
    apply_publication_style(ax2)

    fig.suptitle("Life expectancy in T1D: long-run trajectory and modern gap",
                 fontsize=PUBLICATION_STYLE["title_size"] + 1, weight="bold", y=1.02)

    plt.tight_layout()
    add_source_footer(fig, FOOTER_FIG2)

    out = os.path.join(output_dir, "fig2_life_expectancy.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 3: Absolute mortality rates per 1,000 PY
# =============================================================================

def fig_mortality_rates(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )
    add_era_bands(ax)

    # Sweden NDR T1D series (Hallstrom)
    sweden_t1d = [(p.year, p.value) for p in RATES
                  if p.metric == "rate_T1D" and "Sweden" in p.cohort]
    sweden_ctrl = [(p.year, p.value) for p in RATES
                   if p.metric == "rate_ctrl" and "Sweden" in p.cohort]
    sweden_t1d.sort()
    sweden_ctrl.sort()

    if sweden_t1d:
        xs, ys = zip(*sweden_t1d)
        ax.plot(xs, ys, marker="o", markersize=10, color=COLOR_START,
                linewidth=2.0, label="Sweden NDR T1D (Hallstrom 2022)",
                markeredgecolor="black", markeredgewidth=0.4)
    if sweden_ctrl:
        xs, ys = zip(*sweden_ctrl)
        ax.plot(xs, ys, marker="s", markersize=10, color=COLOR_END,
                linewidth=2.0, label="Sweden NDR matched controls",
                markeredgecolor="black", markeredgewidth=0.4)

    # UK GPRD point pair (single FU window 1992-99)
    uk_t1d = next(p for p in RATES if "UK GPRD" in p.cohort and p.metric == "rate_T1D")
    uk_ctrl = next(p for p in RATES if "UK GPRD" in p.cohort and p.metric == "rate_ctrl")
    ax.scatter([uk_t1d.year], [uk_t1d.value], marker="^", s=80, color=COLOR_START,
               edgecolor="black", linewidth=0.4, label="UK GPRD T1D 1992-99",
               zorder=4)
    ax.scatter([uk_ctrl.year], [uk_ctrl.value], marker="v", s=80, color=COLOR_END,
               edgecolor="black", linewidth=0.4, label="UK GPRD controls 1992-99",
               zorder=4)

    # Norway 1973-82 dx FU 2002 (T1D only)
    nor = next(p for p in RATES if "Norway" in p.cohort)
    ax.scatter([nor.year], [nor.value], marker="X", s=70, color="#777",
               edgecolor="black", linewidth=0.4,
               label="Norway 1973-82 dx, FU 2002 (Skrivarhaug)",
               zorder=4)

    # 2026 extrapolation cone
    e = RATE_EXTRAP_2026
    ax.fill_between([2024, 2028], [e["lower"], e["lower"]], [e["upper"], e["upper"]],
                    color=COLOR_ACCENT, alpha=0.20,
                    label="2026 T1D extrapolation (-2.1% to -5.8%/yr)")
    ax.scatter([2026], [e["mid"]], marker="P", s=120, color=COLOR_ACCENT,
               edgecolor="black", linewidth=0.5,
               label=f"2026 T1D midpoint = {e['mid']} per 1,000 PY", zorder=5)
    ax.scatter([2026], [e["ctrl"]], marker="P", s=100, color="#888",
               edgecolor="black", linewidth=0.4,
               label=f"2026 controls, A: -1 %/yr = {e['ctrl']} per 1,000 PY",
               zorder=5)
    ax.scatter([2026], [e["ctrl_B"]], marker="P", s=100, color="#bbb",
               edgecolor="black", linewidth=0.4,
               label=f"2026 controls, B: -4 %/yr = {e['ctrl_B']} per 1,000 PY",
               zorder=5)

    # Connect Sweden T1D 2018 -> 2026 extrapolation (dashed)
    ax.plot([2018, 2026], [7.62, e["mid"]], color=COLOR_START,
            linestyle="--", linewidth=1.2, alpha=0.6, zorder=2)
    ax.plot([2018, 2026], [2.23, e["ctrl"]], color=COLOR_END,
            linestyle="--", linewidth=1.2, alpha=0.6, zorder=2)
    ax.plot([2018, 2026], [2.23, e["ctrl_B"]], color=COLOR_END,
            linestyle=":", linewidth=1.2, alpha=0.6, zorder=2)

    # Annotate the projected MRR decline (2026 illustrative extrapolation).
    # Box sits in the empty gap BELOW the extrapolation cone; a light arrow
    # connects it up to the cone so it does not obscure the data / cone range.
    ax.annotate("MRR 3.4 (2017-19)\n-> 2.3-4.0 (2026 range,\ntwo control assumptions)",
                xy=(2025, 4.78), xytext=(2019, 3.4),
                fontsize=9, color="#333",
                bbox=dict(boxstyle="round,pad=0.3", fc="white",
                          ec="#bbb", alpha=0.85),
                arrowprops=dict(arrowstyle="->", color="#999", lw=0.8))

    # Per-line decline tags over the Sweden 2002-19 window (same NDR, same
    # age/sex matching -> the one internally-consistent T1D-vs-control pair).
    ax.text(2005.5, 9.9, "-21%", color=COLOR_START, fontsize=9, weight="bold")
    ax.text(2005.5, 4.4, "-46%", color=COLOR_END, fontsize=9, weight="bold")

    # Divergence explainer: the general population improved FASTER than T1D, so
    # the ratio rose even as absolute T1D mortality fell (ties to the §4 note in
    # evidence_brief_mortality.md).
    ax.text(1990, 5.7,
            "Why the MRR rose while T1D improved:\n"
            "the general population improved FASTER --\n"
            "controls -46% (4.11->2.23) vs T1D -21%\n"
            "(9.59->7.62) over 2002-19 -> MRR 2.33->3.42.",
            fontsize=8, color="#333", ha="left", va="center", linespacing=1.3,
            bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="#bbb", alpha=0.9))

    # Age-structure caveat: the control series is study age/sex-matched, NOT
    # crude national-population mortality (age-structure-dominated, not
    # comparable across cohorts / eras).
    ax.text(1986, 0.75,
            "Note: \"controls\" are study age/sex-matched comparison groups, not crude national-population\n"
            "mortality (age-structure-dominated, not comparable across cohorts / eras).",
            fontsize=7, color="#666", style="italic", ha="left", va="center",
            linespacing=1.25)

    ax.set_xlim(1985, 2030)
    ax.set_ylim(0, 12)
    ax.set_xlabel("Follow-up midpoint year")
    ax.set_ylabel("All-cause mortality, per 1,000 person-years")
    ax.set_title("T1D vs general-population mortality rates and 2026 extrapolation",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=20)
    ax.legend(loc="upper right", fontsize=PUBLICATION_STYLE["legend_size"] - 1,
              framealpha=0.9)

    apply_publication_style(ax)
    plt.tight_layout()
    add_source_footer(fig, FOOTER_FIG3)

    out = os.path.join(output_dir, "fig3_mortality_rates.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# MAIN
# =============================================================================

def main() -> None:
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "output")
    os.makedirs(output_dir, exist_ok=True)

    fig_mortality_ratios(output_dir)
    fig_life_expectancy(output_dir)
    fig_mortality_rates(output_dir)

    print(f"\nAll figures saved to {output_dir}/")


if __name__ == "__main__":
    main()
