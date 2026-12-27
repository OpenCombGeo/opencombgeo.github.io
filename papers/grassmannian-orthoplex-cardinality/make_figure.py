"""Card illustration: normalized upper bounds for rank k=60, n=2k+r."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from check_bounds import support

k = 60
rs = list(range(1, k))
x = [(2*k+r)/k for r in rs]
previous = [(2*k+r)/(k+r) for r in rs]
new = [1 + 1/(support(2*k+r,k)-1) for r in rs]
fig, ax = plt.subplots(figsize=(6.1, 3.15))
ax.plot(x, previous, color="#4d5960", linewidth=1.8, label="Quadratic bound")
ax.scatter(x, new, color="#006b60", s=13, label="Arithmetic bound")
ax.set(xlabel=r"Dimension-to-rank ratio $n/k$ ($k=60$)",
       ylabel=r"Bound before rounding, divided by $D$",
       ylim=(1.18, 2.03), xlim=(1.99, 3.01))
ax.set_yticks([1.25, 4/3, 1.5, 1.75, 2], ["1.25", "4/3", "1.5", "1.75", "2"])
ax.spines[["top","right"]].set_visible(False)
ax.grid(axis="y", alpha=.18)
ax.legend(frameon=False, loc="upper right", fontsize=9)
fig.tight_layout()
fig.savefig("figure-1.pdf", bbox_inches="tight")
fig.savefig("figure-1.png", bbox_inches="tight", dpi=210)
