"""Reproduce the exact combinatorial schematic of X_4 and its dual.

The factor diagrams are orthographic projections of a unit octahedron/cube.
The vertical coordinate in the right column is a separate fourth axis;
the displayed diagrams are not a Euclidean embedding of the full 4D sets.
"""
from pathlib import Path
from itertools import product, combinations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(1,2,figsize=(8.5,2.8),dpi=200)
teal='#087d88'; gold='#b07023'; grey='#586574'
# Fixed orthographic viewpoint: two orthogonal unit row vectors in R^3.
p=np.array([[2,-1,0],[3,6,-5]],dtype=float)
p/=np.linalg.norm(p,axis=1)[:,None]

def draw(A,points,origin,color,radius=1.0,neighbor=None):
    zz=(p@points.T).T*radius+np.array(origin)
    for i,j in combinations(range(len(points)),2):
        if neighbor(points[i],points[j]):
            A.plot(*zip(zz[i],zz[j]),color=grey,lw=.9,alpha=.72,zorder=1)
    A.scatter(zz[:,0],zz[:,1],s=28,c=color,edgecolor='white',linewidth=.65,zorder=3)
C=np.concatenate((np.eye(3),-np.eye(3)),axis=0)
Q=np.array(list(product([-1,1],repeat=3)))/np.sqrt(3)
a=ax[0]; a.set_title(r'$X_4$: twelve points',fontweight='bold',pad=8)
for y,sign in [(1.0,'+'),(-.88,'-')]:
    draw(a,C,(-.65,y),teal,.78,lambda x,y: abs(x@y)<1e-8)
    a.text(.52,y,rf'$x_4={sign}1/2$',ha='center',va='center',fontsize=11)
a.annotate('',xy=(-2.0,1.63),xytext=(-2.0,-1.58),arrowprops={'arrowstyle':'->','color':grey,'lw':1.0})
a.text(-2.,1.72,r'$x_4$',ha='center',va='bottom',color=grey)
a.text(-.66,-1.82,r'first block: $\sqrt{3}/2$ times $C_3$',ha='center',fontsize=9)
a.set(xlim=(-2.45,1.8),ylim=(-2,2.05),aspect='equal');a.axis('off')
a=ax[1]; a.set_title(r'$\mathcal{D}(X_4)$: ten points',fontweight='bold',pad=8)
draw(a,Q,(-.72,0),teal,1.25,lambda x,y: np.isclose(np.linalg.norm(x-y),2/np.sqrt(3)))
a.text(-.72,-1.63,r'$Q_3\times\{0\}$',ha='center',fontsize=10)
a.plot([1.13,1.13],[-1.40,1.4],color=grey,lw=.9,zorder=0)
a.scatter([1.13,1.13],[-1.09,1.09],s=42,color=gold,edgecolor='white',linewidth=.6,zorder=3)
a.text(1.37,1.09,r'$e_4$',va='center',color=gold)
a.text(1.37,-1.09,r'$-e_4$',va='center',color=gold)
a.text(1.13,0,'0',va='center',ha='right',color=grey)
a.set(xlim=(-2.38,1.9),ylim=(-2,2.05),aspect='equal');a.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.01,wspace=.02)
fig.savefig(D/'figure-1.pdf',metadata={'Title':'X4 and its dual','Creator':'Matplotlib'})
fig.savefig(D/'figure-1.png',dpi=180)
