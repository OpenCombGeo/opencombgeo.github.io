#!/usr/bin/env python3
"""Build a manuscript figure and card preview from exact formulas."""
from fractions import Fraction
from math import comb
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
from datetime import datetime, timezone

out=Path("figures"); out.mkdir(exist_ok=True)
plt.rcParams.update({
    "font.family":"DejaVu Sans", "font.size":10.5, "axes.labelsize":11,
    "axes.spines.top":False, "axes.spines.right":False,
    "pdf.fonttype":42, "axes.edgecolor":"#54606b",
})
fig,ax=plt.subplots(figsize=(7.1,3.8))
n1=list(range(3,31)); n2=list(range(1,31))
c=[float(Fraction(n-1,(n+1)//2)) for n in n1]
b=[float(2-Fraction(comb(n-1,(n-1)//2),2**(n-1))) for n in n2]
ax.axhline(2,color="#596575",lw=1,ls="--",label="Limit 2")
ax.plot(n1,c,color="#17577f",marker="o",ms=3.0,lw=1.5,label=r"Cycle $C_n$")
ax.plot(n2,b,color="#b04d24",marker="s",ms=2.8,lw=1.5,label=r"Two hubs $K_{2,n}$")
ax.set(xlabel=r"Index $n$",ylabel=r"Optimal $L_1$ distortion",xlim=(0.5,30.5),ylim=(.95,2.06))
ax.xaxis.set_major_locator(MultipleLocator(5))
ax.yaxis.set_major_locator(MultipleLocator(.25))
ax.grid(axis="y",color="#e2e8ee",lw=.6)
ax.legend(loc="lower right",frameon=False,ncol=1)
fig.tight_layout()
date=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig("figure-1.png",dpi=180,metadata={"Software":"OpenCombGeo"})
