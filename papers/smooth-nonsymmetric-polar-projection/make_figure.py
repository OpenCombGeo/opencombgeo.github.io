"""Illustrate the exact normal/radial correspondence for polar ellipses."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

M=np.diag([1.37**2,.78**2])
v=np.array([np.cos(1.0),np.sin(1.0)])
f=np.sqrt(v@M@v);X=M@v/f;u=X/np.linalg.norm(X);Y=v/f
theta=np.linspace(0,2*np.pi,500)
circ=np.array([np.cos(theta),np.sin(theta)])
fig,axes=plt.subplots(1,2,figsize=(7.8,3.55),facecolor='white')
for ax,body,point,normal,radial,title,plabel,nlabel in [
    (axes[0],np.diag([1.37,.78])@circ,X,v,u,'Body','$X_f(v)$','$v$'),
    (axes[1],np.diag([1/1.37,1/.78])@circ,Y,u,v,'Polar body','$Y=v/f(v)$','$u$')]:
    ax.fill(*body,color='#b5d3d4',alpha=.38)
    ax.plot(*body,color='#2b6875',lw=1.6)
    tangent=np.array([-normal[1],normal[0]])
    segment=np.vstack([point-.43*tangent,point+.43*tangent])
    ax.plot(*segment.T,color='#7e8e91',ls='--',lw=1)
    ax.add_patch(FancyArrowPatch((0,0),point,arrowstyle='-|>',mutation_scale=12,color='#2b6875',lw=1.5))
    ax.add_patch(FancyArrowPatch(point,point+.44*normal,arrowstyle='-|>',mutation_scale=12,color='#b26738',lw=1.8))
    ax.scatter(*point,s=28,color='#2b6875',zorder=5);ax.scatter(0,0,s=16,color='#394951')
    ax.text(-.09,-.15,'$0$',fontsize=10,color='#394951')
    normal_end=point+.44*normal
    ax.text(normal_end[0]+.06,normal_end[1]+.02,nlabel,color='#9c5129',fontsize=12)
    ax.text(point[0]-.12,point[1]-.12,plabel,color='#124653',fontsize=11,ha='left',va='top')
    ax.set_title(title,fontsize=12,color='#394951')
    ax.set_xlim(-1.6,1.65);ax.set_ylim(-1.45,1.62);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.95,bottom=.02,wspace=.02)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
