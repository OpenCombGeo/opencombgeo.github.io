from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4))
R=2**-.5
for j,(ax,color) in enumerate(zip(axs,['#137a87','#a45928']),1):
    ax.set_aspect('equal')
    ax.add_patch(Circle((0,0),R,fill=False,lw=1,ls='--',edgecolor='#a5adb3'))
    ax.annotate('',xy=(.94,0),xytext=(-.94,0),arrowprops={'arrowstyle':'->','lw':.8,'color':'#64748b'})
    ax.annotate('',xy=(0,.94),xytext=(0,-.82),arrowprops={'arrowstyle':'->','lw':.8,'color':'#64748b'})
    arc=np.linspace(0,np.pi/4,100)
    ax.plot(R*np.cos(arc),R*np.sin(arc),lw=4,color=color,solid_capstyle='round')
    ax.plot([0,R/np.sqrt(2)],[0,R/np.sqrt(2)],lw=.85,color=color,ls=':')
    ax.plot([0,R],[0,0],lw=.85,color=color,ls=':')
    ax.scatter([0],[0],s=9,color='#334155',zorder=4)
    for th in [0,np.pi/12,np.pi/6,np.pi/4]:
        ax.scatter([R*np.cos(th)],[R*np.sin(th)],s=24,c='white',edgecolors=color,lw=1.2,zorder=5)
    ax.text(.92,-.10,rf'$\mathrm{{Re}}\,z_{j}$',ha='left',va='top',fontsize=10,color='#475569')
    ax.text(-.06,.92,rf'$\mathrm{{Im}}\,z_{j}$',ha='right',va='bottom',fontsize=10,color='#475569')
    ax.text(.64,.62,rf'$A_{j}$',color=color,fontsize=12,weight='medium')
    ax.text(.23,.15,r'$\pi/4$',fontsize=9,color=color)
    ax.text(.3,-.15,r'$1/\sqrt{2}$',fontsize=9,color=color,ha='center')
    ax.set_xlim(-1.0,1.30); ax.set_ylim(-.9,1.12);ax.axis('off')
    ax.set_title(rf'Complex line $\mathbb{{C}}e_{j}$, $t=0$',fontsize=11,pad=1)
fig.text(.50,.5,'orthogonal\ncoordinate lines\n\n' + r'$d(A_1,A_2)=1$',ha='center',va='center',color='#334155',size=10)
fig.subplots_adjust(left=.025,right=.975,bottom=.03,top=.88,wspace=.55)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},facecolor='white')
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
plt.close(fig)
