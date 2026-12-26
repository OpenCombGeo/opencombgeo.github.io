from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.edgecolor':'#6a7472','axes.linewidth':.8,'xtick.color':'#263c3a','ytick.color':'#263c3a','text.color':'#102b29','axes.labelcolor':'#102b29'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'wspace':.34})
v=np.array([.18,.74,.46,.88,.30]);x=np.arange(1,6)
for i in range(len(x)):
    for j in range(i+1,len(x)):
        if v[i]<v[j]:
            ax.plot([x[i],x[j]],[v[i],v[j]],color='#5d9995',lw=1.35,zorder=1)
ax.scatter(x,v,color='#075450',s=28,zorder=2)
ax.set(xlim=(.65,5.35),ylim=(0,1.04),xticks=x,yticks=[0,.5,1],xlabel='Coordinate index',ylabel='Real label',title='Increasing pairs are edges')
sx=np.array([0,.20,.49,.82,1]);y=np.array([0,1,-1,0,0])
bx.step(sx,y,where='post',linewidth=2,color='#065752');bx.fill_between(sx,0,y,step='post',facecolor='#8abcb5',alpha=.47);bx.axhline(0,color='#6a7472',lw=.8,zorder=0)
bx.set(xlim=(0,1),ylim=(-1.28,1.30),xticks=[0,.2,.49,.82,1],xticklabels=['0',r'$s_1$',r'$s_2$',r'$s_3$','1'],yticks=[-1,0,1],xlabel='Threshold $u$',ylabel=r'$\sigma([0,u])$',title='A nonzero cumulative sum')
for a in (ax,bx):
    for side in ('top','right'): a.spines[side].set_visible(False)
    a.tick_params(length=3,pad=3);a.title.set_fontsize(10)
fig.subplots_adjust(left=.085,right=.983,bottom=.22,top=.84)
for ext in ('pdf','png'):fig.savefig(p/('figure-1.'+ext),dpi=210,facecolor='white',bbox_inches='tight',pad_inches=.05)

