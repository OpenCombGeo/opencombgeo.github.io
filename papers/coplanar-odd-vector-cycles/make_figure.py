from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})
u = np.array([2., -9., 5.])
v = np.array([1., -10., -3.])
w = np.array([1., 3., 10.])
n = np.array([7., 1., -1.])
assert all(int(np.dot(x, x)) == 110 for x in (u, v, w))
assert all(int(np.dot(n, x)) == 0 for x in (u, v, w))
assert np.array_equal(-13*u + 15*v + 11*w, np.zeros(3))

basis_x = u / math.sqrt(110)
basis_y = np.cross(n, basis_x) / math.sqrt(51)
def point(x):
    return np.array([np.dot(x, basis_x), np.dot(x, basis_y)]) / math.sqrt(110)
fig, ax = plt.subplots(figsize=(5.6, 3.35))
ax.add_patch(Circle((0, 0), 1, fill=False, lw=1.1, ec='#c5d3d5'))
blue, orange, green = '#316d98', '#b06329', '#39775b'
for x, color, label, parity, coef in [
    (-u, blue, r'$-u$', '011', 13),
    (v, orange, r'$v$', '101', 15),
    (w, green, r'$w$', '110', 11),
]:
    p = point(x)
    ax.annotate('', xy=p, xytext=(0, 0),
                arrowprops=dict(arrowstyle='-|>', lw=2.2, color=color,
                                shrinkA=0, shrinkB=0, mutation_scale=13))
    q = 1.13 * p
    if label == r'$-u$':
        ha, va, q = 'right', 'center', np.array([-1.07, 0.02])
    elif label == r'$v$':
        ha, va, q = 'left', 'top', q
    else:
        ha, va, q = 'left', 'bottom', q
    ax.text(*q, label + '  (' + parity + ')',
            color=color, ha=ha, va=va, fontweight='semibold')
    # A muted dot marks the antipodal representative.
    ax.scatter(*(-p), s=19, c=color, alpha=.36, zorder=3)
ax.scatter(0, 0, c='#34434a', s=14, zorder=4)
ax.text(0, -1.34, r'$13(-u)+15v+11w=0$',
        ha='center', color='#34434a', fontsize=13)
ax.set(xlim=(-2.0, 2.0), ylim=(-1.5, 1.44), aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.025, right=.985, bottom=.04, top=.97)
fig.savefig(root/'figure-1.pdf',
            metadata={'CreationDate':None, 'ModDate':None})
fig.savefig(root/'figure-1.png', dpi=220, facecolor='white')
plt.close(fig)
