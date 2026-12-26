#!/usr/bin/env python3
"""Generate the manuscript's two geometric diagrams."""
import math
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.spatial import ConvexHull
plt.rcParams.update({'font.size':10,'mathtext.fontset':'cm','font.family':'DejaVu Serif'})
HERE=Path(__file__).resolve().parent
BLUE='#246687'; ORANGE='#b86e28'; PALE='#e8f4f4'; DARK='#274649'
def sheet(ax,R,r,d,left=0):
    e=(R*R-r*r+d*d)/(2*d)
    xx=np.linspace(left-R,left+d+r,1200)
    y1=np.sqrt(np.clip(R*R-(xx-left)**2,0,None))
    y2=np.sqrt(np.clip(r*r-(xx-left-d)**2,0,None))
    yy=np.maximum(y1,y2)
    ax.fill_between(xx,-yy,yy,color=PALE,zorder=1)
    ax.plot(xx,yy,color=DARK,lw=1.4,zorder=2); ax.plot(xx,-yy,color=DARK,lw=1.4,zorder=2)
    ax.plot([left,left+d],[0,0],'o-',color=DARK,lw=.7,ms=3,zorder=4)
    ax.plot([left+e,left+e],[-math.sqrt(R*R-e*e),math.sqrt(R*R-e*e)],':',color='#8a9696',lw=.7,zorder=2)
def format_ax(ax,xmin,xmax,ymin=-1.35,ymax=1.42):
    ax.set_aspect('equal')
    ax.set_xlim(xmin,xmax);ax.set_ylim(ymin,ymax)
    ax.axis('off')
def save(fig,stem):
    fig.savefig(HERE/(stem+'.pdf'),bbox_inches='tight',pad_inches=.05)
    fig.savefig(HERE/(stem+'.png'),dpi=200,bbox_inches='tight',pad_inches=.05)
    plt.close(fig)
R=1.;r=.85;d=1.35;s=.88;L=d-s;J=(R*R-r*r+s*s)/(2*s)
fig,axs=plt.subplots(1,2,figsize=(7.1,3.0))
ax=axs[0];sheet(ax,R,r,d);format_ax(ax,-1.12,2.4)
for x,col,lbl in [(J,BLUE,'$J$'),(J+L/2,ORANGE,'$J+L/2$')]:
    ax.axvline(x,-0.01,.94,color=col,lw=1.1,ls='--')
    ax.annotate(lbl,xy=(x,1.14),xytext=(x+(-.35 if x==J else .42),1.31),color=col,ha='center',va='center',fontsize=10,arrowprops=dict(arrowstyle='-',lw=.65,color=col))
ax.text(-.1,-.15,'$0$',ha='right');ax.text(d,-.15,'$d$',ha='center')
ax.set_title('Original sheet',fontsize=11,pad=1)
ax=axs[1];sheet(ax,R,r,s);format_ax(ax,-1.12,2.4)
ax.text(-.1,-.15,'$0$',ha='right');ax.text(s,-.15,'$s$',ha='center')
ax.annotate('$L$',xy=(s,.27),xytext=(d,.27),ha='center',va='bottom',arrowprops=dict(arrowstyle='->',color=ORANGE),color=ORANGE)
ax.set_title('Contracted pair',fontsize=11,pad=1)
fig.tight_layout(pad=.5)
save(fig,'fold')

R=r=t=1.;D=.61
lam=(1+3*math.sqrt((9-7*D)/(1+D)))/(2*(5-4*D))
p=lam*D; H=lam; b=lam*math.sqrt(1-D*D); m=math.sqrt(t*t-b*b)
fig,ax=plt.subplots(figsize=(6.3,2.9))
sheet(ax,H,H,2*p,-p)
for sign,c in [(-1,BLUE),(1,ORANGE)]:
    theta=np.linspace(0,2*np.pi,320,endpoint=False)
    pts=np.column_stack([sign*p+(H-t)*np.cos(theta),(H-t)*np.sin(theta)])
    pts=np.vstack([pts,[sign*m,0]])
    hull=ConvexHull(pts)
    poly=pts[hull.vertices]
    ax.fill(poly[:,0],poly[:,1],color=c,alpha=.29,zorder=3)
    ax.plot(*np.vstack([poly,poly[0]]).T,color=c,lw=1.1,zorder=4)
    ax.plot(sign*m,0,'o',color=c,ms=4,zorder=5)
ax.plot([0,0],[-b,b],ls='--',color=DARK,lw=.75)
ax.plot([0,0],[-b,b],'o',color=DARK,ms=3)
ax.annotate('$(0,b)$',xy=(0,b),xytext=(0,H+.08),ha='center',va='center',arrowprops=dict(arrowstyle='-',lw=.6,color=DARK))
ax.annotate('$(0,-b)$',xy=(0,-b),xytext=(0,-H-.08),ha='center',va='center',arrowprops=dict(arrowstyle='-',lw=.6,color=DARK))
ax.text(-p,-.18,'$-p$',ha='center');ax.text(p,-.18,'$p$',ha='center')
ax.text(-m,.13,'$-m_t$',ha='right',color=BLUE);ax.text(m,.13,'$m_t$',ha='left',color=ORANGE)
xright=p+H-t
ax.annotate('',xy=(-m,-.48),xytext=(m,-.48),arrowprops=dict(arrowstyle='<->',color=DARK,lw=1))
ax.text(.07,-.56,'$V$',ha='left',va='top')
ax.annotate('',xy=(m,.50),xytext=(xright,.50),arrowprops=dict(arrowstyle='<->',color=ORANGE,lw=1))
ax.text((m+xright)/2,.57,'$U$',ha='center',va='bottom',color=ORANGE)
ax.plot([m,m],[0,.50],ls=':',lw=.7,color=ORANGE);ax.plot([xright,xright],[0,.50],ls=':',lw=.7,color=ORANGE)
ax.plot([-m,-m],[0,-.48],ls=':',lw=.7,color=DARK);ax.plot([m,m],[0,-.48],ls=':',lw=.7,color=DARK)
format_ax(ax,-p-H-.08,p+H+.08,-1.43,1.43)
fig.tight_layout(pad=.3);save(fig,'lobes')

