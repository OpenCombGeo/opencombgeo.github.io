import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8.5,2.85),layout='constrained')
P=np.stack([np.cos(np.pi/2+2*np.pi*np.arange(5)/5),np.sin(np.pi/2+2*np.pi*np.arange(5)/5)],1)
def c(t):
    i=np.floor(t).astype(int); f=t-i
    return (1-f)[...,None]*P[i%5] + f[...,None]*P[(i+1)%5]
ax=axes[0]
q=np.r_[P,P[:1]]
ax.plot(q[:,0],q[:,1],color='#213d4a',lw=1.5)
x,y=c(np.array([.25,2.75]))
ax.plot([x[0],y[0]],[x[1],y[1]],color='#197a65',lw=2.5)
ax.scatter(*P.T,s=16,color='#213d4a',zorder=4)
ax.scatter([x[0],y[0]],[x[1],y[1]],s=23,color='#197a65',zorder=5)
ax.text(x[0]-.10,x[1]+.05,r'$c(i+1/4)$',ha='right',va='bottom',fontsize=10)
ax.text(y[0]+.12,y[1]-.02,r'$c(i+m+3/4)$',ha='left',va='top',fontsize=10)
ax.set_title('(a) Interior halving pair',fontsize=11)
ax.set(xlim=(-1.5,1.5),ylim=(-1.2,1.22),aspect='equal');ax.axis('off')
ax=axes[1]
t=np.arange(11)/2
D=(c(t)-c(t+2.5))/2
mid=(D[1]+D[2])/2
r=np.linalg.norm(mid)
th=np.linspace(0,2*np.pi,300)
ax.plot(D[:,0],D[:,1],color='#213d4a',lw=1.5)
ax.plot(r*np.cos(th),r*np.sin(th),ls='--',color='#98a8ad',lw=1.1)
ax.plot([0,mid[0]],[0,mid[1]],color='#197a65',lw=2)
ax.scatter([0,mid[0]],[0,mid[1]],s=[10,20],color='#197a65',zorder=5)
ax.text(mid[0]*.5-.06,mid[1]*.5+.05,r'$r$',fontsize=12,ha='center')
ax.set_title('(b) Half-chord curve',fontsize=11)
ax.set(xlim=(-1.25,1.25),ylim=(-1.13,1.13),aspect='equal');ax.axis('off')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
