"""Cross-polytope prism and its transverse differences."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from itertools import product
fig, (a,b)=plt.subplots(1,2,figsize=(6.55,2.25),gridspec_kw={'width_ratios':[1.62,1]})
ink,teal,light,ochre='#203a54','#007672','#aec2ca','#b84e22'
E=np.array([(1,0),(0,1),(-1,0),(0,-1)])
P=E@np.array([[.46,.63],[-.65,.39]])
v=np.array([.88,.028])
for p in P:
    seg=np.array([p,p+5*v])
    a.plot(*seg.T,lw=1,color=ink)
for i in range(6):
    T=P+i*v
    a.plot(*T[[0,1,2,3,0]].T,color=teal if not i else light,lw=1.2)
    a.scatter(*T.T,s=20,color=teal if not i else ink,zorder=3)
a.text(2.2,-1.05,r'$E\times\{1,\ldots,6\}$',ha='center',color=ink,fontsize=12)
a.set_ylim(-1.12,1.05)
a.set_xlim(-.92,5.32)
for i in range(-2,3):
    j=2-abs(i)
    for x,y in [([i,i],[-j,j]),([-j,j],[i,i])]:
        b.plot(x,y,color=light,lw=.8)
for p in E:
    b.scatter(*p,s=19,color=teal,zorder=3)
D=sorted({tuple(p-q) for p,q in product(E,repeat=2)})
b.scatter(*np.array(D).T,s=22,color=ink,zorder=3)
b.scatter(0,0,s=31,color=ochre,zorder=4)
b.text(0,-2.86,r'$E-E$',ha='center',color=ink,fontsize=12)
b.set_ylim(-3.06,2.35)
for ax in (a,b):ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.01,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=180)
