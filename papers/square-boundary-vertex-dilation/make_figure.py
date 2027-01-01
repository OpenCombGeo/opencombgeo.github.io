"""Drawing of the two opposite-edge separators and a finite sample of the corner fans."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,axes=plt.subplots(1,2,figsize=(8.6,4.4))
fig.subplots_adjust(left=.005,right=.995,bottom=.01,top=.99,wspace=.02)
ink='#142f4b'; teal='#007670'; sky='#4281bb'; rust='#BD4816'
def line(a,b,c=ink,w=1.3,**kw):
    ax.plot(*zip(a,b),color=c,lw=w,solid_capstyle='round',**kw)
def mark(p,label=None,ox=0,oy=0,c=ink):
    ax.scatter(*p,s=22,color=c,zorder=6)
    if label:
        ax.text(p[0]+ox,p[1]+oy,'$'+label+'$',fontsize=14,ha='center',va='center',color=c)
for ax in axes:
    ax.set(xlim=(-1.31,1.31),ylim=(-1.27,1.27),aspect='equal')
    ax.axis('off')
    ax.add_patch(Polygon([(-1,1),(1,1),(1,-1),(-1,-1)],closed=True,facecolor='none',edgecolor=ink,lw=1.5,zorder=4))
ax=axes[0]
T1,B1,T2,B2,L,R,P,Q=(-.28,1),(-.16,-1),(.22,1),(.34,-1),(-1,-.18),(1,.2),(-1,.16),(1,-.08)
ax.add_patch(Polygon([T1,B1,B2,T2],facecolor='#d6efeb'))
for i,(t,b,a,s) in enumerate(((T1,B1,L,-1),(T2,B2,R,1)),1):
    line(t,b,teal,2.2);line(t,a,sky);line(b,a,sky)
    mark(t,'T_'+str(i),0,.136,teal);mark(b,'B_'+str(i),0,-.136,teal)
    mark(a,('L' if i==1 else 'R')+'_0',s*.14)
line(P,Q,rust,1.4,ls=(0,(4,2)))
mark(P,'P',-.14,0,rust);mark(Q,'Q',.14,0,rust)
ax=axes[1]
for v in (-1,1):
    pole=(0,v)
    for s in (-1,1):
        a=(s,v*2/3)
        for j in range(1,6):line(pole,(s,v*j/9),sky,.95)
        for j in range(1,7):line(a,(s*j/7,v),teal,1.05)
        line(pole,a,rust,1.5);line(pole,(s,0),ink,1.9)
        mark(a,None,c=rust)
    mark(pole,'T' if v==1 else 'B',0,.136*v);mark((v,0))
line((0,1),(0,-1),ink,1.9)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=200)
