from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Rectangle
import numpy as np
p=Path(__file__).resolve().parent
# Example arbitrary graph, a five-cycle; columns are star encodings.
n=5
edges={(i,(i+1)%n) if i<(i+1)%n else ((i+1)%n,i) for i in range(n)}
r=np.array([[1 if v==j else 0 if tuple(sorted((v,j))) in edges else -1 for j in range(n)] for v in range(n)])
theta=np.pi/2+2*np.pi*np.arange(n)/n
xy=np.c_[np.cos(theta),np.sin(theta)]
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'width_ratios':[1,1.14]})
for i in range(n):
 for j in range(i+1,n):
  edge=(i,j) in edges
  a.plot(xy[[i,j],0],xy[[i,j],1],color='#2a607e' if edge else '#d09463',lw=1.6 if edge else 1.25,ls='-' if edge else '--',zorder=1)
a.scatter(xy[:,0],xy[:,1],s=340,c='#f7f9fa',edgecolor='#2a607e',linewidth=1.2,zorder=3)
for i,(x,y) in enumerate(xy): a.text(x,y,str(i+1),ha='center',va='center',fontsize=10,zorder=4)
a.set(xlim=(-1.27,1.27),ylim=(-1.24,1.28),aspect='equal'); a.axis('off');a.set_title('Solid edges; dashed nonedges',fontsize=10)
cmap=ListedColormap(['#f8dcc4','#f8f8f8','#c2e0d9'])
b.imshow(r,cmap=cmap,norm=BoundaryNorm([-1.5,-.5,.5,1.5],3),aspect='equal')
for v in range(n):
 for j in range(n):
  b.text(j,v,{1:'+1',0:'0',-1:'−1'}[r[v,j]],ha='center',va='center',fontsize=10,color='#264c49' if r[v,j]==1 else '#784627' if r[v,j]==-1 else '#777')
b.set_xticks(range(n),[f'$p_{j+1}$' for j in range(n)])
b.set_yticks(range(n),[str(v+1) for v in range(n)])
b.set_xticks(np.arange(-.5,n,1),minor=True);b.set_yticks(np.arange(-.5,n,1),minor=True);b.grid(which='minor',color='white',linewidth=1.5)
b.tick_params(which='both',length=0);b.set_title('Ternary prime assignments',fontsize=10)
b.set_ylabel('Vertex',fontsize=9)
for spine in b.spines.values(): spine.set_visible(False)
fig.tight_layout(pad=.6)
for ext in ('pdf','png'): fig.savefig(p/f'figure-1.{ext}',dpi=190 if ext=='png' else None,bbox_inches='tight',pad_inches=.05)
