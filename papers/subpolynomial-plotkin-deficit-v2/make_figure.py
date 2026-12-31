"""Draw the exact limiting staircase in Theorem 2; no numerical proof input."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif", "font.size":11,
                     "pdf.fonttype":42, "axes.spines.right":False,
                     "axes.spines.top":False, "axes.labelpad":6})
fig, ax = plt.subplots(figsize=(6.3, 3.2), layout="constrained")
ink, accent = "#17282a", "#004646"
ax.set_axisbelow(True)
ax.grid(axis="y", color="#dce3e0", linewidth=.65)
for r in range(2, 8):
    left, right, y = 1/r, 1/(r-1), 1+1/r
    ax.plot([left, right], [y, y], color=accent, lw=2.1, solid_capstyle="butt")
    ax.plot(left, y, "o", ms=5.5, mec=accent, mfc=accent, zorder=4)
    ax.plot(right, y, "o", ms=5.5, mec=accent, mfc="white", mew=1.2, zorder=4)
ax.plot(1, 2, "o", ms=6, mec=accent, mfc=accent, zorder=4)
ax.annotate("antipodal pairs", (1, 2), xytext=(-8,-3), textcoords="offset points",
            ha="right", va="center", color=ink, fontsize=9.5)
ax.annotate("triangles", (.70,1.5), xytext=(0,7), textcoords="offset points",
            ha="center", color=ink, fontsize=9.5)
ax.annotate("tetrahedra", (.415, 4/3), xytext=(0,7), textcoords="offset points",
            ha="center", color=ink, fontsize=9.5)
ax.set_xlim(.135,1.025); ax.set_ylim(1.11,2.065)
ax.set_xticks([.2,.25,1/3,.5,1], [r"$1/5$",r"$1/4$",r"$1/3$",r"$1/2$",r"$1$"])
ax.set_yticks([1.2,4/3,1.5,2], [r"$6/5$",r"$4/3$",r"$3/2$",r"$2$"])
ax.set_xlabel(r"Allowed magnitude $b$ of a negative inner product")
ax.set_ylabel(r"Points per dimension")
for p in ("bottom","left"):
    ax.spines[p].set_color("#637573")
ax.tick_params(colors=ink, width=.7, length=3)
fig.savefig(out/"figure-1.pdf", metadata={"Title":"The interval-code staircase",
                                           "Author":"Alexander Tolmachev",
                                           "CreationDate":None,"ModDate":None})
fig.savefig(out/"figure-1.png", dpi=180, facecolor="white", metadata={"Title":"The interval-code staircase"})
plt.close(fig)
