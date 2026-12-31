from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','svg.hashsalt':'datri'})
fig,axs=plt.subplots(1,2,figsize=(8.0,3.55),layout='constrained')
ax=axs[0];Z=np.array([1.13,.37]);v=np.array([.19,.67])
ax.axhline(0,color='#c4ccd1',linewidth=.8);ax.axvline(0,color='#c4ccd1',linewidth=.8)
for A in (Z,-Z):
    ax.plot(*A,'o',mfc='white',mec='#637681',ms=6)
    ax.annotate('',A+v,A,arrowprops=dict(arrowstyle='->',color='#b45a30',lw=1.5))
    ax.plot(*(A+v),'o',color='#224d68',ms=6)
ax.plot(*np.array([-Z+v,Z+v]).T,color='#224d68',lw=1.6)
ax.plot(*np.array([-Z,Z]).T,ls='--',color='#637681')
ax.plot(*v,'o',color='#b45a30',ms=4)
ax.text(-Z[0]+v[0]-.10,-Z[1]+v[1]+.17,r'$-Z+v$',ha='center')
ax.text(Z[0]+v[0]-.06,Z[1]+v[1]+.16,r'$Z+v$',ha='center')
ax.text(Z[0]+.09,Z[1]-.19,r'$Z$')
ax.text(-Z[0]-.1,-Z[1]-.19,r'$-Z$',ha='right')
ax.annotate(r'$v$',v/2,xytext=(.36,.40),arrowprops=dict(arrowstyle='-',color='#b45a30'),color='#b45a30')
ax.set(xlim=(-1.8,1.8),ylim=(-1.6,1.6),aspect='equal',title='Opposed points and a common shift')
ax.axis('off')
ax=axs[1]
a=np.linspace(0,2*np.pi,361)
# Illustrative body of constant width 2. Its support function is
# h(a)=1+0.1 cos(3a): h(a)+h(a+pi)=2 and h+h'' >= 0.2.
# The resulting smooth convex body has diameter 2, as does the unit disk.
h=1+0.1*np.cos(3*a)
hp=-0.3*np.sin(3*a)
x=h*np.cos(a)-hp*np.sin(a)
y=h*np.sin(a)+hp*np.cos(a)
ax.fill(x,y,color='#c4dae4',alpha=.75)
ax.plot(x,y,color='#224d68',linewidth=2,label='nonradial cost sublevel')
ax.plot(np.cos(a),np.sin(a),ls='--',color='#8a7163',lw=1.6,label='radial cost sublevel')
ax.plot(0,0,'o',ms=4,color='#224d68')
ax.set(xlim=(-1.45,1.45),ylim=(-1.4,1.4),aspect='equal',title='Schematic cost sublevels')
ax.axis('off');ax.legend(loc='lower center',bbox_to_anchor=(.5,-.10),fontsize=8,frameon=False)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180)
