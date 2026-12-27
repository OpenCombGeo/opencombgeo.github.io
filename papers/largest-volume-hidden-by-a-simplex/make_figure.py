"""Draw the hidden polytope P_alpha and one translated shadow for n=3, v=1/3."""
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.spatial import ConvexHull
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42,'ps.fonttype':42})
here=Path(__file__).resolve().parent
N=4
v=1/3
alpha=(1-v)/8
r=2*alpha
c=alpha
s=(1+v)/2
tau=2*alpha
# Four central-simplex vertices and the three extreme endpoints on each outer slice.
X=[]
for j in range(N):
    y=np.zeros(N);y[j]=s;X.append(y+c)
for i in range(N):
    for j in range(N):
        if j==i:continue
        y=np.full(N,r);y[i]=-r;y[j]+=v;X.append(y+c)
X=np.array(X)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=float)
P=X@V
cam=np.array([2.,-3.,1.7]);cam/=np.linalg.norm(cam)
u=np.cross([0,0,1],cam);u/=np.linalg.norm(u)
w=np.cross(cam,u)
screen=np.vstack([u,w]).T
ink='#234a4d'
paper='#f2f1e8'
fig,(left,right)=plt.subplots(1,2,figsize=(6.3,2.38),gridspec_kw={'wspace':.32})
def polygon(ax,points,**kw):
    center=points.mean(axis=0)
    angle=np.arctan2(points[:,1]-center[1],points[:,0]-center[0])
    ax.fill(*points[np.argsort(angle)].T,**kw)
for k,floor in [(1,-alpha),(2,2*c)]:
    for inds in combinations(range(N),k):
        normal=-np.sum(V[list(inds)],axis=0);normal=normal/np.linalg.norm(normal)
        light=float(normal@cam)
        if light<=1e-8:continue
        points=P[np.isclose(X[:,list(inds)].sum(axis=1),floor)]@screen
        if k==1:base=np.array([.88,.75,.60])
        else:base=np.array([.59,.78,.76])
        shade=(1-.31*light)*np.array([.96,.97,.95])+.31*light*base if k==1 else (1-.76*light)*np.array([.89,.94,.91])+.76*light*base
        polygon(left,points,facecolor=shade,edgecolor=ink,linewidth=1.05,joinstyle='round')
left.set_title('Hidden polytope',fontsize=10,pad=2)
left.set_aspect('equal');left.axis('off');left.margins(.13)
# Along e_1-e_2 the quotient coordinates are x_3,x_4,x_1+x_2.
# Translate these by +alpha,+alpha,-2alpha. The target has its first two
# coordinates at most 1-tau; its third coordinate can still reach one.
A=np.array([-.57,0.]);B=np.array([.57,0.]);C=np.array([0.,.57*np.sqrt(3)])
Q=np.vstack([A,B,C])
W=np.array([[1-tau,tau,0],[1-tau,0,tau],[0,0,1],[0,1-tau,tau],[tau,1-tau,0]])
polygon(right,W@Q,facecolor=paper,edgecolor=ink,linewidth=1.5,zorder=1)
outline=np.vstack([A,B,C,A])
right.plot(*outline.T,lw=1.,c='#8a7562',ls=(0,(3,3)),zorder=2)
coords=np.column_stack([X[:,2]+alpha,X[:,3]+alpha,X[:,0]+X[:,1]-2*alpha]);pts=coords@Q
polygon(right,pts[ConvexHull(pts).vertices],facecolor='#9ec8c1',edgecolor=ink,linewidth=1.05,zorder=3)
right.set_title('One translated shadow',fontsize=10,pad=2)
right.set_aspect('equal');right.axis('off');right.margins(.13)
for ext in ('pdf','png'):fig.savefig(here/('figure-1.'+ext),bbox_inches='tight',pad_inches=.05,dpi=240)
