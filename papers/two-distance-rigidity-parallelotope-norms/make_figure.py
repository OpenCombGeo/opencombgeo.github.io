from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
fig,(ax,ax2)=plt.subplots(1,2,figsize=(7.1,2.7),layout='constrained')
# A 2D face in a coordinate plane; all cross pairs in the schematic have max distance b.
a=.6;b=1.35
for xv,c in [(0,'#1D7182'),(b,'#B86B25')]:
    ax.plot([xv,xv],[0,a],lw=3,color=c)
    ax.scatter([xv,xv],[0,a],s=36,color=c,zorder=3)
for y in [0,a]:
    for yp in [0,a]:
        ax.plot([0,b],[y,yp],lw=.8,color='#777777',ls='--',zorder=1)
ax.text(-.06,.30,r'$F_j$',ha='right',va='center',color='#1D7182')
ax.text(b+.06,.30,r'$F_j+be_j$',ha='left',va='center',color='#B86B25')
ax.annotate('',(b,-.15),(0,-.15),arrowprops={'arrowstyle':'<->','lw':1.2,'color':'#555555'})
ax.text(b/2,-.20,r'$b$',ha='center',va='top')
ax.annotate('',(-.20,a),(-.20,0),arrowprops={'arrowstyle':'<->','lw':1.0,'color':'#555555'})
ax.text(-.25,a/2,r'$a$',va='center',ha='right')
ax.set(xlim=(-.48,b+.63),ylim=(-.38,.95),aspect='equal',title='Mixed-scale face comparison');ax.set_axis_off()
t=np.linspace(-.15,3.15,1000)
ax2.plot(t,t,':',lw=1.1,color='#555555',label='Identity')
ax2.plot(t,t+.12*np.sin(2*np.pi*t),lw=2,color='#1D7182',label='Continuous')
ax2.step(t,np.floor(t),where='post',lw=1.6,color='#B86B25',label='Floor')
ax2.set(xlabel=r'$t$',ylabel=r'$g(t)$',xlim=(-.15,3.15),ylim=(-.15,3.35),title='Additive period one');ax2.set_xticks([0,1,2,3]);ax2.set_yticks([0,1,2,3]);ax2.grid(alpha=.2)
ax2.legend(loc='upper left',frameon=False)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight');fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight')
