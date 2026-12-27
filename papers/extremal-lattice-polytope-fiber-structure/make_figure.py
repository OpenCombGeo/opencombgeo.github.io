import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,ax=plt.subplots(figsize=(7.5,3.8))
s1=(-1,0);s2=(1,0);up=(.58,1);down=(-.22,-1)
points=[s1,up,s2,down]
ax.add_patch(Polygon(points,closed=True,facecolor='#e8f0f3',edgecolor='#386680',lw=2.2))
ax.plot([-1,1],[0,0],lw=3,color='#235b79',solid_capstyle='round')
for r in [.36,.68]:
    y=r
    center=r*up[0]
    l=center-(1-r); h=center+(1-r)
    ax.plot([l,h],[y,y],color='#af4d55',lw=2.2,solid_capstyle='round')
    ax.plot(center,y,'o',color='#af4d55',ms=4)
    if r==.36:
        ax.annotate(r'$P_{rq}$',xy=((l+h)/2,y),xytext=(1.34,.40),arrowprops=dict(arrowstyle='->',color='.35'),fontsize=12,va='center')
        ax.annotate(r'$r f(q)$',xy=(center,y),xytext=(.02,.67),arrowprops=dict(arrowstyle='->',color='.35'),fontsize=11,ha='center')
ax.plot([0,up[0]],[0,1],color='.5',ls='--',lw=1)
ax.scatter([-1,1,up[0],down[0]],[0,0,1,-1],s=40,color='#235b79',zorder=4)
ax.text(-1.06,-.12,r'$S$',fontsize=13,color='#235b79')
ax.text(up[0]+.10,1.02,r'$(f(q),q)$',fontsize=12)
ax.text(down[0]-.05,-1.16,r'lower lift',ha='center',fontsize=10,color='.35')
ax.annotate('',xy=(1.92,1),xytext=(1.92,-1),arrowprops=dict(arrowstyle='<->',color='.45',lw=1.5))
ax.text(2.04,0,r'$Q$',fontsize=12,va='center')
ax.axvline(0,color='.8',lw=.8,zorder=0)
ax.set_xlim(-1.35,2.38);ax.set_ylim(-1.3,1.25)
ax.set_aspect('equal');ax.axis('off')
fig.tight_layout(pad=.5)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
