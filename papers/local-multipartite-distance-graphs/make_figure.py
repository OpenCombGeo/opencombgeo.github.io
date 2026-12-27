import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import product
from pathlib import Path
out=Path(__file__).parent
blue,red='#2874A6','#C0392B'
fig=plt.figure(figsize=(7.1,2.7),layout='constrained')
ax=fig.add_subplot(121,aspect='equal')
r=1/np.sqrt(2)
P=np.array([[-r,0],[r,0]]); Q=np.array([[0,-r],[0,r]])
for p,q in product(P,Q):
 ax.plot([p[0],q[0]],[p[1],q[1]],color='#555555',lw=1.1,zorder=1)
ax.plot(*P.T,color=blue,lw=2,ls='--',zorder=2)
ax.plot(*Q.T,color=red,lw=2,ls='--',zorder=2)
for X,col in [(P,blue),(Q,red)]: ax.scatter(*X.T,color=col,s=42,zorder=3)
ax.annotate('1',(-.40,-.38),xytext=(-.50,-.54),fontsize=10)
ax.set(xlim=(-.90,.90),ylim=(-.90,.90),title='Planar representation');ax.axis('off')
ax=fig.add_subplot(122,projection='3d',computed_zorder=False)
r=.15;h=np.sqrt(1-2*r*r)/2
P=np.array([[-r,0,-h],[r,0,-h]])
Q=np.array([[0,-r,h],[0,r,h]])
for p,q in product(P,Q): ax.plot(*np.array([p,q]).T,color='#555555',lw=1.1,zorder=1)
for X,col in [(P,blue),(Q,red)]:
 ax.plot(*X.T,color=col,lw=2,ls='--',zorder=2)
 ax.scatter(*X.T,color=col,s=38,depthshade=False,zorder=3)
ax.plot([0,0],[0,0],[-h,h],color='#999999',lw=.8,ls=':',zorder=0)
ax.set(xlim=(-.52,.52),ylim=(-.52,.52),zlim=(-.63,.63),title='Local representation in R³')
ax.set_box_aspect((1,1,1.3));ax.view_init(elev=15,azim=-46);ax.set_axis_off()
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

