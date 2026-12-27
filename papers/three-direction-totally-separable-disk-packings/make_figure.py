"""Generate the two mathematical schematics. NumPy and Matplotlib required."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
from matplotlib.collections import LineCollection
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':10})
fig,axs=plt.subplots(1,2,figsize=(8.0,3.2))
line='#4d6461'; large='#7cb5aa'; small='#e8b48a'; edge='#235e55'
ax=axs[0]
def X(t1,t2):
    return np.array([t1+t2,(t1-t2)/np.sqrt(3)])
for i in [-1,0,1]:
 for j in [-1,0,1]:
    cell=np.array([X(i,j),X(i+1,j),X(i+1,j+1),X(i,j+1)])
    ax.add_patch(Polygon(cell,closed=True,facecolor='white',edgecolor=line,linewidth=.8,zorder=1))
    for a0,b0 in [(.5,0),(1,.5)]:
        coords=np.array([X(i+a0,j+b0),X(i+b0,j+a0)])
        ax.plot(coords[:,0],coords[:,1],color=line,lw=.8,zorder=2)
    for t1,t2,r,color in [(.5,.5,.5,large),(1/6,1/6,1/6,small),(5/6,5/6,1/6,small)]:
        ax.add_patch(Circle(X(i+t1,j+t2),r,facecolor=color,edgecolor=edge,alpha=.83,linewidth=.7,zorder=3))
ax.set_aspect('equal'); ax.set_xlim(-1.6,3.6); ax.set_ylim(-1.31,1.31); ax.axis('off'); ax.set_title('Regular triangle–hexagon tiling',pad=10)
ax=axs[1]; c=np.sqrt(3); sh=np.sqrt(2/3); d=(c-1)/(c+1)
verts=np.array([[c,0],[0,1/sh],[-c,0],[0,-1/sh]])
ax.add_patch(Polygon(verts,closed=True,facecolor='white',edgecolor=line,linewidth=1,zorder=1))
for side in (-1,1):
    for j in range(5):
        sep=side*(c-(c-1)*d**j)
        y=(1-abs(sep)/c)/sh
        ax.plot([sep,sep],[-y,y],color=line,lw=.7,zorder=2)
    for j in range(1,5):
        r=d**j; t=side*(c-c*r)
        ax.add_patch(Circle((t,0),r,facecolor=small,edgecolor=edge,alpha=.90,linewidth=.75,zorder=3))
ax.add_patch(Circle((0,0),1,facecolor=large,edgecolor=edge,alpha=.83,linewidth=.8,zorder=3))
ax.set_aspect('equal');ax.set_xlim(-1.94,1.94);ax.set_ylim(-1.35,1.35);ax.axis('off');ax.set_title('Sharp local rhombus bound',pad=10)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.03,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
