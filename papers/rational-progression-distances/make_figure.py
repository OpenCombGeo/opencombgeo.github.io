from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
plt.rcParams.update({'font.size':11, 'font.family':'serif','mathtext.fontset':'cm'})
fig,ax=plt.subplots(figsize=(5.4,3.8))
u=(-3+1j*np.sqrt(7))/4
alpha=np.linspace(0,2*np.pi,320)
ax.plot(np.cos(alpha),np.sin(alpha),color='#93aca7',lw=1,ls='--')
ax.axvline(0,color='#c4cecd',lw=.8); ax.axhline(0,color='#c4cecd',lw=.8)
for j in range(7):
 w=u**j
 ax.plot([0,w.real],[0,w.imag],color='#7b9d97',lw=.7)
 ax.scatter(w.real,w.imag,s=21,color='#004646',zorder=3)
 off=1.15
 if j==0: lab=r'$1$'
 elif j==1: lab=r'$u$'
 else: lab=rf'$u^{j}$'
 ax.text(off*w.real,off*w.imag,lab,ha='center',va='center',color='#143f3e',fontsize=12)
ax.scatter(0,0,s=15,color='#143f3e',zorder=3)
ax.set(xlim=(-1.42,1.42),ylim=(-1.33,1.33),aspect='equal')
ax.set_xticks([]);ax.set_yticks([])
for spine in ax.spines.values():spine.set_visible(False)
fig.tight_layout(pad=.2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.08)
