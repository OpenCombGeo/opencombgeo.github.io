"""Reproduce the two explanatory constructions in Figure 1."""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from datetime import datetime, timezone

root=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                     "pdf.fonttype":42,"axes.unicode_minus":False})
fig, axes=plt.subplots(1,2,figsize=(8.0,4.0))
blue="#244e70"; orange="#c05e23"; gray="#7d8790"
def xy(deg):
    a=math.radians(deg)
    return math.cos(a),math.sin(a)
def segment(ax,a,b,**kw):
    ax.plot([a[0],b[0]],[a[1],b[1]],**kw)
def base(ax):
    ax.add_patch(Circle((0,0),1,fill=False,lw=1.1,color=gray))
    ax.set_xlim(-1.32,1.32);ax.set_ylim(-1.31,1.24)
    ax.set_aspect("equal");ax.axis("off")
a=axes[0];base(a)
points=[xy(x) for x in (8,55,125,195,245,310)]
for i in range(3):
    segment(a,points[i],points[i+3],color=blue,lw=2.0,zorder=2)
for i,(x,y) in enumerate(points):
    a.scatter([x],[y],s=22,color=blue,zorder=4)
    a.text(1.13*x,1.13*y,f"$p_{i}$",ha="center",va="center",color=blue)
u,v=xy(85),xy(280)
segment(a,u,v,color=orange,lw=2.0,zorder=3)
a.scatter([u[0],v[0]],[u[1],v[1]],color=orange,s=24,zorder=5)
a.text(0,-1.24,"Opposite-index pairing",ha="center",va="center",fontweight="medium")
b=axes[1];base(b)
M=9
for j in range(M):
    u=xy(360*j/M+5)
    v=xy(360*(j+1.5)/M+5)
    segment(b,u,v,color=blue,lw=2.0,zorder=2)
    b.scatter([u[0],v[0]],[u[1],v[1]],s=15,color=blue,zorder=3)
b.text(0,-1.24,"Nine chords, odd cycle",ha="center",va="center",fontweight="medium")
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.07)
epoch=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/"figure-1.pdf",bbox_inches="tight",pad_inches=.05,
            metadata={"CreationDate":epoch,"ModDate":epoch,"Title":"Boundary chords"})
fig.savefig(root/"figure-1.png",dpi=180,bbox_inches="tight",pad_inches=.05,
            metadata={"Software":"OpenCombGeo"})
plt.close(fig)
