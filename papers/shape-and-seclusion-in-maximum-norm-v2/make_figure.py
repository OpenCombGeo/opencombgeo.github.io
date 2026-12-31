"""Directed triangle and the exposed positive faces of its staircase."""
from itertools import product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle
A=np.array([[0,0,1],[1,0,0],[0,1,0]])
B=2*np.eye(3,dtype=int)-A
# 7 B^{-1} = 4 I + 2 A + A^2. A legal z has z <= B^{-1} f <= 1.
H=4*np.eye(3,dtype=int)+2*A+A@A
assert np.array_equal(H@B,7*np.eye(3)) and np.all(H.sum(axis=1)==7)
grid=list(product(range(2),repeat=3))
tiles={f for f in grid if not any(np.all(B@z<=f) for z in grid[1:])}
assert tiles==set(grid)-{(1,1,1)}
ink='#123b4e';teal='#006c6e'
fig,ax=plt.subplots(figsize=(7.1,3.0))
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
ax.set(xlim=(-2.1,7.37),ylim=(-2,2),aspect='equal');ax.axis('off')
nodes=[(0,1.33),(1.35,-1),(-1.35,-1)]
for i,xy in enumerate(nodes):
 ax.add_patch(Circle(xy,.33,facecolor='#e5f4f0',edgecolor=ink,lw=1.5))
 ax.text(*xy,str(i+1),ha='center',va='center',fontsize=18,color=ink)
 for j in np.nonzero(A[i])[0]:
  ax.annotate('',xy=xy,xytext=nodes[j],arrowprops=dict(arrowstyle='-|>',lw=2.2,color=teal,shrinkA=22,shrinkB=22,mutation_scale=19))
# Parallel view from positive x,y,z. Grid indices and vertices in half units.
P=np.array([[-.87,.97,0],[-.37,-.51,1.0]])
assert np.all(np.cross(*P)>0)
I=np.eye(3,dtype=int)
count=[0,0,0]
for f in sorted(tiles):
 for i,e in enumerate(I):
  if tuple(f+e) in tiles:continue
  count[i]+=1
  u,v=I[(i+1)%3],I[(i+2)%3]
  corners=[P@(f+e+w-1)+[4.95,0] for w in [0,u,u+v,v]]
  ax.add_patch(Polygon(corners,closed=True,facecolor=['#acd9d5','#62acae','#e0f3f0'][i],edgecolor=ink,lw=1.25,joinstyle='round'))
assert count==[4]*3
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220)
