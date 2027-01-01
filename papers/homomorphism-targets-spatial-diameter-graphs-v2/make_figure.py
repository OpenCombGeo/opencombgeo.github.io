"""Generate the cone and level-folding illustration (Python 3, Matplotlib)."""
from pathlib import Path
from math import cos, sin, pi
import os
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).parent/'.mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink,sea,sun,gray='#193755','#008678','#bf5119','#8397aa'
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,3.05),gridspec_kw={'width_ratios':[1,1.35]})
for ax in (a,b): ax.axis('off')
a.set(aspect='equal', xlim=(-1.12,1.12),ylim=(-1.04,1.2))
def pt(j,i):
    t=pi/2+2*pi*j/7
    r=[1,.64,.34,0][i]
    return (r*cos(t),r*sin(t))
def seg(p,q,c,w):
    a.plot([p[0],q[0]],[p[1],q[1]],color=c,lw=w)
for j in range(7):
    seg(pt(j,0),pt(j+1,0),ink,1.6)
    for i in [0,1]:
        for d in [-1,1]: seg(pt(j,i),pt(j+d,i+1),gray,1)
    seg(pt(j,2),(0,0),sun,1.2)
for i,c in enumerate([ink,sea,sea,sun]):
    for j in range(1 if i==3 else 7):
        a.scatter(*pt(j,i),s=54 if i==3 else 36,color=c,edgecolor='white',linewidth=.75,zorder=4)
a.text(0,-1.035,r'$M_3(C_7)$',ha='center',color=ink,fontsize=12,va='top')
b.set(xlim=(-1.65,7.45),ylim=(-1.4,4.2))
for y,t,c in [(0,'rim',ink),(1,'1',sea),(2,'2',sea),(3,'apex',sun)]:
    b.plot([-.32,7.25],[y,y],ls=':',lw=.8,color=gray)
    b.text(-.5,y,t,ha='right',va='center',color=c,fontsize=10)
b.plot([2.5,2.5],[-.28,3.65],ls='--',color=gray,lw=1)
b.text(1,3.7,'cyclic labels',ha='center',color=ink,fontsize=9)
b.text(5,3.7,'folded tail',ha='center',color=ink,fontsize=9)
ys=[0,1,2,3,2,3,2,3]
b.plot(range(8),ys,lw=1.6,color=ink)
for x,y in enumerate(ys):
    b.scatter(x,y,edgecolor='white',s=58,color=[ink,sea,sea,sun][y],zorder=4)
    b.text(x,-.5,str(x),ha='center',color=ink,fontsize=10)
b.text(3.55,-1.14,r'unfolded level $t$',ha='center',color=ink,fontsize=11)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.07,wspace=.04)
p=Path(__file__).parent
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=200)
