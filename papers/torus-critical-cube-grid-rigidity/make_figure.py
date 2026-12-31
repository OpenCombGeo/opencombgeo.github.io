"""Draw critical Q=7, S=3 cyclic starts and coordinate intervals."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime,timezone
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,3.0),gridspec_kw={'width_ratios':[1,1.22]})
Q,S=7,3
for k in range(Q):
    ax.scatter(k,(2*k)%Q,s=29,color='#18395c',zorder=3)
ax.add_patch(Rectangle((0,0),S,S,facecolor='#64aff0',alpha=.15,edgecolor='#2a6a9c',linewidth=1.6))
ax.scatter(0,0,color='#c95531',s=30,zorder=4)
ax.set(xlim=(0,7),ylim=(0,7),aspect='equal',xticks=range(8),yticks=range(8),xlabel='First coordinate (units of 1/7)',ylabel='Second coordinate')
ax.grid(color='#d6dbe0',linewidth=.65); ax.set_axisbelow(True)
for i in range(Q):
    end=i+S
    bx.plot([i,min(Q,end)],[i,i],color='#2a6a9c',lw=5,solid_capstyle='butt')
    if end>Q: bx.plot([0,end-Q],[i,i],color='#2a6a9c',lw=5,solid_capstyle='butt')
    bx.scatter([i],[i],color='#18395c',s=16,zorder=3)
# a generic slice through three of the intervals
bx.axvline(3.5,color='#c95531',ls='--',lw=1.25,zorder=2)
bx.set(xlim=(0,7),ylim=(-.6,6.6),xticks=range(8),yticks=range(7),xlabel='Coordinate (units of 1/7)',ylabel='Interval start index')
bx.grid(axis='x',color='#d6dbe0',linewidth=.65); bx.set_axisbelow(True)
fig.tight_layout(pad=.9)
fig.savefig('figure-1.pdf',metadata={'CreationDate':datetime(2026,12,31,tzinfo=timezone.utc),'ModDate':datetime(2026,12,31,tzinfo=timezone.utc)})
fig.savefig('figure-1.png',dpi=180)
