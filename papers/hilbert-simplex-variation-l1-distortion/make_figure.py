#!/usr/bin/env python3
"""Build a plot from exact finite optimum values and arithmetic progression bounds."""
from math import comb, sqrt, pi
from fractions import Fraction as Q
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

def arithmetic_bound(n):
    # Dynamic count of k-subsets by sum of indices.
    counts=[defaultdict(int) for _ in range(n//2+1)]
    counts[0][0]=1
    for i in range(1,n+1):
        for k in range(min(i,n//2),0,-1):
            for v,w in counts[k-1].items():
                counts[k][v+i]+=w
    vals=[]
    for k in range(1,n//2+1):
        assert sum(counts[k].values())==comb(n,k)
        vals.append(Q(3*sum(abs(2*v-k*(n+1))*w for v,w in counts[k].items()),(n+1)*comb(n,k)))
    return max(vals)

out=Path("figures"); out.mkdir(exist_ok=True)
exact=[Q(s) for s in ["1","1","6/5","4/3","3/2","42/25","376/203","208/105","59/28","73/33","2328/1001"]]
ns=list(range(2,41))
upper=[arithmetic_bound(n) for n in ns]
assert all(a<=b for a,b in zip(exact,upper))
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,"axes.spines.top":False,"axes.spines.right":False,"pdf.fonttype":42})
fig,ax=plt.subplots(figsize=(7.1,3.8))
ax.plot(ns,[float(x) for x in upper],label="Arithmetic-progression upper bound",lw=1.6,color="#285e84")
ax.plot(ns,[sqrt(3*n/(2*pi)) for n in ns],label="Leading term",lw=1.25,ls="--",color="#8c7358")
ax.scatter(range(2,13),[float(x) for x in exact],label="Exact optimum (n ≤ 12)",marker="o",s=23,color="#ad3b2b",zorder=4)
ax.set(xlabel="Number of coordinates n",ylabel=r"Optimal $L_1$ distortion",xlim=(1.5,40.5),ylim=(.7,4.65))
ax.xaxis.set_major_locator(MultipleLocator(5))
ax.yaxis.set_major_locator(MultipleLocator(1))
ax.grid(axis="y",lw=.6,color="#e1e6ea")
ax.legend(loc="upper left",frameon=False)
fig.tight_layout()
date=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig("figure-1.png",dpi=180,metadata={"Software":"OpenCombGeo"})
