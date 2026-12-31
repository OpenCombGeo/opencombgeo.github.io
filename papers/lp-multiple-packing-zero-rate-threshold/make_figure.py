#!/usr/bin/env python3
"""Deterministic schematic, not data from a packing computation."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "pdf.fonttype": 42, "svg.fonttype": "path",
    "svg.hashsalt": "ocg-lp-threshold-compression-v1",
})
out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(8, 2.45))
ax.set_xlim(0, 15.0)
ax.set_ylim(0, 4.65)
ax.axis("off")
blue = "#27658f"
rust = "#a85c27"
light = "#f4f7fa"
heavy = "#f5dfc8"
ink = "#203345"

# These are conceptual coordinate rows. The heavy values share the
# same rounding intervals; no claim that these rows form a code is made.
raw = [[1.8, 8.3, -1.6, -7.3],
       [-0.8, 8.7, 1.4, -7.9],
       [2.4, 8.1, 0.6, -7.1]]
rounded = [[1, 0, -1, 0], [0, 0, 1, 0], [2, 0, 0, 0]]
def matrix(x, y, rows, highlight, width=0.82):
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            fc = heavy if j in highlight else light
            edge = rust if j in highlight else blue
            ax.add_patch(Rectangle((x+j*width, y-i*0.68), width, 0.68,
                                   facecolor=fc, edgecolor=edge, linewidth=0.7))
            ax.text(x+(j+0.5)*width, y-i*0.68+0.34, str(val), ha="center",
                    va="center", color=ink, fontsize=8.5)

matrix(0.25, 2.8, raw, {1,3})
matrix(5.9, 2.8, rounded, {1,3})
matrix(11.45, 2.15, [["z1", 8, "z3", -7]], {1,3})
ax.text(1.89, 4.05, "Original coordinates", ha="center", color=ink, weight="bold")
ax.text(7.54, 4.05, "Compressed words", ha="center", color=ink, weight="bold")
ax.text(13.09, 4.05, "Restored center", ha="center", color=ink, weight="bold")
for x1, x2 in [(3.68,5.63),(9.34,11.16)]:
    ax.add_patch(FancyArrowPatch((x1,2.7),(x2,2.7), arrowstyle="-|>",
              mutation_scale=11, linewidth=1.1,color=blue))
ax.text(4.65, 3.17, "round / zero", ha="center", color=blue, fontsize=8)
ax.text(10.27, 3.17, "extract / lift", ha="center", color=blue, fontsize=8)
ax.text(1.89, 0.84, "common label: +8, -7", ha="center", color=rust)
ax.text(7.54, 0.84, "exceptional coordinates = 0", ha="center", color=rust)
ax.text(13.09, 0.84, "restore the label", ha="center", color=rust)
ax.text(7.5, 0.14, "Illustration with mesh width 1 and cutoff 4; not a computed packing.",
        ha="center", color="#45515a", fontsize=8)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(out/"figure-1.pdf", metadata={"CreationDate":None,"ModDate":None})

fig.savefig(out/"figure-1.png", dpi=180, metadata={"Software":"OpenCombGeo"})
plt.close(fig)
