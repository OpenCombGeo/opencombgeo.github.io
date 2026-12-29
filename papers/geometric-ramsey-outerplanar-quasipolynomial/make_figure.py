"""Draw two exact same-type transversals. No measured value enters the proof."""
from pathlib import Path
from itertools import combinations, product
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

D=Path(__file__).resolve().parent
clusters=[[[-5,-4],[1,-5],[5,1],[8,8],[0,1],[0,-1]],[[199,-6],[199,-14],[194,-16],[194,-2],[206,-2],[200,-18]],[[301,131],[305,124],[294,137],[308,137],[306,132],[296,125]],[[191,238],[184,243],[198,247],[184,239],[185,238],[198,239]],[[-13,174],[-11,180],[-12,185],[-6,188],[-17,182],[-16,178]],[[138,113],[134,102],[145,114],[142,99],[133,107],[147,106]]]
edges=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(1,5),(2,5),(3,5)]
def det(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
points=[p for V in clusters for p in V]
assert len(set(map(tuple,points)))==36
assert all(det(a,b,c) for a,b,c in combinations(points,3))
for i,j,k in combinations(range(6),3):
    sig=det(clusters[i][0],clusters[j][0],clusters[k][0])
    assert all(sig*det(a,b,c)>0 for a,b,c in product(clusters[i],clusters[j],clusters[k]))
for r in (0,5):
    P=[V[r] for V in clusters]
    for (i,j),(k,l) in combinations(edges,2):
        if len({i,j,k,l})==4:
            a,b,c,d=[P[h] for h in (i,j,k,l)]
            assert not(det(a,b,c)*det(a,b,d)<0 and det(c,d,a)*det(c,d,b)<0)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.linewidth':.6})
fig,axs=plt.subplots(1,2,figsize=(8.0,3.55))
ink='#233745'; light='#a8b7bf'; blue='#176b87'; rose='#b53b28'
offsets=[(-24,-15),(25,-15),(24,10),(0,26),(-27,10),(-4,-31)]
for ax,rep,ttl in zip(axs,(0,5),('First transversal','Second transversal')):
    P=[V[rep] for V in clusters]
    for a,b in edges:
        ax.plot([P[a][0],P[b][0]],[P[a][1],P[b][1]],color=blue,
            lw=1.45,zorder=1,solid_capstyle='round')
    for i,V in enumerate(clusters):
        ax.scatter([p[0] for p in V],[p[1] for p in V],s=13,color='white',
            edgecolors=light,lw=.9,zorder=3)
        ax.scatter([P[i][0]],[P[i][1]],s=37,color=rose,edgecolors='white',lw=.8,zorder=4)
        cx=sum(p[0] for p in V)/len(V);cy=sum(p[1] for p in V)/len(V)
        dx,dy=offsets[i]
        ax.text(cx+dx,cy+dy,r'$V_{'+str(i+1)+'}$',ha='center',va='center',color=ink)
    ax.set_title(ttl,fontsize=11,color=ink,pad=8)
    ax.set_xlim(-50,350);ax.set_ylim(-48,285);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.89,wspace=.065)
fig.savefig(D/'figure-1.pdf')
fig.savefig(D/'figure-1.png',dpi=180)
plt.close(fig)
