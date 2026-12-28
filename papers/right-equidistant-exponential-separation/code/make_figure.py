"""Generate the exact clipped-square illustration and the scaled sequence with an inset."""
from pathlib import Path
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np
p=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'ps.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.4,3.8),gridspec_kw={'width_ratios':[1,1.3]})
ax=axs[0]
square=[(-1,-1),(1,-1),(1,1),(-1,1)]
hexagon=[(-1,-1),(.5,-1),(1,-.5),(1,1),(-.5,1),(-1,.5)]
ax.add_patch(Polygon(square,closed=True,fill=False,edgecolor='#a0a9b0',linestyle='--',linewidth=1.2))
ax.add_patch(Polygon(hexagon,closed=True,facecolor='#d9eee8',edgecolor='#176354',linewidth=1.8))
ax.axhline(0,color='#c4ccd0',lw=.8);ax.axvline(0,color='#c4ccd0',lw=.8)
T=np.array([(0,0),(1,0),(1,1),(0,0)])
ax.plot(T[:,0],T[:,1],color='#234a7a',lw=1.7)
ax.scatter(T[:3,0],T[:3,1],color='#234a7a',s=30,zorder=3)
ax.annotate(r'$T$',(.52,.3),color='#234a7a',fontsize=12)
ax.set(xlim=(-1.23,1.23),ylim=(-1.23,1.23),xticks=[-1,0,1],yticks=[-1,0,1],aspect='equal',title=r'Unit ball for $\lambda=2/3$')

ax=axs[1]
pts=np.array([(25,25),(50,50),(5,0),(10,0),(0,1),(0,2),(0,0)])
cols=['#176354','#176354','#aa572b','#aa572b','#234a7a','#234a7a','#242b35']
for k,pt in enumerate(pts):
 ax.scatter(*pt,s=32,color=cols[k],zorder=3)
for k,off in [(0,(5,7)),(1,(-22,8)),(2,(0,9)),(3,(0,9))]:
 ax.annotate(f'$x_{k+1}$',pts[k],xytext=off,textcoords='offset points',ha='center',color=cols[k])
ax.add_patch(Rectangle((-1,-1),13,6,fill=False,edgecolor='#596579',linestyle=':',lw=1.0))
ax.plot([0,50],[0,50],color='#176354',alpha=.3,lw=.8)
ax.set(xlim=(-3,55),ylim=(-3,56),xticks=[0,25,50],yticks=[0,25,50],aspect='equal',title='Seven ordered points (scaled)')
iax=ax.inset_axes([.45,.07,.53,.36])
for k in range(2,7):
 iax.scatter(*pts[k],s=22,color=cols[k],zorder=3)
for k,off in [(2,(0,6)),(3,(0,6)),(4,(7,-1)),(5,(7,0)),(6,(6,-11))]:
 iax.annotate(f'$x_{k+1}$',pts[k],xytext=off,textcoords='offset points',ha='left' if k>=4 else 'center',color=cols[k],fontsize=9)
iax.set(xlim=(-1.1,11.6),ylim=(-.6,3),xticks=[0,5,10],yticks=[0,1,2])
for sp in iax.spines.values():sp.set_visible(True);sp.set_color('#596579')
iax.tick_params(labelsize=8);iax.set_title('Near the origin',fontsize=9,pad=2)
fig.subplots_adjust(left=.09,right=.96,bottom=.15,top=.89,wspace=.36)
fig.savefig(p/'figures/clipped-square-sequence.pdf',bbox_inches='tight',metadata={'Creator':'OpenCombGeo','Title':'A clipped-square norm and right-equidistant sequence'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
