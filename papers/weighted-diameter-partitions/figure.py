"""Draw an original schematic of the mass exchange (not a geometric certificate)."""
from pathlib import Path
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
D='#004646'; edge='#65827e'; old='#a0c9c4'; free='#f7e8d1'; moved='#367f79'; bg='#f2f5f4'
fig,axs=plt.subplots(1,2,figsize=(8.4,3.3))
for ax,after in zip(axs,[False,True]):
    # Each box is a cell. Blocks represent schematic amounts, not positions.
    bx=[.2,1.8,3.4]; y=.2; wid=1.36; ch=.92
    for i,x in enumerate(bx):
        ax.add_patch(Rectangle((x,y),wid,ch,facecolor=bg,edgecolor=edge,lw=1.1))
        ax.add_patch(Rectangle((x,y),wid,.49,facecolor=old,edgecolor='none'))
    px=1.8; py=2.05; ph=.92
    ax.add_patch(Rectangle((px,py),wid,ph,facecolor=old,edgecolor=edge,lw=1.1))
    e=.22; extra=.27
    ax.add_patch(Rectangle((px,py+ph-e),wid,e,facecolor=free,edgecolor='none'))
    ax.add_patch(Rectangle((px,py+ph-e-extra),wid,extra,facecolor=free if after else moved,edgecolor='none'))
    ax.add_patch(Rectangle((px,py),wid,ph,facecolor='none',edgecolor=edge,lw=1.1))
    for i,x in enumerate(bx):
        if i==0: frac=.15
        elif i==1: frac=.12
        else: frac=.0
        ax.add_patch(Rectangle((x,y+.49),wid,ch-.49,facecolor=free,edgecolor='none'))
        if after and frac:
            ax.add_patch(Rectangle((x,y+.49),wid,frac,facecolor=moved,edgecolor='none'))
        ax.add_patch(Rectangle((x,y),wid,ch,facecolor='none',edgecolor=edge,lw=1.1))
        ax.plot([px+wid/2,x+wid/2],[py,y+ch],linestyle='-',lw=.8,color=edge,zorder=-1)
    if not after:
        for i in [0,1]:
            ax.add_patch(FancyArrowPatch((px+wid/2,py-.05),(bx[i]+wid/2,y+ch+.06),connectionstyle='arc3,rad=.12',arrowstyle='-|>',mutation_scale=12,color=D,lw=1.35))
    ax.text(px+wid/2,py+ph+.1,'Parent cell',ha='center',color=D,fontsize=10)
    ax.text(px+wid/2,py+ph-e/2 if not after else py+ph-(e+extra)/2,r'$e$' if not after else r'$s$',ha='center',va='center',color='#4e3b2b')
    if not after:
        ax.text(px+wid/2,py+ph-e-extra/2,r'$s-e$',ha='center',va='center',color='white')
    ax.text(2.48,-.02,'Child cells',ha='center',color=D)
    ax.set_title('Before exchange' if not after else 'After exchange',fontsize=11,color=D,pad=8)
    ax.set(xlim=(0,4.95),ylim=(-.23,3.35),aspect='equal');ax.axis('off')
fig.legend(handles=[Rectangle((0,0),1,1,fc=old),Rectangle((0,0),1,1,fc=moved),Rectangle((0,0),1,1,fc=free,ec=edge,lw=.4)],labels=['Old assigned material','Old material exchanged','Unassigned material'],ncol=3,loc='lower center',bbox_to_anchor=(.5,-.02),frameon=False,fontsize=9)
fig.tight_layout(rect=(0,.13,1,1),pad=.3)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
