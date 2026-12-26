"""Illustration of the triangle-overlap argument (not used as a certificate)."""
from pathlib import Path
import math
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
os.environ['SOURCE_DATE_EPOCH']='1798243200'
root=Path(__file__).resolve().parent

def triangle(theta,center):
    angles=theta+np.arange(3)*2*math.pi/3
    return np.column_stack((np.cos(angles),np.sin(angles)))/math.sqrt(3)+np.array(center)

def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]

a=triangle(math.pi/2,(-.12,.025))
b=triangle(math.pi/2+.24,(.16,-.075))
xs=[]
for i in range(3):
    p,q=a[i],a[(i+1)%3]
    u=q-p
    for j in range(3):
        v,w=b[j],b[(j+1)%3]
        e=w-v
        den=cross(u,e)
        if abs(den)<1e-12:
            continue
        t=cross(v-p,e)/den
        s=cross(v-p,u)/den
        if 1e-8<t<1-1e-8 and 1e-8<s<1-1e-8:
            xs.append(p+t*u)
assert len(xs)>=2
assert all(abs(np.linalg.norm(t[i]-t[j])-1)<1e-12
           for t in (a,b) for i in range(3) for j in range(i))
fig,ax=plt.subplots(figsize=(4.6,2.95))
for t,color,name,lab in [(a,'#386b83','$T$',(-.43,.57)),
                         (b,'#b7773a',"$T'$",(.36,.51))]:
    ax.add_patch(Polygon(t,closed=True,facecolor=color,edgecolor=color,alpha=.18,lw=1.6))
    ax.add_patch(Polygon(t,closed=True,fill=False,edgecolor=color,lw=1.6))
    ax.scatter(t[:,0],t[:,1],color=color,s=19,zorder=3)
    ax.text(*lab,name,color=color,fontsize=12,ha='center')
xs=np.asarray(xs)
ax.scatter(xs[:,0],xs[:,1],s=29,c='#222222',edgecolors='white',linewidths=.5,zorder=5,label='Crossings')
ax.legend(loc='lower center',bbox_to_anchor=(.5,-.13),frameon=False,fontsize=9)
ax.set_aspect('equal')
ax.set_xlim(-.77,.85)
ax.set_ylim(-.57,.75)
ax.axis('off')
fig.subplots_adjust(left=.02,right=.98,bottom=.17,top=.98)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
