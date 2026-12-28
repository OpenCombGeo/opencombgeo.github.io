"""Reproducible schematic for the exact nested network example.
No search or mathematical verification is performed by this drawing.
"""
import os
os.environ.setdefault("MPLCONFIGDIR","/tmp/ocg-graphic-ttsp-mpl")
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

root=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.2,
                     "pdf.fonttype":42,"axes.spines.top":False,
                     "axes.spines.right":False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.5,2.95),
                         gridspec_kw={"width_ratios":[1.10,1]})
A='#266b75'; B='#bb7a30'; C='#62538b'; dark='#22313a'
p={"s":(0,0),"a":(.8,.65),"b":(.8,-.52),"u":(1.6,0),
   "c":(2.4,0),"t":(3.2,0),"d":(1.6,-1.2)}
edges=[
    (("s","a"),A),(("a","u"),A),(("s","b"),A),(("b","u"),A),
    (("u","c"),B),(("c","t"),B),
    (("s","d"),C),(("d","t"),C)]
for (u,v),col in edges:
    x,y=zip(p[u],p[v]);ax.plot(x,y,color=col,lw=2.2,zorder=1)
for k,(x,y) in p.items():
    ax.scatter([x],[y],s=42,edgecolors=dark,linewidths=.8,
               facecolors='white',zorder=3)
    dx,dy={"s":(-.15,.16),"t":(.15,.16),"u":(0,.15),
           "a":(0,.15),"b":(0,.14),"c":(0,.15),"d":(0,-.17)}[k]
    ax.text(x+dx,y+dy,k,ha='center',va='center',color=dark,
            fontsize=10.4,fontstyle='italic')
ax.set_xlim(-.35,3.55);ax.set_ylim(-1.62,1.02)
ax.set_aspect('equal');ax.axis('off')
ax.set_title("Series then parallel", pad=5,fontsize=11.2,fontweight='medium')
handles=[Line2D([0],[0],lw=2.4,color=A,label='two paths'),
         Line2D([0],[0],lw=2.4,color=B,label='series path'),
         Line2D([0],[0],lw=2.4,color=C,label='final parallel path')]
ax.legend(handles=handles, loc='upper center', bbox_to_anchor=(.5,-.025),
          frameon=False, ncol=1, fontsize=8.5,labelspacing=.3)

def convolution(a,b): return Counter({k:sum(a.get(i,0)*b.get(k-i,0) for i in a)
                                      for k in range(min(a)+min(b),max(a)+max(b)+1,2)})
path=Counter({-2:1,0:2,2:1})
initial=Counter({k:v*v for k,v in path.items()})
series=convolution(initial,path)
final=Counter({k:series[k]*path[k] for k in path})
assert [series[k] for k in [-4,-2,0,2,4]]==[1,6,10,6,1]
assert [final[k] for k in [-2,0,2]]==[6,20,6] and sum(final.values())==32
xs=[-4,-2,0,2,4]
for off,prof,col,label in [(-.42,initial,A,'first parallel'),
                            (0,series,B,'series'),
                            (.42,final,C,'final parallel')]:
    vals=[prof.get(k,0) for k in xs]
    bx.bar([v+off for v in xs],vals,width=.37,color=col,label=label)
    if prof==final:
        for x,y in zip(xs,vals):
            if y:bx.text(x+off,y+.55,str(y),ha='center',va='bottom',fontsize=8.4,color=dark)
bx.set_xticks(xs);bx.set_ylim(0,23.5);bx.set_yticks([0,5,10,15,20])
bx.set_xlabel("Terminal height");bx.set_ylabel("Number of heights")
bx.tick_params(size=3,labelsize=9)
bx.set_title("Height profile",pad=5,fontsize=11.2,fontweight='medium')
bx.legend(frameon=False,loc='upper left',fontsize=8.0,labelspacing=.32)
fig.subplots_adjust(left=.035,right=.98,bottom=.22,top=.88,wspace=.27)
date=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(root/'figure-1.pdf',metadata={"Title":"Nested series-parallel network",
                                         "Creator":"OpenCombGeo","CreationDate":date,"ModDate":date})
fig.savefig(root/'figure-1.png',dpi=190,metadata={"Software":"OpenCombGeo"})
