"""Plot the degree-sensitive threshold scale and the exact Young-bound exponent."""
from pathlib import Path
import math
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
os.environ['SOURCE_DATE_EPOCH']='1798243200'
root=Path(__file__).resolve().parent
(root/'figures').mkdir(exist_ok=True)
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(7.1,2.95))
ax=axes[0]
beta=np.geomspace(1e-4,1,400)
ax.semilogx(beta,1/np.log1p(1/beta),color='#235f58',lw=2)
ax.set_xlabel(r'$\log(\Delta-1)/\log N$')
ax.set_ylabel(r'$F(N,\Delta)/\log N$')
ax.set_ylim(0,1.52)
ax.grid(alpha=.22)
ax=axes[1]
k=np.unique(np.rint(np.geomspace(2,1e4,350)).astype(int))
t=1.01*k**.1
exp=-(k/(k+1)*np.log(t)+.5*(k*np.log1p(1/k)-np.log(k+1)))/np.log(k+1)
assert np.all(exp>=.02)
ax.semilogx(k,exp,color='#235f58',lw=2,label='Young bound')
ax.axhline(.02,color='#825c42',lw=1,ls='--',label='Uniform bound')
ax.axhline(.4,color='#69777a',lw=1,ls=':',label='Limit')
ax.set_xlabel(r'Path length $k$')
ax.set_ylabel(r'$-\log B_k/\log(k+1)$')
ax.set_ylim(0,.43)
ax.grid(alpha=.22)
ax.legend(loc='lower right',frameon=False,fontsize=8)
fig.tight_layout(pad=1.3,w_pad=2.2)
fig.savefig(root/'figures'/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight')
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
