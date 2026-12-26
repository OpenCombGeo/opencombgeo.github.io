from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif', 'mathtext.fontset':'stix',
                     'font.size':10, 'pdf.fonttype':42, 'savefig.dpi':180})
fig, ax = plt.subplots(figsize=(5.4,3.0))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.93)
def xy(t,r=1.0):
    t=np.deg2rad(t)
    return r*np.cos(t),r*np.sin(t)
t=np.linspace(0,360,600)
ax.plot(*xy(t),color='#77818b',lw=1.1,zorder=1)
ax.plot(*xy(np.linspace(-36,36,85)),color='#31596b',lw=3,zorder=2,solid_capstyle='round')
ax.plot(*xy(np.linspace(144,216,85)),color='#ac6338',lw=3,zorder=2,solid_capstyle='butt')
sample=np.array([-36,36,108,180,252])
other=sample[sample!=180]
ax.scatter(*xy(other),s=29,c='#1f3038',zorder=5,label=r'$X$')
ax.scatter(*xy(180),s=38,c='#ac6338',zorder=6)
ax.scatter(*xy(sample+180),s=33,facecolor='white',edgecolor='#77818b',
           linewidth=.95,zorder=4,label=r'$a(X)$')
for a,lbl in [(-36,r'$x$'),(36,r'$y$'),(144,r'$a(x)$'),(216,r'$a(y)$'),(180,r'$z$')]:
    x,y=xy(a,1.14 if a!=180 else 1.15)
    ax.text(x,y,lbl,ha='left' if x>.4 else 'right',va='center',color='#252d32',fontsize=11)
ax.text(-1.55,-.02,'omitted arc',ha='right',va='center',color='#ac6338',fontsize=10)
ax.text(1.40,0,'shorter arc',ha='left',va='center',color='#31596b',fontsize=10)
ax.legend(loc='lower center',bbox_to_anchor=(.5,-.02),ncol=2,frameon=False,
          handletextpad=.45,columnspacing=2,borderaxespad=0,fontsize=9)
ax.set(xlim=(-2.2,2.2),ylim=(-1.36,1.22),aspect='equal'); ax.axis('off')
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
                                      'Title':'Circular metric line'})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
