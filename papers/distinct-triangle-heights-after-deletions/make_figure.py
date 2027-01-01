from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR','mpl-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(7.1,2.7))
ax.set(xlim=(-2.05,2.05),ylim=(-.24,1.4),aspect='equal')
ax.axis('off')
ax.plot([-1.9,1.9],[0,0],lw=.8,color='#839297')
a=np.radians([16,69,157])
b=[(a[i]+a[j])/2 for i,j in [(0,1),(0,2),(1,2)]]
arc=np.linspace(0,np.pi,401)
ax.plot(np.cos(arc),np.sin(arc),color='#afc3c4',lw=1)
for ang,txt in zip(a,[r'$\beta_1$',r'$\beta_2$',r'$\beta_3$']):
    u=np.array([np.cos(ang),np.sin(ang)])
    ax.plot([0,u[0]],[0,u[1]],color='#1b4755',lw=1.6)
    ax.plot(*u,'o',color='#1b4755',ms=4)
    ax.text(*(u*1.21),txt,ha='center',va='center',color='#1b4755',fontsize=12)
    d=np.array([-u[1],u[0]])*.18
    ax.plot(*np.column_stack([u+d,u-d]),color='#1b4755',lw=1.3)
for ang,txt in zip(b,[r'$A_{12}$',r'$A_{13}$',r'$A_{23}$']):
    u=np.array([np.cos(ang),np.sin(ang)])
    ax.plot([0,u[0]],[0,u[1]],'--',color='#ae591a',lw=1.35)
    ax.text(*(u*1.21),txt,ha='center',va='center',color='#ae591a',fontsize=12)
ax.plot(0,0,'o',color='#173d4a',ms=4)
ax.text(0,-.10,'$p$',ha='center',va='center',color='#173d4a',fontsize=12)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
