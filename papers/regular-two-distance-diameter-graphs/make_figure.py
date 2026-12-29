"""Render the diagonal entries of the inverses of three Cartan matrices."""
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(9.0,1.93))
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
ink='#1b3444'
teal='#007369'
for l,x0 in ((6,2.4),(7,8.35),(8,15.25)):
    xy=[(x0,0),(x0,1.13)]+[(x0+x,0) for x in (-1,-2)]+[(x0+i,0) for i in range(1,l-3)]
    C=[[F(2*(i==j)) for j in range(l)]+[F(i==j) for j in range(l)] for i in range(l)]
    for i in range(1,l):
        j=0 if i in (1,2,4) else i-1
        C[i][j]=C[j][i]=-1
        ax.plot(*zip(xy[i],xy[j]),lw=1.6,color=ink,zorder=1)
    for i in range(l):
        C[i]=[x/C[i][i] for x in C[i]]
        for j in range(l):
            if j!=i:
                C[j]=[a-C[j][i]*b for a,b in zip(C[j],C[i])]
    for i,(x,y) in enumerate(xy):
        d=C[i][l+i]
        col=teal if d<=2 else ink
        ax.scatter(x,y,s=63 if d<=2 else 38,facecolor=teal if d<=2 else 'white',edgecolor=col,zorder=2,lw=1.6)
        ax.text(x+.34 if i==1 else x,y+.02 if i==1 else -.66,'$'+str(d)+'$',fontsize=12,ha='left' if i==1 else 'center',va='center',color=col)
    ax.text(x0+(l-6)/2,-1.62,'$E_{%s}$'%l,fontsize=15.5,color=ink,ha='center',va='center')
for x in (5.33,12.25):
    ax.plot([x,x],[-1.95,1.51],color='#c7d7d6',lw=.8)
ax.set_xlim(-.15,19.8)
ax.set_ylim(-2.2,1.82)
ax.set_axis_off()
fig.savefig('figure-1.png',dpi=240)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
