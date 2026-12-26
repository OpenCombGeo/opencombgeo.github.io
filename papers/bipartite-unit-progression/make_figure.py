from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

out = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 9.5,
    'pdf.fonttype': 42,
})
a = np.exp(np.pi * 1j / 3)
z = np.exp(2 * np.pi * 1j / 5)
p = np.array([0, a, a+z, 1+z, 1+a*z])
h = 5
pts = np.array([i//5 + p[i%5] for i in range(5*h+1)])
assert len(pts) == 26 and min(abs(pts[i]-pts[j]) for i in range(26) for j in range(i)) > 1e-8
fig, ax = plt.subplots(figsize=(7.1, 2.95))
blue = '#356aa0'
gray = '#939da7'
red = '#b94f3e'
for k, color, lw, alpha in [(5, gray, 1.3, .79), (1, blue, 1.55, .91)]:
    for i in range(len(pts)-k):
        if k == 5 and i%5 == 0:
            continue
        v, w = pts[i], pts[i+k]
        assert abs(abs(v-w)-1) < 1e-10
        ax.plot([v.real, w.real], [v.imag, w.imag], color=color, lw=lw, alpha=alpha,
                solid_capstyle='round', zorder=1 if k==5 else 2)
for i in range(0, 5*h, 5):
    ax.plot([pts[i].real, pts[i+5].real], [0, 0], color=red,
            lw=2.3, solid_capstyle='round', zorder=3)
regular = [i for i in range(len(pts)) if i%5 != 0]
base = np.arange(0, 5*h+1, 5)
ax.scatter(pts[regular].real, pts[regular].imag, s=22, facecolor='white',
           edgecolor='#243247', linewidth=.9, zorder=4)
ax.scatter(pts[base].real, pts[base].imag, s=30, color=red, linewidth=0, zorder=5)
for i in base:
    ax.annotate(str(i), (pts[i].real, 0), xytext=(0,-12), textcoords='offset points',
                ha='center', va='top', color='#65291f', fontsize=10)
ax.set_aspect('equal')
ax.set_xlim(-.16, 5.49)
ax.set_ylim(-.45, 2.02)
ax.axis('off')
legend = [
    Line2D([0],[0], color=blue, lw=1.6, label='Difference 1'),
    Line2D([0],[0], color=gray, lw=1.4, label='Difference 5'),
    Line2D([0],[0], color=red, lw=2.3, label='Forced progression'),
]
ax.legend(handles=legend, loc='upper center', bbox_to_anchor=(.5, 1.14),
          ncol=3, frameon=False, handlelength=2.1, columnspacing=1.4,
          borderaxespad=0, labelcolor='#243247')
fig.subplots_adjust(left=.025, right=.985, bottom=.015, top=.86)
timestamp=datetime(2026,12,26,0,0,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf', bbox_inches='tight', pad_inches=.025,
            metadata={'CreationDate':timestamp,'ModDate':timestamp,'Creator':'OpenCombGeo'})
fig.savefig(out/'figure-1.png', dpi=225, bbox_inches='tight', pad_inches=.025,
            metadata={'Software':'OpenCombGeo'})
plt.close(fig)
