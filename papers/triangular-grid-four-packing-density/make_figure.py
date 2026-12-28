from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

def norm(p):
    x,y=p
    return max(abs(x),abs(y),abs(x+y))
def add(p,q): return (p[0]+q[0],p[1]+q[1])
def sub(p,q): return (p[0]-q[0],p[1]-q[1])
def ball(r):
    return [(x,y) for x in range(-r,r+1) for y in range(-r,r+1) if norm((x,y))<=r]
def xy(p):
    x,y=p
    return x+y/2, math.sqrt(3)*y/2
def dots(ax, P, **kw):
    X,Y=zip(*map(xy,P))
    ax.scatter(X,Y,**kw)
def seg(ax,P,**kw):
    X,Y=zip(*map(xy,P));ax.plot(X,Y,**kw)

B=ball(2);R=[p for p in ball(3) if norm(p)==3]
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':10})
fig,axs=plt.subplots(1,2,figsize=(8.0,4.0),layout='constrained')
for ax,w,t in zip(axs,[(1,4),(2,3)],[2,3]):
    other=[add(w,p) for p in B]
    covered=[p for p in R if norm(sub(p,w))<=2]
    allsites=set(B)|set(R)|set(other)
    for p in sorted(allsites):
        for d in [(1,0),(0,1),(1,-1)]:
            q=add(p,d)
            if q in allsites:seg(ax,[p,q],color='#e5e7eb',lw=.6,zorder=0)
    dots(ax,B,s=20,color='#467797',zorder=2)
    dots(ax,other,s=20,color='#be7756',zorder=2)
    dots(ax,R,s=25,facecolors='none',edgecolors='#6e7781',linewidths=.85,zorder=3)
    dots(ax,covered,s=58,marker='D',color='#14806a',edgecolors='white',linewidths=.5,zorder=4)
    for p,col in [((0,0),'#1c344b'),(w,'#7c3e22')]:
        dots(ax,[p],s=56,marker='o',color=col,zorder=5)
    s=sorted([p for p in B if sum(p)==2])
    s2=sorted([p for p in other if sum(p)==sum(w)-2])
    seg(ax,s,color='#1c344b',lw=1.6,zorder=1)
    seg(ax,s2,color='#7c3e22',lw=1.6,zorder=1)
    ax.set_title(f'Contact with $t(w)={t}$',pad=6)
    v=xy((0,0));u=xy(w)
    ax.annotate('0',v,xytext=(-8,-13),textcoords='offset points',ha='center')
    ax.annotate('w',u,xytext=(8,9),textcoords='offset points',ha='center')
    ax.set_aspect('equal'); ax.axis('off'); ax.margins(.13)
legend=[Line2D([],[],marker='o',ls='',color='#467797',label='Central ball'),
        Line2D([],[],marker='o',ls='',color='#be7756',label='Contact ball'),
        Line2D([],[],marker='o',ls='',markerfacecolor='none',color='#6e7781',label='Ring'),
        Line2D([],[],marker='D',ls='',color='#14806a',label='Covered ring sites')]
fig.legend(handles=legend,loc='outside lower center',ncols=4,frameon=False,fontsize=8)
out=Path(__file__).resolve().parent
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
