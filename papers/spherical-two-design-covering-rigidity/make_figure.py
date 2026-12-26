from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Rectangle

base = Path(__file__).resolve().parent
(base/'figures').mkdir(exist_ok=True)
n, k = 6, 3
a = n//k
groups = np.repeat(np.arange(k), a)
levels = np.full((n+1,n+k),-a,dtype=int)
levels[:,:n] = 1
for i in range(n):
    levels[i+1,i] = -a
    levels[i+1,n+groups[i]] = 1

fig, ax = plt.subplots(figsize=(7.1,2.7),layout='constrained')
navy='#314863'
rust='#A35F2D'
cmap=ListedColormap(['#f3e3d8','#e5ebf3'])
norm=BoundaryNorm([-2.5,-.5,1.5],cmap.N)
ax.imshow(levels,cmap=cmap,norm=norm,aspect='auto')
for i in range(n+1):
    for j in range(n+k):
        v=levels[i,j]
        ax.text(j,i,str(v),ha='center',va='center',fontsize=9.4,color=navy if v==1 else rust)
for i in range(n):
    for j in (i,n+groups[i]):
        ax.add_patch(Rectangle((j-.5,i+.5),1,1,fill=False,lw=1.2,ec=navy))
for y in np.arange(n+2)-.5:
    ax.axhline(y,color='white',lw=.8,zorder=0)
for x in np.arange(n+k+1)-.5:
    ax.axvline(x,color='white',lw=.8,zorder=0)
for x in (a-.5,2*a-.5,n-.5):
    ax.axvline(x,color='#78889b',lw=1,ls=(0,(3,3)))
ax.set_xticks(range(n+k),[rf'$v_{i+1}$' for i in range(n)]+[rf'$z_{i+1}$' for i in range(k)])
ax.set_yticks(range(n+1),[r'$F$']+[rf'$F_{i+1}$' for i in range(n)])
ax.xaxis.tick_top()
ax.tick_params(length=0,pad=3,labelsize=10)
ax.set_xlim(-.5,n+k-.5)
ax.set_ylim(n+.5,-.5)
for spine in ax.spines.values():
    spine.set_visible(False)
fig.savefig(base/'figures'/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(base/'figure-1.png',dpi=180,facecolor='white')
plt.close(fig)
