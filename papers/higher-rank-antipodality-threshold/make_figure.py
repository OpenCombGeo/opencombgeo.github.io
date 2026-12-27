from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'mathtext.fontset':'cm','font.family':'DejaVu Serif','font.size':10,'pdf.fonttype':42})
x=np.linspace(0,3.8,600)
t=math.sqrt(2*math.log(2)); out=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(6.75,2.1),constrained_layout=True)
for ax,y,title,label in zip(axes, [math.sqrt(2/math.pi)*np.exp(-x*x/2),x*np.exp(-x*x/2)],['Probability','Share of absolute mass'],[r'$a_*\approx 0.23903$',r'$1/2$']):
    ax.plot(x,y,'k',lw=1.3); ax.fill_between(x,0,y,where=x>=t,color='.72',interpolate=True)
    ax.axvline(t,ls='--',lw=.8,color='.38'); ax.set_xlim(0,3.8);ax.set_ylim(0,.88)
    ax.set_xticks([0,t,2,3]);ax.set_xticklabels(['0',r'$t_*$', '2','3'])
    ax.set_yticks([0,.4,.8]);ax.set_yticklabels(['0','0.4','0.8']);ax.set_title(title,fontsize=11)
    ax.text(2.5,.57,label,fontsize=10,ha='center')
    ax.annotate('',xy=(1.68,.11),xytext=(2.30,.53),arrowprops={'arrowstyle':'->','color':'.27','lw':.8})
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180)
