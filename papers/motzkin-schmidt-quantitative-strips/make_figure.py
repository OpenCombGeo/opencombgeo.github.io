"""The finite shear/particle correspondence; illustrative coordinates only."""
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.labelsize':12,'xtick.labelsize':9,'ytick.labelsize':9})
p=np.array([[.15,.22],[.55,.62],[.83,.24],[.31,.86]])
colors=['#175787','#b74725','#007864','#824d89']
delta=.08; z=.38; a=.15
off=(p[:,1]+a*p[:,0]-z)/delta
fig,axs=plt.subplots(1,2,figsize=(8.8,3.8),gridspec_kw={'width_ratios':[1,1.22]})
fig.subplots_adjust(left=.085,right=.97,bottom=.15,top=.88,wspace=.31)
ax=axs[0]
xx=np.array([0,1.])
center=z-a*xx
ax.fill_between(xx,center-delta/2,center+delta/2,color='#c1cbd9',alpha=.7)
ax.plot(xx,center,'--',lw=1.5,color='#596b7d')
for j,(x,w) in enumerate(p):
    ax.plot(x,w,'o',color=colors[j],ms=7)
    ax.annotate(f'$p_{j+1}$',(x,w),xytext=(7,5),textcoords='offset points',color=colors[j],fontsize=12)
ax.set(xlim=(0,1),ylim=(0,1),xlabel='$x$',ylabel='$w$',aspect='equal',title='Points and a strip')
ax.text(.04,.04,r'$|w+ax-z|\leq\delta/2$',transform=ax.transAxes,fontsize=11,color='#46576a')
ax=axs[1]
tt=np.linspace(-7,7,500)
ax.axhspan(-.5,.5,color='#c1cbd9',alpha=.7)
ax.axvline(0,color='#596b7d',lw=1.2,ls='--')
for j in range(len(p)):
    ax.plot(tt,off[j]+tt*p[j,0],lw=1.8,color=colors[j])
    ax.plot(0,off[j],'o',ms=6,color=colors[j])
    ax.annotate(f'$p_{j+1}$',(0,off[j]),xytext=(7,5),textcoords='offset points',color=colors[j],fontsize=12)
ax.set(xlim=(-7,7),ylim=(-8,11),xlabel='time $t$',ylabel='offset',title='Affine trajectories')
ax.text(.03,.94,r'$Y_p+t x_p$',transform=ax.transAxes,va='top',fontsize=12,color='#46576a')
for ext in ('pdf','png'):
    fig.savefig('figure-1.'+ext,dpi=180)
