from pathlib import Path
from math import comb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
def turan(d,n):
 a,b=divmod(n,d)
 return (n*n-(d-b)*a*a-b*(a+1)*(a+1))//2
def value(d,n):
 if n<=d+1:return comb(n,2)
 if n<=2*d+1:return turan(d,n)
 return d*(n-1)
fig,axes=plt.subplots(1,3,figsize=(7.0,2.38),sharey=False)
for d,ax in zip((3,4,5),axes):
 ns=list(range(2,2*d+6))
 for group,color,marker,label in [(list(range(2,d+2)),'#326b8d','o','Clique'),(list(range(d+2,2*d+2)),'#c27936','s','Turán')]:
  ax.plot(group,[value(d,n) for n in group],marker=marker,ms=4.0,ls='none',color=color,label=label)
 tail=list(range(2*d+2,2*d+6))
 ax.plot(tail,[value(d,n) for n in tail],lw=1.5,marker='o',ms=2.8,color='#186a54',label='Linear')
 ax.axvline(2*d+2,color='#969696',ls=':',lw=.8)
 ax.set_title(f'$d={d}$',fontsize=11)
 ax.set_xlabel('$n$',fontsize=9,labelpad=1)
 ax.set_xticks([2,d+1,2*d+2,2*d+5])
 ax.tick_params(labelsize=8,length=2)
 ax.grid(axis='y',alpha=.2,linewidth=.6)
 ax.spines[['top','right']].set_visible(False)
 ax.set_ylim(0, d*(2*d+4)*1.08)
axes[0].set_ylabel('$D_B(n)$',fontsize=9)
handles,labels=axes[0].get_legend_handles_labels()
fig.legend(handles,labels,ncol=3,loc='lower center',frameon=False,bbox_to_anchor=(.5,-.01),fontsize=8)
fig.subplots_adjust(left=.085,right=.985,top=.89,bottom=.245,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
