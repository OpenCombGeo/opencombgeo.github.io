import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
from datetime import datetime, timezone
root=Path(__file__).parent
theta=np.linspace(0,2*np.pi,100001)
v=np.sqrt(1+3*np.sin(theta)**2)
k=4/v**6
mean=np.trapezoid(k*v,theta)/np.trapezoid(v,theta)
fig,ax=plt.subplots(1,2,figsize=(8,3.2),gridspec_kw={'width_ratios':[1,1.35]},layout='constrained')
x=2*np.cos(theta);y=np.sin(theta)
p=ax[0].scatter(x[::100],y[::100],c=k[::100],s=7,cmap='viridis',vmin=0,vmax=4)
ax[0].scatter([-2,2],[0,0],c='white',edgecolors='black',s=35,zorder=3)
ax[0].annotate('Maximum $K=4$',xy=(2,0),xytext=(-.7,1.3),arrowprops={'arrowstyle':'->'},fontsize=9)
ax[0].set(xlim=(-2.35,2.4),ylim=(-1.5,1.5),aspect='equal',title='Squared curvature')
ax[0].axis('off')
fig.colorbar(p,ax=ax[0],shrink=.75,label='$K$')
vals=[-2,-mean/2,-mean/4,-mean/8]
labels=['Maximal mass $A$','Partitions $P$','Ambient centers','On-manifold centers']
ax[1].barh(np.arange(4),vals,color=['#385775','#537d91','#609d9b','#9ebc9e'])
ax[1].set_yticks(np.arange(4),labels)
ax[1].invert_yaxis()
ax[1].set_xlim(-2.2,0.12)
ax[1].set_xlabel('Coefficient of $b$')
ax[1].grid(axis='x',alpha=.2)
ax[1].set_axisbelow(True)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,31,tzinfo=timezone.utc),'ModDate':datetime(2026,12,31,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180)
print(mean,vals)
