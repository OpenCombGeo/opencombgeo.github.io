"""Illustrate the exact d=4, n=8 construction in its two orthogonal planes.
The coordinates below are the symmetric p=2 realization from Lemma 4.
The drawing uses floating-point coordinates only for visualization.
"""
from pathlib import Path
from datetime import datetime, timezone
from math import pi, cos, sin, sqrt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parent
m = 5
delta = pi/m
theta = pi-delta
rho = 1/(2*cos(delta/2))
R = sqrt(1-rho*rho)
h = sqrt(R*R-0.25)
a = [(R, 0), (h, 0.5), (h, -0.5)]
z = [(rho*cos(j*theta), rho*sin(j*theta)) for j in range(m)]

fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.65), layout="constrained")
edge = "#287b72"
point = "#1c3440"
short = "#9c6d3c"
for ax, rad, title in zip(axes, (R, rho), (r"Anchor plane $A$", r"Circle plane $C$")):
    ax.add_patch(Circle((0,0), rad, fill=False, lw=1.1, ec="#b8c5cb", ls=":"))
    ax.plot([0], [0], marker="+", ms=5, color="#88969d")
    ax.set_title(title, fontsize=11, pad=5)
    ax.set_xlim(-0.99,1.10)
    ax.set_ylim(-0.98,0.98)
    ax.set_aspect("equal")
    ax.axis("off")

def line(ax, v, w, **kw):
    ax.plot([v[0],w[0]], [v[1],w[1]], **kw)

line(axes[0], a[1], a[2], color=edge, lw=2.2, zorder=2)
for i in (1,2):
    line(axes[0], a[0], a[i], color=short, lw=1.2, ls="--", zorder=2)
for i,(x,y) in enumerate(a):
    axes[0].plot(x,y,"o",color=point,ms=5,zorder=3)
    off = (5,0) if i==0 else (3,8 if i==1 else -12)
    axes[0].annotate(rf"$a_{i}$",(x,y),xytext=off,textcoords="offset points",ha="left",va="center",fontsize=10)
for j in range(m):
    line(axes[1],z[j],z[(j+1)%m],color=edge,lw=2.05,zorder=2)
for j,(x,y) in enumerate(z):
    axes[1].plot(x,y,"o",color=point,ms=5,zorder=3)
    axes[1].annotate(rf"$z_{j}$",(x,y),xytext=(12*x/rho,12*y/rho),textcoords="offset points",ha="center",va="center",fontsize=10)
axes[0].text(0.03,-0.77,r"$\|a_i\|=R$",ha="center",fontsize=10,color="#52656e")
axes[1].text(0.03,-0.77,r"$\|z_j\|=\rho$",ha="center",fontsize=10,color="#52656e")
legend = [
    Line2D([0],[0],color=edge,lw=2,label="Internal diameter edge"),
    Line2D([0],[0],color=short,lw=1.2,ls="--",label="Shorter anchor pair"),
]
fig.legend(handles=legend, loc="lower center", ncol=2, frameon=False,
           bbox_to_anchor=(0.5,0.005), fontsize=9)
stamp = datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/"figure-1.pdf",metadata={"CreationDate":stamp,"ModDate":stamp})
fig.savefig(root/"figure-1.png",dpi=180)
plt.close(fig)
