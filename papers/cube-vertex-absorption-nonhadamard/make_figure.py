from pathlib import Path
from datetime import datetime, timezone
from functools import reduce
from math import lcm
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm

# Exact illustration of the case k=r=3.  This is not a computational proof.
F=2*sp.eye(3)-sp.ones(3)
U=sp.Matrix([[0,1,-1],[-1,0,1],[1,-1,0]])
B=sp.kronecker_product(F,sp.eye(3))+sp.kronecker_product(sp.ones(3),U)
M=sp.ones(10)
M[1:,1:]=B
V=M.inv().T
q=reduce(lcm,[int(sp.denom(x)) for x in V])
assert q==70
assert V.applyfunc(sp.sign)==M
matrices=[np.array(M.tolist(),dtype=int),np.array((q*V).tolist(),dtype=int)]
plt.rcParams.update({'font.family':'DejaVu Serif','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.3,3.05))
colors=ListedColormap(['#f4e3df','#dce9ec'])
norm=BoundaryNorm([-2,0,2],2)
for ax,data,title in zip(axs,matrices,[r'$M$',r'$70M^{-\mathsf{T}}$']):
    ax.imshow(np.sign(data),cmap=colors,norm=norm,interpolation='nearest')
    ax.set_xticks([]);ax.set_yticks([])
    ax.set_title(title,fontsize=12,pad=6)
    for i in range(10):
        for j in range(10):
            val=int(data[i,j])
            ax.text(j,i,f'{val:+d}'.replace('-','−'),ha='center',va='center',
                    fontsize=7.6 if ax is axs[1] else 8.5,color='#26343b')
    for b in [0.5,3.5,6.5]:
        ax.axhline(b,color='#71868c',lw=.8);ax.axvline(b,color='#71868c',lw=.8)
    for spine in ax.spines.values():
        spine.set_color('#71868c');spine.set_linewidth(.8)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.89,wspace=.10)
out=Path(__file__).resolve().parent
dt=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':dt,'ModDate':dt})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
