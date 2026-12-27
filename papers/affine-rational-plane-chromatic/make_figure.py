"""Draw the five-cycle in Q x sqrt(15) Q (q=RS with R=3 and S=5)."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

out = Path(__file__).resolve().parent
r, h = 1/4, math.sqrt(15)/4
pts = [(0.,0.), (r,h), (2*r,0.), (3*r,h), (4*r,0.)]
fig, ax = plt.subplots(figsize=(6.1, 3.2))
fig.patch.set_facecolor('white')
ax.set_aspect('equal')
for a,b in zip(pts,pts[1:]):
    ax.plot([a[0],b[0]], [a[1],b[1]], color='#16766e', lw=2.3, zorder=2)
ax.add_patch(FancyArrowPatch((0,0),(1,0),arrowstyle='-',connectionstyle='arc3,rad=0.28', color='#49546a',lw=1.8,zorder=1))
for i,(x,y) in enumerate(pts):
    ax.scatter([x],[y],s=44,color='#203e4a',edgecolor='white',linewidth=.8,zorder=3)
    if i % 2 == 0:
        lbl = ['0',r'$1/2$','1'][i//2]
        ax.annotate(lbl,(x,y),xytext=(0,-4 if i==2 else -9),textcoords='offset points',ha='center',va='top',fontsize=11)
    else:
        lbl = r'$(1/4,\sqrt{15}/4)$' if i==1 else r'$(3/4,\sqrt{15}/4)$'
        ax.annotate(lbl,(x,y),xytext=((-5 if i==1 else 5),9),textcoords='offset points',ha=('right' if i==1 else 'left'),fontsize=10)
ax.text(.5,-.172,'one unit edge',ha='center',va='top',fontsize=9,color='#49546a')
ax.set_xlim(-.77,1.77); ax.set_ylim(-.28,1.22)
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.07)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'An induced five-cycle in the stretched rational plane','Author':'OpenCombGeo'})
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
