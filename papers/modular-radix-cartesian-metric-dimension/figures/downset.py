#!/usr/bin/env python3
"""Deterministic schematic of the six coordinate weights for H."""
import os
os.environ.setdefault("MPLBACKEND", "Agg")
from itertools import combinations
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

matplotlib.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "svg.hashsalt": "ocg-modular-radix-H20",
    "pdf.fonttype": 42,
})
here = Path(__file__).resolve().parent
a = (5,3,11,19,7,10)
missing = {(1,4),(2,3)}
# Arrange the missing pairs as nonadjacent chords for easy reading.
order = (0,1,2,5,4,3)
xy = {}
for k,i in enumerate(order):
    t = math.pi/2 - k*math.pi/3
    xy[i] = (math.cos(t),math.sin(t))
fig, ax = plt.subplots(figsize=(7.4,3.55))
ax.set_aspect("equal")
ax.axis("off")
for i,j in combinations(range(6),2):
    x,y=xy[i]; X,Y=xy[j]
    if (i,j) in missing:
        ax.plot([x,X],[y,Y],color="#bd744a",lw=1.5,ls=(0,(4,3)),zorder=1)
    else:
        ax.plot([x,X],[y,Y],color="#4d8391",lw=1.0,alpha=.72,zorder=1)
for i,(x,y) in xy.items():
    ax.scatter([x],[y],s=410,c="#e4f1f0",edgecolors="#417b87",lw=1.5,zorder=3)
    ax.text(x,y,str(i),ha="center",va="center",fontsize=11,weight="bold",zorder=4)
    ax.text(1.47*x,1.36*y,rf"$a_{i}={a[i]}$",ha="center",va="center",color="#213e46",fontsize=11)
ax.set_xlim(-3.1,3.1)
ax.set_ylim(-1.6,1.55)
ax.text(-2.95,.95,"20 vertices",fontsize=12,weight="bold",color="#213e46")
ax.text(-2.95,.69,"1 empty set\n6 singletons\n13 pairs",ha="left",va="top",linespacing=1.5)
ax.plot([1.75,2.03],[-.56,-.56],color="#4d8391",lw=1.5)
ax.text(2.1,-.56,"allowed",va="center",fontsize=9)
ax.plot([1.75,2.03],[-.81,-.81],color="#bd744a",lw=1.5,ls=(0,(4,3)))
ax.text(2.1,-.81,"omitted",va="center",fontsize=9)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(here/"downset.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(here/"downset.svg",metadata={"Date":None})
fig.savefig(here/"downset.png",dpi=180)
plt.close(fig)
