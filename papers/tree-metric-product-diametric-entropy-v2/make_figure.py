from pathlib import Path
from datetime import datetime, timezone
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":10,
                     "axes.spines.top":False,"axes.spines.right":False,
                     "axes.labelsize":11,"legend.fontsize":9})
fig, ax = plt.subplots(figsize=(6.1,3.55))
colors = {2:"#264653",3:"#2a9d8f",5:"#b55a2b"}
def g(q, x):
    if x == 0:
        return 0.0
    p = x/2
    return -p*math.log(p)-(1-p)*math.log(1-p)+p*math.log(q-1)
for q, color in colors.items():
    b=2/q
    x=np.linspace(0,b,300)
    ax.plot(x,[g(q,float(z)) for z in x],color=color,lw=2,
            label=rf"$q={q}$")
    if q>2:
        x=np.linspace(b,1,160)
        ax.plot(x,[math.log(q)-(1-float(z))*math.log(q-1) for z in x],
                color=color,lw=2)
        ax.plot(x,[g(q,float(z)) for z in x],color=color,lw=1,
                ls="--",alpha=.72)
        ax.scatter([b],[g(q,b)],s=22,color=color,zorder=3)
    ax.scatter([1],[math.log(q)],s=19,color=color,zorder=3)
ax.set(xlim=(0,1.02),ylim=(0,1.70),xlabel=r"$x$",
       ylabel=r"$G_q(x)$",xticks=[0,.2,.4,.6,.8,1])
ax.grid(axis="y",alpha=.17,linewidth=.7)
ax.legend(loc="upper left",frameon=False)
ax.text(.69,.17,"Dashed: continuation of $g_q$",transform=ax.transAxes,
        ha="center",fontsize=8,color="#555555")
fig.tight_layout(pad=.5)
date=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/"figure-1.pdf",metadata={"Title":"Entropy profiles",
              "CreationDate":date,"ModDate":date})
fig.savefig(root/"figure-1.png",dpi=180,metadata={"Software":"OpenCombGeo"})
plt.close(fig)
