"""Illustrate the exact classical three-parallel-line construction."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':12,'pdf.fonttype':42,'ps.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,3.8))
def project(p):
    x,y,z=p
    return np.array([x+.55*y+.22*z,.42*y+1.48*z])
# Two plane patches, finite display only.
for z,color in ((0,'#e5e8ec'),(1,'#e5f1ef')):
    pts=[project((x,y,z)) for x,y in [(-.45,-.36),(4.55,-.36),(4.55,1.35),(-.45,1.35)]]
    ax.add_patch(Polygon(pts,facecolor=color,edgecolor='#89949b',lw=.8,zorder=0))
for i,(y,z) in enumerate(((0,0),(1,0),(0,1))):
    pts=np.array([project((x,y,z)) for x in range(5)])
    ax.plot(pts[:,0],pts[:,1],color='#64747c',lw=1,zorder=2)
    ax.scatter(pts[:,0],pts[:,1],s=22,color='#203940',zorder=4)
    lab=project((-.57,y,z))
    ax.text(*lab,f'$L_{{{i+1}}}$',ha='right',va='center',color='#243f45')
# one repeated-line tetrahedron
v=np.array([project(p) for p in [(1,0,0),(3,0,0),(2,1,0),(1,0,1)]])
for i,j in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
    ax.plot(v[[i,j],0],v[[i,j],1],lw=1.65,color='#a55320',zorder=3)
ax.scatter(v[:,0],v[:,1],s=40,color='#a55320',edgecolor='white',linewidth=.65,zorder=5)
ax.text(4.88,.18,'$z=0$',ha='center',va='center',color='#4c5961')
ax.text(5.10,1.66,'$z=1$',ha='center',va='center',color='#2e665d')
ax.annotate(r'$\Delta x=2$',xy=(2,0),xytext=(2,-.44),ha='center',va='top',color='#a55320',arrowprops=dict(arrowstyle='-',color='#a55320',lw=.8))
ax.set_aspect('equal')
ax.set_xlim(-1.1,5.55);ax.set_ylim(-.58,2.16);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.03,metadata={'Creator':'OpenCombGeo figure','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.03,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
