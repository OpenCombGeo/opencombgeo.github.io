import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(1,100,300)
fig,ax=plt.subplots(figsize=(6.3,3.3))
ax.plot(x,0.12*x,lw=2.3,c='#355c75',label='Exponential scale')
ax.plot(x,1.3*(x**(1/3)-1),lw=1.8,c='#ad713e',ls='--',label='Cube-root exponential scale')
ax.plot(x,0.58*np.log(x),lw=1.8,c='#777777',ls=':',label='Polynomial scale')
ax.set_xlabel('Ambient dimension')
ax.set_ylabel('Logarithm of reciprocal density')
ax.set_xlim(0,100); ax.set_ylim(0,12.5)
ax.set_xticks([]); ax.set_yticks([])
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,loc='upper left',fontsize=10)
fig.tight_layout()
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
