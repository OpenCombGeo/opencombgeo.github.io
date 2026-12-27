import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
from matplotlib.collections import LineCollection
verts=np.array([[0,0],[1,0],[0,1],[-1,0],[0,-1.]])
names=['0','E','N','W','S']
colors=['#d9e8e4','#f3e7d3','#d9e4ed','#e9d8e6','#e4ebd0']
fig,axs=plt.subplots(1,2,figsize=(7.1,3.0),constrained_layout=True)
ax=axs[0]
for k in range(1,5):
    ax.plot([0,verts[k,0]],[0,verts[k,1]],color='#415a63',lw=1.5,zorder=2)
for k,(x,y) in enumerate(verts):
    ax.add_patch(Circle((x,y),.5,edgecolor='#657477',facecolor=colors[k],lw=.8,zorder=1))
    ax.scatter([x],[y],c='#28434d',s=18,zorder=3)
    ax.text(x+.12 if x<.9 else x-.20,y+.13,names[k],fontsize=10,color='#28434d')
ax.set_xlim(-1.6,1.6);ax.set_ylim(-1.6,1.6);ax.set_aspect('equal');ax.axis('off');ax.set_title('Contact directions',fontsize=12)
ax=axs[1]
a=np.sqrt(np.pi/20)
# Central square [-a,a]^2 has area π/5.
ax.add_patch(Polygon([[-a,-a],[a,-a],[a,a],[-a,a]],closed=True,facecolor=colors[0],edgecolor='#415a63',lw=1.05,zorder=2))
# Outer affine-score cells: e.g. C_E={z in unit disk: z_x≥a and z_x≥|z_y|}.
theta=np.linspace(-np.pi/4,np.pi/4,150)
east=np.vstack(([a,-a],np.column_stack((np.cos(theta),np.sin(theta))),[a,a]))
for k in range(4):
    angle=k*np.pi/2
    rot=np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
    poly=east@rot.T
    ax.add_patch(Polygon(poly,closed=True,facecolor=colors[k+1],edgecolor='#415a63',lw=1.05,zorder=1))
    loc=np.array([.70,0.])@rot.T
    ax.text(*loc,r'$C_{\mathrm{'+names[k+1]+r'}}$',fontsize=12,ha='center',va='center',color='#28434d')
ax.text(0,0,r'$C_0$',fontsize=12,ha='center',va='center',color='#28434d')
ax.add_patch(Circle((0,0),1,facecolor='none',edgecolor='#415a63',lw=1.3,zorder=3))
ax.set_xlim(-1.10,1.10);ax.set_ylim(-1.10,1.10);ax.set_aspect('equal');ax.axis('off')
ax.set_title('Equal-area target cells',fontsize=12)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
