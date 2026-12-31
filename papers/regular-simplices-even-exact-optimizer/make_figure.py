"""Deterministic illustration of the exact allocation phase boundary."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.1,3.8),layout='constrained')
lo,hi=4,10
rr=15
for k in range(lo,hi+1):
    for r in range(k,rr+1):
        col='#b7823d' if r<2*k-3 else '#287b72'
        ax.scatter(k,r,color=col,s=42,edgecolor='#1c3440' if r==2*k-3 else col,
                   linewidth=1.2 if r==2*k-3 else .4,zorder=3)
ax.plot([4,9],[5,15],ls='--',lw=1.1,color='#263740',alpha=.8,zorder=2)
ax.plot([4,10],[4,10],ls=':',lw=1,color='#859197',zorder=1)
ax.set_xticks(range(lo,hi+1))
ax.set_yticks(range(4,rr+1,2))
ax.set_xlabel('Simplex size $k$')
ax.set_ylabel('Number of circles $r$')
ax.set_xlim(3.55,10.45)
ax.set_ylim(3.55,15.65)
ax.grid(color='#e5ebed',lw=.65,zorder=0)
ax.set_axisbelow(True)
for sp in ('top','right'):
    ax.spines[sp].set_visible(False)
legend=[Line2D([0],[0],marker='o',color='none',markerfacecolor='#b7823d',markeredgecolor='#b7823d',label='Block size 4',markersize=7),
        Line2D([0],[0],marker='o',color='none',markerfacecolor='#287b72',markeredgecolor='#287b72',label='Block size 2',markersize=7),
        Line2D([0],[0],linestyle='--',color='#263740',label='$r=2k-3$',linewidth=1.1)]
ax.legend(handles=legend,loc='lower right',frameon=True,framealpha=.95,edgecolor='#d5dfe3',fontsize=8.5)
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(root/'figure-1.png',dpi=180)
plt.close(fig)
