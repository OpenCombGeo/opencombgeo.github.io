"""Draw the star projection and one-coordinate active-fiber schematic."""
from pathlib import Path
import math, datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.lines import Line2D
from itertools import combinations
p=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.6,3.05),gridspec_kw={'width_ratios':[1,1.38]})
ax=axs[0];ax.set_aspect('equal'); ax.axis('off');
coords=[(math.cos(math.pi/2+2*k*math.pi/6), math.sin(math.pi/2+2*k*math.pi/6)) for k in range(6)]
A={0,1,2};B={3,4,5}
for i,j in combinations(range(6),2):
 c='#216e8b' if (i==0 and j in B) else ('#b9cbcf' if 0 in (i,j) else '#e1e4e6'); lw=2.7 if (i==0 and j in B) else (1.7 if 0 in (i,j) else 0.9)
 ax.plot([coords[i][0],coords[j][0]],[coords[i][1],coords[j][1]],color=c,lw=lw,zorder=1)
for i,(x,y) in enumerate(coords):
 ax.scatter([x],[y],s=185,c='#216e8b' if i in A else '#c77942',edgecolors='white',linewidth=1,zorder=3)
 ax.text(x,y,'v' if i==0 else str(i),ha='center',va='center',color='white',weight='bold',fontsize=9,zorder=4)
ax.set_xlim(-1.35,1.35);ax.set_ylim(-1.35,1.36)
ax.set_title('(a) Projection to a star',fontsize=11,pad=2,weight='medium')
ax.text(0,-1.23,'Maximum cut: 3 of 5 star edges',ha='center',va='center',fontsize=9,color='#33434c')
ax=axs[1];ax.axis('off');ax.set_xlim(0,5.6);ax.set_ylim(-0.2,3.48);ax.set_title('(b) Eliminating a local input',fontsize=11,pad=5,weight='medium')
# Local coordinate output groups: two points with common affected outputs.
for row,name,vals in [(2.5,'x',(0,1,0,1)),(1.7,'y',(0,0,0,0)),(.62,"x'",(1,1,0,1))]:
 ax.text(.23,row,name,ha='center',va='center',fontsize=12,style='italic')
 for j,v in enumerate(vals):
  x=.62+j*.72; fc='#e6f0f3' if j in (0,2) else '#f0f1f2';ec='#216e8b' if j in (0,2) else '#b2b7bb'
  if name=="x'" and j==0:fc='#f7d9c2';ec='#b5632f'
  ax.add_patch(mpatches.FancyBboxPatch((x,row-.25),.57,.5,boxstyle='round,pad=.02,rounding_size=.05',facecolor=fc,edgecolor=ec,lw=1.1)); ax.text(x+.285,row,str(v),ha='center',va='center',fontsize=11)
ax.text(1.63,3.02,'affected outputs: 1 and 3',ha='center',color='#216e8b',fontsize=9)
ax.annotate('',xy=(.46,.92),xytext=(.46,2.24),arrowprops=dict(arrowstyle='->',lw=1.3,color='#b5632f',connectionstyle='arc3,rad=0'))
ax.text(3.72,2.10,'equal affected\ncoordinates',ha='left',va='center',fontsize=9,color='#216e8b')
ax.text(3.72,.62,'changed input:\nnew distance larger',ha='left',va='center',fontsize=9,color='#b5632f')
ax.text(2.77,.06,'All other output coordinates of x stay fixed.',ha='center',va='center',fontsize=9,color='#33434c')
fig.subplots_adjust(left=.025,right=.985,bottom=.035,top=.88,wspace=.07)
meta={'Creator':'OpenCombGeo','CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)}
fig.savefig(p/'figures/star-and-fiber.pdf',metadata=meta,facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},facecolor='white')
