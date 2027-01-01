"""One five-site orbit with one stationary coordinate."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ink,teal,light,ochre='#203a54','#007672','#aec2ca','#b84e22'
fig,axs=plt.subplots(1,5,figsize=(6.55,1.64))
for j,(a,h) in enumerate(zip(axs,[0,1,-1,-1,1])):
    a.set_aspect('equal')
    a.axis('off')
    a.set(xlim=(-1.5,1.5),ylim=(-1.8,1.9))
    a.text(0,1.62,rf'$x={j}$',ha='center',color=ink,fontsize=10)
    a.text(0,-1.59,rf'$h={h}$',ha='center',color=ink,fontsize=10)
    z=np.exp(2j*np.pi*np.arange(6)/5)
    a.plot(z.real,z.imag,'o-',ms=3,color=light,lw=.9)
    if not h:
        a.plot(1,0,'o',ms=5,color=ink)
        a.text(0,0,'fixed',ha='center',va='center',color=ink,fontsize=9)
    else:
        c=teal if h==1 else ochre
        a.plot([1,z[(2*h)%5].real],[0,z[(2*h)%5].imag],lw=1.1,color=c)
        for t in range(5):
            w=z[(t*h)%5]
            a.text(1.235*w.real,1.235*w.imag,str(t),ha='center',va='center',color=c,fontsize=8)
            a.plot(w.real,w.imag,'o',ms=3,color=c)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
for ext in ('pdf','png'):
    fig.savefig('figure-1.'+ext,dpi=240)
