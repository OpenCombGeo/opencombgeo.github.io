"""Exact integer counts for Figure 1; the only floating conversion is plotting."""
import os
from pathlib import Path
from fractions import Fraction
from math import prod
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
os.environ['SOURCE_DATE_EPOCH']='1798243200'
root=Path(__file__).resolve().parent

def choose_q(n,k,q):
    if not 0 <= k <= n:
        return 0
    return prod(q**(n-i)-1 for i in range(k))//prod(q**(k-i)-1 for i in range(k))

def graph_size(q,n,k,u,ell,t):
    m=n-k
    d=t+1
    def g(a):
        return sum((-1)**j*q**(j*(j-1)//2)*choose_q(u-a,j,q)*q**(m*(d-a-j))
                   for j in range(min(u-a,d-a)+1))
    return sum(choose_q(u,a,q)*g(a) for a in range(ell,min(u,d)+1))

n,k,u,ell=11,5,6,3
assert graph_size(2,n,k,u,ell,2)==1395
assert graph_size(2,n,k,u,ell,3)==80166
qs=[2,3,4,5]
ts=[2,3,4]
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.labelsize':10,'legend.fontsize':9})
fig,ax=plt.subplots(figsize=(6.3,2.95))
colors=['#2a606c','#7292aa','#c49b58','#9daba8']
w=.15
for i,q in enumerate(qs):
    ratios=[]
    for t in ts:
        L=graph_size(q,n,k,u,ell,t)
        K=q**(ell*(u-ell)+(n-k)*(t+1-ell))
        U=Fraction(choose_q(u,ell,q)*choose_q(n-ell,t+1-ell,q),
                   choose_q(k-ell,t+1-ell,q))
        assert K < L <= U
        if t==ell-1:
            assert L==U
        ratios.append(float(Fraction(L,K)))
    ax.bar([t+(i-1.5)*w for t in ts],ratios,width=w*.92,bottom=None,
           color=colors[i],label=f'$q={q}$',zorder=3)
ax.axhline(1,color='#333333',lw=.8,ls='--',zorder=4)
ax.set_xticks(ts,['$2$ (exact optimum)','$3$','$4$'])
ax.set_xlabel('Maximum pairwise intersection dimension $t$')
ax.set_ylabel(r'Ratio $L_q/K$')
ax.set_ylim(0,3.05)
ax.set_yticks([0,1,2,3])
ax.yaxis.grid(True,alpha=.16,zorder=0)
ax.legend(frameon=False,ncol=4,loc='upper center',bbox_to_anchor=(.5,1.15))
fig.subplots_adjust(left=.12,right=.99,top=.87,bottom=.22)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
