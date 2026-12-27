"""A schematic of the first-difference argument; no numerical evidence is used."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(8, 2.0))
ax.set(xlim=(0, 9.7), ylim=(0, 2.4))
ax.axis('off')
columns = [
    (.05, 2.85, '#EDF4F3', '#276A64',
     '$h<j$', r'$H_h(x)=H_h(y)$', 'equal prefixes'),
    (3.03, 3.64, '#F5E9D1', '#9B6326',
     '$h=j$', r'$q^{j-1}(d_j(x)-d_j(y))$', r'nonzero modulo $q^j$'),
    (6.80, 2.85, '#EDF4F3', '#276A64',
     '$h>j$', r'$q^j\mid (H_h(x)-H_h(y))$', 'later stages vanish'),
]
for x, w, fill, color, title, expr, caption in columns:
    ax.add_patch(FancyBboxPatch((x, .12), w, 1.94,
                               boxstyle='round,pad=0.07,rounding_size=0.08',
                               fill=True, facecolor=fill, linewidth=1.1,
                               edgecolor=color))
    ax.text(x+w/2, 1.74, title, ha='center', color=color, fontsize=14)
    ax.text(x+w/2, 1.08, expr, ha='center', va='center', fontsize=13,
            color='#20312F')
    ax.text(x+w/2, .40, caption, ha='center', va='center',
            fontsize=10.4, color=color)
fig.subplots_adjust(left=.015, right=.985, bottom=.02, top=.98)
fig.savefig(Path(__file__).with_name('figure-1.png'), dpi=220,
            facecolor='white', bbox_inches='tight', pad_inches=.025)
