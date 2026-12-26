from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 11,
    'mathtext.fontset': 'stix',
    'pdf.fonttype': 42,
})
fig, ax = plt.subplots(figsize=(7.7, 2.3))
left, right = '#316d98', '#b06329'
for start, color, label in ((0, left, r'$B(e)$'), (4, right, r'$B(f)$')):
    box = FancyBboxPatch((start-.36, -.26), 3.72, .52,
                         boxstyle='round,pad=.035,rounding_size=.17',
                         fc=color, ec=color, alpha=.12, lw=1.3, zorder=0)
    ax.add_patch(box)
    ax.text(start+1.5, .47, label, ha='center', color=color, fontsize=14)

for a in range(7):
    if a == 3:
        ax.plot([a, a+1], [0, 0], color='#34454c', ls='--', lw=2, zorder=2)
    else:
        color = left if a <= 2 else right
        ax.plot([a,a+1],[0,0], color=color, lw=4 if a in (0,6) else 1.9,
                solid_capstyle='round',zorder=2)
for i in range(8):
    color = left if i < 4 else right
    ax.scatter(i, 0, color=color, ec='white', linewidth=.9, s=48, zorder=3)
ax.text(.5, -.43, r'$e$', ha='center', va='top', color=left, fontsize=13)
ax.text(6.5, -.43, r'$f$', ha='center', va='top', color=right, fontsize=13)
ax.annotate('central edge', xy=(3.5,0), xytext=(3.5,-.51), ha='center',
            va='top', color='#34454c', fontsize=10,
            arrowprops=dict(arrowstyle='-',color='#34454c',lw=.8))
ax.annotate('', xy=(6,.77), xytext=(1,.77),
            arrowprops=dict(arrowstyle='<->',color='#34454c',lw=1))
ax.text(3.5,.87,'shortest endpoint path: 5 edges',ha='center',va='bottom',
        color='#34454c', fontsize=10)
ax.set(xlim=(-.6,7.6), ylim=(-.82,1.2), aspect='auto')
ax.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.06,top=.96)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
