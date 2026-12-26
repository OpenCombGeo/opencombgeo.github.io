from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Plot only the explicit continuous lower estimate, not the unknown optimum.
c = 2*np.sqrt(3)/np.pi
n = np.linspace(400, 6000, 1000)
gap = (c-1)*n - np.sqrt(3*c*n) - c
leading = (c-1)*n
assert np.min(gap) > 0
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix',
                     'font.size':10,'pdf.fonttype':42,'savefig.dpi':180})
fig, ax = plt.subplots(figsize=(6.1,3.55))
ax.fill_between(n, 0, gap, color='#d2e8e4', label='Guaranteed interval')
ax.plot(n, gap, color='#17665e', lw=2.1, label='Lower estimate')
ax.plot(n, leading, color='#8c5c37', lw=1.5, ls='--', label='Leading term')
ax.set_xlabel(r'$n$')
ax.set_ylabel(r'Additional colors, $k-n$')
ax.set_xlim(400,6000)
ax.set_ylim(0,660)
ax.set_xticks([400,2000,4000,6000])
ax.grid(axis='y', alpha=.22)
ax.set_axisbelow(True)
ax.spines[['right','top']].set_visible(False)
ax.legend(loc='upper left', frameon=False, fontsize=9)
fig.tight_layout(pad=1)
p = Path(__file__).resolve().parent
stamp = datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
            'Title':'A guaranteed interval of chromatic numbers at the same plane-width'})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
