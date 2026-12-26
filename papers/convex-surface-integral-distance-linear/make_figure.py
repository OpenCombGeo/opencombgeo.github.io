from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(7.1,3.8))
u=np.array([0.,0.]); b=1.
v=np.array([3.05,.25]); c=.66
q=np.array([1.37,.28]); a=.43
blue='#375f70'; orange='#a06d40'; red='#b56b58'
# selected disjoint balls
for center,r,col in ((u,b,blue),(v,c,orange)):
    ax.add_patch(Circle(center,r,facecolor=col,alpha=.065,edgecolor='none'))
    ax.add_patch(Circle(center,r,fill=False,edgecolor=col,lw=1.6))
# reach of assigned cluster; overlaps other regions are permitted
ax.add_patch(Circle(u,2*b,fill=False,linestyle=(0,(4,4)),edgecolor=blue,lw=1.05,alpha=.75))
# the later ball intersects the retained ball
ax.add_patch(Circle(q,a,facecolor=red,alpha=.13,edgecolor='none'))
ax.add_patch(Circle(q,a,fill=False,edgecolor=red,lw=1.4))
ax.plot([u[0],q[0]],[u[1],q[1]],linestyle=(0,(2,3)),color='#666666',lw=.8)
for center,col in ((u,blue),(v,orange),(q,red)):
    ax.scatter(*center,s=24,color=col,zorder=6)
ax.text(-.13,-.13,r'$u$',ha='right',va='top',color=blue)
ax.text(v[0]+.10,v[1]+.10,r'$v$',ha='left',va='bottom',color=orange)
ax.text(q[0]+.07,q[1]+.08,r'$p$',ha='left',va='bottom',color=red)
ax.annotate('',xy=(-b,0),xytext=(0,0),arrowprops={'arrowstyle':'<->','lw':1.0,'color':blue})
ax.text(-.5,.13,r'$b_u$',ha='center',va='bottom',color=blue)
ax.annotate('',xy=(v[0],v[1]-c),xytext=v,arrowprops={'arrowstyle':'<->','lw':1.0,'color':orange})
ax.text(v[0]+.10,v[1]-.34,r'$b_v$',ha='left',va='center',color=orange)
ax.annotate('',xy=(q[0],q[1]+a),xytext=q,arrowprops={'arrowstyle':'<->','lw':1.0,'color':red})
ax.text(q[0]+.12,q[1]+a+.09,r'$b_p$',ha='left',va='bottom',color=red)
# outer radius label positioned clear of dashed circle
ax.annotate(r'$2b_u$',xy=(-1.52,1.30),xytext=(-1.31,1.84),ha='right',color=blue,
            arrowprops={'arrowstyle':'-','lw':.7,'color':blue})
ax.set_aspect('equal')
ax.set_xlim(-2.10,3.85);ax.set_ylim(-2.08,2.13)
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'Matplotlib','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'},bbox_inches='tight',pad_inches=.05)
plt.close(fig)
