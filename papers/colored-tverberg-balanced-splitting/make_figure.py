#!/usr/bin/env python3
"""Illustration of the balanced splitting recursion; no theorem computation."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

out = Path(__file__).resolve().parent
out.mkdir(exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Sans","pdf.fonttype":42,"font.size":9})
fig, ax = plt.subplots(figsize=(8.0,4.0))
ax.set_xlim(-0.65,4.65); ax.set_ylim(-0.30,3.55); ax.axis("off")
colors = ["#397bad","#dd8a38","#44916f"]
# Each leaf j has exactly one marked label, in color j modulo 3.
# Internal nodes represent the corresponding subset of the leaf labels.
nodes = {
    "root": (2,3.02,[0,1,2,3,4]),
    "left": (.5,2.14,[0,1]),
    "right": (3,2.14,[2,3,4]),
    "rleaf": (2,1.14,[2]),
    "rr": (3.5,1.14,[3,4]),
    "l0": (0,.16,[0]), "l1": (1,.16,[1]),
    "l3": (3,.16,[3]), "l4": (4,.16,[4]),
}
edges=[("root","left"),("root","right"),
       ("left","l0"),("left","l1"),
       ("right","rleaf"),("right","rr"),
       ("rr","l3"),("rr","l4")]
for a,b in edges:
    x,y,_=nodes[a]; u,v,_=nodes[b]
    ax.plot([x,u],[y-.29,v+.29],color="#a4acb5",lw=1.1,zorder=1)
for key,(x,y,labels) in nodes.items():
    m=len(labels); step=.14; width=max(.52,m*step+.26)
    ax.add_patch(FancyBboxPatch((x-width/2,y-.25),width,.50,
       boxstyle="round,pad=0.025,rounding_size=0.06",facecolor="white",
       edgecolor="#c5ccd3",linewidth=.9,zorder=2))
    for i,c in enumerate(colors):
        for k,j in enumerate(labels):
            xx=x+(k-(m-1)/2)*step
            yy=y+(.15-i*.15)
            ax.add_patch(Circle((xx,yy),.052,facecolor=c,
               edgecolor="#1f252b" if i==j%3 else "none",
               linewidth=1.7 if i==j%3 else 0,zorder=3))
    if m>1:
        ax.text(x+width/2+.065,y,f"m = {m}",ha="left",va="center",color="#354353",fontsize=8)
for i,(c,t) in enumerate(zip(colors,["Color 1","Color 2","Color 3"])):
    x=.15+.95*i
    ax.add_patch(Circle((x,3.45),.045,facecolor=c,edgecolor="none"))
    ax.text(x+.075,3.45,t,va="center",ha="left",fontsize=8)
ax.add_patch(Circle((3.13,3.45),.050,facecolor="white",edgecolor="#1f252b",lw=1.6))
ax.text(3.21,3.45,"in heavy range",va="center",ha="left",fontsize=8)
fig.savefig(out/"figure-1.png",dpi=220,bbox_inches="tight",pad_inches=.05)
plt.close(fig)
