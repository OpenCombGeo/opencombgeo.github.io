"""Draw a meridional schematic of the enlargement in the proof."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).resolve().parent
ink='#004646'; green='#6b9f91'; ochre='#b87035'; gray='#87999a'
def arc(ax,a,b,r,**kw):
    t=np.deg2rad(np.linspace(a,b,160))
    ax.plot(r*np.sin(t),r*np.cos(t),**kw)
fig,axs=plt.subplots(1,2,figsize=(7.4,2.7),gridspec_kw={'width_ratios':[1.1,1]},constrained_layout=True)
ax=axs[0]
# Angles measured from the north pole. D=65°, s=25°.
arc(ax,-180,180,1,color='#d0d9d8',lw=1)
arc(ax,-90,90,1,color=gray,lw=2.3)
ax.plot([-1,1],[0,0],ls=':',c=gray,lw=1)
arc(ax,-65,65,.93,color=ochre,lw=1.6)
for a,b in [(-59,-48),(16,49)]:
    arc(ax,a-25,b+25,1.14,c=green,lw=6,solid_capstyle='butt')
    arc(ax,a,b,1.14,c=ink,lw=6,solid_capstyle='butt')
for ang in [-65,65]:
    t=np.deg2rad(ang); ax.plot([.70*np.sin(t),1.04*np.sin(t)],[.70*np.cos(t),1.04*np.cos(t)],c=ochre,lw=1,ls='--')
ax.plot(0,1,'o',c=ink,ms=4);ax.text(0,1.22,r'$\widetilde b$',ha='center',color=ink,fontsize=12)
ax.text(0,-.17,r'$\partial H$',ha='center',color=gray,fontsize=10)
ax.text(-.58,.42,r'$D$',ha='center',color=ochre,fontsize=11)
ax.text(.58,.42,r'$D$',ha='center',color=ochre,fontsize=11)
ax.set(xlim=(-1.29,1.29),ylim=(-.30,1.38),aspect='equal');ax.axis('off');ax.set_title('Lift into one hemisphere',fontsize=11,color=ink,weight='bold')
ax=axs[1]
# The same meridional angle as a coordinate, now displaying the sets.
ax.axvspan(-90,90,color='#f2f7f5')
for val in [-90,90]:ax.axvline(val,c=gray,lw=.9,ls=':')
for val in [-65,65]:ax.axvline(val,c=ochre,lw=.9,ls='--')
for a,b in [(-59,-48),(16,49)]:
    ax.plot([a,b],[.70,.70],c=ink,lw=8,solid_capstyle='butt')
    ax.plot([a-25,b+25],[.26,.26],c=green,lw=8,solid_capstyle='butt')
ax.text(-90,1.06,r'$-\pi/2$',ha='center',fontsize=10,c=gray)
ax.text(90,1.06,r'$\pi/2$',ha='center',fontsize=10,c=gray)
ax.text(-65,-.04,r'$-D$',ha='center',fontsize=10,c=ochre)
ax.text(65,-.04,r'$D$',ha='center',fontsize=10,c=ochre)
ax.text(-111,.70,r'$C$',ha='center',va='center',fontsize=12,c=ink)
ax.text(-111,.26,r'$C_s$',ha='center',va='center',fontsize=12,c=ink)
ax.set(xlim=(-130,103),ylim=(-.16,1.22));ax.axis('off');ax.set_title('Open enlargement',fontsize=11,color=ink,weight='bold')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
