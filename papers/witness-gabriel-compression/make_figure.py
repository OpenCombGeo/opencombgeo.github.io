"""Illustrate buried private points and a translated-disk blocking construction."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(8.7,3.8))
# The six disks cover the entire boundary of the central disk, but not its center.
for angle in np.linspace(0,2*np.pi,6,endpoint=False):
 c=(1.35*np.cos(angle),1.35*np.sin(angle))
 a.add_patch(Circle(c,.8,fc='#cbdae0',ec='#617984',alpha=.78,lw=1.0))
a.add_patch(Circle((0,0),1,fill=False,ec='#226f62',ls='--',lw=1.8))
a.scatter(0,0,s=36,color='#193b35',zorder=10);a.text(.12,.05,'$w$',fontsize=12,color='#193b35')
a.set_title('(a) Buried disk with a private point',loc='left',fontweight='bold',pad=8)
a.set(xlim=(-2.28,2.28),ylim=(-2.18,2.18),aspect='equal');a.axis('off')
# Original disk and its translation. Blocking disks exclude old and shifted sites.
d=.18
b.add_patch(Circle((0,0),1,fc='#a4d5c7',ec='#216e5f',alpha=.47,lw=1.8,zorder=1))
b.add_patch(Circle((-d,0),1,fill=False,ec='#bd7720',ls='--',lw=1.9,zorder=2))
for x in [-1,1]:
 b.add_patch(Circle((x,0),.28,fc='#e0e0e0',ec='#70747a',alpha=.89,lw=1.1,zorder=3))
 b.scatter([x,x-d],[0,0],s=[26,23],c=['#216e5f','#bd7720'],edgecolor='white',linewidth=.4,zorder=5)
 b.scatter([x,x],[-.28,.28],s=17,c='#70747a',zorder=5)
b.scatter(.8,.6,s=37,color='#193b35',zorder=8);b.text(.92,.66,'$w$',fontsize=12,color='#193b35')
b.annotate('blocking disk',(1.13,-.16),(1.05,-.76),ha='center',va='center',fontsize=9,color='#575b61',arrowprops=dict(arrowstyle='-',lw=.8,color='#575b61'))
b.annotate('',xy=(-.7,1.14),xytext=(-.52,1.14),arrowprops=dict(arrowstyle='->',color='#bd7720',lw=1.4));b.text(-.61,1.22,'$-\\delta e$',ha='center',color='#995c17',fontsize=10)
b.plot([-1.38,-1.15],[-1.23,-1.23],color='#216e5f',lw=1.7);b.text(-1.07,-1.23,'original disk',va='center',fontsize=9,color='#216e5f')
b.plot([.14,.37],[-1.23,-1.23],color='#bd7720',ls='--',lw=1.7);b.text(.45,-1.23,'translated disk',va='center',fontsize=9,color='#995c17')
b.set_title('(b) Translation and blocking disks',loc='left',fontweight='bold',pad=8)
b.set(xlim=(-1.5,1.6),ylim=(-1.38,1.45),aspect='equal');b.axis('off')
fig.subplots_adjust(left=.025,right=.985,bottom=.03,top=.89,wspace=.10)
fig.savefig(out/'figure-1.pdf',metadata={'Title':'Buried private point and translation with blocking disks','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Title':'Buried private point and translation with blocking disks'})
plt.close(fig)
