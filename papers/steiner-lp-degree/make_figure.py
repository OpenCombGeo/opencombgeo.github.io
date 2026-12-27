from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','mathtext.fontset':'stix','axes.spines.top':False,'axes.spines.right':False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.65),gridspec_kw={'width_ratios':[.95,1.5]})
m=6
A=np.eye(m)
ax.imshow(A,cmap=ListedColormap(['#dce7df','#206a4c']),vmin=0,vmax=1)
ax.set_xticks(np.arange(-.5,m,1),minor=True);ax.set_yticks(np.arange(-.5,m,1),minor=True)
ax.grid(which='minor',color='white',linewidth=1.5);ax.tick_params(which='both',bottom=False,left=False,labelleft=False,labelbottom=False)
for i in range(m):
 for j in range(m):
  ax.text(j,i,r'$1$' if i==j else r'$-r$',ha='center',va='center',fontsize=10,color='white' if i==j else '#31493e')
ax.set_xlabel('Simplex matrix')
ax.spines[:].set_visible(False)
x=np.linspace(.85,2.1,400); y=2*np.exp(-1/x)
bx.plot(x,y,color='#206a4c',lw=2.2,label=r'$2e^{-1/x}$')
crit=1/np.log(2)
bx.axhline(1,color='#666666',lw=1,ls='--')
bx.axvline(crit,color='#bd7a42',lw=1,ls='--')
bx.scatter([crit],[1],color='#bd7a42',zorder=4)
bx.annotate(r'$x=1/\log 2$',xy=(crit,1),xytext=(1.68,.78),arrowprops={'arrowstyle':'-','color':'#bd7a42'},ha='center',color='#8c562d')
bx.set(xlim=(.85,2.1),ylim=(.6,1.3),xlabel=r'$x=m/q$',ylabel='Limiting pair expression')
bx.grid(alpha=.15)
bx.legend(loc='upper left',frameon=False)
fig.tight_layout(pad=.9)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=200,bbox_inches='tight')
plt.close(fig)
