"""Generate the elementary upper-envelope diagram used in the paper."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(8,3.8))
x=np.linspace(-.75,2.7,300)
styles=['#94abb2','#638bc9','#ab7541','#845493']
ys=np.array([0*x,x,2*x-1,3*x-3])
for i in range(4): ax.plot(x,ys[i],lw=1.5,color=styles[i],alpha=.85)
ax.plot(x,ys.max(axis=0),color='#125f56',lw=3.5,zorder=3)
for i,(t,y) in enumerate([(0,0),(1,1),(2,3)]):
    ax.axvline(t,ls='--',color='#8c9697',lw=1)
    ax.scatter(t,y,s=58,color='#125f56',edgecolor='white',linewidth=1,zorder=4)
    ax.text(t,-2.62,f'$t_{i+1}$',ha='center',va='top',color='#354654')
ax.text(.3,3.7,'Upper envelope',color='#125f56',weight='bold')
ax.text(-.58,-.35,'$a_1$',color=styles[0]);ax.text(.37,-.43,'$a_2$',color=styles[1]);ax.text(1.0,-.8,'$a_3$',color=styles[2]);ax.text(1.65,-1.05,'$a_4$',color=styles[3]);
ax.set(xlim=(-.75,2.65),ylim=(-3,5.25),xlabel='Parameter',ylabel='Affine score')
ax.set_xticks([]);ax.set_yticks([])
for edge in ['top','right']:ax.spines[edge].set_visible(False)
fig.tight_layout();fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo original diagram'});fig.savefig(p/'figure-1.png',dpi=180)
