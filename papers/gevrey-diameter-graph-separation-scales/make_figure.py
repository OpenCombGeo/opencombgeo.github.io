import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
# This is a one-dimensional section of the zonal kernel, not numeric evidence for the theorem.
M,h=16,3
angles=np.linspace(-np.pi,np.pi,1801)
targets=np.arange(12)*np.pi/6
values=np.array([0,1,0,1,1,0]*2,dtype=float)
def K(t):
    t=np.abs((t+np.pi)%(2*np.pi)-np.pi)
    ratio=np.sinc((M+1)*t/(2*np.pi))/np.sinc(t/(2*np.pi))
    return ratio**(2*h)
A=K(targets[:,None]-targets[None,:]); a=np.linalg.solve(A,values)
q0=K(angles[:,None]-targets[None,:])@a
q1=K((angles+np.pi)[:,None]-targets[None,:])@a
Q=((q0+q1)/2)**2
assert np.max(np.abs(A@a-values))<1e-12
fig,ax=plt.subplots(1,2,figsize=(8.4,2.4),layout='constrained')
blue='#295a83'; orange='#a64732'; gray='#737a80'
ax[0].plot(angles,K(angles),lw=2,color=blue)
ax[0].set_xlim(-1.2,1.2); ax[0].set_ylim(-0.02,1.07); ax[0].set_xlabel('Angular offset'); ax[0].set_ylabel('Kernel value');ax[0].set_title('Localized zonal kernel',fontsize=11)
ax[1].plot(angles,Q,lw=1.8,color=blue)
x=(targets+np.pi)%(2*np.pi)-np.pi
ax[1].scatter(x[values==0],values[values==0],color=gray,edgecolor='white',s=30,zorder=3,label='Edge target')
ax[1].scatter(x[values==1],values[values==1],color=orange,edgecolor='white',s=30,zorder=3,label='Nonedge target')
ax[1].set_xlim(-np.pi,np.pi);ax[1].set_ylim(-0.04,1.12);ax[1].set_xticks([-np.pi,0,np.pi],['−π','0','π']);ax[1].set_xlabel('Direction angle');ax[1].set_ylabel('Interpolant value');ax[1].set_title('Even nonnegative interpolant',fontsize=11);ax[1].legend(loc='upper center',bbox_to_anchor=(0.5,-0.23),ncol=2,frameon=False,fontsize=8)
for z in ax:
    z.spines[['top','right']].set_visible(False);z.grid(alpha=.14)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
print('Illustration: 12 symmetric targets, degree',2*h*M,'interpolation residual',np.max(np.abs(A@a-values)))
