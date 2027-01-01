"""Generate the block matching and exceptional-row replacement diagram."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":10,
                     "pdf.fonttype":42})
blue="#19516d"
orange="#b1542e"
dark="#243640"
grey="#e6edf1"
fig, axs=plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={"width_ratios":[1,1.15]})
for ax in axs:
    ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis("off")
def box(ax,x,y,w,h,body,face="white",edge=blue, fs=11):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0.012,rounding_size=0.018",
                                fc=face,ec=edge,lw=1.3))
    ax.text(x,y,body,ha="center",va="center",color=dark,fontsize=fs)
def arrow(ax,p,q,color=blue,**kwargs):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle="->",mutation_scale=12,color=color,lw=1.35,**kwargs))
ax=axs[0]
ax.text(.5,.95,"Block matching",ha="center",weight="bold",fontsize=13,color=dark)
ax.text(.5,.845,"An example with five rows in the cover $S$",ha="center",fontsize=10,color=dark)
ax.text(.24,.745,"Even",ha="center",weight="bold",color=blue)
ax.text(.76,.745,"Odd",ha="center",weight="bold",color=blue)
for i,(r,s) in enumerate(zip(("+++","+−−","−+−","−−+"),("++−","+−+","−++","−−−"))):
    y=.62-.125*i
    box(ax,.24,y,.24,.085,r,face=grey,fs=12)
    box(ax,.76,y,.24,.085,s,face=grey if i==0 else "white",edge=blue if i==0 else "#87939a",fs=12)
    if i: arrow(ax,(.63,y),(.37,y))
ax.text(.5,.085,"Shaded: in $S$. Arrows flip coordinate $t$.",ha="center",color=dark,fontsize=10)
ax=axs[1]
ax.text(.5,.95,"Replacing an adverse large coordinate",ha="center",weight="bold",fontsize=13,color=dark)
# Schematic uses symbolic values only at changed coordinates.
ax.text(.50,.84,"Only the signs at $k$ and $t$ are displayed.",ha="center",fontsize=10,color=dark)
box(ax,.19,.59,.28,.16,r"$r\in S$" + "\n$+$     $+$",face="#ffece2",edge=orange)
box(ax,.81,.59,.28,.16,r"$f\in S$" + "\n$-$     $-$",face=grey)
box(ax,.50,.29,.28,.16,r"$s\notin S$" + "\n$-$     $+$")
arrow(ax,(.28,.502),(.42,.389),color=orange)
arrow(ax,(.59,.389),(.73,.502),color=blue)
ax.text(.25,.39,"flip $k$",ha="center",va="center",fontsize=10,color=orange)
ax.text(.76,.39,"flip $t$",ha="center",va="center",fontsize=10,color=blue)
ax.plot([.34,.66],[.60,.60],ls="--",color="#87939a",lw=1)
ax.text(.5,.665,"distance 2",ha="center",fontsize=10,color=dark)
ax.text(.5,.105,r"$r$: large at $k\notin M$;  $f$: unmarked, small at $t\in M$.",
        ha="center",fontsize=10,color=dark)
fig.subplots_adjust(left=.025,right=.975,bottom=.03,top=.98,wspace=.10)
base=Path(__file__).parent
fig.savefig(base/"figure-1.pdf",bbox_inches="tight",pad_inches=.05,metadata={"CreationDate":None,"ModDate":None})
fig.savefig(base/"figure-1.png",dpi=220,bbox_inches="tight",pad_inches=.05)
