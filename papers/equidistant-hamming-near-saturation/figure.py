from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(__file__).parent
rows=[(x,y,(x+y)%3,(x+2*y)%3) for y in range(3) for x in range(3)]
missing=[0,1]
kept=[r for i,r in enumerate(rows) if i not in missing]
gone=[rows[i] for i in missing]
arr=np.array(kept+gone)
deficits=3-np.array([[sum(row[j]==a for row in kept) for j in range(4)] for a in range(3)])
fig,axes=plt.subplots(1,2,figsize=(7.8,4.0),gridspec_kw={'width_ratios':[1.25,1]})
ax=axes[0]
for i,r in enumerate(arr):
    for j,k in enumerate(r):
        face='#e5eef5' if i<len(kept) else '#f7d8ce'
        ax.add_patch(Rectangle((j-.46,i-.43),.92,.86,lw=0,fc=face))
        ax.text(j,i,str(k),ha='center',va='center',color='#244761' if i<len(kept) else '#a63e2a',fontsize=12)
ax.axhline(6.5,color='#a63e2a',ls='--',lw=1)
ax.set_xticks(range(4),['$x$','$y$','$x+y$','$x+2y$'])
ax.xaxis.tick_top();ax.tick_params(axis='x',length=0)
ax.set_yticks([3,7.5],['Given words','Missing words'])
ax.tick_params(axis='y',length=0,labelsize=10)
ax.set(xlim=(-.55,3.55),ylim=(8.55,-.6),aspect='equal');ax.set_title('Ternary simplex example',pad=27,color='#244761')
for spine in ax.spines.values():spine.set_visible(False)
ax=axes[1]
for i in range(3):
    for j in range(4):
        k=deficits[i,j]
        face=['#f0f3f5','#dceadf','#f7d8ce'][k]
        ax.add_patch(Rectangle((j-.46,i-.43),.92,.86,lw=0,fc=face))
        ax.text(j,i,str(k),ha='center',va='center',color='#244761',fontsize=12)
ax.set_xticks(range(4),['$x$','$y$','$x+y$','$x+2y$']);ax.xaxis.tick_top()
ax.set_yticks(range(3),['Symbol 0','Symbol 1','Symbol 2']);ax.tick_params(length=0,labelsize=10)
ax.set(xlim=(-.55,3.55),ylim=(2.65,-.65),aspect='equal');ax.set_title('Missing symbol counts',pad=27,color='#244761')
for spine in ax.spines.values():spine.set_visible(False)
fig.tight_layout()
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',facecolor='white')
