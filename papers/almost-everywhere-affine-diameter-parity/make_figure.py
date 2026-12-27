import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
fig,axes=plt.subplots(1,2,figsize=(8.1,3.3),constrained_layout=True)
green='#327b71'; red='#b76b48'; grey='#536773'; fill='#e8f4f1'
ax=axes[0]
A=np.array([[0,.0],[0,2.4]]); B=np.array([[3.2,.35],[3.2,2.05]])
j=np.array([A[0],B[0],B[1],A[1]])
ax.add_patch(Polygon(j,closed=True,facecolor=fill,edgecolor=grey,linewidth=1.2))
ax.plot(A[:,0],A[:,1],color=green,lw=3);ax.plot(B[:,0],B[:,1],color=green,lw=3)
t=.46; a=np.array([0.,.85]); b=np.array([3.2,1.66]); x=(1-t)*a+t*b
for s,c in [(-.68,red),(0,green),(.68,red)]:
 p=a+np.array([0,t*s]);q=b-np.array([0,(1-t)*s])
 ax.plot([p[0],q[0]],[p[1],q[1]],color=c,lw=1.5,zorder=3)
 ax.scatter([p[0],q[0]],[p[1],q[1]],color=c,s=14,zorder=4)
ax.scatter(*x,c='#293b43',s=27,zorder=5);ax.text(x[0]+.09,x[1]-.23,r'$x$',fontsize=12)
ax.text(-.18,2.6,r'$F$',color=green,fontsize=12);ax.text(3.13,2.27,r'$G$',color=green,fontsize=12)
ax.set(xlim=(-.48,3.7),ylim=(-.24,2.87),aspect='equal');ax.axis('off');ax.set_title('(a) Sliding in opposite support faces',fontsize=11)
ax=axes[1]
F=np.array([[1.7,-.85],[1.7,1.05]]);minus=-F
J=np.array([F[0],F[1],minus[0],minus[1]])
ax.add_patch(Polygon(J,closed=True,facecolor=fill,edgecolor=grey,lw=1.2))
ax.plot(F[:,0],F[:,1],color=green,lw=3);ax.plot(minus[:,0],minus[:,1],color=green,lw=3)
x=F[1]*.92+minus[1]*.08; y=.56*x
ax.plot([0,x[0]],[0,x[1]],color=red,linewidth=1.5,ls='--')
ax.scatter(0,0,c='#293b43',s=22,zorder=3);ax.text(-.13,-.29,r'$0$',fontsize=11)
ax.scatter(*x,c=red,s=27,zorder=3);ax.text(x[0]+.12,x[1]+.09,r'$x$',fontsize=12)
ax.scatter(*y,c=green,s=24,zorder=3);ax.text(y[0]+.08,y[1]-.27,r'$\lambda x$',fontsize=11,color=green)
ax.text(1.59,1.25,r'$F$',fontsize=12,color=green);ax.text(-1.85,1.08,r'$-F$',fontsize=12,color=green)
ax.set(xlim=(-2.12,2.13),ylim=(-1.5,1.5),aspect='equal');ax.axis('off');ax.set_title('(b) Radial contraction of a symmetric join',fontsize=11)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
