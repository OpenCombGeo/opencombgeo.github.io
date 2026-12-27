#!/usr/bin/env python3
"""Recreate the explanatory figure; schematic illustration, not proof input."""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,
                     "pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={"width_ratios":[1.05,1]})
fig.subplots_adjust(left=.03,right=.96,bottom=.22,top=.88,wspace=.31)
teal="#19605e"; grey="#667272"; ink="#222727"
ax.set_title("(a) One shift for all radii",loc="left",fontsize=9.4)
bx.set_title("(b) Points on the unit circle",loc="left",fontsize=9.4)
ax.set_aspect("equal"); ax.axis("off")
for a,cc in [(0.8,grey),(1.6,teal)]:
    R=math.hypot(1,a)
    ts=[i*math.pi/200 for i in range(201)]
    ax.plot([R*math.cos(t) for t in ts],[R*math.sin(t) for t in ts],color=cc,lw=.85)
    ax.scatter([-a,a],[1,1],s=25,color=cc,zorder=3)
ax.plot([-2,2],[1,1],color=ink,lw=.62);ax.plot([0,0],[0,1],color=ink,ls="--",lw=.85)
ax.scatter([0,0],[0,1],s=13,color=ink,zorder=3)
ax.text(-.06,.08,"O",ha="right",va="bottom",fontsize=8)
ax.text(.075,.52,"1",va="center",fontsize=8)
ax.text(.06,1.055,"O′",fontsize=8)
ax.set_xlim(-2.01,2.01);ax.set_ylim(-.12,2.04)
ns=list(range(3,13));rho=[max(1,n-5) for n in ns]
bx.plot(ns,rho,color=teal,lw=1,marker="o",ms=4.2,mfc=teal,label="maximum")
bx.plot(ns,[1]*len(ns),color=grey,ls="--",lw=1,marker="s",ms=3,mfc="white",label="algebraic")
bx.set(xlim=(2.65,12.35),ylim=(.6,7.4),xticks=[3,6,9,12],yticks=[1,3,5,7],xlabel="number of points",ylabel="Ramsey degree")
bx.tick_params(length=2.7,width=.7);bx.grid(axis="y",lw=.45,alpha=.3)
bx.legend(loc="upper left",frameon=False,fontsize=7.4,handlelength=1.6)
fig.savefig(out/"figure-1.pdf",metadata={"Title":"Shell lifting and circular Ramsey degrees","CreationDate":None,"ModDate":None})
fig.savefig(out/"figure-1.png",dpi=230,facecolor="white")
