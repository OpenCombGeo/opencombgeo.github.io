"""Reproduce the two constructions in the paper (Figure 1)."""
from pathlib import Path
from itertools import combinations, product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.1,2.1))
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
ax=axs[0]
s=np.sqrt(2-np.sqrt(3)); p=np.array([[0,0],[s,0],[0,s]],float)
z=np.full(2,s*(1-1/np.sqrt(3))/2); a=p-z; a/=np.linalg.norm(a,axis=1)[:,None]
h=np.einsum('ij,ij->i',a,p)
T=np.stack([np.linalg.solve(a[[i,j]],h[[i,j]]) for i,j in combinations(range(3),2)])
C=T.mean(0); T=T[np.argsort(np.arctan2(*(T-C)[:,::-1].T))]
square=np.array([[0,0],[s,0],[s,s],[0,s]])
ax.add_patch(Polygon(T,facecolor='#e5f1ee',edgecolor='#2a6a64',linewidth=1.6))
ax.add_patch(Polygon(square,facecolor='#f6eadb',edgecolor='#794824',linewidth=1.05))
for x in p: ax.plot(*np.stack([z,x]).T,color='#985724',linewidth=1.10,linestyle=(0,(3,1.8)))
ax.scatter(*p.T,s=16,color='#653913',zorder=4)
ax.scatter(*square[2],s=15,facecolor='white',edgecolor='#794824',linewidth=.9,zorder=4)
ax.scatter(*z,s=19,color='#132923',zorder=5);ax.text(z[0]+.018,z[1]-.061,'F',color='#132923',size=8,ha='left')
ax.set_xlim(T[:,0].min()-.07,T[:,0].max()+.07);ax.set_ylim(T[:,1].min()-.07,T[:,1].max()+.07)
ax.set_title('(a) Three square contacts',fontsize=8.7,pad=2)
ax=axs[1]
v=np.array([3.,4.,2.15]);v/=np.linalg.norm(v)
r=np.cross(v,[0,0,1.]);r/=np.linalg.norm(r)
u=np.cross(r,v)
coords=np.array(list(product([-1,1],repeat=3))); xy=coords@np.stack([r,u]).T; proj=coords@v
for i,j in combinations(range(8),2):
 if np.count_nonzero(coords[i]!=coords[j])==1:
  ax.plot(*xy[[i,j]].T,color='#8b9996',linewidth=.95,zorder=1)
ix=np.where(coords.prod(axis=1)==1)[0]
for i,j in combinations(ix,2):
 ax.plot(*xy[[i,j]].T,color='#794824',linewidth=1.3,linestyle=(0,(3,1.7)) if proj[i]+proj[j]<-1 else '-',zorder=3)
ax.scatter(*xy.T,s=11,facecolor='white',edgecolor='#7b8784',linewidth=.8,zorder=4)
ax.scatter(*xy[ix].T,s=21,color='#653913',zorder=5)
ax.set_xlim(xy[:,0].min()-.17,xy[:,0].max()+.17);ax.set_ylim(xy[:,1].min()-.17,xy[:,1].max()+.17)
ax.set_title('(b) Four cube contacts',fontsize=8.7,pad=2)
fig.tight_layout(pad=.25,w_pad=1)
for ext in ('pdf','png'): fig.savefig(D/('figure-1.'+ext),bbox_inches='tight',pad_inches=.045,dpi=205,facecolor='white')
