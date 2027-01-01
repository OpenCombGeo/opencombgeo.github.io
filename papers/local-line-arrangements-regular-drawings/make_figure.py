"""One pentagonal face of D_9: whole drawing and similarity of a subdisk."""
import itertools, os
from pathlib import Path
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8,4))
fig.subplots_adjust(0,0,1,1)
ax.set(xlim=(-2.22,2.22),ylim=(-1.11,1.11),aspect='equal')
ax.axis('off')
left=np.array([-1.15,0.]);right=-left
c=np.array([.55,0]);r=.155
ang=(2*np.arange(9)-1)*np.pi/9
V=np.array([np.cos(ang),np.sin(ang)]).T
ink,sea,sun='#163A55','#02847E','#FFC058'
ax.add_patch(Circle(left,1,fill=False,ec='#a4b9c9',lw=.8))
ax.add_patch(Circle(right,1,fc='#f0f8f6',ec=sea,lw=1.6))
rows=[]
for i,j in itertools.combinations(range(9),2):
    a=(ang[i]+ang[j])/2
    u=np.array([np.cos(a),np.sin(a)])
    d=u@(V[i]-c)
    hit=abs(d)<r
    ax.plot(*(left+V[[i,j]]).T,c=ink if hit else '#8ba3b5',lw=1.35 if hit else .84,zorder=2 if hit else 1)
    if hit:
        rows.append((np.sign(d)*u,abs(d)/r))
        ends=right+u*d/r+np.outer([-1,1],np.array([-u[1],u[0]])*np.sqrt(1-(d/r)**2))
        ax.plot(*ends.T,c=ink,lw=2.1,zorder=4)
        ax.scatter(*ends.T,c=sea,s=34,zorder=5,edgecolor='white',linewidth=.75)
assert len(rows)==5
rows.sort(key=lambda t:np.arctan2(t[0][1],t[0][0]))
A,b=map(np.array,zip(*rows))
P=np.array([np.linalg.solve(A[[i-1,i]],b[[i-1,i]]) for i in range(5)])
assert np.linalg.norm(P,axis=1).max()<1 and (P@A.T<=b+1e-10).all()
for shift,scale in [(left+c,r),(right,1)]:
    ax.add_patch(Polygon(shift+scale*P,fc=sun,ec=ink,lw=1.3,zorder=3))
ax.add_patch(Circle(left+c,r,fill=False,ec=sea,lw=2,zorder=6))
ax.scatter(*(left+V).T,c=ink,s=26,zorder=7)
for sign in (-1,1):
    ax.plot([left[0]+c[0],right[0]],[sign*r,sign],ls=(0,(3,3)),c=sea,lw=.9,zorder=0)
for ext in ('png','pdf'): fig.savefig(out/('figure-1.'+ext),dpi=210,facecolor='white')
