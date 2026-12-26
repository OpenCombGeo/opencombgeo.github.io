"""Reproduce the two-panel hidden-translate schematic."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
import numpy as np
from pathlib import Path
out=Path(__file__).resolve().parent
dark="#004646"; light="#78ada7"; soft="#cce4de"; orange="#ad5d27"
fig,axs=plt.subplots(1,2,figsize=(8,3.55),constrained_layout=True)
ax=axs[0]
K=np.array([[.12,.18],[.91,.08],[1.00,.66],[.63,1.02],[.13,.91],[-.09,.53]])
center=K.mean(axis=0)
ax.add_patch(Polygon(K,closed=True,facecolor="#f4f8f6",edgecolor=dark,lw=2))
for frac,shift,col in [(.69,(-.03,.03),light),(.88,(.015,-.01),dark)]:
 Q=center+frac*(K-center)+np.array(shift)
 ax.add_patch(Polygon(Q,closed=True,fill=False,edgecolor=col,lw=1.35,linestyle='--' if frac==.69 else '-'))
 points=np.vstack([Q, (Q+np.roll(Q,-1,axis=0))/2,center+np.array(shift)])
 ax.scatter(*points.T,s=16 if frac==.69 else 22,c=col,zorder=3,edgecolors="white",linewidth=.45)
ax.text(.42,1.11,"Hidden translate",color=dark,ha="center",fontsize=12,weight="bold")
ax.text(.42,-.07,"Successively finer point sets",ha="center",fontsize=10,color="#263b40")
ax.set(xlim=(-.2,1.14),ylim=(-.15,1.2),aspect='equal');ax.axis('off')
ax=axs[1]
boxes=[(-.00,-.00,.50),(-.375,0,.875),(-.375,-.09375,.96875),(-.3984375,-.09375,.9921875)]
cols=["#a2c4bd","#76a69d","#337b71",dark]
for k,(x,y,side) in enumerate(boxes):
 ax.add_patch(Rectangle((x,y),side,side,fill=False,lw=1.4 if k<3 else 2,edgecolor=cols[k],linestyle='--' if k<3 else '-'))
 if k==1:xy=(x+side,y+side)
 elif k==2:xy=(x,y)
 elif k==3:xy=(x,y+side)
 else:xy=None
 if xy:
  ax.scatter(*xy,s=58,color=orange,zorder=5,edgecolors='white',linewidth=.75)
  off={1:(.025,.075),2:(-.04,-.055),3:(-.045,.06)}[k]
  ax.annotate(f"$p_{k}$",xy,xytext=(xy[0]+off[0],xy[1]+off[1]),fontsize=11,color=orange,
              ha='left' if off[0]>0 else 'right',va='center')
ax.text(.1,1.03,"Random nested cubes",color=dark,ha="center",fontsize=12,weight="bold")
ax.text(.1,-.20,"A vertex request at each step",ha="center",fontsize=10,color="#263b40")
ax.set(xlim=(-.56,.81),ylim=(-.28,1.12),aspect='equal');ax.axis('off')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
