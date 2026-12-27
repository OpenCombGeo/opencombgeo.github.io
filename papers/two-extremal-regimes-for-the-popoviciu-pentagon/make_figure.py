"""Draw the two explicit examples in paper.tex; numerical drawing only."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

here = Path(__file__).resolve().parent
a = np.arange(5) * 2*np.pi/5 + np.pi/2
examples = [(np.c_[np.cos(a),np.sin(a)], 10, "Regular pentagon", r"$k=10$"),
            (np.array([(250,-75),(200,0),(0,200),(-1,61),(0,0)],float), 27/5, "Rational pentagon", r"$k=27/5$")]
fig, axes = plt.subplots(1,2,figsize=(7.1,2.95))
for ax, (p,k,title,par) in zip(axes,examples):
    points = np.c_[p,np.ones(5)]
    q = (np.roll(p,-1,axis=0)+k*np.roll(p,-2,axis=0))/(1+k)
    lines = np.cross(points, np.c_[q,np.ones(5)])
    h = np.cross(lines,np.roll(lines,-1,axis=0)); inside=h[:,:2]/h[:,2:].copy()
    ax.add_patch(Polygon(p,closed=True,facecolor="#fbfaf6",edgecolor="#263b3b",lw=1.35,zorder=1))
    ax.add_patch(Polygon(inside,closed=True,facecolor="#79ab9e",edgecolor="#246758",lw=1.15,zorder=3))
    for v,w in zip(p,q):
        ax.plot([v[0],w[0]],[v[1],w[1]],color="#506663",lw=.8,zorder=2)
    ax.scatter(*p.T,s=10,color="#263b3b",zorder=4)
    if k==10:
        off=[(0,7),(-8,2),(-5,-8),(5,-8),(8,2)]
    else:
        off=[(6,-6),(7,3),(-1,8),(-8,3),(-7,-6)]
    for v, name, xy in zip(p,"ABCDE",off):
        ax.annotate(name,tuple(v),xytext=xy,textcoords="offset points",ha="center",va="center",fontsize=8,fontfamily="serif")
    ax.set_aspect("equal",adjustable="box");ax.autoscale_view();ax.margins(.13)
    ax.set_title(title+"  "+par,fontsize=10,color="#253c3c",fontfamily="serif",pad=4)
    ax.axis("off")
fig.subplots_adjust(left=.035,right=.965,top=.89,bottom=.045,wspace=.19)
fig.savefig(here/"figure-1.pdf",bbox_inches="tight",pad_inches=.05)
fig.savefig(here/"figure-1.png",dpi=200,bbox_inches="tight",pad_inches=.05)

