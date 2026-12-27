from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(8,2.7),gridspec_kw={'width_ratios':[1,1.35]})
ax=axs[0]
blue='#246386'; red='#b23f3d'; grey='#53606a'
for y in [-.8,.8]:
    for z in [-.8,.8]:
        ax.plot([0,2],[y,z],color=blue,lw=1.5,alpha=.72)
for x,name in [(0,'$z$'),(2,'$z\\prime$')]:
    ax.plot([x,x],[-.8,.8],color=red,lw=2.1)
    ax.scatter([x,x],[-.8,.8],s=28,c=red,zorder=3)
    ax.scatter([x],[0],s=30,c=grey,zorder=4)
    ax.annotate(name,(x,0),xytext=(-15 if x==0 else 8,-4),textcoords='offset points',fontsize=12)
ax.plot([0,2],[0,0],ls='--',color=grey,lw=1)
ax.set(xlim=(-.48,2.48),ylim=(-1.28,1.28),aspect='equal',title='Midpoint recovery')
ax.axis('off')
ax=axs[1]
# Incidence 1: ports +/-1, +/-2; R=3 (the D0=1 example).
for x in [0,2.3]:
    ys=list(range(-3,4))
    ax.plot([x]*7,ys,c=grey,lw=1.8,zorder=2)
    ax.scatter([x]*7,ys,s=18,c=grey,zorder=4)
    ax.scatter([x],[0],s=35,facecolors='white',edgecolors=grey,zorder=5)
    con=FancyArrowPatch((x,-3),(x,3),connectionstyle='arc3,rad='+str(-.33 if x==0 else .33),arrowstyle='-',lw=1.3,linestyle='--',color=grey)
    ax.add_patch(con)
for s,t in zip([1,2,-1,-2],[-2,1,2,-1]):
    ax.plot([0,2.3],[s,t],c=blue,lw=1.3,zorder=1)
    ax.scatter([0,2.3],[s,t],s=22,c=blue,zorder=3)
ax.annotate('$p_v$',(0,0),xytext=(-24,-4),textcoords='offset points',fontsize=10)
ax.annotate('$p_w$',(2.3,0),xytext=(8,-4),textcoords='offset points',fontsize=10)
ax.set(xlim=(-1.6,3.8),ylim=(-3.5,3.5),title='Stretched cycles and four ports')
ax.axis('off')
for a in axs:a.title.set_fontsize(11)
fig.tight_layout(pad=.5)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=180,bbox_inches='tight',facecolor='white')

