"""Reproduce the two exact plots used by Theorems 1-2 and their application."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif","mathtext.fontset":"dejavuserif",
                     "font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.edgecolor":"#404646","xtick.color":"#404646","ytick.color":"#404646",
                     "pdf.fonttype":42})
fig,ax=plt.subplots(1,2,figsize=(7.1,2.50))
fig.subplots_adjust(left=.085,right=.97,bottom=.22,top=.84,wspace=.50)
ink="#005b58"
a=ax[0]
a.fill_between([0,2,2.3],[2,0,0],[2.3,2.3,2.3],color="#dcece8")
a.plot([0,2],[2,0],color=ink,lw=2.1)
a.scatter([0,2],[2,0],color=ink,s=18,clip_on=False,zorder=4)
a.set_xlim(0,2.3);a.set_ylim(0,2.3);a.set_xticks([0,1,2]);a.set_yticks([0,1,2])
a.set_xlabel(r"$b_3$");a.set_ylabel(r"$b_4$",rotation=0,labelpad=9)
a.set_title("Two fixed radii",fontsize=12)
a.text(1.43,1.56,"guaranteed",ha="center",color=ink,fontsize=9)
b=ax[1];b.plot([0,1],[0,0],color="#7a7a78",lw=1.6,ls=(0,(3,3)),clip_on=False,zorder=4)
b.plot([0,.5,1],[0,1/3,0],color=ink,lw=2.1,zorder=5)
b.scatter([.5],[1/3],color=ink,s=20,zorder=6)
b.set_xlim(0,1);b.set_ylim(0,.39);b.set_xticks([0,.5,1],["0",r"$1/2$","1"]);b.set_yticks([0,1/3],["0",r"$1/3$"])
b.set_xlabel("scale "+r"$s$");b.set_ylabel(r"$e(s)$",rotation=0,labelpad=12);b.set_title("Constrained center",fontsize=12)
for a in ax:
 a.tick_params(direction="out",length=3,pad=3,labelsize=10)
 a.grid(False)
fig.savefig(p/"figure-1.pdf",metadata={"Title":"Four-ball radius profiles","CreationDate":None,"ModDate":None},bbox_inches="tight",pad_inches=.05)
fig.savefig(p/"figure-1.png",dpi=180,bbox_inches="tight",pad_inches=.05)

