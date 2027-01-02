"""Redraw the strict-dimension comparison for Figure 2; preserve existing figure-1.pdf unchanged."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from fractions import Fraction
plt.rcParams.update({"font.size": 10, "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(7.1, 3.05), constrained_layout=True)
r8, r12, star = map(float,(Fraction(7,16),Fraction(11,24),Fraction(1,2)))
blue, orange = "#245c9e", "#c45c21"
def segment(a,b,y,col,include_a=True,include_b=False,label=None,dashed=False):
    ax.plot([a,b],[y,y], color=col, lw=2, ls="--" if dashed else "-", label=label)
    for x,closed in [(a,include_a),(b,include_b)]:
        ax.plot(x,y,marker="o",ms=5,mfc=col if closed else "white",mec=col,mew=1.1,zorder=4)
segment(r8,r12,11,blue,label="Allowing cross diameter edges")
segment(r12,star,12,blue)
ax.plot(star,11,"o",color=blue,ms=5,zorder=5)
segment(r8,star,14,orange,label="Strict cross distances")
ax.plot(star,15,"o",color=orange,ms=5,zorder=5)
ax.plot([star,0.533],[12,12],color=orange,lw=2,ls="--",label="Strict above threshold")
ax.plot(star,12,marker="o",ms=5,mfc="white",mec=orange,mew=1.1,zorder=5)
ax.annotate("",xy=(.533,12),xytext=(.527,12),arrowprops={"arrowstyle":"->","color":orange,"lw":1.5})
ax.set_xlabel("Squared prescribed radius")
ax.set_ylabel("Ambient dimension")
ax.set_xticks([r8,r12,star,.525],[r"$7/16$",r"$11/24$",r"$1/2$",r"$0.525$"])
ax.set_xlim(.432,.537)
ax.set_ylim(10.55,15.65)
ax.set_yticks(range(11,16))
ax.axvline(star,color="0.75",lw=.8,zorder=0)
ax.grid(axis="y",alpha=.22)
ax.legend(loc="upper left", frameon=False,fontsize=8)
fig.savefig("figure-2.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig("figure-2.png",dpi=180,metadata={"Software":"OpenCombGeo"})
