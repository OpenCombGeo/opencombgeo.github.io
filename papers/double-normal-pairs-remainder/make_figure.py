"""Illustrative schematic of the exact three-dimensional construction."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8,3.3),gridspec_kw={'width_ratios':[1.25,1]})
ax=axs[0]
ax.set_aspect('equal')
x=np.array([1.,0.]); z=np.array([0.,1.]); y=np.array([1.,1.])
s=np.array([0,.045,.095,.15])
A=y+s[:,None]*np.array([1,-1])-s[:,None]**2*np.ones(2)/4
for a,b in [(x,z),(x,A[0]),(z,A[-1])]:
    ax.plot(*np.column_stack([a,b]),c='#126b75',lw=2,zorder=1)
ax.scatter(*np.vstack([x,z,A]).T,c='#126b75',zorder=3,s=34)
ax.scatter([.015,.035,.065],[.015,.035,.065],s=27,c='#b96a31',zorder=3)
ax.annotate('$x$',x,xytext=(5,-13),textcoords='offset points')
ax.annotate('$z$',z,xytext=(-14,3),textcoords='offset points')
ax.annotate('$A(0)$',A[0],xytext=(-25,11),textcoords='offset points')
ax.annotate('$A(S)$',A[-1],xytext=(6,0),textcoords='offset points')
ax.annotate('$B(t)$',(.065,.065),xytext=(16,-4),textcoords='offset points')
ax.set(xlim=(-.13,1.42),ylim=(-.15,1.2),xlabel='Horizontal coordinate 1',ylabel='Horizontal coordinate 2',title='Horizontal projection (schematic)')
ax.spines[['top','right']].set_visible(False)
ax=axs[1]
P=np.array([[0,1],[0,.32],[.45,.32],[.45,1],[.85,.66],[1.2,.66]])
for i,j in [(0,1),(1,2),(2,3)]: ax.plot(*P[[i,j]].T,c='#126b75',lw=2)
ax.plot(*P[[4,5]].T,c='#b96a31',lw=2)
ax.scatter(*P[:4].T,c='#126b75',s=45,zorder=3); ax.scatter(*P[4:].T,c='#b96a31',s=45,zorder=3)
for i,l in enumerate(['$A(S)$','$z$','$x$','$A(0)$','$B(t_{min})$','$B(t_{max})$']):
    ax.annotate(l,P[i],xytext=(0,-16 if i in (1,2,4,5) else 7),textcoords='offset points',ha='center')
ax.text(.23,.1,'Part A',ha='center',color='#126b75');ax.text(1.02,.1,'Part B',ha='center',color='#b96a31')
ax.set(xlim=(-.16,1.42),ylim=(0,1.27),title='Internal edges');ax.axis('off')
fig.tight_layout()
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
