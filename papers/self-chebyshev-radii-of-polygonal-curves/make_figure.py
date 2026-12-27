"""Figure 1. Exact sets T+(T-T)/4 and 3(T-T)/2, drawn to scale."""
from pathlib import Path
from math import sqrt,sin,cos,pi
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle,Arc
p=Path(__file__).resolve().parent
def hull(points):
    v=sorted(set((round(x,12),round(y,12)) for x,y in points))
    def half(seq):
        out=[]
        for x in seq:
            while len(out)>=2 and ((out[-1][0]-out[-2][0])*(x[1]-out[-2][1])-
                                 (out[-1][1]-out[-2][1])*(x[0]-out[-2][0]))<=1e-10:out.pop()
            out.append(x)
        return out
    return half(v)[:-1]+half(v[::-1])[:-1]
T=[(-.5,-sqrt(3)/6),(.5,-sqrt(3)/6),(0,sqrt(3)/3)]
Z=hull([(x-X,y-Y) for x,y in T for X,Y in T])
P=hull([(x+X/4,y+Y/4) for x,y in T for X,Y in Z]);Q=[(1.5*x,1.5*y) for x,y in Z]
fig,axes=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'wspace':.1})
for ax,vs in zip(axes,[P,Q]):
    ax.set_aspect('equal'); ax.axis('off')
    ax.add_patch(Polygon(vs,closed=True,facecolor='#f1f5f4',edgecolor='#253235',linewidth=1.5))
    ax.scatter(*zip(*vs),s=11,color='#253235',zorder=4)
a=axes[0];yb=min(y for x,y in P);yt=max(y for x,y in P)
low=[q for q in P if q[1]==yb];hi=[q for q in P if q[1]==yt]
a.plot(*zip(*low),color='#006963',lw=3,zorder=3);a.plot(*zip(*hi),color='#a54731',lw=3,zorder=3)
for X,Y in hi:a.plot([0,X],[yb,Y],lw=1.2,color='#a54731',linestyle='--')
a.scatter(0,yb,s=18,color='#006963',zorder=5);a.text(0,yb-.10,'midpoint of '+r'$E$',ha='center',va='top',fontsize=9)
a.text(0,yt+.075,r'$F$',ha='center',va='bottom',fontsize=11);a.annotate('',xy=(-.80,yt),xytext=(-.80,yb),arrowprops=dict(arrowstyle='<->',color='#535c5b',lw=.8));a.text(-.85,(yb+yt)/2,r'$w$',ha='right',va='center',fontsize=10)
a.text(.265,.07,r'$P$',fontsize=12,ha='center');a.set_xlim(-1.12,1);a.set_ylim(yb-.25,yt+.23)
a=axes[1];r=1.5;u=min(y for x,y in Q);ends=sorted((x,y) for x,y in Q if abs(y-u)<1e-8)
a.add_patch(Circle((0,0),r,facecolor='none',edgecolor='#91a5a1',lw=1,linestyle='--',zorder=2))
for x,y in ends:a.plot([0,x],[0,y],color='#7d8886',lw=.9)
a.plot([0,0],[0,u],color='#7d8886',ls=':',lw=.8)
a.scatter(0,0,color='#253235',s=12,zorder=5);a.plot(*zip(*ends),color='#006963',lw=3,zorder=3)
a.add_patch(Arc((0,0),.9,.9,theta1=270,theta2=300,lw=1,color='#a54731'))
a.text(.16,-.58,r'$s$',color='#a54731',ha='center',fontsize=9)
a.text(-.13,-.7,r'$w$',ha='right',fontsize=10);a.text(0,u-.12,r'$a+b$',ha='center',va='top',fontsize=10)
a.text(.11,.47,r'$P-P$',fontsize=11,ha='center');a.set_xlim(-1.62,1.62);a.set_ylim(-1.66,1.57)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.03)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Opposite supporting faces and their difference chord'})
fig.savefig(p/'figure-1.png',dpi=215,facecolor='white')
