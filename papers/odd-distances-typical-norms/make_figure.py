"""The degree-three simplex: shifts and their coefficients modulo three."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from itertools import product

fig, axes = plt.subplots(1,2,figsize=(6.55,2.52))
corners = np.array([[-.5,0],[.5,0],[0,np.sqrt(3)/2]])
navy, teal, rust = '#193b59','#006f71','#aa421d'
for a in axes:
    a.set_aspect('equal')
    a.axis('off')
    a.set_xlim(-1.88,1.88)
    a.set_ylim(-.3,2.96)
for h in product(range(3),repeat=3):
    if sum(h)!=2: continue
    pts = h@corners+corners
    color = navy if max(h)==2 else teal
    axes[0].fill(*pts.T, fc='#e6eef7' if color==navy else '#d6f1ec',ec=color,lw=1.1)
    axes[0].text(*(pts.mean(axis=0)-[0,.01]),str(1 if color==navy else 2), color=color,
                 ha='center',va='center',fontsize=12)
    axes[1].plot(*np.vstack([pts,pts[0]]).T,color='#b5c3cc',lw=.8)
axes[1].plot(*(3*corners[[0,1,2,0]]).T,color=rust,lw=1.65)
for v in product(range(4),repeat=3):
    if sum(v)!=3: continue
    pos = v@corners
    axes[0].scatter(*pos,s=17,color=navy,zorder=3)
    axes[1].text(*pos,str(int(max(v)==3)),fontsize=12,ha='center',va='center',
                 color=rust if max(v)==3 else navy,
                 bbox=dict(boxstyle='circle,pad=.09',facecolor='white',edgecolor='none'))
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
for ext in ('png','pdf'):
    fig.savefig('figure-1.'+ext,dpi=190)
