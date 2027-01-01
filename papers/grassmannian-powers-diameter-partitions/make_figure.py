"""Finite Grassmann and chart branch polynomials (r=3,m=8,q=2)."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from math import prod
q,r,m=2,3,8
def g(n,k):
    return prod(q**n-q**i for i in range(k))//prod(q**k-q**i for i in range(k))
def coeff(h,j,chart):
    a=g(r-h,j)
    if chart:return a*q**(m*h)*prod(q**m-q**i for i in range(j))
    return a*q**(j*(h+j))*g(m+h,h+j)
x=np.linspace(-.9,.26,1001);z=(np.exp(x)/q**m)**2
fig,axes=plt.subplots(1,2,figsize=(8,3.35),sharey=True)
colors=['#253b54','#ae4d21','#077470','#71479a']
for chart,ax in enumerate(axes):
    values=[]
    for h in range(r+1):
        a=[coeff(h,j,chart) for j in range(r-h+1)]
        assert sum(a)==(q**(r*m) if chart else g(m+r,r))
        y=np.log(z**(h/2)*np.polynomial.polynomial.polyval(z,a))
        values.append(y)
        ax.plot(x,y,'--',lw=1,color=colors[h],alpha=.75)
    for h,y in enumerate(values):
        ax.plot(x,np.where(y==np.max(values,axis=0),y,np.nan),lw=2.8,color=colors[h],label=f'$h={h}$')
    ax.spines[['top','right']].set_visible(False)
    ax.set(title=['Grassmannian','Chart'][chart],xlabel=r'$\log(Q\sqrt{z})$',ylim=(-.65,2.1),xlim=(x[0],x[-1]))
    ax.grid(alpha=.15)
axes[0].set_ylabel('Logarithm of branch value')
axes[1].legend(frameon=False,loc='upper left',ncol=2)
fig.tight_layout()
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
