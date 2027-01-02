"""Reproduce the two-slab example, independently of wall-clock time."""
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
dest = Path(__file__).resolve().parent
navy, teal, amber, grey = "#172f49", "#007570", "#ac481c", "#a9b5bf"
mpl.rcdefaults()
mpl.rcParams.update({"font.family":"DejaVu Sans", "mathtext.fontset":"dejavusans",
                     "font.size":11,"text.color":navy,"pdf.fonttype":42})
fig = plt.figure(figsize=(8, 2.95))
l = fig.add_axes([.02,.08,.51,.86])
l.set(xlim=(-.28,4.35),ylim=(-.24,1.94))
l.axis("off")
l.text(0,1.75,"Physical position",weight="bold")
for left, height, c, label in [(0,.45,teal,r"$1/4$"), (2,.9,amber,r"$1/2$")]:
    for w,alpha in [(2,.08),(1,.31)]:
        l.add_patch(Rectangle((left,0),w,height,color=c,alpha=alpha,lw=0))
    l.plot([left,left,left+2,left+2],[0,height,height,0],color=c,lw=1.6)
    l.text(left+1.5,height+.07,label,ha="center",color=c)
    l.plot([left+1,left+1],[0,1.29],ls="--",color=c,lw=1)
    l.plot(left+1,0,"o",color=c,zorder=4)
l.plot([0,4],[0,0],color=navy,lw=1.3)
for i in range(5):
    l.text(i,-.11,str(i),ha="center",va="top")
l.annotate("",(3,1.28),(1,1.28),arrowprops={"arrowstyle":"<->","color":navy})
l.text(2,1.37,"distance 2",ha="center")
l.text(.5,.2,r"$x$",color=teal,ha="center",va="center")
l.text(2.5,.4,r"$r(x)-\frac{1}{2}$",color=amber,ha="center",va="center")
a = fig.add_axes([.644,.18,.31,.59])
a.text(0,1.16,"Rank endpoint",transform=a.transAxes,weight="bold")
a.set(xlim=(0,.54),ylim=(.5,1.58),xticks=[0,.25,.5],yticks=[.5,1,1.5])
a.set_xticklabels(["0","0.25","0.5"])
a.set_yticklabels(["0.5","1","1.5"])
a.spines[["top","right"]].set_visible(False)
for side in ("left","bottom"):
    a.spines[side].set_color(navy)
a.tick_params(colors=navy,length=3)
a.plot([0,.25,.25],[1,1,.5],color=grey,ls="--",lw=1.2)
a.plot([0,.5],[.5,1.5],color=teal,lw=2.3)
a.plot(.25,1,"o",color=amber)
a.text(.27,.9,r"$t=1$",color=amber)
a.text(.035,1.32,r"$r(x)=\frac{1}{2}+2x$")
a.text(.558,.47,r"$x$",color=teal)
fig.savefig(dest/"figure-1.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(dest/"figure-1.png",dpi=220)
