import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798156800")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                     "pdf.fonttype":42,"axes.titleweight":"normal"})
fig=plt.figure(figsize=(7.1,3.15),layout="constrained")
ax=fig.add_subplot(121,projection="3d",computed_zorder=False)
xy=np.array([[1,0],[0,1],[-1,0],[0,-1]])
b=np.column_stack([xy,np.full(4,-1)])
t=np.column_stack([xy,np.full(4,1)])
faces=[b,t]+[np.array([b[j],b[(j+1)%4],t[(j+1)%4],t[j]]) for j in range(4)]
colors=['#e9f4f0','#c7e4dc','#9fcfc2','#daeae7','#daeae7','#daeae7']
ax.add_collection3d(Poly3DCollection(faces,facecolors=colors,edgecolor='#335b57',linewidth=.9,alpha=.72,zorder=1))
ax.plot([.57,.57],[-.47,-.47],[-1.28,1.35],color='#b5612b',linewidth=2.2,linestyle='--',zorder=5)
ax.text(.69,-.47,1.34,'E',color='#b5612b',fontsize=12,weight='bold',zorder=6)
ax.set(xlim=(-1.15,1.15),ylim=(-1.15,1.15),zlim=(-1.4,1.4),title="A facet-parallel direction")
ax.set_box_aspect((1,1,1.1)); ax.view_init(elev=24,azim=-59)
ax.set_xticks([]);ax.set_yticks([]);ax.set_zticks([]);ax.set_axis_off()
ax2=fig.add_subplot(122)
for x in range(-1,3):
 for y in range(-1,3):
  poly=Polygon(xy+[x,y],closed=True,facecolor='#b5dbce',alpha=.38,edgecolor='#28675d',linewidth=.95)
  ax2.add_patch(poly)
  ax2.plot(x,y,'o',color='#28675d',markersize=3)
ax2.plot(.5,.5,'o',color='#b5612b',markersize=7,zorder=6)
ax2.annotate('Deep hole',(.5,.5),(.74,.67),ha='left',va='center',color='#8c4920',
             arrowprops={'arrowstyle':'-','color':'#8c4920','lw':1.0},bbox={'facecolor':'white','alpha':.9,'edgecolor':'none','pad':2})
ax2.set(xlim=(-.48,1.48),ylim=(-.48,1.48),aspect='equal',title="The diamond quotient")
ax2.set_xticks([0,1]);ax2.set_yticks([0,1]);ax2.spines[['top','right']].set_visible(False)
for ext in ['pdf','png']: fig.savefig(p/f'figure-1.{ext}',dpi=220,bbox_inches='tight',pad_inches=.05)
