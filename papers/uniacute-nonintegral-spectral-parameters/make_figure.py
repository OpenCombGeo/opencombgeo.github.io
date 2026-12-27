"""Illustrate the exact rate for p=6. The plot is not a proof certificate."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,2.7))
old='#8a9197'; new='#204b5c'; integer='#525d65'
ax.plot([0,1],[5,5], color=old, lw=2.2, label='Previously known (λ<1)')
ax.scatter([1],[5],s=42,facecolors='white',edgecolors=old,linewidths=1.5,zorder=4)
ax.plot([1,5.45],[10,10], color=new,lw=2.6,label='New exact rate (nonintegral λ>1)')
for i in range(1,6):
    ax.scatter([i],[10],s=43,facecolors='white',edgecolors=new,linewidths=1.6,zorder=6)
ax.scatter(range(1,6),[12]*5,s=37,c=integer,marker='o',label='Previously known (integer λ≥1)',zorder=5)
ax.set_xlim(0,5.5);ax.set_ylim(4.2,13.2);ax.set_xlabel(r'$\lambda$');ax.set_ylabel(r'Limit of $N_L(d)/d$');ax.set_xticks(range(6));ax.set_yticks([5,10,12]);ax.grid(axis='y',alpha=.14);ax.spines[['top','right']].set_visible(False)
ax.legend(loc='lower right',frameon=False,fontsize=8.5)
fig.tight_layout();fig.savefig(root/'figure-1.pdf',bbox_inches='tight');fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight')
