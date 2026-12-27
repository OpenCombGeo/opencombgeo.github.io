"""Illustrate normalized length bounds, not a numerical extremal search."""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
plt.rcParams.update({'font.size':11, 'mathtext.fontset':'stix','font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8,3.8),sharey=True)
for ax,q,c,end,f,g in [
    (axs[0],2,'#147b79',1/3,lambda x:1.5+2.5*x,lambda x:2*(1+x)),
    (axs[1],3,'#4174a8',.5,lambda x:1+2*x,lambda x:1.5*(1+x))]:
    x=np.linspace(0,1.05,250)
    a=np.linspace(0,end,120);b=np.linspace(end,1.05,160)
    ax.plot(x,g(x),color='#828486',lw=1.5,label='AntiGriesmer relaxation')
    ax.plot(a,f(a),color=c,lw=2.8,label='Exact after rounding')
    ax.plot(b,f(b),color=c,lw=1.65,ls='--',label='Upper bound')
    ax.scatter([0,end],[f(0),f(end)],s=24,c=c,zorder=3)
    ax.axvline(end,c=c,lw=.8,ls=':',alpha=.6)
    ax.set_xlim(0,1.05);ax.set_ylim(.9,4.35)
    ax.set_xlabel(r'$t/k=(D-k)/k$')
    ax.set_title('Binary ($q=2$)' if q==2 else 'Ternary ($q=3$)',fontsize=12)
    ax.set_xticks([0,end,1]);ax.set_xticklabels(['0',r'$1/3$' if q==2 else r'$1/2$','1'])
    ax.grid(axis='y',color='#e4e6e8',lw=.8);ax.set_axisbelow(True)
    ax.spines[['top','right']].set_visible(False)
axs[0].set_ylabel(r'Normalized length $n/k$')
h,l=axs[0].get_legend_handles_labels()
fig.legend(h,l,ncol=3,loc='lower center',frameon=False,fontsize=9.4)
fig.subplots_adjust(left=.11,right=.98,top=.89,bottom=.22,wspace=.14)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=240,facecolor='white')
