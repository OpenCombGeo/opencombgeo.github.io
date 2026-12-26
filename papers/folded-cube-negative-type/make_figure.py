from pathlib import Path
from math import comb
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.7), sharey=True)
for ax, n in zip(axes.flat, range(32, 36)):
    N = n + n % 2
    m = (N-2)//2
    hi = m if n % 2 == 0 else m-1
    us = list(range(1, hi+1, 2))
    js = [2*u+2 for u in us]
    bs = [comb(m,u)/comb(2*m,2*u) for u in us]
    max_b = max(bs)
    ax.vlines(js, min(bs)*.7, bs, color='#b6cecc', lw=1.0)
    ax.scatter(js,bs,s=16,color='#17665b',zorder=3)
    leaders = [(j,b) for j,b in zip(js,bs) if b == max_b]
    ax.scatter([j for j,b in leaders],[b for j,b in leaders],
               s=52,facecolors='none',edgecolors='#a06624',lw=1.5,zorder=4)
    for j,b in leaders:
        ax.annotate(f'{j}',(j,b),xytext=(0,7),
                    textcoords='offset points',ha='center',fontsize=8,
                    color='#824815')
    ax.set_yscale('log')
    ax.set_xlim(0,37.5)
    ax.set_ylim(5e-6,3.8)
    ax.set_xticks([4,12,20,28,36])
    ax.set_title(rf'$n={n}$',fontsize=11)
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',color='#d5dfdc',lw=.65,ls=':')
    ax.tick_params(labelsize=8, length=3)
for ax in axes[-1,:]:
    ax.set_xlabel(r'Walsh degree $j$')
for ax in axes[:,0]:
    ax.set_ylabel(r'Leading ratio $B_u$')
fig.tight_layout(pad=1.0)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
