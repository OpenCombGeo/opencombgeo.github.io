from pathlib import Path
from datetime import datetime, timezone
from math import sqrt
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(6.3,3.8),layout='constrained')
ax.set_aspect('equal')
theta=np.linspace(0,2*np.pi,361)
ax.plot(np.cos(theta),np.sin(theta),color='#34434a',lw=1.6,zorder=1)
ax.plot([0,0],[-1.03,1.15],ls='--',lw=1.0,color='#89949b',zorder=0)
ax.annotate('',xy=(0,1.10),xytext=(0,1.00),arrowprops=dict(arrowstyle='->',color='#89949b',lw=1))
ax.scatter([0],[1],color='#234a45',s=42,zorder=5)
ax.text(.12,1.09,r'$u:\ \ell\ \mathrm{copies}$',ha='left',va='center',fontsize=12,color='#234a45')
for t,num,c,lab in [(1/5,'125','#397e74',r'$r_+=1/5$'),(-1/3,'81','#466e9a',r'$r_-=-1/3$')]:
    a=sqrt(1-t*t)
    ax.plot([-a,a],[t,t],lw=2.2,color=c,zorder=3)
    ax.scatter([-a,a],[t,t],color=c,s=22,zorder=4)
    ax.text(-a-.10,t,lab,ha='right',va='center',fontsize=12,color=c)
    ax.text(a+.10,t,r'$'+num+r'\ell/2\ \mathrm{points}$',ha='left',va='center',fontsize=12,color=c)
ax.text(.045,-1.06,r'$-u$',ha='left',va='top',fontsize=11,color='#89949b')
ax.set_xlim(-2.10,2.38)
ax.set_ylim(-1.16,1.25)
ax.axis('off')
stamp=datetime(2026,12,31,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp})
fig.savefig(root/'figure-1.png',dpi=180)
plt.close(fig)
