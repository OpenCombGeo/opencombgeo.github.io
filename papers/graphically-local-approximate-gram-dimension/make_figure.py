"""Illustrative plot of the proved uniform Gram error guarantee."""
import os
from pathlib import Path
p=Path(__file__).resolve().parent
os.environ.setdefault('MPLCONFIGDIR',str(p/'mpl'))
os.environ.setdefault('SOURCE_DATE_EPOCH','1798502400')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
x=np.linspace(3,14,500)
y=1/(x-2)
fig,ax=plt.subplots(figsize=(6.3,2.95))
ax.plot(x,y,color='#1f6656',linewidth=2.2,label=r'Guarantee $\delta=1/(m/k-2)$')
ax.scatter([3,4,6,10],[1,.5,.25,.125],s=22,color='#1f6656',zorder=3)
for t,lab,dy in [(3,'1',-.05),(4,'1/2',.045),(6,'1/4',.036),(10,'1/8',.036)]:
    ax.annotate(lab,(t,1/(t-2)+dy),xytext=(5,0),textcoords='offset points',ha='left',va='center',color='#333333')
ax.set(xlabel=r'Dimension ratio $m/k$',ylabel=r'Uniform error bound $\delta$',xlim=(2.8,14),ylim=(0,1.08))
ax.set_xticks([3,4,6,8,10,12,14]);ax.grid(True,alpha=.22,linewidth=.7)
ax.legend(loc='upper right',frameon=False)
fig.tight_layout(pad=.7)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','Title':'Uniform Gram error guarantee'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
