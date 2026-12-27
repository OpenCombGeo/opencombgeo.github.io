from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False})
fig, axs = plt.subplots(1, 2, figsize=(9, 3.55), sharey=True)

# Left: d=2, l=1. The lower and upper envelopes are explicit.
P = np.linspace(.15, 1, 601)
C0 = (1 + P)**2 / (4 * P)
C1 = 1 / P
dense = P >= .5
Cmax = np.where(dense, 1 + 2 * np.sqrt(P * (1 - P)), C1)
ax = axs[0]
ax.fill_between(P, C0, C1, color='#66a89e', alpha=.75)
ax.fill_between(P, C1, Cmax, where=dense, color='#e8a263', alpha=.75)
ax.plot(P, C0, color='#22425a', lw=1.6)
ax.plot(P, Cmax, color='#22425a', lw=1.6)
ax.plot(P[dense], C1[dense], color='#3a736c', lw=.8)
ax.axvline(.5, color='#555555', ls=':', lw=.9, alpha=.7)
ax.set_title('Planar lattice', fontweight='medium')
ax.set_xlim(.15, 1)
ax.set_xticks([.15, .3, .5, .75, 1])

# Right: d=3, l=3 dense regime with three consecutive construction intervals.
d, l = 3, 3
P = np.linspace(l/(l+1), 1, 501)
R = l*(1-P)/P
def root(P, l, exp):
    lo, hi = np.zeros(P.shape), np.ones(P.shape)*(1-1e-12)
    for _ in range(60):
        e = (lo+hi)/2
        f = l*(1-e)**d/(l-e**exp)
        lo = np.where(f>P, e, lo); hi = np.where(f>P, hi, e)
    return (lo+hi)/2
e0 = root(P,l,d); e1 = root(P,l,1)
C0 = P/(1-e0)**d; C1 = P/(1-e1)**d
C2 = P*(1+R)**d; C3 = P*(1+R**(1/d))**d
ax = axs[1]
ax.fill_between(P,C0,C1,color='#66a89e',alpha=.75)
ax.fill_between(P,C1,C2,color='#83a8cf',alpha=.75)
ax.fill_between(P,C2,C3,color='#e8a263',alpha=.75)
ax.plot(P,C0,color='#22425a',lw=1.6)
ax.plot(P,C3,color='#22425a',lw=1.6)
ax.plot(P,C1,color='#3a736c',lw=.8)
ax.plot(P,C2,color='#50759a',lw=.8)
ax.set_title('Dimension 3, 3 cosets', fontweight='medium')
ax.set_xlim(l/(l+1),1)
ax.set_xticks(np.linspace(l/(l+1),1,5))

for ax in axs:
    ax.set_xlabel('Packing density $P$')
    ax.set_yscale('log'); ax.set_ylim(.98,7)
    ax.set_yticks([1,1.25,1.5,2,3,4,6])
    ax.set_yticklabels(['1','1.25','1.5','2','3','4','6'])
    ax.grid(axis='y',alpha=.23)
    ax.tick_params(axis='x',labelsize=9)
axs[0].set_ylabel('Covering density $C$')
fig.legend(handles=[Patch(facecolor='#66a89e',alpha=.75,label='Positive cycle'),
                    Patch(facecolor='#83a8cf',alpha=.75,label='Rectangular rows'),
                    Patch(facecolor='#e8a263',alpha=.75,label='Negative cycle')],
           loc='lower center',ncol=3,frameon=False,bbox_to_anchor=(.5,.015))
fig.subplots_adjust(left=.095,right=.99,top=.88,bottom=.22,wspace=.12)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
