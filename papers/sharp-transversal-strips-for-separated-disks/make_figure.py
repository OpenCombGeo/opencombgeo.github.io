"""Reproduce the two-panel diagram. Only the visualization uses floating point."""
from pathlib import Path
import math, zipfile
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon
from matplotlib.collections import PatchCollection
p=Path(__file__).resolve().parent
dark='#243a47'; teal='#00675f'; pale='#daeae7'; ochre='#9c641f'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.77),gridspec_kw={'width_ratios':[1.0,1.22]})
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
ax=axs[0]; R=2/math.sqrt(5); phi=(1+math.sqrt(5))/2
vs=[(R*math.cos(math.radians(90+72*i)),R*math.sin(math.radians(90+72*i))) for i in range(5)]
vs=[(x,y-min(v[1] for v in vs)) for x,y in vs]
for x,y in vs: ax.add_patch(Circle((x,y),.5,edgecolor=dark,facecolor='#f6faf9',lw=1.1))
ax.add_patch(Rectangle((-1.48,.5),2.96,phi-1,edgecolor='none',facecolor='#d49f4c',alpha=.23))
for y in (.5,phi-.5): ax.plot([-1.48,1.48],[y,y],ls=(0,(4,2)),lw=1.1,c=ochre)
ax.add_patch(Polygon(vs,closed=True,fill=False,lw=1.0,edgecolor=teal))
for x,y in vs: ax.plot(x,y,'o',color=teal,ms=3.1)
ax.set(xlim=(-1.5,1.5),ylim=(-.64,2.29))
ax.set_title('Extremal five disks',fontsize=10,color=dark,pad=2)
ax=axs[1]
# Use the actual integer rejection predicates. Only certified local project code is loaded.
with zipfile.ZipFile(p/'verification.zip') as ar:
 source=ar.read('verify_separated.py').decode()
ns={'__name__':'geometry_for_illustration'}
exec(compile(source,'verify_separated.py','exec'),ns)
L=ns['L'];a=161*L//100;b=L//10;c=L
anc=((0,0,a,a),(b,b,0,0),(-c,-c,0,0))
V=ns['cells'](anc,L//36)
rects=[Rectangle((x/L,y/L),(X-x)/L,(Y-y)/L) for x,X,y,Y in V]
ax.add_collection(PatchCollection(rects,facecolor='#96c5bb',edgecolor='#5d998f',linewidths=.13))
x0=min(x for x,X,y,Y in V)/L-.10;x1=max(X for x,X,y,Y in V)/L+.10
x0=min(x0,-1.13);x1=max(x1,.26)
for yy in (0,a/L): ax.plot([x0,x1],[yy,yy],color='#8c9ba0',lw=.8,ls=(0,(3,3)))
ax.plot([0,0],[-.04,a/L+.05],color='#8c9ba0',lw=.7,ls=':')
for (x,y),label,offset in [((0,a/L),'A',(0,.126)),((b/L,0),'B',(.035,-.133)),((-c/L,0),'C',(0,-.133))]:
 ax.plot(x,y,'o',ms=4,color=dark);ax.text(x+offset[0],y+offset[1],label,fontsize=9,ha='center',va='center',color=dark)
ax.set(xlim=(x0-.03,x1+.03),ylim=(-.25,a/L+.24));ax.set_title('Cells allowed by three anchors',fontsize=10,pad=2,color=dark)
fig.subplots_adjust(left=.025,right=.985,bottom=.045,top=.9,wspace=.10)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'An extremal pentagon and a supporting-strip cell cover'})
fig.savefig(p/'figure-1.png',dpi=215,facecolor='white')

