from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

root = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "pdf.fonttype": 42,
    "axes.unicode_minus": False,
})
q = np.array([[-1.85,-0.38],[-0.72,-1.23],[0.83,-1.03],
              [1.78,0.12],[0.88,1.31],[-0.74,1.18]])
c = np.mean(q, axis=0)
# Alternate companions just outside or well inside the original hull.
inside = [False, True, False, True, False, True]
y = np.array([c+(0.66 if flag else 1.24)*(p-c)
              for p,flag in zip(q,inside)])
# Remove the vertices whose companions are inside; retain the others.
# A small equal fraction of each incident edge is clipped.
clipped = []
u = .23
for i,p in enumerate(q):
    if inside[i]:
        clipped.extend([(1-u)*p+u*q[(i-1)%len(q)],
                        (1-u)*p+u*q[(i+1)%len(q)]])
    else:
        clipped.append(p)
clipped = np.asarray(clipped)
# The schematic illustrates exact membership of each marked pair.
def point_in_polygon(p,vertices):
    e=np.roll(vertices,-1,axis=0)-vertices
    g=p-vertices
    cross=e[:,0]*g[:,1]-e[:,1]*g[:,0]
    return np.all(cross>=-1e-10) or np.all(cross<=1e-10)
assert all(point_in_polygon(p,clipped) != point_in_polygon(v,clipped)
           for p,v in zip(q,y))

fig, ax = plt.subplots(figsize=(6.3,4.0),dpi=160)
ax.add_patch(Polygon(clipped, closed=True, facecolor="#c5e0ed",
                     edgecolor="#27769b", linewidth=1.65, zorder=1))
ax.add_patch(Polygon(q, closed=True, fill=False, edgecolor="#555b60",
                     linestyle=(0,(4,3)), linewidth=1.1,zorder=2))
for i,(p,v) in enumerate(zip(q,y),1):
    ax.plot([p[0],v[0]],[p[1],v[1]],linestyle=(0,(2,2)),
            color="#707070",linewidth=.9,zorder=3)
    ax.scatter(*p,s=34,marker="s",c="#17476a",zorder=4)
    ax.scatter(*v,s=31,marker="o",facecolors="white",edgecolors="#272727",
               linewidth=1.15,zorder=4)
    direction=(p-c)/np.linalg.norm(p-c)
    # Vertices and companions get opposing tangential label offsets;
    # all labels are distinct and avoid the short dashed segments.
    tangent=np.array([-direction[1],direction[0]])
    a=p+0.12*tangent
    b=v-0.12*tangent
    ax.text(*a,rf"$q_{i}$",ha="left" if tangent[0]>=0 else "right",
            va="bottom" if tangent[1]>=0 else "top",fontsize=10,color="#17476a")
    ax.text(*b,rf"$y_{i}$",ha="right" if tangent[0]>=0 else "left",
            va="top" if tangent[1]>=0 else "bottom",fontsize=10,color="#272727")
ax.text(c[0]+.10,c[1]+.05,r"$C_A$",ha="center",va="center",fontsize=13,color="#225b79")
ax.set_aspect("equal",adjustable="box")
ax.set_xlim(-2.65,2.52)
ax.set_ylim(-1.85,1.91)
ax.axis("off")
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(root/"figure-1.pdf",metadata={"Title":"Simultaneous convex-query refinement"},bbox_inches="tight",pad_inches=.05)
fig.savefig(root/"figure-1.png",dpi=180,bbox_inches="tight",pad_inches=.05)
plt.close(fig)
