from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Serif','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'width_ratios':[1.08,1.3]})
ax=axs[0]
tri=np.array([[0,0],[1.55,0],[.65,.53]])
levels=[0,.5,1]
dy=1.28
for p in tri:
 ax.plot([p[0],p[0]],[p[1],p[1]+dy],color='#aaaaaa',lw=.8,zorder=1)
for z in levels:
 u=tri+np.array([0,dy*z])
 ax.add_patch(Polygon(u,closed=True,facecolor='#dceae8',edgecolor='#004646',lw=1,alpha=.72,zorder=2))
 pts=np.vstack([u,(u+np.roll(u,1,axis=0))/2])
 ax.scatter(pts[:,0],pts[:,1],s=16,color='#1e4240',zorder=3)
 ax.text(1.68,dy*z+.04,rf'$z={z:g}$' if z!=.5 else r'$z=1/2$',va='center',fontsize=9)
# vertical dimension of a copy
x=-.19; zlo=.30*dy; zhi=.70*dy
ax.annotate('',xy=(x,zhi),xytext=(x,zlo),arrowprops={'arrowstyle':'<->','lw':1.4,'color':'#925d27'})
ax.text(x-.09,(zlo+zhi)/2,r'$\lambda<1/2$',rotation=90,ha='center',va='center',color='#925d27',fontsize=9)
ax.set_xlim(-.48,2.2);ax.set_ylim(-.12,1.93);ax.set_aspect('equal');ax.axis('off')
ax.set_title('(a) Three test levels',fontsize=11,pad=4)
ax=axs[1]
ax.set_title('(b) The ratio $1/2$',fontsize=11,pad=4)
y=.52
ax.plot([11.7,20.3],[y,y],color='#b4b4b4',lw=.8,zorder=1)
for m in range(12,21):
 c='#004646' if m<18 else '#925d27'
 ax.scatter(m,y,s=78,marker='o' if m<18 else 's',facecolor=c,edgecolor=c,zorder=3)
 ax.text(m,y-.14,str(m),ha='center',fontsize=9)
ax.text(14.5,y+.17,'Finite witness',ha='center',color='#004646',fontsize=10)
ax.text(19,y+.17,'No finite witness',ha='center',color='#925d27',fontsize=9)
ax.text(16,.12,'Number of copies $m$',ha='center',fontsize=10)
ax.set_xlim(11.25,20.75);ax.set_ylim(0,1);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.89,bottom=.04,wspace=.12)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})

