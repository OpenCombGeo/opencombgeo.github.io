from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path(__file__).resolve().parent
(base/'figures').mkdir(exist_ok=True)
t = list(range(97))

def lower(strength, order):
    m = strength // order
    if not m:
        return 0
    if order == 6:
        return 8*m - 2*m.bit_count() - 2
    return 12*m - 3*m.bit_count() - 2

navy = '#314863'
rust = '#A35F2D'
fig, ax = plt.subplots(figsize=(7.1, 2.45), layout='constrained')
ax.step(t, [lower(k,6) for k in t], where='post', lw=1.8,
        color=navy, label=r'$S^2$: explicit bound')
ax.step(t, [lower(k,8) for k in t], where='post', lw=1.8,
        color=rust, label=r'$S^3$: explicit bound')
ax.plot(t, [4*k/3 for k in t], ls=(0,(4,3)), color=navy, alpha=.55, lw=.9)
ax.plot(t, [3*k/2 for k in t], ls=(0,(4,3)), color=rust, alpha=.55, lw=.9)
ax.set_xlabel(r'Design strength $t$', labelpad=3)
ax.set_ylabel(r'Lower bound for $\log_2 N_d(t)$')
ax.set_xlim(0,96)
ax.set_ylim(0,150)
ax.set_xticks(range(0,97,12))
ax.grid(axis='y', color='#d7dce0', lw=.55)
ax.spines[['top','right']].set_visible(False)
ax.tick_params(labelsize=9, length=3)
ax.legend(loc='upper left', frameon=False, fontsize=9)
fig.savefig(base/'figures'/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(base/'figure-1.png',dpi=180,facecolor='white')
plt.close(fig)
