import os
from datetime import datetime, timezone
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).resolve().parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from itertools import product
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8.1,3.0))
blue='#267482'; gold='#b45c2b'; pale='#9daab0'
# Oblique projection of four vertical edges of the cube. Retain two opposite lines.
xy=list(product([0,1],repeat=2))
def pt(x,y,z):
    return np.array([x+.43*y,z+.23*y])
def cube(ax,u,style='-',color=pale,lw=1.1,alpha=1):
    for x,y in xy:
        a,b=pt(x,y,u),pt(x,y,u+1)
        ax.plot([a[0],b[0]],[a[1],b[1]],style,color=color,lw=lw,alpha=alpha,zorder=1)
    for z in [u,u+1]:
        for x,y in xy:
            if x==0:
                a,b=pt(x,y,z),pt(1,y,z)
                ax.plot([a[0],b[0]],[a[1],b[1]],style,color=color,lw=lw,alpha=alpha,zorder=1)
            if y==0:
                a,b=pt(x,y,z),pt(x,1,z)
                ax.plot([a[0],b[0]],[a[1],b[1]],style,color=color,lw=lw,alpha=alpha,zorder=1)
keep=[(0,0),(1,1)]
split=[(1,0),(0,1)]
for ax in axes:
    ax.set_aspect('equal')
    ax.set_xlim(-.15,1.58);ax.set_ylim(-.12,1.47);ax.axis('off')
    for x,y in keep:
        a,b=pt(x,y,.30),pt(x,y,.70)
        ax.plot([a[0],b[0]],[a[1],b[1]],color=blue,lw=3,zorder=2)
        for z in [.38,.5,.62]:
            ax.scatter(*pt(x,y,z),s=18,color=blue,zorder=4,edgecolor='white',linewidth=.3)
cube(axes[0],0)
for x,y in split:
    for z in [0,1]:
        axes[0].scatter(*pt(x,y,z),s=42,color=gold,zorder=4,edgecolor='white',linewidth=.5)
axes[0].set_title('Fixed diameter-one cube',fontsize=12)
cube(axes[1],0,color=pale)
cube(axes[1],.085,style='--',color='#8c8c8c',lw=1,alpha=.8)
for x,y in split:
    for z in [0,1]:
        axes[1].scatter(*pt(x,y,z),s=24,facecolors='none',edgecolors=gold,zorder=4)
        axes[1].scatter(*pt(x,y,z+.085),s=31,color=gold,zorder=5,edgecolor='white',linewidth=.4)
axes[1].annotate('shift',xy=(1.45,.16),xytext=(1.45,-.03),arrowprops=dict(arrowstyle='->',color='#333',lw=1),ha='center',fontsize=9)
axes[1].set_title('Unrestricted shifted cubes',fontsize=12)
fig.text(.5,.015,'Independent edge groups (blue) and singleton choices (orange)',ha='center',fontsize=10,color='#333333')
fig.subplots_adjust(left=.025,right=.975,bottom=.10,top=.88,wspace=.10)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
