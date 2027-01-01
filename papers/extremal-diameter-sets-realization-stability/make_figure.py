from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parent/'mpl-cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
a,b=.5,.38
r=np.sqrt(1-b*b)
c=np.sqrt(1-a*a-b*b)
s=np.linspace(-a,a,401)
curve=b*np.sqrt(c*c+s*s)/r
fig,ax=plt.subplots(figsize=(6.55,3.8))
ax.set(xlim=(-.82,.82),ylim=(-.53,.53),aspect='equal')
ax.axis('off')
ax.fill_between(s,-curve,curve,color='#dfeeea')
for d in (-1,1):
    ax.fill_between(s,d*curve,d*b,color='#f4ddbb')
    ax.plot(s,d*curve,color='#b96b16',lw=1.35)
    ax.plot([-a,a],[d*b,d*b],color='#273e53',lw=1.4)
    ax.plot([d*a,d*a],[-b,b],color='#273e53',lw=1.4)
    ax.plot([-a,a],[d*b,d*b],'o',ms=4,color='#273e53')
def lab(x,y,t,k=12):
    ax.text(x,y,t,ha='center',va='center',fontsize=k,color='#142e43')
lab(0,.451,r'$P_k^{+}\qquad(t=b)$')
lab(0,-.451,r'$P_\ell^{+}\qquad(t=-b)$')
lab(-.616,0,r'$P_j^{-}$',14)
lab(.616,0,r'$P_i^{-}$',14)
lab(-.6,.39,r'$u_{kj}$')
lab(.6,.39,r'$u_{ki}$')
lab(-.6,-.39,r'$u_{\ell j}$')
lab(.6,-.39,r'$u_{\ell i}$')
lab(0,.09,r'$|y|\leq b$',15)
lab(0,-.09,r'$H(v)=M\cdot v+r|Pv|$',14)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
