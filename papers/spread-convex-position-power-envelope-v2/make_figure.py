from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
root=Path(__file__).parent
fig, (a, b) = plt.subplots(1,2,figsize=(8.5,3.55),gridspec_kw={'width_ratios':[1.25,1]})
xs=np.array([.04,.22,.46,.71,.96])
us=np.array([.14,.31,.48,.65])
ys=np.r_[.10,.10+np.cumsum(np.diff(xs)*us)]
w=.045
a.plot(xs,ys,color='#246b75',lw=2,zorder=3)
for i,delta in zip(range(1,4),(.021,-.028,.018)):
    x,y=xs[i],ys[i]+delta
    a.plot([x,x],[y-w,y+w],color='#c1663b',lw=2,alpha=.7)
    a.scatter([x],[y],c='#c1663b',s=30,zorder=4)
    a.scatter([x],[ys[i]],facecolor='white',edgecolor='#246b75',s=26,zorder=5)
a.annotate('encounter band',xy=(xs[2],ys[2]-.028-w),xytext=(.24,.05),arrowprops={'arrowstyle':'->','color':'#555'},fontsize=9)
a.set(xlim=(0,1.02),ylim=(0,.63),xlabel='horizontal coordinate',ylabel='height',title='(a) One trajectory')
b.set(xlim=(0,1),ylim=(-.06,1.29),xlabel='height',ylabel='slope',title='(b) At an encounter')
x=.38; width=.24; kick=.20
b.add_patch(Rectangle((x,0),width,1,facecolor='#e5eced',edgecolor='#246b75',lw=1))
b.add_patch(Rectangle((x,1),width,kick,facecolor='#ead2c8',edgecolor='#c1663b',hatch='///',lw=.8))
b.add_patch(Rectangle((x,0),width,kick,facecolor='#bcd9d6',edgecolor='#246b75',lw=.8))
for u in (.30,.54,.79):
    b.annotate('',xy=(.5,u+kick),xytext=(.5,u),arrowprops={'arrowstyle':'->','lw':1.5,'color':'#246b75'})
b.annotate('terminate',xy=(.62,1.1),xytext=(.70,1.1),va='center',fontsize=8)
b.annotate('refill',xy=(.62,.10),xytext=(.70,.10),va='center',fontsize=8)
b.annotate('$b$',xy=(.34,kick),xytext=(.27,kick/2),va='center',fontsize=10)
b.set_xticks([x,.5,x+width],['$y_p-w$','$y_p$','$y_p+w$'])
b.set_yticks([0,kick,1],['$0$','$b$','$1$'])
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(labelsize=8)
fig.tight_layout()
fig.savefig(root/'figure-1.pdf')
fig.savefig(root/'figure-1.png',dpi=180)
plt.close(fig)
