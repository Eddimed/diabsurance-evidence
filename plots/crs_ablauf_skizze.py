"""
Konzeptskizze zum Ablauf des CGM-Risikoscores (CRS), eigene Zeichnung.

Person mit CGM -> CGM-Daten -> Plattform -> Risikoscore (Ampel) an den Versicherer;
personalisierte Reports gehen an die Person zurueck.

Run from the repository root (requires matplotlib):
    python plots/crs_ablauf_skizze.py
"""
import os
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle, Wedge

BLUE, LIME, DARK = "#4472C4", "#70DD22", "#222222"

fig, ax = plt.subplots(figsize=(11.2, 4.0), dpi=200)
ax.set_xlim(0, 112)
ax.set_ylim(0, 40)
ax.set_aspect("equal")
ax.axis("off")


def arrow(p0, p1, **kw):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=14, color=kw.pop("color", DARK),
                                 lw=kw.pop("lw", 1.6), **kw))


# Versicherer
ax.text(0.5, 19.5, "Versicherer", fontsize=15, va="center", ha="left")
arrow((36, 19.5), (15.5, 19.5))
ax.text(26, 13.5, "CGM-basierter\nRisiko Score", fontsize=11, ha="center", va="center", linespacing=1.3)

# Ampel
ax.add_patch(FancyBboxPatch((22.5, 21.5), 7, 16.5, boxstyle="round,pad=0.4,rounding_size=1.2", fc="#3a3a3a", ec="#1a1a1a"))
for y, c in ((34.6, "#d62828"), (29.8, "#f2c200"), (25.0, "#3aa33a")):
    ax.add_patch(Circle((26, y), 2.0, fc=c, ec="#1a1a1a", lw=0.8))

# Plattform
ax.add_patch(FancyBboxPatch((37, 14), 12, 12, boxstyle="round,pad=0.3,rounding_size=1.8", fc=LIME, ec=BLUE, lw=3))
ax.text(43, 20, "ed", fontsize=30, color=BLUE, weight="bold", ha="center", va="center")
ax.text(43, 10.8, "Plattform", fontsize=9, ha="center", va="center", color="#444")

# Datenfluss
arrow((50.5, 24), (77, 24))
ax.text(63.5, 26.2, "personalisierte Reports", fontsize=11, ha="center", va="bottom")
arrow((77, 17.5), (50.5, 17.5))
ax.text(63.5, 15.2, "CGM-Daten", fontsize=11, ha="center", va="top")

# Smartphone
ax.add_patch(FancyBboxPatch((79.0, 12.5), 6.4, 11.5, boxstyle="round,pad=0.2,rounding_size=1.0", fc=BLUE, ec="none"))
ax.add_patch(Rectangle((80.0, 14.5), 4.4, 7.5, fc="white", ec="none"))
ax.add_patch(Circle((82.2, 13.4), 0.5, fc="white", ec="none"))

# Person (Silhouette)
ax.add_patch(Wedge((98, 3.0), 13, 0, 180, fc=BLUE, ec="none"))
ax.add_patch(Circle((98, 27.0), 5.6, fc=BLUE, ec="none"))
ax.text(95.2, 11.2, "CGM", fontsize=15, color=LIME, weight="bold", ha="center", va="center")
ax.add_patch(Circle((101.3, 11.2), 0.9, fc=LIME, ec="none"))  # Sensor
ax.add_patch(FancyArrowPatch((86.2, 18.2), (91.0, 12.6), arrowstyle="<|-|>", mutation_scale=9, color=LIME, lw=1.4,
                             linestyle=(0, (3, 2))))
ax.text(110.8, 38.6, "Mensch mit gut\neingestelltem Diabetes", fontsize=13, ha="right", va="top", linespacing=1.25)
ax.text(98, 0.3, "CGM: continuous glucose monitoring", fontsize=7.5, ha="center", va="bottom", color="#444")

out = os.path.join(os.path.dirname(__file__), "..", "figures", "crs_ablauf_skizze.png")
fig.savefig(out, bbox_inches="tight", facecolor="white")
print("wrote", os.path.normpath(out))
