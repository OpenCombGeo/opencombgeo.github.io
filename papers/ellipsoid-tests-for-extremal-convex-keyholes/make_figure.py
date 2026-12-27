"""Generate the three panels in Figure 1. No numerical claim depends on them."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':9,'font.family':'serif','axes.titlesize':9,
                     'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,axs=plt.subplots(1,3,figsize=(8.55,2.50),gridspec_kw={'width_ratios':[1,1,1.15]})
theta=np.linspace(0,2*np.pi,1001); co=np.cos(theta); si=np.sin(theta)
b=.75; D=1-b
colors=('#246968','#9b4e29')
for j,(ax,title) in enumerate(zip(axs[:2],['Ellipse','Fourth-order contact'])):
    ax.plot(co,si,color='#777777',ls=(0,(3,3)),lw=1.1,zorder=1)
    if j==0:
        X,Y=co,b*si
    else:
        H=1-D*si**4
        Hp=-4*D*si**3*co
        X,Y=H*co-Hp*si,H*si+Hp*co
    ax.fill(X,Y,facecolor=colors[j],alpha=.09,zorder=2)
    ax.plot(X,Y,color=colors[j],lw=1.9,zorder=3)
    ax.plot([-1,1],[0,0],lw=.7,color='#888888',zorder=2)
    ax.scatter([-1,1],[0,0],s=17,c='#172e30',zorder=4)
    ax.set_aspect('equal'); ax.set_xlim(-1.12,1.12);ax.set_ylim(-1.1,1.1);ax.axis('off')
    ax.set_title(title,pad=3)
ax=axs[2];al=np.linspace(0,np.pi/2,300);s2=np.sin(al)**2
E=(1-b*b)/(1+np.sqrt(1-(1-b*b)*s2))
ax.plot(al,E,color=colors[0],lw=2,label='Ellipse')
ax.plot(al,D*s2,color=colors[1],lw=2,ls='--',label='Fourth-order')
ax.scatter([0],[E[0]],s=15,c=colors[0],zorder=5);ax.scatter([0],[0],s=15,c=colors[1],zorder=5)
ax.set_xlim(-.025,np.pi/2);ax.set_ylim(-.014,.29)
ax.set_xticks([0,np.pi/4,np.pi/2],[r'$0$',r'$\pi/4$',r'$\pi/2$'])
ax.set_yticks([0,.1,.2],['0','0.1','0.2']);ax.set_xlabel(r'Normal angle $\theta$',labelpad=1)
ax.set_title(r'$(1-h(\theta))/\sin^2\theta$',pad=5)
for s in ('right','top'): ax.spines[s].set_visible(False)
ax.tick_params(length=3,pad=3);leg=ax.legend(loc='lower right',bbox_to_anchor=(1.03,-.01),frameon=True,fontsize=7.6,framealpha=.97);leg.get_frame().set_linewidth(0)
fig.subplots_adjust(left=.01,right=.983,top=.81,bottom=.18,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Circumcontacts and the scaled support deficit','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=215,facecolor='white')
