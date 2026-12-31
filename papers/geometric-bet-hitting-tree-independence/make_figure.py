"""Illustration of the tree-decomposition cut; no computational proof data."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from pathlib import Path

pos = {
 "z1":(0,0), "z2":(3,0), "z3":(6,0),
 "a":(1.0,0), "b":(2.0,0), "c":(4.0,0), "d":(5.0,0),
 "e":(-.7,1.15), "f":(-1.35,2.1), "g":(.25,2.05),
 "h":(0,-1.15), "i":(-.7,-2.05),
 "j":(3,1.15), "k":(2.3,2.05), "l":(3.75,2.05),
 "m":(3,-1.3), "n":(3.7,-2.15),
 "o":(6.7,1.15), "p":(7.4,2.05),
 "q":(6.5,-1.15), "r":(7.15,-2.0)}
edges=[("z1","a"),("a","b"),("b","z2"),("z2","c"),("c","d"),("d","z3"),
 ("z1","e"),("e","f"),("e","g"),("z1","h"),("h","i"),
 ("z2","j"),("j","k"),("j","l"),("z2","m"),("m","n"),
 ("z3","o"),("o","p"),("z3","q"),("q","r")]
fig,ax=plt.subplots(figsize=(8,4.6))
groups=[(["a","b"],"#9bbbdc"),(["c","d"],"#9bbbdc"),
 (["e","f","g"],"#b5d7b0"),(["h","i"],"#b5d7b0"),
 (["j","k","l"],"#b5d7b0"),(["m","n"],"#b5d7b0"),
 (["o","p"],"#b5d7b0"),(["q","r"],"#b5d7b0")]
for nodes,col in groups:
 xs=[pos[s][0] for s in nodes];ys=[pos[s][1] for s in nodes]
 ax.add_patch(FancyBboxPatch((min(xs)-.21,min(ys)-.23),max(xs)-min(xs)+.42,max(ys)-min(ys)+.46,
  boxstyle="round,pad=0.07,rounding_size=0.24",facecolor=col,edgecolor="none",alpha=.32,zorder=0))
for u,v in edges:
 line,=ax.plot([pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color="#596472",lw=1.5,zorder=1)
for node,(x,y) in pos.items():
 cut=node.startswith("z")
 ax.add_patch(Circle((x,y),.16 if cut else .11,facecolor="#b9403f" if cut else "#fbfdff",
   edgecolor="#80312f" if cut else "#435a68",lw=1.2,zorder=2))
 if cut: ax.text(x+(.24 if node=="z2" else 0),y+.28,node.replace("z","z"),ha="center",va="bottom",fontsize=9,color="#80312f")
ax.text(3,2.63,"Cut nodes and component boundaries",fontsize=15,ha="center",fontweight="semibold")
ax.text(3,-2.67,"One-boundary components: green   •   Two-boundary components: blue",ha="center",fontsize=10,color="#39424e")
ax.set_aspect("equal");ax.set_xlim(-1.8,7.85);ax.set_ylim(-2.95,2.95);ax.axis("off")
fig.tight_layout(pad=.4)
fig.savefig(Path("figure-1.png"),dpi=180,bbox_inches="tight",facecolor="white",metadata={"Software":"OpenCombGeo"})
plt.close(fig)
