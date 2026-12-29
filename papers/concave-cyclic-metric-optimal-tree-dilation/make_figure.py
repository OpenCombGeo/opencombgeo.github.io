"""Draw the exact tree constructions; no measured values enter the proof."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.linewidth':.6})
fig, axs=plt.subplots(1,3,figsize=(8.8,2.95))
navy='#176b87'; magenta='#b53b28'; gray='#9aa6ac'; ink='#233745'
def draw(ax,n,edges,high,centers,title):
    p=[(math.sin(2*math.pi*i/n),math.cos(2*math.pi*i/n)) for i in range(n)]
    ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#d5dadd',lw=.8,ls='--'))
    for a,b in edges:
        x,y=zip(p[a],p[b]); emph=tuple(sorted((a,b))) in high
        ax.plot(x,y,color=magenta if emph else navy if not high else gray,
                lw=2.3 if emph else 1.15,zorder=3 if emph else 2,solid_capstyle='round')
    for i,(x,y) in enumerate(p):
        c=magenta if i in centers else ink
        ax.scatter([x],[y],s=29 if i in centers else 19,color='white',edgecolor=c,lw=1.3,zorder=4)
        ax.text(1.13*x,1.13*y,str(i),ha='center',va='center',color=c,fontsize=8.6,
                weight='bold' if i in centers else 'normal')
    ax.set_title(title,fontsize=10,color=ink,pad=8)
    ax.set_aspect('equal'); ax.set_xlim(-1.27,1.27); ax.set_ylim(-1.27,1.27);ax.axis('off')
star=[(0,j) for j in range(1,9)]
double=[(0,4),(4,5)]+[(0,j) for j in range(1,9) if j not in (4,5)]
q=[a//2 if a%2==0 else 9-a//2 for a in range(10)]
draw(axs[0],9,star,{(0,4),(0,5)},{0},'Star')
draw(axs[1],9,double,{(0,4),(4,5),(0,6)},{0,4},'Fork-free double-star')
draw(axs[2],10,list(zip(q,q[1:])),set(),set(),'Sawtooth path')
fig.subplots_adjust(left=.018,right=.982,bottom=.02,top=.88,wspace=.10)
fig.savefig(D/'figure-1.pdf')
fig.savefig(D/'figure-1.png',dpi=180)
plt.close(fig)
