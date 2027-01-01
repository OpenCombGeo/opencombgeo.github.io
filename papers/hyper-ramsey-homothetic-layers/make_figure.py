from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

out = Path(__file__).resolve().parent
fig = plt.figure(figsize=(7.1, 2.85))
blue = "#194571"
gold = "#AE6A21"
ax = fig.add_subplot(121)
lo = np.array([[-1.2,0],[1.2,0]])
hi = .55*lo + [0,1.55]
ax.plot(*np.vstack([lo[0],lo[1],hi[1],hi[0],lo[0]]).T, color=".60", lw=1.1)
for pts,c in [(lo,blue),(hi,gold)]:
    ax.plot(*pts.T, "o-", color=c, lw=2.1, ms=5)
ax.plot([0,0],[0,1.55], "--",color=".4",lw=1)
ax.scatter([0,0],[0,1.55], facecolors="white", edgecolors="black",s=27,zorder=5)
ax.text(-.1,-.28,r"$b_1$",ha="right")
ax.text(-.1,1.72,r"$b_2$",ha="right")
ax.text(.42,1.79,r"$l_2F$",color=gold)
ax.text(.75,-.29,r"$l_1F$",color=blue)
ax.set(xlim=(-1.5,1.5),ylim=(-.4,2.1), aspect="equal")
ax.axis("off")
ax = fig.add_subplot(122,projection="3d")
angles=np.pi/2+2*np.pi*np.arange(3)/3
xy=np.column_stack([np.cos(angles),np.sin(angles)])
low=np.column_stack([xy,np.zeros(3)])
high=np.column_stack([.56*xy,np.full(3,1.4)])
for a,b in zip(low,high):
    ax.plot(*np.vstack([a,b]).T, color=".6",lw=1)
for pts,c in [(low,blue),(high,gold)]:
    ax.plot(*pts[[0,1,2,0]].T,color=c,lw=2)
    ax.scatter(*pts.T,color=c,s=14,depthshade=False)
ax.plot([0,0],[0,0],[0,1.4], "--",color=".4",lw=1)
ax.scatter([0,0],[0,0],[0,1.4],facecolors="white",edgecolors="k",s=27,depthshade=False)
ax.text(.07,0,-.17,r"$b_1$")
ax.text(.07,0,1.59,r"$b_2$")
ax.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),zlim=(-.2,1.65))
ax.set_box_aspect((1,1,.95))
ax.view_init(22,-62)
ax.set_axis_off()
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.0)
fig.savefig(out/"figure-1.pdf",metadata={"CreationDate":None,"ModDate":None}, bbox_inches="tight",pad_inches=.05)
fig.savefig(out/"figure-1.png",dpi=220,bbox_inches="tight",pad_inches=.05)
