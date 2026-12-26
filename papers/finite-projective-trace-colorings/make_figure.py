from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 11,
    'mathtext.fontset': 'stix',
    'pdf.fonttype': 42,
})
fig, ax = plt.subplots(figsize=(7.1, 2.45))
ink = '#24434a'
colors = ['#336e99', '#a76531', '#447b6a']
centers = [1.35, 3.78, 6.03]
radius = .61
node_radius = .20

for center, orbit, color, weight in zip(
        centers, [(1, 2, 4), (3, 6, 5), (7,)], colors, [1, 3, 1]):
    if len(orbit) == 3:
        points = [(center + radius * math.cos(a), .92 + radius * math.sin(a))
                  for a in (math.pi / 2, -math.pi / 6, -5 * math.pi / 6)]
        edges = zip(points, points[1:] + points[:1])
        for a, b in edges:
            arrow = FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=11,
                                    shrinkA=16, shrinkB=16, lw=1.35,
                                    color=color, zorder=1)
            ax.add_patch(arrow)
    else:
        points = [(center, .91)]
        arrow = FancyArrowPatch((center - .13, 1.07), (center + .13, 1.07),
                                connectionstyle='arc3,rad=-2.3', arrowstyle='-|>',
                                mutation_scale=10, shrinkA=0, shrinkB=0,
                                color=color, lw=1.35, zorder=1)
        ax.add_patch(arrow)
    for i, (xy, value) in enumerate(zip(points, orbit)):
        highlighted = i == 0
        circle = Circle(xy, node_radius,
                        facecolor=color if highlighted else 'white',
                        edgecolor=color, linewidth=1.6, zorder=2)
        ax.add_patch(circle)
        ax.text(*xy, str(value), ha='center', va='center', fontsize=13,
                color='white' if highlighted else color,
                weight='bold' if highlighted else 'normal', zorder=3)
    ax.text(center, .02, r'$\ell=' + str(len(orbit)) + r',\quad a=' + str(weight) + '$',
            ha='center', va='center', color=ink, fontsize=13)
ax.text(3.75, -.39, r'$M_*(8,2)=1+3+1=5$',
        ha='center', va='center', color=ink, fontsize=15)
ax.set(xlim=(.35, 7.0), ylim=(-.67, 1.9), aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01, right=.99, top=.99, bottom=.01)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
