from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(4.8, 3.9))
# Row basis (u, u_perp, e_3), column basis (v, v_perp, e_3).
cells = [
    [('A, B', '#e3ecec'), ('A', '#cce4de'), ('B', '#dce4f1')],
    [('B', '#dce4f1'), (r'$q$', '#fff5e3'), ('B', '#dce4f1')],
    [('A', '#cce4de'), ('A', '#cce4de'), (r'$b$', '#ededed')],
]
for i, row in enumerate(cells):
    for j, (label, fill) in enumerate(row):
        y = 2 - i
        ax.add_patch(Rectangle((j, y), 1, 1, facecolor=fill,
                               edgecolor='white', linewidth=2))
        color = '#23343b'
        if (i, j) == (1, 1):
            ax.add_patch(Rectangle((j+.04, y+.04), .92, .92,
                                   fill=False, edgecolor='#a36520', linewidth=1.6))
            color = '#824815'
        ax.text(j+.5, y+.52, label, fontsize=15, color=color,
                ha='center', va='center')
for j, label in enumerate([r'$v$', r'$v_\perp$', r'$e_3$']):
    ax.text(j+.5, 3.12, label, fontsize=14, ha='center', va='bottom')
for i, label in enumerate([r'$u$', r'$u_\perp$', r'$e_3$']):
    ax.text(-.12, 2.5-i, label, fontsize=14, ha='right', va='center')
ax.text(1.5, 3.54, 'second factor', fontsize=10, color='#41565b',
        ha='center', va='bottom')
ax.text(-.65, 1.5, 'first factor', fontsize=10, color='#41565b',
        ha='center', va='center', rotation=90)
ax.set_xlim(-.86, 3.04)
ax.set_ylim(-.04, 3.84)
ax.set_aspect('equal')
ax.axis('off')
fig.savefig(out/'figure-1.pdf', bbox_inches='tight', pad_inches=.06, metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png', dpi=220, bbox_inches='tight', pad_inches=.06)
plt.close(fig)
