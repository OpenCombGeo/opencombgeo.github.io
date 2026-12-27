"""Illustrate the exact profile and ball-volume ratio in two transverse geometries."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
L=1.;out=Path(__file__).with_name('figure-1.png')
fig,axs=plt.subplots(1,2,figsize=(10,3.8),dpi=220,layout='constrained')
colors=['#687a9a','#24697b','#397c63','#b16b36']
def b(D,x):return np.sqrt(np.maximum(D**2-4*x*x,0))/2
def params(D):return np.sqrt(max(D**2-L**2,0)),np.sqrt(max(L**2-.75*D**2,0))
ax=axs[0]
for D,col in zip([.9,1.07,1.25,1.55],colors):
 if D<L:
  x=np.linspace(0,D/2,240);r=b(D,x);xx=x;yy=r
 else:
  w,q=params(D);x=np.linspace(0,L/2,240);x2=np.linspace(L/2,L-q,240);xx=np.concatenate([x,x2[1:]]);yy=np.concatenate([b(D,x),np.maximum(0,w-b(D,L-x2[1:]))])
 ax.plot(xx,yy,color=col,lw=2,label=f'$D={D:g}$');ax.fill_between(xx,0,yy,color=col,alpha=.065)
ax.axvline(L/2,color='#9ba6a5',ls='--',lw=1);ax.set_xlim(0,L);ax.set_ylim(0,.84);ax.set_xlabel('Angular coordinate $x$');ax.set_ylabel('Fiber radius');ax.set_title('Maximizing profiles');ax.legend(loc='lower left',frameon=False,fontsize=9);ax.grid(alpha=.16)
ax=axs[1];t=np.linspace(.5,2.4,400)
V1=lambda r:np.pi*r*r;V2=lambda r:2*np.pi*(np.cosh(r)-1)
try:quad=np.trapezoid
except AttributeError:quad=np.trapz
def volumes(D,V):
 u=np.linspace(0,min(D/2,L),2000);ball=2*quad(V(b(D,u)),u)
 if D<=L:return ball,ball
 w,q=params(D);u=np.linspace(0,L/2,2000);v=np.linspace(q,L/2,2000);M=2*(quad(V(b(D,u)),u)+quad(V(np.maximum(0,w-b(D,v))),v));return M,ball
for V,col,lab in [(V1,'#24697b','Euclidean plane'),(V2,'#b16b36','Hyperbolic plane')]:
 ratio=[]
 for D in t:
  M,B=volumes(D,V);ratio.append(M/B)
 ax.plot(t,ratio,color=col,lw=2,label=lab)
ax.axvline(L,color='#9ba6a5',ls='--',lw=1);ax.axvline(2/np.sqrt(3),color='#b4baba',ls=':',lw=1)
ax.set_xlabel('Diameter $D$');ax.set_ylabel('Maximum / ball volume');ax.set_title('Ball optimality threshold');ax.legend(frameon=False,loc='upper left',fontsize=9);ax.grid(alpha=.16)
for ax in axs:
 for s in ['top','right']:ax.spines[s].set_visible(False)
fig.savefig(out,dpi=220,bbox_inches='tight',pad_inches=.08,facecolor='white')
