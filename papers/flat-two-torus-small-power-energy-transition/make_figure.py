import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Arc
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(6.3,2.55),layout='constrained')
for ax,k,title,lab in zip(axs,[4,6],['Square Voronoi cell','Regular hexagonal Voronoi cell'],['$M_*=\\pi$,  $c_*=\\log 2$','$M_*=2\\pi/3$,  $c_*=\\log 3$']):
    ang=np.arange(k)*2*np.pi/k-np.pi/k
    xy=np.c_[np.cos(ang),np.sin(ang)]/np.cos(np.pi/k)
    ax.add_patch(Polygon(xy,closed=True,facecolor='#e8f1f3',edgecolor='#405665',linewidth=1.2))
    ax.plot(xy[:2,0],xy[:2,1],color='#da743a',lw=3)
    ax.plot(xy[k//2:k//2+2,0],xy[k//2:k//2+2,1],color='#da743a',lw=3)
    for pt in xy[:2]: ax.plot([0,pt[0]],[0,pt[1]],ls='--',color='#6a7175',lw=1)
    ax.add_patch(Arc((0,0),.78,.78,theta1=-180/k,theta2=180/k,color='#da743a',lw=1.4))
    ax.scatter([0],[0],s=9,color='#405665')
    ax.text(.53,0,'$2\\pi/'+str(k)+'$',ha='center',va='center',fontsize=9)
    ax.set(xlim=(-1.5,1.5),ylim=(-1.45,1.45),aspect='equal',title=title)
    ax.text(0,-1.30,lab,ha='center',va='center')
    ax.axis('off')
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

