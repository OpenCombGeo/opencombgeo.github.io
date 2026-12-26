from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

# Twice the rational coordinates appearing in the paper.
V = [(0,0),(0,1),(1,0),(1,1)]
p, q = [], []
for u,v in V:
    c1,c2 = (-1)**u, (-1)**v
    c3 = c1*c2
    p.append([3,c1,c1,c2,0,c3,2*c3])
    q.append([-3,0,c1,2*c2,c2,c3,c3])
x = np.array(p+q, dtype=int)
dist4 = ((x[:,None,:]-x[None,:,:])**2).sum(axis=2)
assert (dist4%4 == 0).all()
D = dist4//4
values = [0,3,6,7,10,13,14,15]
assert all(sorted(row.tolist()) == values for row in D)
idx = np.searchsorted(values,D)
colors = ['#f8f8f8','#cfdeee','#9fbad7','#789bc2',
          '#fde4bf','#f8ca8e','#ecb171','#d49560']

plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix',
                     'font.size':10,'pdf.fonttype':42,'savefig.dpi':180})
fig,ax = plt.subplots(figsize=(4.65,4.35))
fig.subplots_adjust(left=.16,right=.975,bottom=.07,top=.89)
ax.imshow(idx,cmap=ListedColormap(colors),
          norm=BoundaryNorm(np.arange(-.5,len(values)+.5),len(values)))
labels = [f'$p_{{{u}{v}}}$' for u,v in V]+[f'$q_{{{u}{v}}}$' for u,v in V]
ax.set_xticks(range(8),labels=labels); ax.set_yticks(range(8),labels=labels)
ax.tick_params(axis='both',length=0)
ax.xaxis.tick_top()
for k in np.arange(-.5,8,1):
    ax.axhline(k,color='white',lw=.8)
    ax.axvline(k,color='white',lw=.8)
for i in range(8):
    for j in range(8):
        ax.text(j,i,str(D[i,j]) if i!=j else '–',ha='center',va='center',
                color='#263746',fontsize=10)
ax.axhline(3.5,color='#596b7a',lw=1.6)
ax.axvline(3.5,color='#596b7a',lw=1.6)
for spine in ax.spines.values():
    spine.set_color('#596b7a')
ax.set_xlim(-.5,7.5);ax.set_ylim(7.5,-.5)
path=Path(__file__).resolve().parent
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(path/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
            'Title':'Squared distances of the seven dimensional simplex'})
fig.savefig(path/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
