"""Generate the figure illustrating the sign-cap geometry and normal limit."""
from pathlib import Path
import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
D=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'ps.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.5,3.8),gridspec_kw={'width_ratios':[1,1.22]})
r=.4
# U = {|x|+|y| < 2-2r}. The dashed boundary is the active boundary.
v=1-2*r
U=[(-1,-v),(-v,-1),(v,-1),(1,-v),(1,v),(v,1),(-v,1),(-1,v)]
ax.add_patch(Polygon(U,facecolor='#e5e7eb',edgecolor='#737b84',linestyle='--',linewidth=1.1,label='inactive region'))
cap=[(r-1,1),(1,1),(1,r-1)]
ax.add_patch(Polygon(cap,facecolor='#9acdb8',edgecolor='none',alpha=.73,label='sign cap'))
ax.plot([r-1,1],[1,r-1],color='#17694a',lw=1.6,label=r'$x_1+x_2=r$')
ax.add_patch(Polygon(U,facecolor='none',edgecolor='#737b84',linestyle='--',linewidth=1.1))
ax.add_patch(Polygon([(-1,-1),(1,-1),(1,1),(-1,1)],facecolor='none',edgecolor='#182632',linewidth=1.3))
ax.scatter([-1,-1,1,1],[-1,1,-1,1],s=17,c='#182632',zorder=4)
ax.text(-.4,-.23,'inactive',color='#4b5563',ha='center')
ax.text(.63,.8,r'$E_{(+,+)}$',color='#145c45',ha='center',fontsize=11)
ax.annotate('active',xy=(-.79,-.79),xytext=(-.77,-.44),color='#374151',arrowprops=dict(arrowstyle='->',lw=.8,color='#374151'),ha='center')
ax.set_xlim(-1.09,1.09); ax.set_ylim(-1.09,1.09); ax.set_aspect('equal')
ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1]);ax.set_xlabel(r'$x_1$'); ax.set_ylabel(r'$x_2$',labelpad=1)
ax.spines[['left','bottom']].set_visible(False); ax.tick_params(length=0)
ax.set_title('(a) Sign-cap construction',pad=8)
t=np.linspace(0,2.1,350)
f=1/np.array([.5*math.erfc(z/math.sqrt(2)) for z in t])
bx.plot(t,f,c='#17694a',lw=2.2)
bx.scatter([0],[2],c='#17694a',s=24,zorder=3)
bx.set_yscale('log');bx.set_ylim(1.7,65)
bx.set_yticks([2,4,8,16,32,64]);bx.set_yticklabels(['2','4','8','16','32','64'])
bx.grid(axis='y',color='#d9dee4',lw=.7)
bx.set_xlim(0,2.1);bx.set_xlabel(r'$t$');bx.set_ylabel(r'$1/(1-\Phi(t))$')
bx.set_title('(b) Critical fractional profile',pad=8)
fig.subplots_adjust(left=.085,right=.97,bottom=.15,top=.88,wspace=.31)
fig.savefig(D/'figures/box-sign-caps.pdf',metadata={'CreationDate':None,'ModDate':None,'Creator':'OpenCombGeo'})
fig.savefig(D/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
