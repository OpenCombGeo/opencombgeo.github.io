from itertools import product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
N=5
p=np.array([v for v in product(range(-N,N+1),repeat=3) if sum(a*a for a in v)==N*N],float)/(N*np.sqrt(2))
tri=np.array([[3,4,0],[-4,3,0],[0,0,5]],float)/(N*np.sqrt(2))
fig=plt.figure(figsize=(5.4,3.8))
ax=fig.add_subplot(111,projection='3d',computed_zorder=False)
r=1/np.sqrt(2)
u=np.linspace(0,2*np.pi,73);v=np.linspace(0,np.pi,37)
ax.plot_wireframe(r*np.outer(np.cos(u),np.sin(v)),r*np.outer(np.sin(u),np.sin(v)),r*np.outer(np.ones(len(u)),np.cos(v)),rstride=6,cstride=6,color='#9cb4bd',linewidth=.45,alpha=.27,zorder=1)
ax.scatter(*p.T,s=23,color='#355c75',alpha=.8,depthshade=False,zorder=2)
ax.plot(*np.vstack([tri,tri[0]]).T,color='#ba4b46',linewidth=2,zorder=3)
ax.scatter(*tri.T,s=48,color='#ba4b46',depthshade=False,zorder=4)
ax.set_box_aspect((1,1,1))
ax.view_init(elev=24,azim=-46)
ax.set(xlim=(-.75,.75),ylim=(-.75,.75),zlim=(-.75,.75))
ax.set_axis_off()
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

