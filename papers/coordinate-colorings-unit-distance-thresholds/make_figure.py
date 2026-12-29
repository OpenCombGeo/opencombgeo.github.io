"""Generate the extremal interval coloring and its translated positive sets."""

from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

K = 4
w = Fraction(1, K - 1)
period = K * w
assert (K - 1) * w == period - w == 1
# Two copies of a color class have positive overlap at shift x exactly
# when the distance of x to a multiple of the period is less than w.
def positive(x):
    return min(x % period, (-x) % period) < w


for j in range(3 * 120 + 1):
    x = Fraction(j, 360)
    assert positive(x) == (0 <= x < w)
    assert sum(x >= h*w and positive(x-h*w) for h in range(K-1)) == (x < 1)

ink = "#172f47"
teal = "#006c68"
palette = [teal, "#af521d", "#39558c", "#804469"]
faint = "#c5d3db"
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42,
})
fig = plt.figure(figsize=(8.0, 3.55))
ax = fig.add_axes([0, 0, 1, 1])
ax.set(xlim=(-0.78, 5.13), ylim=(-0.16, 3.40))
ax.axis("off")


def label(x, y, text, size=13, color=ink, align="center", bold=False):
    ax.text(x, y, text, ha=align, va="center", color=color, fontsize=size,
            fontweight="bold" if bold else "regular")


# Horizontal coordinates are multiples of w. Color numbers start at zero.
label(-.74, 3.20, "Interval coloring", 12, align="left", bold=True)
label(5.05, 3.20, r"$K=4,\quad w=1/3$", 15, align="right")
for j in range(K+1):
    ax.add_patch(Rectangle((j, 2.58), 1, .41, facecolor=palette[j % K],
                           edgecolor="white", linewidth=1.1))
    label(j+.5, 2.79, str(j % K), 12, color="white", bold=True)
ticks = [r"$0$", r"$w$", r"$2w$", r"$1$", r"$4w$", r"$5w$"]
for j, tick in enumerate(ticks):
    ax.plot([j, j], [2.57, 2.51], lw=.9, color=ink)
    label(j, 2.37, tick, 14)

label(-.74, 1.94, r"Translates in $[0,1]$", 12, align="left", bold=True)
ys = [1.50, 1.00, .50]
for j in range(K):
    ax.plot([j, j], [.31, 1.68], color=faint, ls=(0, (3, 3)), lw=.9)
    label(j, .12, ticks[j], 14)
for j, (name, y) in enumerate(zip([r"$B$", r"$w+B$", r"$2w+B$"], ys)):
    label(-.14, y, name, 14, align="right")
    ax.plot([0, 3], [y, y], color=faint, lw=.9)
    ax.plot([j, j+1], [y, y], color=teal, lw=4, solid_capstyle="butt")
    ax.scatter([j, j+1], [y, y], s=64, facecolors=[teal, "white"],
               edgecolors=teal, linewidths=1.6, zorder=5)

label(4.05, 1.46, r"$3\,|B\cap[0,1]|=1$", 16)
ax.annotate("Uncovered point", xy=(3.07, .50), xytext=(3.52, .78),
            color=ink, fontsize=11, ha="left", va="center",
            arrowprops=dict(arrowstyle="->", color=ink, lw=1.1,
                            connectionstyle="arc3,rad=.15"))
for ext in ("pdf", "png"):
    path = Path(__file__).with_name("figure-1." + ext)
    metadata = {"CreationDate": None, "ModDate": None} if ext == "pdf" else {}
    fig.savefig(path, dpi=250, metadata=metadata, facecolor="white")
