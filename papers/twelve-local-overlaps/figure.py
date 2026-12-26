import os
os.environ.setdefault("MPLCONFIGDIR","/tmp/ocg-e16-mpl")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from fractions import Fraction as F
import math
a=7*math.sqrt(15)/16
h=49/32
R=2*h
a2=F(735,256)
h2=F(2401,1024)
r2=4*h2
sites=[]
for j in range(-4,5):
 for i in range(-6,7):
  x=F(i)+F(j,2)
  d2=a2*x*x+h2*j*j
  sites.append((a*float(x),h*j,d2))
inside=[s for s in sites if s[2]<r2]
boundary=[s for s in sites if s[2]==r2]
assert len(inside)==11 and len(boundary)==2
fig,ax=plt.subplots(figsize=(6,4.7),layout="constrained")
ax.set(aspect="equal",xlim=(-4.4,4.4),ylim=(-4.1,4.1))
for y in [-h,0,h]:
 ax.axhline(y,lw=.5,color="#cbd5d3",zorder=0)
for x,y,d2 in sites:
 if abs(x)>4.4 or abs(y)>4.1:continue
 if d2>r2:ax.scatter(x,y,s=12,color="#c3ccca",zorder=2)
for i,(x,y,d2) in enumerate(inside):
 ax.scatter(x,y,s=31,color="#196a64",zorder=5)
 if abs(y)<.01 and abs(x)<1.9:ax.add_patch(Circle((x,y),1,fill=False,ls="--",lw=.8,edgecolor="#9ba8a5",zorder=1))
for x,y,d2 in boundary:ax.scatter(x,y,s=44,color="#b66a35",zorder=6)
ax.add_patch(Circle((0,0),R,fill=False,lw=1.6,edgecolor="#263b40"))
ax.plot([0,R],[0,0],lw=1,color="#263b40")
ax.text(R/2,.12,r'$2h$',fontsize=12,ha="center")
ax.text(.0,-3.52,'11 interior sites + 2 boundary sites',ha="center",fontsize=11,color="#263b40")
ax.axis('off')
from pathlib import Path
out=Path(__file__).resolve().parent
fig.savefig(out/'staggered-threshold.pdf',metadata={"CreationDate":None,"ModDate":None})
fig.savefig(out/'staggered-threshold.svg',metadata={"Date":None})
