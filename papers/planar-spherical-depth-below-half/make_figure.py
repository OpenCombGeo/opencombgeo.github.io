import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.6,3.8))
ax=axs[0]
ax.add_patch(Circle((0,0),1,fill=False,lw=1.5,edgecolor='#64748b'))
z=np.array([.42,0]);theta=1.03;x=np.array([np.cos(theta),np.sin(theta)])
phi=np.arctan2(*(x-z)[::-1])
ax.plot([0,1.08],[0,0],lw=.9,c='#94a3b8')
ax.plot([0,x[0]],[0,x[1]],lw=1.7,c='#16796b')
ax.plot([z[0],x[0]],[z[1],x[1]],lw=1.8,c='#2f6690')
ax.scatter([0,z[0],x[0]],[0,z[1],x[1]],c=['#334155','#2f6690','#334155'],s=[20,25,26],zorder=8)
ax.add_patch(Arc((0,0),.48,.48,theta1=0,theta2=theta*180/np.pi,color='#16796b',lw=1.3))
ax.add_patch(Arc(z,.75,.75,theta1=0,theta2=phi*180/np.pi,color='#2f6690',lw=1.3))
ax.text(-.06,-.13,'0');ax.text(z[0]-.01,-.14,r'$z$');ax.text(x[0]+.06,x[1]+.05,r'$X$');ax.text(.23,.18,r'$\theta$',color='#16796b');ax.text(.67,.29,r'$\phi$',color='#2f6690')
ax.set(xlim=(-1.12,1.2),ylim=(-1.15,1.15),aspect='equal');ax.axis('off')
ax=axs[1]
t=np.linspace(0,2*np.pi,1000);r=1+.22*np.cos(5*t)
ax.fill(r*np.cos(t),r*np.sin(t),color='#b4dcd7',alpha=.5)
ax.plot(r*np.cos(t),r*np.sin(t),c='#16796b',lw=1.8)
ax.plot(np.cos(t),np.sin(t),c='#64748b',ls='--',lw=1.0)
ax.scatter(0,0,c='#334155',s=15);ax.text(-.10,-.13,'0')
ax.set(xlim=(-1.32,1.32),ylim=(-1.32,1.32),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.96,bottom=.03,wspace=.15)
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
