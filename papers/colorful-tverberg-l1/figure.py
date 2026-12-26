"""Illustrate the two-block signed-cut configuration for k=4."""
from itertools import combinations
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap, BoundaryNorm
here=Path(__file__).resolve().parent
sets=list(combinations(range(1,5),2))
A=np.array([[1 if i in S else -1 for S in sets] for i in range(1,5)])
fig, axes=plt.subplots(1,2,figsize=(6.3,2.1),sharey=True,gridspec_kw={'wspace':.16})
for j,ax in enumerate(axes):
    arr=np.vstack([A,np.zeros_like(A)]) if j==0 else np.vstack([np.zeros_like(A),A])
    cmap=ListedColormap(['#d9b8a5','#f2f3f2','#9fc9c1']); norm=BoundaryNorm([-1.5,-.5,.5,1.5],3)
    ax.imshow(arr,cmap=cmap,norm=norm,aspect='auto')
    for i in range(8):
        for l in range(6):
            ax.text(l,i,{1:'+',-1:'−',0:'0'}[arr[i,l]],ha='center',va='center',fontsize=10,color='#203b37' if arr[i,l] else '#8d9594')
    ax.set_xticks(range(6),[''.join(map(str,S)) for S in sets],fontsize=9)
    ax.set_yticks(range(8),[f'{"A" if i<4 else "B"}{i%4+1}' for i in range(8)],fontsize=9)
    ax.set_title(f'Coordinate block {j+1}',fontsize=10,pad=6)
    ax.set_xticks(np.arange(-.5,6,1),minor=True);ax.set_yticks(np.arange(-.5,8,1),minor=True)
    ax.grid(which='minor',color='white',linewidth=.8);ax.tick_params(which='both',length=0)
    ax.axhline(3.5,color='#627876',lw=1.5)
    for spine in ax.spines.values():spine.set_visible(False)
fig.subplots_adjust(left=.09,right=.99,top=.89,bottom=.15)
fig.savefig(here/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(here/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
