"""Reproduce the two-coordinate support-height example; all plotted points use q=2."""
from pathlib import Path
import datetime, math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,3.0),gridspec_kw={'width_ratios':[1.05,1]})
ax=axs[0]
colors={(1,):'#2a7394',(2,):'#bd6a29',(1,2):'#648c65'}
ht={(1,):1/4,(2,):1/12,(1,2):1/36}
ax.add_patch(Rectangle((-1,-1),2,2,fill=False,edgecolor='#84909c',linewidth=1.2))
for i in [-1,0,1]:
 for j in [-1,0,1]:
  if not (i or j):continue
  S=tuple(k+1 for k,v in enumerate((i,j)) if v)
  sig=1 if (i or j)>0 else -1
  ax.scatter(i,j,s=76,color=colors[S],edgecolor='white',linewidth=.75,zorder=3)
  a=ht[S]
  lab=('+' if sig>0 else '−')+{(1,):'1/4',(2,):'1/12',(1,2):'1/36'}[S]
  if j:
   ax.text(i,j+.10*j,lab,ha='center',va='bottom' if j>0 else 'top',fontsize=9,color=colors[S])
  else:
   ax.text(i+.09*(-i),j+.10,lab,ha='left' if i<0 else 'right',va='bottom',fontsize=9,color=colors[S])
ax.scatter(0,0,s=38,facecolor='white',edgecolor='#9aa2a9',zorder=3)
ax.annotate(r'$0$ omitted',(0,0),(.13,-.09),ha='left',va='top',fontsize=9,color='#67717c')
ax.set(xlim=(-1.43,1.43),ylim=(-1.34,1.34),xticks=[-1,0,1],yticks=[-1,0,1],xlabel='First word coordinate',ylabel='Second word coordinate')
ax.set_aspect('equal')
for sp in ax.spines.values():sp.set_visible(False)
ax.tick_params(length=0,color='#89949c')
ax.set_title('(a) Ternary words and signed heights',fontsize=11,pad=8)

ax=axs[1]
a=1/12;b=1/4;r=math.sqrt(1-a*a)
ax.plot([0,r],[b,a],color='#7b4250',lw=2,zorder=4)
ax.plot([0,r,r],[b,b,a],color='#7b4250',ls='--',lw=1,zorder=3)
ax.scatter([0,r],[b,a],s=90,c=[colors[(1,)],colors[(2,)]],edgecolor='white',zorder=5)
ax.text(-.025,b+.075,r'$y_y=(0,b)$',color=colors[(1,)],ha='left')
ax.text(r-.02,a-.039,r'$y_x=(\sqrt{1-a^2},a)$',color=colors[(2,)],ha='right',va='top')
ax.text(r/2+.065,b+.010,r'$\sqrt{1-a^2}$',ha='center',va='bottom',fontsize=10,color='#7b4250')
ax.text(r+.035,(a+b)/2,r'$b-a$',ha='left',va='center',fontsize=10,color='#7b4250')
ax.text(.51,-.08,r'$d_{\rm proj}^2=1-a^2+(b-a)^2>1$',ha='center',va='center',color='#374151',fontsize=10)
ax.set(xlim=(-.13,1.30),ylim=(-.12,.43),xticks=[0,1],yticks=[0,a,b],yticklabels=['0','1/12','1/4'],xlabel='Exclusive horizontal coordinate',ylabel='Height')
ax.spines[['right','top']].set_visible(False)
ax.spines[['left','bottom']].set_color('#9ba8b3')
ax.tick_params(color='#9ba8b3',labelcolor='#46535f',length=3)
ax.set_title('(b) A strict separation after lifting',fontsize=11,pad=8)
fig.subplots_adjust(left=.095,right=.965,bottom=.18,top=.88,wspace=.31)
stamp=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo: Matplotlib'},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo: Matplotlib'},bbox_inches='tight',pad_inches=.05)
