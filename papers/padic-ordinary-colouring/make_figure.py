from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':12,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.65))
ax.set_xlim(0,10); ax.set_ylim(0,4)
ax.axis('off')
green='#337b71'; gray='#d9e3e1'; edge='#23343b'
# Equal-width bars represent entire fibers, highlighted intervals represent relative masses, not positions.
for y,mass,label in [(2.85,.38,r"$x$"),(1.05,.44,r"$x+h$")]:
    ax.text(.95,y+.20,label,ha='center',va='center',fontsize=16,color=edge)
    ax.add_patch(Rectangle((1.85,y),5.7,.4,fc=gray,ec=edge,lw=.8))
    ax.add_patch(Rectangle((1.85,y),5.7*mass,.4,fc=green,ec=edge,lw=.8))
    ax.text(7.78,y+.20,r"$a_i\geq 1/k$",ha='left',va='center',fontsize=13,color=edge)
for a,b in [(2.3,3.8),(3.1,2.4),(4.1,3.2)]:
    ax.add_patch(FancyArrowPatch((a,2.83),(b,1.48),arrowstyle='->',mutation_scale=12,
                                color=green,alpha=.72,lw=1.1,linestyle='dashed'))
ax.text(5.1,2.15,r"translations in $S'$",ha='center',va='center',color=edge,fontsize=12)
ax.text(5,.25,r"$ad-\eta\sqrt{a(1-a)d(1-d)}>0$",ha='center',va='center',fontsize=15,color=edge)
fig.subplots_adjust(left=.012,right=.985,bottom=.03,top=.98)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

