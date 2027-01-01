"""One-coordinate tests in the plane; no plotting output is used in the proof."""
import os
os.environ["SOURCE_DATE_EPOCH"] = "1798761600"
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
import math

plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Serif',
                     'font.size':13,'pdf.fonttype':42})
fig, axes = plt.subplots(1,3,figsize=(9,3.35))
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.105,wspace=.02)
a = (25000/62001)**(125/121)
for ax,u in zip(axes,[0,1,2.246]):
    ax.set(aspect='equal',xlim=(-1.95,1.95),ylim=(-1.88,1.88))
    ax.axis('off')
    R = (1-a)*u+a
    B = a*(1-u)
    start = math.acos(B/R)
    arc = [(R*math.cos(t),R*math.sin(t)) for t in
           (start+(2*math.pi-2*start)*i/600 for i in range(601))]
    ax.add_patch(Polygon(arc,color='#79c8bb',lw=0))
    ax.axhline(0,color='#9daab2',lw=.8)
    ax.axvline(0,color='#9daab2',lw=.8)
    ax.add_patch(Circle((0,0),R,fill=False,edgecolor='#10344f',lw=1.6))
    if u!=1:
        ax.add_patch(Circle((0,0),1,fill=False,edgecolor='#536773',lw=1.2,ls=(0,(3,3))))
    ax.plot([B,B],[-1.77,1.77],color='#c65d23',lw=1.7)
    ax.plot([0],[0],'o',ms=4,color='#10344f')
    ax.set_title('$u='+str(u)+'$',color='#10344f',fontsize=17,pad=3)
    ax.text(0,-2.14,'$R='+f'{R:.3f}'+r',\quad S='+f'{B:.3f}'+'$',ha='center',color='#10344f')
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=200)
