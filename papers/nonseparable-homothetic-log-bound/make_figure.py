from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42})
d=np.arange(2,1001)
H=np.cumsum(1/np.arange(1,1001,dtype=float))[1:]
old=(d+1)/2
new=2*H-1
fig,ax=plt.subplots(figsize=(6.8,3.8))
ax.loglog(d,old,color='#9d5a28',lw=2.2,label=r'Previous: $(d+1)/2$')
ax.loglog(d,new,color='#005e57',lw=2.5,label=r'Harmonic bound: $2H_d-1$')
ax.annotate('Improvement begins at 8',xy=(8,new[6]),xytext=(14,1.8),
            color='#3f525a',fontsize=9,arrowprops=dict(arrowstyle='->',color='#607780',lw=.8))
ax.set_xlabel('Dimension $d$')
ax.set_ylabel('Upper bound on covering factor')
ax.grid(True,which='major',color='#d8e0de',lw=.7)
ax.spines[['top','right']].set_visible(False)
ax.legend(loc='upper left',frameon=False)
ax.set_xlim(2,1000);ax.set_ylim(1.3,630)
ax.set_xticks([2,10,100,1000]);ax.set_xticklabels(['2','10','100','1000'])
ax.set_yticks([2,5,10,50,100,500]);ax.set_yticklabels(['2','5','10','50','100','500'])
fig.tight_layout(pad=1.1)
fig.savefig(out/'figure-1.png',dpi=180,facecolor='white')
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},facecolor='white')

