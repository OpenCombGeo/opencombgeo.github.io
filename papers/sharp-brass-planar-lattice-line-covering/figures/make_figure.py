"""Illustrate the exact sharp example; no numerical proof depends on the figure."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

out=Path(__file__).resolve().parent
S=[(0,0),(1,1),(1,2),(2,1),(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]
vertices=[(0,0),(4,2),(2,4)]
fig,axes=plt.subplots(1,2,figsize=(7.1,3.55),layout='constrained')
for ax in axes:
    ax.add_patch(Polygon(vertices,closed=True,facecolor='#e4edf5',edgecolor='#45566a',linewidth=1.6,zorder=1))
    ax.set_xlim(-.48,4.48);ax.set_ylim(-.48,4.48);ax.set_aspect('equal')
    ax.set_xticks(range(5));ax.set_yticks(range(5));ax.grid(True,color='#dfe3e8',linewidth=.65,zorder=0)
    ax.set_xlabel('x');ax.set_ylabel('y');ax.tick_params(length=0,color='#9ba9b4',labelsize=9)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.scatter(*zip(*S),color='#142e43',s=30,zorder=5,linewidth=.55,edgecolors='white')
for x in [2]:
    axes[0].axvline(x,color='#c14c41',linewidth=1.6,zorder=3)
    axes[0].axhline(x,color='#c14c41',linewidth=1.6,zorder=3)
axes[0].plot([-.48,4.48],[-.48,4.48],color='#c14c41',linewidth=1.6,zorder=3)
axes[0].set_title('Three lines',fontsize=12,fontweight='semibold')
for x in range(5):axes[1].axvline(x,color='#c14c41',linewidth=1.5,zorder=3)
axes[1].set_title('Five parallel lines',fontsize=12,fontweight='semibold')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
plt.close(fig)
