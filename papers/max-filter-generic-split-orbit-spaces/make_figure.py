from pathlib import Path
from datetime import datetime, timezone
from math import sqrt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.1,3.8),layout='constrained')
ax.set_aspect('equal')
x=(1.0,0.0); y=(0.0,1.0); b=(1/sqrt(2),1/sqrt(2))
def arrow(endpoint,color,lw=2.1,style='-'):
    ax.annotate('',xy=endpoint,xytext=(0,0),arrowprops=dict(arrowstyle='-|>',lw=lw,color=color,linestyle=style,mutation_scale=12),zorder=4)
ax.plot([-0.16,1.13],[-0.16,1.13],ls='--',color='#8ba8a4',lw=1.2,zorder=1)
ax.plot([0,1],[1,0],ls=':',color='#929aa4',lw=1.4,zorder=1)
arrow(x,'#20313a'); arrow(y,'#20313a'); arrow(b,'#397e74',2.5)
arrow((.62,-.62),'#7a8591',1.8)
ax.plot([.12,.24,.12],[.12,0,-.12],color='#7a8591',lw=1.0,zorder=2)
ax.scatter([0],[0],s=15,color='#20313a',zorder=6)
ax.text(-.06,-.07,'$0$',ha='right',va='top',fontsize=12)
ax.text(1.055,-.015,'$x$',ha='left',va='center',fontsize=14)
ax.text(-.025,1.04,'$gy$',ha='right',va='bottom',fontsize=14)
ax.text(.71,.81,'$b_g=(x+gy)/\\sqrt{2}$',ha='left',va='bottom',fontsize=13,color='#306c64')
ax.text(.67,-.61,'$x-gy$',ha='left',va='center',fontsize=13,color='#5f6971')
ax.set_xlim(-.30,1.96);ax.set_ylim(-.80,1.32);ax.axis('off')
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(root/'figure-1.png',dpi=180)
plt.close(fig)
