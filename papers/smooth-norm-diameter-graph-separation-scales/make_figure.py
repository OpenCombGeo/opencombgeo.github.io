"""Illustrate the q=1 opposing patches and a finite array of radial targets."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from datetime import datetime, timezone

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig=plt.figure(figsize=(7.5,2.95),layout='constrained')
ax=fig.add_subplot(121,projection='3d')
t=np.linspace(-.31,.31,151)
blue='#205c78'; rust='#a6503d'; teal='#1d796f'
# Display coordinates (u,v,x0), not the norm distances.
ax.plot(t,np.zeros_like(t),.5-t*t,color=blue,lw=2.8)
ax.plot(np.zeros_like(t),t,-.5+t*t,color=rust,lw=2.8)
u0=.21;v0=-.22
A=np.array([u0,0,.5-u0*u0]); B=np.array([0,v0,-.5+v0*v0]); delta=A-B
ax.scatter(*A,color=blue,s=26,depthshade=False);ax.scatter(*B,color=rust,s=26,depthshade=False)
ax.quiver(*B,*delta,color='#555555',linewidth=1.2,arrow_length_ratio=.12)
ax.text(.35,0,.42,r'$a(u)$',color=blue);ax.text(0,-.35,-.34,r'$b(v)$',color=rust)
ax.text(.12,-.15,.06,r'$a(u)-b(v)$',color='#444444',fontsize=8)
ax.set_xlim(-.48,.48);ax.set_ylim(-.48,.48);ax.set_zlim(-.62,.62)
ax.set_box_aspect((1,1,1.15));ax.view_init(elev=18,azim=-46)
ax.set_xlabel('$u$',labelpad=-4);ax.set_ylabel('$v$',labelpad=-4);ax.set_zlabel('$x_0$',labelpad=-3)
ax.set_xticks([]);ax.set_yticks([]);ax.set_zticks([]);ax.grid(False)
for a in (ax.xaxis,ax.yaxis,ax.zaxis): a.pane.set_alpha(.035);a.line.set_color('#aaaaaa')
ax.set_title('(a) Opposing patches',pad=1)

ax2=fig.add_subplot(122)
coords=np.linspace(-.27,.27,5);targets=[]
for i,u in enumerate(coords):
 for j,v in enumerate(coords):
  w=np.array([1-u*u-v*v,u,-v]);theta=w/np.linalg.norm(w)
  nonedge=((i*3+j*5+i*j)%7 in (1,2,4))
  targets.append((theta[1],theta[2],nonedge))
for x,y,ne in targets:
 if ne:
  ax2.add_patch(Circle((x,y),.038,facecolor='#e3f1ed',edgecolor=teal,lw=1.0));ax2.scatter(x,y,color=teal,s=16,zorder=3)
 else:ax2.scatter(x,y,color='#3c4855',s=17,zorder=3)
ax2.scatter([],[],c='#3c4855',s=17,label='edge direction');ax2.scatter([],[],c=teal,s=17,label='nonedge + bump cap')
ax2.set_aspect('equal');ax2.set_xlim(-.36,.36);ax2.set_ylim(-.36,.36)
ax2.set_xlabel(r'$\theta_u$');ax2.set_ylabel(r'$\theta_v$');ax2.set_xticks([-.25,0,.25]);ax2.set_yticks([-.25,0,.25]);ax2.grid(alpha=.15);ax2.set_axisbelow(True)
ax2.legend(loc='upper left',bbox_to_anchor=(0,-.17),ncol=2,frameon=False,fontsize=7.6,handletextpad=.3,columnspacing=1.1)
ax2.set_title('(b) Separated cross directions')
now=datetime(2026,12,27,tzinfo=timezone.utc)
fig.savefig('figure-1.pdf',metadata={'Title':'Opposing patches and cross directions','CreationDate':now,'ModDate':now},bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
