"""Plot exact finite-sample mean-width bound constants by quadrature."""
import numpy as np
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
n=np.arange(2,61)
def constant(d,N):
    return quad(lambda t: -np.expm1(N*np.log1p(-t**d/2))-(t**d/2)**N, 0.,1.,epsabs=1e-12)[0]
fig,ax=plt.subplots(figsize=(6.6,3.55))
ax.plot(n,(n-1)/(n+1),color='#254c63',lw=2.2,label='Upper (all dimensions)')
for d,color in [(2,'#357a67'),(3,'#b3893c'),(6,'#934b56')]:
    ax.plot(n,[constant(d,int(N)) for N in n],color=color,lw=1.8,label=f'Lower, d = {d}')
ax.set(xlabel='Sample size $N$',ylabel='Expected mean-width ratio',xlim=(2,60),ylim=(0,1.02))
ax.grid(alpha=.22);ax.legend(loc='lower right',frameon=True,fontsize=9)
fig.tight_layout()
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
