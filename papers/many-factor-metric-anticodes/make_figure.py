"""Reproduce the two-cycle conflict and its complete-shell rule (schematic)."""
import datetime
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.7),gridspec_kw={'width_ratios':[1.06,1]})
ax=axs[0]
loc={'a':(0,.68),'b':(0,-.68),'q':(-1.15,-1.07),'w':(-1.78,0),'p':(-1.15,1.07),
     'u':(1.15,-1.07),'z':(1.78,0),'v':(1.15,1.07)}
for cycle in [['a','b','q','w','p'],['a','b','u','z','v']]:
 for i,j in zip(cycle,cycle[1:]+cycle[:1]):
  ax.plot([loc[i][0],loc[j][0]],[loc[i][1],loc[j][1]],color='#667483',lw=1.6,zorder=1)
ax.plot([0,0],[.68,-.68],color='#b77919',lw=3,zorder=2)
ax.plot([-1.78,1.78],[0,0],color='#aa3939',ls=(0,(4,3)),lw=1.6,zorder=2)
for k,(x,y) in loc.items():
 color=('#f8dfab' if k in 'ab' else '#f7d1cf' if k in 'wz' else '#e3eaf0')
 ax.scatter(x,y,s=220,c=color,edgecolors='#36506a',lw=.8,zorder=4)
 ax.text(x,y,k,ha='center',va='center',zorder=5,fontsize=10)
ax.set_title('(a) A graph-metric conflict',fontsize=11,pad=4)
ax.text(0,-1.47,r'$K=\{a,b\}$,  $d(w,z)=4$',ha='center',color='#374151')
ax.set_xlim(-2.2,2.2);ax.set_ylim(-1.62,1.45);ax.set_aspect('equal');ax.axis('off')

ax=axs[1]
ax.set_title('(b) The outer-shell decision',fontsize=11,pad=4)
for y,lab,full in [(1.13,'w',True),(.25,'z',False)]:
 ax.text(-.18,y+.24,lab,ha='right',va='center',fontsize=11)
 for i in range(3):
  color='#b6d3e6' if i<2 else '#f1bf73' if full else '#fff'
  ax.add_patch(Rectangle((i*.86,y),.78,.48,facecolor=color,edgecolor='#47647b',lw=1.05,
                         linestyle='-' if i<2 or full else '--'))
  if i==2 and not full: ax.text(i*.86+.39,y+.24,'empty',ha='center',va='center',fontsize=8,color='#6b7280')
  elif i==2: ax.text(i*.86+.39,y+.24,'full',ha='center',va='center',fontsize=8,color='#664219')
  else: ax.text(i*.86+.39,y+.24,'full',ha='center',va='center',fontsize=8,color='#345166')
for i in range(3): ax.text(i*.86+.39,-.06,str(i),ha='center',va='center',fontsize=10)
ax.text(1.25,-.36,'Outside distance from center',ha='center',fontsize=9)
ax.text(2.11,1.82,'Top shell',ha='center',fontsize=9,color='#805520')
ax.plot([1.72,2.5],[1.73,1.73],color='#b77919',lw=1.1)
ax.set_xlim(-.52,2.82);ax.set_ylim(-.54,2.12);ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.98,bottom=.07,top=.9,wspace=.10)
stamp=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Title':'The conflict-shell rule'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'The conflict-shell rule'})
plt.close(fig)
