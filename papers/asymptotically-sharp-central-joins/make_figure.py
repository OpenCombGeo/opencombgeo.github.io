import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon, Circle
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.6,3.55),gridspec_kw={'width_ratios':[1.1,1]})
ax=axs[0]
ax.add_patch(Ellipse((0,0),4.4,3.5,fill=False,edgecolor='#64748b',lw=1.5))
base=np.array([[-1.95,-.22],[1.95,.22]])
x1=np.array([-.62,1.58]); x2=np.array([1.62,1.01])
for tri in [[base[0],base[1],x1],[base[1],x1,x2],[base[0],x1,x2]]:
    ax.add_patch(Polygon(tri,closed=True,facecolor='#b7dbe0',alpha=.38,edgecolor='#287e96',lw=1.0))
ax.plot(base[:,0],base[:,1],color='#136f65',lw=2.5,zorder=6)
ax.plot([x1[0],x2[0]],[x1[1],x2[1]],color='#1c5e87',lw=1.6)
ax.scatter(*x1,s=35,c='#1c5e87',zorder=8);ax.scatter(*x2,s=35,c='#1c5e87',zorder=8)
ax.scatter(0,0,c='#334155',s=13,zorder=9)
ax.text(-.92,1.86,r'$x_1$'); ax.text(1.71,1.2,r'$x_2$'); ax.text(.05,-.17,r'$0$');ax.text(-1.75,-.53,r'$K\cap H$',color='#136f65');ax.text(-2.2,1.47,r'$K$',color='#64748b')
ax.set(xlim=(-2.55,2.55),ylim=(-1.95,2.05),aspect='equal');ax.axis('off')
ax=axs[1]
ax.axvspan(-2.5,0,color='#b5e0dc',alpha=.42)
ax.axvline(0,color='#64748b',ls='--',lw=1.3)
c=(-1,0);r=1
ax.add_patch(Circle(c,r,facecolor='#fbbf24',alpha=.15,edgecolor='#b7791f',lw=2))
for frac in [.25,.5]:
    ax.add_patch(Circle(c,r*frac,fill=False,ls='--',edgecolor='#9a5d15',lw=1.1))
ax.scatter(0,0,s=21,c='#334155');ax.text(.07,-.15,'0')
ax.scatter(*c,s=18,c='#b7791f');ax.text(-1.2,-.18,r'$c$')
ax.annotate('',xy=(.75,0),xytext=(.15,0),arrowprops={'arrowstyle':'->','color':'#64748b'});ax.text(.58,.14,r'$e$',color='#334155')
ax.text(-2.32,1.48,r'$f(y)\leq f(0)$',color='#136f65')
ax.text(-1.85,-1.34,r'$B(c,r)$',color='#9a5d15')
ax.set(xlim=(-2.5,1.15),ylim=(-1.8,1.8),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.95,bottom=.03,wspace=.07)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
