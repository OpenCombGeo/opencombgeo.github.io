"""Compare rigorous odd-Manhattan-distance chromatic lower bounds."""
from pathlib import Path
from math import log, lgamma
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9,
    'mathtext.fontset': 'dejavusans', 'axes.labelsize': 9,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#7c8b8b', 'xtick.color': '#344444',
    'ytick.color': '#344444', 'axes.labelcolor': '#223333',
})
n = list(range(2, 25))
c = log(10)
earlier = [j*log(2)/c for j in n]
ordinary = [(log(4)+lgamma(j-1))/c for j in n]
measurable = [(log(2)+lgamma(j+1))/c for j in n]
fig, ax = plt.subplots(figsize=(5.15, 3.05), layout='constrained')
ax.plot(n, earlier, color='#8c8c8c', lw=1.6, linestyle=(0,(4,2)),
        label=r'Clique lower bound $2^n$')
ax.plot(n, ordinary, color='#004646', lw=2.2,
        label=r'Ordinary: $4(n-2)!$')
ax.plot(n, measurable, color='#314f75', lw=1.7,
        label=r'Measurable: $2n!$')
ax.set(xlim=(2,24), xlabel='Dimension', ylabel=r'$\log_{10}$ (lower bound)')
ax.set_xticks([2,6,10,14,18,22])
ax.grid(axis='y', color='#e5ebeb', linewidth=.65)
ax.legend(loc='upper left', frameon=False, handlelength=2.4, fontsize=8.2)
fig.savefig(p/'figure-1.pdf', metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},
            bbox_inches='tight', pad_inches=.05)
fig.savefig(p/'figure-1.png', dpi=180, metadata={'Software':'OpenCombGeo'},
            bbox_inches='tight', pad_inches=.05)
