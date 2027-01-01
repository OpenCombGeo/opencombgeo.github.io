"""Draw the five-cycle and a partition of its strong-square patterns."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig, (ax,bx)=plt.subplots(1,2,figsize=(7.1,3.3),gridspec_kw={'width_ratios':[1,1.3]})
theta=np.pi/2-2*np.pi*np.arange(5)/5
xy=np.c_[np.cos(theta),np.sin(theta)]
for i in range(5):
    u,v=xy[i],xy[(i+1)%5]
    ax.plot([u[0],v[0]],[u[1],v[1]],color='#52686d',lw=2,zorder=1)
ax.scatter(*xy.T,s=320,color='#125f69',zorder=2)
for i,(x,y) in enumerate(xy):
    ax.text(x,y,str(i),color='white',ha='center',va='center',weight='bold',zorder=3)
ax.set(xlim=(-1.28,1.28),ylim=(-1.22,1.28),aspect='equal',title='Cycle of residue labels')
ax.axis('off')
cols=['#125f69','#c5dddd','#d9e7ea','#ecd9b5','#dfc7ca']
for i in range(5):
    for j in range(5):
        c=(j-2*i)%5
        bx.add_patch(Rectangle((j-.46,i-.46),.92,.92,facecolor=cols[c],edgecolor='white'))
        if c==0:
            bx.text(j,i,'•',ha='center',va='center',color='white',fontsize=20)
bx.set(xlim=(-.55,4.55),ylim=(4.55,-.55),aspect='equal',xticks=range(5),yticks=range(5),xlabel='Second residue',ylabel='First residue',title='Partition into five translated classes')
for sp in bx.spines.values():sp.set_visible(False)
bx.tick_params(length=0)
fig.tight_layout()
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
