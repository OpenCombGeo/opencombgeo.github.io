"""Exact limiting curve and one period of the geometric-grid potential."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
matplotlib.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'cm','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
k=np.linspace(.002,2.6,1000); G=2*k*np.tanh(1/(2*k))
c='#00666b'
axs[0].plot(k,G,color=c,lw=2)
axs[0].axhline(1,color='#aaa',lw=.8,ls=':')
axs[0].set(xlabel=r'$\kappa=q/\log n$',ylabel=r'Limit of $\beta_{n,q}^2$',xlim=(0,2.6),ylim=(0,1.04))
axs[0].grid(alpha=.14)
r=4
lo=(1+1/r)/2;hi=(1+r)/2
t=np.linspace(0,np.log(r),800);y=lo*np.exp(t)
f=2/y-1/y**2
mean=2*(r-1)/((r+1)*np.log(r))
axs[1].plot(t/np.log(r),f,color=c,lw=2)
axs[1].axhline(mean,color='#b87b42',ls='--',lw=1.5,label='Period mean')
axs[1].set(xlabel='Normalized logarithmic scale',ylabel=r'$f_4(y)$',xlim=(0,1),ylim=(.6,1.04))
axs[1].legend(frameon=False,loc='lower center',fontsize=9)
axs[1].grid(alpha=.14)
for ax in axs:
 ax.spines[['right','top']].set_visible(False)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Sharp product-code transition and geometric-grid potential'})
fig.savefig(p/'figure-1.png',dpi=180)
