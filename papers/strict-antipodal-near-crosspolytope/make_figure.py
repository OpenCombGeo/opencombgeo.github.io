"""Reproduce the two-panel schematic; no point set or proof certificate."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime,timezone

fig, axs=plt.subplots(1,2,figsize=(8.0,2.7),layout='constrained')
blue='#26647c'; red='#b34f45'; grey='#646c72'; green='#33745b'
for ax in axs:
    ax.set_aspect('equal')
    ax.set_xlim(-2.2,2.2); ax.set_ylim(-1.45,1.45); ax.axis('off')
def pts(ax,p,q,color,lw=2.1,markers=True):
    pp=np.array([p,q])
    ax.plot(pp[:,0],pp[:,1],color=color,lw=lw,zorder=2)
    if markers:ax.scatter(pp[:,0],pp[:,1],s=22,color=color,zorder=4)
a=(-1.95,0); b=(1.95,0)
for ax in axs:
    pts(ax,a,b,grey,1.6); ax.text(a[0]-.05,-.27,r'$a$',ha='center',fontsize=12);ax.text(b[0]+.05,-.27,r'$b$',ha='center',fontsize=12)
ax=axs[0]
for k,(c,angle) in enumerate([(-.95,1.17),(.9,1.78)],1):
    v=np.array([np.cos(angle),np.sin(angle)])*1.14
    p=np.array([c,0])+v; q=np.array([c,0])-v
    pts(ax,p,q,blue if k==1 else green)
    ax.scatter([c],[0],s=22,color=red,zorder=5)
    ax.text(c+.11,.12,r'$c_'+str(k)+'$',fontsize=12,ha='left')
ax.set_title('(a) Crossing segments',fontsize=12)
ax=axs[1]
c=np.array([.15,0])
for ang,color in [(0.8,blue),(1.6,green),(2.38,blue)]:
    v=np.array([np.cos(ang),np.sin(ang)])*1.25
    pts(ax,c+v,c-.76*v,color)
ax.scatter([c[0]],[0],s=27,color=red,zorder=5)
ax.text(c[0]+.43,-.12,r'$c$',fontsize=12)
ax.set_title('(b) A concurrent family',fontsize=12)
fig.savefig('figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig('figure-1.png',dpi=180)
