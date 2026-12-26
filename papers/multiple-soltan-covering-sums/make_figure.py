from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Patch
from matplotlib.lines import Line2D

out = Path(__file__).resolve().parent
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9,
                     'pdf.fonttype': 42, 'axes.unicode_minus': False})
v = np.array([[0., 0.], [1., 0.], [.5, np.sqrt(3)/2]])
eps = .10
thresholds = (eps, 1-2*eps)

# Split the barycentric triangle by the six indicated threshold lines.
def part(poly, i, threshold, high):
    sign = 1. if high else -1.
    points = []
    for p, q in zip(poly, np.roll(poly, -1, axis=0)):
        a, b = sign*(p[i]-threshold), sign*(q[i]-threshold)
        if a >= -1e-12:
            points.append(p)
        if a*b < -1e-24:
            points.append(p + (q-p)*a/(a-b))
    if len(points) < 3:
        return None
    poly = np.array(points)
    xy = poly @ v
    area = abs(np.dot(xy[:,0], np.roll(xy[:,1], -1)) -
               np.dot(xy[:,1], np.roll(xy[:,0], -1))) / 2
    return poly if area > 1e-12 else None

regions = [(np.eye(3), 0)]
for i in range(3):
    for t in thresholds:
        new = []
        for poly, depth in regions:
            for high in (False, True):
                sub = part(poly, i, t, high)
                if sub is not None:
                    new.append((sub, depth + int(high)))
        regions = new

fig, ax = plt.subplots(figsize=(4.5, 3.1))
colors = {2: '#e8eeed', 3: '#9abfbc'}
for poly, depth in regions:
    if depth < 2:
        raise ValueError('Illustration has a region of depth below two')
    ax.add_patch(Polygon(poly @ v, closed=True, facecolor=colors.get(depth, '#64928f'),
                         edgecolor='none'))
ax.add_patch(Polygon(v, closed=True, fill=False, edgecolor='#242929', linewidth=1.15))
for i in range(3):
    a, b = [h for h in range(3) if h != i]
    for j, t in enumerate(thresholds):
        x, y = t*v[i]+(1-t)*v[a], t*v[i]+(1-t)*v[b]
        ax.plot([x[0], y[0]], [x[1], y[1]], color='#364c4a',
                linestyle='-' if j==0 else '--', linewidth=.9)
for i, (x, y) in enumerate(v):
    dx = [-.025, .025, 0.][i]
    dy = [-.035, -.035, .035][i]
    ax.text(x+dx,y+dy, rf'$e_{i+1}$', ha='center', va='center', fontsize=10)
ax.set_xlim(-.09,1.34)
ax.set_ylim(-.085,.94)
ax.set_aspect('equal')
ax.axis('off')
ax.legend(handles=[
    Line2D([],[],color='#364c4a',label=r'$p_i=0.1$',lw=.9),
    Line2D([],[],color='#364c4a',label=r'$p_i=0.8$',lw=.9,ls='--'),
    Patch(facecolor=colors[2],edgecolor='none',label='Depth 2'),
    Patch(facecolor=colors[3],edgecolor='none',label='Depth 3'),
], loc='center right', frameon=False, borderpad=0, fontsize=8.5, handlelength=1.5)
fig.subplots_adjust(left=.01, right=.985, bottom=.02, top=.99)
fig.savefig(out/'figure-1.pdf', bbox_inches='tight', pad_inches=.025,
            metadata={'CreationDate': None, 'ModDate': None})
fig.savefig(out/'figure-1.png', dpi=200, bbox_inches='tight', pad_inches=.025)
plt.close(fig)
