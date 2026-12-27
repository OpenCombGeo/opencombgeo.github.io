"""Planar critical simplex and its circle of unoriented line directions."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42,'ps.fonttype':42})
def unit(deg):
 t=np.deg2rad(deg);return np.array([np.cos(t),np.sin(t)])
fig,ax=plt.subplots(1,2,figsize=(6.6,2.52),gridspec_kw={'wspace':.23})
ink='#174e50'; rust='#a05536'; gray='#5e6973'; colors=[ink,rust,'#596b9b']
for z in ax:z.set_aspect('equal');z.axis('off')
w=2*unit(np.array([90,210,330])).T
# Adjacent tips are distance 2 from the origin. Their joining lines are tangent to the ball.
ax[0].fill(*w.T,color='#f2eee5',zorder=1);ax[0].plot(*np.vstack([w,w[0]]).T,color=ink,lw=1.4)
circle=unit(np.linspace(0,360,600));ax[0].fill(*circle,color='#e0eeeb',zorder=2);ax[0].plot(*circle,color=ink,lw=.85)
ax[0].plot([0,0],[0,2],ls=':',lw=.8,c=gray);ax[0].scatter([0],[0],s=7,c=ink,zorder=3)
for i,(x,y) in enumerate(w):
 ax[0].scatter([x],[y],s=22,c=colors[i],zorder=4)
 ax[0].annotate(r'$2w_'+str(i+1)+'$',(x,y),xytext=([(9,0),(-6,-9),(6,-9)][i]),textcoords='offset points',ha=('right' if i==1 else 'left'),fontsize=10)
ax[0].text(.14,1.35,r'$R=2$',fontsize=9)
ax[0].set_xlim(-2.25,2.25);ax[0].set_ylim(-1.38,2.30)
# Parameter phi on RP^1 is doubled in this plot: each open 60-degree window is one third of the circle.
angles=[90,210,330];centers=[90,210,330]
for i,mid in enumerate(centers):
 xy=unit(np.linspace(mid-60,mid+60,180));ax[1].plot(*xy,color=colors[i],lw=3)
 xy=unit(mid);ax[1].scatter(*xy,s=21,color=colors[i],zorder=4)
 ax[1].text(*(1.22*xy),r'$w_'+str(i+1)+'$',ha='center',va='center',color=colors[i])
 xy=unit(mid+60);ax[1].scatter(*xy,s=32,color='white',edgecolors=gray,linewidths=.85,zorder=5)
ax[1].text(0,.09,'line directions',ha='center',color='#303a3e')
ax[1].text(0,-.12,r'$\varphi\ \mathrm{mod}\ 180^\circ$',fontsize=9,ha='center',color='#303a3e')
ax[1].set_xlim(-1.55,1.55);ax[1].set_ylim(-1.27,1.44)
fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
