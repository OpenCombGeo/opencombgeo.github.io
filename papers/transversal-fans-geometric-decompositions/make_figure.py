"""Three concurrent cuts and the induced edge weights."""
import math
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
mpl.rcParams.update({'pdf.fonttype':42, 'font.family':'DejaVu Sans'})
fig,axes=plt.subplots(1,2,figsize=(7.1,3.35))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.04)
def xy(i,r):
    a=math.radians(60*i)
    return r*math.cos(a),r*math.sin(a)
colors=['#256488','#b54f36','#34755d']
for ax in axes:
    ax.set(aspect='equal',xlim=(-1.12,1.12),ylim=(-1.12,1.12))
    ax.axis('off')
    for i in range(6):
        ax.add_patch(Wedge((0,0),1,60*i-30,60*i+30,color=colors[i%3],alpha=.10,lw=0))
        ax.plot([0,xy(i+.5,1.07)[0]],[0,xy(i+.5,1.07)[1]],color='#555555',lw=1)
        if ax is axes[0]: axes[0].text(*xy(i,.67),['$X_1$','$Y_2$','$X_3$','$Y_1$','$X_2$','$Y_3$'][i],
                     fontsize=15,ha='center',va='center',color=colors[i%3])
    ax.plot(0,0,'o',color='#444444',ms=4)
ax=axes[1]
for i in range(1,6):
    p=xy(0,.66)
    q=xy(i,.66)
    shade='#777777' if i in (1,5) else colors[0]
    ax.plot([p[0],q[0]],[p[1],q[1]],color=shade,lw=1.6,ls='--' if i in (1,5) else '-')
    ax.plot(*q,'o',ms=5,color=shade)
    ax.text(*xy(i,.86),['','$0$','$1/3$','$2/3$','$1/3$','$0$'][i],
            ha='center',va='center',size=12,color=shade)
ax.plot(*p,'o',color=colors[0],ms=7)
ax.text(.83,0,'$X_1$',size=13,color=colors[0],ha='center',va='center')
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
