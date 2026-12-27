from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
beta=np.linspace(0,6.2,400)
t=6
lo=np.maximum(0,np.minimum(t,2*t-2*beta))
up=np.minimum(np.maximum(0,2*t-2*beta),np.maximum(t,t+t//2-2*beta))
prior_lo=np.maximum(0,np.minimum(t,t+1-2*beta))
prior_up=np.maximum(0,2*t-2*beta)
plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(8.8,3.0))
ax.axvspan(t//2/2,6.2,color='#327674',alpha=.10)
ax.plot(beta,prior_up,color='#a3aeb6',ls='--',linewidth=1.6,label='Earlier sampling upper')
ax.plot(beta,prior_lo,color='#a3aeb6',ls=':',linewidth=1.6,label='Earlier lower')
ax.plot(beta,up,color='#496a9a',ls='--',linewidth=2,label='New upper')
ax.plot(beta,lo,color='#327674',linewidth=2,label='New lower')
ax.set(xlim=(0,6.2),ylim=(-.2,12.3),xlabel=r'Error exponent $\beta$',ylabel=r'Cardinality exponent')
ax.set_xticks([0,.5,1.5,3,4,5,6])
ax.grid(alpha=.21)
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,loc='upper right',fontsize=9,ncol=2)
fig.tight_layout(pad=.5)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=200,facecolor='white',bbox_inches='tight')
