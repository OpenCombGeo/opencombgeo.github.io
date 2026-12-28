"""Reproduce the mathematical comparison in Figure 1."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator,FuncFormatter
from datetime import datetime,timezone
k=np.arange(1,13)
fig,ax=plt.subplots(figsize=(7.1,3.3))
plt.rcParams.update({'font.size':10})
ax.plot(k,2.**k,'--',lw=1.6,color='#777777',label=r'Classical $2^k$')
ax.plot(k,2*3.**((k-1)/2),'o-',lw=2.0,ms=3,color='#1f665f',label=r'General $2\cdot3^{(k-1)/2}$')
ax.plot(k,k+1,'-',lw=1.8,color='#94622a',label=r'Conjectured $k+1$')
ku=k[1:]
ax.plot(ku,3*(1.5)**(ku-2),':',lw=2,color='#49638c',label=r'Ultrametric $3(3/2)^{k-2}$')
ax.scatter([2,3],[3,4.5],s=40,zorder=6,color='#a52d3a',edgecolor='white',linewidth=.6,label=r'Sharper $k=2,3$ bounds')
ax.set_yscale('log',base=2);ax.set_xlim(.8,12.25);ax.set_ylim(1.7,5800)
ax.set_xticks(k);ax.set_xlabel('Number of positive distance levels $k$');ax.set_ylabel(r'Base $C(k)$ in $|S|\leq C(k)^d$')
ax.yaxis.set_major_locator(FixedLocator([2,8,32,128,512,2048]));ax.yaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{int(x)}'))
ax.grid(axis='y',color='#d9dee2',linewidth=.6);ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',fontsize=8.7,frameon=False,ncol=1)
fig.tight_layout(pad=.5)
fig.savefig('figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig('figure-1.png',dpi=180,metadata={'Title':'Multilevel few-distance bounds'})
