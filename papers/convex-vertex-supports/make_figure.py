"""Two affine separators for neighboring arcs in the sweep."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8,2.25))
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.84,wspace=.16)
x=np.linspace(-1,1,421)
u='#176781';v='#ad4d29'
for i,ax in enumerate(axs):
    line=.14*x
    f=line+.69*(x*x-1) if not i else line-.14-.49*(x+.13)**2
    g=line+.19+.57*(1-x*x) if not i else line+.13+.44*(x-.16)**2
    if i:
        ax.fill_between(x,-1,f,color=u,alpha=.12)
        ax.fill_between(x,g,1,color=v,alpha=.12)
    for a in [-1,1]: ax.plot([a,a],[-1,1],color='#9aa9ad',lw=1)
    for y,c in [(f,u),(g,v)]:
        ax.plot(x,y,color=c,lw=2.2)
        ax.plot(x[[0,-1]],y[[0,-1]],'o',color=c,ms=4)
    ax.plot(x,line,color='#1c2537',ls=(0,(5,3)),lw=1.6)
    ax.set_title(['Convex below concave','Concave below convex'][i],fontsize=12,color='#1c2537')
    ax.set(xlim=(-1.06,1.06),ylim=(-1.03,1.03))
    ax.axis('off')
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=215)
