"""Meridian sections of the two extremizers (Python 3, Matplotlib, NumPy)."""
from pathlib import Path
import tempfile
import os
from datetime import datetime, timezone
cache = tempfile.TemporaryDirectory()
os.environ["MPLCONFIGDIR"] = cache.name
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
from math import sqrt

root = Path(__file__).resolve().parent
plt.rcParams.update({"pdf.fonttype":42,"font.family":"DejaVu Sans","font.size":11})
ink, edge, sea, fill, amber = "#172f40","#657789","#006B70","#b6e4dd","#ae4313"
fig, axes = plt.subplots(1,2,figsize=(8.4,3.55))
for ax,p,R in zip(axes,[1.1,0.8],[2.1,1.21]):
    c=sqrt((p*p+R*R)/2-1)
    q=(R*R-p*p)/(4*c)
    T=sqrt(1-q*q)
    # Shade vertical chords of the unit disk, clipped to the shell.
    x=np.unique(np.r_[np.linspace(c-1,c+1,4801),c-q,c+q,p])
    y0=np.sqrt(np.maximum(0,p*p-x*x))
    y1=np.sqrt(np.maximum(0,np.minimum(R*R-x*x,1-(x-c)**2)))
    for s in [-1,1]:
        ax.fill_between(x,s*y0,s*y1,where=y1>=y0,color=fill,lw=0)
    for radius in (p,R):
        ax.add_patch(Circle((0,0),radius,fill=False,color=edge,lw=1.15))
    ax.add_patch(Circle((c,0),1,fill=False,color=sea,lw=1.55))
    lo,hi=c-1.42,c+1.27
    ax.plot([lo,hi],[0,0],lw=.7,color=edge)
    ax.plot([lo,c+q],[T,T],color=edge,lw=.9,ls=(0,(4,3)))
    ax.text(lo+(.035 if c>q else .20),T+.05,"$T$",color=ink)
    ax.plot([c-q,c+q],[T,-T],lw=1.15,color=ink)
    ax.scatter([0,c,c-q,c+q],[0,0,T,-T],color=ink,s=[14,16,19,19],zorder=4)
    ax.text(0,-.085,"$O$",va="top",ha="center",color=ink)
    ax.text(c+.05,.045,"$c$",va="bottom",ha="left",color=ink)
    for t in (0.27,(T+min(1,p))/2):
        a,b,h=sqrt(max(0,p*p-t*t)),sqrt(R*R-t*t),sqrt(1-t*t)
        for u,v in [(-b,-a),(a,b)]:
            l,r=max(c-h,u),min(c+h,v)
            if r>l: ax.plot([l,r],[t,t],color=amber,lw=3.0,solid_capstyle="butt")
    ax.set_xlim(lo,hi);ax.set_ylim(-1.09,1.095)
    ax.set_aspect("equal");ax.axis("off")
    title = r"$c>q$" if c>q else r"$c<q$"
    ax.set_title(title+"     "+fr"$p={p},\ R={R}$",color=ink,pad=8,fontsize=11.4)
fig.subplots_adjust(left=.015,right=.985,wspace=.10,bottom=.02,top=.886)
stamp=datetime(2027,1,2,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={"Title":"Extremal shell intersections","Creator":"OpenCombGeo","CreationDate":stamp,"ModDate":stamp})
fig.savefig(root/'figure-1.png',dpi=180,metadata={"Software":"OpenCombGeo"})
