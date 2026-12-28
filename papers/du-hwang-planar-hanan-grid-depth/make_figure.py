"""Illustrate a three-branch full tree; the picture is schematic, not an optimality certificate."""
from pathlib import Path
from datetime import datetime,timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(6,4.0),layout='constrained')
q=np.array([0.,0.])
terms=[];colors=['#225d79','#267568','#936422']
def u(t):return np.array([math.cos(t),math.sin(t)])
def edge(a,b,color,lw=2.):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=color,lw=lw,solid_capstyle='round',zorder=2)
def joint(v,ms=4.5):
    ax.plot(*v,'o',color='#303030',ms=ms,zorder=3)
for j,color in enumerate(colors):
    # Three branch clusters. Two successive splits on each branch.
    t=2*math.pi*j/3+math.pi/2
    a=q+1.05*u(t)
    b=a+.40*u(t-math.pi/3);c=a+.47*u(t+math.pi/3)
    d=c+.22*u(t);e=c+.24*u(t+2*math.pi/3)
    for x,y in [(q,a),(a,b),(a,c),(c,d),(c,e)]:edge(x,y,color)
    joint(a);joint(c)
    terms += [(b,j),(d,j),(e,j)]
    label_positions=[(.63,1.58),(-1.43,-1.23),(1.43,-1.23)]
    ax.text(*label_positions[j],f'branch {j+1}',ha='center',va='center',fontsize=11,color=color)
for index,(v,j) in enumerate(terms):
    if index in (0,4):
        ax.plot(*v,'o',ms=7,mec='#a82e30',mfc='#e9a1a1',mew=1.3,zorder=5)
    else:
        ax.plot(*v,'o',ms=5.8,mec=colors[j],mfc='white',mew=1.5,zorder=4)
joint(q,6)
ax.text(0,-.23,'$v$',fontsize=14,ha='center')
ax.set_aspect('equal')
ax.axis('off')
ax.set_xlim(-2.0,2.0);ax.set_ylim(-1.5,2.1)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
