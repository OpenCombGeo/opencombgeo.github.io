"""Two schematic illustrations. No part of the proof depends on this figure."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
from matplotlib.colors import LinearSegmentedColormap
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.50),gridspec_kw={'width_ratios':[1.45,1]})
ax=axs[0]
green='#0a595a';lite='#dfefeb';dark='#233c44';dull='#717f83';gold='#bd7627'
verts=np.array([[-1.28,-.05],[0,-1],[.9,-.49],[1.8,.12],[.9,.65],[0,1]])
ax.add_patch(Polygon(verts,closed=True,facecolor='#f4f6f7',edgecolor=dull,linewidth=1.1))
for x,y1,y2 in [(0,-1,1),(.9,-.44,.56)]: ax.plot([x,x],[y1,y2],color=green,lw=3)
ax.plot([0,1.8],[1,.12],':',color=dark,lw=1);ax.plot([0,1.8],[-1,.12],':',color=dark,lw=1)
ax.plot([.9,.9],[.56,.65],color=gold,lw=3);ax.plot([.9,.9],[-.49,-.44],color=gold,lw=3)
for xy,t,delta in [((0,1),'$z$',(-.20,.04)),((1.8,.12),'$s_*$',(.05,-.02)),((.9,.56),'$q$',(.09,.04))]:
 ax.plot(*xy,'o',color=dark,ms=3);ax.text(xy[0]+delta[0],xy[1]+delta[1],t,color=dark)
ax.text(-.18,-.15,'$F$',ha='right',color=green)
for x,t in [(0,'$y_0$'),(.9,'$Y$'),(1.8,'$y_*$')]:
 ax.plot([x,x],[-1.16,-1.12],color=dull,lw=1);ax.text(x,-1.23,t,ha='center',va='top')
ax.plot([-.20,1.94],[-1.14,-1.14],color=dull,lw=.8);ax.set_xlim(-1.42,2.10);ax.set_ylim(-1.50,1.23)
ax.text(-1.38,1.16,'(a)',ha='left',va='top',fontweight='bold',color=dark);ax.axis('off');ax.set_aspect('equal')
ax=axs[1]
ax.add_patch(Circle((0,0),1,facecolor=lite,edgecolor=green,lw=1.05));ax.add_patch(Circle((0,0),.73,facecolor='white',edgecolor=green,lw=.85))
y=.43;x1=np.sqrt(1-y*y);x0=np.sqrt(.73**2-y*y)
ax.plot([-1.28,1.28],[y,y],ls='--',color=dull,lw=.9)
for a,b in [(-x1,-x0),(x0,x1)]: ax.plot([a,b],[y,y],color=gold,lw=4,solid_capstyle='round')
ax.text(-1.42,1.16,'(b)',ha='left',va='top',fontweight='bold',color=dark)
ax.set_xlim(-1.50,1.50);ax.set_ylim(-1.21,1.21);ax.axis('off');ax.set_aspect('equal')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.01,wspace=.10)
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.pdf',facecolor='white',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A near-extremal section and a shell test','Author':'Alexander Tolmachev'})

