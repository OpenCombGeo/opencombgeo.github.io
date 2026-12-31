#!/usr/bin/env python3
"""Schematic of the variable-center construction in d=3, k=2."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE=Path(__file__).resolve().parent
fig=plt.figure(figsize=(8,3.8))
blue="#316a91"; gold="#b97c19"; dark="#253247"
for i,(h,title) in enumerate([(0,"Packing threshold"),(-.24,"Just beyond the threshold")]):
    ax=fig.add_subplot(1,2,i+1,projection="3d")
    t=np.linspace(0,2*np.pi,80); phi=np.linspace(0,np.pi,36)
    X=np.outer(np.cos(t),np.sin(phi));Y=np.outer(np.sin(t),np.sin(phi));Z=np.outer(np.ones(len(t)),np.cos(phi))
    ax.plot_surface(X,Y,Z,color="#dce8f1",alpha=.12,linewidth=0,shade=False)
    ax.plot(np.cos(t),np.sin(t),np.zeros_like(t),color="#a4b5c5",ls="--",lw=1)
    z=np.full(4,h); ang=np.arange(4)*np.pi/2
    x=np.sqrt(1-h*h)*np.cos(ang); y=np.sqrt(1-h*h)*np.sin(ang)
    ax.plot(np.r_[x,x[0]],np.r_[y,y[0]],np.r_[z,z[0]],color=blue,lw=2)
    for X0,Y0,Z0 in zip(x,y,z):
        ax.plot([0,X0],[0,Y0],[1,Z0],color=gold if h==0 else "#c1cbd2",ls="--",lw=1.1)
    ax.scatter(x,y,z,c=blue,s=46,depthshade=False,edgecolors="white")
    ax.scatter([0],[0],[1],c=gold,s=60,depthshade=False,edgecolors="white")
    if h:
        for aa in ang:
            ax.plot([np.cos(aa),np.sqrt(1-h*h)*np.cos(aa)],[np.sin(aa),np.sqrt(1-h*h)*np.sin(aa)],[0,h],color=dark,lw=1.4)
    ax.set_title(title,fontsize=12,color=dark,pad=2)
    ax.view_init(elev=19,azim=35);ax.set_box_aspect((1,1,1))
    ax.set_xlim(-1,1);ax.set_ylim(-1,1);ax.set_zlim(-1,1);ax.set_axis_off()
fig.subplots_adjust(left=.01,right=.99,top=.95,bottom=.02,wspace=.02)
fig.savefig(HERE/"figure-1.pdf",bbox_inches="tight",pad_inches=.05,metadata={"CreationDate":None,"ModDate":None})
fig.savefig(HERE/"figure-1.png",dpi=210,bbox_inches="tight",pad_inches=.05,metadata={"Software":"OpenCombGeo"})
