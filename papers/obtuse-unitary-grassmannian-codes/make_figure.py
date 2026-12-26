from pathlib import Path
from fractions import Fraction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})
# Theorem 1 and Theorem 2 at k=2, with R=4 and D=5.
u_n = list(range(2, 9))
g_n = list(range(2, 11))
u_rankin = [Fraction(-1, n-1) for n in u_n]
g_rankin = [Fraction(n, 2*(n-1)) for n in g_n]
u_exact = [v if n <= 5 else Fraction(0)
           for n, v in zip(u_n, u_rankin)]
g_exact = [v if n <= 6 else Fraction(1, 2)
           for n, v in zip(g_n, g_rankin)]
assert u_exact[:4] == u_rankin[:4] and u_exact[4:] == [0]*3
assert g_exact[:5] == g_rankin[:5] and all(x == Fraction(1,2) for x in g_exact[5:])
assert all(x > y for x, y in zip(u_exact[4:], u_rankin[4:]))
assert all(x < y for x, y in zip(g_exact[5:], g_rankin[5:]))

teal, muted, text = '#276b67', '#a16b43', '#263a42'
fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.15))
def panel(ax, ns, exact, bound, cut, title, ylabel, ylim, yticks):
    # Plot integer cardinalities as markers; thin lines guide the eye.
    ax.axvspan(cut+.5, ns[-1]+.35, color='#e8f3ee', zorder=0)
    ax.plot(ns, [float(v) for v in bound], linestyle='--',
            lw=1.35, color=muted)
    ax.plot(ns, [float(v) for v in exact], color=teal, lw=2,
            marker='o', ms=5, zorder=3)
    ax.set_title(title, fontsize=11, color=text, pad=8)
    ax.set_xlabel(r'$N$', color=text)
    ax.set_ylabel(ylabel, color=text)
    ax.set_xlim(ns[0]-.25, ns[-1]+.35)
    ax.set_ylim(*ylim)
    ax.set_xticks(ns)
    ax.set_yticks(yticks)
    ax.grid(axis='y', alpha=.17, zorder=-1)
    ax.spines[['top','right']].set_visible(False)
    ax.spines[['left','bottom']].set_color('#9ba8ac')
    ax.tick_params(labelsize=9, colors=text)
panel(axes[0], u_n, u_exact, u_rankin, 5, 'Unitary codes',
      r'$u_2(N)$', (-1.07,.10), [-1,-.75,-.5,-.25,0])
panel(axes[1], g_n, g_exact, g_rankin, 6, 'Spectral packing',
      r'$1-g_2(N)$', (.46,1.04), [.5,.6,.7,.8,.9,1])
legend = [Line2D([0],[0], color=teal, lw=2, marker='o', label='Exact optimum'),
          Line2D([0],[0], color=muted, lw=1.35, linestyle='--', label='Rankin bound')]
fig.legend(handles=legend, loc='lower center', ncol=2,
           frameon=False, fontsize=10, bbox_to_anchor=(.5,-.005))
fig.subplots_adjust(left=.105,right=.985,bottom=.245,top=.88,wspace=.34)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
