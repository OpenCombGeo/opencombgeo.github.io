"""Section of a two-centre suspension and projection of the three-centre example."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
from itertools import combinations
navy='#253b54';teal='#06786b';rust='#aa4325';grey='#8f9db0'
fig,(left,right)=plt.subplots(1,2,figsize=(8.8,3.8))
fig.subplots_adjust(left=.01,bottom=.02,top=.98,right=.99,wspace=.04)
for ax in (left,right):
    ax.set_aspect('equal')
    ax.axis('off')
def mark(ax,p,label,delta,color):
    ax.scatter(*p,s=28,color=color,zorder=5)
    ax.text(*(np.array(p)+delta),label,fontsize=13,color=color,va='center',ha='center')
a=1/np.sqrt(3)
left.plot([0,0],[-1.88,1.88],color=grey,ls='--',lw=1)
left.plot([-1,1],[0,0],color=navy,lw=1.5)
for u,ink in [(1,teal),(-1,rust)]:
    left.add_patch(Circle((0,u*a),2*a,edgecolor=ink,facecolor='none',lw=1.5))
    left.plot([0,1],[u*a,0],color=ink,lw=1)
    mark(left,[0,u*a],r'$x_+$' if u==1 else r'$x_-$',(-.22,.13*u),ink)
    mark(left,[u,0],r'$p$' if u==1 else r"$p'$",(.21*u,0),navy)
left.text(-.5,.12,'$1$',color=navy,ha='center',fontsize=12)
left.set(xlim=(-1.75,1.75),ylim=(-1.9,1.9))
ang=np.radians([16,136,256])
pts=np.c_[a*np.cos(ang),a*np.sin(ang),np.zeros(3)]
poles=np.array([[0,0,np.sqrt(2/3)],[0,0,-np.sqrt(2/3)]])
assert all(np.isclose(np.linalg.norm(x-y),1) for x,y in combinations(pts,2))
assert all(np.isclose(np.linalg.norm(x-y),1) for x in pts for y in poles)
def proj(p):
    x,y,z=p
    return np.array([x,.53*y+np.sqrt(1-.53**2)*z])
for p,q in combinations(pts,2):
    right.plot(*np.stack([proj(p),proj(q)]).T,color=navy,lw=1.5)
for u,v,ink in zip([1,-1],poles,[teal,rust]):
    for i,p in enumerate(pts):
        right.plot(*np.stack([proj(p),proj(v)]).T,color=ink,ls='--' if i!=2 and u==-1 else '-',lw=1.2)
    mark(right,proj(v),r'$z_+$' if u==1 else r'$z_-$',(0,u*.098),ink)
for p,label,delta in zip(pts,'ABC',[(.085,0),(-.085,0),(.079,-.027)]):
    mark(right,proj(p),'$'+label+'$',delta,navy)
right.set(xlim=(-.89,.89),ylim=(-.87,.87))
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
