"""Illustrative schematic of separated antipodal windows; not a numerical witness."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle
from matplotlib.lines import Line2D
p=Path(__file__).parent
fig, (ax,bx)=plt.subplots(1,2,figsize=(8,3.8),gridspec_kw={'width_ratios':[1.05,1]},layout='constrained')
navy='#253b56'; teal='#207a80'; gold='#d78b40'
# Enlarge tau for legible geometry; only the qualitative construction is shown.
ts=np.array([.50,.25,.125,.0625])
def arc(t,rad=.5,half=None):
    if half is None:half=t/10
    return np.linspace(t-half,t+half,60)
t=np.linspace(0,2*np.pi,1600)
ax.plot(.5*np.cos(t),.5*np.sin(t),color=navy,lw=2)
for j,a in enumerate(ts):
    for off in (0,np.pi):
        v=arc(a+off,half=a/10)
        ax.plot(.5*np.cos(v),.5*np.sin(v),color=gold,lw=6,solid_capstyle='butt')
        # A few representative sample marks with exaggerated radial displacements.
        v=np.linspace(a-a/50,a+a/50,5)+off
        r=.5+(.016/(2**j))*np.array([.15,-.4,.4,-.3,.3])
        ax.scatter(r*np.cos(v),r*np.sin(v),s=12,color=teal,zorder=4)
    if j<2:
        ax.plot([.5*np.cos(a),-.5*np.cos(a)],[.5*np.sin(a),-.5*np.sin(a)],ls=':',lw=1,color=gold,alpha=.7)
ax.scatter([.5,-.5],[0,0],s=20,color=navy,zorder=5)
ax.set(xlim=(-.65,.65),ylim=(-.65,.65),aspect='equal');ax.axis('off')
ax.set_title('One carrier, opposite windows',fontsize=12,color=navy)
ax.text(0,-.61,'Windows and radial shifts exaggerated',ha='center',color=navy,fontsize=9)
# Angular magnification, normalized t_j/tau; literal sequence, not distances.
for j in range(5):
    x=2**(-j-1); lo=.9*x; hi=1.1*x
    bx.plot([lo,hi],[0,0],color=gold,lw=12,solid_capstyle='butt')
    bx.scatter([x],[0],color=teal,s=48,zorder=5)
    bx.text(x,.16 if j%2==0 else -.18,rf'$t_{j+1}$',ha='center',va='center',fontsize=11,color=navy)
bx.axhline(0,color=navy,lw=1,zorder=0)
bx.scatter([0],[0],s=26,color=navy,zorder=5)
bx.text(0,-.18,'0',fontsize=11,ha='center',color=navy)
bx.set(xlim=(-.025,.6),ylim=(-.58,.58));bx.axis('off')
bx.set_title('Geometrically shrinking angular windows',fontsize=11.4,color=navy)
bx.text(.26,-.43,r'Centers $t_j=\tau 2^{-j}$, half-width $t_j/10$',ha='center',fontsize=10,color=navy)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Separated antipodal windows (schematic)'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Separated antipodal windows (schematic)'})
plt.close(fig)
