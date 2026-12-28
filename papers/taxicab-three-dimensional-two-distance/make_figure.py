"""Draw the known 19-point checkerboard configuration; explanatory only."""
from pathlib import Path
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from datetime import datetime, timezone
root=Path(__file__).resolve().parent
vertices=np.array([s*2*np.eye(3)[i] for i in range(3) for s in (-1,1)])
edges=[(i,j) for i,j in itertools.combinations(range(6),2) if np.dot(vertices[i],vertices[j])==0]
midpoints=np.array([(vertices[i]+vertices[j])/2 for i,j in edges])
# Orthographic projection along a generic direction, without unused margins.
el,az=np.deg2rad(18),np.deg2rad(22)
right=np.array([-np.sin(az),np.cos(az),0.])
up=np.array([-np.sin(el)*np.cos(az),-np.sin(el)*np.sin(az),np.cos(el)])
project=lambda x: np.array(x)@np.column_stack([right,up])
fig,ax=plt.subplots(figsize=(5.4,3.8),dpi=220)
for i,j in edges:
    ax.plot(*project(vertices[[i,j]]).T,color='#9bacb8',lw=1.3,zorder=1)
ax.scatter(*project(midpoints).T,s=34,color='#d27932',edgecolors='white',linewidths=.65,zorder=3)
ax.scatter(*project(vertices).T,s=51,color='#20435f',edgecolors='white',linewidths=.7,zorder=4)
ax.scatter(0,0,s=39,color='#20242a',edgecolors='white',linewidths=.65,zorder=5)
ax.set_aspect('equal'); ax.set_xlim(-2.0,2.0);ax.set_ylim(-2.03,2.03);ax.set_axis_off()
ax.set_position([.03,.12,.94,.87])
handles=[Line2D([0],[0],marker='o',color='none',markerfacecolor=c,markeredgecolor='white',markersize=7,label=t) for c,t in [('#20435f','6 vertices'),('#d27932','12 midpoints'),('#20242a','1 center')]]
fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.04),ncol=3,frameon=False,fontsize=9,handletextpad=.1,columnspacing=1.7)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)},bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.06)
