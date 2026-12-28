"""Illustrate the two cosets of the even-sign subgroup of {+1,-1}^3."""
from pathlib import Path
from itertools import product
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
root=Path(__file__).parent
matplotlib.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38))
for ax,parity,color,title in zip(axs,[1,-1],['#24675d','#98643f'],['Positive base parity','Negative base parity']):
    patterns=[p for p in product([1,-1],repeat=3) if p[0]*p[1]*p[2]==parity]
    ax.set_xlim(0,4);ax.set_ylim(-.2,3.55);ax.axis('off')
    ax.text(2,3.24,title,ha='center',weight='medium',color=color)
    for k,p in enumerate(patterns):
        x=.17+2*(k%2); y=1.80-1.42*(k//2)
        ax.add_patch(FancyBboxPatch((x,y),1.66,1.14,boxstyle='round,pad=0.07',edgecolor=color,facecolor=color+'0d',lw=1.05))
        for i,s in enumerate(p):
            ax.text(x+.34+.49*i,y+.57,'+' if s>0 else '−',ha='center',va='center',fontsize=20,color=color,weight='medium')
    ax.text(2,-.04, '4 allowed patterns',ha='center',fontsize=10,color='#4c575c')
fig.subplots_adjust(left=.015,right=.985,wspace=.10,bottom=.02,top=.98)
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date,'Title':'The two parity classes for three factors'})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Title':'The two parity classes for three factors'})
plt.close(fig)
