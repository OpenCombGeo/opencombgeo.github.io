"""Illustrate the exact stated upper bounds; this graph is not proof evidence."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).parent
d=np.unique(np.geomspace(2,1e5,1300).astype(int))
m=np.maximum(3,np.ceil(np.log(40*math.e*(d+2))/math.log(4)))
logbound=4*m+2
fig,ax=plt.subplots(figsize=(7,4.35))
fig.patch.set_facecolor('white')
for p,color in [(3.1,'#9b7950'),(3.5,'#496e8e'),(3.99,'#1c7669')]:
    linear=2**(p-1)/(p+1)*(d+2)-d
    y=np.floor(np.minimum(linear,logbound))
    assert np.min(y)>=2
    ax.plot(d,y,label=rf'$p={p:g}$',color=color,lw=2)
ax.axhline(3,color='#8b3e31',ls='--',lw=1.5,label=r'$p=4$ upper bound')
ax.axhline(2,color='#33434a',ls=':',lw=1.5,label=r'$\ell_p^d$ lower construction')
ax.set_xscale('log')
ax.set_xlim(2,1e5);ax.set_ylim(0,51)
ax.set_xlabel('Dimension $d$ (log scale)');ax.set_ylabel('Excess over $d$')
ax.set_title('Proved bounds for mutually touching balls',fontsize=15,pad=12,color='#23343b')
ax.grid(axis='y',color='#d8e6e3',lw=.8);ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',fontsize=9,frameon=True,facecolor='white',edgecolor='none',ncol=1)
fig.tight_layout()
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
