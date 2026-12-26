from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle

p=Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family':'DejaVu Serif', 'mathtext.fontset':'stix',
    'font.size':10, 'pdf.fonttype':42, 'savefig.dpi':180
})

def threshold(theta, beta):
    # Evaluate the one-variable expression on a deterministic dense grid.
    # This is an illustration, not a proof or a numerical certificate.
    psi=np.linspace(theta-beta,theta+beta,5001)
    b=(np.cos(beta)-np.cos(theta)*np.cos(psi))/np.sin(theta)
    numerator=np.maximum(0,np.sin(psi)**2-b*b)
    val=np.pi*numerator/(psi-np.sin(psi)*np.cos(psi))
    i=int(np.argmax(val))
    return float(val[i]),np.cos(psi[i]),b[i]

fig,(ax,ay)=plt.subplots(1,2,figsize=(6.3,2.95),
                         gridspec_kw={'width_ratios':[1,1.08]})
fig.subplots_adjust(left=.025,right=.97,bottom=.18,top=.94,wspace=.31)
theta,beta=np.pi/3,np.pi/6
psi=np.linspace(theta-beta,theta+beta,301)
arc=np.column_stack([np.cos(psi),np.sin(psi)])
ax.add_patch(Circle((0,0),1,edgecolor='#839095',
                    facecolor='#fafafa',linewidth=1.1))
ax.add_patch(Polygon(arc,closed=True,facecolor='#d9e3eb',
                     edgecolor='#31596b',linewidth=1.5))
ax.axhline(0,color='#c1c9ca',linewidth=.75)
ax.axvline(0,color='#c1c9ca',linewidth=.75)
ax.text(1.11,-.06,r'$a$',ha='center',va='center',fontsize=12)
ax.text(-.06,1.10,r'$b$',ha='center',va='center',fontsize=12)
e=np.array([np.cos(theta),np.sin(theta)])
ax.annotate('',xy=e,xytext=(0,0),
            arrowprops=dict(arrowstyle='->',color='#596b75',lw=1.3))
ax.text(e[0]+.03,e[1]+.09,r'$y$',ha='left',va='bottom',fontsize=11)
t=np.linspace(0,theta,80)
ax.plot(.24*np.cos(t),.24*np.sin(t),color='#596b75',lw=.8)
ax.text(.31*np.cos(theta/2),.31*np.sin(theta/2),r'$\theta$',
        ha='left',va='bottom',fontsize=11)
_,a0,b0=threshold(theta,beta)
ax.scatter(a0,b0,s=28,color='#a96338',zorder=4)
ax.annotate(r'$K_{\theta,\beta}$', xy=(.60,.79), xytext=(.90,1.10),
            color='#31596b',ha='center',va='center',fontsize=11,
            arrowprops=dict(arrowstyle='-',lw=.8,color='#31596b'))
ax.annotate(r'$(a_*,b_*)$',xy=(a0,b0),xytext=(.07,.57),
            ha='center',va='center',color='#a96338',
            arrowprops=dict(arrowstyle='-',lw=.8,color='#a96338'))
ax.set(xlim=(-1.10,1.23),ylim=(-1.10,1.20),aspect='equal')
ax.axis('off')

s=np.linspace(.075,.94,150)
for theta,col,sty in [(np.pi/4,'#31596b','-'),
                      (np.pi/3,'#a96338','--'),
                      (5*np.pi/12,'#626168','-.')]:
    vals=np.array([threshold(theta,float(t*theta))[0] for t in s])
    deg=int(round(np.degrees(theta)))
    ay.plot(s,vals,color=col,linestyle=sty,lw=1.6,
            label=rf'$\theta={deg}^\circ$')
ay.set_yscale('log')
ay.set_xlim(.05,.97)
ay.set_xlabel(r'$\beta/\theta$',labelpad=2)
ay.set_ylabel(r'$D(\theta,\beta)$',labelpad=2)
ay.set_xticks([.2,.4,.6,.8])
ay.grid(axis='y',which='major',alpha=.18,color='#819096')
ay.spines['top'].set_visible(False)
ay.spines['right'].set_visible(False)
ay.legend(frameon=False,loc='upper left',fontsize=9,handlelength=2.2)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo',
                                      'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
