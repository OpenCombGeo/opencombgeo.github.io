"""Equal-area maximizers, with coordinates in metric units."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':12})
fig,axs=plt.subplots(1,3,figsize=(11,2.1))
fig.subplots_adjust(left=.035,right=.98,bottom=.22,top=.76,wspace=.18)
y=np.linspace(-1,1,401)
for ax,(label,p,a) in zip(axs,[('Ball',0,1.5-abs(y)),('Cylinder',0,1),('Moving center',np.minimum(abs(y),1-abs(y))*.5,1)]):
    ax.set(xlim=(-3,3),ylim=(-1,1),xticks=[-3,0,3],yticks=[-1,0,1])
    ax.set_aspect('equal')
    ax.tick_params(length=0,pad=4,labelsize=10,colors='#405160')
    ax.set_title(label,pad=10,color='#162f42')
    ax.fill_betweenx(y,p-a,p+a,color='#9dd8d0')
    ax.plot(p-a+0*y,y,p+a+0*y,y,color='#086b67',lw=1.8)
    ax.plot(p+0*y,y,ls='--',color='#8c4029',lw=1.4)
    for spine in ax.spines.values():spine.set_color('#425465')
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
