#!/usr/bin/env python3
"""One discrete chain and an exact four-segment zonotope, drawn orthographically."""
from pathlib import Path
from itertools import combinations, product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
out=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"pdf.fonttype":42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(6.75,2.38))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.81,wspace=.10)
ink="#253a38"; teal="#18746e"; light="#a7ccc5"; gray="#c4d2cc"
ax.set_title("(a) Three successive footprints",fontsize=9.6)
bx.set_title("(b) An oblique cube projection",fontsize=9.6)
for a in (ax,bx):a.set_aspect("equal");a.axis("off")
bases=[(0,0),(1,0),(2,1)]
colors=['#e6eeea','#d6e8df','#f4e3bf']
for (x,y),c in zip(bases,colors):
 ax.add_patch(Rectangle((x,y),1,1,facecolor=c,edgecolor=ink,lw=.8))
pts=sorted({(x+i,y+j) for x,y in bases for i,j in product((0,1), repeat=2)})
for x,y in pts:
 mult=sum(int(x-p in (0,1) and y-q in (0,1)) for p,q in bases)
 ax.scatter(x,y,s=24 if mult==1 else 40,facecolor="white" if mult==1 else teal,edgecolor=ink if mult==1 else teal,linewidth=.9,zorder=3)
for (x,y),t in zip(bases,['4 new','+2','+3']):
 ax.text(x+.5,y+.5,t,ha='center',va='center',fontsize=8,color=ink)
ax.set(xlim=(-.28,3.28),ylim=(-.37,2.25))
ax.text(1.5,-.29,'Filled dots belong to two footprints.',fontsize=7.9,ha='center',va='top',color=ink)
g=np.array([[1,0,0],[0,1,0],[0,0,1],[-.5,-.5,-.5]],float)
view=np.array([3,-2.1,2.4]);view/=np.linalg.norm(view)
u=np.cross([0,0,1],view);u/=np.linalg.norm(u)
v=np.cross(view,u)
faces=[]
for i,j in combinations(range(4),2):
 n=np.cross(g[i],g[j]);n/=np.linalg.norm(n)
 for sg in (-1,1):
  N=sg*n
  if N@view<=0:continue
  ctr=sum((np.sign(N@g[k])*g[k]/2 for k in range(4) if k not in (i,j)),np.zeros(3))
  vertices=np.array([ctr+(a*g[i]+b*g[j])/2 for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]])
  coords=np.column_stack([vertices@u,vertices@v])
  shade=np.array([.73,.85,.82])*(.83+.18*(N@view))
  faces.append((ctr@view,coords,shade))
for _,coords,col in sorted(faces,key=lambda f:f[0]):
 bx.add_patch(Polygon(coords,closed=True,facecolor=col,edgecolor=ink,linewidth=.85))
allp=np.concatenate([f[1] for f in faces]);lo=allp.min(axis=0);hi=allp.max(axis=0)
bx.set(xlim=(lo[0]-.18,hi[0]+.18),ylim=(lo[1]-.22,hi[1]+.05))
bx.text((lo[0]+hi[0])/2,lo[1]-.13,r'Kernel direction $(1,1,1,2)$',fontsize=8.3,ha='center',va='top',color=ink)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'Discrete footprints and a four-zone tile','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=225,facecolor='white')
