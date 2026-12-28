import os
os.environ['SOURCE_DATE_EPOCH']='1798416000'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'dejavuserif'})
u=np.linspace(0,2*np.pi,2049)
fig,ax=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
def contour(level):
    x=level**.5*np.sign(np.cos(u))*abs(np.cos(u))
    y=level**(1/6)*np.sign(np.sin(u))*abs(np.sin(u))**(1/3)
    return x,y
for a in ax:
    a.axhline(0,color='#c2c7cb',lw=.6)
    a.axvline(0,color='#c2c7cb',lw=.6)
    a.plot(*contour(1),color='#344b59',lw=1.5)
    a.set(xlim=(-1.12,1.12),ylim=(-1.12,1.12),aspect='equal',xlabel='$x_1$',ylabel='$x_2$')
    a.set_xticks([-1,0,1]); a.set_yticks([-1,0,1])
    for s in a.spines.values():s.set_visible(False)
x,y=contour(1/3)
ax[0].fill(x,y,color='#63a68d',alpha=.38)
ax[0].plot(x,y,color='#286c54',lw=1.4)
ax[0].text(0,.29,r'$F\leq 1/3$',ha='center',color='#194d3b')
ax[0].set_title('Modular center')
ax[1].fill(*contour(2/3),color='#63a68d',alpha=.38)
ax[1].plot(*contour(2/3),color='#286c54',lw=1.4)
ax[1].text(0,.29,r'$F\leq 2/3$',ha='center',color='#194d3b')
ax[1].set_title(r'Scale by $T$')
for a in ax: a.text(.95,.97,r'$F=1$',ha='right',va='top',color='#344b59')
p=Path(__file__).parent
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
