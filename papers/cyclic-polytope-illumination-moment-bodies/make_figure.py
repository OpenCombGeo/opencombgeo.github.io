import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(8,3.8))
# A schematic spherical path in a great circle
ax=axes[0]
th=np.linspace(0,2*np.pi,500)
ax.plot(np.cos(th),np.sin(th),color='#a0a9b5',lw=1)
points=np.array([.17,.54,1.31,1.64,2.16,2.75,3.04,3.53,4.27,4.65])
arc=np.linspace(points[0],points[-1],300)
ax.plot(np.cos(arc),np.sin(arc),color='#244e75',lw=2)
ax.scatter(np.cos(points),np.sin(points),color='#244e75',s=18,zorder=3,label='vertices')
cuts=np.linspace(points[0],points[-1],6)
for i in range(len(cuts)-1):
 a=(cuts[i]+cuts[i+1])/2
 ax.scatter([np.cos(a)],[np.sin(a)],marker='D',color='#b95f26',s=36,zorder=4,label='anchors' if i==0 else None)
 ax.plot([.83*np.cos(cuts[i]),1.06*np.cos(cuts[i])],[.83*np.sin(cuts[i]),1.06*np.sin(cuts[i])],color='#7b8791',lw=.8,ls=':')
ax.plot([.83*np.cos(cuts[-1]),1.06*np.cos(cuts[-1])],[.83*np.sin(cuts[-1]),1.06*np.sin(cuts[-1])],color='#7b8791',lw=.8,ls=':')
ax.legend(loc='lower center',bbox_to_anchor=(.5,-.06),frameon=False,ncol=2,fontsize=8)
ax.set_title('Arclength net',fontsize=11)
# Parameter circle with exact five anchor cells (m=2)
ax=axes[1]
ax.plot(np.cos(th),np.sin(th),color='#a0a9b5',lw=1)
colors=['#2a766f','#477aa1','#a36b3c','#786b9c','#5c8b70']
for j,cl in enumerate(colors):
 a=2*np.pi*j/5
 ang=np.linspace(a-np.pi/5,a+np.pi/5,100)
 ax.plot(np.cos(ang),np.sin(ang),lw=4,color=cl,solid_capstyle='round')
 ax.scatter([np.cos(a)],[np.sin(a)],color=cl,s=48,marker='D',edgecolor='white',linewidth=.65,zorder=4)
 ax.text(1.17*np.cos(a),1.17*np.sin(a),rf'$a_{j}$',ha='center',va='center',fontsize=10,color='#243542')
ax.text(0,0,r'$m=2$',ha='center',va='center',fontsize=12)
ax.set_title('Trigonometric anchor arcs',fontsize=11)
for ax in axes:
 ax.set_aspect('equal')
 ax.set_xlim(-1.35,1.35)
 ax.set_ylim(-1.3,1.3)
 ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.9,bottom=.07,wspace=.16)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
