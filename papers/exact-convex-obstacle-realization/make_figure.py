from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(7.1, 2.45))
ax.set_aspect('equal')
ax.axis('off')
gray='#9ca5a7'
teal='#17645f'
dark='#263236'
# Schematic dual graph: each forest tree has one root only.
P = {'r1':(1.35,1.20),'a':(.70,1.98),'b':(1.98,2.06),'c':(1.10,2.72),
     'r2':(4.40,1.19),'d':(3.43,2.10),'e':(4.85,2.04),'f':(4.10,2.74),'g':(5.45,2.63)}
chosen=[('r1','a'),('r1','b'),('a','c'),('r2','d'),('r2','e'),('d','f'),('e','g')]
unused=[('a','b'),('b','d'),('c','f'),('e','f')]
for u,w in unused:
    x,y=P[u];xx,yy=P[w]
    ax.plot([x,xx],[y,yy],color=gray,lw=1.1,ls=(0,(2,3)),zorder=1)
for u,w in chosen:
    x,y=P[u];xx,yy=P[w]
    ax.plot([x,xx],[y,yy],color=teal,lw=2.1,zorder=2)
for k,(x,y) in P.items():
    root=k.startswith('r')
    ax.add_patch(Circle((x,y),.16 if root else .12,fc='#dcefed' if root else 'white',ec=teal,lw=1.4,zorder=4))
    if root: ax.text(x,y+.28,'root',ha='center',va='bottom',fontsize=9,color=dark)
# graph attachment. Palette teal forest / dark blue graph.
graph='#354f78'
ax.plot([.30,1.05,2.05,3.00,4.40,5.68],[.46,.46,.46,.72,.44,.74],color=graph,lw=3.0,zorder=2,solid_capstyle='round')
ax.plot([1.05,1.85],[.46,.46],color=graph,lw=5,solid_capstyle='round',zorder=4)
ax.plot([1.35,1.45],[1.04,.46],color=graph,lw=1.3,solid_capstyle='round',zorder=2)
ax.plot([4.4,4.4],[1.03,.44],color=graph,lw=1.3,solid_capstyle='round',zorder=2)
ax.plot([4.40],[.44],marker='o',ms=6,color=graph,zorder=5)
ax.text(1.45,.19,'edge attachment',color=dark,fontsize=9,ha='center')
ax.text(4.4,.15,'vertex attachment',color=dark,fontsize=9,ha='center')
ax.text(2.98,.43,r'$\Gamma$',ha='center',va='top',color=graph,fontsize=13)
# legend right
ax.plot([6.04,6.42],[2.46,2.46],color=teal,lw=2.1)
ax.text(6.52,2.46,'open face',va='center',fontsize=9,color=dark)
ax.plot([6.04,6.42],[2.01,2.01],color=gray,lw=1.1,ls=(0,(2,3)))
ax.text(6.52,2.01,'retained face',va='center',fontsize=9,color=dark)
ax.add_patch(Circle((6.23,1.55),.12,fc='white',ec=teal,lw=1.4))
ax.text(6.52,1.55,'tetrahedron',va='center',fontsize=9,color=dark)
ax.set_xlim(0,7.85)
ax.set_ylim(-.02,2.98)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'Matplotlib','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'Matplotlib'})
plt.close(fig)
