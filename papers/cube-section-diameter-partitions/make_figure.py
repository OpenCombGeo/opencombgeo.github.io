"""Generate the two illustrations for the cube-section note."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
p=Path(__file__).parent
ink='#203d3d';teal='#17645d';muted='#a16a51'; pale='#e6efeb'
fig,axs=plt.subplots(1,2,figsize=(8,3.2))
for ax,n in zip(axs,[5,6]):
    s=np.linspace(0,n,400)
    u=np.minimum(s,n-s); r=n//2
    diam=np.minimum(u,r)
    d2=diam.copy()
    if n%2==0:
        d2=np.where(u<=r-1,u,(u+r-1)/2)
    ax.plot(s,diam,color=muted,lw=2.2,ls='--',label='diameter')
    ax.plot(s,d2,color=teal,lw=2.4,label='optimal two-part diameter')
    ax.fill_between(s,d2,diam,color='#cee3dd',alpha=.9)
    ax.set_xlabel(r'section height $s$',color=ink)
    ax.set_ylabel('diameter',color=ink)
    ax.set_title(fr'$n={n}$',color=ink,fontsize=12)
    ax.set_xlim(0,n);ax.set_ylim(0,r+.18)
    ax.set_xticks(range(n+1));ax.set_yticks(range(r+1))
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.17)
    ax.tick_params(colors=ink,labelsize=9)
handles,labels=axs[0].get_legend_handles_labels()
fig.legend(handles,labels,ncol=2,loc='lower center',frameon=False,fontsize=9)
fig.tight_layout(rect=(0,.12,1,1))
fig.savefig(p/'cube-profile.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'cube-profile.png',bbox_inches='tight',dpi=180,pad_inches=.05)
plt.close(fig)

fig,ax=plt.subplots(figsize=(8,2.1)); ax.axis('off')
xs=np.arange(5)
ys=np.array([0.,0.,.55,0.,0.])
labels=[r'\mathcal{G}(S)',r'\mathcal{G}(S^c)',r'z',r'\mathcal{G}(T^c)',r'\mathcal{G}(T)']
for i in range(4):
    ax.plot(xs[i:i+2],ys[i:i+2],color=muted,lw=2.0,zorder=1)
    txt=[r'$s$',r'$\geq t$',r'$\geq t$',r'$s$'][i]
    mid=(xs[i:i+2].mean(),ys[i:i+2].mean()+.17)
    ax.text(*mid,txt,fontsize=11,ha='center',color=ink)
for x,y,l,i in zip(xs,ys,labels,range(5)):
    ax.scatter(x,y,s=230,color=teal if i%2==0 else '#edf5f2',edgecolor=teal,lw=1.6,zorder=3)
    ax.text(x,y-.27 if i!=2 else y+.27,'$'+l+'$',color=ink,ha='center',va='center',fontsize=12)
ax.set_xlim(-.48,4.48);ax.set_ylim(-.48,.98)
fig.tight_layout()
fig.savefig(p/'johnson-bridge.pdf',bbox_inches='tight',pad_inches=.04)
fig.savefig(p/'johnson-bridge.png',bbox_inches='tight',dpi=180,pad_inches=.04)
