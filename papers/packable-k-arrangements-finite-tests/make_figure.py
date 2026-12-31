import os
os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from matplotlib.patches import FancyArrowPatch

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.linewidth": 0.6,
})
colors = ["#2563a6", "#b0443c", "#438963", "#9864ad", "#bd8730"]
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 3.0),
    gridspec_kw={"width_ratios":[1.0,1.17]})
# Four lines y = a x - a^2, directed from left to right.
a = np.array([-.57, -.17, .24, .64])
xx = np.linspace(-1.35, 1.35, 400)
for i, ai in enumerate(a):
    ax.plot(xx, ai * xx - ai**2, lw=1.5, color=colors[i], zorder=2)
    x0, x1 = 1.08, 1.26
    ax.add_patch(FancyArrowPatch((x0,ai*x0-ai**2),(x1,ai*x1-ai**2),
        arrowstyle="-|>", mutation_scale=10, linewidth=1.2,
        color=colors[i], zorder=3))
    ax.text(1.43, ai*1.35-ai**2, str(i+1), color=colors[i],
            va="center", ha="left", fontweight="bold")
for i in range(len(a)):
    for j in range(i+1,len(a)):
        ax.plot(a[i]+a[j],a[i]*a[j], 'o', ms=2.6,
                color="#303030", zorder=4)
ax.set_xlim(-1.44,1.7)
ax.set_ylim(-1.27,.85)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("(a) Four lines, one crossing per pair", fontsize=9.5, pad=2)

# Five radius-one circles, centers on a line, all counterclockwise.
# Each starts at its rightmost point, which is not a crossing.
centers = .30*np.arange(5)
theta = np.linspace(0, 2*np.pi, 700)
for i, c in enumerate(centers):
    bx.plot(c+np.cos(theta),np.sin(theta),lw=1.4,color=colors[i],zorder=2)
    th0, th1 = np.pi/2-.20, np.pi/2-.05
    bx.add_patch(FancyArrowPatch((c+np.cos(th0),np.sin(th0)),
        (c+np.cos(th1),np.sin(th1)),arrowstyle="-|>",
        mutation_scale=9, linewidth=1.1,color=colors[i],zorder=3))
    bx.plot(c+1, 0, 'o', mfc="white", mec=colors[i], mew=.9,
            ms=3.5, zorder=4)
    bx.text(c, -1.12, str(i+1),color=colors[i],fontweight="bold",
            ha="center",va="top")
for i in range(len(centers)):
    for j in range(i+1,len(centers)):
        c1,c2=centers[i],centers[j]
        x=(c1+c2)/2
        y=np.sqrt(1-((c2-c1)/2)**2)
        bx.plot([x,x],[y,-y],'o',ms=2.2,color="#303030",zorder=5)
bx.set_xlim(-1.08,2.29)
bx.set_ylim(-1.38,1.14)
bx.set_aspect("equal")
bx.axis("off")
bx.set_title("(b) Five circles, two crossings per pair",fontsize=9.5,pad=2)
fig.subplots_adjust(left=.015,right=.985,wspace=.10,top=.9,bottom=.07)
dest = Path(__file__).resolve().with_name("figure-1.png")
fig.savefig(dest,dpi=240,bbox_inches="tight",pad_inches=.025)
plt.close(fig)
