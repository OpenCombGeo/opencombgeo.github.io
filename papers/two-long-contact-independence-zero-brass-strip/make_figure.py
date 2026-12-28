"""Illustrate one good Brass six-fiber orbit; not a computed proof."""
from pathlib import Path
from datetime import datetime, timezone
import os
p=Path(__file__).parent
os.environ.setdefault('MPLCONFIGDIR', str(p/'mpl'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,ax=plt.subplots(figsize=(4.8,3.8))
verts=[(1,.7),(.75,1),(-.75,1),(-1,.7),(-1,-.7),(-.75,-1),(.75,-1),(1,-.7)]
ax.add_patch(Polygon(verts,closed=True,facecolor='#f4f8f8',edgecolor='#627477',lw=1.5))
for j,(lo,hi,y) in enumerate([(.25,.75,1),(-.75,-.25,1),(-.75,-.25,-1),(.25,.75,-1)]):
 c=['#147d77','#b66b27','#147d77','#b66b27'][j]
 ax.plot([lo,hi],[y,y],color=c,lw=5,solid_capstyle='round')
 ax.text((lo+hi)/2,y+(0.11 if y>0 else -.13),['$C_1$','$C_2$','$C_4$','$C_5$'][j],color=c,ha='center',va='center',fontsize=12)
for x,y,j in [(1,0,0),(-1,0,3)]:
 ax.scatter([x],[y],s=32,color='#234b63',zorder=4)
 ax.text(x+(.09 if x>0 else -.09),y,rf'$C_{j}$',ha='left' if x>0 else 'right',va='center',fontsize=12,color='#234b63')
# Mark the second long-face directions without assigning angular values.
for x in (-1,1):
 for lo,hi in ((-.7,-.3),(.3,.7)):
  ax.plot([x,x],[lo,hi],color='#a9b5b6',lw=3,linestyle=(0,(3,2)),solid_capstyle='butt')
ax.scatter([0],[0],s=14,color='#344c53')
ax.text(-.06,-.07,'$0$',ha='right',va='top',fontsize=11)
ax.annotate('',xy=(1,0),xytext=(0,0),arrowprops=dict(arrowstyle='->',lw=1.2,color='#234b63'))
ax.text(.51,-.08,'$w$',color='#234b63',ha='center',va='top',fontsize=12)
ax.annotate('',xy=(.5,.9),xytext=(-.5,.9),arrowprops=dict(arrowstyle='->',lw=1,color='#515f62'))
ax.text(0,.82,'$w$',ha='center',va='top',fontsize=10,color='#515f62')
ax.set_aspect('equal');ax.set(xlim=(-1.4,1.4),ylim=(-1.25,1.25));ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
meta={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
