"""Illustrate the unique axis cycle and a finite non-axis unit-chord path."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out=Path(__file__).resolve().parent
p=1.5
R=2**(-1/p)
def point(t):
    c=np.cos(t);s=np.sin(t)
    rr=R/(np.abs(c)**p+np.abs(s)**p)**(1/p)
    return np.stack((rr*c,rr*s),axis=-1)
def norm(z):
    return float(np.sum(np.abs(z)**p)**(1/p))
def step(t):
    lo,hi=t,t+np.pi
    x=point(t)
    for _ in range(65):
        mid=(lo+hi)/2
        if norm(point(mid)-x)<1:lo=mid
        else:hi=mid
    return (lo+hi)/2

fig,ax=plt.subplots(1,2,figsize=(7.0,3.0))
curve=point(np.linspace(0,2*np.pi,1000))
for a in ax:
    a.plot(curve[:,0],curve[:,1],color='#a8bbc6',lw=1.5)
    a.axhline(0,color='#d1dce0',lw=.8);a.axvline(0,color='#d1dce0',lw=.8)
    a.set_aspect('equal');a.set_xlim(-.77,.77);a.set_ylim(-.77,.77)
    a.set_xticks([]);a.set_yticks([])
    for s in a.spines.values():s.set_visible(False)
axes=point(np.linspace(0,2*np.pi,5))
ax[0].plot(axes[:,0],axes[:,1],ls='--',lw=1.6,color='#287a8a')
ax[0].scatter(axes[:-1,0],axes[:-1,1],s=46,c='#287a8a',edgecolor='white',zorder=3)
ax[0].set_title('The axis cycle',fontsize=12)
angles=[.39]
for _ in range(4):angles.append(step(angles[-1]))
path=point(np.array(angles))
assert all(abs(norm(a-b)-1)<1e-12 for a,b in zip(path,path[1:]))
ax[1].plot(path[:,0],path[:,1],lw=1.45,color='#b56b39',alpha=.9)
ax[1].scatter(path[:,0],path[:,1],s=45,c=np.arange(len(path)),cmap='viridis',edgecolor='white',zorder=3)
for j,(x,y) in enumerate(path):
    offset=(13,9) if j==0 else ((-13,-15) if j==4 else (7,7))
    ax[1].annotate(str(j+1),(x,y),xytext=offset,textcoords='offset points',fontsize=9,color='#23313b')
ax[1].set_title('Successive non-axis chords',fontsize=12)
fig.subplots_adjust(left=.03,right=.97,top=.85,bottom=.04,wspace=.10)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
