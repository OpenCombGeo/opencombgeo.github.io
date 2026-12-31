"""One-dimensional schematic of the odd perturbation and its even energy."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':12})
t=np.linspace(-np.pi,np.pi,1801)
N=9
fig,axs=plt.subplots(1,3,figsize=(10.2,2.95))
fig.subplots_adjust(left=.055,right=.975,bottom=.17,top=.81,wspace=.31)
values=[np.sin(N*t)/N,np.cos(N*t),np.cos(N*t)**2]
titles=[r"Odd wave $w_N$",r"Derivative $w'_N$",r"Even energy $|w'_N|^2$"]
limits=[(-.145,.145),(-1.22,1.22),(-.08,1.16)]
colors=['#356d94','#3d857e','#09655c']
for ax,v,title,lim,c in zip(axs,values,titles,limits,colors):
    ax.set(title=title,xlim=(-np.pi,np.pi),ylim=lim,xticks=[-np.pi,0,np.pi])
    ax.set_xticklabels(['−π','0','π'])
    ax.tick_params(length=0,pad=4,labelsize=10,colors='#405160')
    ax.axhline(0,color='#a3afbf',lw=.8,zorder=-2)
    ax.plot(t,v,color=c,lw=1.6)
    for name in ['top','right']:ax.spines[name].set_visible(False)
axs[2].axhline(.5,ls='--',color='#bd7248',lw=1.4,label='weak average')
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
