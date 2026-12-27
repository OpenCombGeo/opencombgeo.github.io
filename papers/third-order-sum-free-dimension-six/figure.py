from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig,ax=plt.subplots(figsize=(8.4,2.85))
fig.patch.set_facecolor("white")
ax.set_xlim(0,12); ax.set_ylim(0,4); ax.axis("off")
blue="#264b63"; teal="#277b76"; gray="#6b7280"
def box(x,y,w,h,top,bot,edge=blue,fc="#f4f8fa"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=.08,rounding_size=.1",
      facecolor=fc,edgecolor=edge,linewidth=1.35))
    ax.text(x+w/2,y+h*.68,top,ha="center",va="center",fontsize=12,color=edge)
    ax.text(x+w/2,y+h*.28,bot,ha="center",va="center",fontsize=10,color="#263443")
box(.25,1.35,3.8,1.45,r"$A\subseteq\bigwedge^2 V$",r"$\dim V=6$")
box(7.7,2.75,4.0,.90,r"$A_x=0$","quadratic",gray,"#f7f7f7")
box(7.7,1.50,4.0,.90,r"$\dim A_x=4$","nonzero ranks 2",teal,"#eff8f5")
box(7.7,.25,4.0,.90,r"$\dim A_x=5$","nonzero ranks 4",blue,"#eef5fa")
for yy in [3.2,1.95,.7]:
    ax.add_patch(FancyArrowPatch((4.1,2.075),(7.63,yy),arrowstyle="-|>",mutation_scale=12,
          linewidth=1.2,color=gray,connectionstyle="arc3,rad=0.0"))
ax.text(5.85,3.6,r"$A_x=(\bigwedge^2\pi_x)A$",ha="center",va="center",fontsize=12,color="#263443")
ax.text(5.85,.32,r"$\pi_x:V\longrightarrow V/\langle x\rangle$",ha="center",va="center",fontsize=11,color="#263443")
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(Path(__file__).with_name("figure-1.png"),dpi=220,bbox_inches="tight",pad_inches=.05)

