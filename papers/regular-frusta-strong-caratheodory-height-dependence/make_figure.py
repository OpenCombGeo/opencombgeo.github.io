"""Draw two frusta of the same regular polygonal pyramid (schematic)."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.linewidth':.7})
angle=np.pi/8+np.arange(8)*np.pi/4
base=np.stack([np.cos(angle),np.sin(angle)],axis=1)/np.cos(np.pi/8)
# An oblique orthographic projection; the two bodies use precisely the same map.
def project(u,z):
    return np.column_stack((u[:,0]+.30*u[:,1], .30*u[:,1]+1.65*z))
def panel(ax,h,label):
    bot=project(base,0); top=project((1-h)*base,h)
    apex=project(np.zeros((1,2)),1)[0]
    for i in range(8):
        q=np.array([bot[i],bot[(i+1)%8],top[(i+1)%8],top[i]])
        ax.add_patch(Polygon(q,closed=True,facecolor='#9cd5c9',edgecolor='#2a6f69',alpha=.38,lw=.8))
    for i in (0,3,4,7):
        ax.plot([top[i,0],apex[0]],[top[i,1],apex[1]],ls='--',lw=.8,color='#9e9e9e',zorder=1)
    ax.add_patch(Polygon(bot,closed=True,fill=False,edgecolor='#315d59',lw=.95,zorder=3))
    ax.add_patch(Polygon(top,closed=True,facecolor='#c4e7df',edgecolor='#215f58',lw=1,alpha=.90,zorder=4))
    ax.plot(apex[0],apex[1],'.',ms=4,color='#777777')
    ax.annotate('',xy=(1.34,1.65*h),xytext=(1.34,0),arrowprops={'arrowstyle':'<->','lw':1.05,'color':'#324644'})
    ax.text(1.43,1.65*h/2,label,va='center',ha='left',color='#324644',fontsize=12)
    ax.set_xlim(-1.35,1.76); ax.set_ylim(-.48,1.84); ax.set_aspect('equal'); ax.axis('off')
fig,axs=plt.subplots(1,2,figsize=(6.1,2.50))
panel(axs[0],.22,r'$h_s$'); panel(axs[1],.84,r'$h_d$')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.04)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220,metadata={'Software':'OpenCombGeo'})
