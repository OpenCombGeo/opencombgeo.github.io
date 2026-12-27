"""Draw the orthogonal-block counting argument (schematic)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

out=Path(__file__).resolve().parent
fig, ax=plt.subplots(figsize=(8.1,2.4), dpi=220)
fig.patch.set_facecolor('white')
ax.set_facecolor('white')
ax.set_xlim(-.15, 6.1); ax.set_ylim(-.35,1.7)
ax.axis('off')
green='#00675f'; edge='#c5d5d4'; ink='#203c42'; gray='#687d81'
for i in range(5):
    x=1.09*i
    hit=i in (0,3)
    box=FancyBboxPatch((x,0.12),.92,1.04,boxstyle='round,pad=.02,rounding_size=.045',
        facecolor='#e5f3f0' if hit else '#f7f9f9',edgecolor=green if hit else edge,linewidth=1.5)
    ax.add_patch(box)
    ax.text(x+.46,1.35,rf'$M_{i+1}$',ha='center',va='center',fontsize=12,color=ink)
    if hit:
        ax.add_patch(Circle((x+.46,.67),.11,color=green))
        ax.text(x+.46,.34,'hit',ha='center',va='center',fontsize=10,color=green)
    else:
        ax.text(x+.46,.69,r'$\varnothing$',ha='center',va='center',fontsize=16,color=gray)
        ax.text(x+.46,.34,'miss',ha='center',va='center',fontsize=10,color=gray)
x=5.45
ax.add_patch(FancyBboxPatch((x,.12),.47,1.04,boxstyle='round,pad=.02,rounding_size=.04',
    facecolor='#f3f3f3',edgecolor='#d9d9d9',linewidth=1.2,linestyle='--'))
ax.text(x+.235,1.35,'rest',ha='center',va='center',fontsize=9,color=gray)
ax.text(2.64,-.14,r'At most $k-1$ hit blocks',ha='center',va='center',fontsize=12,color=ink)
plt.tight_layout(pad=.5)
fig.savefig(out/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
