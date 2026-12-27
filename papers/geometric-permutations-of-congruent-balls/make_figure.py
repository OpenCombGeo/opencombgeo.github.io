"""Draw two realized orders, and the necessary angular order at a four-ball pin."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc
from math import cos,sin,pi
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8.0,2.52),gridspec_kw={'width_ratios':[1.9,1]})
fig.subplots_adjust(left=.018,right=.978,bottom=.07,top=.81,wspace=.10)
a=axs[0]; a.set_aspect('equal');a.axis('off');a.set_xlim(-1.6,7.15);a.set_ylim(-1.98,2.03)
for (x,y),label in [((0,-1),'A'),((0,1),'B'),((3,0),'C'),((6,0),'D')]:
 a.add_patch(Circle((x,y),1,facecolor='#f6f7f5',edgecolor='#45545a',lw=1.1));a.text(x,y if not y==0 else .03,label,ha='center',va='center',fontweight='bold',bbox=dict(facecolor='#f6f7f5',alpha=.9,edgecolor='none',pad=.3),zorder=4)
for m,col,s in [(.138,'#116a70','-'),(-.138,'#ad5938','--')]:
 a.plot([-1.5,7.08],[-1.5*m,7.08*m],s,color=col,lw=1.4);a.annotate('',xy=(7.09,7.09*m),xytext=(6.79,6.79*m),arrowprops={'arrowstyle':'->','color':col,'lw':1.4})
a.set_title('(a) Two orders, one switched pair',fontsize=10,loc='left',pad=6)
a=axs[1];a.axis('off');a.set_aspect('equal');a.set_xlim(-1.24,1.3);a.set_ylim(-.19,1.22)
for ang,txt,col in [(8,r'$n_j$','#116a70'),(55,r'$-n_i$','#ad5938'),(105,r'$-n_l$','#ad5938'),(160,r'$n_k$','#116a70')]:
 u=cos(ang*pi/180);v=sin(ang*pi/180); a.annotate('',xy=(u,v),xytext=(0,0),arrowprops={'arrowstyle':'->','color':col,'lw':1.7}); a.text(1.09*u,1.08*v,txt,ha='center',va='center',fontsize=10)
a.add_patch(Arc((0,0),.9,.9,theta1=8,theta2=160,color='#969c99',lw=.8,ls=':'));a.set_title('(b) Normals at a pin',fontsize=10,loc='left',pad=6)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None});fig.savefig(p/'figure-1.png',dpi=180)
