from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})
blue, orange, green, gray = '#316d98', '#b06329', '#39775b', '#4d6067'
fig, ax = plt.subplots(figsize=(6.1, 3.6))
ax.plot([0, .5, 1], [0, .5, 0],
        color=blue, lw=1.6, ls='--', label=r'$\|t\|_{\mathbb{T}}$')
ax.plot([0, .25, .5, .75, 1], [0, .5, 0, .5, 0],
        color=orange, lw=1.6, ls='--', label=r'$\|2t\|_{\mathbb{T}}$')
ax.plot([0, 1/3, .5, 2/3, 1], [0, 1/3, 0, 1/3, 0],
        color=green, lw=2.6, label='Minimum', zorder=4)
ax.axhline(1/3, color=gray, lw=1.2, ls=':')
ax.scatter([1/3, 2/3], [1/3, 1/3], c=green, ec='white',
           linewidths=.9, s=60, zorder=5)
ax.set(xlim=(0, 1), ylim=(0, .55), xlabel=r'Character phase $t$',
       ylabel='Circular distance')
ax.set_xticks([0, 1/3, .5, 2/3, 1],
              ['0', '1/3', '1/2', '2/3', '1'])
ax.set_yticks([0, 1/3, .5], ['0', '1/3', '1/2'])
ax.spines[['top', 'right']].set_visible(False)
ax.grid(axis='y', color='#dbe4e6', lw=.6)
ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.24),
          ncol=3, frameon=False, handlelength=2.2)
fig.subplots_adjust(left=.14, right=.985, bottom=.16, top=.80)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
