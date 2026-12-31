#!/usr/bin/env python3
"""Schematic of the wheel and the one-hub coordinate restriction."""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "svg.hashsalt": "ocg-jp-wheel-20261231",
    "pdf.fonttype": 42,
})
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch

here = Path(__file__).resolve().parent
teal, orange, ink = "#187c80", "#c46b32", "#29383f"
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 2.45),
                             gridspec_kw={"width_ratios": [1.0, 1.65]})
fig.subplots_adjust(left=.035, right=.985, bottom=.08, top=.92, wspace=.23)
ax.set_aspect("equal")
ax.axis("off")
rim = [(math.cos(math.pi/2 - j*math.pi/3),
        math.sin(math.pi/2 - j*math.pi/3)) for j in range(6)]
for j, (x, y) in enumerate(rim):
    xx, yy = rim[(j+1) % 6]
    ax.plot([x, xx], [y, yy], lw=1.5, color=ink, zorder=1)
    ax.plot([0, x], [0, y], lw=1.1, color="#a6b0b4", zorder=1)
    ax.add_patch(Circle((x, y), .15, facecolor=teal if j % 2 == 0 else "white",
                        edgecolor=teal if j % 2 == 0 else orange,
                        linewidth=1.7, zorder=3))
    ax.text(x, y, str(j), ha="center", va="center",
            color="white" if j % 2 == 0 else orange, fontsize=9, zorder=4)
ax.add_patch(Circle((0, 0), .15, facecolor=ink, edgecolor=ink, zorder=3))
ax.text(0, 0, "h", color="white", ha="center", va="center", fontsize=9,zorder=4)
ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.22, 1.22)

bx.axis("off")
bx.set_xlim(0, 6.2); bx.set_ylim(0, 3.35)
bx.text(0.1, 3.12, "Coordinate tuples retained in $G_k$",
        fontsize=10.4, weight="bold", color=ink)

def cell(x, y, label, hub=False):
    fc = "#dbeeed" if not hub else ink
    ec = teal if not hub else ink
    bx.add_patch(FancyBboxPatch((x, y), .47, .43,
        boxstyle="round,pad=0.04,rounding_size=0.055",
        facecolor=fc, edgecolor=ec, linewidth=1.15))
    bx.text(x+.235, y+.215, label, ha="center", va="center",
            fontsize=9, color="white" if hub else ink)

for row, y, hubpos, count in [(0, 2.12, -1, r"core: $6^k$"),
                              (1, 1.09, 2, r"auxiliary: $k6^{k-1}$")]:
    for j in range(5):
        x=.12+j*.62
        cell(x,y,"h" if j==hubpos else "rim",j==hubpos)
    bx.text(3.30,y+.21,r"$\cdots$",va="center",fontsize=12,color=ink)
    bx.text(3.83,y+.21,count,va="center",fontsize=10,color=ink)
bx.text(.12,.32,r"$q_k=6^k+k6^{k-1}$; at most one hub coordinate.",
        color=ink,fontsize=10)
for ext in ("pdf", "svg", "png"):
    meta = {"Creator":"OpenCombGeo"} if ext=="pdf" else (
        {"Creator":"OpenCombGeo", "Date":None} if ext=="svg" else {"Software":"OpenCombGeo"})
    if ext=="pdf":
        meta.update({"CreationDate":None,"ModDate":None})
    fig.savefig(here / f"wheel.{ext}", dpi=180, metadata=meta)
plt.close(fig)