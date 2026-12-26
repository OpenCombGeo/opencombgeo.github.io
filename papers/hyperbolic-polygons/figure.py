import os
os.environ.setdefault("MPLCONFIGDIR","/tmp/ocg-e13-mpl")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
import numpy as np
from pathlib import Path
out=Path(__file__).resolve().parent
r=.72
a=2*np.pi*np.arange(5)/5
v=r*np.column_stack((np.cos(a),np.sin(a)))
fig, axes=plt.subplots(1,2,figsize=(7,3.2),layout="constrained")
for ax in axes:
    ax.set(aspect="equal",xlim=(-.88,.88),ylim=(-.88,.88))
    ax.axis("off")
    ax.add_patch(Polygon(v,closed=True,facecolor="none",edgecolor="#263b40",linewidth=1.5))
    ax.scatter(*v.T,s=12,color="#263b40",zorder=4)
ax=axes[0]
p=np.array([-r*np.cos(np.pi/5),0])
ax.add_patch(Circle((0,0),r,fill=False,edgecolor="#879692",linestyle="--",linewidth=1))
ax.plot([p[0],0],[0,0],color="#bd6a38",linewidth=2.2)
ax.plot([0,r],[0,0],color="#176965",linewidth=2.2)
ax.scatter([p[0],0],[0,0],s=12,color="#263b40",zorder=5)
ax.text(0,-.055,"$O$",ha="center",va="top",fontsize=11)
ax.text(r+.035,0,"$v_0$",ha="left",va="center",fontsize=11)
ax.text(p[0]-.035,0,"$p$",ha="right",va="center",fontsize=11)
ax.text(r/2,.055,"$R$",ha="center",va="bottom",fontsize=11,color="#176965")
ax.text(p[0]/2,.055,r"$d(O,p)$",ha="center",va="bottom",fontsize=10,color="#a3582d")
ax=axes[1]
ax.add_patch(Polygon(v[[0,1,3]],closed=True,facecolor="#79b9b1",alpha=.46,edgecolor="#176965",linewidth=1.6))
ax.add_patch(Polygon(v[[3,4,1]],closed=True,facecolor="#e8b990",alpha=.35,edgecolor="#a3582d",linewidth=1.6))
ax.plot(*v[[1,3]].T,color="#263b40",linewidth=2)
for i,(x,y) in enumerate(v):
    ax.text(x*1.14,y*1.14,f"$v_{i}$",ha="center",va="center",fontsize=11)
fig.savefig(out/"radius-rigidity.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(out/"radius-rigidity.svg",metadata={"Date":None})
