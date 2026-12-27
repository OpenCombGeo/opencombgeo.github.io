"""Illustrate the exact finite upper bound and the published comparison for K=4."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
q = np.logspace(np.log10(9),4,500)
K = 4
R = sum(q**i for i in range(K))
S = sum(q**i for i in range(K-1))
U = R-1
A0 = q**K+q
a = q*R/((q+1)*U)
b = q/U**2+A0*R/(q*S**3)
ours = (1+R*U/(q+1)*(3+a+np.sqrt((3+a)**2-8+4*b))/2)/R**2
previous = 2*q**(-1/6)+4*q**(-1/3)-5*q**(-1/2)
classic = (U**2+R)/R**2
lower = sum(q**i for i in range(K+1))/R**2
fig,ax = plt.subplots(figsize=(7.1,3.55))
ax.loglog(q,classic,ls=':',lw=1.6,color='#777777',label='Etzion–Raviv bound (2015)')
ax.loglog(q,previous,lw=2,color='#a86533',label='Blokhuis et al. explicit bound (2022)')
ax.loglog(q,ours,lw=2.3,color='#1f7568',label='Weighted bound (this paper)')
ax.loglog(q,lower,ls='--',lw=1.6,color='#4b637d',label='Plücker construction (2015)')
ax.set_xlabel('Field size $q$ (log scale)')
ax.set_ylabel('Cardinality / $[4]_q^2$')
ax.set_xlim(9,1e4)
ax.grid(True,which='major',alpha=.18)
ax.legend(loc='lower left',frameon=False,fontsize=9)
fig.tight_layout(pad=.4)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=220,bbox_inches='tight',facecolor='white')
