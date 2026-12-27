"""Generate Figure 1. No graph enumeration or numerical certificate is used."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':10})
fig,ax=plt.subplots(figsize=(7.1,2.1)); ax.set_aspect('equal')
teal='#006565'; ink='#23383b'; gray='#62767a'; pale='#e6f4f2'
cx,cy=-2.50,0
xy=[(cx+.80*math.cos(math.pi/2+2*math.pi*i/5),cy+.80*math.sin(math.pi/2+2*math.pi*i/5)) for i in range(5)]
ax.plot(*zip(*(xy+[xy[0]])),color=ink,lw=1.5,zorder=1)
ax.scatter(*zip(*xy),s=43,c=teal,edgecolors='white',linewidths=.8,zorder=2)
ax.axvline(-1.00,ymin=.12,ymax=.88,lw=.8,c='#d4dddc')
pts={'o':(-.50,0),'1':(.35,.52),'2':(.35,-.52),'12':(1.48,0),'34':(2.94,.76),'35':(2.94,0),'45':(2.94,-.76)}
for u,v in [('o','1'),('o','2'),('1','12'),('2','12'),('12','34'),('12','35'),('12','45')]:
    a,b=pts[u],pts[v]
    ax.plot([a[0],b[0]],[a[1],b[1]],c=teal if u=='12' or v=='12' else gray,lw=1.25,zorder=0)
for label,(x,y) in pts.items():
    center=(label=='12')
    ax.add_patch(Circle((x,y),.18 if center else .145,edgecolor=teal if center else ink,lw=1,
                        facecolor=teal if center else ('white' if label=='o' else pale)))
    ax.text(x,y,label,ha='center',va='center',fontsize=8.2,weight='bold' if center else 'normal',color='white' if center else ink)
ax.text(-2.50,-1.05,'Pentagon',ha='center',fontsize=8.7,color=ink)
ax.text(1.27,-1.05,'Clebsch graph: a pair and its neighbors',ha='center',fontsize=8.7,color=ink)
ax.set_xlim(-3.55,3.54);ax.set_ylim(-1.20,1.10);ax.axis('off');fig.subplots_adjust(0,0,1,1)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Prime-power examples','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=215,bbox_inches='tight',pad_inches=.05)
