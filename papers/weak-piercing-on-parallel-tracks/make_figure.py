"""Closed three-track construction of Lemma 4, not the half-open tiling."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig=plt.figure(figsize=(8,2.85))
ax=fig.add_axes([0,0,1,1])
ax.set(xlim=(-.75,9.6),ylim=(-.02,3.8))
ax.axis('off')
colors=dict(A='#204d80',B='#007269',C='#9d4418',D='#75417d')
for row,(centers,leaves) in enumerate([('AC','BD'),('BD','CA'),('AB','CD')]):
    y=2.7-1.25*row
    ax.text(-.4,y+.43,str(row+1),ha='center',va='center',size=15,color='#243343')
    for col,(center,leaf) in enumerate(zip(centers,leaves)):
        x=.07+col*5.05
        ax.add_patch(Rectangle((x,y+.5),4.4,.4,color=colors[center],lw=0))
        ax.text(x+2.2,y+.70,center,ha='center',va='center',size=14,color='white',weight='bold')
        for j in range(3):
            s=x+.18+1.4*j
            ax.add_patch(Rectangle((s,y),1.24,.4,color=colors[leaf],lw=0))
            ax.text(s+.62,y+.2,leaf+'₁₂₃'[j],ha='center',va='center',size=14,color='white')
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=200)
