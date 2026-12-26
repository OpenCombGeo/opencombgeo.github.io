from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
teal='#004646'; gray='#a5adb0'; dark='#223541'; orange='#b16a3d'; faint='#d9e3df'
fig,axs=plt.subplots(1,2,figsize=(7.8,3.8))
# Left panel: a facet and its outward normal
ax=axs[0]
th=np.linspace(0,2*np.pi,500)
ax.plot(np.cos(th),np.sin(th),ls='--',lw=1.1,color=gray)
N=10
angles=(np.arange(N)+.5)*2*np.pi/N
v=np.c_[np.cos(angles),np.sin(angles)]
ax.plot(*np.vstack([v,v[0]]).T,color=teal,lw=1.5)
# right-side vertical facet
a,b=v[-1],v[0]
ax.plot([a[0],b[0]],[a[1],b[1]],color=orange,lw=3)
x=(.34*a+.66*b)
n=np.array([1.,0.]);h=(a[0]+b[0])/2
ax.plot([0,n[0]],[0,n[1]],color=teal,lw=1.3,solid_capstyle='round')
ax.annotate('',xy=n,xytext=(0.,0.),arrowprops=dict(arrowstyle='->',color=teal,lw=1.35))
ax.plot([x[0],n[0]],[x[1],n[1]],ls=':',lw=1.8,color=orange)
ax.scatter(*x,s=25,color=orange,zorder=5);ax.scatter(*n,s=24,color=teal,zorder=5)
ax.text(x[0]-.12,x[1]+.09,'$x$',color=orange,fontsize=12,ha='center')
ax.text(n[0]+.09,n[1]-.02,'$n$',color=teal,fontsize=12)
ax.text(h*.5,-.10,'$h=x\\cdot n$',ha='center',color=dark,fontsize=10)
ax.scatter(0,0,s=16,color=dark)
ax.set_title('Facet-normal localization',fontsize=11.5,color=dark,fontweight='semibold')
ax.text(0,-1.2,r'$\|x-n\|\leq 3\sqrt{\varepsilon}$',fontsize=12,ha='center',color=dark)
ax.set_xlim(-1.22,1.3);ax.set_ylim(-1.37,1.13);ax.set_aspect('equal');ax.axis('off')
# Right panel: the two near stationary chains.
ax=axs[1]
ax.plot(np.cos(th),np.sin(th),ls='--',lw=1.0,color=gray)
N=24;angles=(np.arange(N)+.5)*2*np.pi/N
v=np.c_[np.cos(angles),np.sin(angles)]
for j in range(N):
 a,b=v[j],v[(j+1)%N]
 t=(b-a)/np.linalg.norm(b-a)
 near=abs(t[0])<.37
 ax.plot([a[0],b[0]],[a[1],b[1]],color=orange if near else teal,lw=3 if near else 1.4,zorder=2)
ax.annotate('',xy=(1.15,0),xytext=(0,0),arrowprops=dict(arrowstyle='->',color=dark,lw=1.4))
ax.annotate('',xy=(0,1.13),xytext=(0,-1.13),arrowprops=dict(arrowstyle='->',color=gray,lw=1.0))
ax.text(1.13,.09,'$e$',fontsize=12,color=dark)
ax.text(-1.06,-.57,'$-e$',fontsize=11,color=orange)
ax.scatter(0,0,s=15,color=dark)
ax.set_title('Nearly stationary chains',fontsize=11.5,color=dark,fontweight='semibold')
ax.text(0,-1.2,r'$|e\cdot T|<\eta$',fontsize=12,ha='center',color=dark)
ax.set_xlim(-1.30,1.30);ax.set_ylim(-1.37,1.13);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.04,right=.96,top=.88,bottom=.18,wspace=.22)
fig.legend(handles=[Line2D([0],[0],color=teal,lw=1.8,label='Polygon boundary'),Line2D([0],[0],color=orange,lw=3,label='Selected facet or nearly stationary chain'),Line2D([0],[0],color=gray,lw=1.0,ls='--',label='Unit circle')],
           loc='lower center',ncol=3,fontsize=8.2,frameon=False,bbox_to_anchor=(.5,.015))
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.08)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.08)
