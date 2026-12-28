"""Reproducible analytic profiles; no numerical evidence used in the proof."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
n=7
fig,axs=plt.subplots(1,2,figsize=(8.5,2.85),layout='constrained')
blue='#245a91'; orange='#a65123'
for k in range(1,4):
 q=n-2*k+2
 a=np.linspace(0.0001,1,300);s=k-1+a
 # q=7,5,3 for n=7
 axs[0].plot(s,np.full_like(s,q),color=blue,lw=2.3)
 axs[0].scatter([k],[q],s=22,color=blue,zorder=3)
 if k>1: axs[0].scatter([k-1],[q],s=26,facecolor='white',edgecolor=blue,zorder=3)
 tv=(s-a/q)/s
 eu=np.sqrt((2*(k-1)+a*a*(q-1)/q)/(2*(k-1)+2*a*a))
 axs[1].plot(s,eu,color=blue,lw=2.2,label='Euclidean' if k==1 else None)
 axs[1].plot(s,tv,color=orange,lw=2.2,ls='--',label='Total variation' if k==1 else None)
 axs[1].scatter([k],[eu[-1]],s=18,color=blue,zorder=3)
 axs[1].scatter([k],[tv[-1]],s=18,color=orange,zorder=3)
 if k>1:
  axs[1].scatter([k-1],[1],s=20,facecolor='white',edgecolor=blue,zorder=3)
  axs[1].scatter([k-1],[1],s=35,facecolor='none',edgecolor=orange,zorder=3)
b=np.linspace(.0001,.5,250)
axs[0].plot(3+b,[2]*len(b),color=blue,lw=2.3,label='Euclidean')
axs[0].scatter([3],[2],s=26,facecolor='white',edgecolor=blue,zorder=3)
axs[0].plot([3,3.5],[3,3],color=orange,lw=2.2,ls='--',label='Total variation')
axs[0].set(xlabel='Section sum $s$',ylabel='First strict-reduction count',xlim=(0,3.5),ylim=(1.6,7.5),yticks=[2,3,5,7])
axs[1].plot(3+b,np.sqrt((5+(1-b/2)**2+(b/2)**2)/6),color=blue,lw=2.2)
axs[1].axvspan(3,3.5,color='#d9d9d9',alpha=.6,zorder=0)
axs[1].set(xlabel='Section sum $s$',ylabel='Normalized optimum diameter',xlim=(0,3.5),ylim=(.6,1.015))
for ax in axs:
 ax.grid(alpha=.22,lw=.6)
 ax.legend(loc='lower left',frameon=False,fontsize=9)
fig.savefig(p/'figure-1.png',dpi=180)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
