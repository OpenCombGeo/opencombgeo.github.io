"""Reproduce the two explanatory diagrams; no computation is used in the proof."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/ocg-integer-distance-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
from datetime import datetime, timezone
import numpy as np
plt.rcParams.update({'font.size':11,'mathtext.fontset':'stix','font.family':'DejaVu Sans'})
fig,axs=plt.subplots(1,2,figsize=(8.0,3.55),gridspec_kw={'width_ratios':[1,1.08]})
a=axs[0]
rad=3
vertices=np.array([[-rad,0],[0,-rad],[rad,-rad],[rad,0],[0,rad],[-rad,rad]])
a.add_patch(Polygon(vertices,closed=True,facecolor='#e4f0ef',edgecolor='#1c5e65',lw=1.6))
pts=[]
for x in range(-rad,rad+1):
 for y in range(-rad,rad+1):
  if max(abs(x),abs(y),abs(x+y))<=rad:
   pts.append((x,y))
   a.add_patch(Rectangle((x-.5,y-.5),1,1,facecolor='none',edgecolor='#748d8d',lw=.45,alpha=.7))
a.scatter(*np.array(pts).T,s=21,c='#164d59',zorder=4)
a.set_xlim(-4.05,4.05);a.set_ylim(-4.05,4.05);a.set_aspect('equal')
a.set_title(r'Lattice-ball set and fundamental cells',fontsize=11,pad=8)
a.text(0,-3.84,r'$\Lambda\cap (k/2)B$',ha='center',color='#164d59',fontsize=11)
a.axis('off')
a=axs[1]
# A cone C has apex p and boundary rays with slopes ±0.44.
p=np.array([0.,0.]); pp=np.array([.32,.42]); q=np.array([3.2,.1]); R=.72
s=.48
a.add_patch(Polygon([[0,0],[4.4,-s*4.4],[4.4,s*4.4]],closed=True,facecolor='#e4f0ef',edgecolor='none'))
a.plot([0,4.4],[0,-s*4.4],ls='--',c='#527b7f',lw=1)
a.plot([0,4.4],[0,s*4.4],ls='--',c='#527b7f',lw=1)
a.add_patch(Circle(q,R,facecolor='#f6d4a9',edgecolor='#b77937',lw=1.1,alpha=.6))
a.add_patch(Circle(p,R,facecolor='none',edgecolor='#5a777c',ls=':',lw=1.4))
a.plot([p[0],q[0]],[p[1],q[1]],c='#195966',lw=1.2)
a.plot([pp[0],q[0]],[pp[1],q[1]],c='#a96429',lw=1.4)
a.scatter([p[0],pp[0],q[0]],[p[1],pp[1],q[1]],c=['#164d59','#a96429','#164d59'],s=32,zorder=5)
a.annotate(r'$p$',p,xytext=(-.28,-.35));a.annotate(r"$p'$",pp,xytext=(.4,.75),color='#8c4f1d')
a.annotate(r'$q$',q,xytext=(3.25,.25));a.text(2.1,1.45,r'$p+C_j$',color='#164d59')
a.text(3.2,-.92,r'$q+Q(0,R)$',ha='center',color='#8c4f1d')
a.text(-.1,-.95,r'$Q(p,R)$',ha='center',color='#435e61')
a.set_xlim(-1.1,4.4);a.set_ylim(-2.2,2.2);a.set_aspect('equal')
a.set_title('Deep active-cone witness',fontsize=11,pad=8);a.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.88,wspace=.10)
meta={'Title':'Integer-distance lattice and deep cone','Author':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig('figure-1.pdf',metadata=meta)
fig.savefig('figure-1.png',dpi=180,metadata={'Title':meta['Title'],'Author':meta['Author']})
