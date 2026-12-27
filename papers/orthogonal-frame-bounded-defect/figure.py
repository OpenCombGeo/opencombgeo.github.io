"""Draw an illustrative, non-numerical schematic of adaptive orthogonal restriction."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out=Path(__file__).with_name('figure-1.png')
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10})
fig,ax=plt.subplots(figsize=(8,2.4))
ax.set_xlim(-.2,12.25); ax.set_ylim(-1.25,2.2); ax.axis('off')
# A sequence of rank-a restrictions, with one schematic gap and a remainder.
kept='#2d756b'; omitted='#d1a878'; rem='#e4e6e5'; ink='#23343b'
for j in range(10):
    ax.add_patch(Rectangle((j+.04,.4),.84,.77,facecolor=omitted if j in (3,7) else kept,edgecolor='white'))
    ax.text(j+.47,.785,r'$a$',ha='center',va='center',color=ink if j in (3,7) else 'white',fontsize=11)
ax.add_patch(Rectangle((10.04,.4),1.9,.77,facecolor=rem,edgecolor='white'))
ax.text(10.98,.785,'remainder',ha='center',va='center',color=ink,fontsize=9)
ax.annotate('omit to gain density',xy=(3.47,1.18),xytext=(3.47,1.83),ha='center',va='center',arrowprops=dict(arrowstyle='->',lw=.8,color=ink),color=ink)
ax.annotate('',xy=(7.47,1.18),xytext=(5.28,1.83),arrowprops=dict(arrowstyle='->',lw=.8,color=ink))
ax.annotate('',xy=(.02,.16),xytext=(11.96,.14),arrowprops=dict(arrowstyle='<->',color=ink,lw=.8))
ax.text(6,-.13,r'ambient dimension $N$',ha='center',va='center',color=ink)
for x,col,label in [(0.8,kept,'kept'),(4.4,omitted,'discarded'),(8.6,rem,'unused')]:
    ax.add_patch(Rectangle((x,-.91),.44,.34,facecolor=col,edgecolor='none'))
    ax.text(x+.58,-.74,label,ha='left',va='center',color=ink)
fig.subplots_adjust(left=.015,right=.985,top=.985,bottom=.015)
fig.savefig(out,dpi=240,bbox_inches='tight',pad_inches=.05,facecolor='white')
