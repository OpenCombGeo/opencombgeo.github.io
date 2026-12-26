"""Illustrate the strict volume comparison in real affine dimension two."""
from pathlib import Path
import math
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
os.environ['SOURCE_DATE_EPOCH']='1798243200'
root=Path(__file__).resolve().parent
(root/'figures').mkdir(exist_ok=True)
x=np.linspace(-1,1,401)
xx,yy=np.meshgrid(x,x)
rho=(1+xx**2+yy**2)**(-1.5)
fig,axes=plt.subplots(1,2,figsize=(7.1,3.55),sharex=True,sharey=True)
for ax,t,color,title in zip(axes,[(.8,.2),(.5,.5)],['#825c42','#235f58'],[r'$t=(4/5,1/5)$',r'$t=(1/2,1/2)$']):
    assert abs(sum(t)-1)<1e-12
    ax.contourf(xx,yy,rho,levels=np.linspace(.18,1,15),cmap='Greys',alpha=.29)
    ax.contour(xx,yy,rho,levels=[.4,.55,.7,.85],colors='#95a0a4',linewidths=.55,alpha=.8)
    ax.add_patch(Ellipse((0,0),2*math.sqrt(t[0]),2*math.sqrt(t[1]),facecolor=color,edgecolor=color,alpha=.22,linewidth=0))
    ax.add_patch(Ellipse((0,0),2*math.sqrt(t[0]),2*math.sqrt(t[1]),facecolor='none',edgecolor=color,linewidth=1.8,zorder=4))
    ax.plot([0,math.sqrt(t[0])],[0,0],color=color,lw=1.2,zorder=5)
    ax.plot([0,0],[0,math.sqrt(t[1])],color=color,lw=1.2,zorder=5)
    ax.plot([0],[0],'.',color='#23343b',ms=4,zorder=6)
    ax.set_title(title+'; '+r'$\sum t_i=1$',fontsize=12,pad=8)
    ax.set_xlabel(r'$u_1$',fontsize=11)
    ax.set_aspect('equal')
    ax.set_xlim(-1,1);ax.set_ylim(-1,1)
    ax.set_xticks([-1,-.5,0,.5,1]);ax.set_yticks([-1,-.5,0,.5,1])
    ax.tick_params(labelsize=8,colors='#40545b')
    for spine in ax.spines.values():spine.set_color('#a0adb0')
axes[0].set_ylabel(r'$u_2$',fontsize=11)
fig.tight_layout(pad=.9)
fig.savefig(root/'figures'/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','Title':'Projective volume comparison','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
