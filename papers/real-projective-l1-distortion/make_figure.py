"""Illustrative threshold-distortion curve; never used by the verifier."""
from math import erf, exp, pi, sqrt
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

r = [0.35 + i * (2.35 - 0.35) / 400 for i in range(401)]
p = [erf(x / sqrt(2)) for x in r]
y = [exp(-x*x/2)/(2*z*(1-z)) for x,z in zip(r,p)]

fig, ax = plt.subplots(figsize=(7.1, 4.1), layout="constrained")
ax.plot(r, y, color="#183A65", linewidth=2.2, label="Gaussian threshold distortion")
ax.axhline(sqrt(2), color="#8F98A3", linewidth=1.2, linestyle="--",
           label=r"$\sqrt{2}$")
ax.axhspan(1.37335, 1.37336, color="#287C72", alpha=0.5,
           label="Certified limiting constant")
ax.set_xlabel(r"Threshold $r$")
ax.set_ylabel(r"Distortion $C(r)$")
ax.set_xlim(0.35, 2.35)
ax.set_ylim(1.34, 2.5)
ax.legend(frameon=False, loc="upper right", fontsize=9)
ax.spines[["top", "right"]].set_visible(False)
out = Path(__file__).with_name("figure-1.png")
fig.savefig(out, dpi=160, facecolor="white", metadata={"Software":"Matplotlib"})
plt.close(fig)
