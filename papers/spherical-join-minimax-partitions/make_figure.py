from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9,
                     'pdf.fonttype': 42, 'axes.unicode_minus': False})

# Figure 1: the support face {1,2,4}, at c=1/sqrt(6).
# The columns of V represent the three pure amplitudes after a/sum(a).
V = np.array([[0., 0.], [1., 0.], [.5, np.sqrt(3)/2]])
def point(probabilities):
    a = np.sqrt(np.array(probabilities, dtype=float))
    return (a/a.sum()) @ V

edge = {
    (0, 1): point((.5, .5, 0.)),
    (0, 2): point((.25, 0., .75)),
    (1, 2): point((0., .25, .75)),
}
centers = [
    point((1/6, 1/6, 2/3)),
    point((1/5, 1/5, 3/5)),
]
colors = ['#d4e5e2', '#e7e1cf', '#91b5ae']
titles = ['Optimal cone section', 'Weighted maximum']
fig, axes = plt.subplots(1, 2, figsize=(5.4, 2.85))
for k, (ax, center, title) in enumerate(zip(axes, centers, titles)):
    for i in range(3):
        others = [j for j in range(3) if j != i]
        u, v = [edge[tuple(sorted((i, j)))] for j in others]
        ax.add_patch(Polygon([V[i], u, center, v], closed=True,
                             facecolor=colors[i], edgecolor='#36514d',
                             linewidth=.85))
    ax.add_patch(Polygon(V, closed=True, fill=False, edgecolor='#222c2b',
                         linewidth=1.15))
    pts = np.array(list(edge.values()))
    ax.scatter(pts[:,0], pts[:,1], s=10, facecolor='#374c48',
               edgecolor='none', zorder=5)
    ax.scatter([center[0]], [center[1]], s=22, facecolor='#263935',
               edgecolor='none', zorder=6)
    # A thin dotted level at the required interior ray's height helps compare.
    h = centers[0][1]
    half = .5*(1-h/V[2,1])
    ax.plot([.5-half, .5+half], [h, h], ls=':', lw=.65,
            color='#687b76', zorder=4)
    for i, label in enumerate([r'$e_1$', r'$e_2$', r'$e_4$']):
        x, y = V[i]
        dx = [-.025, .025, 0.][i]
        dy = [-.045, -.045, .045][i]
        ax.text(x+dx, y+dy, label, ha='center', va='center', fontsize=10)
    ax.set_title(title, fontsize=9.6, pad=5)
    ax.set_aspect('equal')
    ax.set_xlim(-.09, 1.09)
    ax.set_ylim(-.085, 1.00)
    ax.axis('off')
fig.subplots_adjust(left=.01, right=.99, top=.93, bottom=.02, wspace=.06)
fig.savefig(out/'figure-1.pdf', bbox_inches='tight', pad_inches=.025,
            metadata={'CreationDate': None, 'ModDate': None})
fig.savefig(out/'figure-1.png', dpi=220, bbox_inches='tight', pad_inches=.025)
plt.close(fig)
