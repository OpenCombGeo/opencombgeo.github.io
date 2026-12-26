"""Critical-window functions in the orbit packing-covering theorem."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from datetime import datetime, timezone

out = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "mathtext.fontset": "stix",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.labelpad": 5,
    "pdf.fonttype": 42,
})

b = math.sqrt(3.0)
# The energy is affine in U^2 between consecutive activation values.
# U^2 has slope 1/(s times the sum of the active squared increments).
m = np.arange(1, 257, dtype=float)
e2 = 1.0 / (np.sqrt(m) + np.sqrt(m - 1.0))**2
sums = np.cumsum(e2)
u2_next = 3.0 / e2[1:]
tau_next_1 = u2_next * sums[:-1] - 3.0*m[:-1]
tau_max = 160.0

def profile(tau, s):
    idx = np.searchsorted(s*tau_next_1, tau, side="right")
    if np.any(idx >= len(sums)-1):
        raise ValueError("Increase the exact active-term table.")
    return np.sqrt((tau/s + 3.0*(idx + 1.0)) / sums[idx])

tau = np.linspace(0.0, tau_max, 1601)
fig, ax = plt.subplots(figsize=(6.15, 2.85))
fig.subplots_adjust(left=.11, bottom=.20, right=.96, top=.97)
for s, color, label, style in [
    (1, "#276a69", r"$B_n,D_n$", "-"),
    (2, "#5a506c", r"$A_{n-1}$", "--"),
]:
    vals = s*tau_next_1
    pts = vals[vals <= tau_max]
    ax.plot(tau, profile(tau, s), color=color, lw=2.0, ls=style,
            label=label)
    ax.scatter(pts, profile(pts, s), s=19, facecolor=color,
               edgecolor="white", linewidth=.45, zorder=4)
ax.scatter([0], [b], s=22, color="#333333", zorder=5)
ax.set_xlim(0, tau_max)
ax.set_ylim(1.3, max(profile(np.asarray([tau_max]), 1))*1.07)
ax.set_xlabel(r"$\tau=\lim n(1-\lambda^2)$")
ax.set_ylabel(r"$U_s(\tau)$")
ax.set_yticks([2,4,6,8,10])
ax.grid(axis="y", alpha=.17, lw=.5)
ax.legend(frameon=False, loc="lower right", fontsize=10)
ax.annotate(r"$\sqrt{3}$", xy=(0,b), xytext=(7,1.52), fontsize=10,
            arrowprops=dict(arrowstyle="-", color="#777777", lw=.65))
fixed = datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(out/"figure-1.pdf", metadata={"CreationDate": fixed, "ModDate": fixed})
fig.savefig(out/"figure-1.png", dpi=180, metadata={"Software":"OpenCombGeo"})
plt.close(fig)
