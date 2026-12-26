"""Show the paired-coordinate midpoint obstruction for six points."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 9,
    'mathtext.fontset': 'dejavusans', 'text.color': '#223333',
})
fig, ax = plt.subplots(figsize=(5.4, 2.45), layout='constrained')
ax.set_xlim(-.58, 6.72)
ax.set_ylim(-.55, 3.8)
ax.set_aspect('equal')
ax.axis('off')
colors = ['#004646', '#496e90', '#966432']
for j in range(3):
    ax.text(2*j+1, 3.57, f'Pair {j+1}', ha='center',
            va='center', color=colors[j], fontsize=8.5, fontweight='semibold')
    ax.plot([2*j+.1, 2*j+1.9], [3.25, 3.25], color=colors[j], lw=1.6)
    for k in range(2*j, 2*j+2):
        ax.text(k+.5, 3.08, str(k+1), ha='center', va='center', fontsize=7.6)
for i in range(3):
    y = 2-i
    ax.text(-.1, y+.5, fr'$c_{i+1}$',
            ha='right', va='center', fontsize=9.5)
    for k in range(6):
        active = (k//2 == i)
        face = colors[i] if active else '#eaf0ef'
        label = r'$1/3$' if active else r'$-1/6$'
        ax.add_patch(Rectangle((k+.022, y+.065), .956, .87,
                               facecolor=face, edgecolor='white', lw=.6))
        ax.text(k+.5, y+.5, label, ha='center', va='center',
                color='white' if active else '#344444', fontsize=10)
ax.text(3, -.20, r'$\sum_i c_{j,i}=0,\quad\|c_j\|_1=4/3$',
        ha='center', va='center', fontsize=10)
fig.savefig(out/'figure-1.pdf', metadata={'Creator':'OpenCombGeo',
            'CreationDate':None,'ModDate':None}, bbox_inches='tight', pad_inches=.06)
fig.savefig(out/'figure-1.png', dpi=180, metadata={'Software':'OpenCombGeo'},
            bbox_inches='tight', pad_inches=.06)
