"""Illustrate the unscaled extremal tree in the chordal case."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
out = Path(__file__).resolve().parent
L = 3*math.sqrt(3)/2
h = (2*math.pi/3-math.sqrt(3)/2)/2
fig, ax = plt.subplots(figsize=(6.1,2.1), layout='constrained')
ink, teal, pale = '#253942','#17675b','#b6c8c3'
roots = [0,L/2,L]
ax.plot([0,L],[0,0],lw=3,color=ink,solid_capstyle='round')
for j,x in enumerate(roots):
    ax.plot([x,x],[0,h],lw=3,color=ink,solid_capstyle='round')
    ax.scatter([x,x],[0,h],s=[37,24],color=ink,zorder=4)
    ax.text(x,-.11,['$P$','$M$','$Q$'][j],ha='center',va='top',fontsize=15,color=ink)
    ax.text(x,h+.10,'$\\lambda/2$',ha='center',va='bottom',fontsize=13,color=ink)
    # The arrows indicate the two pendant traversals, not additional edges.
    for dx, y0, y1 in [(-.075,.13,h-.08),(.075,h-.08,.13)]:
        ax.add_patch(FancyArrowPatch((x+dx,y0),(x+dx,y1),arrowstyle='-|>',mutation_scale=12,lw=1.3,color=teal))
for u,v in zip(roots,roots[1:]):
    ax.text((u+v)/2,.087,'$L/2$',ha='center',va='bottom',fontsize=13,color=ink)
    ax.add_patch(FancyArrowPatch((u+.24,-.06),(v-.24,-.06),arrowstyle='-|>',mutation_scale=12,lw=1.3,color=teal))
ax.text(0,-.33,'start $t=0$',ha='center',va='top',fontsize=10,color=teal)
ax.text(L,-.33,'end $t=2\\pi$',ha='center',va='top',fontsize=10,color=teal)
ax.set_aspect('equal')
ax.set(xlim=(-.48,L+.48),ylim=(-.5,h+.35))
ax.axis('off')
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=190,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
