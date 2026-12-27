"""Draw the exact three-dimensional example; all coordinates follow the paper."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import numpy as np
p=Path(__file__).resolve().parent
fig=plt.figure(figsize=(7.1,2.77),layout='constrained')
gs=fig.add_gridspec(1,2,width_ratios=[1,1.35],wspace=.06)
ax=fig.add_subplot(gs[0]);ax.set_aspect('equal');ax.axis('off')
e=np.array([0.,0.,1.]);w=np.array([[1.,0.,0.],[-1.,0.,0.],[0.,1.,0.],[0.,-1.,0.]])
u=e/math.sqrt(3)+math.sqrt(2/3)*w
v=-e/math.sqrt(3)+math.sqrt(2/3)*w
view=np.array([.60,-.79,.29]);view/=np.linalg.norm(view)
e1=np.cross(e,view);e1/=np.linalg.norm(e1);e2=np.cross(view,e1)
ax.add_patch(Circle((0,0),1,lw=.85,fc='#f9fbfc',ec='#536572'))
s=np.linspace(0,2*np.pi,550)
def path(points,c,wid,back=False):
 xy=np.array([points@e1,points@e2]);front=points@view>=-.002
 if back:
  h=xy.copy();h[:,front]=np.nan
  ax.plot(*h,color=c,linewidth=wid*.62,alpha=.43,linestyle=(0,(2.3,2)))
 h=xy.copy();h[:,~front]=np.nan
 ax.plot(*h,color=c,linewidth=wid)
for z in [1/math.sqrt(3),-1/math.sqrt(3)]:
 rad=math.sqrt(1-z*z)
 path(np.c_[rad*np.cos(s),rad*np.sin(s),np.full_like(s,z)],'#8398a4',.9,True)
def circ(center,r,color):
 a=np.array([0.,1.,0.]) if abs(center[2])>.95 else e.copy()
 ai=np.cross(center,a);ai/=np.linalg.norm(ai);bi=np.cross(center,ai)
 pts=math.cos(r)*center+math.sin(r)*(np.outer(np.cos(s),ai)+np.outer(np.sin(s),bi))
 path(pts,color,.82,True)
for x in np.r_[u,-u]:
 circ(x,math.asin(1/3),'#305166')
 front=x@view>=0
 ax.scatter(x@e1,x@e2,s=13,facecolors='#163848' if front else 'white',edgecolors='#426373',linewidths=.7,zorder=3)
for x in [e,-e]:
 circ(x,math.asin(1/3),'#8f592e')
 ax.scatter(x@e1,x@e2,s=17,facecolors='#a05e2d' if x@view>=0 else 'white',edgecolors='#a05e2d',linewidths=.8,zorder=4)
ax.set(xlim=(-1.08,1.08),ylim=(-1.08,1.08))
ax.set_title('Ten cap centers on the two-sphere',fontsize=9.4,color='#183540',pad=2)
ax2=fig.add_subplot(gs[1]);ax2.set_aspect('equal');ax2.axis('off')
data=np.r_[u,e[None,:]]@v.T
for i in range(5):
 for j in range(4):
  value=data[i,j]
  color=('#d7e9e9' if value>0 else '#e9e4dc' if value>-.5 else '#c3cfd5' if value<-.95 else '#f7e8d8')
  ax2.add_patch(Rectangle((j-.5,3.5-i),1,1,facecolor=color,edgecolor='white',linewidth=1.6))
  label=(r'$1/3$' if value>0 else r'$-1/3$' if value>-.5 else r'$-1$' if value<-.95 else r'$-1/\sqrt{3}$')
  ax2.text(j,4-i,label,ha='center',va='center',fontsize=10,color='#182e39')
for j,label in enumerate(['$+x$','$-x$','$+y$','$-y$']):
 ax2.text(j,4.7,label,ha='center',va='center',fontsize=9)
for i,label in enumerate(['$+x$','$-x$','$+y$','$-y$','pole']):
 ax2.text(-.58,4-i,label,ha='right',va='center',fontsize=9)
ax2.set(xlim=(-1.25,3.55),ylim=(-.57,5.02))
ax2.set_title('Signed products with the four wall normals',fontsize=9.4,color='#183540',pad=2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'A critical separable cap construction'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
