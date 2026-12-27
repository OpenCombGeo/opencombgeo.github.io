"""Draw two actual four- and three-cut covers from the rational certificate; no numerical search."""
from pathlib import Path
from fractions import Fraction as F
import zipfile, json, sys, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p/'verification.zip'))
from geometry import pt,ori,darea
with zipfile.ZipFile(p/'verification.zip') as f: data=json.loads(f.read('exact-fullcollar.json'))

def hull(seq):
 s=sorted(set(map(tuple,seq)),key=lambda x:x[:2]);
 def half(q):
  out=[]
  for v in q:
   while len(out)>1 and ori(out[-2],out[-1],v)<=0:out.pop()
   out.append(v)
  return out
 return half(s)[:-1]+half(s[::-1])[:-1]

def geometric_entry(idx):
 slab,v,edges,colors,ix=data['tetra'][idx]; k=len(edges)
 a,p,u=(sum(map(F,c))/4 for c in zip(*v));w=[sum(map(F,c))/4 for c in zip(*(data['witnesses'][j] for j in ix))]
 tt=data['topology'][slab];vs=[pt(a,p,v)for v in tt];n=len(tt);cuts=[]
 for n0,e in enumerate(edges):
  v0=tt[e];v1=tt[(e+1)%n];(i,upper),=({(v0[1],v0[3]),(v0[2],v0[4])}&{(v1[1],v1[3]),(v1[2],v1[4])});x=[F(0)]*3;x[i]=upper*(1-a,1+a,1+a)[i];x[(i+1)%3]=w[9+n0];x[(i+2)%3]=p-sum(x);cuts.append(tuple(x))
 collect=[[]for _ in range(3)]
 for j,(e,c)in enumerate(zip(edges,colors)):
  end=edges[(j+1)%k]+(n if j+1==k else 0);collect[c]+=[cuts[j]]+[vs[i%n] for i in range(e+1,end+1)]+[cuts[(j+1)%k]]
 z=tuple(w[-3:]) if k==3 else None
 if z is not None:
  if any(ori(vs[i-1],vs[i],z)<=0 for i in range(n)):return None
  for part in collect:part.append(z)
 regs=list(map(hull,collect));A=darea(vs); rat=[darea(t)/A for t in regs]
 if sum(rat)!=1:return None  # The covering proof permits overlapping convex hulls; draw interior-disjoint examples.
 def uv(q):return float(q[0]-(q[1]+q[2])/2),math.sqrt(3)/2*float(q[1]-q[2])
 # Select representative interior examples with visible positive-area regions and distinct cuts.
 score=float(min(rat))*min(1-abs(float(a)-.27),1)
 if len(set(cuts))<k or len(vs)!=6:return None
 return score,vs,cuts,z,regs,uv

fig,axes=plt.subplots(1,2,figsize=(6.3,2.52)); palette=('#c4d7e3','#e9dcb6','#d2ddc7')
for j,k in enumerate((3,4)):
 candidates=[(entry[0],i,entry) for i,t in enumerate(data['tetra']) if len(t[2])==k and (entry:=geometric_entry(i)) is not None]
 _,idx,(_,vs,cuts,z,regs,uv)=max(candidates,key=lambda x:x[0]);ax=axes[j]
 for c,poly in enumerate(regs):
  pts=[uv(q) for q in poly];ax.add_patch(Polygon(pts,facecolor=palette[c],edgecolor='#414950',linewidth=1));cx,cy=[sum(q)/len(q)for q in zip(*pts)];ax.text(cx,cy,str(c+1),ha='center',va='center',fontsize=11)
 ax.add_patch(Polygon(list(map(uv,vs)),fill=False,edgecolor='#283239',linewidth=1.5))
 xs,ys=zip(*map(uv,cuts));ax.scatter(xs,ys,s=14,facecolor='white',edgecolor='#26333a',zorder=10,linewidth=.9)
 if z is not None:xx,yy=uv(z);ax.scatter([xx],[yy],s=17,c='#26333a',zorder=10)
 ax.autoscale();ax.margins(.13,.12);ax.set_aspect('equal');ax.axis('off');ax.set_title(('(a) Three cuts and a junction','(b) Four cuts and two chords')[j],fontsize=10)
 print('panel',j+1,'tetrahedron (zero-indexed)',idx)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.88,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Boundary partitions from two exact three-translate covers','Author':'Alexander Tolmachev','CreationDate':None,'ModDate':None});fig.savefig(p/'figure-1.png',dpi=180);plt.close(fig)
