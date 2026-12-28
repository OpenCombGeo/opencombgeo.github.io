from pathlib import Path
import math,datetime,os
os.environ.setdefault('MPLCONFIGDIR', str(Path(__file__).parent/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parent
s=np.arange(1,24)
b=2*s*(1+np.sqrt(s+2))/(s+np.sqrt(s+2))
u=s+1
fig,ax=plt.subplots(figsize=(7.1,3.35),layout='constrained')
ax.fill_between(s,b,u,color='#dfe6ea',alpha=.9,label='General interval (not asserted sharp)')
ax.plot(s,u,ls='--',color='#727e88',lw=1.5,label='Simplex construction')
ax.plot(s,b,color='#225d79',lw=1.7,label='Projection-constant lower bound')
exact=np.array([1,2,3,7,23]); values=[2,3,12/(1+math.sqrt(5)),28/5,69/7]
ax.scatter(exact,values,color='#ad552f',zorder=5,label='Exact limit',s=30)
for i,t in enumerate(exact):
 offsets=[(7,-12),(6,-14),(9,-5),(7,-11),(-34,4)]
 ax.annotate(f'{values[i]:.3g}',(t,values[i]),xytext=offsets[i],textcoords='offset points',fontsize=8,color='#893e22')
ax.set_xlabel('Surplus $s$ beyond $d+2$')
ax.set_ylabel('Coefficient of $1/d$ in the deficit')
ax.set_xticks([1,2,3,7,11,15,19,23]);ax.set_xlim(.5,23.7);ax.set_ylim(0,25)
ax.grid(axis='y',color='#e5e8e9',zorder=0)
ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',fontsize=8,frameon=False)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'Near-touching fixed-surplus coefficients'})
