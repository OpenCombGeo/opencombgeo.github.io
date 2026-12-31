from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "pdf.fonttype": 42,
    "axes.unicode_minus": False,
})
fig = plt.figure(figsize=(8.6, 3.8))
ax = fig.add_subplot(121, projection="3d")
profile = [(2, 0), (3, 1), (4, -1)]
theta = 2*np.pi*np.arange(3)/3
P = np.array([[(r*np.cos(t), r*np.sin(t), z) for t in theta]
              for r,z in profile])
faces = []
colors = []
palette = ["#6e9a98", "#afbdbd", "#d4c7a6"]
for i in range(3):
    for j in range(3):
        faces.append([P[i,j], P[i,(j+1)%3],
                      P[(i+1)%3,(j+1)%3], P[(i+1)%3,j]])
        colors.append(palette[i])
mesh = Poly3DCollection(faces, facecolors=colors, edgecolors="#385459",
                        linewidths=1.1, alpha=0.72)
ax.add_collection3d(mesh)
ax.scatter(*P.reshape(-1,3).T, color="#244b4b", s=14, depthshade=False)
ax.set_xlim(-4.4,4.4); ax.set_ylim(-4.4,4.4); ax.set_zlim(-1.35,1.35)
ax.set_box_aspect((1,1,.35),zoom=1.28)
ax.view_init(elev=63,azim=-76)
ax.set_axis_off()
ax.set_title(r"(a) The embedded $3\times3$ base", pad=6, fontsize=11)

bx = fig.add_subplot(122)
A=np.array([0.,0.]); B=np.array([3.,0.])
C=np.array([2.70,2.02]); D=np.array([.38,2.38])
u=.37; v=.66
E=(1-u)*A+u*D; F=(1-v)*B+v*C
bx.add_patch(Polygon([A,B,F,E],closed=True,facecolor="#b7cdca",
                     edgecolor="#385459",lw=1.35))
bx.add_patch(Polygon([E,F,C,D],closed=True,facecolor="#e5d7b8",
                     edgecolor="#385459",lw=1.35))
bx.plot([E[0],F[0]],[E[1],F[1]],color="#b6532a",lw=2.2)
for label,pt,offset,ha in [
    ("A",A,(-.13,-.09),"right"),("B",B,(.12,-.09),"left"),
    ("C",C,(.12,.10),"left"),("D",D,(-.1,.10),"right"),
    ("E",E,(-.12,0),"right"),("F",F,(.12,0),"left")]:
    bx.scatter(*pt,color="#244b4b",s=20,zorder=3)
    bx.text(*(pt+np.array(offset)),label,ha=ha,va="center",fontsize=11)
bx.text(*np.mean([A,B,F,E],axis=0),r"$ABFE$",ha="center",va="center",
        color="#274a49",fontsize=10)
bx.text(*np.mean([E,F,C,D],axis=0),r"$EFCD$",ha="center",va="center",
        color="#5b4b2d",fontsize=10)
# Numerical u,v are illustrative only; not a certified choice for entire strip.
bx.text(.04,-.32,r"$E=(1-u)A+uD,\quad F=(1-v)B+vC$",fontsize=9)
bx.set_xlim(-.48,3.55); bx.set_ylim(-.48,2.65)
bx.set_aspect("equal"); bx.set_axis_off()
bx.set_title("(b) Temporary subdivision of one face",fontsize=11,pad=6)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.02)
fig.savefig(ROOT/"figure-1.png",dpi=220,bbox_inches="tight",
            metadata={"Software":"OpenCombGeo diagram script"})
plt.close(fig)
