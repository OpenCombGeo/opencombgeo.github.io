"""Draw the two local counts used for the parity argument."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(7.1,2.38))
ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,7.1),ylim=(0,2.38));ax.axis('off')
navy='#163556'; teal='#017970'; rust='#b34b21'; grey='#a3afbf'
def edge(p,q,color,lw=1.5,ls='-'):
    ax.plot(*zip(p,q),c=color,lw=lw,ls=ls,solid_capstyle='round')
def mark(p,label,left):
    ax.scatter(*p,s=49,c=teal if left else rust,marker='o' if left else 's',ec='white',lw=.8,zorder=4)
    ax.text(p[0]+(-.145 if left else .145),p[1],'$'+label+'$',ha='right' if left else 'left',va='center',color=navy,fontsize=14)
for x,t in ((1.76,'Four partners of one edge'),(5.34,'One crossing per edge pair')):
    ax.text(x,2.15,t,color=navy,ha='center',va='center',weight='bold',fontsize=10)
edge((3.55,.14),(3.55,2.24),'#d9dfe5',.7)
P=[(.94,1.67),(.65,1.11),(.89,.30)];Q=[(2.62,1.72),(2.93,1.12),(2.65,.31)]
for i in [0,2]:
    for j in [0,2]:edge(P[i],Q[j],navy)
edge(P[1],Q[1],rust,1.8,'--')
for n,s in enumerate(['_-','','_+']):
    mark(P[n],'i'+s,True);mark(Q[n],'j'+s,False)
a,b,c,d=(4.32,1.62),(4.46,.32),(6.27,.28),(6.39,1.65)
for u,v in [(a,d),(b,c)]:edge(u,v,grey,1.25,'--')
for u,v in [(a,c),(b,d)]:edge(u,v,navy,1.7)
edge(a,b,teal,2.7);edge(c,d,rust,2.7)
for p,t in zip((a,b,c,d),'abcd'):mark(p,t,t in 'ab')
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=300,metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
