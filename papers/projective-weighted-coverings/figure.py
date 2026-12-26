"""Illustrate the exact beta-weight costs and known HP^1 pure-power ranges."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans','axes.labelsize':10})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.6),layout='constrained')
teal='#004646'; orange='#a55723'; gray='#b6bfc3'
a=axs[0]
for m in range(4):
    a.plot([m,m+1],[m,m],color=teal,lw=2.2)
    a.plot(m+1,m,'o',mfc='white',mec=teal,ms=5,zorder=3)
    if m>0:a.plot(m,m,'o',mfc=teal,mec=teal,ms=5,zorder=3)
a.plot(0,0,'o',mfc='white',mec=teal,ms=5,zorder=3)
a.plot(4,4,'o',mfc=teal,mec=teal,ms=5,zorder=3)
a.set(xlabel='Parameter $s$',ylabel='Infimum of beta-weight cost',xlim=(-.05,4.12),ylim=(-.25,4.28),xticks=[0,1,2,3,4],yticks=[0,1,2,3,4],title='Projective space: $n=4$, $t=1$')
a.grid(alpha=.21,color=gray,linewidth=.7)
a=axs[1]
a.plot([0,2],[1,1],color=teal,lw=2.2)
x=np.linspace(2,3,200);a.plot(x,2**(1-x/2),color=teal,lw=2.2)
a.plot(0,1,'o',mfc='white',mec=teal,ms=5,zorder=3)
a.plot([2,3],[1,1/np.sqrt(2)],'o',color=teal,ms=4,zorder=3)
a.plot(4,1/3,'o',color=orange,ms=5,zorder=3)
a.axvspan(3,4,color=gray,alpha=.17)
a.text(3.50,.88,'Not\ndetermined',fontsize=8.5,ha='center',va='center',color='#535b60')
a.set(xlabel='Power exponent $\\alpha$',ylabel='Infimum of pure-power cost',xlim=(-.06,4.12),ylim=(.25,1.08),xticks=[0,1,2,3,4],yticks=[1/3,1/np.sqrt(2),1],title='Quaternionic projective line, $t=1$')
a.set_yticklabels(['$1/3$','$1/\\sqrt{2}$','$1$']);a.grid(alpha=.21,color=gray,linewidth=.7)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
