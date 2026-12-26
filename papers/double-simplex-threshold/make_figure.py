"""Schematic of the exact five-group construction, dimension seven."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans'})
teal='#004646'; edge='#254e62'; text='#273638'; face='#e5efee'
sizes = [4,3,3,3,3]
ranks = [2,1,2,1,2]
pos = [(math.sin(2*math.pi*i/5),math.cos(2*math.pi*i/5)) for i in range(5)]
fig, ax = plt.subplots(figsize=(3.55,3.18), layout='constrained')
for i in range(5):
    x1,y1=pos[i]; x2,y2=pos[(i+1)%5]
    ax.plot([x1,x2],[y1,y2],color=edge,lw=2.0 if ranks[i]==2 else 1.15,zorder=1)
    xm,ym=(x1+x2)/2,(y1+y2)/2
    ax.text(1.13*xm,1.13*ym,str(ranks[i]),ha='center',va='center',zorder=4,color=text,
            bbox=dict(boxstyle='round,pad=.15',facecolor='white',edgecolor='none'))
for i,(x,y) in enumerate(pos):
    ax.add_patch(Circle((x,y),.19,facecolor=face,edgecolor=teal,lw=1.2,zorder=3))
    ax.text(x,y,str(sizes[i]),ha='center',va='center',color=teal,fontweight='bold',fontsize=12,zorder=4)
    ax.text(1.255*x,1.255*y,rf'$V_{i}$',ha='center',va='center',color=text,zorder=4)
ax.set(xlim=(-1.42,1.42),ylim=(-1.20,1.40),aspect='equal')
ax.axis('off')
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
