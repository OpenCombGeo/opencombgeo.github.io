"""Illustrate the exact 14-direction cover using certified sufficient arc widths."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from check_fourteen import directions, radii
root=Path(__file__).parent
n=500
# Illustrative cell-center sampling; the accompanying checker covers all phases
# rigorously, including boundaries.
x=(np.arange(n)+0.5)/n
xx,yy=np.meshgrid(x,x)
def dist(a,b):return np.abs((a-b+0.5)%1-0.5)
plots=[np.zeros_like(xx,dtype=int) for _ in range(3)]
for i,j,c,A,B,d in directions:
 r,s=radii[A,B]
 dcap=dist(yy,d/30)<.25
 plots[i]+=(dcap & (dist(xx,c/2520)<r/2520))
 plots[j]+=(dcap & (dist(xx,(c+1260)/2520)<s/2520))
assert all(z.min()>=1 for z in plots)
fig,axs=plt.subplots(1,3,figsize=(8.5,3.55),sharey=True,constrained_layout=True)
colors=['#f9f9f6','#cee5e0','#61aea1','#2c706d','#133f48','#863d29']
boundaries=np.arange(.5, max(z.max() for z in plots)+1.5)
cmap=ListedColormap(colors[1:]);norm=BoundaryNorm(boundaries,cmap.N)
for k,(ax,z) in enumerate(zip(axs,plots)):
 img=ax.imshow(z,origin='lower',extent=(0,1,0,1),cmap=cmap,norm=norm,interpolation='nearest')
 ax.set_title(rf'$C_{k}\times\partial D$',fontsize=14)
 ax.set_xticks([0,.5,1]);ax.set_yticks([0,.5,1]);ax.tick_params(labelsize=9)
 ax.set_xlabel('First phase')
axs[0].set_ylabel('Disc phase')
fig.suptitle('A fourteen-direction illumination of the three product tori',fontsize=15,color='#23343b')
cb=fig.colorbar(img,ax=axs,shrink=.8,ticks=list(range(1,max(z.max() for z in plots)+1)),pad=.03)
cb.set_label('Sufficient arcs covering a phase pair',fontsize=9);cb.ax.tick_params(labelsize=8)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
