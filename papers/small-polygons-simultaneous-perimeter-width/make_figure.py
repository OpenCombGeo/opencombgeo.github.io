from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parent/'mpl-cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
fig,axes=plt.subplots(1,2,figsize=(7.1,3.2))
R=np.sqrt(3)/2
v=np.array([[-.5,0],[0,R-1],[.5,0],[0,R]])
Z=(v[:,None,:]-v[None,:,:]).reshape(-1,2)
Z=np.unique(np.round(Z[np.abs(np.linalg.norm(Z,axis=1)-1)<1e-10],11),axis=0)
Z=Z[np.argsort(np.arctan2(Z[:,1],Z[:,0]))]
assert len(Z)==8
for ax in axes:
    ax.set_aspect('equal')
    ax.axis('off')
ax=axes[0]
ax.set(xlim=(-.75,.75),ylim=(-.31,1.08))
ax.fill(*v.T,color='#e7f2ef',ec='#1b4755',lw=1.6)
ax.plot(*v[[0,2]].T,color='#ba571e',ls='--')
ax.plot(*v[[1,3]].T,color='#ba571e',ls='--')
ax.plot(*v.T,'o',color='#173d4a',ms=4)
for a,b,c in zip(v,['$A$','$B$','$C$','$D$'],[(-.08,-.035),(0,-.076),(.08,-.035),(0,.077)]):
    ax.text(*(a+c),b,ha='center',va='center',fontsize=12)
ax=axes[1]
ax.set(xlim=(-1.28,1.28),ylim=(-1.23,1.23))
ax.fill(*Z.T,color='#e7f2ef',ec='#1b4755',lw=1.6)
ax.add_patch(plt.Circle((0,0),1,fill=False,color='#8b9b9e',ls=':',lw=1))
for z in Z:
    ax.plot([0,z[0]],[0,z[1]],color='#98aeb0',lw=.8)
ax.plot(*Z.T,'o',color='#173d4a',ms=4)
ax.plot(*np.array([v[0]-v[3],v[1]-v[3],v[2]-v[3]]).T,color='#ba571e',lw=2.3)
for label,deg in [(r'$60^\circ$',30),(r'$30^\circ$',75),(r'$30^\circ$',105)]:
    theta=deg*np.pi/180
    ax.text(.718*np.cos(theta),.718*np.sin(theta),label,ha='center',va='center',fontsize=9)
ax.plot(0,0,'o',color='#173d4a',ms=3)
fig.tight_layout()
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
