import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).parent
fig,axs=plt.subplots(1,2,figsize=(8.8,3.2),gridspec_kw={'width_ratios':[1,1.35]})
ax=axs[0]
a=np.pi/2+np.arange(3)*2*np.pi/3
x=np.column_stack((np.cos(a),np.sin(a)))
for y in x: ax.plot([0,y[0]],[0,y[1]],color='#368e80',lw=2.2)
ax.plot(x[[0,1,2],0],x[[0,1,2],1],color='#2a3851',lw=2.4)
ax.plot(x[[2,0],0],x[[2,0],1],color='#b4bcc7',lw=1,linestyle='--')
ax.scatter(x[:,0],x[:,1],s=40,color='#192c46',zorder=4)
ax.scatter([0],[0],s=30,color='#368e80',zorder=5)
ax.text(.05,.07,'$z$',fontsize=10,color='#26796d')
ax.text(.04,1.02,'$x_1$',fontsize=10)
ax.text(-1.04,-.58,'$x_2$',fontsize=10)
ax.text(.91,-.58,'$x_3$',fontsize=10)
ax.plot([],[],color='#368e80',lw=2,label='Hub spokes')
ax.plot([],[],color='#2a3851',lw=2,label='Tree on terminals')
ax.legend(loc='lower center',bbox_to_anchor=(.5,-.13),frameon=False,fontsize=8,ncol=1)
ax.set(xlim=(-1.22,1.22),ylim=(-.87,1.2),aspect='equal');ax.axis('off');ax.set_title('(a) Deleting the hub',fontsize=11)
ax=axs[1]
n=np.arange(4,51)
lo=2*n/(np.sqrt(3)*(n-2/3));hi=2*n/(np.sqrt(3)*(n-1));dh=np.sqrt(2*n/(n-1))
ax.fill_between(n,lo,hi,color='#368e80',alpha=.2,label='Planar bounds')
ax.plot(n,lo,color='#368e80',lw=1.6)
ax.plot(n,hi,color='#368e80',lw=1.6)
ax.plot(n,dh,color='#2a3851',lw=2,label='Dimension-free exact')
ax.axhline(2/np.sqrt(3),color='#368e80',ls='--',lw=1)
ax.axhline(np.sqrt(2),color='#2a3851',ls='--',lw=1)
ax.set_xlabel('Number of sites');ax.set_ylabel('Normalized constant')
ax.set_xlim(4,50);ax.set_ylim(1.11,1.69);ax.legend(loc='upper right',fontsize=8,frameon=False);ax.grid(alpha=.15)
ax.set_title('(b) Ordinary tree-length constants',fontsize=11)
fig.tight_layout(pad=1.0);fig.savefig(p/'figure-1.pdf',bbox_inches='tight');fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
