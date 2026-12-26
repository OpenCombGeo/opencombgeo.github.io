"""Reproduce the two geometric alternatives schematic."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
import numpy as np
def hull(points):
    pts=sorted(set(map(tuple,points)))
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def chain(pts):
        h=[]
        for x in pts:
            while len(h)>=2 and cross(h[-2],h[-1],x)<=0: h.pop()
            h.append(x)
        return h[:-1]
    return np.array(chain(pts)+chain(pts[::-1]))
out=Path(__file__).resolve().parent
dark="#004646"; green="#548d83"; pale="#dcebe6"; ochre="#b87035"; gray="#547071"
fig,axs=plt.subplots(1,2,figsize=(8,3.8),constrained_layout=True)
ax=axs[0]
# S contains a round unit ball; only local geometric relation is illustrated.
S=np.array([[-1.28,-.43],[-.75,-1.12],[.42,-1.07],[1.28,-.46],[1.26,.55],[.55,1.10],[-.65,1.16],[-1.2,.53]])
delta=.4
ax.add_patch(Polygon(S,closed=True,facecolor="#f5f9f7",edgecolor=dark,lw=1.7))
ax.add_patch(Polygon((1-delta/2)*S,closed=True,facecolor="none",edgecolor=green,lw=1.3,linestyle='--'))
ax.add_patch(Polygon((1-delta)*S,closed=True,facecolor=pale,edgecolor=green,lw=1.4))
px=.25; s=np.array([px,.24]); end=s+np.array([0,.16])
ax.plot([px,px],[-1.27,1.24],color=gray,lw=.9,ls=':')
for yy in np.arange(-1.02,1.3,.4):
    ax.plot(px,yy,'.',c=gray,ms=4)
ax.scatter(*s,c=dark,s=24,zorder=5);ax.scatter(*end,c=ochre,s=26,zorder=5)
ax.annotate("",xy=end,xytext=s,arrowprops=dict(arrowstyle='->',color=ochre,lw=1.7))
ax.annotate(r"$s$",s,xytext=(-.04,.17),fontsize=12,color=dark)
ax.annotate(r"$\leq \delta/2$",end,xytext=(.39,.42),fontsize=10,color=ochre)
ax.annotate("",xy=(.93,.44),xytext=(.93,.04),arrowprops=dict(arrowstyle='<->',color=gray,lw=1.25))
ax.text(1.02,.24,r"$v$",color=gray,fontsize=11,va='center')
ax.annotate("",xy=(1.34,-1.27),xytext=(-1.36,-1.27),arrowprops=dict(arrowstyle='->',color=gray,lw=1.0))
ax.plot(px,-1.27,'o',c=dark,ms=4)
ax.text(-1.32,-1.45,r"$v^\perp$",fontsize=11,color=gray)
ax.text(-1.24,.98,r"$S$",fontsize=12,color=dark)
ax.text(-.65,-.27,r"$(1-\delta)S$",fontsize=10,color=dark)
ax.set(xlim=(-1.43,1.50),ylim=(-1.52,1.27),aspect='equal');ax.axis('off')
ax.set_title("Short lattice direction",fontsize=12,color=dark,weight='bold')
ax=axs[1]
K=np.array([[-.72,-.38],[.13,-.65],[.74,-.31],[.82,.33],[.22,.62],[-.50,.52]])
L=np.array([[-.35,-.32],[.27,-.32],[.48,.05],[.16,.41],[-.39,.28]])
points=np.array([k+l for k in K for l in L]);S=hull(points)
eta=.25
ax.add_patch(Polygon(S,closed=True,facecolor="#f5f9f7",edgecolor=dark,lw=1.7))
ax.add_patch(Polygon((1+eta)*K,closed=True,facecolor=pale,edgecolor=green,lw=1.4,linestyle='--'))
ax.add_patch(Polygon(K,closed=True,facecolor="#b2d2c8",edgecolor=dark,lw=1.3))
ax.add_patch(Polygon(L,closed=True,fill=False,edgecolor=ochre,lw=1.25))
ax.add_patch(Circle((0,0),.24,fill=False,lw=1.3,edgecolor=ochre,ls=':'))
ax.annotate("",xy=(.24,0),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=ochre,lw=1.4))
ax.text(.105,.05,r"$r$",color=ochre,fontsize=11)
ax.text(-.60,-.28,r"$K$",color=dark,fontsize=12)
ax.text(.15,.80,r"$(1+\eta)K$",color=green,fontsize=10)
ax.text(-.38,.36,r"$L$",color=ochre,fontsize=11)
ax.text(-1.05,.86,r"$K+L$",color=dark,fontsize=12)
ax.set(xlim=(-1.45,1.45),ylim=(-1.35,1.15),aspect='equal');ax.axis('off')
ax.set_title("Positive inradius",fontsize=12,color=dark,weight='bold')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
