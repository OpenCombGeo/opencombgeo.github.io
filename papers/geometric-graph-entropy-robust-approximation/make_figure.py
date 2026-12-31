#!/usr/bin/env python3
"""Illustrate the exact sinusoidal-source threshold (irrational shifts)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,
                     "axes.spines.top":False,"axes.spines.right":False,
                     "pdf.fonttype":42,"savefig.facecolor":"white"})
x=np.linspace(0,0.5,1001)
y=np.cos(np.pi*x)
fig,ax=plt.subplots(figsize=(6.3,3.8),layout="constrained")
ax.fill_between(x,0,y,color="#c8dce8",alpha=1,label=r"$H_E(P)=\log 2$")
ax.fill_between(x,y,1,color="#f2d9c2",alpha=1,label=r"$H_E(P)<\log 2$")
ax.plot(x,y,color="#233d52",linewidth=2,label=r"$|\eta|=\cos(\pi\alpha)$")
ax.set(xlim=(0,0.5),ylim=(0,1.02),xlabel=r"Forbidden shift $\alpha$ (irrational)",ylabel=r"Source amplitude $|\eta|$")
ax.set_xticks([0,0.1,0.2,0.3,0.4,0.5]); ax.set_yticks([0,.25,.5,.75,1])
ax.legend(loc="lower left",frameon=False,fontsize=10)
fig.savefig(Path("figure-1.png"),dpi=180,metadata={"Software":"OpenCombGeo"})
fig.savefig(Path("figure-1.pdf"),metadata={"CreationDate":None,"ModDate":None,"Creator":"OpenCombGeo"})
