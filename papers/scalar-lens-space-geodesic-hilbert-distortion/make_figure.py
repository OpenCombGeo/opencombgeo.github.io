"""Illustration of the exact analytic distortion formulas; not a numerical proof."""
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
p = list(range(2, 33))
angular = [math.pi/2*math.sqrt(1+(j-2)/j**2) for j in p]
chordal = [j*math.sin(math.pi/(2*j)) for j in p]
fig, ax = plt.subplots(figsize=(6.1, 3.2))
ax.plot(p, angular, color="#1d7891", lw=1.5, marker="o", ms=3,
        label="Intrinsic scalar lens")
ax.plot(p, chordal, color="#a34949", lw=1.5, marker="s", ms=2.7,
        label="Chordal cone (known)")
ax.axhline(math.pi/2, linestyle="--", color="#777777", lw=.9,
           label=r"$\pi/2$")
ax.scatter([4], [angular[2]], s=34, color="#1d7891", zorder=5)
ax.annotate(r"$p=4$", xy=(4, angular[2]), xytext=(6, 1.679),
            arrowprops={"arrowstyle":"-", "lw":.8, "color":"#555555"},
            fontsize=9, ha="left")
ax.set(xlim=(1.5,32.5), ylim=(1.395,1.71), xlabel="Group order p",
       ylabel="Least Hilbert distortion")
ax.set_xticks([2,4,8,12,16,20,24,28,32])
ax.grid(axis="y", alpha=.20)
ax.legend(frameon=False, loc="lower right", fontsize=8)
fig.subplots_adjust(left=.15, right=.985, bottom=.17, top=.97)
fig.savefig(root/"figure-1.pdf", metadata={
    "Title": "Exact intrinsic and chordal Hilbert distortions",
    "Author": "OpenCombGeo",
    "Creator": "OpenCombGeo reproducible illustration",
    "CreationDate": when, "ModDate": when})
fig.savefig(root/"figure-1.png", dpi=210,
            metadata={"Software": "OpenCombGeo",
                      "Title": "Exact intrinsic and chordal Hilbert distortions"})
plt.close(fig)
