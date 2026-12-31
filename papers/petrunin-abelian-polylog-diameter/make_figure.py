from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.1,3.8),layout='constrained')
ax.set_aspect('equal')
b1=(3,1);b2=(1,3);v=(2,2);top=(4,4)
for j in range(5):
    ax.plot([0,4],[j,j],color='#e7ebed',lw=.8,zorder=1)
    ax.plot([j,j],[0,4],color='#e7ebed',lw=.8,zorder=1)
ax.add_patch(Polygon([(0,0),b1,top,b2],closed=True,facecolor='#e7f2ef',alpha=.58,edgecolor='#5e8e85',linewidth=1.5,zorder=2))
for p,label,offset,ha in [((0,0),'$0$',(-.15,-.15),'right'),(b1,'$b_1$',(.12,-.17),'left'),(b2,'$b_2$',(-.15,.12),'right'),(top,'$b_1+b_2$',(.12,.12),'left')]:
    ax.scatter(*p,s=33,color='#255d55',zorder=4)
    ax.text(p[0]+offset[0],p[1]+offset[1],label,fontsize=13,ha=ha,va='center',color='#20313a')
ax.scatter(*v,s=58,color='#ad7934',zorder=5)
ax.text(v[0]-.12,v[1]-.12,'$v$',ha='right',va='top',fontsize=14,color='#8b602c')
ax.annotate('',xy=v,xytext=b1,arrowprops=dict(arrowstyle='-|>',lw=2.2,color='#ad7934',mutation_scale=12),zorder=6)
ax.text(2.62,1.76,'$v-b_1$',ha='left',va='center',fontsize=12,color='#8b602c')
ax.set_xlim(-.48,5.02);ax.set_ylim(-.48,4.52);ax.axis('off')
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(root/'figure-1.png',dpi=180)
plt.close(fig)
