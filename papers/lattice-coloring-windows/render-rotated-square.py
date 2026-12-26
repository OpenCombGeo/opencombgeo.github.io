"""Draw the exact 74-site example (floats are used only for the illustration)."""
import importlib.util
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('certificate', root / 'check-rotated-square.py')
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
points = [(x,y) for x in range(-7,8) for y in range(-7,8)]
inside = [(x,y) for x,y in points if c.in_projection(16*x,16*y-1) and c.in_projection(16*y-1,-16*x)]
assert len(inside) == 74
e = (1/math.sqrt(3), math.sqrt(2/3))
f = (-e[1], e[0])
border = [(43*(u*e[0]+v*f[0])/10, 1/16+43*(u*e[1]+v*f[1])/10) for u,v in
          [(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]]
plt.rcParams.update({'svg.hashsalt':'rotated-square','font.family':'DejaVu Sans'})
fig, ax = plt.subplots(figsize=(4.3,4.2), layout='constrained')
ax.fill(*zip(*border), color='#e8f4ef')
ax.plot(*zip(*border), lw=1.6, color='#127760')
ax.scatter(*zip(*points), s=8, c='#c4ccd0', linewidths=0, zorder=2)
ax.scatter(*zip(*inside), s=17, c='#0d6653', linewidths=0, zorder=3)
ax.set(xlim=(-6.6,6.6), ylim=(-6.6,6.6), aspect='equal')
ax.axis('off')
fig.savefig(root/'rotated-square.svg', metadata={'Date':None})
fig.savefig(root/'rotated-square-figure.pdf', metadata={'CreationDate':None,'ModDate':None})
