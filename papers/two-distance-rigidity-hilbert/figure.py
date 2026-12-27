from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.3,2.4))
left,right=0,3.8
for x in [left,right]:
    ax.add_patch(Ellipse((x,0),1.25,2.35,angle=0,fill=False,ls='--',lw=1,color='#9daab0'))
    ax.plot(x,0,'o',color='#203f49',ms=4)
a=(left+.28,.91); c=(right-.25,-.84)
ax.plot(*a,'o',color='#367985',ms=5); ax.plot(*c,'o',color='#a25742',ms=5)
ax.plot([left,a[0]],[0,a[1]],color='#367985',lw=1.5)
ax.plot([right,c[0]],[0,c[1]],color='#a25742',lw=1.5)
ax.plot([left,right],[0,0],color='#718087',ls=':',lw=1)
ax.plot([a[0],c[0]],[a[1],c[1]],color='#203f49',lw=1.5)
ax.text(left-.16,-.19,'$x$',fontsize=10); ax.text(right+.08,.06,'$y$',fontsize=10)
ax.text((left+right)/2,.12,'$t$',ha='center',color='#718087',fontsize=10)
ax.text(a[0]-.24,a[1]+.20,'$x+sU(z)$',ha='left',color='#367985',fontsize=10)
ax.text(c[0]-.09,c[1]-.23,'$y+sU(w)$',ha='right',color='#a25742',fontsize=10)
ax.text((a[0]+c[0])/2+.05,(a[1]+c[1])/2-.28,r'$\ell\in\{r,s\}$',ha='center',color='#203f49',fontsize=10)
ax.text(left-.17,.48,'$s$',ha='right',color='#367985',fontsize=10)
ax.text(right+.2,-.55,'$s$',ha='left',color='#a25742',fontsize=10)
ax.set_xlim(-.86,4.66); ax.set_ylim(-1.3,1.42); ax.set_aspect('equal'); ax.axis('off')
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.12,facecolor='white')
