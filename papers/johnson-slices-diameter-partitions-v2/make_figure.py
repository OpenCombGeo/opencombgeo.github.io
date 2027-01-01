"""Distance layers of the Johnson graph on triples of six elements."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
from math import comb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig, ax=plt.subplots(figsize=(7.4,2.4))
fig.subplots_adjust(left=0,bottom=0,right=1,top=1)
ax.set(xlim=(-.89,6.89),ylim=(-.94,1.58),aspect='equal')
ax.axis('off')
ink='#263b52'
for r in range(4):
    c=('#165c92','#ae481e')[r//2]
    w=comb(3,r)
    x=2*r
    box=FancyBboxPatch((x-.67,-.56),1.34,1.12,boxstyle='round,pad=0.035,rounding_size=0.14',linewidth=.9,edgecolor=c,facecolor=c+'0a')
    ax.add_patch(box)
    for i in range(w):
        for j in range(w):
            ax.plot(x+.35*(i-(w-1)/2),.34*(j-(w-1)/2),'o',ms=8.5,mec='none',mfc=c)
    ax.text(x,-.78,'$r='+str(r)+'$',ha='center',va='center',fontsize=12,color=ink)
for x in [0,2]:
    ax.add_patch(FancyArrowPatch((x,.63),(6-x,.63),connectionstyle='arc3,rad=-0.28',arrowstyle='<->',mutation_scale=12,lw=1.15,color=ink))
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
