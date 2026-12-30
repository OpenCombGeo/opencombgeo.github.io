"""Reproduce the explanatory planar section of the lens."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
root=Path(__file__).resolve().parent
s=1.1
r=np.sqrt(1-s*s/4)
x=np.linspace(s/2-1,1-s/2,1200)
y=np.minimum(np.sqrt(np.maximum(0,1-(x+s/2)**2)),np.sqrt(np.maximum(0,1-(x-s/2)**2)))
fig,ax=plt.subplots(figsize=(4.8,3.0))
fig.subplots_adjust(left=.025,right=.975,bottom=.055,top=.96)
ax.fill_between(x,-y,y,color='#d2e7e1',zorder=1)
for c in (-s/2,s/2):
    ax.add_patch(Circle((c,0),1,fill=False,lw=1.45,edgecolor='#252d30',zorder=2))
ax.add_patch(Circle((0,0),r,fill=False,lw=1.5,edgecolor='#28796e',linestyle='--',zorder=3))
ax.plot([-s/2,s/2],[0,0],color='#252d30',lw=1,marker='o',ms=3,zorder=4)
ax.text(-s/2,-.13,r'$x$',ha='center',va='top',fontsize=11)
ax.text(s/2,-.13,r'$y$',ha='center',va='top',fontsize=11)
ax.text(0,.045,r'$s$',ha='center',va='bottom',fontsize=11)
ax.annotate(r'$r=\sqrt{1-s^2/4}$',xy=(r*.55,r*np.sqrt(1-.55**2)),xytext=(.98,1.08),
            fontsize=10,ha='center',arrowprops=dict(arrowstyle='-',color='#28796e',lw=.8))
ax.set_aspect('equal')
ax.set_xlim(-1.65,1.65)
ax.set_ylim(-1.05,1.28)
ax.axis('off')
date=datetime(2026,12,30,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':date,'ModDate':date})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
