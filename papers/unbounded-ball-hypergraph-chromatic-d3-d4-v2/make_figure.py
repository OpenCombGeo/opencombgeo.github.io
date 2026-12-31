from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif'})
fig=plt.figure(figsize=(10.5,4.0))
ax1=fig.add_subplot(131); ax2=fig.add_subplot(132); ax3=fig.add_subplot(133,projection='3d')
green='#226a60'; gold='#b08039'; grey='#9baeb0'
x=np.array([.5,1.3,1.7,2.3,2.7,3.2,3.6,4.05,4.65,5.1])
y=np.array([.7,1.2,2.45,3.0,2.15,3.25,2.7,1.55,3.9,4.5])
selected=(x>1.55)&(x<3.8)&(y>2.0)&(y<3.4)
ax1.add_patch(Rectangle((1.55,2),2.25,1.4,edgecolor=green,facecolor='#e1ece8',lw=1,alpha=.9))
ax1.scatter(x[~selected],y[~selected],c=grey,s=25,zorder=3)
ax1.scatter(x[selected],y[selected],c=green,s=28,zorder=3)
ax1.set_xlim(.0,5.7);ax1.set_ylim(.3,4.9);ax1.set_aspect('equal');ax1.set_title('Rectangle trace',fontsize=11)
# Monotone dilation of vertical gaps for the selected block.
yn=y.copy()
inside=(y>2.0)&(y<3.4)
yn[inside]=2.65+.13*(y[inside]-2.65)
yn[y<2]=.70+.14*(y[y<2]-1)
yn[y>3.4]=4.55+.10*(y[y>3.4]-4.2)
ax2.add_patch(Ellipse((2.675,2.65),2.18,.92,edgecolor=green,facecolor='#e1ece8',lw=1,alpha=.9))
ax2.scatter(x[~selected],yn[~selected],c=grey,s=25,zorder=3)
ax2.scatter(x[selected],yn[selected],c=green,s=28,zorder=3)
ax2.set_xlim(.0,5.7);ax2.set_ylim(.3,4.9);ax2.set_aspect('equal');ax2.set_title('Separated rows; ellipse',fontsize=11)
for a in [ax1,ax2]:
  a.spines[['top','right']].set_visible(False)
  a.tick_params(left=False,bottom=False,labelleft=False,labelbottom=False)
  a.set_xlabel('x',fontsize=9);a.set_ylabel('y',fontsize=9,rotation=0,labelpad=8)
xx,yy=np.meshgrid(np.linspace(-1,1,25),np.linspace(-1,1,25));zz=(xx**2-yy**2)/2
ax3.plot_surface(xx,yy,zz,alpha=.23,color=green,edgecolor='#aec4bb',linewidth=.25,rstride=3,cstride=3)
xp=(x-2.675)/2.5;yp=(yn-2.65)/2.0;zp=(xp**2-yp**2)/2
ax3.scatter(xp[~selected],yp[~selected],zp[~selected],c=grey,s=20,depthshade=False)
ax3.scatter(xp[selected],yp[selected],zp[selected],c=green,s=27,depthshade=False)
ax3.set_title('Quadratic saddle lift',fontsize=11)
ax3.set_axis_off();ax3.view_init(elev=27,azim=-59)
fig.subplots_adjust(left=.04,right=.98,bottom=.10,top=.88,wspace=.15)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight')
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
