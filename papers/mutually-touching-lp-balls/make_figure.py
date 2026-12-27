"""Illustrate the exact lower construction at d=2, p=3; this is not a proof certificate."""
from pathlib import Path
import itertools, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).parent
p=3; d=2
norm=lambda z: sum(abs(float(a))**p for a in z)**(1/p)
def bisect(f,l,h):
    assert f(l)>0 and f(h)<0
    for _ in range(60):
        m=(l+h)/2
        if f(m)>0:l=m
        else:h=m
    return (l+h)/2
t=bisect(lambda t:(1-t)**3+abs(t)**3-2,-1.,0.)
s=bisect(lambda s:norm([1-s,-s])-2**(1/3)*abs(s-t),t,1.)
R=2**(1/3)/2
L=2**(1/3)*(s-t)
centers=[np.array([1.,0.]),np.array([0.,1.]),np.array([t,t]),np.array([s,s])]
radii=[R]*3+[L-R]
assert radii[-1]>0
errors=[abs(norm(centers[i]-centers[j])-radii[i]-radii[j]) for i,j in itertools.combinations(range(4),2)]
assert max(errors)<1e-12
print(f't={t:.15g} s={s:.15g} R={R:.15g} r={L-R:.15g} max rendering residual={max(errors):.3g}')
fig,ax=plt.subplots(figsize=(6,5.2))
fig.patch.set_facecolor('white'); ax.set_aspect('equal')
theta=np.linspace(0,2*np.pi,2049)
a=np.cos(theta); b=np.sin(theta)
curve=np.c_[a,b]/(np.abs(a)**p+np.abs(b)**p)[:,None]**(1/p)
colors=['#d7e9e5','#d7e9e5','#d7e9e5','#e7c894']
for i,(c,r) in enumerate(zip(centers,radii)):
    pt=curve*r+c
    ax.fill(pt[:,0],pt[:,1],color=colors[i],alpha=.85)
    ax.plot(pt[:,0],pt[:,1],color='#22635c' if i<3 else '#996b24',lw=1.6)
    ax.plot(*c,'o',color='#23343b',ms=3)
for i,j in itertools.combinations(range(4),2):
    q=(radii[j]*centers[i]+radii[i]*centers[j])/(radii[i]+radii[j])
    ax.plot(*q,'o',color='#983b26',ms=3,zorder=6)
labels=[r'$e_1$',r'$e_2$',r'$t\mathbf{1}$',r'$q$']
for i,(c,lab) in enumerate(zip(centers,labels)):
    if i==3:ax.annotate(lab,xy=c,xytext=(-15,-22),textcoords='offset points',fontsize=12,arrowprops={'arrowstyle':'-','color':'#23343b','lw':.8})
    else:ax.annotate(lab,xy=c,xytext=(7,-17),textcoords='offset points',fontsize=13)
ax.set_xlim(-1.04,1.76);ax.set_ylim(-1.04,1.76);ax.axis('off')
ax.set_title(r'Four pairwise touching $\ell_3$ balls in the plane',fontsize=13,color='#23343b',pad=8)
fig.subplots_adjust(left=.035,right=.965,bottom=.035,top=.9)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
