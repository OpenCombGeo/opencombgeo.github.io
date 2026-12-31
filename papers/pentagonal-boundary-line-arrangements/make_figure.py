"""Generate the three-stage convex-polygon schematic (not a certificate)."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parent
BLUE = "#2364a4"
RED = "#b13e2d"
# Clockwise pentagon with blue sides 0->1->2->3 and two red sides.
v = [(0.25,0.65),(0.5,2.1),(2.0,2.6),(3.2,1.35),(2.0,0.15)]
def mix(a,b,t):
    return tuple((1-t)*x+t*y for x,y in zip(a,b))
a = mix(v[0],v[1],0.77)
b = mix(v[1],v[2],0.23)
h = [v[0],a,b,v[2],v[3],v[4]]
p = mix(h[0],h[1],0.56)
q = mix(h[3],h[4],0.54)
fig,axes=plt.subplots(1,3,figsize=(10,3.55))
def side(ax,x,y,color,**kw):
    ax.plot([x[0],y[0]],[x[1],y[1]],color=color,lw=2.6,
            solid_capstyle="round",**kw)
def draw(ax,vs,nb):
    ax.add_patch(Polygon(vs,closed=True,facecolor="#f2f4f6",edgecolor="none"))
    for j in range(len(vs)):
        side(ax,vs[j],vs[(j+1)%len(vs)],BLUE if j<nb else RED)
    ax.set_xlim(-0.02,3.42);ax.set_ylim(-0.10,2.83)
    ax.set_aspect("equal");ax.axis("off")
draw(axes[0],v,3)
axes[0].set_title("(a) Boundary pentagon",fontsize=13)
draw(axes[1],h,4)
axes[1].plot([a[0],v[1][0],b[0]],[a[1],v[1][1],b[1]],color="#97a6b0",ls="--",lw=1.3)
axes[1].set_title("(b) Truncate corner",fontsize=13)
draw(axes[2],h,4)
side(axes[2],p,q,RED)
axes[2].set_title("(c) Insert chord",fontsize=13)
fig.legend([plt.Line2D([0],[0],color=BLUE,lw=2.6),plt.Line2D([0],[0],color=RED,lw=2.6)],
           ["Blue polygon sides","Red lines"],loc="lower center",ncol=2,frameon=False,fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.15,wspace=.10)
fig.savefig(ROOT/"figure-1.png",dpi=180,metadata={"Software":"Matplotlib"})
date=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(ROOT/"figure-1.pdf",metadata={"CreationDate":date,"ModDate":date})
