from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from itertools import combinations
from datetime import datetime, timezone

p=Path(__file__).resolve().parent
teal='#004646'; brick='#9e4d32'; grey='#738185'; ink='#242b2e'
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif',
    'mathtext.fontset':'dejavuserif','axes.titlesize':11})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.2),facecolor='white')
for a in (ax,bx):
    a.set_aspect('equal')
    a.axis('off')
def unit(a): return a/np.linalg.norm(a)
# Two orthographic projections of the same regular tetrahedron.
w=unit(np.array([-.4,1.,.7]))
x=unit(np.cross([0,0,1.],w)); y=np.cross(w,x)
proj=np.stack([x,y],axis=-1)
v=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
V=v@proj
def arrow(ax,a,b,c,lw,shrink=0):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=9,
       linewidth=lw,color=c,shrinkA=shrink,shrinkB=shrink,zorder=2))
for i,j in combinations(range(4),2):
    if (i<2)==(j<2):
        ax.plot(*V[[i,j]].T,color=teal if i<2 else brick,lw=2.2,zorder=3)
    else:
        k,l=(i,j) if i<2 else (j,i)
        arrow(ax,V[l],V[k],grey,1.15,3)
for i,a in enumerate(V):
    ax.scatter(*a,s=33,color=teal if i<2 else brick,zorder=5)
    dx,dy=[(-.25,.12),(-.28,-.2),(.12,-.2),(.1,.12)][i]
    ax.text(*(a+[dx,dy]),f'$v_{{{i+1}}}$',color=teal if i<2 else brick,fontsize=11)
ax.set(xlim=(-1.85,1.85),ylim=(-1.85,1.65))
ax.set_title('(a) Bipartition',loc='left',pad=-1)
U=np.array([(v[i]-v[j])/np.linalg.norm(v[i]-v[j]) for i in [0,1] for j in [2,3]])
m=U.mean(axis=0)
# Reflect the projection horizontally to keep the bundle on the right.
proj2=np.stack([-x,y],axis=-1)
W=U@proj2; M=m@proj2
order=np.argsort(np.arctan2(U[:,2],U[:,1]))
polygon=np.vstack([W[order],W[order[0]]])
bx.plot(*polygon.T,color=grey,lw=1.1,ls='--',zorder=1)
for u in W:
    arrow(bx,(0,0),u,grey,1.4)
    bx.scatter(*u,color=grey,s=21,zorder=4)
arrow(bx,(0,0),M,teal,2.5)
bx.scatter(*M,color=teal,s=33,zorder=5)
bx.scatter(0,0,color=ink,s=24,zorder=5)
bx.text(-.085,-.09,'$0$',color=ink,fontsize=10,ha='right')
bx.annotate('$M$',xy=M,xytext=(1.03,.22),fontsize=12,color=teal,
    arrowprops={'arrowstyle':'-','color':teal,'lw':.8},va='center')
bx.set(xlim=(-.28,1.3),ylim=(-.69,.99))
bx.set_title('(b) Average of unit vectors',loc='left',pad=-1)
bx.text(.66,-.65,r'$\|M\|=1/\sqrt{2}$',color=teal,fontsize=10,ha='center')
fig.subplots_adjust(left=.025,right=.975,top=.89,bottom=.065,wspace=.07)
date=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Balanced cut of a regular tetrahedron','CreationDate':date,'ModDate':date})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Balanced cut of a regular tetrahedron'})
plt.close(fig)
