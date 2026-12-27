from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np
p=Path(__file__).resolve().parent
d=7
mat=np.array([[int(i<=3 or i>j) for j in range(1,d+1)] for i in range(1,d+1)])
fig,ax=plt.subplots(figsize=(3.8,3.55))
ax.imshow(mat, cmap=ListedColormap(['#ffffff','#333333']),vmin=0,vmax=1)
ax.set_xticks(np.arange(d),[rf'$b_{j}$' for j in range(1,d+1)],fontsize=12)
ax.set_yticks(np.arange(d),[rf'$a_{i}$' for i in range(1,d+1)],fontsize=12)
ax.tick_params(axis='both',which='both',length=0,pad=4)
ax.xaxis.tick_top()
ax.set_xticks(np.arange(-.5,d,1),minor=True)
ax.set_yticks(np.arange(-.5,d,1),minor=True)
ax.grid(which='minor',color='#b4b4b4',linewidth=.65)
ax.axhline(2.5,color='#000000',lw=1.6)
ax.axvline(2.5,color='#000000',lw=1.6)
for spine in ax.spines.values(): spine.set_color('#333333'); spine.set_linewidth(.8)
fig.subplots_adjust(left=.16,right=.97,top=.88,bottom=.03)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
