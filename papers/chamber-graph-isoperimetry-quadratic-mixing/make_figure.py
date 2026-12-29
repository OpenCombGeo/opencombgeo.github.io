"""Reproduce the two-dimensional schematic for the cone construction."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from fractions import Fraction
from itertools import combinations
s=[Fraction(51,100),Fraction(89,100),Fraction(114,100),Fraction(146,100)]
b=[Fraction(46,100),Fraction(18,100),Fraction(-42,100),Fraction(-152,100)]
points=[]
for i,j in combinations(range(4),2):
    x=(b[i]-b[j])/(s[j]-s[i])
    y=s[i]*x+b[i]
    assert x>0 and y>0
    points.append((x,y))
assert len(set(points))==6
xmax,ymax=5.1,5.1
fig,ax=plt.subplots(figsize=(6.3,4.0))
ax.set_aspect('equal')
ax.add_patch(Rectangle((0,0),xmax,ymax,facecolor='#e5f2ee',edgecolor='none'))
ax.axhline(0,color='#303030',linewidth=1.1,zorder=3)
ax.axvline(0,color='#303030',linewidth=1.1,zorder=3)
u=np.linspace(-.75,xmax,200)
for a,c in zip(s,b):
    ax.plot(u,float(a)*u+float(c),color='#527789',linewidth=1.4,zorder=2)
ax.scatter([float(x) for x,y in points],[float(y) for x,y in points],s=17,c='#151515',zorder=6)
# The open coordinate facets, separated at each internal-line intersection.
xs=sorted(float(-c/a) for a,c in zip(s,b) if c<0)
ys=sorted(float(c) for c in b if c>0)
for pos,which in [(xs,'x'),(ys,'y')]:
    cuts=[0]+pos+[xmax if which=='x' else ymax]
    for j,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        gap=min(.035,(hi-lo)/7)
        cc=['#ad642e','#db9d55'][j%2]
        ax.plot([lo+gap,hi-gap] if which=='x' else [0,0],[0,0] if which=='x' else [lo+gap,hi-gap],color=cc,linewidth=4.2,solid_capstyle='butt',zorder=4)
    if which=='x':ax.scatter(pos,[0]*len(pos),color='#994c20',s=18,zorder=7)
    else:ax.scatter([0]*len(pos),pos,color='#994c20',s=18,zorder=7)
ax.text(4.05,1.1,r'$K$',fontsize=17,color='#376d61')
ax.text(4.9,-.35,r'$x_1$',fontsize=10)
ax.text(-.5,4.88,r'$x_2$',fontsize=10)
ax.text(1.25,-.28,'open facet regions',color='#8c4a24',fontsize=8)
ax.set_xlim(-.72,xmax);ax.set_ylim(-.58,ymax)
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
p=Path(__file__).resolve().parent
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
