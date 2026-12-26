from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p = Path(__file__).resolve().parent
alpha = np.linspace(0, 2.0, 400)
coefficient = (1 + np.minimum(alpha, 1)) / 2
plt.rcParams.update({
    'font.family': 'DejaVu Serif', 'font.size': 10,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.labelsize': 10,
})
fig, ax = plt.subplots(figsize=(6.1, 2.55))
ax.plot(alpha, coefficient, color='#004646', linewidth=2)
ax.axvline(1, color='#888888', linestyle=':', linewidth=1)
ax.scatter([0,1], [.5,1], color='#004646', s=15, zorder=3)
ax.annotate('few parts', (.32,.66), xytext=(.10,.83),
            arrowprops={'arrowstyle':'-', 'color':'#777777', 'lw':.7},
            color='#344760')
ax.text(1.47, 1.028, 'large number of parts', ha='center',
        color='#344760', fontsize=8.5)
ax.set(xlim=(0,2.0), ylim=(.45,1.10),
       xlabel=r'$\log_d t$', ylabel=r'Leading coefficient of $t\log_2 d$')
ax.set_xticks([0,.5,1,1.5,2])
ax.set_yticks([.5,.75,1])
ax.grid(axis='y', color='#dedede', linewidth=.5)
fig.tight_layout(pad=.9)
fig.savefig(p/'figure-1.pdf', bbox_inches='tight',
            metadata={'Creator':'OpenCombGeo', 'CreationDate':None, 'ModDate':None})
fig.savefig(p/'figure-1.png', dpi=190, bbox_inches='tight')
plt.close(fig)
