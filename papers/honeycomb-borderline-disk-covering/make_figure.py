from pathlib import Path
from datetime import datetime, timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# Exact lattice positions in the chosen Eisenstein basis.
def N(a,b):
    return a*a-a*b+b*b
def xy(a,b):
    return (a-b/2, b*math.sqrt(3)/2)
R=math.sqrt(39)/2
hole=math.sqrt(13)-R
P=[(a,b) for a in range(-8,9) for b in range(-8,9) if (a+b)%3]
ink='#34495b'
blue='#4476a5'
red='#b66138'
muted='#c7d0d5'
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix',
                     'font.size':10,'pdf.fonttype':42,'savefig.dpi':200})
fig,axs=plt.subplots(1,2,figsize=(6.3,3.55))
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.88,wspace=.10)
for ax,c in zip(axs,[(0,0),(.5,.5)]):
    cx,cy=xy(*c)
    pts_inside=[]
    pts_outside=[]
    for a,b in P:
        x,y=xy(a,b)
        if abs(x-cx)>3.85 or abs(y-cy)>3.85: continue
        if 4*N(a-c[0],b-c[1])<=39: pts_inside.append((x,y))
        else: pts_outside.append((x,y))
    ax.add_patch(Circle((cx,cy),R,fc='#f2f6f7',ec=ink,lw=1.15,zorder=1))
    ax.scatter(*zip(*pts_outside),s=11,c=muted,zorder=2,linewidths=0)
    ax.scatter(*zip(*pts_inside),s=22,c=ink,zorder=4,linewidths=0)
    ax.set_xlim(cx-3.85,cx+3.85);ax.set_ylim(cy-3.85,cy+3.85)
    ax.set_aspect('equal');ax.axis('off')
    ax.scatter([cx],[cy],s=38,marker='+',color=ink,zorder=6,linewidths=1.4)
    if c==(0,0):
        ax.add_patch(Circle((cx,cy),hole,fc='#fce9df',ec=red,lw=1.15,zorder=3,linestyle='--'))
        ax.text(.12,-.75,r'$r_*$',color=red,ha='left',va='center',fontsize=11)
        ax.set_title(r'Face center: $24$ points',fontsize=11,pad=7)
    else:
        for ps,color,label in [([(4,3),(-3,-2)],blue,r'$\alpha_1$'),
                               ([(3,4),(-2,-3)],red,r'$\alpha_2$')]:
            x,y=zip(*(xy(a,b) for a,b in ps))
            ax.plot(x,y,color=color,lw=1.7,zorder=3)
            ax.scatter(x,y,s=45,c=color,zorder=5,linewidths=.6,edgecolor='white')
        ax.set_title(r'Midpoint $c_*$: $26$ points',fontsize=11,pad=7)
        # Separate color key from geometry to avoid overlapping diameter labels.
        ax.text(cx-3.1,cy-3.55,r'$\alpha_1$',color=blue,ha='center',va='center',fontsize=11)
        ax.text(cx+3.1,cy-3.55,r'$\alpha_2$',color=red,ha='center',va='center',fontsize=11)
p=Path(__file__).resolve().parent
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,26,tzinfo=timezone.utc),'ModDate':datetime(2026,12,26,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=200,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
