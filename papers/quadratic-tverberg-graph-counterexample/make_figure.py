"""Exact projective Gram signs and deterministic depth-bound figure."""
from pathlib import Path
from itertools import product
from datetime import datetime, timezone
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent
q = 3
points = [v for v in product(range(q), repeat=4)
          if any(v) and next(a for a in v if a) == 1]
N = q**3+q**2+q+1
k = q**2+q+1
assert len(points) == N
def omega(x,y):
    return (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2]) % q

A = np.array([[int(omega(x,y) == 0) for y in points] for x in points], dtype=int)
assert np.all(A == A.T) and np.all(np.diag(A) == 1)
assert np.all(A.sum(axis=1) == k)
assert np.array_equal(A @ A, q*q*np.eye(N,dtype=int)+(q+1)*np.ones((N,N),dtype=int))

signs = np.where(A == 1, 0, 1)
np.fill_diagonal(signs, 2)
cmap = ListedColormap(["#076955","#e4eee9","#263b42"])
norm = BoundaryNorm([-0.5,0.5,1.5,2.5],cmap.N)

qs = np.array([3,5,7,11,17,23,31,43,61,83,113])
def ratio(q):
    q = int(q)
    N = q**3+q**2+q+1
    k = q**2+q+1
    b = Fraction(k-q,q*N)
    return Fraction(N*(k-1),2)/Fraction(N*(N-1),2) + (Fraction(N-2,2)/b)/Fraction(N*(N-1),2)
ratios = np.array([float(ratio(q)) for q in qs])

plt.rcParams.update({
  "font.family":"DejaVu Serif", "font.size":10.2,
  "axes.labelcolor":"#23343b", "axes.edgecolor":"#849a95",
  "xtick.color":"#23343b", "ytick.color":"#23343b", "text.color":"#23343b",
  "axes.titleweight":"regular", "pdf.fonttype":42
})
fig,(ax, bx)=plt.subplots(1,2,figsize=(8.0,3.8),gridspec_kw={"width_ratios":[1,1.14]})
ax.imshow(signs,cmap=cmap,norm=norm,interpolation="nearest")
ax.set_xticks([]);ax.set_yticks([])
ax.set_title(r"Gram signs ($q=3$, $N=40$)",pad=11)
ax.legend(handles=[Patch(color="#076955",label=r"negative"),Patch(color="#e4eee9",label="positive"),
                   Patch(color="#263b42",label="diagonal")],
          loc="upper center", bbox_to_anchor=(0.5,-0.047), ncol=3, frameon=False,
          handlelength=1, columnspacing=.7, fontsize=8.5)

bx.plot(qs,ratios,marker="o",linewidth=2,markersize=4,color="#076955")
bx.set_xscale("log"); bx.set_yscale("log")
bx.set_xticks([3,7,17,43,113],labels=["3","7","17","43","113"])
bx.set_yticks([.02,.05,.1,.2,.5],labels=["0.02","0.05","0.10","0.20","0.50"])
bx.set_ylim(.012, .85)
bx.set_xlabel(r"Prime $q$")
bx.set_ylabel("Fraction of all pairs")
bx.set_title("Relative depth upper bound",pad=11)
bx.grid(axis="y",color="#dce8e3",linewidth=.65)
bx.spines[["top","right"]].set_visible(False)
fig.subplots_adjust(left=.06,right=.97,bottom=.2,top=.88,wspace=.31)
meta={"CreationDate":datetime(2026,12,26,tzinfo=timezone.utc),"ModDate":datetime(2026,12,26,tzinfo=timezone.utc)}
fig.savefig(ROOT/"figure-1.pdf",bbox_inches="tight",metadata=meta)
fig.savefig(ROOT/"figure-1.png",dpi=180,bbox_inches="tight",metadata={"Software":"Matplotlib"})
plt.close(fig)
