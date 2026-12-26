"""Draw the exact Euclidean equilateral-triangle example in Figure 1."""
from pathlib import Path
from math import sqrt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
a=(sqrt(13)-1)/6
h=sqrt(3)/2
A=(0,0); B=(1,0); C=(.5,h)
L=(a,sqrt(3)*a); U=(1-a,sqrt(3)*a)
LL=(a,0); UU=(1-a,0)
fig,ax=plt.subplots(figsize=(3.9,3.2))
for points,color in [( [A,LL,L],'#d2e8e4'),([LL,UU,U,C,L],'#f4e3b4'),([UU,B,U],'#d2e8e4')]:
    ax.add_patch(Polygon(points,closed=True,facecolor=color,edgecolor='#1c514f',linewidth=1.5))
ax.plot([0,1,.5,0],[0,0,h,0],color='#23403f',lw=1.4)
for i,j,textpos in [(A,L,(.19,.47)),(C,LL,(.38,.29)),(B,U,(.74,.47))]:
    ax.plot([i[0],j[0]],[i[1],j[1]],linestyle=(0,(4,2)),lw=1.8,color='#7b472d',zorder=4)
# The outer diameters follow the upper sides, so place a dashed line just on top of them.
for x,y in [A,B,C,L,U,LL,UU]:
    ax.plot(x,y,'o',ms=2.8,color='#23403f',zorder=5)
ax.text(.22,.15,'$K_1$',ha='center',va='center',fontsize=12,color='#183f3b')
ax.text(.51,.42,'$K_2$',ha='center',va='center',fontsize=12,color='#183f3b')
ax.text(.78,.15,'$K_3$',ha='center',va='center',fontsize=12,color='#183f3b')
for x,j in [(0,'$0$'),(a,'$a$'),(1-a,'$1-a$'),(1,'$1$')]:
    ax.text(x,-.045,j,ha='center',va='top',fontsize=11)
ax.set_aspect('equal'); ax.set_xlim(-.09,1.09); ax.set_ylim(-.12,h+.06); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
