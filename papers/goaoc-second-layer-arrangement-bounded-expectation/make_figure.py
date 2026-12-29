#!/usr/bin/env python3
"""Illustrative figure source for the two incidence lemmas.

This is a schematic drawing, not a computational certificate.
Panel (a) uses the precise affine coordinates specified below.
Panel (b) represents the two bounding semicircles of a lune as parallel
lines in an affine chart with the two common vertices at infinity.
"""
import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

os.environ.setdefault("SOURCE_DATE_EPOCH", "1798502400")
plt.rcParams.update({
    "font.size": 10,
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Serif",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.linewidth": 0.8,
})

OUT = Path(".")
OUT.mkdir(parents=True, exist_ok=True)
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 3.25),
                             gridspec_kw={"width_ratios": [1.12, 1]})
blue = "#35618d"
lightblue = "#e9f2f8"
ochre = "#a86322"
lightgrey = "#edf0f2"

# (a): C is a convex hexagon. The two outer bottom supports intersect at
# w=(0,1.2). Their respective facet midpoints are (-1,2) and (1,2);
# p=(0,2) is their midpoint. v=(0,0), and w=p/(5/3).
P = [(-1.5, 2.4), (-0.5, 1.6), (0.5, 1.6),
     (1.5, 2.4), (1.5, 3.25), (-1.5, 3.25)]
Q = [(0.0, 0.0), (1.5, 2.4), (1.5, 3.25),
     (-1.5, 3.25), (-1.5, 2.4)]
ax.add_patch(Polygon(Q, closed=True, facecolor=lightblue,
                     edgecolor="none", alpha=0.85, zorder=1))
ax.add_patch(Polygon(P, closed=True, facecolor="#c5dced",
                     edgecolor=blue, linewidth=1.4, zorder=2))
ax.plot([-2.05, 2.05], [0, 0], color="#343a40", lw=1.3, zorder=3)
ax.text(-1.92, 0.08, r"$H$", ha="left", va="bottom")
ax.plot([-1.5, -0.5, 0.0, 0.73], [2.4, 1.6, 1.2, 0.616],
        ls="--", color=ochre, lw=1.15, zorder=3)
ax.plot([-0.73, 0.0, 0.5, 1.5], [0.616, 1.2, 1.6, 2.4],
        ls="--", color=ochre, lw=1.15, zorder=3)
ax.plot([-1.5, -0.5], [2.4, 1.6], color=ochre, lw=2, zorder=4)
ax.plot([0.5, 1.5], [1.6, 2.4], color=ochre, lw=2, zorder=4)
ax.plot([-1, 1], [2, 2], color=blue, lw=0.9, ls=":", zorder=4)
ax.plot([0, 0], [0, 2], color="#222222", lw=1.2, zorder=5)
ax.scatter([-1, 1, 0, 0, 0], [2, 2, 2, 1.2, 0],
           c=[blue, blue, "#222222", ochre, "#222222"],
           s=[18, 18, 23, 28, 23], zorder=6)
ax.text(0.0, 2.7, r"$C$", ha="center", va="center", fontsize=12)
ax.text(-1.71, 2.15, r"$E$", color=ochre)
ax.text(1.69, 2.15, r"$F$", color=ochre, ha="right")
ax.text(-1.03, 1.82, r"$p_E$", ha="right", va="top", fontsize=9)
ax.text(1.03, 1.82, r"$p_F$", ha="left", va="top", fontsize=9)
ax.text(0.13, 2.07, r"$p$", ha="left", va="bottom")
ax.text(0.13, 0.94, r"$w$", color=ochre, ha="left", va="top")
ax.text(0.0, -0.14, r"$v$", ha="center", va="top")
ax.set_xlim(-2.18, 2.18)
ax.set_ylim(-0.45, 3.57)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("(a) Two separating supports", fontsize=10, pad=5)

# (b): the closed lune becomes a strip in the affine chart. The horizontal
# ends represent the two directions w and -w, not finite sides of a cell.
left, right = 0.0, 2.3
bottom, top = 0.2, 3.4
l0, l1 = 1.05, 1.4
m0, m1 = 2.15, 2.32
for vertices, col in [
    ([(left, bottom), (right, bottom), (right, l1), (left, l0)],
     "#e9f2f8"),
    ([(left, l0), (right, l1), (right, m1), (left, m0)],
     lightgrey),
    ([(left, m0), (right, m1), (right, top), (left, top)],
     "#f6e8d9"),
]:
    bx.add_patch(Polygon(vertices, closed=True, facecolor=col,
                         edgecolor="none", zorder=1))
bx.plot([left, left], [bottom, top], color=blue, lw=1.7)
bx.plot([right, right], [bottom, top], color=blue, lw=1.7)
bx.plot([left-0.18, right+0.18],
        [l0-0.18*(l1-l0)/(right-left),
         l1+0.18*(l1-l0)/(right-left)], color=ochre, lw=1.5)
bx.plot([left-0.18, right+0.18],
        [m0-0.18*(m1-m0)/(right-left),
         m1+0.18*(m1-m0)/(right-left)], color="#303030", lw=1.5)
bx.text(left-0.15, 1.72, r"$E$", color=blue, ha="right")
bx.text(right+0.15, 1.72, r"$F$", color=blue, ha="left")
bx.text(right+0.25, l1+0.04, r"$L$", color=ochre, ha="left")
bx.text(right+0.25, m1+0.04, r"$M$", ha="left")
for y, label in [(0.70, r"$C_1$"), (1.74, r"$C_2$"), (2.79, r"$C_3$")]:
    bx.text((left+right)/2, y, label, ha="center", va="center",
            fontsize=12)
bx.annotate(r"toward $w$", xy=((left+right)/2, 0.10),
            xytext=((left+right)/2, -0.31), ha="center", va="top",
            arrowprops=dict(arrowstyle="<-", color="#555555", lw=0.9))
bx.annotate(r"toward $-w$", xy=((left+right)/2, 3.48),
            xytext=((left+right)/2, 3.90), ha="center", va="bottom",
            arrowprops=dict(arrowstyle="<-", color="#555555", lw=0.9))
bx.set_xlim(-0.65, 3.06)
bx.set_ylim(-0.58, 4.12)
bx.set_aspect("equal")
bx.axis("off")
bx.set_title("(b) Order inside a lune", fontsize=10, pad=5)

fig.subplots_adjust(left=0.025, right=0.98, bottom=0.04, top=0.91, wspace=0.16)
fig.savefig(OUT / "figure-1.pdf",
            metadata={"Title": "Two incidence lemmas", "Creator": "Matplotlib"})
fig.savefig(OUT / "figure-1.png", dpi=180,
            metadata={"Title": "Two incidence lemmas"})
plt.close(fig)
