from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
r=np.linspace(0,2,501)
axis=1-r/2
diagonal=axis**2
disk=(2*np.arccos(r/2)-r/2*np.sqrt(np.maximum(0,4-r*r)))/np.pi
fig,ax=plt.subplots(figsize=(6.6,3.8))
ax.fill_between(r,diagonal,axis,color='#e7e1d6',alpha=.9,label='square directional range')
ax.plot(r,axis,color='#a35f38',label='square, axial',lw=1.6)
ax.plot(r,diagonal,color='#a35f38',ls='--',label='square, diagonal',lw=1.6)
ax.plot(r,disk,color='#235d83',label='Euclidean disk',lw=2)
ax.annotate('',xy=(1,.5),xytext=(1,.25),arrowprops={'arrowstyle':'<->','color':'#545454'})
ax.text(1.05,.365,'1/4',fontsize=10,color='#454545')
ax.set(xlabel='distance in the body norm',ylabel='relative overlap volume',xlim=(0,2.0),ylim=(0,1.04))
ax.set_xticks(np.arange(0,2.01,.5));ax.grid(alpha=.22);ax.legend(frameon=False,fontsize=9)
ax.spines['top'].set_visible(False);ax.spines['right'].set_visible(False)
fig.tight_layout()
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
