"""Orthographic view from (-1,-1,-1) of cubes of side 1/2."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
from itertools import product
from fractions import Fraction as F
assert F(28,10)**3<F(47,10)**2 and 9*F(19,10)**3>F(78,10)**2
fig,axes=plt.subplots(1,4,figsize=(10,3.15))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.01,wspace=.04)
ink='#183551'
V=np.array([[-3**.5/2,-.5],[3**.5/2,-.5],[0,1.]])
E=np.eye(3)
for i,ax in enumerate(axes):
 ax.set(xlim=(-2.33,2.33),ylim=(-2.65,2.91),aspect='equal')
 ax.axis('off')
 cells=[np.array(p) for p in product([0,1],repeat=3) if sum(p)<=1 and (not i or not p[i-1])]
 assert len(cells)==4-bool(i)
 for p in reversed(cells):
  for j in range(3):
   if p[j]:continue
   u,v=np.delete(E,j,axis=0)
   face=(p+np.array([0*u,u,u+v,v]))@V
   color=(['#93d1c9','#62b2b1','#c4e7df'] if sum(p) else ['#ffe2ac','#e9ba78','#fff1d2'])[j]
   ax.add_patch(Polygon(face,facecolor=color,edgecolor=ink,lw=1.2))
 for k,(x,y) in enumerate(V):
  if i!=k+1:ax.text(2.30*x,2.46*y-.08 if k==2 else 2.07*y-.26,'$x_'+str(k+1)+'$',color=ink,fontsize=14,ha='center',va='center')
 label='$D$' if not i else r'$D_{\{'+str(i)+r'\}}$'
 ax.text(0,-2.14,label,color=ink,fontsize=18,ha='center',va='center')
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=180)
