from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from fractions import Fraction
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(10.2,3.15),gridspec_kw={'width_ratios':[9,3.3]})
fig.patch.set_facecolor('white')
matrix=[[Fraction(1,3) if j//3==i else Fraction(0) for j in range(9)] for i in range(3)]
overlap=[[Fraction(5,7),Fraction(1,7),Fraction(1,7)],[Fraction(1,7),Fraction(3,7),Fraction(3,7)]]
for ax,X,title,palette in [(axes[0],matrix,'Disjoint blocks: $N=9, r=3$','#2d776e'),(axes[1],overlap,'Overlapping seed','#aa5940')]:
    rows,cols=len(X),len(X[0])
    for i,rs in enumerate(X):
        for j,c in enumerate(rs):
            xx, yy=j,rows-i-1
            color=palette if c else '#f7f8f6'
            ax.add_patch(Rectangle((xx,yy),1,1,facecolor=color,edgecolor='white',linewidth=2,alpha=0.16+0.84*float(c) if c else 1))
            if c:
                ax.text(xx+.5,yy+.5,rf'$\frac{{{c.numerator}}}{{{c.denominator}}}$',ha='center',va='center',fontsize=13,color='#1f3836')
            else:
                ax.text(xx+.5,yy+.5,'0',ha='center',va='center',fontsize=10,color='#b5bfbb')
    ax.set_xlim(0,cols);ax.set_ylim(-.12,rows+.12);ax.set_aspect('equal')
    ax.set_xticks([j+.5 for j in range(cols)],[str(j+1) for j in range(cols)],fontsize=10,color='#445853')
    ax.set_yticks([rows-i-.5 for i in range(rows)],[rf'$p_{i+1}$' for i in range(rows)],fontsize=11,color='#445853')
    ax.tick_params(length=0);ax.set_title(title,fontsize=12,fontweight='semibold',pad=11,color='#183c38')
    for sp in ax.spines.values():sp.set_visible(False)
fig.subplots_adjust(left=.05,right=.99,top=.9,bottom=.15,wspace=.18)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.12)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.12)
