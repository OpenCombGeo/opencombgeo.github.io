import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
from pathlib import Path
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8.6,3.2),layout='constrained')
ax=axes[0]
L=np.array([[0,1.05],[-1.85,1.05],[-2.08,.72],[-2.08,-.72],[-1.85,-1.05],[0,-1.05],[0,-.52],[-.32,-.35],[-.47,0],[-.32,.35],[0,.52]])
R=np.array([[0,1.05],[1.85,1.05],[2.08,.72],[2.08,-.72],[1.85,-1.05],[0,-1.05],[0,-.52],[.26,-.32],[.4,0],[.26,.32],[0,.52]])
ax.add_patch(Polygon(L,closed=True,facecolor='#e4edf0',edgecolor='#213d4a',lw=1.6))
ax.add_patch(Polygon(R,closed=True,facecolor='#e9f2ee',edgecolor='#213d4a',lw=1.6))
for a,b in [(-1.05,-.52),(.52,1.05)]:
 ax.plot([0,0],[a,b],lw=3.0,color='#197a65',solid_capstyle='round')
ax.text(-1.25,0,r'$R_i$',fontsize=13,ha='center')
ax.text(1.25,0,r'$R_j$',fontsize=13,ha='center')
ax.text(-1.05,1.17,r'$g_i$',fontsize=11,ha='center')
ax.text(1.05,1.17,r'$g_j$',fontsize=11,ha='center')
ax.annotate(r'$w_{ij}$',xy=(0,.76),xytext=(0,1.5),ha='center',arrowprops=dict(arrowstyle='->',color='#197a65'),fontsize=10,color='#197a65')
ax.set_title('(a) Neighboring cycles',fontsize=11)
ax.set(xlim=(-2.33,2.33),ylim=(-1.27,1.72),aspect='equal');ax.axis('off')
ax=axes[1]
# Gridded domain represented by a schematic coarse sample, not the actual grid cardinality.
g=np.linspace(-.9,.9,13)
X,Y=np.meshgrid(g,g);ax.scatter(X,Y,s=3.4,color='#b5c3c6',zorder=0)
ax.add_patch(Rectangle((-.25,-.25),.5,.5,facecolor='#e5f1ed',edgecolor='#197a65',lw=1.2,ls='--'))
ax.text(0,0,r'$Q_0$',fontsize=13,ha='center',va='center',color='#197a65')
corners=np.array([[-.5,-.5],[.5,-.5],[.5,.5],[-.5,.5],[-.5,-.5]])
for i in range(4):
 a,b=corners[i],corners[i+1];v=b-a
 normal=np.array([v[1],-v[0]])
 for j in range(4):
  s=a+v*j/4;t=a+v*(j+1)/4
  u=np.linspace(0,1,80);curve=s+(t-s)*u[:,None]+.045*np.sin(np.pi*u)[:,None]*normal
  ax.plot(curve[:,0],curve[:,1],lw=2.2,color='#197a65')
  ax.scatter(*s,s=11,color='#213d4a',zorder=5)
ax.text(0,.69,'16 shortest paths',fontsize=10,ha='center',color='#197a65')
ax.annotate(r'$\partial\Omega$',xy=(.545,.24),xytext=(.77,.4),fontsize=11,ha='center',arrowprops=dict(arrowstyle='->',color='#213d4a'))
ax.set_title('(b) Enclosing walk',fontsize=11)
ax.set(xlim=(-.95,.95),ylim=(-.95,.95),aspect='equal');ax.axis('off')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
