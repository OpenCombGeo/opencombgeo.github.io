from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np

p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif', 'font.size':10})
fig, (a,b) = plt.subplots(1,2,figsize=(8.8,4.0),
    gridspec_kw={'width_ratios':[1,1.35]})
m = 50794254
grid = [(i,j) for i in range(8) for j in range(8)]
sel = [(i,j) for i,j in grid if (m >> (8*i+j))&1]
rest = [(i,j) for i,j in grid if (i,j) not in sel]
a.scatter(*zip(*rest),c='#c2cbcc',s=14,zorder=2)
a.scatter(*zip(*sel),c='#226a60',s=42,zorder=3)
a.set(xlim=(-.6,7.6),ylim=(-.6,7.6),aspect='equal',
    xticks=range(8),yticks=range(8),xlabel='$x$',ylabel='$y$')
a.set_title('Independent mask',fontsize=11)
a.grid(color='#e7eaea',lw=.6,zorder=0)
a.tick_params(labelsize=8, length=0)
for sp in a.spines.values(): sp.set_color('#aab7b9')

o=np.array([0.,0.]);u=np.array([3.,6.]);v=np.array([9.,-3.])
c=(o+u+v)/3
vertices=[o,u,v]
palette=['#cae0dc','#ead8bb','#d7dde9']
edge=['#226a60','#a47533','#526f9d']
hexagon=np.array([[1.,0.],[1.,-1.],[0.,-1.],[-1.,0.],[-1.,1.],[0.,1.]])
for i,w in enumerate(vertices):
    before=vertices[(i-1)%3]; after=vertices[(i+1)%3]
    quad=np.array([w,(w+after)/2,c,(w+before)/2])
    b.add_patch(Polygon(quad,closed=True,facecolor=palette[i],edgecolor='none',alpha=.9,zorder=1))
    b.add_patch(Polygon(w+5*hexagon,closed=True,fill=False,
                         edgecolor=edge[i],ls='--',lw=1,alpha=.72,zorder=0))
for i,w in enumerate(vertices):
    nxt=vertices[(i+1)%3]
    mid=(w+nxt)/2
    b.plot([c[0],mid[0]],[c[1],mid[1]],color='#787f81',lw=.9,zorder=2)
    b.scatter(*w,s=25,color=edge[i],zorder=4,edgecolor='white',linewidth=.5)
tri=np.array([o,u,v,o])
b.plot(tri[:,0],tri[:,1],color='#283536',lw=1.1,zorder=3)
b.scatter(*c,s=18,color='#283536',zorder=4)
b.text(-.4,-.5,'$0$',ha='right',va='top')
b.text(u[0],u[1]+.55,'$u$',ha='center',va='bottom')
b.text(v[0]+.5,v[1]-.1,'$v$',ha='left',va='center')
b.text(c[0]+.15,c[1]+.25,'$c$',ha='left',va='bottom')
b.set_aspect('equal')
b.set_xlim(-5.3,14.4);b.set_ylim(-8.2,11.3)
b.axis('off');b.set_title('Three covering balls',fontsize=11)
fig.subplots_adjust(left=.075,right=.99,top=.89,bottom=.15,wspace=.17)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight')
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
