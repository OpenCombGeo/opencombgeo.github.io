from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from datetime import datetime, timezone
p=Path(__file__).parent
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.25),gridspec_kw={'width_ratios':[1.15,1]})
teal='#176a73'; gray='#7c858b'; ink='#233745'; red='#b64747'
ax=axs[0]
v={'b':(0,0),'i':(1,0),'j':(0,1),'w':(1,1)}
for a,c,active in [('b','i',False),('b','j',False),('i','w',True),('j','w',True)]:
 x,y=v[a]; xx,yy=v[c]; ax.plot([x,xx],[y,yy],color=teal if active else gray,lw=2.4 if active else 1.2,ls='-' if active else '--')
for key,(x,y) in v.items():ax.scatter(x,y,s=85,facecolor='white' if key=='b' else teal,edgecolor=gray if key=='b' else teal,zorder=3)
ax.text(-.09,-.10,'$b$',ha='right',va='top',color=gray);ax.text(1.09,-.09,'$b^i$',ha='left',va='top',color=ink)
ax.text(-.10,1.02,'$b^j$',ha='right',va='center',color=ink);ax.text(1.09,1.03,'$w=b^{ij}$',ha='left',va='center',color=ink)
ax.text(.5,-.35,'Boolean square',ha='center',color=ink,fontsize=11)
ax.set(xlim=(-.5,1.6),ylim=(-.45,1.27),aspect='equal');ax.axis('off')
ax=axs[1]
v={'i':(0,.65),'j':(1,1.24),'k':(1,.03)}
for a,c in [('i','j'),('i','k')]:
 x,y=v[a];xx,yy=v[c]; ax.add_patch(FancyArrowPatch((x,y),(xx,yy),arrowstyle='-|>',mutation_scale=12,lw=2.2,color=teal,shrinkA=10,shrinkB=10))
ax.plot([1,1],[.18,1.08],ls='--',lw=1.5,color=red)
ax.text(1,.65,'×',color=red,ha='center',va='center',fontsize=20,bbox={'facecolor':'white','edgecolor':'none','pad':.4})
for key,(x,y) in v.items():
 ax.scatter(x,y,s=70,color=teal,zorder=3)
 ax.text(x-.09 if key=='i' else x+.10,y,key,ha='right' if key=='i' else 'left',va='center',color=ink)
ax.text(.57,-.15,'Forbidden orientation in $L_b$',ha='center',color=ink,fontsize=10.6)
ax.set(xlim=(-.35,1.55),ylim=(-.28,1.48),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.03,wspace=.10)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
