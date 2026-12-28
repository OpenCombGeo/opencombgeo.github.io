"""Reproduce the schematic rank-budget illustration; not a computation of extrema."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axes=plt.subplots(1,3,figsize=(10,3.0))
edge='#4a6674'; blue='#286d88'; light='#edf5f6'; orange='#c17c36'
for ax,title,sub,extra in zip(axes,
    [r'$0\leq r\leq k-2$',r'$r=k-1$',r'$r=k$'],
    [r'$t_m(N)$',r'$t_m(N)+\lfloor\lceil N/m\rceil/2\rfloor$',r'$t_m(N)+\Theta(N^{4/3})$'],
    ['none','matching','incidence']):
    ax.set_xlim(0,3.0);ax.set_ylim(-.2,2.4);ax.axis('off')
    ax.text(1.5,2.28,title,ha='center',va='center',weight='bold',fontsize=12)
    ax.text(1.5,1.98,sub,ha='center',va='center',fontsize=11)
    centers=[(.6,.9),(1.5,.9),(2.4,.9)]
    # Cross arrows stand for complete cross adjacency.
    for i,j in [(0,1),(1,2),(0,2)]:
        xa,ya=centers[i]; xb,yb=centers[j]
        rad=.30 if j-i==2 else 0
        ax.annotate('',xy=(xb-.28,yb+.26),xytext=(xa+.28,ya+.26),
            arrowprops=dict(arrowstyle='-',color=edge,lw=1.0,connectionstyle=f'arc3,rad={rad}'))
    for i,(x,y) in enumerate(centers):
        special=i==0 and extra!='none'
        box=FancyBboxPatch((x-.29,y-.36),.58,.72,boxstyle='round,pad=0.03',
                 facecolor=('#fff5e8' if special else light),edgecolor=(orange if special else blue),
                 linewidth=1.5,linestyle='--' if special and extra=='incidence' else '-')
        ax.add_patch(box)
        pairs=[(-.11,.16),(.11,.16),(-.11,-.16),(.11,-.16)]
        for a,b in pairs:ax.plot(x+a,y+b,'o',color=orange if special else blue,ms=4)
        if special and extra=='matching':
            ax.plot([x-.11,x+.11],[y+.16,y+.16],color=orange,lw=1.2)
            ax.plot([x-.11,x+.11],[y-.16,y-.16],color=orange,lw=1.2)
        elif special and extra=='incidence':
            for (a,b),(c,d) in [(pairs[0],pairs[1]),(pairs[0],pairs[3]),(pairs[2],pairs[1])]:
                ax.plot([x+a,x+c],[y+b,y+d],color=orange,lw=1.2)
        tag=r'$k+1$'
        if special:tag=r'$2k$' if extra=='matching' else r'$2k+1$'
        ax.text(x,y-.55,tag,ha='center',va='center',fontsize=9)
    ax.text(1.5,-.00,'factor dimensions (three illustrative classes)',ha='center',va='center',fontsize=8,color=edge)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.03,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Orthogonality remainder regimes','Creator':'OpenCombGeo figure generator'})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)
