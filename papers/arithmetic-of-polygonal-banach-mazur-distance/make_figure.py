"""Regenerate the two-panel geometric illustration (the proof uses verify.py)."""
from pathlib import Path
from itertools import combinations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
K=np.array([(0,0),(9,-1),(15,7),(17,16),(4,16),(1,5)],float)
L=np.array([(0,0),(35,-5),(63,28),(72,63),(23,56),(6,21)],float)
f=np.array([[3657,1888,2485,13216],[60165,2240,-11407,15680]])/np.array([[60534],[274512]])
g=np.array([[-258,-6556,12933,52181],[5578,-297,-3015,252]])/np.array([[12674],[1449]])
U=np.array([f[0]-f[1],g[0]-g[1]])
B=np.vstack([np.linalg.solve(U[:,:2],-U[:,2:]),np.eye(2)])
lam=max(np.roots([6869922743665349368729.,-7878379989299328739152.,196679953590721833024.]))
def quad(z):
 T=B@z;return (f[0]@T)*(g[0]@T)-lam*np.linalg.det(T.reshape(2,2))
a,c=quad([1,0]),quad([0,1]);b=quad([1,1])-a-c
t=B@np.array([-b,2*a]); T=(t/(f[0]@t)).reshape(2,2);I=K@T.T
def fit(source,target):
 edges=np.roll(target,-1,axis=0)-target;N=np.column_stack([edges[:,1],-edges[:,0]])
 h=np.sum(N*target,axis=1)-np.max(N@source.T,axis=1)
 candidates=[np.linalg.solve(N[[i,j]],h[[i,j]]) for i,j in combinations(range(len(N)),2) if abs(np.linalg.det(N[[i,j]]))>1.e-6]
 return min(candidates,key=lambda u:np.max(N@u-h))
u=fit(I,L);v=-fit(L,lam*I);inner=I+u;outer=lam*I+v
def signedmax(source,target):
 edges=np.roll(target,-1,axis=0)-target;N=np.column_stack([edges[:,1],-edges[:,0]])
 return np.max(np.max(N@source.T,axis=1)-np.sum(N*target,axis=1))
if max(signedmax(inner,L),signedmax(L,outer))>1.e-6:raise RuntimeError('invalid illustrated sandwich')
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10})
fig,axs=plt.subplots(1,2,figsize=(8,2.85),gridspec_kw={'width_ratios':[1,1.35]})
ax=axs[0]; ax.plot([0,1.45],[0,0],c='#9ca5a5',lw=.8);ax.plot([0,0],[0,1.42],c='#9ca5a5',lw=.8)
for angle in (22,63):
 ang=np.deg2rad(angle);v=np.array([np.cos(ang),np.sin(ang)])
 ax.plot([0,v[0]],[0,v[1]],c='#365961',lw=1.6)
 ax.scatter(*v,s=18,c='#365961',zorder=4)
 ax.annotate('',xy=v+.43*v[::-1],xytext=v,arrowprops=dict(arrowstyle='->',color='#a54b30',linewidth=2,shrinkA=0,shrinkB=0))
ax.text(.07,1.29,'Contact rays and\nrequired normals',fontsize=9,va='top')
ax.set(xlim=(-.05,1.48),ylim=(-.06,1.45),aspect='equal');ax.axis('off')
ax=axs[1]
def poly(x,**kw):
 x=np.vstack([x,x[0]]);ax.plot(x[:,0],x[:,1],**kw)
ax.fill(inner[:,0],inner[:,1],color='#9fc8c3',alpha=.5)
poly(outer,c='#a54b30',lw=1.5,ls='--',label='outer copy')
poly(L,c='#35464b',lw=2,label='target')
poly(inner,c='#00635e',lw=1.35,label='inner copy')
ax.axis('equal');ax.axis('off');ax.legend(frameon=False,loc='center left',bbox_to_anchor=(.92,.5),fontsize=8,handlelength=1.5)
fig.subplots_adjust(left=.025,right=.84,bottom=.03,top=.98,wspace=.16)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
