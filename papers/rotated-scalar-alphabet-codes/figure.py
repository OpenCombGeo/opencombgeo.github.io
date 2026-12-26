"""Plot the exact binary formula. No numerical claim is needed for the proof."""
import numpy as np
from scipy.special import ndtr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':11,'font.family':'serif','axes.spines.top':False,'axes.spines.right':False})
w=np.linspace(0,8,900)
r=np.exp(-w*w/2)/np.sqrt(2*np.pi)/ndtr(w)
f=w+r
L=1+w*f
t=f/np.sqrt(L)
I=np.log(L)/2+w*r/2-np.log(2*ndtr(w))
t=np.r_[np.linspace(0.55,t[0],150,endpoint=False),t]
I=np.r_[np.zeros(150),I]
sel=t<=0.990
t,I=t[sel],I[sel]
fig,ax=plt.subplots(figsize=(6.1,3.8),layout='constrained')
ax.plot(t,I,color='#00695c',lw=2,label='Binary frames')
ax.plot(t,np.log(2)+I,color='#2e3658',lw=2,label='Nominal binary budget')
ax.plot(t,-np.log(1-t*t)/2,color='#ba6138',lw=2,ls='--',label='Unrestricted covering')
ax.axvline(np.sqrt(2/np.pi),color='#777777',lw=1,ls=':')
ax.set(xlabel='Target cosine $t$',ylabel='Exponent (nats per dimension)',xlim=(0.55,0.99),ylim=(0,2.1))
ax.legend(loc='upper left',frameon=False)
ax.grid(alpha=.14)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)

