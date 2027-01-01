import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
root=Path(__file__).parent
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.2),gridspec_kw={'width_ratios':[1,1.65]})
ang=np.pi/2+np.arange(5)*2*np.pi/5
xy=np.r_[np.c_[np.cos(ang),np.sin(ang)],.40*np.c_[np.cos(ang),np.sin(ang)]]
edges=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,(i+2)%5+5) for i in range(5)]
for i,j in edges: ax.plot(*xy[[i,j]].T,color='#48656b',lw=1.6)
ax.scatter(*xy.T,s=27,c='#183d49',zorder=3)
ax.set_aspect('equal'); ax.axis('off'); ax.set_title('Petersen graph',pad=8)
d=np.linspace(0,2,401); z=np.maximum(1e-14,(-(6-3*d)+np.sqrt((6-3*d)**2+24*d*(4-d)))/(12*(4-d)))
# 2z(3+12z)=d(1+3z+6z²)
z=np.minimum(z,1)
intr=np.log(10)-np.log(1+3*z+6*z*z)+d/2*np.log(z)
rate=np.where(d<=1,intr,(1-d/2)*np.log(6))
bx.plot(d,rate,color='#183d49',lw=2,label='Diameter partitions')
bx.plot(d,intr,'--',color='#be7026',lw=1.7,label='Intrinsic ball covers')
bx.set(xlim=(0,2),ylim=(0,2.4),xlabel='Diameter per factor',ylabel='Logarithmic rate')
bx.legend(frameon=False,fontsize=8);bx.grid(alpha=.18)
fig.tight_layout(pad=1.6)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180)
