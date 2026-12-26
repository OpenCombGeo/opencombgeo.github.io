from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':11,
                     'pdf.fonttype':42, 'svg.hashsalt':'ocg-cylinder-packing'})
fig,ax=plt.subplots(figsize=(6,3.8))
fig.subplots_adjust(left=.16,right=.9,bottom=.18,top=.95)
ax.add_patch(Rectangle((-1,-1),2,2,facecolor='#f4f4f4',edgecolor='#4d4d4d',lw=1.5))
t=.35
w=1.62
region=np.array([[1,t],[1,1],[t,1]])
ax.add_patch(Polygon(region,facecolor='#c4e0dc',edgecolor='none'))
ax.plot([1,t],[t,1],'--',color='#3f7772',lw=1.4)
ax.plot([1,1],[t,1],color='#357974',lw=2.2)
ax.plot([t,1],[1,1],color='#357974',lw=2.2)
# Invariant line segment and its center/projection on u^\perp.
a=np.array([1,w-1]); b=np.array([w-1,1]); mid=(a+b)/2
ax.plot([a[0],b[0]],[a[1],b[1]],color='#b44b2a',lw=2.4)
ax.scatter([a[0],b[0]],[a[1],b[1]],color='#b44b2a',s=27,zorder=4)
ax.plot([0,1.08],[0,1.08],color='#748b9a',ls=':',lw=1.1)
ax.scatter(*mid,color='#374151',s=25,zorder=5)
ax.annotate(r'$z$',mid,xytext=(8,9),textcoords='offset points',color='#374151')
ax.annotate(r'$(1,w-1)$',a,xytext=(8,-4),textcoords='offset points',color='#8a381d')
ax.annotate(r'$(w-1,1)$',b,xytext=(-45,12),textcoords='offset points',color='#8a381d')
ax.annotate(r'$x_i+x_j=1+t$',(.52,.83),xytext=(-88,-35),textcoords='offset points',
            arrowprops=dict(arrowstyle='-',color='#3f7772'),color='#265a55')
ax.annotate('',xy=(-.28,-.48),xytext=(-.58,-.18),arrowprops=dict(arrowstyle='->',lw=1.4,color='#b44b2a'))
ax.text(-.47,-.65,r'$u=(e_i-e_j)/\sqrt{2}$',color='#8a381d',ha='center')
ax.text(.3,-.93,r'$\sigma=\tau=1$',color='#555555',ha='center')
ax.set_xlim(-1.12,1.55); ax.set_ylim(-1.09,1.28)
ax.set_xlabel(r'$x_i$',labelpad=1); ax.set_ylabel(r'$x_j$',labelpad=1)
ax.set_xticks([-1,0,t,1],labels=['−1','0',r'$t$','1'])
ax.set_yticks([-1,0,t,1],labels=['−1','0',r'$t$','1'])
ax.set_aspect('equal')
for sp in ax.spines.values():sp.set_visible(False)
ax.tick_params(length=0)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
