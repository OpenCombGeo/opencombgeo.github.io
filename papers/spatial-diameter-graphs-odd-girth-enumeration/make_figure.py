from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch
root=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7))
blue='#3267a8'
for ax in axs:
    ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.6,2.1);ax.set_ylim(-1.35,1.5)
a,b,c,d=(-.9,-.6),(0,1.1),(.9,-.6),(0,-.96)
ax=axs[0]
ax.add_patch(Polygon([a,b,c],closed=True,color='#dbe7f3',alpha=.9))
ax.plot([a[0],b[0],c[0],d[0],a[0]],[a[1],b[1],c[1],d[1],a[1]],color='#252525',lw=1.6)
ax.plot([a[0],c[0]],[a[1],c[1]],color=blue,lw=2.8)
for pt in [a,b,c,d]:ax.plot(*pt,'o',color='#252525',ms=4)
ax.text(-1.02,-.48,'$a$',ha='right');ax.text(1.02,-.48,'$c$',ha='left');ax.text(0,1.26,'$b$',ha='center');ax.text(0,-1.19,'$d$',ha='center',va='center')
ax.set_title('Marked diagonal',fontsize=11)
ax=axs[1]
import numpy as np
y=np.linspace(-.75,1,160);x=.65*np.sin(np.pi*(y+.75)/1.75)
ax.fill_betweenx(y,-x,x,color='#dbe7f3')
ax.plot(x,y,color='#252525',lw=1.6);ax.plot(-x,y,color='#252525',lw=1.6)
ax.plot([0,0],[-.75,1],'o',color='#252525',ms=4)
ax.text(0,1.15,'$b$',ha='center');ax.text(0,-1.02,r'$a=c$',ha='center')
ax.plot([-.12,.12],[-.67,-.67],color=blue,lw=3)
ax.annotate('tree occurrence',xy=(.12,-.67),xytext=(.82,-.28),fontsize=8,ha='left',arrowprops={'arrowstyle':'->','color':blue},color=blue)
ax.set_title('Digon gap',fontsize=11)
fig.tight_layout(pad=1.1)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180)
