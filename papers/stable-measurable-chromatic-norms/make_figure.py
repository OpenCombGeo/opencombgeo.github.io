"""Exact geometric schematic for an inscribed regular 12-gon."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
theta=np.linspace(0,2*np.pi,400)
n_sides=12
eps=1-np.cos(np.pi/n_sides)
angles=(2*np.pi/n_sides)*(np.arange(n_sides)+.5)
verts=np.column_stack([np.cos(angles),np.sin(angles)])
fig,ax=plt.subplots(figsize=(6.1,3.8))
ax.plot(np.cos(theta),np.sin(theta),color="#555f60",lw=1.1,label="Euclidean disk")
ax.plot((1-eps)*np.cos(theta),(1-eps)*np.sin(theta),color="#90999a",ls="--",lw=1.0,label=r"$(1-\varepsilon)B_2$")
ax.add_patch(Polygon(verts,closed=True,facecolor="#dceee9",alpha=.85,edgecolor="#006b60",lw=1.55,label=r"$K$"))
ax.plot(np.cos(theta),np.sin(theta),color="#555f60",lw=1.1)
ax.plot((1-eps)*np.cos(theta),(1-eps)*np.sin(theta),color="#90999a",ls="--",lw=1.0)
# The facet joining the vertices at angles -pi/12 and pi/12
# has outward normal (1,0) and x-coordinate cos(pi/12).
p=np.array([np.cos(np.pi/n_sides),.73*np.sin(np.pi/n_sides)])
u=p/np.linalg.norm(p)
normal=np.array([1.,0.])
ax.plot([0,p[0]],[0,p[1]],color="#333333",lw=.9)
ax.plot(*p,"o",color="#006b60",ms=4)
ax.annotate("",xy=p+.32*normal,xytext=p,arrowprops=dict(arrowstyle="->",color="#151515",lw=1.3))
ax.annotate("",xy=p+.35*u,xytext=p,arrowprops=dict(arrowstyle="->",color="#006b60",lw=1.3))
ax.text(p[0]+.37,p[1]-.055,r"$n$",fontsize=12,ha="left",va="center")
ax.text(*(p+.40*u+np.array([.005,.028])),r"$u=x/|x|$",fontsize=11,ha="left",va="center")
ax.text(*(p+np.array([-.10,.045])),r"$x$",fontsize=11,ha="right")
ax.text(-.26,-.04,r"$0$",fontsize=10)
ax.plot(0,0,"o",color="#333333",ms=2.8)
ax.set_aspect("equal")
ax.set_xlim(-1.13,1.86)
ax.set_ylim(-1.09,1.09)
ax.axis("off")
ax.legend(loc="lower right",frameon=False,fontsize=9)
fig.tight_layout(pad=.2)
fig.savefig("figure-1.pdf",bbox_inches="tight")
fig.savefig("figure-1.png",bbox_inches="tight",dpi=210)

