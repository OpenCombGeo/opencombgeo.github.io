from pathlib import Path
from math import sqrt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
d=11;n=(d+1)//4;a=(d-1)//2
w=((1-d)/(1+d),2*sqrt(d)/(1+d))
wp=(w[0],-w[1])
verts=[(0.,0.)]
for count,step in [(n,w),(n,wp),(a,(1.,0.))]:
 for _ in range(count):
  x,y=verts[-1];verts.append((x+step[0],y+step[1]))
assert abs(verts[-1][0])+abs(verts[-1][1]) < 1e-10
fig,ax=plt.subplots(figsize=(6.3,2.4))
ax.plot(*zip(*verts),color='#153d42',lw=1.6,zorder=1)
ax.scatter(*zip(*verts[:-1]),s=31,c=[('#184d59' if i%2==0 else '#906539') if i<d-1 else '#838383' for i in range(d)],ec='white',lw=.7,zorder=2)
ax.text(-2.5,verts[n][1]+.25,r'$nw$',ha='center',fontsize=10)
ax.text(.01,-.23,r'$0$',ha='center',fontsize=10)
ax.text(-5,-.23,r'$-ae$',ha='center',fontsize=10)
ax.text(-.92,1.04,r'$3$',ha='center',fontsize=10,rotation=-33)
ax.text(-4.1,1.04,r'$3$',ha='center',fontsize=10,rotation=33)
ax.text(-2.5,-.31,r'$5$',ha='center',fontsize=10)
ax.set_aspect('equal');ax.set_xlim(-5.4,.4);ax.set_ylim(-.45,2.08);ax.axis('off');fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
