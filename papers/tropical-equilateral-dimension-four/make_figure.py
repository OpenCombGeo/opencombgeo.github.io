"""Regenerate the coordinate-matrix illustration of the seven-point witness."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap,BoundaryNorm
P=Path(__file__).resolve().parent
X=np.array([[0,0,0,0,1],[0,0,0,1,0],[0,0,1,0,0],[0,0,1,2,2],[0,0,2,1,2],[0,0,2,2,1],[0,2,2,2,2]])
fig,ax=plt.subplots(figsize=(3.9,3.8))
cmap=ListedColormap(['#f2f4f3','#b2cfce','#2b6874'])
ax.imshow(X,cmap=cmap,norm=BoundaryNorm([-.5,.5,1.5,2.5],3),aspect='equal')
ax.set_xticks(range(5),[r'$x_0$',r'$x_1$',r'$x_2$',r'$x_3$',r'$x_4$'])
ax.xaxis.tick_top()
ax.set_yticks(range(7),[r'$p_'+str(i+1)+'$' for i in range(7)])
ax.set_xticks(np.arange(-.5,5,1),minor=True);ax.set_yticks(np.arange(-.5,7,1),minor=True)
ax.grid(which='minor',color='white',linewidth=2)
ax.tick_params(which='both',length=0,labelsize=11)
for i in range(7):
 for j in range(5):ax.text(j,i,str(X[i,j]),ha='center',va='center',color='white' if X[i,j]==2 else '#172f36',fontsize=12)
for side in ax.spines.values():side.set_visible(False)
for lab in ax.get_xticklabels()[:3]:lab.set_color('#9c6841');lab.set_fontweight('bold')
fig.tight_layout(pad=.4)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
