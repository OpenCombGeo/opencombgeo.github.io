from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7.1, 3.45))
offsets = list(range(-4, 4))
for q, color, marker in [(2, "#315d7e", "o"), (3, "#28867c", "s"), (5, "#a66436", "^")]:
    den = (q**2-1)*(q**2-q)
    y = [math.exp(-(q**(2*c))/den) for c in offsets]
    ax.plot(offsets, y, marker=marker, markersize=5.0, linewidth=1.6, linestyle="-", color=color, label=f"$q={q}$")
ax.set_xticks(offsets)
ax.set_xlabel(r"Integral offset $c=N-m$")
ax.set_ylabel("Limiting probability")
ax.set_xlim(-4.25, 3.25)
ax.set_ylim(-.045, 1.045)
ax.grid(alpha=.22, linestyle="--")
ax.legend(loc="lower left", frameon=False, ncol=3, handlelength=1.5)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("figure-1.png"), dpi=250, bbox_inches="tight", pad_inches=.08)

