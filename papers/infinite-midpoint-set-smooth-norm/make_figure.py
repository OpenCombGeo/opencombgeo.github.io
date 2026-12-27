"""Generate the optional card illustration; it is not part of the proof.

Parameters u on the x axis are measured in radians. Filled markers are dyadic
sample values, and the continuous curve is only a guide: its sign between
points of T is not part of the assertion.
"""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
s,t=1/8,1/32
def q(u):
    # 1-cos(a) = 2sin(a/2)^2, including at the double zero.
    return (2*math.sin((u-t)/2)**2)*(2*math.sin((u-s)/2)**2-math.sin(s/4)**2)
fig,ax=plt.subplots(figsize=(6.3,3.55),layout='constrained')
x=[s*i/500 for i in range(501)]
ax.axhline(0,color='#899394',lw=.8); ax.plot(x,[1e6*q(u) for u in x],color='#63737a',lw=1.6,zorder=1)
dy=[s/(2**j) for j in range(8)]
ax.scatter([0]+dy,[1e6*q(u) for u in [0]+dy],s=22,color='#004646',edgecolors='white',linewidths=.5,zorder=2)
ax.annotate(r'$q(t)=0$',(t,0),(6,15),textcoords='offset points',fontsize=10,color='#162527')
ax.annotate(r'$q(s)<0$',(s,1e6*q(s)),(-54,5),textcoords='offset points',fontsize=10,color='#162527')
ax.set_xticks([0,t,2*t,3*t,s],['0',r'$t=1/32$',r'$1/16$',r'$3/32$',r'$s=1/8$'])
ax.set_xlim(-.003,.131);ax.set_xlabel(r'$u$ (radians)');ax.set_ylabel(r'$10^6\,q_{s,t}(u)$')
for side in ('top','right'): ax.spines[side].set_visible(False)
for side in ('left','bottom'): ax.spines[side].set_color('#96a1a1')
ax.tick_params(colors='#344344');ax.text(.98,.96,'Dots: parameters in $T$',ha='right',va='top',transform=ax.transAxes,color='#344344',fontsize=9)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':'A supporting trigonometric polynomial at dyadic parameters'})
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A supporting trigonometric polynomial at dyadic parameters','CreationDate':None,'ModDate':None})
