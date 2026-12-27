"""Reproduce the two-dimensional illustration of the residual ellipsoid."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

vertices = np.array([[0.,0.],[1.,0.],[.5,np.sqrt(3)/2]])
a = np.array([.50,.65,.55])
s = a.sum()-1
m = .62
u = .5*np.minimum(a,m)
w = m*u/u.sum()
theta = (1-m)/(1+s-2*m)
c = w+theta*(a-2*w)
# Choose planar vectors with prescribed lengths and zero sum.
cosang = (w[2]**2-w[0]**2-w[1]**2)/(2*w[0]*w[1])
z = np.array([[w[0],0],[w[1]*cosang,w[1]*np.sqrt(1-cosang**2)],[0.,0.]])
z[2] = -z[0]-z[1]
phi = np.linspace(0,2*np.pi,500)
ell = (c[:,None]+z@np.array([np.cos(phi),np.sin(phi)])).T@vertices
# Intersect the clipped barycentric hyperplane with pairs of active bounds.
points=[]
for i in range(3):
    for j in range(i+1,3):
        k=3-i-j
        for bi in [0,a[i]]:
            for bj in [0,a[j]]:
                x=np.zeros(3); x[i]=bi; x[j]=bj; x[k]=1-bi-bj
                if -1e-12<=x[k]<=a[k]+1e-12:
                    points.append(x@vertices)
points=np.unique(np.round(points,12),axis=0)
mid=points.mean(axis=0)
points=points[np.argsort(np.arctan2(points[:,1]-mid[1],points[:,0]-mid[0]))]
fig,axes=plt.subplots(1,2,figsize=(7.1,3.2))
for ax in axes:
    ax.add_patch(Polygon(vertices,closed=True,facecolor='#f4f7f6',edgecolor='#243c3c',lw=1.3))
    ax.set_aspect('equal'); ax.set_xlim(-.09,1.09); ax.set_ylim(-.085,.94); ax.axis('off')
for i in range(3):
    corners=a[i]*vertices[i]+(1-a[i])*vertices
    axes[0].add_patch(Polygon(corners,closed=True,facecolor='#cadfd9',edgecolor='#397969',alpha=.9,lw=1))
axes[0].add_patch(Polygon(points,closed=True,facecolor='#efe2af',edgecolor='#9a873d',lw=1.2))
axes[0].text(*(mid+np.array([0.,.015])),r'$R(a)$',ha='center',va='center',fontsize=12,color='#5e542b')
axes[0].text(.5,-.05,'Vertex-based copies',ha='center',fontsize=10,color='#273d3d')
axes[1].add_patch(Polygon(points,closed=True,facecolor='#efe2af',edgecolor='#9a873d',lw=1.2))
axes[1].fill(ell[:,0],ell[:,1],color='#8fb8ac',alpha=.8)
axes[1].plot(ell[:,0],ell[:,1],color='#2a6d60',lw=1.4)
axes[1].plot(*(c@vertices),'.',color='#164b41')
axes[1].text(*(c@vertices+np.array([.02,.04])),r'$c+E$',fontsize=11,color='#164b41')
axes[1].text(.5,-.05,'Affine inradius test',ha='center',fontsize=10,color='#273d3d')
fig.tight_layout(pad=.45)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
