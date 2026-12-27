"""Reproduce the two-panel illustrative figure; no proof computation."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
colors=['#2e6f91','#e39a32','#278b76','#95629b']
fig, (a,b)=plt.subplots(1,2,figsize=(8.6,3.55),gridspec_kw={'width_ratios':[1,1.35]})
v=np.array([[0,1],[1,0],[0,-1],[-1,0]])
for i in range(4):
    a.plot(*np.array([v[i],v[(i+1)%4]]).T,c='#586a75',lw=1.6,zorder=1)
a.plot([0,0],[-1,1],ls='--',c='#9daab2',lw=1.1,zorder=1)
a.plot([-1,1],[0,0],ls='--',c='#9daab2',lw=1.1,zorder=1)
labels=['$0$','$h$','$e_1$','$h+e_1$']
for i,(x,y) in enumerate(v):
    a.scatter([x],[y],c=colors[i],s=95,zorder=3,edgecolors='white',linewidth=.9)
    a.text(x*1.23 if i!=3 else -1.18,y*1.24,labels[i],ha='right' if i==3 else 'center',va='center',fontsize=12)
a.text(.60,.54,'$5/4$',fontsize=10,color='#586a75',bbox=dict(facecolor='white',edgecolor='none',pad=.4))
a.text(.10,.12,'$1$',fontsize=10,color='#6b7981',bbox=dict(facecolor='white',edgecolor='none',pad=.4))
a.set_title('Dual phase classes',fontsize=12)
a.set_xlim(-1.90,1.55);a.set_ylim(-1.55,1.55);a.set_aspect('equal');a.axis('off')
p=lambda i,j:np.array([i+j/2,j/np.sqrt(2)])
for j in range(-1,3):
    for i in range(-1,3):
        q=p(i,j)
        for di,dj in [(1,0),(0,1),(-1,1)]:
            k,l=i+di,j+dj
            if -1<=k<=2 and -1<=l<=2:
                b.plot(*np.array([q,p(k,l)]).T,color='#b5c2c8',lw=.8,zorder=1)
tri=np.array([p(0,0),p(1,0),p(0,1)])
b.add_patch(Polygon(tri,closed=True,facecolor='#def0e9',edgecolor='#2a6b60',lw=2,zorder=2))
for j in range(-1,3):
    for i in range(-1,3):
        q=p(i,j);b.scatter(*q,s=69,c=colors[(2*i+j)%4],edgecolors='white',linewidth=.8,zorder=3)
b.text(.5,-.17,'$1$',ha='center',fontsize=11,color='#24584f')
b.text(.14,.43,'$\\sqrt{3/4}$',ha='right',fontsize=10,color='#24584f',bbox=dict(facecolor='white',edgecolor='none',pad=.25))
b.set_title('Planar base of the lattice',fontsize=12)
b.set_aspect('equal');b.set_xlim(-1.68,3.2);b.set_ylim(-1.0,1.65);b.axis('off')
fig.tight_layout(pad=0.8)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
