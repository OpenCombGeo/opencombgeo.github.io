from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8),gridspec_kw={'wspace':.27})
blue='#235983'; green='#21855a'; gray='#969da3'
ax=axs[0]
P=np.array([[2,2],[0,2],[-2,0],[-2,-2],[0,-2],[2,0]])
B=P/2; y=np.array([.22,.10])
ax.add_patch(Polygon(P,closed=True,facecolor='#e9edf0',edgecolor=gray,lw=1.1))
ax.add_patch(Polygon(B,closed=True,fill=False,edgecolor=gray,lw=1,linestyle='--'))
ax.add_patch(Polygon(y+B,closed=True,facecolor='#d9efdf',edgecolor=green,lw=1.5))
g=np.array([[1,0],[0,1],[-1,-1]])
for i,x in enumerate(g):
    ax.scatter(*x,c=[green if i==0 else blue],s=44,zorder=4,edgecolors='white',linewidths=.6)
    off=[(.10,-.27),(-.49,.18),(-.60,-.30)][i]
    ax.text(*(x+off),rf'$g_{i+1}\times2$',fontsize=10,color=green if i==0 else blue)
ax.scatter(*y,c=green,s=13,zorder=4)
ax.text(y[0]+.10,y[1]+.12,r'$y$',fontsize=10,color=green)
ax.text(-1.68,1.30,r'$P$',fontsize=11,color=gray)
ax.text(-1.75,-.53,r'$P/2$',fontsize=10,color=gray)
ax.text(.58,.68,r'$y+P/2$',fontsize=10,color=green)
ax.set_xlim(-2.28,2.30); ax.set_ylim(-2.25,2.25); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('(a) Generator localization',fontsize=11,fontweight='medium')
ax=axs[1]
a=np.pi/6+np.arange(6)*np.pi/3; pts=np.column_stack([np.cos(a),np.sin(a)])
pts[:,1]*=.74
top=np.array([0,1.32])
for i in range(6):
    x=pts[i]; ax.plot([x[0],top[0]],[x[1],top[1]],color=green if i in (0,3) else gray,lw=2.2 if i in (0,3) else .85,zorder=1)
for i in range(3):
    q,b=pts[i],pts[i+3]; ax.plot([q[0],b[0]],[q[1],b[1]],color=green if i==0 else blue,lw=2.2 if i==0 else 1.4,zorder=2)
ax.scatter(pts[:,0],pts[:,1],s=48,c=[green if i in (0,3) else blue for i in range(6)],edgecolors='white',linewidths=.65,zorder=3)
ax.scatter(*top,s=55,c=green,edgecolors='white',linewidths=.65,zorder=4)
ax.text(.12,1.36,'apex',fontsize=10,color=green)
ax.text(-.99,-1.02,'Highlighted clique: three vertices',fontsize=10,color=green)
ax.set_xlim(-1.22,1.22); ax.set_ylim(-1.18,1.57); ax.set_aspect('equal'); ax.axis('off')
ax.set_title('(b) Strict antipodal graph',fontsize=11,fontweight='medium')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
