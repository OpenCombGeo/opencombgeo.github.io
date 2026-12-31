"""Illustrate the coarse wheel and the subdivision of one labeled face."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 3.2))
dark, accent, grid = "#253240", "#117b84", "#a9bec1"
theta = np.pi/2 - np.arange(5)*2*np.pi/5
x, y = np.cos(theta), np.sin(theta)
for i in range(5):
    j = (i+1) % 5
    ax.plot([x[i], x[j]], [y[i], y[j]], c=dark, lw=1.3)
    ax.plot([0, x[i]], [0, y[i]], c=dark, lw=1.3)
cycle = np.array([[0,0],[x[0],y[0]],[x[1],y[1]],[x[2],y[2]],[0,0]])
ax.plot(*cycle.T, c=accent, lw=3, solid_capstyle="round")
ax.scatter(x, y, color=dark, s=18, zorder=3)
ax.scatter([0],[0], color=accent, s=24, zorder=4)
for i in range(5):
    ax.text(1.16*x[i], 1.16*y[i], f"$x_{i}$", ha="center", va="center", fontsize=12)
ax.text(-0.06, -0.02, "$o$", ha="right", va="top", fontsize=12)
ax.set_title("Coarse wheel", fontsize=12, pad=12)
for i in range(6):
    bx.plot([i,i],[0,5], color=grid, lw=.85)
    bx.plot([0,5],[i,i], color=grid, lw=.85)
bx.plot([0,0,5,5,0],[0,5,5,0,0], c=accent, lw=2.7)
bx.scatter([0,0,5,5],[0,5,5,0], c=accent, s=24, zorder=3)
for xx, yy, label, ha, va in [(-.15,-.18,"$o$","right","top"),(-.15,5.18,"$x_0$","right","bottom"),(5.15,5.18,"$x_1$","left","bottom"),(5.15,-.18,"$x_2$","left","top")]:
    bx.text(xx, yy, label, ha=ha, va=va, fontsize=12)
bx.set_title("One projective face", fontsize=12, pad=12)
for a, lim in [(ax,(-1.35,1.35)),(bx,(-.7,5.7))]:
    a.set_aspect("equal")
    a.set_xlim(*lim)
    a.set_ylim(*lim)
    a.axis("off")
fig.subplots_adjust(wspace=.2, left=.03, right=.97, top=.88, bottom=.08)
fig.savefig(out/"figure-1.pdf", metadata={"Title":"Wheel map and square subdivision"})
fig.savefig(out/"figure-1.png", dpi=210)
