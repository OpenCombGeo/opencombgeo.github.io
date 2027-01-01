"""Orthographic projection of two skew segments. Run beside paper.tex."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
navy='#253b54';teal='#08786e'; rust='#a74324'
fig,axs=plt.subplots(1,2,figsize=(7.85,2.52))
for k,ax in enumerate(axs):
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set(xlim=(-2.35,2.35),ylim=(-1.55,2.00))
    def P(x,y,z):
        return (x-.72*y,.25*x+.46*y+z-.55) if k==0 else (x,y)
    def seg(a,b,c):
        ax.plot(*zip(a,b),color=c,lw=2.3,solid_capstyle='round')
        ax.scatter(*zip(a,b),color=c,s=14)
    if not k:
        ax.plot([0,0],[-.55,.95],ls='--',color=navy,lw=1.1)
    seg(P(-1.75,0,1.5),P(1.75,0,1.5),teal)
    seg(P(0,-1.34,0),P(0,1.34,0),rust)
    for z,label in ([(0,'$x_2$'),(1.5,'$x_1$')] if not k else [(0,'$z$')]):
        a,b=P(0,0,z)
        ax.scatter(a,b,color=navy,s=38,edgecolor='white',linewidth=.9,zorder=6)
        ax.text(a+.10,b+.16,label,color=navy,fontsize=12)
    ax.text(0,1.77,['Two skew segments','Their images in the plane'][k],fontsize=11,ha='center',color=navy)
axs[0].annotate('$P$',xy=(1.15,.42),xytext=(.91,.42),xycoords='axes fraction',textcoords='axes fraction',color=navy,fontsize=13,va='bottom',ha='center',arrowprops=dict(arrowstyle='->',color=navy,linewidth=1.2))
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.04)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
