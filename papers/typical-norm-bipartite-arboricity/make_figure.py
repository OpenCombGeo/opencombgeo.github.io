from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig=plt.figure(figsize=(7.1,3.0),layout='constrained')
ax=fig.add_subplot(121,projection='3d')
g=np.linspace(-.9,.9,35)
X,Y=np.meshgrid(g,g);Z=X*X+Y*Y
ax.plot_surface(X,Y,Z,alpha=.18,color='#5ba8a7',linewidth=0)
x=np.array([-.65,-.2,.25,.7]);y=np.array([-.55,0,.55])
A,C=np.meshgrid(x,y);ax.scatter(A.ravel(),C.ravel(),(A*A+C*C).ravel(),c='#1b777d',s=27,depthshade=False)
for a in x:
 ax.plot([a]*len(y),y,a*a+y*y,color='#368b8d',lw=.8,alpha=.8)
for b in y:
 ax.plot(x,[b]*len(x),x*x+b*b,color='#368b8d',lw=.8,alpha=.8)
ax.set_box_aspect((1,1,.75));ax.view_init(21,-56)
ax.set_xticks([]);ax.set_yticks([]);ax.set_zticks([]);ax.set_xlabel('$x_i$');ax.set_ylabel('$y_j$');ax.set_zlabel('$f$');ax.set_title('Independent grid nodes',fontsize=11)
ax=fig.add_subplot(122,projection='3d')
theta=np.linspace(0,2*np.pi,100);r=.62
for xi in (-.7,0,.7):
 ax.plot([xi]*len(theta),r*np.cos(theta),r*np.sin(theta),color='#777777',lw=1,alpha=.5)
 for j,t in enumerate([.17,1.05,2.1]):
  ax.scatter([xi],[r*np.cos(t)],[r*np.sin(t)],c='#1b777d',s=28,depthshade=False)
  ax.scatter([xi],[-r*np.cos(t)],[-r*np.sin(t)],c='#c16730',s=28,depthshade=False)
ax.plot([-.9,.9],[0,0],[0,0],c='#777777',lw=.9,ls='--')
ax.set_xticks([]);ax.set_yticks([]);ax.set_zticks([]);ax.set_xlabel('$x_i$');ax.set_ylabel('$u_1$');ax.set_zlabel('$u_2$');ax.set_box_aspect((1.1,1,1));ax.view_init(24,-53);ax.set_title('Signed transverse nodes',fontsize=11)
for fmt in ('pdf','png'):fig.savefig(p/f'figure-1.{fmt}',dpi=150)
