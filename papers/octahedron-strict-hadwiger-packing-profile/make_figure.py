from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
p=Path(__file__).resolve().parent
axes=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)
lights=np.array([[-2,10,10],[10,-2,10],[-4,-10,8],[6,6,-10],[-10,8,-4],[8,-10,-4],[-6,-6,-10]],float)/22
faces=[np.diag(s) for s in itertools.product([-1,1],repeat=3)]
fig=plt.figure(figsize=(7.1,3.15))
ax=fig.add_subplot(121,projection='3d',computed_zorder=False)
poly=Poly3DCollection(faces,facecolor='#86a79d',edgecolor='#64786e',alpha=.09,linewidth=.9,zorder=1)
ax.add_collection3d(poly)
ax.scatter(*axes.T,c='#64786e',s=30,edgecolors='white',linewidths=.6,depthshade=False,zorder=4)
ax.scatter(*lights.T,c='#007f72',s=52,edgecolors='white',linewidths=.6,depthshade=False,zorder=5)
ax.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),zlim=(-1.05,1.05))
ax.set_box_aspect((1,1,1));ax.view_init(elev=18,azim=20);ax.set_axis_off()
ax.set_title('(a) Optimal 13-point packing',fontsize=11,pad=0)
ax2=fig.add_subplot(122)
# A projected cube with two squares offset diagonally, labels are sign masks.
V={i:np.array([(i&1)*1.25,((i>>1)&1)*1.25])+((i>>2)&1)*np.array([.48,.46]) for i in range(8)}
for i in range(8):
 for j in range(i+1,8):
  if (i^j) in (1,2,4):
   xy=np.stack([V[i],V[j]])
   ax2.plot(xy[:,0],xy[:,1],ls='--' if i==0 else '-',lw=1.6 if i and 7 in (i,j) else 1.15,c='#008777' if i and 7 in (i,j) else '#93a5a0',zorder=1)
for i in range(8):
 c='#007f72' if i in (3,5,6,7) else '#888f8d'
 ax2.scatter(*V[i],s=275 if i==7 else 218,facecolor='white' if i==0 else c,edgecolor=c,linewidth=1.1,zorder=3)
 ax2.text(*V[i],str(i),ha='center',va='center',fontsize=10,color=c if i==0 else 'white',weight='bold',zorder=4)
ax2.set_aspect('equal');ax2.set_xlim(-.25,2);ax2.set_ylim(-.3,1.96);ax2.axis('off')
ax2.set_title('(b) The seven occupied octants',fontsize=11,pad=0)
fig.subplots_adjust(left=.01,right=.99,top=.93,bottom=.02,wspace=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

