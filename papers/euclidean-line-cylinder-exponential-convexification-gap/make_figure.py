"""Schematic geometry, not an extremal example or a numerical certificate."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, FancyArrowPatch
from matplotlib import rcParams
rcParams.update({'font.size':11,'font.family':'DejaVu Sans','axes.linewidth':.8,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
p=Path(__file__).parent
fig,axes=plt.subplots(1,3,figsize=(9.4,3.05),gridspec_kw={'width_ratios':[1,1,1.08]})
teal='#176d78'; rust='#a54a32'; gray='#727e86'; green='#dceee9'
ax=axes[0]
ax.set_title('Rotating projection pairs',fontsize=11)
# Repeating orientation, shrinking radius. Pair angle is schematic theta.
for rad,ang,alpha in [(1.0,12,.9),(.82,111,.8),(.60,222,.75),(.39,40,.7),(.24,151,.65)]:
    beta=np.deg2rad(ang); theta=np.deg2rad(113)
    a=rad*np.array([np.cos(beta),np.sin(beta)])
    b=rad*np.array([np.cos(beta+theta),np.sin(beta+theta)])
    ax.plot([a[0],b[0]],[a[1],b[1]],ls='--',lw=1,color=gray,alpha=alpha)
    ax.plot([0,a[0]],[0,a[1]],lw=.8,color=teal,alpha=alpha)
    ax.plot([0,b[0]],[0,b[1]],lw=.8,color=rust,alpha=alpha)
    ax.scatter(*a,c=teal,s=18,zorder=3,alpha=alpha)
    ax.scatter(*b,c=rust,s=18,zorder=3,alpha=alpha)
ax.scatter(0,0,color='black',s=14,zorder=6)
ax.text(.05,-.10,'0',fontsize=10)
ax.set(xlim=(-1.19,1.19),ylim=(-1.19,1.19),aspect='equal');ax.axis('off')
ax=axes[1]
ax.set_title('Convex tangent cone',fontsize=11)
ax.add_patch(Wedge((0,0),1.0,-52,94,facecolor=green,edgecolor=teal,lw=1.2))
for ang,label,color in [(-40,'$v_1$',teal),(73,'$v_2$',rust)]:
    a=np.deg2rad(ang);q=.75*np.array([np.cos(a),np.sin(a)])
    ax.add_patch(FancyArrowPatch((0,0),q,arrowstyle='-|>',mutation_scale=12,color=color,lw=1.5))
    ax.text(q[0]*1.18,q[1]*1.18,label,color=color,ha='center',va='center')
ax.add_patch(Wedge((0,0),.32,-40,73,facecolor='none',edgecolor=gray,lw=.9))
ax.text(.35,.04,r'$\theta_\gamma$',color=gray,ha='center')
ax.scatter(0,0,color='black',s=14)
ax.text(-.06,-.12,'0',ha='right')
ax.set(xlim=(-1.00,1.15),ylim=(-1.12,1.12),aspect='equal');ax.axis('off')
ax=axes[2]
ax.set_title('Radial lens restriction',fontsize=11)
x=np.linspace(-np.sqrt(3)/2,np.sqrt(3)/2,400)
h=np.sqrt(1-x*x)-.5
ax.fill_between(x,-h,h,color='#e7eef0')
ax.plot(x,h,color=teal,lw=1.6);ax.plot(x,-h,color=teal,lw=1.6)
ax.axhline(0,color=gray,lw=.8);ax.plot([0,0],[-.50,.50],color=gray,ls='--',lw=1)
ax.scatter([0,0],[-.5,.5],c='black',s=20,zorder=4)
ax.text(-.10,.51,r'$e/2$',ha='right');ax.text(-.10,-.51,r'$-e/2$',ha='right')
r=.58;hr=float(np.sqrt(1-r*r)-.5)
ax.plot([r,r],[-hr,hr],color=rust,lw=1.5);ax.scatter(r,hr,c=rust,s=20,zorder=4)
ax.annotate('',xy=(r,-.08),xytext=(0,-.08),arrowprops=dict(arrowstyle='<->',color=gray,lw=.9))
ax.text(r/2,-.18,r'$r$',ha='center')
ax.text(r+.05,hr+.03,r'$\sqrt{1-r^2}-1/2$',color=rust,ha='left',va='bottom',fontsize=10)
ax.set(xlim=(-1.02,1.48),ylim=(-.90,.90),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.985,wspace=.07,top=.88,bottom=.07)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo schematic'})
