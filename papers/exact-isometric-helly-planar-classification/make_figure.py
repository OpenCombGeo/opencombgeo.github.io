from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

out=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,
                     'pdf.fonttype':42,'ps.fonttype':42,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.8,3.2),gridspec_kw={'width_ratios':[1,1.14]})
ax=axs[0]
ax.set_aspect('equal')
ax.add_patch(Circle((0,0),1,fill=False,color='#9aa5a5',lw=1,ls='--'))
alpha,gamma,p=-.57,.85,.14
xi=p+math.pi
def u(t):return np.array([math.cos(t),math.sin(t)])
ax.add_patch(Arc((0,0),1.98,1.98,theta1=np.degrees(alpha),theta2=np.degrees(gamma),
                lw=3,edgecolor='#d9a24f',alpha=.8))
for t,label,offset,color in [(alpha,r'$u(\alpha)$',(0.05,-.10),'#235b75'),
                              (gamma,r'$u(\gamma)$',(0.02,.08),'#235b75'),
                              (xi,r'$u(\xi)$',(-.34,.12),'#287a65')]:
    x,y=u(t)
    ax.annotate('',xy=(x,y),xytext=(0,0),arrowprops={'arrowstyle':'->','lw':1.7,'color':color})
    ax.text(x+offset[0],y+offset[1],label,color=color,ha='center',va='center')
vp=u(p)
ax.plot([0,vp[0]],[0,vp[1]],':',color='#287a65',lw=1.2)
ax.scatter(*vp,s=23,color='#287a65',zorder=3)
ax.text(vp[0]+.05,vp[1]+.045,r'$-u(\xi)$',color='#287a65')
ax.scatter(0,0,color='#33444a',s=12,zorder=4)
ax.set_xlim(-1.43,1.40);ax.set_ylim(-1.08,1.16);ax.axis('off')
ax.set_title('(a) Positive dependence',fontsize=11)

ax=axs[1]
# Normalize vertical units by a r^2 and horizontal units by r.
x=np.linspace(-1.7,1.7,500);y=-x*x/2
ax.fill_between(x,y-.125,y+.125,color='#dceae8',alpha=.95,label='Peano error')
ax.plot(x,y,color='#235b75',lw=2,label='Predicted profile')
ax.axhline(-.25,color='#b56e28',ls='--',lw=1.3,label='Cut level')
ax.axvline(-1,color='#9aa5a5',ls=':',lw=1);ax.axvline(1,color='#9aa5a5',ls=':',lw=1)
ax.axvspan(-1,1,color='#f3e6ca',alpha=.28,zorder=0)
ax.scatter([0],[0],s=22,color='#287a65',zorder=4)
ax.set_xticks([-1,0,1],[r'$\phi_0-r$',r'$\phi_0$',r'$\phi_0+r$'])
ax.set_yticks([-.25,0],[r'$d$',r'$V$'])
ax.set_ylabel('Support')
ax.set_xlim(-1.64,1.64);ax.set_ylim(-1.35,.20)
ax.legend(loc='lower center',fontsize=8,frameon=False)
ax.set_title('(b) Localized superlevel set',fontsize=11)
fig.tight_layout(pad=1.2)
from datetime import datetime,timezone
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date,'Creator':'OpenCombGeo'})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
