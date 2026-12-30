"""Illustrate the exact recursive construction numerically; not a proof."""
from pathlib import Path
from datetime import datetime,timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
L,m=5,1
th=math.pi-math.pi/L;c=math.cos(math.pi/L);A=2+2*c
r=[1/math.sqrt(A)];z=[0.]
def Z(x):return .5*math.sqrt(max(0,1-A*x*x))
for j in range(1,m+1):
 b=r[-1];zb=z[-1]
 lo,hi=0.,b
 for _ in range(80):
  x=(lo+hi)/2
  y=c*(x-b)**2+(Z(x)-zb)**2-2*(1-c)*x*b
  if y>0:lo=x
  else:hi=x
 r.append((lo+hi)/2);z.append(Z(r[-1]))
def label(x,t):
 if t<0:return ((x+L)%(2*L),-t)
 return (x%(L if t==0 else 2*L),t)
points={}
for j in range(m+1):
 for x in range(L if j==0 else 2*L):
  a=th*x+math.pi*j
  points[(x,j)]=(r[j]*math.cos(a),r[j]*math.sin(a),(-1)**(x+j)*z[j] if j else 0)
points['a']=(0,0,(-1)**m*(z[m]-math.sqrt(1-r[m]**2)))
edges=set()
for t in range(-m,m+1):
 for x in range(2*L):
  v=label(x,t)
  w=label(x+1,t)
  if v!=w:edges.add(frozenset((v,w)))
  if t<m:
   w=label(x,t+1)
   if v!=w:edges.add(frozenset((v,w)))
for x in range(0,2*L,2):edges.add(frozenset(('a',label(x,m))))
fig=plt.figure(figsize=(6,4.0));ax=fig.add_subplot(111,projection='3d')
for pair in sorted(edges,key=lambda v:repr(sorted(map(str,v)))):
 v,w=sorted(pair,key=str);a,b=points[v],points[w]
 ax.plot([a[0],b[0]],[a[1],b[1]],[a[2],b[2]],color='#576b7a',lw=1.2,alpha=.82)
colors=['#19765b','#D58537','#46699a']
for j in range(m+1):
 v=[t for k,t in points.items() if isinstance(k,tuple) and k[1]==j]
 ax.scatter(*zip(*v),color=colors[j],s=36,depthshade=False,edgecolors='white',linewidths=.35,label=f'Depth {j}')
ax.scatter(*points['a'],color='#a83040',s=58,depthshade=False,edgecolors='white',label='Apex')
ax.set_box_aspect((1,1,1),zoom=1.35);ax.view_init(elev=12,azim=24);ax.set_axis_off()
ax.legend(loc='upper left',frameon=False,fontsize=9)
fig.subplots_adjust(left=.02,right=.98,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
