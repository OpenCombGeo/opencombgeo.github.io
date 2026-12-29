"""Reproduce the two angular configurations in Figure 1."""
from math import cos, sin, radians, atan2, degrees
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc

path = Path(__file__).resolve().parent
ink = "#142e45"
teal = "#007168"
ochre = "#aa4d19"
slate = "#667b8a"
plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "DejaVu Sans",
                     "pdf.fonttype": 42, "font.size": 11})
fig, axes = plt.subplots(1,2,figsize=(8, 3.2))
fig.subplots_adjust(left=.01,right=.99,top=.86,bottom=.02,wspace=.02)
for ax in axes:
    ax.set_aspect("equal")
    ax.axis("off")


def ray(alpha, r=1):
    return r*cos(radians(alpha)), r*sin(radians(alpha))


def line(ax, x, y, color, style="-", lw=1.6):
    ax.plot(*zip(x,y), color=color, linestyle=style, linewidth=lw, zorder=1)


def point(ax, p, color, label, dx, dy):
    ax.scatter(*p,s=22,color=color,zorder=3)
    ax.text(p[0]+dx,p[1]+dy,label,color=color,va="center",ha="center",fontsize=14)


def arc(ax, p, radius, a, b, color):
    ax.add_patch(Arc(p,radius*2,radius*2,theta1=a,theta2=b,color=color,linewidth=1.3))


ax=axes[0]
ax.set(xlim=(-1.5,1.45),ylim=(-1.22,1.30))
ax.set_title("Incoming foster child",fontsize=11.5,color=ink,weight="bold")
v=(0,0)
for i,angle in enumerate([25,115,205,295]):
    c=ochre if i==3 else ink
    p=ray(angle)
    line(ax,v,p,c)
    point(ax,p,c,"$f$" if i==3 else str(i+1),*ray(angle,.15))
point(ax,v,ink,"$v$",-.14,.13)
line(ax,v,(0,-1.06),slate,"--",1.3)
ax.text(-.06,-1.06,"$p(v)$",ha="right",va="center",color=slate,fontsize=13)
arc(ax,v,.50,270,295,ochre)
ax.annotate(r"$25^\circ$",xy=ray(282.5,.51),xytext=(-.53,-.75),color=ochre,
            arrowprops=dict(arrowstyle="-",color=ochre,lw=.9),fontsize=12)
ax=axes[1]
ax.set(xlim=(-.48,2.24),ylim=(-.37,2.05))
ax.set_title("Transfer to a biological child",fontsize=11.5,color=ink,weight="bold")
a,b=(1.49,0),(0,1.70)
line(ax,v,a,ink)
line(ax,v,b,ochre,"--")
line(ax,a,b,teal)
point(ax,v,ink,"$v$",-.13,-.09)
point(ax,a,teal,"$i$",.12,-.03)
point(ax,b,ink,"$j$",-.085,.13)
ax.text(.73,-.17,"retained",color=ink,fontsize=10,ha="center")
ax.text(-.16,.83,"removed",rotation=90,color=ochre,fontsize=10,va="center")
ax.text(.90,1.03,"new edge",rotation=-48,color=teal,fontsize=10,ha="center",va="center")
alpha = degrees(atan2(b[1],a[0]))
assert alpha > 42 and a[0] < b[1]
arc(ax,a,.45,180-alpha,180,teal)
ax.text(.75,.29,r"$\alpha$",color=teal,fontsize=14)
arc(ax,v,.28,0,90,ink)
ax.text(.31,.24,r"$90^\circ$",fontsize=12,color=ink)
fig.savefig(path/"figure-1.pdf",metadata={"CreationDate":None,"ModDate":None})
fig.savefig(path/"figure-1.png",dpi=220)
