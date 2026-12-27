from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

# A two-dimensional illustration of z -> R^{1/2} z + v.
# The displayed R^{1/2} and v are illustrative, not extremal code data.
out=Path(__file__).resolve().parent
plt.rcParams.update({"mathtext.fontset":"cm","font.family":"DejaVu Serif","font.size":11,
                    "axes.unicode_minus":False,"pdf.fonttype":42})
u=np.array([0.0,0.18])
w=np.array([np.sqrt(1-u[1]**2),0.0])
theta=np.deg2rad(22)
A=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
S=A@np.diag([0.69,0.90])@A.T
v=np.array([0.08,-0.41])
t=np.linspace(0,2*np.pi,550)
sphere=np.stack([np.cos(t),np.sin(t)])
fig,axes=plt.subplots(1,2,figsize=(7.1,2.25),constrained_layout=True)
def arrow(ax,a,b,style="-",color=".22",width=1.1):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="-|>",mutation_scale=9,lw=width,
                                linestyle=style,color=color,shrinkA=1.,shrinkB=1.5))
for ax,S0,v0 in zip(axes,[np.eye(2),S],[np.zeros(2),v]):
    curve=(S0@sphere).T+v0
    ax.plot(curve[:,0],curve[:,1],color=".68",lw=1)
    orig=np.zeros(2);mid=S0@u+v0; plus=S0@(u+w)+v0;minus=S0@(u-w)+v0
    ax.plot([minus[0],plus[0]],[minus[1],plus[1]],color=".4",lw=1.0)
    arrow(ax,mid,plus);ax.scatter(*mid,s=13,zorder=4,c=".12")
    ax.scatter(*orig,s=8,zorder=4,c=".38")
    ax.scatter([plus[0],minus[0]],[plus[1],minus[1]],s=15,c=".1",zorder=4)
    ax.set(aspect="equal",xlim=(-1.36,1.36),ylim=(-1.39,1.26));ax.axis("off")
left,right=axes
left.text(-1.04,.36,r"$x^-$");left.text(.94,.36,r"$x^+$");left.text(-.18,.36,r"$u$")
left.text(.43,.29,r"$w$");left.text(-.16,-.19,r"$0$")
right.plot([0,v[0]],[0,v[1]],ls="--",lw=.8,color=".42")
right.scatter(*v,s=9,c=".38");right.text(v[0]-.02,v[1]-.20,r"$v$")
right.text(-.1,.10,r"$0$"); right.text(.35,-.12,r"$R^{1/2}w$")
right.text(-.47,-.15,r"$u'$")
right.text(-.97,-.46,r"$Tx^-$");right.text(.80,-.50,r"$Tx^+$")
left.set_title("Before elimination",fontsize=10);right.set_title("After contraction and translation",fontsize=10)
fig.savefig(out/"figure-1.pdf",bbox_inches="tight",pad_inches=.05,metadata={"CreationDate":None,"ModDate":None})
fig.savefig(out/"figure-1.png",dpi=230,bbox_inches="tight",pad_inches=.05)
plt.close(fig)

