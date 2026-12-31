#!/usr/bin/env python3
"""Illustration and an exact finite check for the Cartesian-grid coloring."""
from datetime import datetime, timezone
from itertools import product
from math import comb
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
from matplotlib import colors as mcolors

B, R = 2, 4
M = B**R

def color(x, y):
    """Integer encoding of Faure-row coloring in F_2^4, poles 0 and 1."""
    coords = [(x % M, 0), (y % M, 1)]
    vector = [0]*R
    for z,a in coords:
        for j in range(R):
            digit = (z//(B**j)) % B
            for n in range(j, R):
                vector[n] = (vector[n]+digit*comb(n,j)*a**(n-j)) % B
    return sum(c*B**n for n,c in enumerate(vector))

# Exact check: every aligned box of exponent sum >= r in a period
# has every color with the correct multiplicity.
for e1,e2 in product(range(R+1),repeat=2):
    if e1+e2 < R:
        continue
    a,b = B**e1,B**e2
    for x0,y0 in product(range(0,M,a),range(0,M,b)):
        counts = [0]*M
        for x,y in product(range(x0,x0+a),range(y0,y0+b)):
            counts[color(x,y)]+=1
        assert counts == [B**(e1+e2-R)]*M
print("All aligned boxes in the illustrated period pass exact multiplicity.")

# Fixed colors with distinct shades and explicit hexadecimal cell labels.
palette = ["#F2C14E","#F78154","#E75480","#BF7AD5",
           "#A7C957","#519872","#4ECDC4","#6AAED6",
           "#5668A8","#A991D4","#F4A261","#E76F51",
           "#C1D3FE","#B8B8AA","#8FC9A3","#E8D0A9"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
                     "pdf.fonttype":42,"svg.hashsalt":"grid-coloring-2026"})
fig, (ax, bx) = plt.subplots(1,2,figsize=(10.5,5.1),
                             gridspec_kw={"width_ratios":[1.10,1]})
for x,y in product(range(M),repeat=2):
    c=color(x,y)
    rgb=mcolors.to_rgb(palette[c])
    luminance=sum(q*w for q,w in zip(rgb,[.2126,.7152,.0722]))
    ax.add_patch(Rectangle((x-.46,y-.46),.92,.92,facecolor=palette[c],
                           edgecolor="none"))
    ax.text(x,y,format(c,"X"),ha="center",va="center",fontsize=5.1,
            color="white" if luminance<.48 else "#15202a")
# Three nonoverlapping aligned rectangles, all of size 16.
for x0,y0,w,h in [(0,0,4,4),(8,0,8,2),(4,8,2,8)]:
    ax.add_patch(Rectangle((x0-.5,y0-.5),w,h,fill=False,
                           linewidth=2.1,edgecolor="#17202a"))
ax.set(xlim=(-.6,15.6),ylim=(-.6,15.6),aspect="equal",
       title="(a) All 16 colors in each outlined box")
ax.set_xticks([0,4,8,12,15]); ax.set_yticks([0,4,8,12,15])
ax.tick_params(length=0,labelsize=8)
for spine in ax.spines.values(): spine.set_visible(False)

# An integer grid and a ball centered at (8,8), radius 6.
# The large coordinate box has integer side intervals [2,14].
# The smaller intervals [5,11] come from floor-shrinking by d=2.
center=(8,8)
for x,y in product(range(17),repeat=2):
    inside=(x-8)**2+(y-8)**2 <= 36
    inner=5<=x<=11 and 5<=y<=11
    if inner: assert inside
    bx.scatter([x],[y],s=13 if inside else 6,
               c="#187D72" if inner else ("#537FB5" if inside else "#B8C2CB"),
               edgecolors="none",zorder=3)
bx.add_patch(Rectangle((1.5,1.5),13,13,facecolor="#CBD4E4",alpha=.22,
                       edgecolor="none",zorder=0))
bx.add_patch(Rectangle((1.5,1.5),13,13,fill=False,
                       linestyle="--",linewidth=1.3,edgecolor="#6D7B8A",zorder=2))
# Draw the convex range itself at its true Euclidean radius.
bx.add_patch(Circle(center,6,fill=False,linewidth=1.7,
                    edgecolor="#385E92",zorder=4))
bx.add_patch(Rectangle((4.5,4.5),7,7,facecolor="#78C7B4",
                       edgecolor="#187D72",linewidth=1.8,alpha=.32,zorder=1))
bx.scatter([8],[8],c="#17202A",s=27,edgecolors="white",linewidth=.4,zorder=5)
bx.annotate("inner box",xy=(11.5,10),xytext=(15.4,12.5),
            ha="right",va="bottom",fontsize=8,color="#176A60",
            arrowprops=dict(arrowstyle="-",color="#176A60",lw=.8))
bx.set(xlim=(-.6,16.6),ylim=(-.6,16.6),aspect="equal",
       title="(b) A large box inside a ball trace")
bx.set_xticks([0,4,8,12,16]); bx.set_yticks([0,4,8,12,16])
bx.tick_params(length=0,labelsize=8)
for spine in bx.spines.values(): spine.set_visible(False)
fig.tight_layout(pad=1.15,w_pad=1.6)
fig.savefig(Path(__file__).with_name("figure-1.png"),dpi=220,metadata={"Software":"OpenCombGeo"})
plt.close(fig)
