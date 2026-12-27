from pathlib import Path
import itertools, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','pdf.fonttype':42,'font.size':10})
E=np.array([[1,-1,0],[1,1,-2]],dtype=float)/np.array([[2**.5],[6**.5]])
unit=np.array(sorted({tuple(v) for v in itertools.permutations((-1,0,1))}))@E.T
unit=unit[np.argsort(np.arctan2(unit[:,1],unit[:,0]))]
outer=np.array([[1,1,-1],[1,-1,1],[-1,1,1]],dtype=float)-1/3
centers=outer@E.T
fig,ax=plt.subplots(figsize=(6.3,3.55))
for v in centers:
 ax.add_patch(Polygon(unit+v,closed=True,facecolor='#e5eeeb',edgecolor='#2a4945',linewidth=1.4,zorder=1))
ax.add_patch(Polygon(unit/3,closed=True,facecolor='#ead2a4',edgecolor='#714e29',linewidth=1.7,zorder=3))
cs=np.concatenate([centers,centers[:1]])
ax.plot(cs[:,0],cs[:,1],color='#667975',linestyle=(0,(3,3)),linewidth=.8,zorder=2)
ax.scatter(centers[:,0],centers[:,1],s=17,c='#294844',zorder=4)
ax.scatter([0],[0],s=12,c='#633e17',zorder=4)
ax.text(-2.87,1.88,'Unit copies',fontsize=11,color='#284743',ha='left')
ax.annotate('',xy=(-.61,1.78),xytext=(-1.73,1.93),arrowprops={'arrowstyle':'-','color':'#718580','lw':.8})
ax.text(2.07,1.64,'Central copy',fontsize=10,color='#6b421d',ha='left')
ax.text(2.07,1.32,'scale $1/3$',fontsize=10,color='#6b421d',ha='left')
ax.annotate('',xy=(.29,.17),xytext=(2.0,1.48),arrowprops={'arrowstyle':'-','color':'#916f44','lw':.9})
ax.set_aspect('equal')
ax.set_xlim(-3.15,3.78);ax.set_ylim(-2.37,3.02);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A sharp noncubical touching family','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

