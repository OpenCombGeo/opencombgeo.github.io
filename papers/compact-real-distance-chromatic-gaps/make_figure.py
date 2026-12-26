from pathlib import Path
from fractions import Fraction
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
k, p = 4, 2
n = (k-1)*p+1
a = Fraction(14,25)
allowed = list(range(p,n-p+1))
lengths = [a*j for j in allowed]
assert all(1 < d < k-1 for d in lengths)
edges = [(i,j) for i in range(n) for j in range(i+1,n)
         if p <= j-i <= n-p]
assert len(edges) == 14
for i in range(n):
    assert sum(i in e for e in edges) == 4

teal, ink, faint = '#17665c', '#243d43', '#a8b8b8'
fig, (ax, bx) = plt.subplots(1,2,figsize=(7.1,3.2),
                             gridspec_kw={'width_ratios':[1,1.3]})
angles = [math.pi/2 - 2*math.pi*i/n for i in range(n)]
pts = [(math.cos(t),math.sin(t)) for t in angles]
for i in range(n):
    j = (i+1)%n
    x,y=pts[i];u,v=pts[j]
    ax.plot([x,u],[y,v],color=faint,ls='--',lw=1,zorder=1)
for i,j in edges:
    x,y=pts[i];u,v=pts[j]
    ax.plot([x,u],[y,v],color=teal,lw=1.35,alpha=.72,zorder=2)
for i,(x,y) in enumerate(pts):
    ax.scatter([x],[y],s=56,color='white',edgecolor=teal,lw=1.5,zorder=4)
    ax.text(1.16*x,1.16*y,str(i),ha='center',va='center',fontsize=12,color=ink)
ax.set(xlim=(-1.36,1.36),ylim=(-1.38,1.35),aspect='equal')
ax.axis('off')
ax.set_title(r'Finite witness $n=7,\ p=2$',fontsize=12,color=ink,pad=3)
ax.text(0,-1.34,r'$\alpha=2,\quad \chi=4$',ha='center',va='top',fontsize=11,color=ink)

bx.set_title('Target distances and neighborhoods',fontsize=12,color=ink,pad=11)
bx.hlines(0, .88, 3.12,color=ink,lw=1.2)
for x in [1,3]:
    bx.vlines(x,-.16,.16,color=ink,lw=1.15)
    bx.text(x,-.26,str(x),ha='center',va='top',fontsize=11,color=ink)
for j,d in zip(allowed,lengths):
    x=float(d)
    bx.add_patch(Rectangle((x-.068,-.17),.136,.34,facecolor='#b9dbcf',
                           edgecolor=teal,lw=1,alpha=.85))
    bx.scatter([x],[0],s=32,color=teal,zorder=4)
    bx.text(x,.33,rf'${j}a$',ha='center',va='bottom',fontsize=11,color=ink)
bx.annotate('',xy=(1.03,-.76),xytext=(2.97,-.76),
            arrowprops={'arrowstyle':'<->','color':ink,'lw':1.1})
bx.text(2,-.91,r'$D\subset(1,3)$',ha='center',va='top',fontsize=12,color=ink)
bx.text(2,.97,r'$t_j+(E^\prime-E^\prime)\ \subset\ W_j$',
        ha='center',va='center',fontsize=11,color=ink)
bx.set(xlim=(.76,3.24),ylim=(-1.28,1.28))
bx.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.075,top=.88,wspace=.07)
fig.savefig(out/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=250,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
