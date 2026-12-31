"""Illustrate the exact dimension law; no numerical search or certificate."""
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'axes.labelsize':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.5,2.4),constrained_layout=True)
teal='#176b5b'; grey='#73878b'
def r2(j):return (1-1/j)/2
def plot(ax,k):
    lo,hi=r2(k),.5
    L=k+(k+1)//2
    dend=max(k,(4*k+2)//3)
    split=r2(L)
    ax.set_title(f'Disjoint simplices, $k=m={k}$')
    ax.set_xlabel(r'$R^2$')
    ax.set_ylabel('Minimum dimension')
    ax.axvspan(lo-.003,lo,color='#edf0f1',zorder=0)
    ax.text(lo-.0015,L-.15,'No\nrealization',ha='center',va='center',rotation=90,color=grey,fontsize=8)
    def seg(x,y,d):
        ax.plot([x,y],[d,d],lw=2.2,color=teal,zorder=2)
        ax.plot(x,d,'o',color=teal,ms=5,zorder=4)
        ax.plot(y,d,'o',mfc='white',mec=teal,ms=5,zorder=4)
    if k%2==0:
        seg(lo,split,L-1);seg(split,hi,L)
        ticks=[lo,split,hi];labels=[f'$R_{{{k}}}^2$',f'$R_{{{L}}}^2$',r'$R_*^2$']
    else:
        seg(lo,hi,L-1)
        ticks=[lo,hi];labels=[f'$R_{{{k}}}^2$',r'$R_*^2$']
    ax.plot(hi,dend,'o',color=teal,ms=5,zorder=4)
    ax.set_xticks(ticks,labels)
    ax.set_xlim(lo-.003,hi+.002)
    ax.set_ylim(dend-.5,L+.55);ax.set_yticks(range(dend,L+1))
    ax.grid(axis='y',alpha=.2,zorder=0)
plot(axs[0],12);plot(axs[1],11)
p=Path(__file__).parent
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
