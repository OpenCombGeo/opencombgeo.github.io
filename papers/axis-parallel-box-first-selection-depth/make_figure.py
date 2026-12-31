"""Original explanatory figure for the correlated parity law."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from itertools import product
fig=plt.figure(figsize=(9.2,4.2))
fig.subplots_adjust(left=.057,right=.973,bottom=.1,top=.89,wspace=.27)
ax=fig.add_subplot(121,projection="3d"); bx=fig.add_subplot(122,projection="3d")
colors=["#226b8e","#c77b30","#65944e"]
for j in range(3):
    verts=[]
    for high,lo in [(2/3,0),(1,0),(1,2/3),(2/3,2/3)]:
        v=[lo]*3;v[j]=high;verts.append(v)
    ax.add_collection3d(Poly3DCollection([verts],facecolor=colors[j],edgecolor=colors[j],alpha=.5,lw=1.5))
    v=[1/3]*3;v[j]=5/6;ax.text(*v,f"J={j+1}",fontsize=8)
ax.plot([0,1],[0,1],[0,1],color="#333333",lw=2.7,label="diagonal component")
ax.set(xlim=(0,1),ylim=(0,1),zlim=(0,1),xlabel="$U_1$",ylabel="$U_2$",zlabel="$U_3$")
ax.set_title("Correlated magnitudes")
for s in product([-1,1],repeat=3):
    if np.prod(s)==1:
        bx.scatter(*s,c="#226b8e",s=65)
        bx.text(0.94*s[0],0.94*s[1],s[2]+.16,"".join("+" if x==1 else "−" for x in s),fontsize=8)
    else: bx.scatter(*s,c="#aaaaaa",s=22,alpha=.6)
for s in product([-1,1],repeat=3):
    for j in range(3):
        if s[j]==-1:
            t=list(s);t[j]=1
            bx.plot(*zip(s,t),color="#b5b5b5",lw=.8)
bx.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2),zlim=(-1.2,1.2),xlabel =r"$\sigma_1$",ylabel =r"$\sigma_2$",zlabel =r"$\sigma_3$")
bx.set_title("Four even-parity signs")
for a in [ax,bx]:
    a.set_box_aspect((1,1,1)); a.view_init(elev=22,azim=32)
fig.savefig("figure-1.png",dpi=220,bbox_inches="tight",pad_inches=.5)
