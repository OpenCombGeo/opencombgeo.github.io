"""Figure 1. Run with Python 3 and Matplotlib."""
from math import log
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def ball(x):
    u = min(x, 2/3)
    return u*log(2/u) - (1-u)*log(1-u) if u else 0

def average(x):
    if x <= 1/3:
        return ball(x)
    return log(3) - max(0, .5-x)*log(4)

plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans',
                     'pdf.fonttype':42,'font.size':10})
fig, axes = plt.subplots(1,2,figsize=(7.1,2.85))
fig.subplots_adjust(left=.085, right=.985, bottom=.185, top=.8, wspace=.26)
for i, ax in enumerate(axes):
    x = [j/1200 for j in range(901)]
    a, b = [average(u) for u in x], [ball(u) for u in x]
    ax.fill_between(x,b,a,color='#f2e3cd')
    ax.plot(x,a,color='#b34b21',lw=2.2,label='Average radius')
    ax.plot(x,b,color='#163556',lw=3.0,label='Ordinary radius')
    ax.plot(x,b,color='#7de2ca',lw=1.6,ls=(0,(3,2)),label='One ball')
    ax.axvline(.5,lw=.8,ls=':',color='#63747d',zorder=0)
    ax.set_xlim((.3,.7) if i else (0,.75))
    ax.set_ylim((.81,1.12) if i else (0,1.18))
    ax.set_xticks(([1/3,.5,2/3] if i else [0,1/3,.5,2/3]),
                  ([] if i else ['0'])+[r'$1/3$',r'$1/2$',r'$2/3$'])
    ax.set_yticks(([.85,.95,1.05,log(3)] if i else [0,.5,log(3)]),
                  (['0.85','0.95','1.05'] if i else ['0','0.5'])+[r'$\log 3$'])
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlabel(r'$D$',labelpad=-1,fontsize=13)
    ax.grid(axis='y',color='#d9e3eb',lw=.6)
    ax.set_axisbelow(True)
    for f, color in [(average,'#b34b21'),(ball,'#163556')]:
        ax.scatter([.5],[f(.5)],s=24,c=color,zorder=4)
fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',
           ncol=3,frameon=False,handlelength=2.8)
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=300,
                metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
