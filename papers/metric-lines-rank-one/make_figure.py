from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(4.5, 4.1))
t = np.linspace(0, 2*np.pi, 721)
ax.plot(np.cos(t), np.sin(t), color='0.45', linewidth=1.2)
a = 2*np.pi*np.arange(5)/5
b = a + np.pi
xy = np.array([np.cos(a), np.sin(a)])
ant = np.array([np.cos(b), np.sin(b)])
ax.scatter(*ant, s=56, facecolors='white', edgecolors='0.35', linewidth=1.4, zorder=4)
ax.scatter(*xy, s=62, color='black', zorder=5)
excluded = 3
ax.scatter(*xy[:, excluded], s=200, facecolors='none', edgecolors='#a34c3a',
           linewidth=1.5, zorder=6)
t1 = np.linspace(a[0], a[1], 120)
t2 = t1 + np.pi
ax.plot(1.055*np.cos(t1), 1.055*np.sin(t1), linewidth=3.0, color='#245380', solid_capstyle='round')
ax.plot(1.055*np.cos(t2), 1.055*np.sin(t2), linewidth=2.8, color='#a34c3a', linestyle='--')
for i, label in [(0,'$x$'), (1,'$y$')]:
    ax.text(1.13*xy[0,i], 1.13*xy[1,i], label, ha='center', va='center', fontsize=13)
ax.annotate('excluded point', xy=xy[:,excluded], xytext=(-1.28,-1.23),
            ha='left', va='center', fontsize=10, color='#a34c3a',
            arrowprops={'arrowstyle':'->','color':'#a34c3a','linewidth':1})
ax.set_title('Short arc and its antipodal translate', fontsize=11, pad=4)
ax.set(xlim=(-1.43,1.43), ylim=(-1.38,1.30), aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.95)
fig.savefig(out/'figure-1.pdf', metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png', dpi=200)
plt.close(fig)
