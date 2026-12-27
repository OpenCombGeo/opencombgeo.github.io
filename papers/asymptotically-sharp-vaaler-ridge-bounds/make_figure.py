"""Produce the illustrative facet-plane cover and exact comparison curves."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

plt.rcParams.update({'font.size':10, 'font.family':'DejaVu Sans'})
fig,axes=plt.subplots(1,2,figsize=(8.5,3.05),gridspec_kw={'width_ratios':[1,1.22]})
ax=axes[0]
P=np.array([[.25,-.6],[2.5,-.35],[2.3,1.6],[.9,1.25]])
b=np.array([-.65,.30])
a=np.array([.50,.14]) # schematic nearest point, not part of proof
cl=['#80b1d3','#a6dba0','#fdb863','#b2abd2']
for i in range(len(P)):
    x,y=P[i],P[(i+1)%len(P)]
    ax.add_patch(Polygon([b,x,y],closed=True,facecolor=cl[i],alpha=.23,edgecolor='none'))
    ax.plot([b[0],x[0]],[b[1],x[1]],color='#65778a',lw=.8,ls='--')
ax.add_patch(Polygon(P,closed=True,fill=False,edgecolor='#1f4051',linewidth=2))
ax.scatter(*b,s=28,color='#b14c2b',zorder=4)
ax.text(b[0]-.05,b[1]+.14,r'$b_1$',color='#9a3e21',ha='right',va='bottom')
ax.text(1.75,.65,r'$F_1$',color='#1f4051',ha='center',fontsize=12)
ax.plot(*P[[1,2]].T,color='#04785a',lw=3)
mid=(P[1]+P[2])/2
ax.scatter(*mid,s=18,color='#04785a')
ax.text(mid[0]+.12,mid[1],r'$F_2$',color='#04785a',va='center')
ax.set_xlim(-1.1,2.95);ax.set_ylim(-.9,1.85);ax.set_aspect('equal');ax.axis('off')
ax.set_title('Hybrid facet cover',fontsize=10)
ax=axes[1]
t=np.linspace(0,3.1,500)
for y,c in [(1,'#b14c2b'),(3,'#26788e'),(10,'#4e8d4a')]:
    H=2+1/y; v=np.sqrt(1+t)*H/(H+t)
    ax.plot(t,v,color=c,lw=1.8,label=f'$y={y}$')
    opt=1/y
    ax.scatter(opt,H/(2*np.sqrt(H-1)),color=c,zorder=5,s=18)
ax.plot(t,2*np.sqrt(1+t)/(2+t),color='#65778a',ls='--',label=r'$y\to\infty$')
ax.axhline(1,lw=.8,color='#a3a3a3')
ax.set_xlim(0,3.1);ax.set_ylim(.77,1.08);ax.set_xlabel('$t$')
ax.set_ylabel('comparison factor');ax.grid(alpha=.18)
ax.legend(frameon=False,loc='lower left',fontsize=8,ncol=2)
ax.set_title('Conditional gap bound',fontsize=10)
fig.tight_layout(pad=1)
fig.savefig('figure-1.pdf',bbox_inches='tight')
fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
