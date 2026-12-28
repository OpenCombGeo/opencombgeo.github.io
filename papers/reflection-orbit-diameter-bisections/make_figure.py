"""Illustrate the exact B2 bisection; purely geometric illustration."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6,4.7),layout='constrained')
blue='#dcebf7';gold='#fff1cf'
# Sign of x+y: the largest-magnitude coordinate has that sign
P=[(3,1),(1,3),(-1,3),(-3,1),(-3,-1),(-1,-3),(1,-3),(3,-1)]
pos=[(3,1),(1,3),(-1,3),(-2,2),(2,-2),(3,-1)]
neg=[(-2,2),(-3,1),(-3,-1),(-1,-3),(1,-3),(2,-2)]
for xy,c in ((pos,blue),(neg,gold)):
 ax.add_patch(Polygon(xy,facecolor=c,edgecolor='none'))
Q=np.array(P+[P[0]])
ax.plot(Q[:,0],Q[:,1],color='#243247',lw=1.6)
# Chamber walls, clipped analytically to the polygon
for x,y in [((0,-3),(0,3)),((-3,0),(3,0)),((-2,-2),(2,2))]:
 ax.plot((x[0],y[0]),(x[1],y[1]),ls='--',lw=.8,color='#8b9198',zorder=1)
ax.plot([-2,2],[2,-2],color='#405665',lw=1.7)
# Simple-reflection neighboring vertices w a and w s_2 a, and the matched mates.
mid=(-2,2);v=(-1,3);v2=(-3,1);mv=(1,-3);mv2=(3,-1)
for q in (mv,mv2):
 ax.plot([mid[0],q[0]],[mid[1],q[1]],color='#923e28',lw=1.3,ls=':')
for q in (v,v2,mv,mv2,mid):
 ax.scatter(*q,s=33,c='#243247' if q!=mid else '#923e28',zorder=5)
for q,c,offset in ((v,'$v$',(-5,7)),(v2,"$v'$",(-15,0)),(mv,'$-v$',(0,-15)),(mv2,"$-v'$",(6,-4)),(mid,'$z$',(-13,8))):
 ax.annotate(c,q,xytext=offset,textcoords='offset points',fontsize=12)
ax.text(-.6,.77,r'$G(z+v)=G(z+v^{\prime})=34$',color='#923e28',fontsize=11,rotation=-33)
ax.text(1.75,2.7,'Piece 1',color='#325c85',fontsize=11)
ax.text(-3.55,-2.5,'Piece 2',color='#8c681c',fontsize=11)
ax.set(xlim=(-3.85,3.8),ylim=(-3.65,3.65),aspect='equal',xticks=range(-3,4),yticks=range(-3,4),xlabel='$x_1$',ylabel='$x_2$')
for sp in ('top','right'):ax.spines[sp].set_visible(False)
ax.tick_params(labelsize=9,length=3,color='#777777')
fig.savefig(p/'figure-1.png',dpi=180)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
