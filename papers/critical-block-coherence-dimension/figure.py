from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
q=list(range(2,13))
plt.rcParams.update({'font.size': 11,'font.family':'DejaVu Sans'})
fig,ax=plt.subplots(figsize=(8.8,2.4))
ax.plot(q,[1-1/i for i in q],color='#327674',linewidth=2,marker='o',ms=4,label='Sharp critical threshold')
ax.plot(q,[i*(i-1)/(i*i+i+1) for i in q],color='#496a9a',linestyle='--',linewidth=2,label='Welch bound')
ax.axhline(0,color='#899ba7',linestyle=':',linewidth=1.4,label='Spark bound')
ax.set(xlim=(1.75,12.25),ylim=(-.06,1.04),xticks=q, xlabel=r'$q$',ylabel=r'$d/r-q$')
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='y',alpha=.21)
ax.legend(loc='lower right',frameon=False,ncol=3,fontsize=9)
fig.tight_layout(pad=.5)
fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=200,facecolor='white',bbox_inches='tight')
