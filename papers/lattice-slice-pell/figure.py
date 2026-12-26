from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator
p=Path(__file__).resolve().parent
L,k=6,207
def F(t):
    return (L*t+1)*(L*(k+t)+1)*(2*L*(k-t)+1)
vals=[F(t) for t in range(k+1)]
maxval=max(vals)
assert [i for i,v in enumerate(vals) if v==maxval]==[119,120]
fig,axes=plt.subplots(1,2,figsize=(8.4,3.38),layout='constrained')
fig.patch.set_facecolor('white')
z=np.linspace(0,1,200)
ax=axes[0]
colors=['#236b61','#487ea6','#c17b38']
for y,col,label in zip((z,1+z,2*(1-z)),colors,
                        (r'$x: z$',r'$y: 1+z$',r'$w: 2(1-z)$')):
    ax.plot(z,y,color=col,lw=2.2,label=label)
ax.axvline(1/np.sqrt(3),color='#52686d',ls='--',lw=1.2)
ax.set(xlabel=r'Height $z$',ylabel='Interval width / L',title='Section widths',
       xlim=(0,1),ylim=(0,2.1))
ax.legend(loc='upper right',fontsize=8,frameon=True,framealpha=1,edgecolor='#ffffff')
ax=axes[1]
heights=np.arange(116,124)
diff=[F(int(t))-maxval for t in heights]
ax.bar(heights,diff,color=['#236b61' if t in (119,120) else '#a7b8bd' for t in heights],width=.62)
ax.scatter([119,120],[0,0],c='#236b61',s=30,zorder=4)
ax.set(xlabel='Integer section height',ylabel='Count minus maximum',
       title='Two maxima at dilation 207')
ax.set_xticks(heights)
ax.tick_params(axis='x',labelsize=8)
ax.yaxis.set_major_locator(MaxNLocator(5))
ax.axhline(0,color='#b5c3c4',lw=.8)
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#e4e9e9',linewidth=.75)
    ax.set_axisbelow(True)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'Title':'An example of two maximizing lattice sections'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
