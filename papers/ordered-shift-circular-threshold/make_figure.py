from pathlib import Path
from math import sin, cos, pi
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

p=Path(__file__).resolve().parent
dark='#263236'
teal='#17645f'
muted='#c3ced1'
blue='#4c6281'
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.85),gridspec_kw={'width_ratios':[1.15,1]})
ax.set_xlim(-.35,4.35); ax.set_ylim(-1.3,1.52); ax.axis('off')
ax.set_title(r'Ordered shift cycle, $k=2$',fontsize=11,color=dark,pad=3)
# The two directed paths in S(5,2).
a=(0,0); b=(2,.70); c=(4,0); d=(1.34,-.70); e=(2.66,-.70)
def arrow(x,y,color):
    ax.add_patch(FancyArrowPatch(x,y,arrowstyle='-|>',mutation_scale=12,
            linewidth=1.5,color=color,shrinkA=5,shrinkB=5,zorder=2))
for x,y in [(a,b),(b,c)]: arrow(x,y,teal)
for x,y in [(a,d),(d,e),(e,c)]: arrow(x,y,blue)
for x,y in [a,b,c,d,e]:ax.plot(x,y,'o',color=dark,ms=5,zorder=3)
ax.text(-.06,.17,r'$(1,2)$',ha='center',va='bottom',fontsize=10,color=dark)
ax.text(2,.90,r'$(2,4)$',ha='center',va='bottom',fontsize=10,color=dark)
ax.text(4.05,.17,r'$(4,5)$',ha='center',va='bottom',fontsize=10,color=dark)
ax.text(d[0],-.87,r'$(2,3)$',ha='center',va='top',fontsize=10,color=dark)
ax.text(e[0],-.87,r'$(3,4)$',ha='center',va='top',fontsize=10,color=dark)
# Sparse circulant obstruction: step 1 and step 4, with one consecutive C5.
n=11
xy=[(cos(pi/2-2*pi*i/n),sin(pi/2-2*pi*i/n)) for i in range(n)]
bx.set_aspect('equal');bx.set_xlim(-1.24,1.24);bx.set_ylim(-1.17,1.27);bx.axis('off')
bx.set_title(r'$H_{11,2}$',fontsize=11,color=dark,pad=3)
def edge(i,j,col,lw,z):
    a,b=xy[i],xy[j]
    bx.plot([a[0],b[0]],[a[1],b[1]],color=col,lw=lw,zorder=z,solid_capstyle='round')
for i in range(n):edge(i,(i+4)%n,muted,.65,1)
for i in range(n):edge(i,(i+1)%n,muted,1.0,1)
for i in range(4):edge(i,i+1,teal,2.0,2)
edge(4,0,teal,2.0,2)
for i,(x,y) in enumerate(xy):
    bx.plot(x,y,'o',color=teal if i<=4 else dark,ms=4.8,zorder=3)
    bx.text(1.13*x,1.13*y,str(i),ha='center',va='center',fontsize=8,color=dark)
fig.subplots_adjust(left=.025,right=.985,bottom=.045,top=.88,wspace=.16)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Creator':'Matplotlib','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'Matplotlib'})
plt.close(fig)
