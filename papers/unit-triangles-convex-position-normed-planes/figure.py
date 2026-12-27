"""Illustrate the linear zigzag and long-facet quadratic constructions."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
out=Path(__file__).with_name('figure-1.png')
fig,axs=plt.subplots(1,2,figsize=(10,3.8),dpi=220,layout='constrained')
# Euclidean instance of the zigzag (any oriented Minkowski equilateral pair works).
u=np.array([1.,0.]);v=np.array([.5,np.sqrt(3)/2]);P=np.array([i//2*u+(v if i%2 else 0) for i in range(8)])
ax=axs[0]
for j in range(len(P)-2):
 c='#307868' if j%2==0 else '#74aaa0';ax.add_patch(Polygon(P[j:j+3],closed=True,facecolor=c,edgecolor='#2a6b60',lw=1,alpha=.27))
for j in range(len(P)-1):
 ax.plot(P[j:j+2,0],P[j:j+2,1],color='#2a6b60',lw=1.1)
for i in [0,1]:ax.plot(P[i::2,0],P[i::2,1],color='#2a6b60',lw=1.1)
ax.scatter(P[:,0],P[:,1],s=28,c='#204c45',zorder=10)
ax.set_aspect('equal');ax.set_xlim(-.18,3.65);ax.set_ylim(-.2,1.15);ax.set_title('Linear construction',fontsize=12,color='#253b3a');ax.set_xlabel('Eight points, six consecutive unit triangles',fontsize=10,color='#394b50',labelpad=7);ax.set_xticks([]);ax.set_yticks([])
for spine in ax.spines.values():spine.set_visible(False)
# Max-norm row construction. All 4 upper points lie in all 3 allowed intervals.
ax=axs[1];starts=np.array([0.,.10,.20]);apex=np.array([.36,.50,.64,.78]);color=['#255b8d','#2d806d','#b06c3d']
ax.plot([-.1,1.3],[0,0],color='#a0a9aa',lw=1);ax.plot([-.1,1.3],[1,1],color='#a0a9aa',lw=1)
ax.axvspan(.20,1.0,ymin=.81,ymax=.94,facecolor='#e4f1e8',alpha=.7,lw=0)
# draw one completion per base for clarity; all are compatible with all apex points.
for i,a in enumerate(starts):
 ax.plot([a,a+1],[0,0],color=color[i],lw=3,alpha=.70,zorder=3)
 b=apex[i+1];ax.plot([a,b,a+1],[0,1,0],color=color[i],ls='--',lw=1.15,alpha=.85)
 ax.scatter([a,a+1],[0,0],c=color[i],s=27,zorder=10)
ax.scatter(apex,np.ones(len(apex)),s=29,c='#303f49',zorder=10)
ax.set_aspect('equal');ax.set_xlim(-.11,1.31);ax.set_ylim(-.17,1.20);ax.set_title('Quadratic construction',fontsize=12,color='#253b3a');ax.set_xlabel('Three base pairs, four common apex choices',fontsize=10,color='#394b50',labelpad=7);ax.set_xticks([]);ax.set_yticks([])
for spine in ax.spines.values():spine.set_visible(False)
fig.savefig(out,dpi=220,bbox_inches='tight',pad_inches=.08,facecolor='white')
