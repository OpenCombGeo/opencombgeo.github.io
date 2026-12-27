from pathlib import Path
import numpy as np
from itertools import combinations
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={'width_ratios':[1,1.2]})
ax=axs[0]
phi=np.linspace(-np.pi/2,np.pi/2,6)
xy=np.c_[.75*np.cos(phi)-.5,.92*np.sin(phi)]
left=np.array([[-1.28,-.43],[-1.28,.43]])
for coord in xy:
    for pt in left:
        ax.plot([coord[0],pt[0]],[coord[1],pt[1]],color='#9aa9b0',lw=.8,zorder=1)
ax.plot(left[:,0],left[:,1],color='#c05437',lw=2.3,zorder=2)
pairs=list(combinations(range(4),2))
for i in range(len(xy)):
    for j in range(i+1,len(xy)):
        if set(pairs[i]) & set(pairs[j]):
            ax.plot(xy[[i,j],0],xy[[i,j],1],color='#285c78',lw=1.1,zorder=2)
ax.scatter(*xy.T,s=34,c='#285c78',zorder=3)
ax.scatter(*left.T,s=70,c='#c05437',zorder=3)
ax.text(-1.28,.63,r'$K_2$',ha='center',color='#c05437',fontsize=12)
ax.text(-.18,1.06,r'$T_r$ (core excerpt)',ha='center',color='#285c78',fontsize=12)
ax.text(-.73,-1.23,r'$G_r=T_r\vee K_2$',ha='center',fontsize=13)
ax.set(xlim=(-1.8,.65),ylim=(-1.44,1.35),aspect='equal');ax.axis('off')
ax=axs[1]
r=np.arange(9,24)
ax.plot(r,r*(r-1)/2,'o-',lw=2,ms=4,color='#285c78',label=r'Euclidean: $r(r-1)/2$')
ax.plot(r,r,'o-',lw=2,ms=4,color='#c05437',label=r'Hyperbolic: $r$')
ax.set_xlabel(r'Parameter $r$');ax.set_ylabel('Minimum dimension')
ax.set_xticks([9,12,15,18,21,23])
ax.grid(alpha=.22);ax.legend(loc='upper left',frameon=False,fontsize=10)
ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',facecolor='white')
