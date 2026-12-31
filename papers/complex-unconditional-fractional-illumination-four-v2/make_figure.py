import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
a=2**(-.5)
z=1/(1+a)
fig,ax=plt.subplots(figsize=(4.8,3.8))
ax.fill([0,1,z,0],[0,0,z,1],color='#c4e7df',alpha=.8)
ax.plot([0,1,z,0,0],[0,0,z,1,0],color='#12665e',lw=2,label='Outer envelope')
ax.fill([0,1,0],[0,0,1],color='#f6d5aa')
ax.plot([0,1,0,0],[0,0,1,0],color='#9a5c1a',lw=2,label='Inner triangle')
ax.set(xlim=(0,1.08),ylim=(0,1.08),xticks=[0,1],yticks=[0,1],xlabel=r'$|z_i|$',ylabel=r'$|z_j|$',aspect='equal')
ax.legend(loc='upper right',frameon=False,fontsize=9)
ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig('figure-1.png',dpi=180)
