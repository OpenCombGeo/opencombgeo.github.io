"""Draw a schematic balanced pattern; no numerical or computational proof is used."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(8.0,2.4))
ax.set_xlim(-1.5,8.65);ax.set_ylim(-.9,6.45);ax.axis('off')
xs=list(range(4))+[4.45,5.45,6.45,7.45]
rows=[('a',[0,0,0,0,0,0,0,0]),('b',[1,1,1,1,0,0,0,0]),('p₁',[0,2,1,2,1,0,0,0]),('p₂',[0,3,1,3,0,1,0,0]),('p₃',[0,4,1,4,0,0,1,0])]
for j,(name,vals) in enumerate(rows):
 y=4.75-j
 ax.text(-.5,y+.36,name,ha='right',va='center',fontsize=12,fontstyle='italic')
 for i,(x,v) in enumerate(zip(xs,vals)):
  star=i in (1,3) and j>=2
  support=i>=4 and v!=0 and j>=2
  face='#f3e3b5' if star else '#cce8da' if support else '#e9edf0' if i<4 and j<2 else '#ffffff'
  ax.add_patch(Rectangle((x,y),.86,.72,facecolor=face,edgecolor='#62717b',lw=.8))
  ax.text(x+.43,y+.36,str(v),ha='center',va='center',fontsize=12,color='#111827')
ax.text(1.93,6.00,'Diameter-pair coordinates W',ha='center',fontsize=11)
ax.text(6.38,6.00,'Common background',ha='center',fontsize=11)
ax.plot([0,3.86],[5.74,5.74],color='#64748b',lw=.8)
ax.plot([4.45,8.31],[5.74,5.74],color='#64748b',lw=.8)
for i in [1,3]:ax.text(xs[i]+.43,.30,'*',ha='center',va='center',fontsize=15,color='#9b6500',fontweight='bold')
ax.text(1.93,-.25,'free coordinates F',ha='center',fontsize=11,color='#805600')
ax.text(6.38,-.25,'disjoint outside supports',ha='center',fontsize=11,color='#176c4b')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
meta={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
