"""
BU / occupational-disability figures for evidence_brief_reinsurance.md.

Figures for evidence_brief_reinsurance.md — the BU/disability set (Ervasti
2016) plus figures on risk information beyond HbA1c (CRS = CGM Risk Score). Each
figure prints its own source + scope-caveat footnote.

  Figure 9  (fig9_bu_comorbidity_gradient.png) — Ervasti 2016:
      Disability-pension incidence per 1,000 person-years across the
      comorbidity gradient (5.8 -> 36.5). Incidence is comorbidity-GRADED,
      not flat; the well-controlled, complication-free applicant sits near
      the bottom and the top of the gradient (>1 comorbidity) is ~4x higher.

  Figure 10 (fig10_bu_cause_specific_hr.png) — Ervasti 2016:
      Cause-specific diabetes HR for disability pension, sociodemographic-
      adjusted vs fully adjusted, with 95% CIs. The independent diabetes
      effect concentrates in the complication pathways (circulatory,
      musculoskeletal) and vanishes for mental disorders after adjustment.

  Figure 11 (fig11_burden_gradient_parallel.png) — Wei 2025 || Ervasti 2016:
      Two parallel panels showing a shared shape —
      risk multiplier rises monotonically with accumulated burden from a
      zero-burden reference (= 1.0 by construction). Left: mortality by risk-
      factor count (T1D); right: disability by comorbidity count (T2D).

  Figure 12 (fig12_titr_beyond_hba1c.png) — Cai 2025 + De Meulemeester 2024:
      TITR (time in tight range) carries risk information beyond HbA1c. Left: within HbA1c<7%,
      TITR<17% vs >=55% doubles T2D mortality (HR 2.16); right: T1D
      complication ORs per +10% TITR that survive HbA1c adjustment.

  Figure 13 (fig13_kim_two_step.png) — Kim 2026:
      Two-step. Step 1: CGM users vs non-users (observational; median
      follow-up 1.6 y). Step 2: within CGM users, worse GMI/CV is associated
      with higher risk, i.e. "uses CGM" alone does not capture the
      within-user gradient.

SCOPE: fig9/fig10 use the predominantly-T2D Ervasti cohort (comorbidity
MECHANISM, not a T1D CRS calibration). fig11 pairs T1D mortality (Wei) with
T2D disability (Ervasti) as parallel panels — the parallel is the shape, not
one axis. fig12 mixes T2D mortality (Cai) and T1D complications (De
Meulemeester); fig13 is T1D (Kim). Population/scope caveats are printed on
each figure.

House style: 300 DPI, 8x6 in, palette #4472C4 (blue) -> #70DD22 (lime),
accent #C44472.

Run from the repository root (requires matplotlib, numpy):
    python plots/bu_disability_plots.py
"""

from __future__ import annotations

import os
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.ticker import NullFormatter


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

COLOR_START = "#4472C4"   # blue
COLOR_END = "#70DD22"     # lime  (favourable end in the house style)
COLOR_ACCENT = "#C44472"  # accent - warning / high-burden end

SCOPE_CAVEAT = (
    "Source: Ervasti et al., Scand J Work Environ Health 2016 (PMID 26928337), "
    "nationwide Swedish register, N=53,402.\nCohort predominantly Type 2 "
    "(~18% insulin), no glycemic-control data — illustrates the comorbidity "
    "mechanism, not a T1D calibration of the CGM Risk Score (CRS)."
)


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


def apply_publication_style(ax, *, grid_axis: str = "x") -> None:
    ax.tick_params(axis="both", which="major", labelsize=PUBLICATION_STYLE["tick_size"])
    ax.xaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    ax.yaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    ax.grid(True, axis=grid_axis, linestyle="--", alpha=0.25, linewidth=0.6)
    ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)


def add_caveat(fig) -> None:
    fig.text(
        0.01, 0.01, SCOPE_CAVEAT,
        fontsize=7.5, color="#555", ha="left", va="bottom", style="italic",
    )


# =============================================================================
# DATA (Ervasti et al. 2016, Tables 2 & 3 + cause-specific text)
# =============================================================================

# Figure 9: all-cause disability-pension incidence per 1,000 person-years
GRADIENT_LABELS = [
    "No diabetes",
    "Diabetes, no comorbidity",
    "+ Cardiovascular disease",
    "+ Hypertension",
    "+ Other psychiatric",
    "+ Depression",
    "+ Musculoskeletal",
    "+ >1 comorbidity",
]
GRADIENT_IR = [5.8, 9.5, 15.0, 19.8, 19.9, 23.6, 30.6, 36.5]

# Figure 10: cause-specific diabetes HR for disability pension
# (sociodemographic-adjusted -> fully adjusted), with 95% CIs
CAUSE_LABELS = ["Mental\n(F00–99)", "Musculoskeletal\n(M00–99)", "Circulatory\n(I00–99)"]
HR_SOCIO = [2.02, 1.59, 5.99]
HR_SOCIO_LO = [1.70, 1.32, 4.25]
HR_SOCIO_HI = [2.41, 1.94, 8.44]
HR_FULL = [1.17, 1.37, 3.30]
HR_FULL_LO = [0.98, 1.12, 2.30]
HR_FULL_HI = [1.40, 1.67, 4.72]
FULL_NS = [True, False, False]  # mental CI crosses 1.0 -> not significant


# =============================================================================
# FIGURE 9 — comorbidity gradient
# =============================================================================

def fig_comorbidity_gradient(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"])
    )

    y = np.arange(len(GRADIENT_LABELS))
    # Rank-ordered gradient: favourable/low = lime -> high-burden = accent red.
    # (Diabetes bars only; "No diabetes" baseline drawn distinct in grey.)
    diab_palette = generate_color_palette(COLOR_END, COLOR_ACCENT, len(GRADIENT_LABELS) - 1)
    colors = ["#9AA0AA"] + diab_palette  # grey baseline first

    bars = ax.barh(y, GRADIENT_IR, color=colors, edgecolor="white", height=0.72, zorder=3)
    bars[0].set_hatch("///")  # mark the non-diabetic baseline

    for yi, v in zip(y, GRADIENT_IR):
        ax.annotate(f"{v:.1f}", xy=(v, yi), xytext=(4, 0), textcoords="offset points",
                    va="center", ha="left", fontsize=9, color="#333")

    # baseline reference line at the non-diabetic rate
    ax.axvline(5.8, color="#9AA0AA", linestyle=":", linewidth=1.0, zorder=1)

    # diabetes without recorded comorbidity (= 9.5)
    ax.annotate(
        "Diabetes without recorded\ncomorbidity (9.5)",
        xy=(8.8, 1.0), xytext=(15.5, 0.55),
        fontsize=8.5, color="#2E7D32", ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.1),
    )
    # top of the gradient (text parked in the right margin)
    ax.annotate(
        "Illustrative upper\nbound of the\ncomorbidity gradient",
        xy=(36.5, 7.0), xytext=(37.6, 6.05),
        fontsize=8.5, color=COLOR_ACCENT, ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color=COLOR_ACCENT, lw=1.1),
    )

    ax.set_yticks(y)
    ax.set_yticklabels(GRADIENT_LABELS, fontsize=9.5)
    ax.set_xlabel("Disability-pension incidence (per 1,000 person-years)")
    ax.set_xlim(0, 45)
    ax.set_title(
        "Occupational-disability incidence is comorbidity-graded, not flat\n"
        "Diabetes disability-pension incidence by comorbidity load (Ervasti 2016)",
        fontsize=PUBLICATION_STYLE["title_size"], loc="left",
    )
    apply_publication_style(ax, grid_axis="x")

    # annotate the ~4x spread
    ax.annotate(
        "~4× spread\n(9.5 → 36.5)",
        xy=(41.5, 3.5), fontsize=9, color="#333", ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="#F4F4F7", ec="#CCC", lw=0.8),
    )

    plt.tight_layout(rect=(0, 0.06, 1, 1))
    add_caveat(fig)
    out = os.path.join(output_dir, "fig9_bu_comorbidity_gradient.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"saved {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 10 — cause-specific HR, sociodemographic vs fully adjusted
# =============================================================================

def fig_cause_specific_hr(output_dir: str, *, log: bool = True, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"])
    )

    x = np.arange(len(CAUSE_LABELS))
    width = 0.38

    socio_err = [
        [s - lo for s, lo in zip(HR_SOCIO, HR_SOCIO_LO)],
        [hi - s for s, hi in zip(HR_SOCIO, HR_SOCIO_HI)],
    ]
    full_err = [
        [f - lo for f, lo in zip(HR_FULL, HR_FULL_LO)],
        [hi - f for f, hi in zip(HR_FULL, HR_FULL_HI)],
    ]

    ax.bar(x - width / 2, HR_SOCIO, width, yerr=socio_err, capsize=4,
           color=COLOR_START, label="Adjusted for sociodemographics", zorder=3,
           error_kw=dict(ecolor="#33507F", lw=1.1))
    bars_full = ax.bar(x + width / 2, HR_FULL, width, yerr=full_err, capsize=4,
                       color=COLOR_END, label="Fully adjusted (+ comorbidities)", zorder=3,
                       error_kw=dict(ecolor="#3F7A18", lw=1.1))

    # HR = 1 reference (no excess risk)
    ax.axhline(1.0, color="#888", linestyle="--", linewidth=1.0, zorder=1)
    ax.annotate("HR = 1 (no excess risk)", xy=(2.35, 1.02), fontsize=8, color="#666",
                ha="right", va="bottom")

    # value labels + n.s. flag
    for xi, (f, ns) in enumerate(zip(HR_FULL, FULL_NS)):
        tag = f"{f:.2f}" + (" n.s." if ns else "")
        ax.annotate(tag, xy=(xi + width / 2, HR_FULL_HI[xi]), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=8.5,
                    color=("#B03030" if ns else "#333"),
                    fontweight=("bold" if ns else "normal"))
    for xi, s in enumerate(HR_SOCIO):
        ax.annotate(f"{s:.2f}", xy=(xi - width / 2, HR_SOCIO_HI[xi]), xytext=(0, 4),
                    textcoords="offset points", ha="center", fontsize=8.5, color="#333")

    if log:
        ax.set_yscale("log")
        ax.set_yticks([1, 2, 3, 5, 8])
        ax.set_yticklabels(["1", "2", "3", "5", "8"])
        ax.set_ylim(0.8, 11)
        scale_lbl = "log scale"
    else:
        ax.set_yticks([1, 2, 3, 4, 5, 6, 7, 8, 9])
        ax.set_ylim(0, 9.7)
        scale_lbl = "linear scale"
    ax.set_xticks(x)
    ax.set_xticklabels(CAUSE_LABELS)
    ax.set_ylabel(f"Diabetes hazard ratio for disability pension ({scale_lbl})")
    ax.set_title(
        "The independent diabetes effect concentrates in the complication pathways\n"
        f"Cause-specific disability-pension HR, before vs after comorbidity adjustment ({scale_lbl}; Ervasti 2016)",
        fontsize=PUBLICATION_STYLE["title_size"], loc="left",
    )
    ax.legend(fontsize=PUBLICATION_STYLE["legend_size"], loc="upper left", frameon=False)
    apply_publication_style(ax, grid_axis="y")

    ax.annotate(
        "Mental-disorder effect\nvanishes after adjustment",
        xy=(0 + width / 2, 1.17), xytext=(0.35, 4.2),
        fontsize=8.5, color="#B03030", ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color="#B03030", lw=1.1),
    )

    plt.tight_layout(rect=(0, 0.06, 1, 1))
    add_caveat(fig)
    suffix = "" if log else "_linear"
    out = os.path.join(output_dir, f"fig10_bu_cause_specific_hr{suffix}.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"saved {out}")
    if show:
        plt.show()
    plt.close(fig)


def _forest(ax, labels, est, lo, hi, *, color, ecolor, marker="o", sig=None,
            fontsize=9.5) -> None:
    """Horizontal forest: point estimate + asymmetric 95% CI, first row on top.
    color/ecolor/marker may be a scalar or a per-row list."""
    n = len(labels)
    y = np.arange(n)[::-1]
    if sig is None:
        sig = [True] * n
    cols = color if isinstance(color, list) else [color] * n
    ecols = ecolor if isinstance(ecolor, list) else [ecolor] * n
    mks = marker if isinstance(marker, list) else [marker] * n
    for yi, e, l, h, s, c, ec, mk in zip(y, est, lo, hi, sig, cols, ecols, mks):
        cc = c if s else "#9AA0AA"
        ax.errorbar([e], [yi], xerr=[[e - l], [h - e]], fmt=mk, markersize=8,
                    color=cc, ecolor=(ec if s else "#9AA0AA"), capsize=4,
                    elinewidth=1.5, markerfacecolor=(cc if s else "white"),
                    markeredgecolor=cc, zorder=3)
        ax.annotate(f"{e:.2f}" + ("" if s else " n.s."), xy=(e, yi), xytext=(0, 11),
                    textcoords="offset points", ha="center", fontsize=9,
                    color=("#333" if s else "#777"))
    ax.axvline(1.0, color="#888", linestyle="--", linewidth=1.0, zorder=1)
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=fontsize)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xscale("log")
    ax.xaxis.set_minor_formatter(NullFormatter())


# =============================================================================
# FIGURE 12 — TITR carries risk information beyond HbA1c
# =============================================================================

def fig_titr_beyond_hba1c(output_dir: str, *, show: bool = False) -> None:
    fig, (axA, axB) = plt.subplots(1, 2, figsize=(12.8, 5.4))

    # Panel A — Cai 2025 (T2D mortality): low TITR (<17%) vs high (>=55%) within HbA1c strata
    _forest(
        axA,
        ["HbA1c < 7.0%\n(well-controlled)", "HbA1c ≥ 7.0%"],
        [2.16, 1.15], [1.34, 0.98], [3.48, 1.36],
        color=COLOR_ACCENT, ecolor="#8E2F52", sig=[True, False],
    )
    axA.set_xticks([0.5, 1, 2, 4])
    axA.set_xticklabels(["0.5", "1", "2", "4"])
    axA.set_xlim(0.7, 4.4)
    axA.set_xlabel("All-cause mortality HR — TITR <17% vs ≥55%")
    axA.set_title("T2D mortality within HbA1c strata\n(Cai 2025)", fontsize=11, loc="left")
    apply_publication_style(axA, grid_axis="x")
    axA.annotate(
        "Same HbA1c band — TITR still separates\na ~2× mortality difference (T2D)",
        xy=(2.16, 1), xytext=(2.0, 0.35), fontsize=8.5, color=COLOR_ACCENT,
        ha="center", va="center",
        arrowprops=dict(arrowstyle="->", color=COLOR_ACCENT, lw=1.1),
    )

    # Panel B — De Meulemeester 2024 (T1D complications): OR per +10% TITR, HbA1c-adjusted
    _forest(
        axB,
        ["Any microvascular", "Diabetic retinopathy", "Background retinopathy",
         "Cerebrovascular (CVA)"],
        [0.867, 0.837, 0.831, 0.619], [0.762, 0.731, 0.705, 0.426],
        [0.988, 0.959, 0.979, 0.899],
        color=COLOR_END, ecolor="#3F7A18", marker="s",
    )
    axB.set_xticks([0.4, 0.6, 0.8, 1.0])
    axB.set_xticklabels(["0.4", "0.6", "0.8", "1.0"])
    axB.set_xlim(0.38, 1.18)
    axB.set_xlabel("OR per +10% TITR, HbA1c-adjusted  (OR<1 = protective)")
    axB.set_title("T1D complications, independent of HbA1c\n(De Meulemeester 2024)",
                  fontsize=11, loc="left")
    apply_publication_style(axB, grid_axis="x")

    fig.suptitle(
        "TITR carries risk information beyond HbA1c",
        fontsize=PUBLICATION_STYLE["title_size"], x=0.01, ha="left", y=0.98,
    )
    plt.tight_layout(rect=(0, 0.09, 1, 0.94))
    fig.text(
        0.01, 0.01,
        "Sources: Cai et al., Diabetes Obes Metab 2025 (T2D, Shanghai, n=6,061, all-cause mortality; HR TITR<17% vs ≥55%) · "
        "De Meulemeester et al., Diabetologia 2024 (T1D, Belgium, n=808; OR per +10% TITR, all shown estimates HbA1c-adjusted).\n"
        "Two populations (T2D mortality / T1D complications); in both, a TITR association remains after HbA1c adjustment. Observational data.",
        fontsize=7.5, color="#555", ha="left", va="bottom", style="italic",
    )
    out = os.path.join(output_dir, "fig12_titr_beyond_hba1c.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"saved {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 13 — Kim 2026 two-step: CGM use, then within-user metric gradient
# =============================================================================

def fig_kim_two_step(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(figsize=(9.8, 6.0))

    # Single 6-row forest: Step 1 (green, CGM vs non-user, aHR<1 = lower risk),
    # then Step 2 (accent, within CGM users worse metrics, aHR>1 = higher risk).
    labels = [
        "Mortality — full-matched", "Mortality — age-matched", "CVD — full-matched",
        "CVD — age-matched", "Mortality (within users)", "CVD (within users)",
    ]
    est = [0.38, 0.44, 0.28, 0.36, 1.82, 1.53]
    lo = [0.32, 0.34, 0.23, 0.29, 1.16, 1.07]
    hi = [0.46, 0.57, 0.33, 0.46, 2.86, 2.19]
    cols = [COLOR_END] * 4 + [COLOR_ACCENT] * 2
    ecols = ["#3F7A18"] * 4 + ["#8E2F52"] * 2
    _forest(ax, labels, est, lo, hi, color=cols, ecolor=ecols)

    ax.axhline(1.5, color="#CCC", linewidth=0.8, zorder=0)  # divides Step 1 (top 4) / Step 2 (bottom 2)
    ax.set_xticks([0.25, 0.5, 1, 2, 3])
    ax.set_xticklabels(["0.25", "0.5", "1", "2", "3"])
    ax.set_xlim(0.2, 3.6)
    ax.set_xlabel("Adjusted hazard ratio (log scale) — reference line at 1.0")
    ax.set_title(
        "CGM users had lower risk than non-users — and among CGM users, the metrics still stratify it\n(Kim 2026, T1D, observational)",
        fontsize=PUBLICATION_STYLE["title_size"], loc="left",
    )
    apply_publication_style(ax, grid_axis="x")

    ax.annotate(
        "Even among CGM users, worse metrics\nare associated with higher risk — a binary\n'uses CGM' flag does not capture this",
        xy=(1.82, 1), xytext=(0.62, 2.35), fontsize=8.5, color=COLOR_ACCENT,
        ha="center", va="center",
        arrowprops=dict(arrowstyle="->", color=COLOR_ACCENT, lw=1.0),
    )

    handles = [
        Line2D([0], [0], marker="o", linestyle="none", markerfacecolor=COLOR_END,
               markeredgecolor=COLOR_END, markersize=9,
               label="Step 1 — CGM users vs non-users"),
        Line2D([0], [0], marker="o", linestyle="none", markerfacecolor=COLOR_ACCENT,
               markeredgecolor=COLOR_ACCENT, markersize=9,
               label="Step 2 — within CGM users (worse metrics)"),
    ]
    ax.legend(handles=handles, fontsize=8.5, loc="lower left", frameon=False)

    plt.tight_layout(rect=(0, 0.10, 1, 1))
    fig.text(
        0.01, 0.005,
        "Source: Kim et al., Diabetologia 2026 (Korea NHIS, T1D). Step 1 pairs the full-matched (0.38) and\n"
        "age-matched (0.44) mortality aHR (age-matched is the more conservative); median follow-up 1.6 y; an\n"
        "immortal-time / left-truncation caveat applies to the CGM-vs-non-user comparison (users vs non-users, not vs general population).\n"
        "Step 2: suboptimal = GMI ≥53 mmol/mol (7%) AND CV ≥36% (basis of the CGM Risk Score (CRS) Green/Amber partition).",
        fontsize=7.5, color="#555", ha="left", va="bottom", style="italic",
    )
    out = os.path.join(output_dir, "fig13_kim_two_step.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"saved {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 11 — burden-gradient parallel (Wei mortality || Ervasti disability)
# =============================================================================
# Two different outcomes/populations shown side by side to expose the SHARED
# SHAPE: risk multiplier rises monotonically with accumulated burden, and at
# zero burden it is the reference (= 1.0 by construction). NOT one axis.

# Wei 2025 (EHJ; adult-onset T1D, Sweden NDR, n=10,184): all-cause mortality
# HR by number of the eight modifiable risk factors (ref = 0 factors).
WEI_LABELS = ["0", "1", "2", "≥3"]
WEI_HR = [1.0, 1.41, 1.90, 2.86]
WEI_LO = [1.0, 1.17, 1.55, 2.53]
WEI_HI = [1.0, 1.71, 2.32, 3.22]

# Ervasti 2016: disability-pension incidence multiplier vs diabetes-without-
# comorbidity (9.5/1,000 py = 1.0). Single-comorbidity spans a range
# (CVD 15.0 -> MSK 30.6 => 1.58x - 3.22x, mean 2.29x); >1 comorbidity = 36.5 => 3.84x.
ERV_LABELS = ["0", "1", "≥2"]
ERV_MULT = [1.0, 2.29, 3.84]
ERV1_LO, ERV1_HI = 1.58, 3.22  # range across single comorbidities at count = 1


def fig_burden_gradient_parallel(output_dir: str, *, show: bool = False) -> None:
    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.0, 6.0), sharey=True
    )

    # ---- Left: Wei 2025 mortality ----
    x1 = np.arange(len(WEI_LABELS))
    yerr1 = [
        [h - lo for h, lo in zip(WEI_HR, WEI_LO)],
        [hi - h for h, hi in zip(WEI_HR, WEI_HI)],
    ]
    ax1.errorbar(x1, WEI_HR, yerr=yerr1, marker="o", markersize=7, linewidth=1.8,
                 color=COLOR_START, ecolor="#33507F", capsize=4, zorder=3)
    for xi, v in zip(x1, WEI_HR):
        ax1.annotate(f"{v:.2f}", xy=(xi, v), xytext=(10, 0), textcoords="offset points",
                     ha="left", va="center", fontsize=9, color="#333")
    ax1.set_xticks(x1)
    ax1.set_xticklabels(WEI_LABELS)
    ax1.set_xlabel("Number of modifiable risk factors")
    ax1.set_ylabel("Risk multiplier vs zero-burden baseline")
    ax1.set_title("Mortality — adult-onset T1D\n(Wei 2025, all-cause mortality HR)",
                  fontsize=11, loc="left")

    # ---- Right: Ervasti 2016 disability ----
    x2 = np.arange(len(ERV_LABELS))
    yerr2 = [
        [0.0, ERV_MULT[1] - ERV1_LO, 0.0],
        [0.0, ERV1_HI - ERV_MULT[1], 0.0],
    ]
    ax2.errorbar(x2, ERV_MULT, yerr=yerr2, marker="s", markersize=7, linewidth=1.8,
                 color=COLOR_END, ecolor="#3F7A18", capsize=4, zorder=3)
    for xi, v in zip(x2, ERV_MULT):
        ax2.annotate(f"{v:.2f}×", xy=(xi, v), xytext=(-10, 0), textcoords="offset points",
                     ha="right", va="center", fontsize=9, color="#333")
    ax2.annotate("range across\nsingle comorbidities", xy=(1, ERV1_HI), xytext=(1.15, 3.55),
                 fontsize=8, color="#3F7A18", ha="left", va="center",
                 arrowprops=dict(arrowstyle="->", color="#3F7A18", lw=1.0))
    ax2.set_xticks(x2)
    ax2.set_xticklabels(ERV_LABELS)
    ax2.set_xlabel("Number of comorbid conditions")
    ax2.set_title("Disability pension — diabetes\n(Ervasti 2016, DP-incidence multiplier)",
                  fontsize=11, loc="left")

    for ax in (ax1, ax2):
        ax.axhline(1.0, color="#888", linestyle="--", linewidth=1.0, zorder=1)
        ax.set_ylim(0.8, 4.4)
        apply_publication_style(ax, grid_axis="y")
    ax1.set_xlim(-0.35, len(WEI_LABELS) - 0.65)
    ax2.set_xlim(-0.35, len(ERV_LABELS) - 0.65)
    ax1.annotate("Reference:\nzero burden (= 1.0)", xy=(0, 1.0), xytext=(0.25, 1.75),
                 fontsize=8.5, color="#666", ha="left", va="center",
                 arrowprops=dict(arrowstyle="->", color="#888", lw=1.0))

    fig.suptitle(
        "Risk rises with accumulated burden — a similar shape on the mortality and disability sides",
        fontsize=PUBLICATION_STYLE["title_size"], x=0.01, ha="left", y=0.98,
    )

    plt.tight_layout(rect=(0, 0.08, 1, 0.95))
    fig.text(
        0.01, 0.01,
        "Sources: Wei et al., Eur Heart J 2025 (adult-onset T1D, Sweden NDR, n=10,184, all-cause mortality) · "
        "Ervasti et al., Scand J Work Environ Health 2016 (predominantly-T2D, Sweden, disability-pension incidence).\n"
        "Two different outcomes, populations, and burden definitions — the parallel is the SHAPE (monotone rise from a "
        "zero-burden reference), not a shared axis or a T1D calibration of the CGM Risk Score (CRS).",
        fontsize=7.5, color="#555", ha="left", va="bottom", style="italic",
    )
    out = os.path.join(output_dir, "fig11_burden_gradient_parallel.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"saved {out}")
    if show:
        plt.show()
    plt.close(fig)


def main() -> None:
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(output_dir, exist_ok=True)

    fig_comorbidity_gradient(output_dir)
    fig_cause_specific_hr(output_dir, log=True)
    # linear variant available via fig_cause_specific_hr(output_dir, log=False)
    fig_burden_gradient_parallel(output_dir)
    fig_titr_beyond_hba1c(output_dir)
    fig_kim_two_step(output_dir)

    print(f"\nBU disability figures saved to {output_dir}/")


if __name__ == "__main__":
    main()
