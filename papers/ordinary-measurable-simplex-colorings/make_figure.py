"""Generate Figure 1. Python 3, numpy, matplotlib."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'mathtext.fontset':'stix','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7,2.4),gridspec_kw={'width_ratios':[1.35,1]})
fig.subplots_adjust(left=.005,right=.995,top=1,bottom=0,wspace=.02)
navy,sea,rust,grey='#12335b','#007772','#b84621','#8191a1'
for k,ax in enumerate(axs):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-2.1,2.1) if not k else (-1.36,1.72),ylim=(-1.23,1.28))
    def point(p,s,offset,color=navy,ms=5):
        ax.plot(*p,'o',color=color,ms=ms,zorder=5)
        if s: ax.annotate('$'+s+'$',p,xytext=offset,textcoords='offset points',
                          ha='center',va='center',fontsize=13,color=color)
    def line(p,q,c=navy,lw=1,ls='-'):
        ax.plot(*np.array([p,q]).T,color=c,lw=lw,ls=ls)
    def xy(t):
        return np.array([(1 if k else .45)*2*t/(1+t*t),(1-t*t)/(1+t*t)])
    ang=np.linspace(0,2*np.pi,401)
    ax.plot((1 if k else .45)*np.sin(ang),np.cos(ang),c=sea,lw=1.2)
    o=np.zeros(2)
    point(o,'o',(-7,-8),grey,4)
    point(xy(0),'x',(0,9))
    if not k:
        A,B=np.array([-1.85,0]),np.array([1.66,0])
        ax.fill(*np.array([A,B,xy(0)]).T,color=navy,alpha=.065)
        line(A,B,navy,1.6)
        for p,s in [(A,'A'),(B,'B')]:
            point(p,s,(0,-11))
            line(p,xy(0),navy,1.4)
            line(p,xy(.5),rust,1.2,'--')
        line(o,xy(0),grey,1,'--')
        point(xy(.5),'x(t)',(22,16),rust)
    else:
        line(o,xy(0),navy,1.3)
        line(o,xy(1),grey,1,'--')
        ax.text(-.18,.52,'$u$',fontsize=14,color=navy)
        ax.text(.45,-.18,'$v$',fontsize=14,color=grey)
        for n in [1,2,4,8,16]:
            p=xy(1/n)
            if n<=4:line(o,p,rust,.8,':')
            point(p,{1:'x(1)',2:'x(1/2)',4:'x(1/4)'}.get(n,''),(21,3),rust,4)
for ext in ['png','pdf']:
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=240,
                metadata={'CreationDate':None} if ext=='pdf' else {})

