import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
from datetime import datetime, timezone
root=Path(__file__).parent
fig,axes=plt.subplots(1,4,figsize=(8,2.1))
for ax,(title,pos,edges,multi) in zip(axes,[
 ('Triangle',[(0,0),(1,0),(.5,.8),(.5,-.65)],[(0,1),(1,2),(2,0)],None),
 ('Three-edge star',[(.5,0),(-.15,.7),(.5,-.8),(1.15,.7)],[(0,1),(0,2),(0,3)],None),
 ('Four-cycle',[(0,0),(1,0),(1,.85),(0,.85)],[(0,1),(1,2),(2,3),(3,0)],None),
 (r'Middle multiplicity $\geq 2$',[(-.1,.7),(.4,-.05),(.9,-.05),(1.4,.7)],[(0,1),(1,2),(2,3)],(1,2)),
]):
 for u,v in edges:
  x,y=zip(pos[u],pos[v]); ax.plot(x,y,color='#31404a',lw=1.6,zorder=1)
  if (u,v)==multi: ax.plot(x,[z+.075 for z in y],color='#31404a',lw=1.6,zorder=1)
 ax.scatter(*zip(*pos),s=125,c='#d9e8e4',edgecolor='#335f58',linewidth=1,zorder=2)
 ax.set_title(title,fontsize=9); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-.35,1.65);ax.set_ylim(-.9,1.04)
fig.subplots_adjust(left=.01,right=.99,top=.85,bottom=.02,wspace=.10)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
