from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family':'DejaVu Serif','font.size':10,
    'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
    'axes.spines.top':False,'axes.spines.right':False,
})
teal='#116d69'; blue='#36688d'; orange='#a95627'; grey='#626e76'
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[1.45,1]})
# Representative endpoint p=7, n=15, with two congruent counts a=2 and a+p=9.
# The displayed spacing is illustrative, not an assertion of a realizable sign matrix.
ax.plot([0,13],[0,0],color=grey,lw=1.1)
for x in [0,2,9,13]:
    ax.plot([x,x],[-.045,.045],color=grey,lw=1)
ax.scatter([2,9],[0,0],color=[orange,teal],s=42,zorder=3)
ax.annotate('',xy=(9,.34),xytext=(2,.34),arrowprops={'arrowstyle':'<->','color':grey,'lw':1.1})
ax.text(5.5,.40,r'$p$',ha='center',color=grey)
ax.text(0,-.17,r'$0$',ha='center',va='top')
ax.text(2,-.17,r'$a$',ha='center',va='top',color=orange)
ax.text(9,-.17,r'$a+p$',ha='center',va='top',color=teal)
ax.text(13,-.17,r'$n-2$',ha='center',va='top')
ax.text(2,.10,'Low',ha='center',color=orange)
ax.text(9,.10,'High',ha='center',color=teal)
ax.text(6.5,-.51,r'Pair counts: $0\leq q_{ij}\leq n-2<2p$',ha='center',color=grey)
ax.text(6.5,.79,'(a) Congruent triangle counts',ha='center',fontweight='bold',fontsize=10)
ax.set(xlim=(-1.0,14.2),ylim=(-.72,.92));ax.axis('off')
# Mixed triangle: actual sign +1, low edge is an internal exception.
coords=[(-.86,-.42),(.86,-.42),(0,1.00)]
for (u,v,col,label,offset) in [
    (0,1,orange,r'$M=-1$',(0,-.23)),
    (0,2,teal,r'$M=+1$',(-.31,.10)),
    (1,2,teal,r'$M=+1$',(.31,.10)),
]:
    x1,y1=coords[u]; x2,y2=coords[v]
    bx.plot([x1,x2],[y1,y2],color=col,lw=2,ls='--' if col==orange else '-')
    bx.text((x1+x2)/2+offset[0],(y1+y2)/2+offset[1],label,color=col,ha='center',va='center',fontsize=9)
for (x,y),name in zip(coords,['i','j','k']):
    bx.add_patch(Circle((x,y),.065,fc=blue,ec='white',lw=.8,zorder=3))
    bx.text(x+(.10 if x>=0 else -.10),y+(.10 if y>.5 else -.08),rf'$ {name} $',ha='left' if x>=0 else 'right',va='bottom' if y>.5 else 'top')
bx.text(0,.05,r'$T_{ijk}=+1$',ha='center',color=blue,fontsize=9)
bx.text(0,-.94,'At least one internal exception',ha='center',color=grey,fontsize=9)
bx.text(0,1.48,'(b) A mixed triangle',ha='center',fontweight='bold',fontsize=10)
bx.set(xlim=(-1.52,1.52),ylim=(-1.1,1.65),aspect='equal');bx.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.16)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
