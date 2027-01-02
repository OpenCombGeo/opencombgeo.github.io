"""Generate the two normal CDF panels in Figure 1 (Python 3, Matplotlib)."""
from pathlib import Path
import math
import os
import tempfile

with tempfile.TemporaryDirectory() as cache:
    os.environ["MPLCONFIGDIR"] = cache
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    matplotlib.rcParams.update({"font.family":"DejaVu Sans","font.size":10,
                                 "pdf.fonttype":42,"pdf.compression":6})
    ink, sea, rust = "#18364b", "#007570", "#ac491f"
    def phi(x):
        return math.erfc(-x/math.sqrt(2))/2
    fig, (a,b) = plt.subplots(1,2,figsize=(7.8,2.85))
    fig.subplots_adjust(left=.058,right=.982,bottom=.18,top=.855,wspace=.20)
    for ax, title, scale, ticks, label in [
        (a,"Maximum near probability",1.65,[-1,0,1],r"Normalized log-volume $t$"),
        (b,"Two equal parts at $t=0$",3,[-2,-1,0,1,2],r"Fluctuation threshold $b$")]:
        ax.set_title(title,fontsize=11,color=ink,weight="bold",pad=8)
        ax.set(xlim=(-scale,scale),ylim=(-.02,1.02),xticks=ticks,yticks=[0,.5,1],
               yticklabels=["0","0.5","1"])
        ax.tick_params(colors=ink,length=0,pad=4)
        ax.set_xlabel(label,color=ink,labelpad=4)
        for s in ax.spines.values(): s.set_visible(False)
        ax.grid(axis="y",color="#d6e0e6",lw=.8)
        ax.axvline(0,color="#7b919b",lw=.9,ls=":")
    xs=[i/200 for i in range(-600,601)]
    a.plot(xs,[phi(-2*x) for x in xs],color=sea,lw=2.3)
    a.text(.28,.65,r"$\Phi(-2t)$",color=sea,fontsize=12)
    a.scatter([0],[.5],s=22,color=sea,zorder=4)
    for j,c,ls in [(0,sea,"-"),(1,rust,"--")]:
        b.plot(xs,[phi(x-j) for x in xs],color=c,lw=2.2,ls=ls)
        b.scatter([0],[phi(-j)],s=22,color=c,zorder=4)
    b.text(-2.87,.69,r"within: $\Phi(b)$",color=sea)
    b.text(.22,.045,r"across: $\Phi(b-1)$",color=rust)
    out=Path(__file__).resolve().parent
    fig.savefig(out/"figure-1.pdf",metadata={"CreationDate":None,"ModDate":None})
    fig.savefig(out/"figure-1.png",dpi=220)
