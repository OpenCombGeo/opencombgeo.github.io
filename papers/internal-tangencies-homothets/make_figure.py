"""Reproduce the two views of a four-member family in Figure 1."""
from pathlib import Path
import tempfile, os
base = Path(__file__).resolve().parent
cache = tempfile.TemporaryDirectory(dir=base)
os.environ['MPLCONFIGDIR'] = cache.name
os.environ['XDG_CACHE_HOME'] = cache.name
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.95))
colors=['#13516d','#168274','#ba501b','#713e80']
points=[(.75,1.15),(1.1,.65),(1.45,1.95),(2,1.72)]
for i,((x,y),c) in enumerate(zip(points,colors)):
    a.plot([1,-x-y,1,1],[x,x,-1-y,x],color=c,lw=1.6)
    a.text(-x-y-.14,x, 'ABCD'[i],ha='right',va='center',color=c,weight='bold')
    b.scatter(x,y,color=c,s=48,zorder=3)
    b.text(x-.08,y+.03,'ABCD'[i],color=c,ha='right',weight='bold')
a.scatter(0,0,s=15,color='#233842')
a.text(.09,-.08,'0',ha='left',va='top')
a.text(1.13,-.45,'$x_1=1$',rotation=90,ha='left',va='center')
a.axis('off')
a.set_aspect('equal')
for x,y in points[:2]:
    for u,v in points[2:]:
        b.plot([x,u],[y,v],color='#768794',lw=1.25,zorder=1)
b.spines[['top','right']].set_visible(False)
b.set(xlim=(.35,2.2),ylim=(.35,2.2),xticks=[.5,1,1.5,2],yticks=[.5,1,1.5,2])
b.set_aspect('equal')
b.text(2.23,.35,'$s_2$',va='center')
b.text(.35,2.23,'$s_3$',ha='center')
fig.subplots_adjust(left=.02,right=.96,bottom=.12,top=.9,wspace=.24)
fig.savefig(base/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(base/'figure-1.png',dpi=280)
