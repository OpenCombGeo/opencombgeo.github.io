import os
os.environ.setdefault('MPLBACKEND','Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, Circle
import numpy as np
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
fig,axs=plt.subplots(1,2,figsize=(7,3.05))
colors=['#236697','#bd591c']
for ax,triangles,label in zip(axs,[[(0,1,2),(2,3,0)],[(0,1,3),(0,2,3)]],['$D_1$: opposite sides','$D_2$: same side']):
    theta=np.pi/4-np.arange(4)*np.pi/2
    pts=np.c_[np.cos(theta),np.sin(theta)]
    ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#bbbbbb',linestyle='--',linewidth=.8))
    for ix,tr in enumerate(triangles):
        xy=pts[list(tr)]
        ax.add_patch(Polygon(xy,facecolor=colors[ix],alpha=.10,edgecolor='none'))
        center=xy.mean(axis=0)
        for a,b in zip(xy,np.roll(xy,-1,axis=0)):
            p=a*.90+center*.10;q=b*.90+center*.10
            ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=12,color=colors[ix],linewidth=1.6,shrinkA=3,shrinkB=3))
    ax.scatter(*pts.T,c='#222222',s=24,zorder=5)
    ax.set_title(label,fontsize=12)
    ax.set(aspect='equal',xlim=(-1.12,1.12),ylim=(-1.1,1.1))
    ax.axis('off')
fig.tight_layout()
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
