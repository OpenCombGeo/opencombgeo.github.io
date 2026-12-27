from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(8,2.7))
for ax in axs:
    ax.set_xlim(0,6); ax.set_ylim(0,3.8); ax.axis('off')
    for j in range(3):
        ax.add_patch(Rectangle((j*2+.18,.90),1.65,1.63,facecolor='#f1f5f7',edgecolor='#8498a7',lw=1))
        ax.text(j*2+1.005,.63,f'Block {j+1}',ha='center',va='center',fontsize=10,color='#365466')
ax=axs[0]
for j in [0,2]:
    ax.add_patch(Circle((j*2+1.005,1.72),.115,color='#315a76'))
ax.text(3,3.25,'One dimension in each of two blocks',ha='center',fontsize=12,color='#243e52')
ax.text(3,.14,'Two agreeing projective evaluations',ha='center',fontsize=10,color='#243e52')
ax=axs[1]
ax.add_patch(Rectangle((2.44,1.15),1.10,1.13,facecolor='#d9e8ef',edgecolor='#315a76',lw=1.3))
for x,y in [(2.66,1.46),(3.34,1.46),(3.0,2.01)]:
    ax.add_patch(Circle((x,y),.06,color='#315a76'))
ax.text(3,1.23,r'$\cdots$',ha='center',fontsize=11,color='#315a76')
ax.text(3,3.25,'Two dimensions in a single block',ha='center',fontsize=12,color='#243e52')
ax.text(3,.14,r'$q+1$ agreeing projective evaluations',ha='center',fontsize=10,color='#243e52')
fig.tight_layout(pad=.4,w_pad=1.3)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',facecolor='white')
