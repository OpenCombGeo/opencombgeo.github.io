from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import betaincinv
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.right':False,'axes.spines.top':False,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6.1,2.52),constrained_layout=True)
t=np.linspace(0,1,1001)
for exponent,color,linestyle in [(2.1,'#136c72','-'),(2.5,'#93601b','--'),(2.85,'#745084','-.')]:
    amplitudes=np.sqrt((4-exponent)*betaincinv(.5,(3-exponent)/2,t))
    ax.plot(t,amplitudes,lw=1.6,color=color,ls=linestyle,label=f'$p={exponent:g}$')
ax.axhline(1,lw=1.45,color='#233745',ls=':',label=r'$p\geq3$')
ax.set(xlabel='Quantile of the absolute amplitude',ylabel='Absolute amplitude',xlim=(0,1),ylim=(-.02,1.44),xticks=[0,.25,.5,.75,1],yticks=[0,.5,1,1.4])
ax.legend(frameon=False,ncol=4,fontsize=8,loc='lower right',handlelength=2.2,handletextpad=.45,columnspacing=1.0)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Absolute amplitudes of the limiting signed laws','CreationDate':None,'ModDate':None})
fig.savefig(p/'figure-1.png',dpi=180)
