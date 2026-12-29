"""Draw the half-turn sweep and its two consecutive lists on the new circle."""
from pathlib import Path
from math import cos, sin, radians
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

folder = Path(__file__).resolve().parent
angles = [16, 41, 83, 111, 163, 232, 248, 323, 345]
events = sorted((t % 180, int(t >= 180), i) for i, t in enumerate(angles))
assert len(set(t for t, e, i in events)) == len(angles)
assert all((angles[i]-angles[i-1]) % 360 < 180 for i in range(len(angles)))
assert "".join(str(e) for t, e, i in events) == "001100101"
a = events[0][2]
b = next(i for t, e, i in events if e == 1)
assert a == 0 and b == 5

def polar(t, radius=1):
    return radius*cos(radians(t)), radius*sin(radians(t))

ink, teal, ochre, dim = "#1c3147", "#006b61", "#a0460a", "#526779"
plt.rcParams.update({"mathtext.fontset": "stix", "font.family": "DejaVu Sans",
                     "pdf.fonttype": 42, "font.size": 11})
fig = plt.figure(figsize=(8, 2.92))
ax = fig.add_axes([0, .01, .37, .98], aspect="equal")
ax.axis('off')
ax.set(xlim=(-1.36, 1.36), ylim=(-1.30, 1.30))
points = [polar(t) for t in angles]
ax.fill(*zip(*points), facecolor="#f4f8fa", edgecolor=ink, linewidth=1.2)
ax.plot(*zip(points[4], points[0]), color=dim, lw=1, dashes=(3,2))
for t, color in [(angles[a], teal), (angles[a]+180, ochre)]:
    ax.add_patch(FancyArrowPatch((0,0), polar(t,1.30), arrowstyle="-|>",
                                 mutation_scale=11, lw=1.55, color=color))
for i, t in enumerate(angles):
    color = teal if i == a else ochre if i == b else ink
    ax.scatter(*points[i], s=20, color=color, zorder=5)
    x,y = polar(t,1.134)
    if i == a:
        x,y = x-.025,y+.145
    ax.text(x, y, str(i), ha="center", va="center", fontsize=11, color=color)
ax.scatter(0,0,s=21,color=ink,zorder=6)
ax.text(.045,-.145,r"$P$",ha="center",va="center",fontsize=13,color=ink)
ax.add_patch(FancyArrowPatch(polar(16,.49),polar(79,.49),
                             connectionstyle="arc3,rad=.28",arrowstyle="-|>",
                             mutation_scale=10,color=dim,lw=1))

ax=fig.add_axes([.39,.06,.60,.86])
ax.axis("off")
ax.set(xlim=(-2.2,8.52), ylim=(-.6,4.2))
ax.text(-2.17,3.8,"Events in a half-turn",fontsize=12,weight="bold",color=ink)
for y, name in [(2.95,"Vertex"),(2.23,"Letter"),(.98,"First"),(.20,"Second")]:
    ax.text(-2.15,y,name,va="center",fontsize=10,color=dim)
ax.axhline(1.59,color="#b8c5cd",linewidth=.9)
for j,(_,e,i) in enumerate(events):
    color = (teal,ochre)[e]
    ax.text(j,2.95,str(i),ha="center",va="center",color=ink)
    ax.text(j,2.23,str(e),ha="center",va="center",weight="bold",color=color,
            bbox=dict(boxstyle="round,pad=.25",facecolor=("#e1f4ef","#fff0df")[e],
                      edgecolor="none"))
    for s, y in enumerate([.98,.20]):
        ax.text(j, y, "$"+("Z","Y")[e^s]+"_{"+str(i)+"}$",
                ha="center",va="center",fontsize=13,color=(teal,ochre)[e^s])
fig.savefig(folder/"figure-1.pdf", metadata={"CreationDate":None,"ModDate":None})
fig.savefig(folder/"figure-1.png", dpi=210)
