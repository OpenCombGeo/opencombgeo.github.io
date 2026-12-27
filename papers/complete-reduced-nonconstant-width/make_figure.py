"""Generate the figure illustrating the exact six-vertex example."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

P = np.array([(2,0,0),(-2,0,2),(-2,2,-2),(-1,1,-2),(-2,1,2),(1,2,-1)])
facets = [(1,2,3),(0,1,3),(1,2,4),(2,4,5),(0,1,4),(2,3,5),(0,3,5),(0,4,5)]
edges = sorted({tuple(sorted((a,b))) for i,j,k in facets for a,b in [(i,j),(i,k),(j,k)]})
y5 = 23/37*P[1]+14/37*P[4]
fig = plt.figure(figsize=(7.8,3.55),facecolor='white')
for j,(el,az) in enumerate([(16,34),(25,215)],1):
    ax=fig.add_subplot(1,2,j,projection='3d',computed_zorder=False)
    ax.add_collection3d(Poly3DCollection([P[list(F)] for F in facets],facecolor='#72a4aa',edgecolor='none',alpha=.14,zorder=1))
    for a,b in edges:
        ax.plot(*P[[a,b]].T,color='#416973',lw=1,alpha=.72,zorder=2)
    ax.plot(*P[[1,4]].T,color='#bf6c39',lw=2.2,zorder=4)
    ax.plot(*np.vstack([P[5],y5]).T,color='#bf6c39',ls='--',lw=2,zorder=5)
    ax.scatter(*P.T,c='#22606a',s=30,depthshade=False,zorder=6)
    ax.scatter(*y5,color='#bf6c39',s=32,depthshade=False,zorder=7)
    offsets=[(.16,-.03,.15),(-.17,-.1,.10),(-.16,.19,-.09),(.15,.16,-.23),(-.08,.17,.16),(.19,.06,-.12)]
    for i,p in enumerate(P):
        ax.text(*(p+offsets[i]),f'$x_{i}$',fontsize=11,color='#143b44',zorder=8)
    ax.text(*(y5+np.array((-.17,.04,-.18))),'$y$',fontsize=11,color='#a75425',zorder=8)
    ax.view_init(elev=el,azim=az)
    ax.set_xlim(-2.6,2.6);ax.set_ylim(-1.3,3.1);ax.set_zlim(-2.7,2.7)
    ax.set_box_aspect((5.2,4.4,5.4));ax.set_axis_off()
    ax.set_title('View '+str(j),fontsize=11,pad=0,color='#344954')
fig.subplots_adjust(left=.01,right=.99,top=.93,bottom=.02,wspace=-.02)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
