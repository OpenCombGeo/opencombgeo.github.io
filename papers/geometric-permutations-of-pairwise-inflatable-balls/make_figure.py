from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import rcParams
root=Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Serif','pdf.fonttype':42,'font.size':9})
a=1001/1000
P=[(-a,0),(a,0),(0,math.sqrt(3)*a)]
fig,axes=plt.subplots(1,3,figsize=(8,2.52))
for ax,u,order in zip(axes,[(1,0),(.8,.6),(.8,-.6)],['A  C  B','A  B  C','C  A  B']):
    v=(-u[1],u[0])
    proj=[x*v[0]+y*v[1] for x,y in P]
    b=(max(proj)+min(proj))/2
    left,right=-2.9,3.8
    for (x,y),label in zip(P,'ABC'):
        ax.add_patch(Circle((x,y),1,edgecolor='#1c3442',facecolor='#f1f5f4',lw=1.1))
        ax.text(x,y-.05,label,va='center',ha='center',color='#1c3442',fontsize=11,
                bbox=dict(facecolor='#f1f5f4',edgecolor='none',pad=.3),zorder=4)
    q=lambda t:(b*v[0]+t*u[0],b*v[1]+t*u[1])
    p0,p1=q(left),q(right)
    ax.plot([p0[0],p1[0]],[p0[1],p1[1]],color='#00746f',lw=1.5,zorder=3)
    # Place the arrow where the line first enters a short central window.
    x=1.78
    t=(x-b*v[0])/u[0]
    ax.annotate('',xy=q(t),xytext=q(t-.38),arrowprops=dict(arrowstyle='-|>',lw=1.45,mutation_scale=12,color='#00746f'),zorder=5)
    ax.set_xlim(-2.32,2.32);ax.set_ylim(-1.25,2.99);ax.set_aspect('equal')
    ax.set_title(order,loc='center',fontsize=11,pad=2)
    ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.02,wspace=.07)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(root/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

