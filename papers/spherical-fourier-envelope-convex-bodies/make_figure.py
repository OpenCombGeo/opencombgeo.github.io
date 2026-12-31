"""Generate the meridian comb schematic, before rounding."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,4.0))
# M=5.8 is schematic; all level spacings are exact.
M=5.8
vertices=[(1,.5),(M,.5),(M,1),(2,1),(2,1.5),(M,1.5),(M,2),(2,2),(2,2.5),(M,2.5),(M,3),(1,3)]
ax.add_patch(Polygon(vertices,closed=True,facecolor='#e0eeeb',edgecolor='#204a48',lw=1.6))
for j in range(1,7):
 y=j/2
 x=4.0 if j%2==0 else 4.65
 ax.annotate('',xy=(x,y+(-1)**j*.18),xytext=(x,y),arrowprops={'arrowstyle':'-|>','color':'#bc5336','lw':1.4})
 ax.text(.77,y,r'$%g$'%y,ha='right',va='center',fontsize=11)
for x,label in [(1,'$1$'),(2,'$2$'),(M,'$M$')]:
 ax.text(x,.16,label,ha='center',va='center',fontsize=11)
ax.text(6.10,.16,'$s$',ha='center',fontsize=12)
ax.text(.58,3.35,'$t$',ha='center',fontsize=12)
ax.set(xlim=(.35,6.35),ylim=(0,3.60),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
