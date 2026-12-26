"""A schematic of the exact rate in the feasible region lambda<1."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6.1,2.1))
blue='#305d76'
orange='#b35c28'
for j in range(6):
    lo=max(j,.48)
    hi=min(j+1,5.55)
    ax.plot([lo,hi],[j+1,j+1],color=blue,lw=2.3,zorder=2)
for r in range(1,6):
    val=max(2,r)
    if r==1:
        ax.scatter([r],[1],facecolor='white',edgecolor=blue,s=35,zorder=3)
        ax.scatter([r],[2],facecolor=blue,edgecolor=blue,s=35,zorder=3)
    else:
        ax.scatter([r],[r+1],facecolor='white',edgecolor=blue,s=42,zorder=3,lw=1.5)
        ax.scatter([r],[val],facecolor=orange,edgecolor='white',s=59,zorder=4,lw=.7)
        ax.plot([r,r],[val+.05,r+1-.08],ls=(0,(2,3)),color=orange,lw=1,zorder=1)
ax.set_xlim(.4,5.66)
ax.set_ylim(.65,6.35)
ax.set_xticks(range(1,6))
ax.set_yticks(range(1,7))
ax.set_xlabel(r'$\alpha/\beta$',labelpad=1)
ax.set_ylabel(r'$\lim N_L(d)/d$',labelpad=3)
ax.grid(axis='y',color='#d8dfe3',lw=.6,zorder=0)
ax.tick_params(length=3,color='#777777')
ax.spines[['left','bottom']].set_color('#777777')
fig.tight_layout(pad=.5)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
