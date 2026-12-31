from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
root=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
a=np.linspace(.01,.95,400)
j=-.5*np.log(1-a*a)
fig,ax=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
ax[0].plot(a,j/2,label='Two-point cost / 2',color='#173d65',lw=2)
ax[0].plot(a,j/4,label='Full four-point cost / 4',color='#b86333',lw=2,ls='--')
ax[0].set(xlabel='Correlation $a$',ylabel='Normalized cost',title='A rare principal subpattern')
ax[0].legend(frameon=False,fontsize=8,loc='upper left')
for k,c in zip((3,4,6),('#173d65','#398b81','#b86333')):
    ratio=((1+(k-1)*a)/(1+a))**((k-1)/2)
    ax[1].plot(a,ratio,label=f'$k={k}$',color=c,lw=2)
ax[1].set(xlabel='Correlation $a$',ylabel='Critical constant ratio',title='Average radius / ordinary radius')
ax[1].legend(frameon=False,fontsize=8,loc='upper left')
for x in ax: x.grid(alpha=.18)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
