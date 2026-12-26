from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
a = 7
j = np.arange(a)
eps = (-1.)**j - 1/a
x = np.linspace(0, a, 1401)
# Integral of (x-t) over each unit interval [j,j+1].
H = sum(c * ((np.maximum(x-k, 0.)**2 - np.maximum(x-k-1, 0.)**2)/2)
        for k, c in enumerate(eps))
fig, (ax, bx) = plt.subplots(2, 1, figsize=(5.4, 3.2), sharex=True,
                             gridspec_kw={'height_ratios':[1, 1.15]})
for k,c in enumerate(eps):
    ax.fill_between([k,k+1], [c,c], color='#a9cebe' if c>0 else '#e6c19a')
    ax.hlines(c,k,k+1,color='#21645b' if c>0 else '#9a5d24',linewidth=1.5)
ax.axhline(0,color='#707b79',linewidth=.75)
ax.set_ylabel(r'$\nu(t)$')
ax.set_yticks([-1-1/a,0,1-1/a],labels=[r'$-1-1/a$','$0$',r'$1-1/a$'])
ax.set_ylim(-1.3,1.05)
bx.fill_between(x,0,H,color='#c8e3d8')
bx.plot(x,H,color='#145c52',linewidth=1.6)
bx.plot([0,a],[0,0],'o',color='#145c52',ms=3)
bx.axhline(0,color='#707b79',linewidth=.75)
bx.set_ylabel(r'$H(t)$')
bx.set_xlabel(r'$t$')
bx.set_xticks(np.arange(a+1))
bx.set_ylim(-.04,1.05)
for c in (ax,bx):
    c.set_xlim(0,a)
    c.spines[['right','top']].set_visible(False)
    c.tick_params(labelsize=8, length=3)
    c.grid(axis='x',color='#d5dfdc',linewidth=.55,linestyle=':')
fig.tight_layout(pad=.55)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
