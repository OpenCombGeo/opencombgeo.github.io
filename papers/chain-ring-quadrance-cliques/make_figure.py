"""Two exact quadrance graphs on Z/9Z."""
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42,
})

def draw(ax, points, target):
    """Edges are computed directly from the stated quadrance condition."""
    for x, y in combinations(range(9), 2):
        if (x-y)**2 % 9 == target:
            ax.plot([points[x][0], points[y][0]],
                    [points[x][1], points[y][1]], color="#52686c",
                    lw=1.5, zorder=1)
    for i, (x, y) in enumerate(points):
        ax.scatter([x], [y], s=245, color="#e5f1ee",
                   edgecolor="#385d60", linewidth=1.0, zorder=2)
        ax.text(x, y, str(i), ha="center", va="center",
                color="#23363a", zorder=3)
    ax.set_aspect("equal")
    ax.axis("off")

fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.58),
                         gridspec_kw={"width_ratios": [1, 1.13]})
fig.subplots_adjust(left=.025, right=.985, bottom=.08, top=.86, wspace=.16)
cycle = [(math.sin(2*math.pi*j/9), math.cos(2*math.pi*j/9))
         for j in range(9)]
ax = axes[0]
draw(ax, cycle, 1)
ax.set_xlim(-1.25, 1.25)
ax.set_ylim(-1.25, 1.25)
ax.set_title(r"$a=1:\quad\omega=2$", pad=2)
triangles = [None]*9
for r, (cx, cy) in enumerate([(0,.64), (-.70,-.58), (.70,-.58)]):
    for j in range(3):
        angle = math.pi/2+2*math.pi*j/3
        triangles[r+3*j] = (cx+.50*math.cos(angle), cy+.50*math.sin(angle))
ax = axes[1]
draw(ax, triangles, 0)
ax.set_xlim(-1.4, 1.4)
ax.set_ylim(-1.25, 1.43)
ax.set_title(r"$a=0:\quad\omega=3$", pad=2)
fixed = datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(out/"figure-1.pdf", metadata={"CreationDate": fixed, "ModDate": fixed})
fig.savefig(out/"figure-1.png", dpi=180, metadata={"Software":"OpenCombGeo"})
plt.close(fig)
