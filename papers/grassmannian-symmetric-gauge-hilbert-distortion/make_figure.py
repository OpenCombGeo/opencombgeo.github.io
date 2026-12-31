"""Illustration of the exact analytic corollaries; not a numerical proof."""
from pathlib import Path
import math
import os
import datetime
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
epoch = int(os.environ.get("SOURCE_DATE_EPOCH", "1798675200"))
when = datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc)
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.labelsize": 9,
    "axes.titlesize": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})
fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.8))
palette = {4: "#1d7891", 16: "#a34949"}
x = [i/400 for i in range(401)]
for r in (4, 16):
    axes[0].plot(x, [r**abs(t-0.5) for t in x],
                 color=palette[r], lw=1.8, label=f"r = {r}")
    js = list(range(1, r+1))
    axes[1].plot(js, [max(math.sqrt(j), math.sqrt(r/j)) for j in js],
                 color=palette[r], lw=1.4, marker="o", ms=3, label=f"r = {r}")
axes[0].set(xlim=(0, 1), ylim=(0.9, 4.3), xlabel=r"$1/p$",
            ylabel=r"$2c_2/\pi$", title=r"$\ell_p$ angular metric")
axes[0].set_xticks([0, .25, .5, .75, 1])
axes[0].axvline(.5, color="#777777", linestyle=":", lw=.9)
axes[1].set(xlim=(.5,16.5), ylim=(.9,4.3), xlabel=r"Number $j$ of largest angles",
            ylabel=r"$2c_2/\pi$", title="Ky Fan angular metric")
axes[1].set_xticks([1,4,8,12,16])
for ax in axes:
    ax.grid(axis="y", alpha=.22)
    ax.legend(frameon=False, loc="upper center", ncol=2, fontsize=8)
fig.subplots_adjust(left=.085, right=.985, bottom=.22, top=.86, wspace=.34)
fig.savefig(root/"figure-1.pdf", metadata={
    "Title": "Exact angular Hilbert distortion",
    "Author": "OpenCombGeo",
    "Creator": "OpenCombGeo reproducible illustration",
    "CreationDate": when, "ModDate": when})
fig.savefig(root/"figure-1.png", dpi=210,
            metadata={"Software": "OpenCombGeo", "Title": "Exact angular Hilbert distortion"})
plt.close(fig)
