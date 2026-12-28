"""Generate the schematic, not a three-dimensional realization. Run from archive root."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib import rcParams
rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
fig=plt.figure(figsize=(8,2.65),facecolor='white')
ax=fig.add_axes([.02,.08,.42,.86]); ax.set_xlim(-2.2,2.2); ax.set_ylim(-1.35,1.35); ax.set_aspect('equal'); ax.axis('off')
blue='#22778c'; orange='#cb782b'; gray='#627482'
for x,y,c,label in [(-1.08,-.08,blue,r'$C_i$'),(1.08,.08,orange,r'$C_j$')]:
    ax.add_patch(Ellipse((x,y),1.48,.76,angle=(23 if x<0 else -23),fill=False,linewidth=2,color=c))
    ax.scatter([x],[y],s=15,color=c,zorder=3)
    ax.text(x,y-.62,label,color=c,ha='center',fontsize=12)
ax.annotate('', xy=(-1.08,-.08),xytext=(1.08,.08),arrowprops={'arrowstyle':'->','color':gray,'lw':1.4})
ax.text(0,.15,r'$v_{ij}$',color=gray,ha='center')
ax.text(-1.1,.59,r'$W_i$',color=blue,ha='center'); ax.text(1.1,.59,r'$W_j$',color=orange,ha='center')
ax.text(0,1.05,'Two spherical parts',ha='center',weight='medium')
ax.text(0,-1.06,r'$W_i\cap W_j=\{0\}$',ha='center',color=gray)
ax2=fig.add_axes([.43,.04,.55,.88],projection='3d')
# Schematic of S^1 x S^1, via the usual torus embedding, not an actual linear projection.
u=np.linspace(0,2*np.pi,120); v=np.linspace(0,2*np.pi,120)
R=1.5; r=.53
for a in np.linspace(0,2*np.pi,13,endpoint=False):
    ax2.plot((R+r*np.cos(v))*np.cos(a),(R+r*np.cos(v))*np.sin(a),r*np.sin(v),color=blue,lw=.85,alpha=.86)
for b in np.linspace(0,2*np.pi,10,endpoint=False):
    ax2.plot((R+r*np.cos(b))*np.cos(u),(R+r*np.cos(b))*np.sin(u),np.full_like(u,r*np.sin(b)),color=orange,lw=.8,alpha=.82)
ax2.set_xlim(-2.15,2.15); ax2.set_ylim(-2.15,2.15); ax2.set_zlim(-.88,.88); ax2.set_box_aspect((1,1,.48)); ax2.view_init(27,35); ax2.set_axis_off()
fig.text(.70,.925,r'Difference product $M_{ij}$',ha='center',weight='medium')
fig.text(.70,.082,r'$S^{s-1}\times S^{s-1}$, shown for $s=2$',ha='center',color=gray)
fig.text(.43,.51,r'$\longrightarrow$',ha='center',va='center',color=gray,fontsize=17)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
