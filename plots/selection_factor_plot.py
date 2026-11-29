"""
Re-basing factor k by age and standard class (Figure 15).

Plots k = q_population / q_DAV2008T against attained age, UNISEX, for each of the
three DAV 2008 T standard classes: Aggregat, Nichtraucher, Raucher.

k is the re-basing factor in knowledge/actuarial/hr_to_premium_bridge.md §2
(assumption A2): the amount by which an epidemiological hazard ratio measured
against the GENERAL POPULATION must be inflated before it can be applied to
DAV 2008 T, which is an INSURED-LIVES table.

WHY UNISEX. German life insurance has been unisex since Test-Achats (ECJ
C-236/09, in force 21 Dec 2012), so sex is not a pricing axis; and the
epidemiological HRs this re-bases are measured on mixed-sex cohorts, so a
male-only k would mismatch the numerator. The sex split is kept in the CSV and
in the memo as a sensitivity (the 50/50 blend is an assumption -- a real book is
not 50/50), but it is not what a tariff uses.

WHY THREE DENOMINATORS, AND WHY NR IS THE HEADLINE. Individually underwritten
term life does not price off the Aggregat: smoking is asked on the health
questionnaire and the applicant pays the R or the NR rate. The Aggregat is a
derived blend used for collective / no-underwriting business and as the DAV
reference table. The load-bearing anchor (Wei 2025's zero-of-eight-risk-factors
stratum, which shows parity with the general population) is NON-SMOKING BY
CONSTRUCTION -- smoking is one of the eight -- so its standard class is NR.

WHY NOT "SELECTION FACTOR". Against the Aggregat the ratio is roughly
underwriting selection alone. Against NR it is selection PLUS the smoking-mix
difference (the population is ~30% smokers at these ages, the NR class is 0%);
the decomposition over ages 30-55 is 1.54 x 1.36 = 2.10. Against R it runs BELOW
1.0 -- the general population has lower mortality than an insured smoker, which
is arithmetic, not negative selection.

Method (period-matched, so no trend adjustment is required):
  numerator   = Eurostat demo_mlifetable, PROBDEATH (qx), Germany,
                averaged over 2001-2004
  denominator = DAV 2008 T, Sterblichkeit 2. Ordnung, per standard class
  2001-2004 is exactly DAV 2008 T's own observation window, so the ratio
  isolates re-basing rather than secular improvement.

Notes:
  - These are FLOOR values, for four reasons. (1) DAV 2008 T is an ULTIMATE table
    (Schlusstafel, policy year 6+, built to eliminate selection effects), so a
    newly underwritten life sits below it and there is no "select" variant to
    substitute. (2) 2. Ordnung carries implicit margins from smoothing and
    extrapolation. (3) Eurostat runs ~1.2-1.8% BELOW Destatis over ages 18-80
    (validated at 2021/23, the only period Destatis publishes qx by single age
    for), so the population numerator is if anything too low. (4) Selection may
    have shifted since 2001-04.
  - The NR and R curves inherit an extra assumption the Aggregat curve does not:
    DAV 2008 T R and NR are DERIVED from the Aggregat under an assumed
    Raucheranteil and Uebersterblichkeit, not independently observed. Same data,
    split under DAV's assumptions -- which the DAV itself prices at +10 pp of
    Irrtumszuschlag for sub-tables (A5b).
  - k says nothing about the COUNTERVAILING selection among underwritten people
    with diabetes (assumption A3), which remains unquantified.

Data: knowledge/actuarial/dav_2008_t_vs_population_k.csv (rebuild with
      scripts/build_k_table.py)

House style: 300 DPI, gradient blue #4472C4 -> lime #70DD22
- (colour, marker) tuple per series so they are distinguishable without colour

Run (from repo root):
    python plots/selection_factor_plot.py
"""

from __future__ import annotations

import csv
import os

import matplotlib.pyplot as plt

PUBLICATION_STYLE = {
    "figure_dpi": 300,
    "font_size": 11,
    "title_size": 13,
    "label_size": 11,
    "tick_size": 10,
    "figure_width": 8.0,
    "figure_height": 6.0,
}

COLOR_BLUE = "#4472C4"   # primary blue    -> Nichtraucher (the headline series)
COLOR_LIME = "#70DD22"   # secondary lime  -> Raucher
COLOR_GREY = "#444444"   # neutral        -> Aggregat
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")
DATA = os.path.join(os.path.dirname(__file__), "..", "knowledge", "actuarial",
                    "dav_2008_t_vs_population_k.csv")

# Age window: below 18 there is no underwriting case. The upper bound is NOT
# cosmetic -- DAV 2008 T uses insured data only for ages 15-75 ("zentraler
# Altersbereich"); outside that the Richtlinie states the qx "basieren auf
# Bevoelkerungsdaten". Above 75 the ratio is therefore population / population,
# i.e. 1.0 BY CONSTRUCTION, and plotting it would show an artefact as a finding.
AGE_LO, AGE_HI = 18, 75

# Nichtraucher first so it draws as the primary series and heads the legend.
SERIES = [
    ("k_nichtraucher", "Nichtraucher", COLOR_BLUE, "o", "-", 2.1),
    ("k_aggregat", "Aggregat", COLOR_GREY, "s", "-", 1.8),
    ("k_raucher", "Raucher", COLOR_LIME, "^", "--", 1.6),
]


def apply_publication_style(ax) -> None:
    ax.grid(True, alpha=0.3, linestyle="--", linewidth=0.6)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(labelsize=PUBLICATION_STYLE["tick_size"])


def load() -> dict[str, list[tuple[int, float]]]:
    """Unisex rows only; one series per standard class."""
    out: dict[str, list[tuple[int, float]]] = {col: [] for col, *_ in SERIES}
    with open(os.path.normpath(DATA), encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            age = int(row["age"])
            if row["sex"] != "u" or not (AGE_LO <= age <= AGE_HI):
                continue
            for col, *_ in SERIES:
                out[col].append((age, float(row[col])))
    for col in out:
        out[col].sort()
    return out


def fig_selection_factor(output_dir: str, *, with_note: bool = True, show: bool = False) -> None:
    data = load()
    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )
    apply_publication_style(ax)

    # Risikoleben core band - the ages a term policy actually spans.
    ax.axvspan(30, 55, color="#4472C4", alpha=0.07, zorder=0)
    ax.text(42.5, 0.52, "Risikoleben core band", fontsize=8.5, color="#4472C4",
            ha="center", va="center", style="italic")

    ax.axhline(1.0, color="#555", linestyle="--", linewidth=1.0, zorder=1)
    # Right-hand end, below the line: the Raucher curve runs through k=1.0 at the
    # left, so the label cannot sit there. At the right only Aggregat is near the
    # line, and it sits just above it.
    ax.text(AGE_HI - 0.6, 0.96, "population = standard class (k = 1.0)",
            fontsize=8.5, color="#555", style="italic", ha="right", va="top")

    for col, label, colour, marker, ls, lw in SERIES:
        xs = [a for a, _ in data[col]]
        ys = [k for _, k in data[col]]
        core = [k for a, k in data[col] if 30 <= a <= 55]
        ax.plot(xs, ys, color=colour, linewidth=lw, linestyle=ls, zorder=3)
        ax.plot(xs[::5], ys[::5], linestyle="None", marker=marker, markersize=5.5,
                color=colour, markeredgecolor="black", markeredgewidth=0.4,
                label=f"{label}  (mean 30-55: {sum(core) / len(core):.2f})",
                zorder=4)

    # Annotate the NR peak: it is the number a non-smoking applicant is measured
    # against, and the one the memo's parity re-basing turns on.
    peak_age, peak_k = max(data["k_nichtraucher"], key=lambda t: t[1])
    ax.annotate(f"peak {peak_k:.2f} at age {peak_age}",
                xy=(peak_age, peak_k), xytext=(peak_age + 10, peak_k + 0.12),
                fontsize=8.5, color="#1a2f5c",
                arrowprops=dict(arrowstyle="-|>", color="#1a2f5c", lw=1.2))

    ax.set_xlim(AGE_LO, AGE_HI)
    ax.set_ylim(0.4, 2.7)
    ax.set_xlabel("Attained age", fontsize=PUBLICATION_STYLE["label_size"])
    ax.set_ylabel("k  =  q(German population) / q(DAV 2008 T)",
                  fontsize=PUBLICATION_STYLE["label_size"])
    ax.set_title("Re-basing factor by age and standard class, Germany 2001-2004\n"
                 "unisex, DAV 2008 T 2. Ordnung",
                 fontsize=PUBLICATION_STYLE["title_size"], weight="bold", pad=14)
    ax.legend(loc="upper left", frameon=True, fontsize=9.5)

    # Caveat block sits BELOW the axes, not inside them - it has outgrown the
    # plot area, and overlaying it on the curves costs more than the space saves.
    # Figure coords so it is unaffected by data limits; bbox_inches="tight" on
    # save expands the canvas to include it.
    if with_note:
        fig.text(0.5, -0.035,
                 "Individually underwritten term life prices off NICHTRAUCHER or RAUCHER, not the Aggregat: smoking is asked on the health\n"
                 "questionnaire. Wei 2025's parity stratum is non-smoking by construction (smoking is one of its eight risk factors), so NR is\n"
                 "its standard class. Against the Aggregat k is roughly underwriting selection; against NR it is selection PLUS the smoking-mix\n"
                 "difference (1.54 x 1.36 = 2.10 over ages 30-55). Against R it falls below 1.0 - the population has lower mortality than an\n"
                 "insured smoker, which is arithmetic, not negative selection.\n"
                 "Period-matched: both sides 2001-04, DAV 2008 T's own observation window, so no secular-trend component.\n"
                 "A FLOOR, for four reasons. (1) DAV 2008 T is an ULTIMATE table (Schlusstafel, policy year 6+, built to eliminate selection\n"
                 "effects), so a newly underwritten life sits below it and k in early policy years is higher. (2) Its 2. Ordnung carries implicit\n"
                 "margins. (3) Eurostat, validated against Destatis at 2021/23, runs 1.2-1.8% LOW. (4) Selection may have shifted since 2001-04.\n"
                 "The NR and R curves carry one extra assumption: both tables are DERIVED from the Aggregat under an assumed Raucheranteil and\n"
                 "Uebersterblichkeit, not independently observed. Cut at 75: DAV 2008 T uses insured data only for ages 15-75, so beyond that\n"
                 "the ratio is population/population and is 1.0 by construction. Unisex is the ratio of 50/50-blended qx; a real tariff weights\n"
                 "by portfolio composition. Says nothing about the countervailing selection among underwritten PwD (A3, unquantified).",
                 fontsize=7.5, color="#555", style="italic", ha="center", va="top", linespacing=1.35,
                 bbox=dict(boxstyle="round,pad=0.5", facecolor="#fafafa", edgecolor="#bbb", alpha=0.95))

    plt.tight_layout()
    stem = "fig15_selection_factor_k_w_note" if with_note else "fig15_selection_factor_k"
    out = os.path.join(output_dir, f"{stem}.png")
    plt.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight")
    print(f"Saved: {out}")
    if show:
        plt.show()
    plt.close(fig)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Two variants, both from the same code path so they cannot drift apart.
    #   fig15_selection_factor_k.png        -- plain; the DEFAULT, because the figure
    #       is embedded in a memo that supplies the caption.
    #   fig15_selection_factor_k_w_note.png -- caveats printed on the figure, for
    #       when it travels alone (deck, email) with no caption attached.
    fig_selection_factor(OUTPUT_DIR, with_note=False)
    fig_selection_factor(OUTPUT_DIR, with_note=True)
    print(f"\nFigures saved to {OUTPUT_DIR}")
    print("REMINDER: fig15_selection_factor_k.png carries NO caveats on the figure.\n"
          "          Embed it only where the caption is reproduced (see\n"
          "          hr_to_premium_bridge.md §2), or use the _w_note variant instead.")


if __name__ == "__main__":
    main()
