from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

# Exact profile u=1, ranks (2,1): s=4, support 6, d_j=(1,3,4,6).
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans'})
fig, (ax, bx) = plt.subplots(1,2,figsize=(10.5,2.95),
                             gridspec_kw={'width_ratios':[1.45,1]})
ax.set(xlim=(0,7.3),ylim=(0,3.0))
ax.axis('off')
ax.text(3.65,2.82,'Kernel on the outlier coordinates', ha='center',
        color='#253a42', weight='bold')
for x,w,r,lab,col in [(0.23,1.05,1,'singleton','#b46d35'),
                     (1.57,2.92,2,'parity block, rank 2','#327674'),
                     (4.78,2.22,1,'parity block, rank 1','#496a9a')]:
    m=1 if lab=='singleton' else r+1
    ax.add_patch(FancyBboxPatch((x,1.02),w,1.35,
                 boxstyle='round,pad=0.04,rounding_size=0.12',
                 facecolor=col+'15',edgecolor=col,linewidth=1.5))
    for j in range(m):
        ax.add_patch(Circle((x+w*(j+.5)/m,1.72),.16,
                           facecolor=col,edgecolor='white',linewidth=1))
    ax.text(x+w/2,.67,lab,ha='center',color=col,fontsize=9.6)
ax.text(3.65,.18,r'$s=1+2+1=4,\qquad \ell=1+3+2=6$',ha='center',color='#253a42')
bx.set(xlim=(.65,4.35),ylim=(0.5,6.6),
       xticks=[1,2,3,4],yticks=[1,2,3,4,5,6],xlabel=r'$j$',ylabel=r'$d_j(C^2)$')
bx.plot([1,2,3,4],[1,3,4,6],marker='o',color='#327674',linewidth=1.9)
for j,d in enumerate([1,3,4,6],1):
    bx.text(j+.08,d-.12,str(d),color='#327674',fontsize=10,va='top')
bx.plot([1,4],[1,4],linestyle='--',linewidth=.9,color='#abb5bb')
bx.grid(alpha=.22); bx.spines[['top','right']].set_visible(False)
bx.set_title('First four generalized weights',color='#253a42',weight='bold',fontsize=11)
fig.tight_layout(pad=1)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=200,facecolor='white',bbox_inches='tight')

