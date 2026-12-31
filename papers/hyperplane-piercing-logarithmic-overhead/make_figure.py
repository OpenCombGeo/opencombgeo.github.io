#!/usr/bin/env python3
"""Illustrate a capacity-one reserve transfer; not a computational proof."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

HERE = Path(__file__).resolve().parent
BLUE = "#316a91"
GOLD = "#b97c19"
GREEN = "#317c67"
DARK = "#253247"
GRAY = "#6b7787"

fig, ax = plt.subplots(figsize=(8.8, 3.25))
fig.patch.set_facecolor("white")
ax.set_xlim(0, 10.6)
ax.set_ylim(0, 4)
ax.set_aspect("equal")
ax.axis("off")

def node(x, y, label, color, radius=.27):
    ax.add_patch(Circle((x, y), radius, facecolor="white", edgecolor=color,
                        linewidth=1.9, zorder=4))
    ax.text(x, y, label, ha="center", va="center", color=DARK,
            fontsize=12, weight="bold", zorder=5)

def heading(x, text):
    ax.text(x, 3.66, text, ha="center", va="center", fontsize=10.6,
            color=DARK, weight="bold")

def arrow(x1, y1, x2, y2, color=GRAY, style="-|>", rad=0, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style,
                 mutation_scale=11, linewidth=1.6, color=color,
                 connectionstyle=f"arc3,rad={rad}", linestyle=ls,
                 zorder=2))

# Phase 1, create two capacity-one reserve families.
heading(1.75, "1. Create a reserve")
node(1.75, 2.9, "3", BLUE)
node(.90, 1.65, "1", GOLD)
node(2.60, 1.65, "1", GOLD)
arrow(1.60, 2.69, 1.03, 1.90, BLUE)
arrow(1.90, 2.69, 2.47, 1.90, BLUE)
ax.text(.9, 1.15, "retained", fontsize=9.6, ha="center", color=GOLD)
ax.text(2.60, 1.15, "transfer", fontsize=9.6, ha="center", color=GOLD)

# Phase 2, union of labelled families, not union of their objects.
heading(5.15, "2. Merge before bisection")
node(4.10, 2.90, "4", GREEN)
node(5.15, 1.65, "5", GREEN)
arrow(4.23, 2.67, 5.02, 1.92, GREEN)
arrow(2.87, 1.65, 4.86, 1.65, GOLD, ls="--")
ax.text(3.83, 1.31, "+1 capacity", ha="center", fontsize=9.5, color=GOLD)
ax.text(5.15, .95, "odd capacity", ha="center", fontsize=9.5, color=GREEN)

# Phase 3, same odd-capacity bisection lemma.
heading(8.7, "3. Bisect")
node(8.7, 2.9, "5", GREEN)
node(7.85, 1.65, "2", GREEN)
node(9.55, 1.65, "2", GREEN)
arrow(5.40, 1.82, 8.44, 2.81, GREEN, style="-|>", rad=-.14)
arrow(8.55, 2.69, 7.98, 1.90, GREEN)
arrow(8.85, 2.69, 9.42, 1.90, GREEN)
ax.text(8.7, 1.05, "two child families", ha="center", fontsize=9.5, color=GREEN)

ax.text(5.30, .30, "The total assigned capacity decreases by one in each bisection.",
        fontsize=10, color=DARK, ha="center", va="center")
fig.subplots_adjust(left=.015, right=.985, bottom=.02, top=.98)
fig.savefig(HERE / "figure-1.pdf", bbox_inches="tight", pad_inches=.08,
            metadata={"CreationDate": None, "ModDate": None})
fig.savefig(HERE / "figure-1.png", dpi=210, bbox_inches="tight", pad_inches=.08,
            metadata={"Software": "OpenCombGeo"})
plt.close(fig)
