from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Patch
from matplotlib.lines import Line2D

root=Path(__file__).resolve().parent
# Plane section illustrating the threshold ordering; not a numerical
# certificate or a realization by any particular homothet.
ang=np.deg2rad([90,210,330])
u=np.c_[np.cos(ang),np.sin(ang)]
a=np.array([.78,.9,.82])
b=np.array([1.62,2.1,2.82])
def clip(poly,n,t):
    new=[]
    for x,y in zip(poly,np.roll(poly,-1,axis=0)):
        f=t-n@x; g=t-n@y
        if f>=-1e-12:new.append(x)
        if (f>0 and g<0) or (f<0 and g>0):
            new.append(x+(y-x)*f/(f-g))
    return np.array(new)
def p(thresholds):
    v=np.array([[-15,-15],[15,-15],[15,15],[-15,15]],float)
    for n,t in zip(u,thresholds):v=clip(v,n,t)
    return v
fig,axs=plt.subplots(1,2,figsize=(10,4.0),gridspec_kw={'width_ratios':[1.35,1]})
ax=axs[0]
colors=['#b9d1c8','#f4c989','#abc7e5']
outer=p(b);inner=p(a)
for i in range(3):
    v=clip(outer,-u[i],-a[i])
    for j in range(i+1,3):v=clip(v,u[j],a[j])
    ax.add_patch(Polygon(v,closed=True,facecolor=colors[i],edgecolor='white',linewidth=1.2))
ax.add_patch(Polygon(inner,closed=True,facecolor='#f4f3ec',edgecolor='#5c6872',linewidth=1.2,linestyle='--'))
ax.add_patch(Polygon(outer,closed=True,fill=False,edgecolor='#243644',linewidth=1.6))
ax.text(.0,-.08,r'$P(a)$',ha='center',va='center',fontsize=12,color='#344957')
for n,t,idx in zip(u,b,range(1,4)):
    # midpoint of face of outer polygon
    vs=[v for v in outer if abs(n@v-t)<1e-8]
    cen=np.mean(vs,axis=0)
    ax.annotate(r'$b_'+str(idx)+'$',xy=cen,xytext=cen+.46*n,
        arrowprops=dict(arrowstyle='-',color='#536675',lw=.8),ha='center',va='center',fontsize=11)
ax.set_aspect('equal'); ax.autoscale_view();ax.margins(.18);ax.axis('off')
ax.legend(handles=[Patch(facecolor=colors[i],label=f'Largest index {i+1}') for i in range(3)],loc='lower center',bbox_to_anchor=(.5,-.05),ncol=3,fontsize=8,frameon=False)
ax.set_title('Ordered regions of a shell',fontsize=12,pad=14,fontweight='medium')

ax=axs[1]
ax.set_aspect('equal')
for i in range(3):
    for j in range(3):
        ok=i<=j
        color='#e3eee9' if ok else '#efefef'
        ax.add_patch(Rectangle((j,2-i),1,1,facecolor=color,edgecolor='white',linewidth=2))
        if not ok:
            ax.text(j+.5,2-i+.5,'×',ha='center',va='center',color='#8c8f93',fontsize=19)
        else:
            ax.text(j+.5,2-i+.5,'possible',ha='center',va='center',color='#36594a',fontsize=8)
for i in [0,1]:
    for j in [1,2]:
        ax.add_patch(Rectangle((j+.05,2-i+.05),.9,.9,facecolor='none',edgecolor='#567e67',linewidth=1.8))
ax.set_xlim(0,3);ax.set_ylim(0,3)
ax.set_xticks(np.arange(3)+.5,[r'$j=1$',r'$j=2$',r'$j=3$'])
ax.set_yticks(np.arange(3)+.5,[r'$i=3$',r'$i=2$',r'$i=1$'])
ax.tick_params(length=0,pad=5)
for s in ax.spines.values():s.set_visible(False)
ax.set_xlabel('Old layer index',fontsize=10,labelpad=9)
ax.set_ylabel('New layer index',fontsize=10,labelpad=9)
ax.set_title(r'Overlap requires $i\leq j$',fontsize=12,pad=14,fontweight='medium')
ax.text(1.5,-.68,r'Outlined example: $I=\{1,2\}$, $J=\{2,3\}$',ha='center',va='top',fontsize=9,color='#36594a',clip_on=False)
fig.subplots_adjust(left=.03,right=.96,bottom=.18,top=.89,wspace=.3)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

