from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
p=Path(__file__).resolve().parent
def ray(a):
    t=np.deg2rad(a);return np.array([np.cos(t),np.sin(t)])
def ink(ax,points,**kwargs):
    a=np.asarray(points);return ax.plot(a[:,0],a[:,1],**kwargs)
fig,axs=plt.subplots(1,2,figsize=(7.1,2.77))
teal='#00665f'; inkc='#263b48'; mute='#6c7a80'; gold='#b97620'
for ax in axs:
    ax.set_aspect('equal'); ax.axis('off');ax.add_patch(Circle((0,0),1,fill=False,color='#8f9b9e',lw=.8))
ax=axs[0]; pts=[ray(a) for a in range(0,360,72)]
ink(ax,pts+[pts[0]],color=mute,linewidth=1)
ink(ax,[pts[0],pts[1],pts[3],pts[0]],color=teal,linewidth=1.6)
for i,P in enumerate(pts):
    ax.plot(*P,'o',color=inkc,ms=4)
    if i in (0,1,2):ax.text(*(P*1.14),['$x$','$y$','$z$'][i],ha='center',va='center',fontsize=11)
ink(ax,[1.035*ray(a) for a in np.linspace(101.1,144,75)],color=gold,linewidth=3,solid_capstyle='butt')
ax.text(-1.32,.90,'forbidden arc',ha='left',fontsize=8,color='#875b23');ax.set(xlim=(-1.5,1.42),ylim=(-1.11,1.28))
ax=axs[1];G=62.;pp=25.;qq=G-pp;A=ray(-G/2)/np.cos(np.deg2rad(pp));B=ray(G/2)/np.cos(np.deg2rad(qq));M=-B;C=ray(96)
ink(ax,[A-0.18*(B-A),B+0.18*(B-A)],color=mute,lw=.9)
ink(ax,[A,M,C,A],color=teal,lw=1.4);ink(ax,[A,B],color=inkc,lw=1.8)
ink(ax,[ray(a) for a in np.linspace(90-G/2,90+G/2,75)],color=gold,lw=3)
for X,n,dx,dy in [(A,'$A$',.08,-.05),(B,'$B$',.09,.035),(M,'$-B$',-.13,-.10),(C,'$C$',.02,.12)]:
    ax.plot(*X,'o',color=inkc,ms=3.5);ax.text(X[0]+dx,X[1]+dy,n,fontsize=10,ha='center')
ax.plot(0,0,'.',ms=3.5,color=mute);ax.text(.01,-.11,'$O$',fontsize=9,color=mute)
ax.set(xlim=(-1.57,1.55),ylim=(-1.04,1.28))
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.98,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Arc selection and supporting-side configurations','Author':'Alexander Tolmachev'})
fig.savefig(p/'figure-1.png',dpi=200)
