#!/usr/bin/env python3
"""Schematic of the two rational comparisons (not the whole anchor graph)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.size": 10, "pdf.fonttype": 42, "svg.fonttype": "none",
                     "svg.hashsalt": "annulus-1d-comparison"})
fig, axs = plt.subplots(2, 1, figsize=(7.1, 4.12))
edge = "#176c5e"
non = "#b24b36"
neutral = "#34465d"

def mesh(ax, positions, y, color, dashed=False):
    ax.plot(positions, [y]*len(positions), color=color, linewidth=1.6,
            linestyle="--" if dashed else "-", zorder=2)
    ax.scatter(positions, [y]*len(positions), color=color, s=22, zorder=4)
def end_guides(ax, length):
    for p in (0,length):
        ax.axvline(p,color="#b7bcc6",lw=0.8,ls=":",zorder=0)
def final(ax, xmax):
    ax.set_xlim(-0.15,xmax+0.15)
    ax.set_ylim(-0.49,1.28)
    ax.axis("off")

# x=2, b=3/2; k=3,l=2, alpha=1/4.
a=axs[0]
end_guides(a,3.25)
mesh(a,[0,1,2,3],.90,edge)
mesh(a,[3,3.25],.90,non,True)
mesh(a,[0,1.625,3.25],.20,edge)
a.text(0,1.05,"Three unit edges and a positive final gap",color=neutral)
a.text(0,-.02,"Two edges of length 13/8",color=neutral)
a.text(3.2,0.55,r"$y>3/2$",ha="right",color=neutral,weight="bold")
final(a,3.25)

# x=2, b=5/2; k=5,l=2, d=9/10, h=3/2.
a=axs[1]
end_guides(a,4.5)
mesh(a,[j*.9 for j in range(6)],.90,non,True)
mesh(a,[0,2.25,4.5],.20,non,True)
# Show one auxiliary edge per mesh only; others analogous.
for y in (.90,.20):
    a.annotate("",xy=(1.5,y-0.16),xytext=(0,y-0.16),
        arrowprops={"arrowstyle":"|-|,widthA=0.30,widthB=0.30","color":edge,"lw":1.8})
a.text(0,1.05,"Five short nonedges",color=neutral)
a.text(0,-.325,"Two long nonedges; auxiliary edge length 3/2",color=neutral)
a.text(4.5,0.55,r"$y<5/2$",ha="right",color=neutral,weight="bold")
final(a,4.5)
fig.subplots_adjust(left=.07,right=.95,top=.98,bottom=.07,hspace=.22)
out=Path(__file__).resolve().parent
fig.savefig(out/"figure-1.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(out/"figure-1.svg",metadata={"Date":None})
fig.savefig(out/"figure-1.png",dpi=180)
