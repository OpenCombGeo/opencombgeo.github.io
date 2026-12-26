"""Illustrate the exact dyadic jump partition in dimension four."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 8.5,
    'mathtext.fontset': 'dejavusans', 'axes.labelsize': 9,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#7c8b8b', 'xtick.color': '#344444',
    'ytick.color': '#344444', 'axes.labelcolor': '#223333',
})
H = 16
q = [2, 4, 8, 16, 16]
a = [1, 2, 4, 8, 0]
colors = ['#004646', '#527b7a', '#b57b45', '#536d99', '#9c6280']
slots = [[j for j in range(H) if j % mod == res]
         for mod, res in zip(q, a)]
assert sorted(j for row in slots for j in row) == list(range(H))
fig, (ax, bx) = plt.subplots(
    2, 1, figsize=(5.4, 3.2), sharex=True, layout='constrained',
    gridspec_kw={'height_ratios': [1.1, 1.65]})
for j in range(H):
    ax.plot([j, j+1], [2, 3], color='#344444', lw=1.35)
    ax.plot(j, 2, 'o', ms=2.3, color='#344444', zorder=3)
    ax.plot(j+1, 3, 'o', ms=2.3, markerfacecolor='white',
            markeredgecolor='#344444', mew=.7)
    ax.plot([j+1, j+1], [2, 3], linestyle=':', lw=.55, color='#a5bbbb')
ax.plot(H, 2, 'o', ms=2.3, color='#344444')
ax.set(ylim=(1.87, 3.14), yticks=[2, 3], ylabel=r'$F_x(t)$')
ax.tick_params(axis='x', bottom=False, labelbottom=False)
for i, row in enumerate(slots):
    y = 4-i
    for j in row:
        # Cells of width one are centred at the corresponding integer slots.
        bx.add_patch(Rectangle((j-.43, y-.34), .86, .68,
                               facecolor=colors[i], edgecolor='none'))
    bx.axhline(y-.5, color='#e5ebeb', lw=.55)
for i, mod in enumerate(q):
    bx.text(-.7, 4-i, f'{a[i]} (mod {mod})',
            va='center', ha='right', color='#223333', clip_on=False, fontsize=8)
bx.set(xlim=(-.55, 16.25), ylim=(-.55, 4.65), yticks=[],
       xticks=list(range(0, 17, 2)), xlabel=r'Slot $Ht$')
bx.spines['left'].set_visible(False)
fig.align_ylabels([ax, bx])
fig.savefig(out/'figure-1.pdf', metadata={'Creator':'OpenCombGeo',
            'CreationDate':None,'ModDate':None}, bbox_inches='tight', pad_inches=.07)
fig.savefig(out/'figure-1.png', dpi=180, metadata={'Software':'OpenCombGeo'},
            bbox_inches='tight', pad_inches=.07)
