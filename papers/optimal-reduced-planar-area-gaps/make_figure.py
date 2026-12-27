"""Reproduce the two example boundaries from the analytic support functions."""
from math import *
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

def function(t, eta=None):
    T=tan(t)
    if eta is None:
        A=t
        s=acos(cos(2*t)/cos(t))
        a=(cos(s-t)-1)/sin(t)
        starts=[0,t,s,pi/2]
    else:
        A=2*t+eta
        s=acos(cos(A)-T*(sin(A)-sin(eta)))
        a=(cos(s-A)-1+T*sin(2*t))/sin(A)
        starts=[0,eta,A,s,pi/2]
    def support(theta):
        # Reduce to theta in the positive quarter-circle. Width is even and
        # pi-periodic; g is odd and pi-antiperiodic.
        k=floor((theta+pi/2)/pi)
        x=theta-k*pi
        y=abs(x)
        sg=(-1.)**k * (1 if x>=0 else -1)
        sx=1 if x>=0 else -1
        if eta is None:
            inside=y<t
            phi=y
        else:
            inside=eta<y<A
            phi=y-eta-t
        w=cos(phi)/cos(t) if inside else 1.
        dw=-sin(phi)/cos(t) if inside else 0.
        if eta is None and y<t or eta is not None and y<eta:
            g=a*sin(y);dg=a*cos(y);r=0.
        elif eta is not None and y<A:
            g=a*sin(y)-T*sin(y-eta);dg=a*cos(y)-T*cos(y-eta);r=0.
        elif y<s:
            g=cos(s-y)-1;dg=sin(s-y);r=-1.
        else:
            g=dg=r=0.
        h=(w+sg*g)/2.
        dh=sx*(dw+sg*dg)/2.
        rho=0. if inside else (1.+sg*r)/2.
        return np.array([h*cos(theta)-dh*sin(theta),h*sin(theta)+dh*cos(theta)]),rho
    boundaries=sorted(set(round((k*pi+sx*b)%(2*pi),14) for k in range(2) for sx in (-1,1) for b in starts))
    boundaries=sorted(set([0.,2*pi]+[x for x in boundaries if 1e-12<x<2*pi-1e-12]))
    curves=[]
    for lo,hi in zip(boundaries,boundaries[1:]):
        if hi-lo<1e-12:continue
        eps=1e-9*min(1.,hi-lo)
        ts=np.linspace(lo+eps,hi-eps,400)
        pts=np.array([support(x)[0] for x in ts])
        curves.append((pts,support((lo+hi)/2)[1]))
    return curves
X=(sqrt(17)-1)/2
tstar=acos(1/sqrt(X))
t=0.522
eta=0.0005
curvesets=[function(tstar),function(t,eta)]
fig,axes=plt.subplots(1,2,figsize=(7.8,3.8))
colors={0.5:'#396B9D',1.0:'#237058',0.0:'#66737a'}
for i,(ax,curves) in enumerate(zip(axes,curvesets)):
    p=np.concatenate([g for g,r in curves])
    area=.5*abs(np.dot(p[:,0],np.roll(p[:,1],-1))-np.dot(p[:,1],np.roll(p[:,0],-1)))
    center=(p.min(axis=0)+p.max(axis=0))/2.
    ax.fill(*(p-center).T,color='#eef3f6')
    for j,(g,r) in enumerate(curves):
        ax.plot(*(g-center).T,lw=2.3,color=colors[r],solid_capstyle='round')
        q=curves[(j+1)%len(curves)][0][0]
        if np.linalg.norm(g[-1]-q)>1e-6:
            ax.plot(*np.array([g[-1]-center,q-center]).T,color='#cc7426',lw=2.2,solid_capstyle='round')
    ax.set_aspect('equal')
    ax.set_xlim(-.66,.66);ax.set_ylim(-.66,.66)
    ax.set_xticks([]);ax.set_yticks([])
    for sp in ax.spines.values():sp.set_visible(False)
    ax.set_title(('Optimal one-gap body' if i==0 else 'Two separated gaps')+'\n'+f'Area ≈ {area:.6f}',fontsize=11,pad=3)
    print(i,area)
fig.legend([Line2D([0],[0],color=colors[.5],lw=3),
            Line2D([0],[0],color=colors[1.],lw=3),
            Line2D([0],[0],color='#cc7426',lw=3)],
           ['Radius 1/2','Radius 1','Segment'],loc='lower center',ncol=3,frameon=False,fontsize=10,bbox_to_anchor=(.5,.01))
fig.subplots_adjust(left=.03,right=.97,bottom=.15,top=.88,wspace=.07)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
