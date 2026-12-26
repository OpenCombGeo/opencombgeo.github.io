from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
fig, axs = plt.subplots(1, 2, figsize=(7.1, 3.6))
fig.subplots_adjust(left=.055, right=.95, top=.87, bottom=.22, wspace=.28)
plus = '#006269'
minus = '#a3573d'
grid = '#c9d5d9'
ink = '#203b44'

def draw(ax, permutation, heading, distance, hamming):
    n = len(permutation)
    delta = [[int(permutation[c] == r) - int(c == r)
              for c in range(n)] for r in range(n)]
    ax.set_xlim(0, n)
    ax.set_ylim(n, 0)
    ax.set_aspect('equal')
    ax.axis('off')
    for r in range(n):
        for c in range(n):
            x = delta[r][c]
            color = plus if x == 1 else minus if x == -1 else '#f7f9fa'
            ax.add_patch(Rectangle((c, r), 1, 1, facecolor=color,
                                   edgecolor=grid, linewidth=.75))
            if x:
                ax.text(c+.5, r+.5, '+' if x == 1 else '\N{MINUS SIGN}',
                        ha='center', va='center', fontsize=13.0,
                        fontweight='bold', color='white')
    ax.set_title(heading, fontsize=12, fontweight='medium', color=ink, pad=10)
    ax.text(n/2, n+.38, f'$d={distance},\\quad h={hamming}$',
            ha='center', va='top', fontsize=12, color=ink)
    ax.text(n/2, n+.88, rf'$\|E_2(g)-E_2(1)\|^2={hamming}/2$',
            ha='center', va='top', fontsize=10.4, color=ink)

draw(axs[0], [1,0,2,3,4], 'Transposition', 1, 2)
draw(axs[1], [1,2,3,4,0], 'Full cycle', 4, 5)
fig.savefig(out/'figure-1.pdf', bbox_inches='tight', pad_inches=.12, metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png', dpi=180, bbox_inches='tight', pad_inches=.12)
plt.close(fig)
