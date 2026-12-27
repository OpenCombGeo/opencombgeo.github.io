import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
k=np.arange(1,7);beta=1/8;gamma=3/16
local=gamma**k;global_=beta*gamma**(k-1);mult=beta**k
fig,ax=plt.subplots(1,2,figsize=(8.0,2.7),gridspec_kw={'width_ratios':[1.25,1]})
a=ax[0];a.semilogy(k,local,marker='o',label='Local and truncated',color='#258174');a.semilogy(k,global_,marker='s',label='Full global',color='#225f8b');a.semilogy(k,mult,marker='^',label='Product of individual global',color='#b16a3d',ls='--');a.set_xlabel('Number of factors $k$');a.set_ylabel('Independence density');a.set_xticks(k);a.set_yscale('log');a.grid(alpha=.22);a.legend(frameon=False,fontsize=8,loc='lower left')
a=ax[1];a.plot(k,global_/mult,marker='s',color='#225f8b',label='Global / product');a.axhline(1,color='#8c8c8c',ls=':',label='Multiplicativity');a.set_xlabel('Number of factors $k$');a.set_ylabel('Density ratio');a.set_xticks(k);a.grid(alpha=.22);a.legend(frameon=False,fontsize=8);a.text(5.85,(3/2)**5+.18,'$(3/2)^{k-1}$',ha='right',va='bottom',fontsize=9,color='#225f8b')
for a in ax:
 a.spines['top'].set_visible(False);a.spines['right'].set_visible(False)
fig.tight_layout(pad=.5)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=190 if ext=='png' else None,bbox_inches='tight',pad_inches=.05)
