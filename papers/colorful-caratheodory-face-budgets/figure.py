"""Regenerate the illustrative planar examples (not a proof certificate)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.titlesize':11,'mathtext.fontset':'stix'})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.65),constrained_layout=True)
ax=axs[0]
K=np.array([[1,.2],[-.4,1],[-1,-.8]])
L=np.array([[-.8,-.6],[.88,-.6],[.88,.75],[-.8,.75]])
ax.add_patch(Polygon(L,closed=True,fc='#eae5f5',ec='#6353a1',lw=1.5,alpha=.72))
ax.add_patch(Polygon(K,closed=True,fc='#d8efeb',ec='#137971',lw=1.6,alpha=.65))
x=np.array([1,.2]); y=np.array([-.8,-.16])
ax.plot([-.8,-.8],[-.6,.75],color='#6353a1',lw=3)
ax.plot([x[0],y[0]],[x[1],y[1]],color='#333',lw=1.2,zorder=5)
ax.scatter(*x,c='#137971',s=30,zorder=6)
ax.scatter(*y,c='#6353a1',s=30,zorder=6)
ax.scatter(0,0,c='#222',s=15,zorder=7)
ax.text(-.1,-.17,r'$z$',ha='right',va='top',fontsize=12)
ax.annotate(r'$x_1$',x,xytext=(8,7),textcoords='offset points',color='#137971',fontsize=12)
ax.annotate(r'$x_2$',y,xytext=(-8,6),ha='right',textcoords='offset points',color='#6353a1',fontsize=12)
ax.text(-.38,.68,r'$K_1$',color='#137971',ha='center',fontsize=12)
ax.text(.63,-.43,r'$K_2$',color='#6353a1',ha='center',fontsize=12)
ax.set_title(r'Prescribed budgets $(1,2)$')
ax.set(xlim=(-1.22,1.22),ylim=(-.95,1.13),aspect='equal');ax.axis('off')
ax=axs[1]
tri=np.array([[-1,-.62],[1,-.62],[.1,1.]])
ax.add_patch(Polygon(tri,closed=True,fc='#f2f2f2',ec='#717171',lw=1.6))
ax.scatter(*tri.T,c='#717171',s=28)
ax.scatter(0,0,c='#222',s=24,zorder=6)
ax.annotate(r'$z$',(0,0),xytext=(8,5),textcoords='offset points',fontsize=12)
ax.plot(tri[:2,0],tri[:2,1],lw=3,color='#bd7d41')
ax.scatter(*tri[:2].T,c='#bd7d41',s=40,zorder=5)
ax.text(0,-.8,'Two selected vertex faces',ha='center',va='top',fontsize=9,color='#9a5c23')
ax.set_title(r'Insufficient total budget $2<3$')
ax.set(xlim=(-1.18,1.18),ylim=(-.98,1.14),aspect='equal');ax.axis('off')
fig.savefig(P/'figure-1.png',dpi=240,bbox_inches='tight',pad_inches=.05)
