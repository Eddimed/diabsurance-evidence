"""
Bebu 2023 DCCT/EDIC complication-association matrix (Figure 14).

Visualizes Table 3 (adjusted models) of Bebu et al., Diabetes Care
2023;46(2):361-368 as a DIRECTED association-matrix heatmap:

  rows    = prior complication (predictor, time-varying covariate)
  columns = subsequent outcome at risk (incl. all-cause death)
  cells   = adjusted hazard ratio (age, T1D duration, mean updated HbA1c)

Note: these are DIRECTED hazard ratios, not
Pearson-style correlations. The matrix is asymmetric (e.g. eGFR<60 -> CVD
2.09 but CVD -> eGFR<60 1.59) and the diagonal is undefined. It is
therefore labelled an "association matrix of hazard ratios", NOT a
"correlation matrix". * marks p < 0.05; diagonal and death-as-predictor
cells are N/A.

Supports evidence/bebu_2023_diabetescare_analysis.md and the
complication-status guardrail in evidence_brief_mortality.md.

House style: 300 DPI, gradient anchored on the blue #4472C4
- Sequential white(HR=1) -> blue(high) log-scaled colour; * = significant

Run (from repo root):
    python plots/bebu_complication_matrix.py
"""

from __future__ import annotations

import os

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, LogNorm

# =============================================================================
# CONFIG (house style: 300 DPI, 8x6 in, blue #4472C4)
# =============================================================================

PUBLICATION_STYLE = {
    "figure_dpi": 300,
    "font_size": 11,
    "title_size": 13,
    "label_size": 11,
    "tick_size": 10,
    "figure_width": 8.0,
    "figure_height": 6.0,
}

COLOR_BLUE = "#4472C4"   # primary blue
COLOR_DEEP = "#1a2f5c"   # deep navy for the highest HRs
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

# =============================================================================
# DATA -- Bebu 2023, Table 3, ADJUSTED models (age, duration, mean updated HbA1c)
# Each entry: (HR, significant at p < 0.05). None = not estimable (diagonal /
# death-as-predictor). Checked against the full text
# (consulted, not redistributed; see evidence/bebu_2023_diabetescare_analysis.md).
# =============================================================================

PREDICTORS = ["PDR", "CSME", "eGFR<60", "Amputation", "CVD"]           # rows
OUTCOMES = ["PDR", "CSME", "eGFR<60", "Amputation", "CVD", "Death"]     # cols

# M[predictor][outcome] = (adjusted HR, p<0.05?)
M = {
    "PDR":        {"PDR": None,        "CSME": (1.88, True),  "eGFR<60": (1.41, True),  "Amputation": (1.10, False), "CVD": (1.43, True),  "Death": (1.03, False)},
    "CSME":       {"PDR": (3.94, True),"CSME": None,          "eGFR<60": (1.49, True),  "Amputation": (1.52, False), "CVD": (1.35, True),  "Death": (1.25, False)},
    "eGFR<60":    {"PDR": (1.48, False),"CSME": (1.02, False),"eGFR<60": None,          "Amputation": (1.26, False), "CVD": (2.09, True),  "Death": (3.40, True)},
    "Amputation": {"PDR": (1.89, False),"CSME": (2.06, False),"eGFR<60": (1.74, False), "Amputation": None,          "CVD": (1.83, False), "Death": (2.97, True)},
    "CVD":        {"PDR": (1.00, False),"CSME": (0.93, False),"eGFR<60": (1.59, True),  "Amputation": (1.49, False), "CVD": None,          "Death": (1.95, True)},
}


def build_arrays():
    n_rows, n_cols = len(PREDICTORS), len(OUTCOMES)
    hr = np.full((n_rows, n_cols), np.nan)
    sig = np.zeros((n_rows, n_cols), dtype=bool)
    for i, p in enumerate(PREDICTORS):
        for j, o in enumerate(OUTCOMES):
            cell = M[p][o]
            if cell is not None:
                hr[i, j], sig[i, j] = cell[0], cell[1]
    return hr, sig


def make_figure():
    hr, sig = build_arrays()
    n_rows, n_cols = hr.shape

    cmap = LinearSegmentedColormap.from_list(
        "hr_blue", ["#ffffff", COLOR_BLUE, COLOR_DEEP]
    )
    cmap.set_bad("#EDEDED")  # NaN (diagonal / not estimable)
    norm = LogNorm(vmin=0.9, vmax=4.0)

    fig, ax = plt.subplots(
        figsize=(PUBLICATION_STYLE["figure_width"], PUBLICATION_STYLE["figure_height"]),
        dpi=PUBLICATION_STYLE["figure_dpi"],
    )

    im = ax.imshow(hr, cmap=cmap, norm=norm, aspect="auto")

    # ticks / labels
    ax.set_xticks(np.arange(n_cols))
    ax.set_yticks(np.arange(n_rows))
    ax.set_xticklabels(OUTCOMES, fontsize=PUBLICATION_STYLE["tick_size"])
    ax.set_yticklabels(PREDICTORS, fontsize=PUBLICATION_STYLE["tick_size"])
    ax.set_xlabel("Subsequent outcome (at risk)", fontsize=PUBLICATION_STYLE["label_size"])
    ax.set_ylabel("Prior complication (predictor)", fontsize=PUBLICATION_STYLE["label_size"])
    ax.tick_params(axis="x", length=0)
    ax.tick_params(axis="y", length=0)

    # gridlines between cells
    ax.set_xticks(np.arange(-0.5, n_cols, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, n_rows, 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)

    # visual separator: the Death column is the terminal outcome
    ax.axvline(x=n_cols - 1.5, color="#333333", linewidth=1.4)

    # annotate cells
    for i in range(n_rows):
        for j in range(n_cols):
            v = hr[i, j]
            if np.isnan(v):
                ax.text(j, i, "n/a", ha="center", va="center",
                        fontsize=8, color="#999999")
                continue
            label = f"{v:.2f}" + ("*" if sig[i, j] else "")
            # dark cells -> white text; light cells -> dark; NS -> muted
            dark_cell = v >= 1.9
            if sig[i, j]:
                color = "white" if dark_cell else "#1a1a1a"
                weight = "bold"
            else:
                color = "#dddddd" if dark_cell else "#8a8a8a"
                weight = "normal"
            ax.text(j, i, label, ha="center", va="center",
                    fontsize=9.5, color=color, fontweight=weight)

    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03,
                        ticks=[0.9, 1.0, 1.5, 2.0, 3.0, 4.0])
    cbar.ax.set_yticklabels(["0.9", "1.0", "1.5", "2.0", "3.0", "4.0"],
                            fontsize=PUBLICATION_STYLE["tick_size"] - 1)
    cbar.set_label("Adjusted hazard ratio (log scale); 1.0 = no association",
                   fontsize=PUBLICATION_STYLE["label_size"] - 1)
    cbar.outline.set_visible(False)

    ax.set_title(
        "Directed complication→outcome association matrix in T1D\n"
        "DCCT/EDIC ~30 y (Bebu et al., Diabetes Care 2023, Table 3)",
        fontsize=PUBLICATION_STYLE["title_size"], pad=12,
    )

    fig.text(
        0.5, -0.02,
        "Adjusted HR of the column outcome given the row complication (Cox PH, prior complication as "
        "time-varying covariate;\nadjusted for age, T1D duration, mean updated HbA1c). "
        "* p < 0.05.  Cells are directed (row→column) and asymmetric — an\n"
        "association matrix of hazard ratios, NOT a symmetric correlation matrix. "
        "Renal / amputation / CVD carry mortality; retinopathy does not.",
        ha="center", va="top", fontsize=7.3, color="#555555",
    )

    fig.text(
        0.5, -0.115,
        "Abbreviations: PDR, proliferative diabetic retinopathy; CSME, clinically significant macular edema; "
        "eGFR<60, estimated\nglomerular filtration rate <60 mL/min/1.73 m² (on ≥1 occasion) or ESRD; "
        "CVD, cardiovascular disease; HR, hazard ratio; ESRD, end-stage renal disease.",
        ha="center", va="top", fontsize=6.8, color="#777777",
    )

    fig.tight_layout(rect=(0, 0.04, 1, 1))

    out = os.path.join(OUTPUT_DIR, "fig14_bebu_complication_association_matrix.png")
    fig.savefig(out, dpi=PUBLICATION_STYLE["figure_dpi"], bbox_inches="tight",
                facecolor="white")
    plt.close(fig)
    print(f"wrote {out}")


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    make_figure()
