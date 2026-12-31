"""A Euclidean matching block and the far-pair matrix, computed from the coordinates."""
from datetime import datetime,timezone
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from fractions import Fraction as Q
out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,3.35))
ink,teal,coral='#20384f','#00786d','#ac4627'
ax.axis('off');ax.set_aspect('equal')
fig.subplots_adjust(left=0,bottom=0,right=1,top=1)
ax.set(xlim=(-.28,3.05),ylim=(-.30,1.26))
def label(x,y,t,col=ink,size=12):
    ax.text(x,y,t,ha='center',va='center',color=col,size=size)
levels=[Q(5-i,5) for i in range(1,6)]
for x,col,l,side in [(0,teal,'a',-1),(1,coral,'b',1)]:
    ax.plot([x,x],[0,.8],lw=17,solid_capstyle='round',color=col,alpha=.16)
    for i,y in enumerate(levels,1):
        ax.scatter(x,float(y),color=col,ec='white',s=87,zorder=3)
        label(x+side*.15,float(y),'$'+l+'_'+str(i)+'$',col)
for i,y in enumerate(levels):
    label(1.59,.8-.2*i,f'$a_{i+1}$',teal)
    for j,z in enumerate(reversed(levels)):
        far=1+(y-z)**2>1
        assert far==(i+j!=4)
        if not i:label(1.8+.2*j,1.0,f'$b_{5-j}$',coral)
        if not far:ax.plot([0,1],[float(y)]*2,color=ink,lw=1.6,zorder=1)
        x,h=1.8+.2*j,.8-.2*i
        ax.add_patch(FancyBboxPatch((x-.093,h-.093),.186,.186,boxstyle='round,pad=0,rounding_size=0.018',lw=0,fc=ink if far else '#e4efed'))
        label(x,h,str(int(far)),'white' if far else ink)
label(.5,-.17,'Unit-distance matching',size=13)
label(2.2,-.17,'Far pairs',size=13)
ax.annotate('',(0,1),(1,1),arrowprops=dict(arrowstyle='<->',color=ink))
label(.5,1.09,'$1$')
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp},bbox_inches='tight',pad_inches=.03)
fig.savefig(out/'figure-1.png',dpi=200,bbox_inches='tight',pad_inches=.03)
