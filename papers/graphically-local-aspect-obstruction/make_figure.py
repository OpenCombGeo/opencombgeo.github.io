import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig,ax=plt.subplots(figsize=(6.1,2.7))
ax.set_aspect('equal')
ax.axis('off')
# A schematic of two clouds in a binary instance (not an ambient realization).
def tree(x0,sign,col):
    nodes=[(x0,0),(x0+sign*.8,.60),(x0+sign*.8,-.60),
           (x0+sign*1.65,.90),(x0+sign*1.65,.30),
           (x0+sign*1.65,-.30),(x0+sign*1.65,-.90)]
    for i,j in [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)]:
        ax.plot([nodes[i][0],nodes[j][0]],[nodes[i][1],nodes[j][1]],color=col,lw=1.5,zorder=2)
    for i,p in enumerate(nodes):
        ax.scatter(*p,s=76 if i==0 else 31,color=col,zorder=4)
    return nodes
blue='#355c75'; red='#b25445'
x=tree(.25,1,blue); y=tree(5.05,-1,blue)
for l,xx in [('x',.25),('y',5.05)]:
    ax.text(xx,0.17,r'$'+l+'$',ha='center',va='bottom',fontsize=12,color=blue)
ax.plot([x[4][0],y[4][0]],[x[4][1],y[4][1]],color=red,lw=2.2,zorder=3)
ax.scatter(*x[4],s=42,color=red,zorder=5);ax.scatter(*y[4],s=42,color=red,zorder=5)
ax.text((x[4][0]+y[4][0])/2,.47,r'$d_X(x,y)$',ha='center',va='bottom',fontsize=11,color=red)
ax.text(x[4][0]-.05,.08,r'$x+\eta e_{\{x,y\}}$',ha='right',va='top',fontsize=9.4,color=red)
ax.text(y[4][0]+.05,.08,r'$y+\eta e_{\{x,y\}}$',ha='left',va='top',fontsize=9.4,color=red)
ax.text(1.05,1.30,'Tree at $x$',ha='center',fontsize=10,color=blue)
ax.text(4.25,1.30,'Tree at $y$',ha='center',fontsize=10,color=blue)
ax.text(2.65,-1.23,'Cross edge between matching leaves',ha='center',fontsize=9.5,color=red)
ax.set_xlim(-.15,5.45); ax.set_ylim(-1.5,1.5)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
