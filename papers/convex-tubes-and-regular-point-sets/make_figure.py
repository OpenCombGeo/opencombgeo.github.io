"""Schematic of the surviving-column code for a convex graph."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

mpl.rcParams.update({'pdf.fonttype':42, 'font.family':'DejaVu Sans'})
fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.1, 2.95),
                             gridspec_kw={'width_ratios':[1.25, 1]})
fig.subplots_adjust(left=.025, right=.985, bottom=.08, top=.93, wspace=.20)
blue, dark, rust = '#22668b', '#222b32', '#b7492e'
curve = lambda x: .42 + .17*x + .046*x*x
cells = [(0,0), (0,3), (1,2), (2,0), (2,1), (3,3), (4,1),
         (4,2), (5,0), (5,3), (6,1), (6,3), (7,1), (7,2)]
active = sorted({i for i,j in cells if curve(i) <= j+1 and curve(i+1) >= j})
for i in active:
    ax.add_patch(Rectangle((i,0), 1, 5, fc='#eaf4f8', ec='none'))
for i,j in cells:
    ax.add_patch(Rectangle((i,j), 1, 1, fc='#8ab8ca', ec=blue, lw=.85))
for i in range(9):
    ax.plot([i,i],[0,5], color='#93a4ae', lw=.55)
for j in range(6):
    ax.plot([0,8],[j,j], color='#93a4ae', lw=.55)
x = np.linspace(0,8,300)
ax.plot(x, curve(x), color=rust, lw=2.1)
for i in active:
    ax.plot([i+.055,i+.945],[-.18,-.18], color=blue, lw=3, solid_capstyle='butt')
ax.text(4,-.78,'Recorded columns',ha='center',color=blue,fontsize=10)
ax.set(xlim=(-.05,8.05),ylim=(-.95,5.1),aspect='equal')
ax.axis('off')

u = lambda x: .08 + .16*x + .72*x*x
x = np.linspace(0,1,300)
for v in [0,1/3,2/3,1]:
    bx.plot([v,v],[0,u(v)],ls=':',lw=.85,color='#88999e')
bx.plot(x,u(x),color=rust,lw=2.1)
v = np.linspace(0,1,4)
bx.plot(v,u(v),color=blue,marker='o',ms=4.8,lw=1.6)
bx.plot([0,1],[0,0],color=dark,lw=.8)
bx.text(.5,-.105,'Secants in one column',ha='center',color=dark,fontsize=10)
bx.annotate('Secant', xy=(.505,(u(1/3)+u(2/3))/2),xytext=(.07,.69),
            color=blue,fontsize=10,arrowprops={'color':blue,'arrowstyle':'->','lw':1.})
bx.annotate('Graph', xy=(.84,u(.84)),xytext=(.73,.16),
            color=rust,fontsize=10,arrowprops={'color':rust,'arrowstyle':'->','lw':1.})
bx.set(xlim=(-.05,1.05),ylim=(-.16,1.04))
bx.axis('off')
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
