from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parent
c='#004646'; grey='#6c757d'; dark='#222222'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Serif'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.45,1]})
u=np.linspace(0,1,600); s=np.sqrt(3)-1
g=np.where(u<=s,0,1-(1+u)*np.sqrt(np.maximum(0,4-(1+u)**2))/np.sqrt(3))
ax.plot(u,u,'--',color=grey,lw=1.2,label=r'$u$')
ax.plot(u,g,color=c,lw=2,label=r'$p(u)$')
ax.fill_between(u,g,u,color=c,alpha=.12)
ax.set(xlim=(0,1.04),ylim=(-.04,1.04),xlabel=r'$u=\{L\}$',ylabel='fractional term')
ax.set_xticks([0,s,1],['0',r'$\sqrt{3}-1$','1'])
ax.set_yticks([0,.5,1]);ax.legend(loc='upper left',frameon=False)
ax.text(-.16,1.04,'(a)',transform=ax.transAxes,fontweight='bold')
t=1.86; h=np.sqrt(1-t*t/4)
q=np.array([[-t/2,0],[t/2,0],[0,h],[-t/2,0]])
bx.fill(q[:,0],q[:,1],color=c,alpha=.13)
bx.plot(q[:,0],q[:,1],color=c,lw=1.8)
bx.scatter(q[:3,0],q[:3,1],s=26,color=dark,zorder=3)
bx.text(0,-.12,r'$t$',ha='center')
bx.text(-t/4-.06,h/2+.065,r'$1$',ha='right')
bx.text(t/4+.06,h/2+.065,r'$1$',ha='left')
bx.text(0,-.36,r'$\sqrt{3}\leq t<2$',ha='center')
bx.set(xlim=(-1.2,1.2),ylim=(-.43,.68),aspect='equal');bx.axis('off')
bx.text(.02,1.04,'(b)',transform=bx.transAxes,fontweight='bold')
fig.tight_layout(pad=.7,w_pad=2.2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
