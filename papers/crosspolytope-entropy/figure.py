from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8,2.7),gridspec_kw={'width_ratios':[1.15,1]})
ax=axs[0];d=np.linspace(.25,.95,400);teal='#00565a';muted='#62757b';gold='#aa6633'
ax.plot(d,-np.log(d),lw=2.4,color=teal)
ax.axhline(np.log(2),ls=':',lw=1.2,color=muted);ax.axvline(.5,ls=':',lw=1.2,color=muted)
ax.scatter([.5],[np.log(2)],s=39,color=teal,zorder=3)
ax.annotate(r'$D=1/2$',(.5,np.log(2)),xytext=(.59,.98),textcoords='data',arrowprops={'arrowstyle':'-','color':muted},color=teal)
ax.set_xlabel(r'Covering radius $D$');ax.set_ylabel(r'Limit of $n^{-1}\log N_n(D)$')
ax.set_ylim(0,1.5);ax.set_xlim(.24,.96);ax.grid(alpha=.14)
ax=axs[1];vals=[.824,.641,.5];labels=['Lian et al.\n(2026)','Chen et al.\n(Nov. 2026)','This\nresult']
ax.bar(range(3),np.array(vals)-.5,bottom=.5,width=.52,color=[muted,gold,teal]);ax.axhline(.5,color=teal,lw=1.5)
for i,v in enumerate(vals):ax.text(i,v+.024,f'{v:.3f}',ha='center',color=teal if i==2 else '#303030')
ax.set_xticks(range(3),labels);ax.set_ylim(.47,.91);ax.set_ylabel(r'Upper bound on $\limsup\,\Gamma_{2^n}$');ax.grid(axis='y',alpha=.14)
fig.tight_layout(pad=1.0,w_pad=2.0);fig.savefig(p/'figure-1.pdf',metadata={'Title':'Sharp asymptotic cross-polytope covering rate'});fig.savefig(p/'figure-1.png',dpi=180);plt.close(fig)
