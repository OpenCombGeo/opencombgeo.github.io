from pathlib import Path
from itertools import product
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon, Circle

p=Path(__file__).resolve().parent
plt.rcParams.update({
 'font.family':'DejaVu Serif','font.size':9,
 'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
})
# Exact regular root directions, with the zonotope scaled by 1/n.
n=4
w=np.exp(1j*np.pi*np.arange(n)/n)/n
# A vertex in each sector between consecutive supporting normal breakpoints.
normals=np.arange(2*n)*np.pi/n+np.pi/(2*n)
v=np.array([np.sum(np.where(np.real(np.exp(-1j*t)*w)>0,1,-1)*w)
            for t in normals])
v=v[np.argsort(np.angle(v))]
r=1/(n*math.sin(math.pi/(2*n)))
fig,(ax,bx)=plt.subplots(1,2,figsize=(6.4,2.7),gridspec_kw={'width_ratios':[1,1.35]})
ax.add_patch(Polygon(np.column_stack([v.real,v.imag]),closed=True,
           facecolor='#d8e6f0',edgecolor='#37668c',linewidth=1.5))
ax.add_patch(Circle((0,0),r,facecolor='none',edgecolor='#75808a',
                   lw=.8,ls='--'))
for z in w:
    ax.plot([-z.real,z.real],[-z.imag,z.imag],color='#a75b2e',lw=1.4)
    ax.scatter([z.real,-z.real],[z.imag,-z.imag],s=12,color='#a75b2e',zorder=3)
ax.plot([0,v[4].real],[0,v[4].imag],color='#37668c',lw=1.2)
ax.annotate(r'$R/4$',xy=(v[4].real*.62,v[4].imag*.62),
            xytext=(.18,.38),fontsize=10,color='#294f70',
            arrowprops={'arrowstyle':'-','color':'#294f70','lw':.7})
ax.scatter(v.real,v.imag,s=8,color='#37668c')
ax.set(xlim=(-.75,.75),ylim=(-.75,.75),aspect='equal')
ax.axis('off'); ax.set_title('Regular root zonotope',fontsize=10)
ns=np.arange(2,31)
rad=np.sqrt(1-1/(ns*np.sin(np.pi/(2*ns))))
claimed=math.sqrt(1-1/math.sqrt(2))
bx.plot(ns,rad,'o-',markersize=2.3,color='#37668c',label='Exact maximum')
bx.axhline(claimed,color='#a75b2e',ls='--',lw=1.1,label='Claimed upper value')
bx.scatter([3,4],rad[1:3],s=24,facecolors='none',edgecolors='#1e3c54',zorder=5)
bx.set(xlim=(1.5,30.5),ylim=(.53,.61),xlabel='Dimension $n$',ylabel='Kissing radius')
bx.set_xticks([2,10,20,30]);bx.grid(axis='y',alpha=.18)
bx.spines[['top','right']].set_visible(False)
bx.legend(loc='center right',frameon=False,fontsize=8)
fig.subplots_adjust(left=.04,right=.98,bottom=.18,top=.9,wspace=.28)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
