"""Illustrate cap and radial enclosures; schematic, not extremal data."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

out=Path(__file__).parent
fig,axes=plt.subplots(1,2,figsize=(8.5,3.8))
K=np.array([[-1,-1],[1,-1],[1,0],[.65,.7],[0,1.05],[-.65,.7],[-1,0]])
U=np.array([-.65,.7]); V=np.array([.65,.7]); S=np.array([0,1.05+.3])
# Choose tangent endpoints on the vertical-ish exterior edges whose
# supporting lines extend to a common point.
U=(-.825,.35); V=(.825,.35)
S=(0,2.0)
U=np.array(U); V=np.array(V); S=np.array(S)
o=np.zeros(2)

def label(ax,p,name,offset=(0.04,0.07)):
    ax.text(p[0]+offset[0],p[1]+offset[1],name,fontsize=11)

def base(ax):
    ax.add_patch(Polygon(K,facecolor='#e5edf1',edgecolor='#586f7c',lw=1.5,zorder=1))
    ax.text(-.2,-.55,'$K$',color='#435761',fontsize=12)
    ax.plot([U[0],S[0]],[U[1],S[1]],'--',color='#414141',lw=1.2,zorder=3)
    ax.plot([V[0],S[0]],[V[1],S[1]],'--',color='#414141',lw=1.2,zorder=3)
    for p,normal,name in ((U,np.array([-.7,.35]),'$u$'),(V,np.array([.7,.35]),'$v$')):
        ax.annotate('',xy=p+.32*normal,xytext=p,arrowprops=dict(arrowstyle='->',color='#1a5369',lw=1.2))
        label(ax,p+.32*normal,name,(-.13 if name=='$u$' else .04,.02))
    for p,name,offset in ((U,'$U$',(-.19,-.18)),(V,'$V$',(.04,-.18)),(S,'$S$',(-.04,.07))):
        ax.plot(*p,'o',color='#243844',ms=3,zorder=5)
        label(ax,p,name,offset)
    ax.set_aspect('equal')
    ax.set_xlim(-1.35,1.40); ax.set_ylim(-1.08,2.22)
    ax.axis('off')

a,b=axes
for ax in axes:base(ax)
a.add_patch(Polygon([U,S,V],facecolor='#8bd0cb',edgecolor='#166663',alpha=.38,lw=1.8,zorder=2))
for p in ((-.37,1.08),(-.12,1.29),(.34,1.12),(.08,1.51)):
    a.plot(*p,'o',ms=4,color='#166663',zorder=4)
a.set_title('Exterior group',fontsize=12)
b.add_patch(Polygon([o,U,S,V],facecolor='#8bd0cb',edgecolor='#166663',alpha=.38,lw=1.8,zorder=2))
arc=np.array([U,[-.65,.7],[0,1.05],[.65,.7],V])
b.plot(arc[:,0],arc[:,1],color='#166663',lw=2,zorder=4)
for q,t in ((np.array([-.65,.7]),.55),(np.array([0,1.05]),.75),(np.array([.65,.7]),.68)):
    p=t*q
    b.plot([0,q[0]],[0,q[1]],':',color='#355b61',lw=1)
    b.plot(*p,'o',ms=4,color='#166663',zorder=4)
b.plot(0,0,'o',ms=4,color='#243844');label(b,o,'$o$',(.04,-.16))
b.set_title('Core group',fontsize=12)
fig.tight_layout(pad=.5)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None},bbox_inches='tight')
fig.savefig(out/'figure-1.png',dpi=180,bbox_inches='tight')
