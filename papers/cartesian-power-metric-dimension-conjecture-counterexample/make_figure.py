"""The 21 vertices of J(7,2) represented by edges of the complete graph."""
from itertools import combinations
from math import cos,sin,pi
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(9,4.7),dpi=160)
ax.set(xlim=(0,13.5),ylim=(0,7)); ax.set_aspect('equal'); ax.axis('off')
navy='#183550'; sea='#08776b'; rust='#c54c22'; gray='#91a2ae'
def label(x,y,t,k=11,c=navy,b=False,align='left'):
    ax.text(x,y,t,fontsize=k,ha=align,va='center',color=c,weight='bold' if b else 'normal',zorder=6)
label(.25,6.53,'A 21-vertex counterexample',16,navy,True)
O=(3,3.18)
v=[(O[0]+2.46*cos(pi/2+pi/7-i*2*pi/7),O[1]+2.46*sin(pi/2+pi/7-i*2*pi/7)) for i in range(7)]
count=[0,0,0]
for i,j in combinations(range(7),2):
    dist=2-len({i,j}&{0,1});count[dist]+=1
    ax.plot(*zip(v[i],v[j]),color=[rust,sea,gray][dist],lw=[3.5,1.65,1.25][dist],zorder=3-dist)
assert count==[1,10,10]
for i,(x,y) in enumerate(v):
    ax.scatter(x,y,s=320,color=rust if i<2 else navy,edgecolor='white',linewidth=1,zorder=4)
    label(x,y,str(i+1),10,'white',True,'center')
label(6.32,5.28,'Each edge represents a vertex of J(7, 2).',10.6,navy,True)
label(6.32,4.62,'Two vertices are adjacent if their edges touch',10)
label(6.32,4.16,'at a shared endpoint.',10)
label(6.32,3.31,'Distances from the pair {1, 2}',11,navy,True)
for j,(c,name) in enumerate([(rust,'0     The pair itself'),(sea,'1     10 pairs sharing one endpoint'),(gray,'2     10 disjoint pairs')]):
    y=2.58-j*.72;ax.plot([6.36,7.05],[y,y],color=c,lw=3)
    label(7.32,y,name,10.2)
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99)
fig.savefig(Path(__file__).with_name('figure-1.png'))


# Prepare the wheel schematic for the manuscript as well as the Johnson card.
import subprocess,sys
subprocess.run([sys.executable,'-B',str(Path(__file__).parent/'figures/wheel.py')],check=True)
