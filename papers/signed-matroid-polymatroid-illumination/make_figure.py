"""Draw the four-position antiperiodic sign extension used in the proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,3.8))
ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.65,1.65); ax.set_ylim(-1.40,1.40)
# All beta_i=+1 except the wraparound into i1. The prescribed signs at i1 and i3 are +1.
verts=[(0,1.0),(1.05,0),(0,-1.0),(-1.05,0)]
for j in range(4):
 start=verts[j-1]; end=verts[j]
 ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=12,shrinkA=17,shrinkB=17,
  color='#aa4838' if j==0 else '#48657e',lw=1.5,linestyle='--' if j==0 else '-'))
 pos=((start[0]+end[0])*.5,(start[1]+end[1])*.5)
 ax.text(pos[0]*1.18,pos[1]*1.18,r'$\beta=-1$' if j==0 else r'$\beta=+1$',fontsize=10,
  color='#9b372b' if j==0 else '#344b60',ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=.4))
for j,(x,y) in enumerate(verts):
 prescribed=j in (0,2)
 ax.scatter(x,y,s=620,facecolor='#266451' if prescribed else 'white',edgecolor='#266451',zorder=3,lw=1.4)
 ax.text(x,y,r'$+$',ha='center',va='center',fontsize=15,color='white' if prescribed else '#266451',zorder=4)
 ax.text(x*1.24,y*1.23,r'$i_%d$'%(j+1),ha='center',va='center',fontsize=11)
ax.text(-1.55,1.29,'Violation at $i_1$',fontsize=10,color='#9b372b',ha='left')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
