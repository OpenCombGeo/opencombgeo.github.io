import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, FancyArrowPatch
from matplotlib.path import Path
import numpy as np
blue='#355c75'
red='#b25445'
orange='#bd8039'
fig,(left,right)=plt.subplots(1,2,figsize=(7.1,3.0),gridspec_kw={'width_ratios':[1,1.42]})
# Four topological petals; the loop meets every other loop only at the origin.
for deg in (45,135,225,315):
    a=np.deg2rad(deg)
    R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    base=np.array([[0,0],[.65,.46],[1.27,.53],[1.42,0],[1.27,-.53],[.65,-.46],[0,0]])
    verts=base@R.T
    left.add_patch(PathPatch(Path(verts,[Path.MOVETO]+[Path.CURVE4]*6),lw=2.1,facecolor='none',edgecolor=blue))
    endpoint=(np.array([1.42,0])@R.T)
    left.scatter(*endpoint,s=34,color=red,zorder=3)
left.scatter(0,0,s=45,color=blue,zorder=4)
left.text(0,-.17,'0',fontsize=10,color=blue,ha='center',va='top')
left.set_title('Four-circle topology',fontsize=11)
left.set_xlim(-1.32,1.32);left.set_ylim(-1.32,1.32);left.set_aspect('equal');left.axis('off')
# Schematic of the disjoint strands in one block; no crossings identified.
x0,x1=.18,2.50; xm=(x0+x1)/2
ys=[1.6,1.05,.50,-.05]
for i,y in enumerate(ys):
    right.plot([x0,x1],[y,y],color=blue,lw=2.15)
    right.scatter([x0,x1],[y,y],color=blue,s=26,zorder=4)
    right.text(x0-.11,y,str(i+1),ha='right',va='center',color=blue,fontsize=9.5)
def link(x,y1,y2,rad,c,style='solid',lw=1.5):
    right.add_patch(FancyArrowPatch((x,y1),(x,y2),connectionstyle=f'arc3,rad={rad}',arrowstyle='-',
                      linestyle=style,color=c,lw=lw,shrinkA=2,shrinkB=2,zorder=3))
link(x0,ys[0],ys[1],-.55,orange,'--')
link(x0,ys[2],ys[3],-.55,orange,'--')
link(x1,ys[0],ys[2],.40,orange,'--')
link(x1,ys[1],ys[3],.48,orange,'--')
# Representatives of opposite pairs, and opposite side midpoints.
link(x0,ys[0],ys[2],-.95,red,'-',1.6)
link(x1,ys[0],ys[1],-.55,red,'-',1.6)
link(xm,ys[0],ys[3],-.10,red,'-',1.5)
right.scatter([xm,xm],[ys[0],ys[3]],color=red,s=21,zorder=5)
right.text(x0,-.28,'$a_j$',ha='center',color=blue,fontsize=10)
right.text(xm,-.28,'$m_j$',ha='center',color=blue,fontsize=10)
right.text(x1,-.28,'$b_j$',ha='center',color=blue,fontsize=10)
right.text(x0-.32,1.88,'$P$',ha='center',color=orange,fontsize=11)
right.text(x1+.32,1.88,'$R$',ha='center',color=orange,fontsize=11)
right.text(1.34,-.53,'dashed: paired moves',ha='center',fontsize=8.5,color=orange)
right.text(1.34,-.72,'red: three longer shortcuts',ha='center',fontsize=8.5,color=red)
right.set_title('One buffered block',fontsize=11)
right.set_xlim(-.48,3.08);right.set_ylim(-.84,2.1);right.set_aspect('equal');right.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.90,bottom=.01,wspace=.07)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
