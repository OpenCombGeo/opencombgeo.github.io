from pathlib import Path
from datetime import datetime, timezone
from itertools import product
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(7,3.2))
vertices=list(product(range(2),repeat=3))
proj=lambda a: np.array([a[0]+.43*a[1],a[2]+.32*a[1]])
edges=[(a,b) for a in vertices for b in vertices if a<b and sum(abs(x-y) for x,y in zip(a,b))==1]
parallel=[((x,y,0),(x,y,1)) for x,y in product(range(2),repeat=2)]
mixed=[((0,y,0),(1,y,0)) for y in range(2)]+[((x,0,1),(x,1,1)) for x in range(2)]
colors=['#1b7670','#b04b32','#715897','#365d90']
for ax,cores,title in zip(axs,[parallel,mixed],['Four parallel edges','Two directions on opposite faces']):
 for a,b in edges:
  p,q=proj(a),proj(b);ax.plot([p[0],q[0]],[p[1],q[1]],color='#a7b0b4',lw=1,zorder=1)
 for (a,b),c in zip(cores,colors):
  p,q=proj(a),proj(b);u=p+.17*(q-p);v=p+.83*(q-p)
  ax.plot([u[0],v[0]],[u[1],v[1]],color=c,lw=3,zorder=2)
  pts=np.array([p+t*(q-p) for t in np.linspace(.17,.83,6)])
  ax.scatter(*pts.T,s=17,facecolor=c,edgecolor='white',linewidth=.4,zorder=3)
 ax.set(aspect='equal',xlim=(-.13,1.58),ylim=(-.12,1.44));ax.axis('off');ax.set_title(title,fontsize=11,color='#25343b')
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.88,wspace=.10)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
