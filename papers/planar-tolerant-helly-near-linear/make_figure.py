"""Radial chord diagram from the coordinates of the original schematic."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import cos,sin,radians
import numpy as np
fig,ax=plt.subplots(figsize=(4.5,4.6))
d=[20,55,72,90,108,125,160,212,270,328]
pts=np.array([(cos(radians(t)),sin(radians(t))) for t in d])
ink,jade,copper='#23454b','#17736f','#b35d30'
ax.fill(*pts[[0,1,5,6,7,8,9]].T,color=jade,alpha=.12)
ax.fill(*pts[[0,6,3]].T,color=copper,alpha=.17)
ax.plot(*pts[list(range(10))+[0]].T,color=ink,lw=1,alpha=.64)
ax.plot(*pts[[0,6,3,0]].T,color=copper,lw=1.6)
ax.plot(*pts[[1,5]].T,color=jade,lw=2.2)
ax.plot([0,0],[0,1],color=ink,lw=1,dashes=(2,2))
ax.scatter(*pts.T,color=ink,s=13,zorder=6)
for i,t,x,y in [(0,'A',.10,.04),(6,'B',-.10,.04),(1,'a',.055,.084),(5,'b',-.055,.084),(3,'p_i',0,.10)]:
    ax.text(pts[i,0]+x,pts[i,1]+y,'$'+t+'$',color=ink,fontsize=13,ha='center',va='center')
for t,y,x in [('x_0',0,-.10),('q',pts[1,1],.075),("q'",pts[0,1],.09)]:
    ax.plot(0,y,'o',color=ink,ms=4,zorder=6)
    ax.text(x,y-.075,'$'+t+'$',fontsize=13,color=ink,ha='center',va='center')
ax.set(xlim=(-1.17,1.17),ylim=(-1.07,1.21),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99)
fig.savefig('figure-1.png',dpi=200,metadata={'Software':'OpenCombGeo'})
