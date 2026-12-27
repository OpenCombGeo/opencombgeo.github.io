from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).parent
blue,red,green='#2874A6','#B03A2E','#247A5B'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.6),layout='constrained',gridspec_kw={'width_ratios':[1.1,1.3]})
ax=axs[0]
ax.set_title('Universal implications',fontsize=11)
ax.axhline(1,color='#cccccc',lw=1)
ax.axhline(0,color='#cccccc',lw=1)
ax.scatter([1,2,3],[1,1,1],color=blue,s=35,zorder=3)
ax.scatter([1],[0],color=blue,s=35,zorder=3)
ax.scatter([.5,1.5,2.5,3.5],[1]*4,marker='x',color=red,s=39,zorder=3)
ax.scatter([.5,1.5,2,2.5,3,3.5],[0]*6,marker='x',color=red,s=39,zorder=3)
ax.set(xlim=(.35,3.65),ylim=(-.45,1.45),yticks=[0,1],yticklabels=['all metrics','invariant'],xticks=[.5,1,1.5,2,2.5,3,3.5],xlabel=r'ratio $q/p$ (admissible range)')
ax.tick_params(axis='both',labelsize=8);ax.spines[['left','right','top']].set_visible(False)
ax=axs[1]
ax.set_title('Intrinsic geodesic thresholds',fontsize=11)
for m0,m1,k,label,color,marker in [(3,7,1,'real',blue,'o'),(2,4,2,'complex',red,'s'),(2,2,4,'quaternionic',green,'D')]:
    m=np.linspace(2,8,121);th=k*(m-1)/2-1
    ax.plot(m,th,color=color,lw=1,ls='--',alpha=.7)
    mm=np.arange(m0,m1+1);yy=k*(mm-1)/2-1
    ax.scatter(mm,yy,label=label,color=color,marker=marker,s=31,zorder=3)
ax.scatter([2],[-.5],facecolors='none',edgecolors=blue,marker='o',s=48,zorder=4)
ax.annotate('prior',(2,-.5),xytext=(2.23,-.76),fontsize=8,color=blue)
ax.set(xlim=(1.75,8),ylim=(-.9,4.2),xticks=np.arange(2,9),xlabel='projective dimension',ylabel=r'threshold $s$')
ax.legend(frameon=False,fontsize=7.6,loc='upper left',ncol=1)
ax.tick_params(labelsize=8);ax.spines[['right','top']].set_visible(False)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

