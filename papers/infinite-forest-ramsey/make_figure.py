"""Generate explanatory geometry illustrating the common-neighbor step."""
import math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":11,"pdf.fonttype":42})
fig,ax=plt.subplots(figsize=(6.1,3.8))
centers=[(-.34,-.16),(-.10,.10),(.16,-.06),(.31,.17)]
centers=[np.array(x) for x in centers]
y=centers[3]+np.array([.78,math.sqrt(1-.78**2)])
red='#9c3d35'
blue='#1c5d85'
teal='#587b75'
for j,x in enumerate(centers):
    ax.add_patch(Circle(x,1,fill=False,color=teal,alpha=.72,linewidth=1.05))
    ax.scatter(*x,s=25,color=red,zorder=4)
    d=y-x
    norm=np.linalg.norm(d)
    m=(y+x)/2
    z=m+math.sqrt(1-norm**2/4)*np.array([-d[1],d[0]])/norm
    ax.scatter(*z,color=blue,s=26,zorder=6)
    ax.plot([y[0],z[0]],[y[1],z[1]],linestyle=':',color=blue,linewidth=.7,alpha=.55)
ax.add_patch(Circle(y,1,fill=False,edgecolor=blue,linewidth=1.4,linestyle=(0,(4,2)),alpha=.85))
ax.scatter(*y,s=40,color=blue,zorder=7)
ax.annotate(r'$y$',y,xytext=(8,9),textcoords='offset points',color=blue,fontsize=13)
ax.annotate(r'$C(y)$',(y[0]+.72,y[1]+.69),xytext=(4,4),textcoords='offset points',fontsize=12,color=blue)
ax.annotate(r'$x_i$',centers[0],xytext=(-18,-13),textcoords='offset points',color=red,fontsize=12)
ax.annotate(r'$C(x_i)$',(-.95,-.91),xytext=(-16,-5),textcoords='offset points',color=teal,fontsize=12)
ax.set_xlim(-1.55,2.18);ax.set_ylim(-1.38,1.9);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo figure generator'})
