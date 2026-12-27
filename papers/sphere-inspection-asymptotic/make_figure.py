import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','font.size':11})
p=Path(__file__).resolve().parent
u=np.sqrt((5-np.sqrt(17))/2); t=np.arctan(u); theta=2*t
lo=-np.pi/2+theta; hi=3*np.pi/2-theta
a=np.linspace(lo,hi,400); xy=np.array([np.cos(a),np.sin(a)])
col='#276a63'; secondary='#7a5a36'; faint='#7d8b8b'
fig,axs=plt.subplots(1,2,figsize=(7.8,3.55),gridspec_kw={'width_ratios':[1,1.3]})
ax=axs[0]; ax.add_patch(Circle((0,0),1,facecolor='#e9efee',edgecolor=faint,linestyle='--',linewidth=1))
ax.plot(xy[0],xy[1],color=col,lw=2.3)
ax.plot([u,xy[0,0]],[-1,xy[1,0]],color=col,lw=2.3)
ax.plot([-u,xy[0,-1]],[-1,xy[1,-1]],color=col,lw=2.3)
ax.plot([-1.15,1.15],[-1,-1],ls=':',lw=1,color=secondary)
ax.plot([0,0],[-1.05,0],ls=':',lw=.8,color=faint)
ax.scatter([-u,u],[-1,-1],s=22,color=col,zorder=6)
ax.scatter(xy[0,[0,-1]],xy[1,[0,-1]],s=15,color=col,zorder=6)
ax.scatter([0],[0],s=10,color=faint)
ax.text(-u-.025,-1.13,r'$(-u,-1)$',ha='center',va='top',fontsize=10)
ax.text(u+.025,-1.13,r'$(u,-1)$',ha='center',va='top',fontsize=10)
ax.text(.03,.07,r'$0$',color=faint,fontsize=10)
ax.text(0,.35,r'$B_2$',ha='center',color=col)
ax.set(xlim=(-1.30,1.30),ylim=(-1.48,1.12));ax.set_aspect('equal'); ax.axis('off');ax.set_title('Planar inspection path',pad=10)
ax=axs[1]
# Choose orthogonal two-dimensional subspace cartoons, translated apart for visibility.
# Curve shapes themselves mirror the left panel, not a purported planar embedding.
scale=.63
def block(center,color):
 x,y=center; xy1=scale*xy+np.array([[x],[y]])
 ax.add_patch(Circle(center,scale,edgecolor=faint,facecolor='#f1f5f4',lw=.8,ls='--'))
 ax.plot(xy1[0],xy1[1],lw=2.2,color=color)
 L=(x-u*scale,y-scale);R=(x+u*scale,y-scale)
 ax.plot([R[0],xy1[0,0]],[R[1],xy1[1,0]],lw=2.2,color=color)
 ax.plot([L[0],xy1[0,-1]],[L[1],xy1[1,-1]],lw=2.2,color=color)
 ax.scatter([L[0],R[0]],[L[1],R[1]],s=18,color=color,zorder=5)
 return L,R
L,R=block((-1.02,.08),col); L2,R2=block((1.02,.08),secondary)
ax.plot([R[0],L2[0]],[R[1],L2[1]],lw=1.6,color='#555555',ls='--')
ax.annotate('',xy=(L2[0]-.04,L2[1]),xytext=(R[0]+.04,R[1]),arrowprops=dict(arrowstyle='->',color='#555555',lw=1.25,ls='--'))
ax.text((R[0]+L2[0])/2,R[1]-.14,'bridge',ha='center',va='top',fontsize=10)
ax.text(-1.02,.09,r'$E_i$',color=col,ha='center');ax.text(1.02,.09,r'$E_{i+1}$',color=secondary,ha='center')
ax.text(0,-1.04,r'$E_i\perp E_{i+1}$',ha='center',fontsize=11)
ax.set(xlim=(-1.82,1.82),ylim=(-1.36,1.02)); ax.set_aspect('equal');ax.axis('off');ax.set_title('Joining orthogonal copies',pad=10)
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.89,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
