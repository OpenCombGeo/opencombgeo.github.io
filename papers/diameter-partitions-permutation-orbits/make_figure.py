"""A schematic of the ordered quantile cut used in the proof."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(7.1,3.2))
fig.subplots_adjust(left=.10,right=.95,top=.95,bottom=.18)
u=np.linspace(0,1,401)
x=0.15+0.65*u
y=.92-.82*u
r=(.92-.15)/(.65+.82)
ax.plot(u,x,label='Increasing quantile',color='#24638c',lw=2)
ax.plot(u,y,label='Decreasing quantile',color='#b6472f',lw=2)
ax.axvline(r,color='#555555',ls='--',lw=1.2)
ax.fill_between(u,x,y,where=u<=r,color='#24638c',alpha=.12)
ax.fill_between(u,x,y,where=u>=r,color='#b6472f',alpha=.12)
ax.text(r,.03,'Cut',ha='center',va='bottom',color='#333333')
ax.text(.15,.43,'First segment',fontsize=11,ha='center')
ax.text(.85,.43,'Second segment',fontsize=11,ha='center')
ax.set(xlim=(0,1),ylim=(0,1.02),xlabel='Quantile parameter',ylabel='Lifted value')
ax.set_xticks([0,1]);ax.set_yticks([])
ax.spines[['right','top']].set_visible(False)
ax.legend(loc='upper center',frameon=False,ncol=2,fontsize=9)
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
