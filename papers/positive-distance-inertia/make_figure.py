from pathlib import Path
from itertools import product
from collections import deque
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parent
(base/'figures').mkdir(exist_ok=True)
edges=[(0,5),(5,2),(2,6),(6,1),(0,3),(3,1),(0,4),(4,1)]
weights=[1,1,-2,-1,-1,1,1]
def distances(E,N):
    adj=[[] for _ in range(N)]
    for a,b in E:
        adj[a].append(b)
        adj[b].append(a)
    out=[]
    for a in range(N):
        d=[None]*N
        d[a]=0
        q=deque([a])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if d[v] is None:
                    d[v]=d[u]+1
                    q.append(v)
        assert None not in d
        out.append(d)
    return out
D=distances(edges,7)
assert [sum(D[i][j]*weights[j] for j in range(7)) for i in range(7)]==[0,0,0,-2,-2,0,0]
G=[]
for i in range(3):
    G += [(8*i+a,8*i+b) for a,b in edges]
    G += [(8*i+6,8*i+7),(8*i+7,8*((i+1)%3)+5)]
DD=distances(G,24)
for i,j,a,b in product(range(3),range(3),range(7),range(7)):
    k=(j-i)%3
    dist=D[a][b] if i==j else (D[a][6]+4*k-2+D[5][b] if k<3-k else D[a][5]+4*(3-k)-2+D[6][b])
    assert DD[8*i+a][8*j+b]==dist
Ws=[]
for i in range(3):
    w=[0]*24
    w[8*i:8*i+7]=weights
    Ws.append(w)
z=[0]*24
z[5]=z[6]=1
Ws.append(z)
for i,x in enumerate(Ws):
    for j,y in enumerate(Ws):
        assert sum(x[a]*DD[a][b]*y[b] for a,b in product(range(24),repeat=2))==(4 if i==j else 0)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
fig=plt.figure(figsize=(7.1,3.8))
gs=fig.add_gridspec(1,3,width_ratios=[1,1.05,1.45],wspace=.1)
axes=[fig.add_subplot(gs[0,i]) for i in range(3)]
for ax in axes:
    ax.axis('off')
    ax.set_aspect('equal')
def edge(ax, p,q, col='#64748b',lw=1.5):
    ax.plot([p[0],q[0]],[p[1],q[1]],color=col,lw=lw,zorder=1,solid_capstyle='round')
def pt(ax,p,fc='white',ec='#334155',size=38):
    ax.scatter(*p,s=size,facecolor=fc,edgecolor=ec,linewidth=1,zorder=3)
# (a) wedge of two K_{2,3}.
ax=axes[0]
o=(0,0)
for sign in [1,-1]:
    a=(1.68*sign,0)
    bs=[(.84*sign,y) for y in [-.95,0,.95]]
    for b in bs:
        edge(ax,o,b)
        edge(ax,b,a)
        pt(ax,b)
    pt(ax,a)
pt(ax,o,fc='#00575b',ec='#00575b',size=55)
ax.set_xlim(-2.0,2.0)
ax.set_ylim(-1.5,1.5)
ax.set_title('(a)',loc='center',pad=10)
# (b) bead and the positive direction w, ports outlined.
ax=axes[1]
P={0:(0,1.65),1:(2.3,1.65),2:(1.15,0),3:(1.15,2.3),4:(1.15,1.05),5:(0,0),6:(2.3,0)}
for a,b in edges:
    edge(ax,P[a],P[b])
for a,p in P.items():
    fc='#e6f4f2' if weights[a]>0 else '#fbebdd'
    pt(ax,p,fc=fc,ec='#00575b' if weights[a]>0 else '#a14f21',size=270)
    ax.text(*p,str(weights[a]).replace('-','−'),ha='center',va='center',fontsize=9,zorder=5)
ax.text(-.22,-.37,'$s$',ha='center',va='center')
ax.text(2.52,-.37,'$t$',ha='center',va='center')
ax.set_xlim(-.48,2.78)
ax.set_ylim(-.6,2.75)
ax.set_title('(b)',loc='center',pad=10)
# (c) all three beads on sides of an oriented triangle; connector middle vertices at corners.
ax=axes[2]
R=2.45
corners=[(R*math.cos(math.pi/2-2*math.pi*i/3),R*math.sin(math.pi/2-2*math.pi*i/3)) for i in range(3)]
for i in range(3):
    a=corners[i]
    b=corners[(i+1)%3]
    vx=b[0]-a[0]
    vy=b[1]-a[1]
    L=math.hypot(vx,vy)
    ex=(vx/L,vy/L)
    # The left normal points outwards along the clockwise triangle.
    ey=(-ex[1],ex[0])
    def local(x,y):
        return (a[0]+x*vx+y*ey[0],a[1]+x*vy+y*ey[1])
    pp={5:local(.17,0),2:local(.5,0),6:local(.83,0),
        0:local(.17,.95),1:local(.83,.95),3:local(.5,1.52),4:local(.5,.46)}
    for u,v in edges: edge(ax,pp[u],pp[v],lw=1.1)
    edge(ax,a,pp[5],col='#00575b',lw=1.8)
    edge(ax,pp[6],b,col='#00575b',lw=1.8)
    for u,p in pp.items(): pt(ax,p,fc='#e6f4f2' if u in (5,6) else 'white',size=20)
for p in corners: pt(ax,p,fc='#00575b',ec='#00575b',size=24)
ax.set_xlim(-3.9,3.9)
ax.set_ylim(-3.55,3.35)
ax.set_title('(c)',loc='center',pad=10)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02)
fig.savefig(base/'figures'/'distance-inertia.pdf',bbox_inches='tight',
    metadata={'Creator':'OpenCombGeo figure generator','CreationDate':None,'ModDate':None})
fig.savefig(base/'figure-1.png',dpi=180,bbox_inches='tight',
    metadata={'Software':'OpenCombGeo figure generator'})
plt.close(fig)
