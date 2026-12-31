"""Generate the dimension thresholds in Theorems 1-2 (not a proof certificate)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timezone
p=Path(__file__).parent
k=np.arange(2,12)
d=k-1+(k+1)//2
fig,ax=plt.subplots(figsize=(7.1,2.95))
ax.fill_between(k,k-1,d,color='#dceae3',step=None,alpha=.72)
ax.plot(k,d,'o-',color='#1c6657',linewidth=2,markersize=4,label=r'General sets or $R=R_k$')
ax.plot(k,d+1,'s--',color='#b9772a',linewidth=1.6,markersize=3.8,label=r'Prescribed $R>R_k$')
ax.plot(k,k-1,':',linewidth=1.1,color='#777777',label=r'Individual simplex, $d=k-1$')
ax.set_xlabel(r'Clique size $k$'); ax.set_ylabel(r'Ambient dimension $d$')
ax.set_xticks(k); ax.set_yticks(range(1,18,2)); ax.set_ylim(.6,18.3)
ax.set_xlim(1.7,11.3); ax.grid(axis='y',alpha=.16,linewidth=.7)
ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',frameon=False,fontsize=9)
fig.tight_layout(pad=.7)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
