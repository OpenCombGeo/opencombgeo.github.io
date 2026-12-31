from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,3.8))
for i in range(5):
 for j in range(4):
  ax.add_patch(Circle((i,j),1,facecolor='#dbebe8',alpha=.25,edgecolor='#386864',lw=.8))
for i in range(5):
 for j in range(4):
  if i<4: ax.plot([i,i+1],[j,j],color='#426563',lw=.6,zorder=3)
  if j<3: ax.plot([i,i],[j,j+1],color='#426563',lw=.6,zorder=3)
  ax.plot(i,j,'o',color='#173d3a',ms=2.8,zorder=4)
ax.add_patch(Circle((2.35,1.35),1.25,facecolor='#e7a985',alpha=.22,edgecolor='none',zorder=4))
ax.add_patch(Circle((2.35,1.35),1.25,fill=False,edgecolor='#ac4f30',linestyle='--',lw=2,zorder=5))
ax.annotate('test disk',xy=(3.47,1.9),xytext=(4.8,2.7),ha='left',va='center',
 arrowprops=dict(arrowstyle='->',color='#ac4f30'),color='#ac4f30',fontsize=11)
ax.annotate('mesh copy',xy=(-.7,.7),xytext=(-2,.35),ha='left',va='center',
 arrowprops=dict(arrowstyle='->',color='#204a48'),color='#204a48',fontsize=11)
ax.set(xlim=(-2.1,6.1),ylim=(-1.12,4.12),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
