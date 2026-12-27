"""Illustrative cross section only; not a dimension-two claim of the theorem."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
from scipy.spatial import ConvexHull
P=Path(__file__).resolve().parent
R=1.;r=.86;J=.98;eta=.035;tol=.13
theta=np.linspace(0,2*np.pi,1000,endpoint=False); boundary=np.c_[np.cos(theta),np.sin(theta)]
t=np.linspace(-R,R,501);x,y=np.meshgrid(t,t);pts=np.c_[x.ravel(),y.ravel()];norm=np.linalg.norm(pts,axis=1);neg=np.linalg.norm(np.minimum(pts,0),axis=1)
bb=pts[(norm<=R)&(neg<=eta*norm+tol)]
poly=bb[ConvexHull(bb).vertices];allp=np.r_[r*boundary,bb,-bb];Q=allp[ConvexHull(allp).vertices]
fig,ax=plt.subplots(figsize=(6.8,4.0),facecolor='white')
ax.add_patch(Polygon(Q,fc='#e9f2ee',ec='#28665f',lw=1.6))
ax.add_patch(Polygon(poly,fc='#a3d0c3',ec='#256f5f',lw=1.1))
ax.add_patch(Polygon(-poly,fc='#e2bf91',ec='#b57a38',lw=1.1))
ax.add_patch(Circle((0,0),r,fc='white',alpha=.6,ec='#56796f',ls='--',lw=1.1))
ax.add_patch(Circle((0,0),J,fill=False,ec='#233b3a',ls=':',lw=1.4))
ax.text(.37,.49,r'$B$',fontsize=14,color='#1c6657')
ax.text(-.58,-.50,r'$-B$',fontsize=14,color='#a86b32')
ax.text(-.07,.08,r'$A$',fontsize=15,color='#345953')
ax.annotate(r'$J_n$',xy=(.98,0),xytext=(1.08,.23),arrowprops={'arrowstyle':'-','color':'#233b3a'},fontsize=12,color='#233b3a')
ax.text(-1.32,-1.13,r'$U_n=J_n\cap\mathrm{conv}(A\cup B\cup(-B))$',fontsize=11,color='#28665f')
ax.text(0,1.08,'Two-coordinate schematic (not to scale)',ha='center',fontsize=10,color='#53625f')
ax.set(xlim=(-1.36,1.38),ylim=(-1.20,1.16),aspect='equal');ax.axis('off');fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05);fig.savefig(P/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
