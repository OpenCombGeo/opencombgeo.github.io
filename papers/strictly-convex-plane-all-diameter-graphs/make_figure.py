from pathlib import Path
import math,datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(1,2,figsize=(8.5,2.55),gridspec_kw={'width_ratios':[1.45,1]})
blue='#175e84'; gray='#71777d'; green='#59945f'; orange='#a9552c'
def edge(a,P,Q,col=gray,lw=1.35,ls='-'):
 a.plot([P[0],Q[0]],[P[1],Q[1]],color=col,lw=lw,ls=ls,zorder=1)
def dot(a,P,col=blue,s=26):a.scatter(*P,c=col,s=s,zorder=2,edgecolors='white',linewidths=.5)
A=ax[0]; pts=[(x,0) for x in range(5)]
for P,Q in zip(pts,pts[1:]):edge(A,P,Q,blue,1.8)
edge(A,(-.7,0),pts[0],blue,1.5,'--');edge(A,pts[-1],(4.7,0),blue,1.5,'--')
for j,P in enumerate(pts):
 dot(A,P)
 for dx,dy in [(-.22,.65),(.25,.55)] if j!=2 else [(-.23,-.55),(.24,.58),(.04,.9)]:
  Q=(P[0]+dx,P[1]+dy);edge(A,P,Q,gray);dot(A,Q,green,21)
A.text(2,-.92,'one spine with private leaves',ha='center',fontsize=10,color='#303030')
# isolated edges to demonstrate separate components
for x in [0.15,3.8]:
 P=(x,-.55);Q=(x+.4,-.55);edge(A,P,Q,orange);dot(A,P,orange,20);dot(A,Q,orange,20)
A.set_xlim(-.8,4.8);A.set_ylim(-1.15,1.12);A.set_title('Acyclic case',fontsize=12,fontweight='semibold',pad=6)
A=ax[1];pts=[(math.cos(math.pi/2+2*math.pi*i/5),math.sin(math.pi/2+2*math.pi*i/5)) for i in range(5)]
for i in range(5):edge(A,pts[i],pts[(i+1)%5],blue,1.8)
for i,P in enumerate(pts):
 dot(A,P)
 for s in (-.11,.11) if i in (0,2) else (0,):
  angle=math.pi/2+2*math.pi*i/5+s;Q=(1.42*math.cos(angle),1.42*math.sin(angle));edge(A,P,Q,gray);dot(A,Q,green,21)
A.set_aspect('equal');A.set_xlim(-1.62,1.62);A.set_ylim(-1.53,1.55);A.set_title('Odd-cycle case',fontsize=12,fontweight='semibold',pad=6)
for A in ax:A.axis('off')
fig.tight_layout(pad=.5)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
