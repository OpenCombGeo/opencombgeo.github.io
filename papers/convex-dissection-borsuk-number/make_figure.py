"""Draw the exact integer region of feasible (b,c) for illustrative n=7."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
n=7
fig,ax=plt.subplots(figsize=(5.9,3.0),layout='constrained')
pts=[(b,c) for c in range(2,n+1) for b in range(2,c+1)]
ax.fill([2,2,n],[2,n,n],color='#e4f0ed',alpha=.8,zorder=0)
ax.scatter(*zip(*pts),s=34,color='#267c78',edgecolors='white',linewidths=.55,zorder=3)
ax.scatter([n+1],[n+1],s=42,marker='D',color='#283b56',zorder=4)
ax.scatter([2],[n],s=52,marker='o',facecolors='none',edgecolors='#bf5c39',linewidths=2,zorder=6)
ax.annotate('largest gap',xy=(2,n),xytext=(3.25,7.45),fontsize=9,color='#9f4b30',arrowprops=dict(arrowstyle='-',lw=.8,color='#9f4b30'))
ax.annotate('ball',xy=(n+1,n+1),xytext=(7.1,8.48),fontsize=9,color='#283b56',ha='center',arrowprops=dict(arrowstyle='-',lw=.8,color='#283b56'))
ax.plot([1.7,8.2],[1.7,8.2],color='#70818a',ls='--',lw=.8,zorder=1)
ax.set(xlim=(1.5,8.65),ylim=(1.55,8.8),xticks=range(2,9),yticks=range(2,9),xlabel='Ordinary number $b$',ylabel='Convex-dissection number $c=s$')
ax.set_aspect('equal',adjustable='box')
ax.grid(color='#e0e5e6',lw=.5,zorder=-1)
ax.spines[['top','right']].set_visible(False)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Realizable pair region, n=7','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Realizable pair region, n=7'})
