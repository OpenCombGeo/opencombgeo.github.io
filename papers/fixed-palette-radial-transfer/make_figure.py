#!/usr/bin/env python3
"""Schematic affine-circuit geometry and the exact twelve-height certificate."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
out=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"pdf.fonttype":42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={"width_ratios":[.9,1.1]})
fig.subplots_adjust(left=.035,right=.975,bottom=.15,top=.81,wspace=.31)
teal="#19605e"; grey="#778281"; ink="#222727"
ax.set_title("(a) A nonspherical circuit",loc="left",fontsize=9.6)
bx.set_title("(b) Twelve heights, labeled by three times their value",loc="center",fontsize=8.7)
ax.set_aspect("equal");ax.axis("off");bx.axis("off")
A,B,C,D=(0,0),(2.1,0),(2.82,1.24),(.72,1.24)
ax.add_patch(Polygon([A,B,C,D],fill=False,lw=1.15,edgecolor=ink))
for a,b in [(A,C),(B,D)]:ax.plot([a[0],b[0]],[a[1],b[1]],ls="--",lw=.72,color=grey)
for (x,y),t,dx,dy in [(A,"0",-.13,-.04),(B,"u",.03,-.15),(C,"u + v",.03,.08),(D,"v",-.15,.08)]:
 ax.scatter(x,y,s=23,color=teal,zorder=3);ax.text(x+dx,y+dy,t,fontsize=9.1,color=ink)
ax.set_xlim(-.3,3.55);ax.set_ylim(-.35,1.65)
ax.text(1.38,-.31,r"quadratic defect  $2u\cdot v$",va="top",ha="center",fontsize=8)
for r in range(3):
 y=2-r
 for k in range(3):bx.plot([k,k+1],[y,y],color=grey,lw=.82)
 for k in range(2):
  bx.annotate("",xy=(k+2,y+.045),xytext=(k,y+.045),arrowprops={"arrowstyle":"-","color":grey,"lw":.65,"connectionstyle":"arc3,rad=-0.16"})
 for k in range(4):
  idx=r+3*k
  bx.scatter(k,y,s=192,facecolor="#f5f8f6" if idx not in (0,1,8) else "#d2e7df",edgecolor=teal if idx in (0,1,8) else grey,linewidth=.7,zorder=3)
  bx.text(k,y,str(idx),ha="center",va="center",fontsize=8,zorder=4)
bx.set(xlim=(-.28,3.25),ylim=(-.53,2.56))
bx.text(1.48,-.41,"Highlighted: one of the triple constraints",ha="center",fontsize=7.8)
fig.savefig(out/"figure-1.pdf",metadata={"Title":"Affine circuits and a finite height certificate","CreationDate":None,"ModDate":None})
fig.savefig(out/"figure-1.png",dpi=230,facecolor="white")
