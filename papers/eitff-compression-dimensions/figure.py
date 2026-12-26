"""Illustrate the exact skew anti-intertwiner block structure in split cases."""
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
ax.set_xlim(-.76, 5.38)
ax.set_ylim(-.35, 2.83)
ax.axis('off')
# Rows describe targets, columns sources. B maps W_- to W_+.
for x, label in [(0, r'$W_+$'), (1.3, r'$W_-$')]:
    ax.text(x+.65, 2.66, label, ha='center', va='center', fontsize=10)
for y, label in [(1.2, r'$W_+$'), (0, r'$W_-$')]:
    ax.text(-.16, y+.6, label, ha='right', va='center', fontsize=10)
blocks = [
    (0, 1.2, r'$0$', '#e8eeee', '#435655'),
    (1.3, 1.2, r'$B$', '#004646', 'white'),
    (0, 0, r'$-B^*$', '#496e90', 'white'),
    (1.3, 0, r'$0$', '#e8eeee', '#435655'),
]
for x, y, label, face, color in blocks:
    ax.add_patch(Rectangle((x+.017, y+.017), 1.266, 1.166,
                           facecolor=face, edgecolor='white', linewidth=.8))
    ax.text(x+.65, y+.60, label, ha='center', va='center',
            fontsize=15, color=color)
ax.text(3.2, 1.94, 'Free block between', fontsize=9.6, color='#004646')
ax.text(3.2, 1.66, 'opposite types', fontsize=9.6, color='#004646')
ax.text(3.2, 1.19, r'$f\,t_+t_-$ real parameters', fontsize=12)
ax.text(3.2, .79, r'$A^*=-A$', color='#496e90', fontsize=11)
ax.text(3.2, .43, 'No same-type blocks', fontsize=9.6, color='#435655')
fig.savefig(out/'figure-1.pdf', metadata={'Creator':'OpenCombGeo',
            'CreationDate':None,'ModDate':None}, bbox_inches='tight', pad_inches=.06)
fig.savefig(out/'figure-1.png', dpi=180, metadata={'Software':'OpenCombGeo'},
            bbox_inches='tight', pad_inches=.06)
