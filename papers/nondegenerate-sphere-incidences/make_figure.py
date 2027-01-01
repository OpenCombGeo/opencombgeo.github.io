"""Orthographic projections of round spheres through one circle."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
import numpy as np
navy='#213957';green='#00776b';red='#b74921'; pale='#dae6ef'
fig,(l,r)=plt.subplots(1,2,figsize=(8,3.8))
fig.subplots_adjust(left=.01,bottom=.01,top=.99,right=.99,wspace=.015)
v=.38;u=np.sqrt(1-v*v)
for ax in (l,r):
    ax.set_aspect('equal')
    ax.set(xlim=(-1.95,1.95),ylim=(-1.94,1.94))
    ax.axis('off')
    ax.plot([0,0],[-1.88,1.88],color='#9aacc2',lw=.8,ls='--',zorder=-2)
for z,color in [(.6,green),(-.6,red)]:
    l.add_patch(Circle((0,u*z),np.hypot(1,z),facecolor=color+'0a',edgecolor=color,lw=1.5))
    l.scatter(0,u*z,s=15,color=color)
    l.text(.22,u*z+np.sign(z)*.13,'$o_1$' if z>0 else '$o_2$',color=color,fontsize=12,va='bottom' if z>0 else 'top')
r.add_patch(Circle((0,u*.6),np.hypot(1,.6),facecolor=green+'0a',edgecolor=green,lw=1.5))
r.add_patch(Polygon([(-1.68,-.54),(.95,-.54),(1.68,.54),(-.95,.54)],facecolor=pale,alpha=.72,edgecolor='#9ab3c4',lw=.8,zorder=-1))
for ax in (l,r):
    for sign,style in [(1,'--'),(-1,'-')]:
        t=np.linspace(0,np.pi,200)
        ax.plot(np.cos(t),sign*v*np.sin(t),style,color=navy,lw=1.6)
    ax.text(-1.44,.045,'$C$',color=navy,fontsize=12,va='center')
z=.6+np.sqrt(1+.6**2-.58**2)
r.plot([.58,.58],[0,u*z],color=red,ls=':',lw=1.2)
r.scatter(.58,u*z,s=29,color=red,zorder=6)
r.text(.71,u*z+.055,'$x$',color=red,fontsize=13)
r.text(1.13,-.41,'$H$',color=navy,fontsize=12)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
