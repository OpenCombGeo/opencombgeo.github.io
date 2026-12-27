"""Draw the three finite quotient graphs (schematic planar drawings only)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':11})
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,3,figsize=(8.5,3.0))
col='#276a63'; alternate='#c37b40'; node='#334040'
def draw(ax,coords,edges,other=()):
    for i,j in edges:
        ax.plot(*np.array([coords[i],coords[j]]).T,color=col,lw=1.5,zorder=1)
    for i,j in other:
        ax.plot(*np.array([coords[i],coords[j]]).T,color=alternate,lw=1.8,zorder=2)
    a=np.array(coords)
    ax.scatter(a[:,0],a[:,1],s=28,c=node,edgecolors='white',linewidths=.55,zorder=5)
    ax.set_aspect('equal')
    ax.set_xlim(-1.22,1.22);ax.set_ylim(-1.18,1.18)
    ax.axis('off')
def regular(n,r=1,angle=np.pi/2):
    return [(r*np.cos(angle+2*np.pi*i/n),r*np.sin(angle+2*np.pi*i/n)) for i in range(n)]
# K_{3,3}: place alternating vertices around a hexagon.
coords=regular(6)
draw(axs[0],coords,[(i,j) for i in (0,2,4) for j in (1,3,5)])
axs[0].set_title(r'Dimension 4: $K_{3,3}$',pad=8)
coords=regular(8)
draw(axs[1],coords,[(i,(i+1)%8) for i in range(8)],[(i,i+4) for i in range(4)])
axs[1].set_title('Dimension 5: Wagner graph',pad=8)
coords=regular(5)+regular(5,r=.48)
draw(axs[2],coords,[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,(i+2)%5+5) for i in range(5)])
axs[2].set_title('Dimension 6: Petersen graph',pad=8)
fig.text(.5,.015,'Orange: the second edge-length orbit in the Wagner graph.',ha='center',color=alternate,fontsize=10)
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.11,wspace=.07)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
