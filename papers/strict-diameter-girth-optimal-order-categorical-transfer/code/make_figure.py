"""Schematic 3 x 3 categorical power of K3. Not a proof certificate."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from itertools import product,combinations
import datetime as dt
from matplotlib.patches import FancyArrowPatch
p=Path(__file__).resolve().parents[1]
v=list(product(range(3),repeat=2))
edges=[(a,b) for a,b in combinations(v,2) if a[0]!=b[0] and a[1]!=b[1]]
keep=set(v)-{(0,2),(2,0),(1,1)}
col='#356f83';gray='#b3bdc1';orange='#cb7836'
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8))
fig.subplots_adjust(left=.07,right=.97,bottom=.24,top=.89,wspace=.25)
for ax,right in zip(axs,[False,True]):
    active=keep if right else set(v)
    for a,b in edges:
        if a not in active or b not in active:continue
        highlight=not right and a[0]==a[1] and b[0]==b[1]
        bend=.22 if abs(a[0]-b[0])==2 and abs(a[1]-b[1])==2 else 0
        ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-',connectionstyle=f'arc3,rad={bend}',
                     color=orange if highlight else gray,lw=2.2 if highlight else .95,
                     alpha=.95 if highlight else .7,zorder=1,shrinkA=0,shrinkB=0))
    for a in v:
        if a not in active:
            ax.scatter(*a,s=145,marker='x',color='#a1a1a1',lw=1.6,zorder=4)
        else:
            c=orange if not right and a[0]==a[1] else col
            ax.scatter(*a,s=170,facecolor=c,edgecolor='white',linewidth=1,zorder=3)
    ax.set_xticks([0,1,2],labels=['a','b','c'])
    ax.set_yticks([0,1,2],labels=['a','b','c'])
    ax.set_xlim(-.43,2.43);ax.set_ylim(-.43,2.43);ax.set_aspect('equal')
    ax.tick_params(length=0,pad=3,labelsize=10)
    ax.set_xlabel('first coordinate',labelpad=2)
    if not right:ax.set_ylabel('second coordinate',labelpad=3)
    for s in ax.spines.values():s.set_visible(False)
    ax.set_title('Categorical power' if not right else 'Induced subgraph',fontsize=12,fontweight='semibold',pad=6)
    x=(ax.get_position().x0+ax.get_position().x1)/2
    fig.text(x,.055,'orange: diagonal copy' if not right else 'crosses: deleted vertices',
             color=orange if not right else '#666666',ha='center',fontsize=9)
fig.savefig(p/'figures/categorical-transfer.pdf',metadata={'CreationDate':dt.datetime(2026,12,28,tzinfo=dt.timezone.utc),'ModDate':dt.datetime(2026,12,28,tzinfo=dt.timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
