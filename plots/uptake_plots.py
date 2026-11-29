"""
CGM and AID uptake plots.

Visualises data compiled in `evidence/cgm_uptake_global.md` and
`evidence/aid_uptake_global.md`.

Figures 4-8, in the house style of `mortality_trajectory_plots.py`
(300 DPI, palette #4472C4 blue -> #70DD22 lime):

  Figure 4: Country snapshot — CGM and AID uptake among T1D adults, 2024
            (single panel, grouped bars, 10 countries)
  Figure 5: Adoption trajectory 2017 -> 2025 — two stacked panels:
            top = CGM uptake T1D adults; bottom = AID uptake T1D adults

Numbers in the data tables below are sourced from the two evidence files.
Best-available 2024 figures; cells flagged as estimates in the source
files are interpolated/best-fit estimates derived from manufacturer
disclosures + registry trajectories. See source files for caveats.

Run from the repository root (requires matplotlib, numpy):
    python plots/uptake_plots.py
"""

from __future__ import annotations

import os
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

COLOR_CGM = "#4472C4"   # blue   - CGM
COLOR_AID = "#70DD22"   # lime   - AID
COLOR_PED = "#888888"   # gray   - pediatric overlay
COLOR_REF = "#C44472"   # accent - reference / annotation


def apply_publication_style(ax, *, grid: bool = True) -> None:
    ax.tick_params(axis="both", which="major", labelsize=PUBLICATION_STYLE["tick_size"])
    ax.xaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    ax.yaxis.label.set_fontsize(PUBLICATION_STYLE["label_size"])
    if grid:
        ax.grid(True, axis="y", linestyle="--", alpha=0.25, linewidth=0.6)
        ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)


# =============================================================================
# DATA (from evidence/cgm_uptake_global.md and evidence/aid_uptake_global.md)
# =============================================================================

# 2024 country snapshot, T1D adults, % uptake
SNAPSHOT_2024: dict[str, dict[str, float]] = {
    # country -> dict with cgm_adult, aid_adult, aid_pediatric (all % T1D)
    "Germany":     {"cgm_adult": 80, "aid_adult": 23, "aid_pediatric": 33},
    "UK":          {"cgm_adult": 95, "aid_adult": 8,  "aid_pediatric": 62},
    "USA":         {"cgm_adult": 77, "aid_adult": 35, "aid_pediatric": 55},
    "France":      {"cgm_adult": 70, "aid_adult": 20, "aid_pediatric": 35},
    "Sweden":      {"cgm_adult": 78, "aid_adult": 38, "aid_pediatric": 60},
    "Netherlands": {"cgm_adult": 75, "aid_adult": 25, "aid_pediatric": 45},
    "Australia":   {"cgm_adult": 80, "aid_adult": 20, "aid_pediatric": 55},
    "Israel":      {"cgm_adult": 50, "aid_adult": 22, "aid_pediatric": 50},
    "Japan":       {"cgm_adult": 48, "aid_adult": 7,  "aid_pediatric": 12},
    "South Korea": {"cgm_adult": 11, "aid_adult": 0.4, "aid_pediatric": 2},
}

# T1D adult population per country, in thousands. Used to convert %
# uptake into absolute counts. 2024 values, IDF Atlas 2025 / national
# diabetes reports / Diabetes UK / DDG 2025 / Kim NHIS 2025. Held flat
# for 2010-2025 trajectory; T1D adult prevalence has grown ~2-3%/yr
# due to incidence + survival, but population growth is dwarfed by the
# % uptake growth in the period shown.
POP_T1D_ADULTS_K: dict[str, float] = {
    "Germany":     340,    # DDG 2025
    "UK":          400,    # Diabetes UK 2024
    "USA":         1800,   # CDC 2024 midpoint of 1.6-2.0M
    "France":      250,    # IDF / national estimates
    "Sweden":      50,     # NDR 2024
    "Netherlands": 75,
    "Australia":   130,    # NDSS 2024
    "Israel":      35,
    "Japan":       140,    # Conway 2024
    "South Korea": 57,     # Kim NHIS 2025
}

# CGM uptake trajectory among T1D adults (% of T1D adults using CGM).
# Pre-2016 anchors: van den Boom 2019 DPV German 3% in 2006 (adult lower);
# T1D Exchange historical: US adults 6% (2010-12), 12% (2014), 24% (2016-17);
# UK and AU/JP/KR effectively zero pre-reimbursement; France Libre EU launch
# 2014 enabled gradual private uptake before May 2017 SHI reimbursement.
# Sources: DDG 2025 / DPV (Germany); NICE NG17 + Pediatric Research 2024 (UK);
# T1D Exchange QI Collaborative (US); Conway 2024 (Japan); Kim DMJ 2025 (Korea);
# Swedish NDR; Johnson 2022 + NDSS (Australia); Abbott / industry estimates (France).
CGM_TRAJECTORY: dict[str, dict[int, float]] = {
    "Germany":     {2010: 4,  2012: 6,  2014: 9,  2016: 12, 2017: 15,
                    2019: 40, 2021: 60, 2022: 70, 2024: 80},
    "UK":          {2010: 1,  2012: 2,  2014: 2,  2016: 3,  2017: 4,
                    2019: 15, 2021: 30, 2022: 50, 2024: 95},
    "USA":         {2010: 6,  2012: 9,  2014: 12, 2016: 24, 2017: 38,
                    2019: 60, 2021: 72, 2023: 77, 2024: 77},
    "France":      {2010: 2,  2012: 3,  2014: 8,  2016: 20, 2017: 30,
                    2019: 50, 2021: 60, 2022: 65, 2024: 70},
    "Sweden":      {2010: 5,  2012: 8,  2014: 15, 2016: 30, 2018: 50,
                    2020: 70, 2022: 78, 2024: 80},
    "Australia":   {2010: 0.5, 2012: 1, 2014: 2,  2016: 3,  2017: 5,
                    2019: 50, 2021: 65, 2022: 75, 2024: 80},
    "Japan":       {2010: 0.5, 2012: 1, 2014: 2,  2016: 5,  2017: 10,
                    2019: 25, 2022: 45, 2024: 48},
    "South Korea": {2010: 0,  2014: 0,  2016: 1,  2018: 3,  2019: 5,
                    2021: 9,  2022: 11, 2024: 11},   # registry anchor: 10.7 % continuous CGM use, NHIS 2019-22 (Kim DMJ 2025); other points are estimates
    # NL: pump-leader historically; Libre EU 2014 enabled gradual uptake;
    # broad SHI reimbursement post-2016. Best estimate from cgm_uptake_global.md
    # ("Germany, France, UK, Sweden, Netherlands above 70% T1D adult CGM").
    "Netherlands": {2010: 4,  2012: 6,  2014: 12, 2016: 25, 2017: 40,
                    2019: 55, 2021: 65, 2022: 70, 2024: 75},
}

# AID uptake trajectory among T1D adults — from aid_uptake_global.md §3 table
# Pre-2016: AID essentially nonexistent (only DIY pioneers from ~2015 onward).
# Medtronic 670G (first commercial HCL) FDA approval 28 Sep 2016, US-only.
# Cells marked * in the source were interpolated; we use them here as best-fit.
AID_TRAJECTORY: dict[str, dict[int, float]] = {
    "Germany":     {2010: 0,   2012: 0,   2014: 0,   2016: 0,   2017: 0.5,
                    2018: 1,   2019: 2,   2020: 4,   2021: 8,   2022: 15,
                    2023: 20,  2024: 23,  2025: 28},
    "USA":         {2010: 0,   2012: 0,   2014: 0,   2016: 0.1, 2017: 1,
                    2018: 3,   2019: 5,   2020: 10,  2021: 15,  2022: 22,
                    2023: 30,  2024: 35,  2025: 40},
    "UK":          {2010: 0,   2012: 0,   2014: 0,   2016: 0,   2017: 0.5,
                    2018: 0.5, 2019: 1,   2020: 2,   2021: 3,   2022: 5,
                    2023: 7,   2024: 8,   2025: 12},
    "France":      {2010: 0,   2012: 0,   2014: 0,   2016: 0,   2017: 0.5,
                    2018: 0.5, 2019: 1,   2020: 3,   2021: 5,   2022: 10,
                    2023: 15,  2024: 20,  2025: 25},
    "Sweden":      {2010: 0,   2012: 0,   2014: 0,   2016: 0.5, 2017: 1,
                    2018: 2,   2019: 3,   2020: 5,   2021: 10,  2022: 18,
                    2023: 25,  2024: 38,  2025: 42},
    "Australia":   {2010: 0,   2012: 0,   2014: 0,   2016: 0,   2017: 0.5,
                    2018: 1,   2019: 2,   2020: 3,   2021: 5,   2022: 10,
                    2023: 15,  2024: 20,  2025: 25},
    "Japan":       {2010: 0,   2014: 0,   2016: 0,   2017: 0,   2018: 0,
                    2019: 0,   2020: 1,   2021: 1,   2022: 3,   2023: 5,
                    2024: 7,   2025: 10},
    "South Korea": {2010: 0,   2014: 0,   2016: 0,   2017: 0,   2018: 0,
                    2019: 0.1, 2020: 0.1, 2021: 0.2, 2022: 0.4, 2023: 0.4,
                    2024: 0.4, 2025: 0.4},   # registry anchor: 0.4 % SAP or AID, NHIS 2019-22 (Kim DMJ 2025); no later register data, held flat
    # NL: substantial DIY-AID community (one of the largest per-capita in EU)
    # alongside commercial systems; estimate from aid_uptake_global.md (20-30% adult).
    "Netherlands": {2010: 0,   2014: 0,   2016: 0,   2017: 0.5, 2018: 1,
                    2019: 2,   2020: 4,   2021: 7,   2022: 13,  2023: 18,
                    2024: 25,  2025: 30},
}


# =============================================================================
# FIGURE 4: 2024 country snapshot — CGM and AID, T1D adults
# =============================================================================

def fig_country_snapshot(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.15,
                 PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    # Sort countries by CGM uptake descending
    countries = sorted(SNAPSHOT_2024.keys(),
                       key=lambda c: SNAPSHOT_2024[c]["cgm_adult"],
                       reverse=True)
    cgm_vals = [SNAPSHOT_2024[c]["cgm_adult"] for c in countries]
    aid_vals = [SNAPSHOT_2024[c]["aid_adult"] for c in countries]
    ped_vals = [SNAPSHOT_2024[c]["aid_pediatric"] for c in countries]

    x = np.arange(len(countries))
    bw = 0.36

    bars_cgm = ax.bar(x - bw / 2, cgm_vals, bw,
                      label="CGM uptake (T1D adults)",
                      color=COLOR_CGM, edgecolor="black", linewidth=0.4)
    bars_aid = ax.bar(x + bw / 2, aid_vals, bw,
                      label="AID uptake (T1D adults)",
                      color=COLOR_AID, edgecolor="black", linewidth=0.4)

    # Pediatric AID overlay - small marker on top
    ax.scatter(x + bw / 2, ped_vals, marker="v", s=70,
               color=COLOR_PED, edgecolor="black", linewidth=0.4,
               zorder=5, label="AID uptake (pediatric T1D)")

    # Value labels on top of bars
    for xi, v in zip(x - bw / 2, cgm_vals):
        ax.text(xi, v + 1.5, f"{v:.0f}", ha="center", va="bottom",
                fontsize=8, color="#1a4d8f")
    for xi, v in zip(x + bw / 2, aid_vals):
        label = f"{v:.1f}" if v < 1 else f"{v:.0f}"
        ax.text(xi, v + 1.5, label, ha="center", va="bottom",
                fontsize=8, color="#3f7a16")

    # Reference line at 50%
    ax.axhline(50, color="#666", linestyle="--", linewidth=0.7, zorder=1)
    ax.text(len(countries) - 0.5, 51.5, "50% reference", fontsize=8,
            color="#666", style="italic", ha="right")

    ax.set_xticks(x)
    ax.set_xticklabels(countries, rotation=30, ha="right")
    ax.set_ylim(0, 105)
    ax.set_ylabel("% of T1D population using CGM / AID")
    ax.set_title("CGM and AID uptake by country, T1D adults, 2024",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=20)
    ax.legend(loc="upper right", fontsize=PUBLICATION_STYLE["legend_size"],
              framealpha=0.9)
    apply_publication_style(ax)

    # Footer note
    fig.text(0.5, -0.02,
             "Sources: DDG 2025 (DE), NICE/NPDA 2024 (UK), T1DX QI 2024 (US), "
             "Kim DMJ 2025/Diabetologia 2026 (KR), NDR 2024 (SE); see "
             "evidence/cgm_uptake_global.md and aid_uptake_global.md.",
             ha="center", fontsize=7, style="italic", color="#555")

    plt.tight_layout()
    out = os.path.join(output_dir, "fig4_country_snapshot_2024.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 5: Adoption trajectory 2017 -> 2025
# =============================================================================

# (country, color, linestyle, marker). Marker shape disambiguates from
# color alone — important for monochrome printing and accessibility.
# Solid line = registry-confirmed or strong evidence; dashed/dotted = best-estimate.
TRAJECTORY_COUNTRIES = [
    ("Germany",     "#1f4e8c", "-",  "o"),  # circle
    ("UK",          "#c43f3f", "-",  "s"),  # square
    ("USA",         "#3f8f3f", "-",  "^"),  # up-triangle
    ("France",      "#9f6f1f", "-",  "D"),  # diamond
    ("Sweden",      "#6f3fb5", "-",  "v"),  # down-triangle
    ("Netherlands", "#e07f0f", "--", "p"),  # pentagon (Dutch orange)
    ("Australia",   "#1f8fa0", "--", "P"),  # plus (filled)
    ("Japan",       "#666666", "--", "X"),  # x (filled)
    ("South Korea", "#a0a0a0", ":",  "*"),  # star
]


def _plot_traj(ax, trajectory: dict, title: str, y_max: float) -> None:
    for country, color, ls, marker in TRAJECTORY_COUNTRIES:
        if country not in trajectory:
            continue
        years = sorted(trajectory[country].keys())
        vals = [trajectory[country][y] for y in years]
        ms = 9 if marker == "*" else 6
        ax.plot(years, vals, marker=marker, markersize=ms, linewidth=1.6,
                color=color, linestyle=ls, label=country,
                markeredgecolor="black", markeredgewidth=0.3)

    # Era shading: pre-CGM (faint) | CGM era (post G-BA 2623) | AID mass-rollout
    ax.axvspan(2009.5, 2016, color="#EEEEEE", alpha=0.45, zorder=0)
    ax.axvspan(2016, 2023, color="#D6E8F2", alpha=0.30, zorder=0)
    ax.axvspan(2023, 2026, color="#DEF2DC", alpha=0.45, zorder=0)
    for x_ in (2014, 2016, 2023):
        ax.axvline(x_, color="#888", linestyle=":", linewidth=0.7, zorder=1)

    ax.set_xlim(2009.5, 2025.5)
    ax.set_ylim(0, y_max)
    ax.set_ylabel("% of T1D adults")
    ax.set_title(title, fontsize=PUBLICATION_STYLE["title_size"] - 1,
                 weight="bold", pad=10)
    apply_publication_style(ax)


def fig_trajectory(output_dir: str, *, show: bool = False) -> None:
    fig, (ax1, ax2) = plt.subplots(
        2, 1, sharex=True,
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.1,
                 PUBLICATION_STYLE["figure_height"] * 1.5),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    _plot_traj(ax1, CGM_TRAJECTORY,
               "CGM uptake trajectory, T1D adults", y_max=105)
    _plot_traj(ax2, AID_TRAJECTORY,
               "AID uptake trajectory, T1D adults", y_max=50)

    # Milestone labels at top of CGM panel
    ax1.text(2014.05, 100, "Libre EU launch\n(Abbott)", fontsize=7,
             color="#444", style="italic", va="top")
    ax1.text(2016.05, 100, "G-BA Beschluss 2623\n+ Medtronic 670G FDA", fontsize=7,
             color="#444", style="italic", va="top")
    ax1.text(2023.05, 100, "HMV PG 30\n+ NICE TA943", fontsize=7,
             color="#444", style="italic", va="top")

    # Annotations on highlights
    ax1.annotate("UK: 4% (2017) -> 95% (2024)\n(best estimates; see source files)",
                 xy=(2024, 95), xytext=(2018.5, 75),
                 fontsize=9, color="#c43f3f",
                 arrowprops=dict(arrowstyle="->", color="#c43f3f", lw=0.7))
    ax1.annotate("Korea reimbursement-\nwithout-uptake\n(NHIS 2019-22: 10.7% continuous use)",
                 xy=(2024, 11), xytext=(2018, 23),
                 fontsize=8, color="#555",
                 arrowprops=dict(arrowstyle="->", color="#555", lw=0.6))
    ax1.annotate("DPV anchor:\n3% pediatric (2006)",
                 xy=(2010, 4), xytext=(2010.5, 25),
                 fontsize=7, color="#444", style="italic",
                 arrowprops=dict(arrowstyle="->", color="#888", lw=0.5))

    # AID panel: milestone labels
    ax2.text(2016.05, 47, "670G FDA approval\n(first commercial AID)",
             fontsize=7, color="#444", style="italic", va="top")
    ax2.text(2023.05, 47, "Mass-market AID\nrollout era",
             fontsize=7, color="#444", style="italic", va="top")

    ax2.annotate("DE: 23% (DDG 2024)\nregistry confirmed",
                 xy=(2024, 23), xytext=(2017.5, 32),
                 fontsize=9, color="#1f4e8c",
                 arrowprops=dict(arrowstyle="->", color="#1f4e8c", lw=0.7))
    ax2.annotate("KR: 0.4% SAP or AID (NHIS 2019-22)",
                 xy=(2024, 0.4), xytext=(2020, 6),
                 fontsize=8, color="#555",
                 arrowprops=dict(arrowstyle="->", color="#555", lw=0.6))
    ax2.text(2010.5, 2, "AID essentially nonexistent\nbefore 2016 (only DIY pioneers)",
             fontsize=7, color="#777", style="italic")

    ax2.set_xlabel("Year")

    # Single shared legend below
    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center",
               ncol=4, fontsize=PUBLICATION_STYLE["legend_size"],
               framealpha=0.9, bbox_to_anchor=(0.5, -0.02))

    fig.suptitle("Adoption trajectories 2010 -> 2025: CGM (top), AID (bottom)",
                 fontsize=PUBLICATION_STYLE["title_size"] + 1,
                 weight="bold", y=1.00)

    fig.text(0.5, -0.07,
             "Solid = registry-confirmed or strong evidence; dashed = best-estimate "
             "from manufacturer + registry trajectory (see source files for caveats).",
             ha="center", fontsize=7, style="italic", color="#555")

    plt.tight_layout(rect=(0.0, 0.04, 1.0, 0.97))
    out = os.path.join(output_dir, "fig5_uptake_trajectory.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 6: 2024 country snapshot in ABSOLUTE numbers
# =============================================================================

def fig_country_snapshot_absolute(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.15,
                 PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    # Sort by absolute CGM-using count descending
    countries = sorted(
        SNAPSHOT_2024.keys(),
        key=lambda c: SNAPSHOT_2024[c]["cgm_adult"] / 100 * POP_T1D_ADULTS_K[c],
        reverse=True,
    )
    cgm_abs = [SNAPSHOT_2024[c]["cgm_adult"] / 100 * POP_T1D_ADULTS_K[c]
               for c in countries]
    aid_abs = [SNAPSHOT_2024[c]["aid_adult"] / 100 * POP_T1D_ADULTS_K[c]
               for c in countries]
    pop_abs = [POP_T1D_ADULTS_K[c] for c in countries]

    x = np.arange(len(countries))
    bw = 0.36

    ax.bar(x - bw / 2, cgm_abs, bw,
           label="CGM users (T1D adults)",
           color=COLOR_CGM, edgecolor="black", linewidth=0.4)
    ax.bar(x + bw / 2, aid_abs, bw,
           label="AID users (T1D adults)",
           color=COLOR_AID, edgecolor="black", linewidth=0.4)

    # Total T1D adult population overlay
    ax.scatter(x, pop_abs, marker="_", s=350,
               color="#444", linewidth=2.0, zorder=5,
               label="Total T1D adults")

    # Value labels (in thousands)
    def fmt(v: float) -> str:
        if v >= 1000:
            return f"{v/1000:.1f}M"
        return f"{v:.0f}k"

    for xi, v in zip(x - bw / 2, cgm_abs):
        ax.text(xi, v * 1.04, fmt(v), ha="center", va="bottom",
                fontsize=8, color="#1a4d8f")
    for xi, v in zip(x + bw / 2, aid_abs):
        ax.text(xi, v * 1.04, fmt(v), ha="center", va="bottom",
                fontsize=8, color="#3f7a16")

    ax.set_xticks(x)
    ax.set_xticklabels(countries, rotation=30, ha="right")
    ax.set_yscale("log")
    ax.set_ylim(0.1, 3000)
    ax.set_ylabel("Number of T1D adults (thousands, log scale)")
    ax.set_title("CGM and AID absolute usership by country, T1D adults, 2024",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=20)
    ax.legend(loc="upper right", fontsize=PUBLICATION_STYLE["legend_size"],
              framealpha=0.9)
    apply_publication_style(ax)

    fig.text(0.5, -0.02,
             "Absolute counts = % uptake (Fig 4) x country T1D adult population. "
             "Population sources: DDG 2025 (DE 340k), CDC 2024 (US 1.8M), Diabetes UK 2024 (UK 400k), "
             "Kim NHIS 2025 (KR 57k), and IDF/national reports. Log y-axis to span 4 orders of magnitude.",
             ha="center", fontsize=7, style="italic", color="#555")

    plt.tight_layout()
    out = os.path.join(output_dir, "fig6_country_snapshot_absolute_2024.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 7: Adoption trajectory in ABSOLUTE numbers
# =============================================================================

def _plot_traj_absolute(ax, trajectory: dict, title: str,
                        y_min: float, y_max: float) -> None:
    for country, color, ls, marker in TRAJECTORY_COUNTRIES:
        if country not in trajectory or country not in POP_T1D_ADULTS_K:
            continue
        pop = POP_T1D_ADULTS_K[country]
        years = sorted(trajectory[country].keys())
        # Convert % to absolute (thousands); replace zeros with y_min for log
        vals = [max(trajectory[country][y] / 100 * pop, y_min) for y in years]
        ms = 9 if marker == "*" else 6
        ax.plot(years, vals, marker=marker, markersize=ms, linewidth=1.6,
                color=color, linestyle=ls, label=country,
                markeredgecolor="black", markeredgewidth=0.3)

    # Era shading mirrors fig 5
    ax.axvspan(2009.5, 2016, color="#EEEEEE", alpha=0.45, zorder=0)
    ax.axvspan(2016, 2023, color="#D6E8F2", alpha=0.30, zorder=0)
    ax.axvspan(2023, 2026, color="#DEF2DC", alpha=0.45, zorder=0)
    for x_ in (2014, 2016, 2023):
        ax.axvline(x_, color="#888", linestyle=":", linewidth=0.7, zorder=1)

    ax.set_xlim(2009.5, 2025.5)
    ax.set_yscale("log")
    ax.set_ylim(y_min, y_max)
    ax.set_ylabel("T1D adult users (thousands, log)")
    ax.set_title(title, fontsize=PUBLICATION_STYLE["title_size"] - 1,
                 weight="bold", pad=10)
    apply_publication_style(ax)


def fig_trajectory_absolute(output_dir: str, *, show: bool = False) -> None:
    fig, (ax1, ax2) = plt.subplots(
        2, 1, sharex=True,
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.1,
                 PUBLICATION_STYLE["figure_height"] * 1.5),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    # CGM panel: range from ~0.1k (small countries pre-reimbursement) to ~1.5M (USA 2024)
    _plot_traj_absolute(ax1, CGM_TRAJECTORY,
                        "CGM users in absolute numbers, T1D adults",
                        y_min=0.5, y_max=3000)
    # AID panel: range from <0.1k (Korea) to ~700k (USA 2024)
    _plot_traj_absolute(ax2, AID_TRAJECTORY,
                        "AID users in absolute numbers, T1D adults",
                        y_min=0.05, y_max=2000)

    # Milestone labels
    ax1.text(2014.05, 2500, "Libre EU launch", fontsize=7,
             color="#444", style="italic", va="top")
    ax1.text(2016.05, 2500, "G-BA Beschluss 2623\n+ Medtronic 670G FDA", fontsize=7,
             color="#444", style="italic", va="top")
    ax1.text(2023.05, 2500, "HMV PG 30\n+ NICE TA943", fontsize=7,
             color="#444", style="italic", va="top")
    ax2.text(2016.05, 1500, "670G FDA approval", fontsize=7,
             color="#444", style="italic", va="top")
    ax2.text(2023.05, 1500, "Mass-market\nAID rollout", fontsize=7,
             color="#444", style="italic", va="top")

    # Highlights
    ax1.annotate("USA: 1.4M T1D adults on CGM (2024)\n— largest absolute base globally",
                 xy=(2024, 1386), xytext=(2014.5, 1700),
                 fontsize=8, color="#3f8f3f",
                 arrowprops=dict(arrowstyle="->", color="#3f8f3f", lw=0.7))
    ax1.annotate("DE: ~272k (2024)",
                 xy=(2024, 272), xytext=(2017, 100),
                 fontsize=8, color="#1f4e8c",
                 arrowprops=dict(arrowstyle="->", color="#1f4e8c", lw=0.6))
    ax1.annotate("KR: ~6.3k (11% of ~57k)\n(low absolute despite NHIS 2019)",
                 xy=(2024, 7.4), xytext=(2018, 1.3),
                 fontsize=7, color="#555",
                 arrowprops=dict(arrowstyle="->", color="#555", lw=0.5))

    ax2.annotate("USA: ~630k AID users (2024)",
                 xy=(2024, 630), xytext=(2014.5, 800),
                 fontsize=8, color="#3f8f3f",
                 arrowprops=dict(arrowstyle="->", color="#3f8f3f", lw=0.7))
    ax2.annotate("DE: ~78k (2024)",
                 xy=(2024, 78.2), xytext=(2017, 170),
                 fontsize=8, color="#1f4e8c",
                 arrowprops=dict(arrowstyle="->", color="#1f4e8c", lw=0.6))
    ax2.annotate("KR: ~0.2k AID users",
                 xy=(2024, 0.4), xytext=(2018.5, 0.08),
                 fontsize=7, color="#555",
                 arrowprops=dict(arrowstyle="->", color="#555", lw=0.5))
    ax2.text(2010.5, 0.07, "AID essentially nonexistent before 2016",
             fontsize=7, color="#777", style="italic")

    ax2.set_xlabel("Year")

    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center",
               ncol=4, fontsize=PUBLICATION_STYLE["legend_size"],
               framealpha=0.9, bbox_to_anchor=(0.5, -0.02))

    fig.suptitle("Absolute CGM and AID usership trajectories 2010 -> 2025, T1D adults",
                 fontsize=PUBLICATION_STYLE["title_size"] + 1,
                 weight="bold", y=1.00)

    fig.text(0.5, -0.07,
             "Y-axis log scale (4-decade dynamic range, 0.1k to 1500k). "
             "Population held flat at 2024 values; T1D adult prevalence growth (~2-3%/yr) is small "
             "vs the order-of-magnitude % uptake growth shown.",
             ha="center", fontsize=7, style="italic", color="#555")

    plt.tight_layout(rect=(0.0, 0.04, 1.0, 0.97))
    out = os.path.join(output_dir, "fig7_uptake_trajectory_absolute.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


# =============================================================================
# FIGURE 8: DIY-AID known data points and the systematic-undercount problem
# =============================================================================
#
# DIY-AID = open-source automated insulin delivery (OpenAPS, Loop, AndroidAPS).
# The available defensible data is sparse:
#
#   - Global OpenAPS self-report total (March 2024):   3,262 users
#     Source: openaps.org/Outcomes  (opt-in self-report — known floor)
#
#   - Germany DDG Gesundheitsbericht 2025 / dt-report 2024 survey:
#     1.7% of T1D adults on DIY-AID = ~5,780 users (n=340k T1D adults)
#     Registry-grade national figure.
#
#   - Multinational survey (Lakshman / Petrie et al., JMIR 2023):
#     383 participants across 29 countries (sample only).
#
#   - Australia: substantial DIY community per Nanayakkara 2024
#     (PMC11307222); no per-capita figure published.
#
#   - Netherlands, UK, France, USA: community-knowledge claims;
#     **no published per-capita registry figure**.
#
# This single chart's purpose is to show the gap honestly: the German
# registry-confirmed number alone exceeds the global self-reported
# floor by ~78%, which suggests undercount in the global self-report total.

def fig_diy_aid_undercount(output_dir: str, *, show: bool = False) -> None:
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"] * 1.05,
                 PUBLICATION_STYLE["figure_height"] * 0.85),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    # Data points: (label, value, color, hatching, evidence_strength)
    rows = [
        ("Global OpenAPS\nself-report (Mar 2024)", 3262,  "#888888", "",   "self-report floor"),
        ("Germany registry\n(DDG 2025, 1.7% × 340k)", 5780, COLOR_AID, "",  "registry-confirmed"),
        ("Multinational survey\n(Lakshman 2023, 29 countries)", 383, "#bbbbbb", "//",
         "research sample"),
        ("Australia (Nanayakkara 2024)", 0, "#dddddd", "xx",
         "documented but no per-capita figure"),
        ("Netherlands", 0, "#dddddd", "xx",
         "community-knowledge claim only"),
        ("UK", 0, "#dddddd", "xx",
         "informal Diabettech snapshot only"),
        ("USA", 0, "#dddddd", "xx",
         "T1D Exchange <1% (selection-biased)"),
        ("France", 0, "#dddddd", "xx",
         "no published figure"),
    ]

    labels = [r[0] for r in rows]
    values = [r[1] for r in rows]
    colors = [r[2] for r in rows]
    hatches = [r[3] for r in rows]
    annotations = [r[4] for r in rows]

    y_pos = np.arange(len(rows))[::-1]  # top to bottom

    bars = ax.barh(y_pos, values, color=colors, edgecolor="black", linewidth=0.4)
    for bar, hatch in zip(bars, hatches):
        if hatch:
            bar.set_hatch(hatch)

    # Value labels and annotations
    for yi, val, ann in zip(y_pos, values, annotations):
        if val > 0:
            ax.text(val + 100, yi, f"{val:,} users  ({ann})",
                    va="center", fontsize=9, color="#333")
        else:
            ax.text(150, yi, f"no published per-capita figure  ({ann})",
                    va="center", fontsize=8, color="#888", style="italic")

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_xlim(0, 9000)
    ax.set_xlabel("DIY-AID users")

    # Reference line at the global floor
    ax.axvline(3262, color="#444", linestyle=":", linewidth=1.0, zorder=1)
    ax.text(3262, len(rows) - 0.4, " global self-report floor",
            fontsize=8, color="#444", style="italic", va="bottom")

    # Headline annotation — the German vs global gap
    ax.annotate(
        "Germany alone exceeds the global self-report floor by ~78%\n"
        "→ consistent with undercount in the global self-report total",
        xy=(5780, len(rows) - 2),
        xytext=(4000, len(rows) - 4.5),
        fontsize=9, color="#1a3d1a",
        bbox=dict(boxstyle="round,pad=0.4", fc="#f0f8e8", ec="#3f7a16", lw=0.8),
        arrowprops=dict(arrowstyle="->", color="#3f7a16", lw=0.8),
    )

    ax.set_title("DIY-AID: defensible data points (May 2026)",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=15)
    apply_publication_style(ax, grid=False)
    ax.grid(True, axis="x", linestyle="--", alpha=0.25, linewidth=0.6)
    ax.set_axisbelow(True)

    fig.text(0.5, -0.04,
             "DIY-AID = open-source AID systems (OpenAPS, Loop, AndroidAPS). The Germany figure is the only "
             "registry-grade national measurement. Most countries have no published per-capita registry figure. "
             "No mortality or disability data by DIY-AID status are used here.",
             ha="center", fontsize=7, style="italic", color="#555")

    plt.tight_layout()
    out = os.path.join(output_dir, "fig8_diy_aid_undercount.png")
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

    fig_country_snapshot(output_dir)
    fig_trajectory(output_dir)
    fig_country_snapshot_absolute(output_dir)
    fig_trajectory_absolute(output_dir)
    fig_diy_aid_undercount(output_dir)

    print(f"\nAll uptake figures saved to {output_dir}/")


if __name__ == "__main__":
    main()
