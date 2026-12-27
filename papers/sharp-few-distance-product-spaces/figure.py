"""Illustrate the unwrapped/short arc and scalar power correction."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(7.1,2.85),gridspec_kw={'width_ratios':[1,1.3]})
left,right=ax
th=np.linspace(0,2*np.pi,400)
left.plot(np.cos(th),np.sin(th),color='#777',lw=1.6)
a,b=.78,.7
t,u=np.pi*a,-np.pi*b
long=np.linspace(u,t,250);short=np.linspace(t,u+2*np.pi,150)
left.plot(np.cos(long),np.sin(long),color='#a86533',lw=3,alpha=.72)
left.plot(np.cos(short),np.sin(short),color='#1f7568',lw=3.5)
for v,lab in [(t,'$t$'),(u,'$u$'),(0,'$0$')]:
 left.plot(np.cos(v),np.sin(v),'o',color='#26384b',ms=4)
 left.text(1.13*np.cos(v),1.13*np.sin(v),lab,ha='center',va='center',fontsize=12)
left.text(.34,.26,'unwrapped',ha='center',color='#a86533',fontsize=9)
left.text(-.45,.02,'short arc',ha='center',color='#1f7568',fontsize=9)
left.set(xlim=(-1.25,1.25),ylim=(-1.25,1.25),aspect='equal');left.axis('off')
z=np.linspace(0,2,400); p=1.5
original=z**p; cyc=np.minimum(z,2-z)**p; correction=original-cyc
right.plot(z,original,color='#a86533',lw=1.8,label='$z^p$')
right.plot(z,cyc,color='#1f7568',lw=2,label='cyclic distance power')
right.plot(z,correction,color='#4b637d',ls='--',lw=1.65,label='correction $g(z)$')
right.axvline(1,color='#aaa',lw=1,ls=':');right.set(xlabel='$z=a+b$',ylabel='Distance power ($p=3/2$)',xlim=(0,2),ylim=(0,3));right.grid(alpha=.15);right.legend(loc='upper left',frameon=False,fontsize=8)
fig.tight_layout(pad=.4)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=220,bbox_inches='tight',facecolor='white')
