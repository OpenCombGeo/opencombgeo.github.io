from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from datetime import datetime, timezone
p=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(8,2.85),gridspec_kw={'width_ratios':[1,1.65]})
a=.7; h=(1+a)/2
ax=axs[0]
poly=[(-a,-1),(a,-1),(1,0),(a,1),(-a,1),(-1,0)]
ax.add_patch(Polygon(poly,closed=True,facecolor='#e8f2f1',edgecolor='#1b4743',linewidth=1.6))
ax.plot([-a,a],[1,1],color='#b34132',lw=3)
ax.plot([-a,a],[-1,-1],color='#b34132',lw=3)
for y in [-.5,.5]:
 ax.plot([-h,h],[y,y],ls='--',color='#547a76',lw=1)
ax.axhline(0,color='#9a9a9a',lw=.8); ax.axvline(0,color='#9a9a9a',lw=.8)
ax.annotate('$h$',(h,.5),xytext=(7,5),textcoords='offset points')
ax.text(.04,.77,'$y=1/2$',ha='left',va='center',color='#365f5b')
ax.text(0,1.12,'long facet',ha='center',color='#9a3528')
ax.set_xlim(-1.35,1.45); ax.set_ylim(-1.24,1.30); ax.set_aspect('equal'); ax.axis('off')
ax=axs[1]
low=[0,1,2]; high=[.35,1.65,2.65]
for xs,y in [(low,0),(high,1)]:
 ax.plot(xs,[y]*len(xs),lw=2,color='#1b4743')
 ax.plot([xs[0]-h/2,xs[0]],[y,y],color='#1b4743',ls=':',lw=1.5)
 ax.plot([xs[-1],xs[-1]+h/2],[y,y],color='#1b4743',ls=':',lw=1.5)
 for x in xs:ax.scatter(x,y,s=24,color='#1b4743',zorder=4)
for x in low:
 for y in high:
  if abs(x-y)<=a:
   ax.plot([x,y],[0,1],ls='--',color='#78909c',lw=1.2,zorder=1)
ax.plot([.35,1.65],[1,1],lw=2.8,color='#b34132',zorder=3)
ax.text(1,1.12,'added step',ha='center',color='#9a3528')
ax.plot([1,1.65],[0,1],ls='--',color='#b34132',lw=1.8,zorder=2)
t=(1+1.65)/2
ax.plot([t,t],[-.12,1.05],color='#5d5d5d',ls=':',lw=1)
ax.text(t,-.21,'$t$',ha='center')
ax.annotate('$u$',(1,0),xytext=(-8,-14),textcoords='offset points')
ax.annotate('$v$',(1.65,1),xytext=(3,8),textcoords='offset points')
ax.set_xlim(-.58,3.19); ax.set_ylim(-.35,1.37); ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.025,right=.985,bottom=.04,top=.96,wspace=.02)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
