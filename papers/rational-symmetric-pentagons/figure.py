"""Verify the displayed rational pentagon and draw its orthogonal projection."""
import math, os
from fractions import Fraction as Q
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
os.environ.setdefault('SOURCE_DATE_EPOCH','1798156800')
v=[(0,0,0),(-3,-2,3),(-5,1,6),(Q(-5,11),Q(20,11),Q(75,11)),(2,3,3)]
dot=lambda a,b:sum(c*d for c,d in zip(a,b))
sub=lambda a,b:tuple(i-j for i,j in zip(a,b))
dist=lambda a,b:dot(sub(a,b),sub(a,b))
assert len(set(v))==5 and all(dist(v[i],v[(i+1)%5])==22 for i in range(5))
assert dist(v[2],v[0])==dist(v[2],v[4])==62
w=v[4]; o=tuple(Q(i,2) for i in w); h=sub(v[2],o)
def reflect(a):return tuple(j+(11-dot(a,w))*Q(k,11) for j,k in zip(a,w))
assert [reflect(a) for a in v]==[v[i] for i in (4,3,2,1,0)]
points=[(dot(sub(a,o),w)/math.sqrt(dot(w,w)),dot(sub(a,o),h)/math.sqrt(dot(h,h))) for a in v]
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig=plt.figure(figsize=(5.4,1.98),layout=None)
ax=fig.add_axes((.01,.04,.48,.92));ax.set_aspect('equal');ax.axis('off')
a='#184d4a'; b='#777a87'; red='#ab643b'
ax.plot([0,0],[-.65,8.35],':',lw=1,color=b,zorder=1)
ax.fill([points[i][0] for i in (0,2,4)],[points[i][1] for i in (0,2,4)],color='#e9f2f0',zorder=0)
for i,j in [(0,2),(4,2)]:ax.plot([points[i][0],points[j][0]],[points[i][1],points[j][1]],ls='--',lw=1.1,color=red)
for i,xy in enumerate(points):
 x,y=xy;xx,yy=points[(i+1)%5];ax.plot([x,xx],[y,yy],color=a,lw=1.8,zorder=3)
 off=[(-.78,-.18),(-.98,.12),(.25,.55),(.24,.12),(.27,-.18)][i]
 ax.scatter([x],[y],s=13,color=a,zorder=5);ax.text(x+off[0],y+off[1],f'$x_{i}$',fontsize=9.6,va='center')
ax.set_xlim(-4.3,4.3);ax.set_ylim(-.75,8.6)
ax2=fig.add_axes((.51,.1,.47,.8));ax2.axis('off')
ax2.text(0,.95,'The rational example',weight='bold',size=10.4,color=a)
lines=[r'$x_0=(0,0,0)$',r'$x_1=(-3,-2,3)$',r'$x_2=(-5,1,6)$',r'$x_3=(-5,20,75)/11$',r'$x_4=(2,3,3)$']
for i,t in enumerate(lines):ax2.text(0,.73-i*.16,t,size=9.4)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A symmetric rational pentagon of squared side 22','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=215,metadata={'Title':'A symmetric rational pentagon of squared side 22'})

