from pathlib import Path
from datetime import datetime, timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Polygon
p = Path(__file__).resolve().parent
ink='#172c30'; green='#316f67'; gray='#788b8b'; pale='#dae6e4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':ink,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(7,2.50),gridspec_kw={'width_ratios':[1.06,1]})
a.set(xlim=(-1.5,2.18),ylim=(-1.23,1.22),aspect='equal');a.axis('off')
a.add_patch(Circle((0,0),1,edgecolor=gray,lw=1.1,facecolor='#f4f8f6',zorder=0))
t=np.linspace(0,2*np.pi,401)
# Orthographic view of an equator, inclined by 20 degrees.
proj=lambda t: (np.cos(t), .34*np.sin(t))
a.plot(*proj(t),color=green,lw=1.3,zorder=2)
th=.97
px,py=proj(th); qx,qy=proj(-th)
anchor=(1.68,0)
for loc in [(px,py),(qx,qy)]:
    a.plot([loc[0],anchor[0]],[loc[1],anchor[1]],color=gray,ls=(0,(3,3)),lw=1,zorder=1)
    a.scatter(*loc,s=24,color=green,zorder=4)
a.scatter(*anchor,s=28,color=ink,zorder=5);a.text(1.71,.12,'anchor',ha='center',va='bottom',fontsize=8)
xx,xy=proj(2.34);a.scatter(xx,xy,s=20,color=ink,zorder=4);a.text(xx-.1,xy+.09,'$x$',fontsize=9)
a.text(0,-.71,'two-sphere',fontsize=8,ha='center',color=gray)
a.set_title('A circle of weak directions',fontsize=10,pad=4)
b.set(xlim=(-1,3.8),ylim=(-1.36,1.5),aspect='equal');b.axis('off')
b.plot([-.86,3.65],[0,0],color=gray,lw=1)
for x in [0,2.8]:
    b.plot([x,x],[-1.11,1.24],color=green,ls=(0,(4,2)),lw=1.5)
    b.scatter(x,0,color=ink,s=34,zorder=4)
    b.plot([x+.10,x+.10,x],[0,.10,.10],lw=.9,c=gray)
b.text(-.16,-.21,'$A$',ha='right',va='top',fontsize=9)
b.text(2.96,-.21,'$B$',ha='left',va='top',fontsize=9)
b.text(1.40,.17,'line of centers',ha='center',color=gray,fontsize=8)
b.set_title('Two positive-mass centers',fontsize=10,pad=4)
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.03,wspace=.10)
meta={'Title':'Sphere fibers and the orthogonality obstruction','Author':'Alexander Tolmachev'}
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata=dict(meta,CreationDate=datetime(2026,12,27,tzinfo=timezone.utc)))
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata=meta)
