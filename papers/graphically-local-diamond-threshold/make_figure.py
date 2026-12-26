from pathlib import Path
from fractions import Fraction
from heapq import heappop, heappush
from math import sqrt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parent
(base/'figures').mkdir(exist_ok=True)

# Exact checks of the combinatorial and metric data for small depths.
def instance(h):
    active=[(0,1)]
    weights={(0,1):Fraction(1)}
    next_vertex=2
    for j in range(h):
        L=Fraction(1,2**j)
        new=[]
        for a,b in active:
            c,d=next_vertex,next_vertex+1
            next_vertex+=2
            for u,v in [(a,c),(b,c),(a,d),(b,d)]:
                e=tuple(sorted((u,v)))
                weights[e]=L/2
                new.append(e)
            weights[(c,d)]=L
        active=new
    return next_vertex,weights,active

def distances(n,weights):
    adj=[[] for _ in range(n)]
    for (u,v),w in weights.items():
        adj[u].append((v,w))
        adj[v].append((u,w))
    out=[]
    for a in range(n):
        d=[None]*n
        d[a]=Fraction(0)
        q=[(Fraction(0),a)]
        while q:
            du,u=heappop(q)
            if d[u]!=du:
                continue
            for v,w in adj[u]:
                nd=du+w
                if d[v] is None or nd<d[v]:
                    d[v]=nd
                    heappush(q,(nd,v))
        out.append(d)
    return out

for h in (1,2,3):
    n,w,active=instance(h)
    assert n==2*(4**h+2)//3
    assert len(active)==4**h
    assert len(w)==1+5*(4**h-1)//3
    full=distances(n,w)
    assert all(full[u][v]==z for (u,v),z in w.items())
    leaves=distances(n,{e:w[e] for e in active})
    assert leaves==full

# Schematic of one expansion, with j=2 for the example on the right.
navy='#314863'
rust='#A35F2D'
ink='#26313D'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),layout='constrained')
def gadget(ax,xa,ya,title,old_label,new_label,side_label,points):
    xy={'u':(-xa,0),'v':(xa,0),'x':(0,ya),'y':(0,-ya)}
    for a,b in [('u','x'),('x','v'),('v','y'),('y','u')]:
        ax.plot([xy[a][0],xy[b][0]],[xy[a][1],xy[b][1]],color=navy,lw=2.1,zorder=1)
    ax.plot([-xa,xa],[0,0],color=ink,ls=(0,(4,2)),lw=1.5,zorder=1)
    ax.plot([0,0],[-ya,ya],color=rust,ls=(0,(3,2)),lw=1.7,zorder=1)
    dx=.085
    for k,(x,y) in xy.items():
        ax.scatter([x],[y],s=22,c=ink,zorder=3)
        if k=='u':
            ax.text(x-dx,y,points[k],ha='right',va='center',fontsize=11)
        elif k=='v':
            ax.text(x+dx,y,points[k],ha='left',va='center',fontsize=11)
        elif k=='x':
            ax.text(x,y+.075,points[k],ha='center',va='bottom',fontsize=11)
        else:
            ax.text(x,y-.075,points[k],ha='center',va='top',fontsize=11)
    ax.text(-.5*xa,-.10*ya,old_label,ha='center',va='top',fontsize=10,color=ink,
            bbox=dict(boxstyle='square,pad=.08',fc='white',ec='none'))
    ax.text(.05,.4*ya,new_label,ha='left',va='center',fontsize=10,color=rust,
            bbox=dict(boxstyle='square,pad=.08',fc='white',ec='none'))
    ax.text(.54*xa,.55*ya+.07,side_label,ha='left',va='bottom',fontsize=10,color=navy)
    ax.set_title(title,fontsize=10.4,pad=3.0)
    ax.set_aspect('equal')
    ax.set_xlim(-1.35,1.35)
    ax.set_ylim(-.94,.94)
    ax.axis('off')
gadget(axs[0],.82,.58,'Selected distances',r'$L$',r'$L$',r'$L/2$',
       {'u':r'$u$','v':r'$v$','x':r'$x$','y':r'$y$'})
gadget(axs[1],sqrt(3)/2,.5,'Euclidean realization, $j=2$',
       r'$\sqrt{3}L$',r'$L$',r'$L$',
       {'u':r'$f(u)$','v':r'$f(v)$','x':r'$f(x)$','y':r'$f(y)$'})
fig.savefig(base/'figures'/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(base/'figure-1.png',dpi=180,facecolor='white')
plt.close(fig)
