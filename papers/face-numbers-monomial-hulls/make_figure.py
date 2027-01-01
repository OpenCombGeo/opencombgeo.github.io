"""Planar sections of two monomial regions. Regenerate in this directory."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
navy='#253b54';teal='#08786e';rust='#a74324'
fig,axes=plt.subplots(1,2,figsize=(8,3.55))
for ax,b in zip(axes,(1,2)):
    n=8**(1+b)
    grid=[(i,j) for i in range(1,21) for j in range(1,21) if i*j**b>=n]
    # The supporting lines shown here are verified against every grid point
    # with both coordinates <= n, a box containing every vertex.
    vertices=([(3,22),(4,16),(5,13),(6,11),(8,8),(11,6),(13,5),(16,4),(22,3)]
              if b==1 else [(1,23),(2,16),(4,12),(8,8),(11,7),(15,6),(21,5)])
    lattice=np.array([(i,j) for i in range(1,n+1) for j in range(1,n+1) if i*j**b>=n])
    for (i,j),(u,v) in zip(vertices,vertices[1:]):
        assert np.all((u-i)*(lattice[:,1]-j)>=(v-j)*(lattice[:,0]-i))
    x=np.linspace(1,21,1300)
    ax.plot(x,(n/x)**(1/b),ls='--',lw=1.5,color=rust)
    ax.scatter(*zip(*grid),s=7,color='#b5c7d3')
    ax.plot(*zip(*vertices),'-o',color=teal,lw=1.5,ms=4.5)
    ax.set(xlim=(0,20.5),ylim=(0,20.5),xticks=[0,4,8,12,16,20],yticks=[0,4,8,12,16,20])
    ax.set_aspect('equal')
    ax.set_title(r'$xy \geq 64$' if b==1 else r'$xy^2 \geq 512$',color=navy)
    ax.tick_params(colors=navy,length=3)
    for s in ('right','top'):ax.spines[s].set_visible(False)
    for s in ('left','bottom'):ax.spines[s].set_color(navy)
fig.subplots_adjust(left=.05,right=.99,top=.89,bottom=.09,wspace=.10)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=190)
