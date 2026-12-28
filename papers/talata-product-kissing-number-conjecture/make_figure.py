"""Reproduce the geometric illustration (not the arithmetic certificate)."""
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Wedge
P=Path(__file__).parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False})
f,(ax,bx)=plt.subplots(1,2,figsize=(8.25,3.55),gridspec_kw={'width_ratios':[1.25,1]})
h,a,b,rho=2/3,1/100,49/50,1/8
R=lambda z:1-3/16*np.maximum(0,np.abs(z)-h)
z=np.array([-1,-h,h,1])
# Half-profile and vertical ranges of the sets (bars).
ax.add_patch(Polygon([(0,-1),*zip(R(z),z),(0,1)],closed=True,facecolor='#e7e9ed',edgecolor='#2a3642',lw=1.5))
ax.axvline(0,color='#687785',lw=.8)
for y in [-a,a,h,b]:
    ax.plot([0,R(y)],[y,y],color='#64748b',ls='--',lw=.8)
for xx,lo,hi,col,label in [(1.13,a,b,'#166a91','A: 51°'),(1.13,b,1,'#0c9d88','A: 63°'),(1.29,b,1,'#d97706','C: 63°'),(1.46,-a,b,'#7355a6','E: 57°')]:
    ax.plot([xx,xx],[lo,hi],color=col,lw=5,solid_capstyle='butt')
    if hi-lo>0.1: ax.text(xx+.055,(lo+hi)/2,label,rotation=90,color=col,ha='left',va='center',fontsize=9)
ax.annotate('A, C: 63°',xy=(1.20,.99),xytext=(1.42,1.14),
            arrowprops=dict(arrowstyle='-',color='#51606f',lw=.8),ha='center',fontsize=9,color='#334155')
ax.annotate('$b$',xy=(.02,b),xytext=(-.15,.88),arrowprops=dict(arrowstyle='-',lw=.7),ha='right',va='center')
ax.annotate('$a$',xy=(.02,a),xytext=(-.15,.13),arrowprops=dict(arrowstyle='-',lw=.7),ha='right',va='center')
ax.annotate('$-a$',xy=(.02,-a),xytext=(-.15,-.14),arrowprops=dict(arrowstyle='-',lw=.7),ha='right',va='center')
ax.text(-.06,h,'$h$',ha='right',va='center')
ax.text(-.06,1,'$1$',ha='right',va='center')
ax.text(-.06,-1,'$-1$',ha='right',va='center')
ax.text(.51,-1.15,'radius',ha='center',color='#334155')
ax.text(-.26,.40,'height',rotation=90,ha='center',color='#334155')
ax.set_xlim(-.30,1.66); ax.set_ylim(-1.22,1.23); ax.set_axis_off()
ax.set_title('(a) Side ranges',fontsize=11,pad=3)
# Top-cap angular sector at phi=0
rad=15/16
bx.add_patch(Circle((0,0),rad,facecolor='#edf0f2',edgecolor='#2a3642',lw=1.5))
bx.add_patch(Wedge((0,0),rad,-31.5,31.5,width=rad-rho,facecolor='#91d7cb',edgecolor='#0c806e',lw=1.1))
bx.add_patch(Wedge((0,0),rho,-82.5,82.5,facecolor='#f6c575',edgecolor='#d97706',lw=1.1))
bx.add_patch(Circle((0,0),rho,fill=False,edgecolor='#8897a5',ls='--',lw=.8))
bx.plot([0,rad],[0,0],color='#475569',ls=':',lw=.8)
bx.text(.58,.13,'63°',ha='center',va='bottom',color='#075e51')
bx.annotate('165° inner sector',xy=(.04,.10),xytext=(-.75,.65),
            arrowprops=dict(arrowstyle='-',color='#a65500',lw=.8),ha='center',fontsize=9,color='#a65500')
bx.annotate(r'$\rho=1/8$',xy=(0,-rho),xytext=(-.62,-.48),
            arrowprops=dict(arrowstyle='-',lw=.8,color='#59697b'),ha='center',fontsize=9)
bx.text(.5,-1.03,'top cap',ha='center',va='top',color='#334155',fontsize=9)
bx.set_xlim(-1.05,1.05); bx.set_ylim(-1.15,1.15); bx.set_aspect('equal'); bx.set_axis_off()
bx.set_title('(b) Cap sectors',fontsize=11,pad=3)
f.subplots_adjust(left=.025,right=.98,bottom=.045,top=.90,wspace=.10)
meta={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
f.savefig(P/'figure-1.pdf',metadata=meta)
f.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(f)
