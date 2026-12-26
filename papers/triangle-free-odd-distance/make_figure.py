from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','mathtext.fontset':'stix','axes.titlesize':11})
fig,axes=plt.subplots(1,3,figsize=(8.5,2.95),layout='constrained')
teal='#296d69'
for ax in axes:
    ax.set_aspect('equal')
    ax.set_xlim(-.5,4.5)
    ax.set_ylim(4.5,-.5)
    ax.set_xticks(range(5),labels=range(5))
    ax.set_yticks(range(5),labels=range(5))
    ax.xaxis.tick_top()
    ax.tick_params(axis='both',length=0,pad=3,labelsize=9)
    for sp in ax.spines.values(): sp.set_visible(False)
    for r in range(5):
        for c in range(5):
            ax.add_patch(Rectangle((c-.46,r-.46),.92,.92,facecolor='#f4f7f6',edgecolor='#aabeb8',linewidth=.75))
for ax,title,lx,ly,fill in [
    (axes[0],'(a) One row',r'$b_{ik}$',r'$a_{ij}$','#78aaa5'),
    (axes[1],'(b) One column',r'$c_{hj}$',r'$\{a_{ij},b_{ij}\}$','#d0a260'),
]:
    ax.set_title(title,pad=10)
    ax.set_xlabel(lx,labelpad=5); ax.xaxis.set_label_position('bottom')
    ax.set_ylabel(ly,labelpad=6)
    for i in range(5):
        for j in range(5):
            if i!=j:
                ax.add_patch(Rectangle((j-.46,i-.46),.92,.92,facecolor=fill,edgecolor='none'))
                ax.plot(j,i,'o',color='#294540',ms=2.8)
            else:
                ax.plot(j,i,'x',color='#697e76',ms=4.5,mew=.8)
ax=axes[2]
ax.set_title('(c) A transversal',pad=10)
ax.set_xlabel('column $j$',labelpad=5); ax.set_ylabel('row $i$',labelpad=6)
for i in range(5):
    j=(i+1)%5
    ax.add_patch(Rectangle((j-.46,i-.46),.92,.92,facecolor='#b8cdbb',edgecolor=teal,linewidth=1))
    ax.text(j,i,r'$d_1$',ha='center',va='center',fontsize=10,color='#284c40')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
