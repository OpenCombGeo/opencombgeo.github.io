from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p = Path(__file__).resolve().parent
n = np.arange(2, 101, dtype=float)
plt.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.labelsize': 10, 'legend.fontsize': 8.5,
})
fig, ax = plt.subplots(figsize=(6.1, 3.25))
ax.plot(n, np.sqrt((n + 1)/(2*n)), color='#8b7b68',
        linewidth=1.6, linestyle='--', label='Fukshansky (2025) upper bound')
ax.plot(n, .5*np.sqrt(1 + 3/n), color='#004646',
        linewidth=2, label='Theorem 2 upper bound')
ax.plot(n, .5*(1 + 1/n), color='#344760',
        linewidth=1.5, label='Ball lower bound')
ax.axhline(.5, color='#7c7c7c', linewidth=.8, linestyle=':')
ax.set(xlim=(2, 100), ylim=(.48, .90), xlabel='Dimension $n$',
       ylabel='Illumination distance / $(nD)$')
ax.set_xscale('log')
ax.set_xticks([2, 3, 5, 10, 20, 50, 100])
ax.set_xticklabels(['2','3','5','10','20','50','100'])
ax.grid(axis='y', color='#dedede', linewidth=.5)
ax.legend(frameon=False, loc='upper right')
fig.tight_layout(pad=.9)
fig.savefig(p/'figure-1.pdf', bbox_inches='tight',
            metadata={'Creator':'OpenCombGeo', 'CreationDate':None, 'ModDate':None})
fig.savefig(p/'figure-1.png', dpi=190, bbox_inches='tight')
plt.close(fig)
