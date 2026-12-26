"""Generate two original geometric illustrations for the proof."""
from pathlib import Path
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon, FancyArrowPatch
p = Path(__file__).resolve().parent
dark='#004646'; fill='#a0c9c4'; gray='#819497'; gold='#d69b58'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig, axes = plt.subplots(1,2,figsize=(8.4,3.3),gridspec_kw={'width_ratios':[1.16,1]})
ax=axes[0]
# Voronoi hexagons of a triangular lattice whose nearest-neighbor spacing is one.
v=np.stack([np.cos(np.pi/6+np.arange(6)*np.pi/3),np.sin(np.pi/6+np.arange(6)*np.pi/3)],axis=1)/np.sqrt(3)
for j in range(-3,4):
 for i in range(-4,7):
  x=np.array([i+j/2,np.sqrt(3)*j/2])
  if -1.5<x[0]<5.5 and -1.25<x[1]<1.25:
   special=i%4==0 and j%4==0
   ax.add_patch(Polygon(v+x,facecolor=fill if special else '#f1f5f4',edgecolor=dark if special else '#d3dfdc',lw=1.1 if special else .5))
ax.plot([0,4],[0,0],'o',c=dark,ms=3.5)
ax.add_patch(FancyArrowPatch((.5,.18),(3.5,.18),arrowstyle='<->',mutation_scale=12,color=dark,lw=1.1))
ax.text(2,.29,'Tile separation',ha='center',color=dark)
ax.set(xlim=(-1.0,5.0),ylim=(-1.38,1.38),aspect='equal'); ax.axis('off'); ax.set_title('Hexagonal sublattice coloring',pad=10,fontsize=10)

ax=axes[1]
# Generic two bounded tiles around representative centers and a facet beyond t/2.
x0=np.array([0.,0.]); x1=np.array([3.5,0.])
K0=np.array([[-.35,-.18],[.14,-.38],[.55,.10],[.18,.43],[-.26,.3]])
K1=np.array([[-.45,.05],[-.20,-.35],[.35,-.26],[.43,.30],[-.18,.43]])+x1
for K in [K0,K1]: ax.add_patch(Polygon(K,facecolor=fill,edgecolor=dark,lw=1.2))
ax.plot([0,3.5],[0,0],'o',c=dark,ms=4)
ax.text(-.06,-.57,'$x_i$',ha='center');ax.text(3.47,-.57,'$x_j$',ha='center')
ax.plot([1.22,1.22],[-1.05,1.05],'--',c=gray,lw=1)
ax.plot([1.75,1.75],[-1.05,1.05],'-',c=dark,lw=1.3)
ax.fill_betweenx([-1.05,1.05],[1.22,1.22],[1.75,1.75],color=gold,alpha=.22)
ax.text(1.22,-1.16,'$t/2$',ha='right',va='top',color=gray)
ax.text(1.75,-1.16,'$d/2$',ha='left',va='top',color=dark)
ax.add_patch(FancyArrowPatch((0,.69),(.55,.69),arrowstyle='<->',mutation_scale=10,color=dark,lw=1))
ax.add_patch(FancyArrowPatch((3.05,.69),(3.5,.69),arrowstyle='<->',mutation_scale=10,color=dark,lw=1))
ax.text(.275,.79,'$h_i(u)$',ha='center',color=dark)
ax.text(3.275,.79,'$h_j(-u)$',ha='center',color=dark)
ax.set(xlim=(-.6,4.1),ylim=(-1.42,1.22),aspect='equal');ax.axis('off');ax.set_title('Support and facet displacement',pad=10,fontsize=10)
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
