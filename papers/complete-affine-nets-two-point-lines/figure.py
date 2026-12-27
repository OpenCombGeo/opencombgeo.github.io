"""Illustrate the exact cyclic shear in F_5 on the projected triple (0,0),(1,0),(2,0)."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
out=Path(__file__).with_name('figure-1.png')
fig, axes=plt.subplots(1,2,figsize=(6.3,2.7),layout='constrained')
for j,(ax,coords,title) in enumerate(zip(axes,([(0,0),(1,0),(2,0)],[(0,0),(1,1),(2,4)]),('Before switching','After switching'))):
    a=np.arange(5); xx,yy=np.meshgrid(a,a)
    ax.scatter(xx.ravel(),yy.ravel(),color='#c4ccd0',s=17,zorder=1)
    ax.plot([-.25,4.25],[0,0] if j==0 else [-.25,4.25],ls='--',lw=1.6,color='#5d7771')
    ax.scatter(*zip(*coords),c=['#215a48','#215a48','#b45033'],s=63,zorder=3)
    for (x,y),label in zip(coords,('x','y','z')):ax.annotate(label,(x,y),xytext=(0,8),textcoords='offset points',ha='center',fontsize=12,color='#29332f')
    ax.set(xlim=(-.48,4.48),ylim=(-.48,4.65),aspect='equal',title=title,xticks=[],yticks=[])
    for s in ax.spines.values():s.set_visible(False)
fig.savefig(out,dpi=220,bbox_inches='tight',facecolor='white')
