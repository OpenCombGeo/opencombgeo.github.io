"""Schematic of the two star factors and their auxiliary radial vectors."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parent
fig,axs=plt.subplots(1,3,figsize=(6.3,2.4),layout='constrained',gridspec_kw={'width_ratios':[1,1,1.08]})
ink='#253942'; colors=['#24796e','#be684a','#5266a4','#ad8b39']
m=4
theta=np.arange(1,m+1)*math.pi/(2*(m+1))
R=1/math.cos(math.pi/(4*(m+1)))
dirs=np.array([[-1.,0.],[0.,1.],[1.,0.],[0.,-1.]])
for k,ax in enumerate(axs[:2]):
    ab=R*np.cos(theta) if k==0 else R*np.sin(theta)
    for i,vec in enumerate(dirs):
        end=1.38*vec
        ax.plot([0,end[0]],[0,end[1]],lw=2.3,color='#bdcbc7',solid_capstyle='round')
        ax.scatter([end[0]],[end[1]],s=18,color=ink,zorder=3)
        dot=ab[i]*vec
        ax.scatter([dot[0]],[dot[1]],s=48,color=colors[i],zorder=4)
        label=1.65*vec
        ax.text(*label,str(i+1),ha='center',va='center',fontsize=11,color=colors[i],weight='bold')
    ax.scatter([0],[0],s=25,color=ink,zorder=5)
    ax.set_title('First star' if k==0 else 'Second star',fontsize=11,color=ink,pad=2)
    ax.text(0,-2.14,r'$a_i=R\cos\theta_i$' if k==0 else r'$b_i=R\sin\theta_i$',ha='center',va='center',fontsize=11,color=ink)
    ax.set(xlim=(-1.85,1.85),ylim=(-2.31,1.79),aspect='equal');ax.axis('off')
ax=axs[2]
ax.plot([0,1.16],[0,0],color='#bdcbc7',lw=1.2)
ax.plot([0,0],[0,1.16],color='#bdcbc7',lw=1.2)
ang=np.linspace(0,math.pi/2,120)
ax.plot(R*np.cos(ang),R*np.sin(ang),color='#bdcbc7',lw=1.1,ls='--')
for i,t in enumerate(theta):
    px,py=R*math.cos(t),R*math.sin(t)
    ax.plot([0,px],[0,py],color=colors[i],lw=1.3,alpha=.8)
    ax.scatter([px],[py],s=40,color=colors[i],zorder=3)
    ax.text(1.14*px,1.14*py,str(i+1),ha='center',va='center',fontsize=10,color=colors[i],weight='bold')
ax.text(.52,-.13,r'$a$',fontsize=12,ha='center',color=ink)
ax.text(-.09,.53,r'$b$',fontsize=12,ha='center',color=ink)
ax.set_title('Auxiliary vectors',fontsize=11,color=ink,pad=3)
ax.text(.53,-.25,r'$a_i^2+b_i^2=R^2$',ha='center',fontsize=10,color=ink)
ax.set(xlim=(-.19,1.2),ylim=(-.31,1.17),aspect='equal');ax.axis('off')
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=215,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
