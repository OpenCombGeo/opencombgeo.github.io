"""Odd radial variation and the near-opposite test in a tangent plane."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#253b54';teal='#08786e'; rust='#a74324'
def point(t):
    return (1+.14*np.cos(3*t))*np.array([np.cos(t),np.sin(t)])
t=np.linspace(0,2*np.pi,601)
fig,axes=plt.subplots(1,2,figsize=(8,3.05))
for ax in axes:
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-1.42,1.42),ylim=(-1.26,1.26))
    ax.plot(np.cos(t),np.sin(t),ls='--',color=navy,lw=1)
    ax.plot(*point(t),color=teal,lw=2)
    ax.scatter(0,0,s=16,color=navy,zorder=4)
a=.3
x,y,z=point(a),point(a+np.pi),point(a+np.pi+.38)
for ax in axes:
    ax.plot(*np.array([x,y]).T,color=navy,lw=1.5)
    ax.scatter(*np.array([x,y]).T,s=22,color=navy,zorder=4)
    ax.text(*x+[.02,.08],r'$u$',color=navy,fontsize=13)
    ax.text(*y+[-.32,.03],r'$-u$',color=navy,fontsize=13)
ax=axes[1]
ax.plot(*np.array([z,[0.,0.]]).T,color=navy,lw=1,ls=':')
ax.plot(*np.array([x,z]).T,color=rust,lw=2)
ax.scatter(*z,color=rust,zorder=5,s=22)
ax.text(*z+[-.26,-.16],r'$-v$',color=rust,fontsize=13)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
