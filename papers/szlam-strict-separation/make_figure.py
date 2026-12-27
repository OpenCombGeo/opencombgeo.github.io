from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.colors import ListedColormap, BoundaryNorm
import numpy as np
p=Path(__file__).resolve().parent
S={1,2,4,5,6,12,13,14,16,17};m=2
ok=lambda x,y: y%m!=0 or x%18 in S
fig,(a,b)=plt.subplots(2,1,figsize=(7.1,4.0),gridspec_kw={'height_ratios':[2.0,.95]})
for x in range(-8,8):
 for y in range(-3,3):
  if all(ok(*v) for v in [(x,y),(x+1,y),(x,y+1),(x+1,y+1)]):
   a.add_patch(Rectangle((x,y),1,1,facecolor='#b4ded5',edgecolor='none',alpha=.9))
for x in range(-8,9):
 for y in range(-3,4):
  if x<8 and ok(x,y) and ok(x+1,y):a.plot([x,x+1],[y,y],color='#2a7f74',lw=.8,zorder=2)
  if y<3 and ok(x,y) and ok(x,y+1):a.plot([x,x],[y,y+1],color='#2a7f74',lw=.8,zorder=2)
  if ok(x,y):a.plot(x,y,'.',color='#2a7f74',ms=2.5,zorder=3)
a.add_patch(Rectangle((-1,-1),2,2,facecolor='none',edgecolor='#934626',lw=2,zorder=4,ls='--'))
a.text(0,0,'excluded\ninterior',ha='center',va='center',fontsize=8,color='#934626')
a.set(xlim=(-8,8),ylim=(-3,3),aspect='equal',xticks=range(-8,9,2),yticks=range(-3,4));a.set_title('Selected cells near the origin ($m=2$)',fontsize=10)
a.grid(alpha=.22);a.tick_params(labelsize=8);a.set_xlabel('$x$',fontsize=9);a.set_ylabel('$y$',fontsize=9)
classes=[(0,3,10),(1,4,11),(2,9,12),(5,8,15),(6,13,16),(7,14,17)]
colors0=['#a4d8c8','#f4bd9f','#bac4e7','#f8e394','#d9bce2','#b9dbe7'];colors1=['#459f87','#d27f6c','#8395cd','#d8b955','#af87c9','#62aeba']
z=np.zeros((2,18),int)
for i,A in enumerate(classes):
 for k in A:z[0,k]=i;z[1,k]=i+6
b.imshow(z,cmap=ListedColormap(colors0+colors1),norm=BoundaryNorm(np.arange(-.5,12,1),12),aspect='auto',origin='lower')
for i in range(2):
 for x in range(18):b.text(x,i,str(z[i,x]+1),ha='center',va='center',fontsize=7.8,color='#1d3d3b')
b.set_xticks(range(18),range(18),fontsize=7.3);b.set_yticks([0,1],[0,1],fontsize=8);b.set_ylabel('row',fontsize=9);b.set_xlabel('Horizontal residue mod 18',fontsize=9);b.set_title('An optimal 12-color quotient partition',fontsize=10)
b.set_xticks(np.arange(-.5,18,1),minor=True);b.set_yticks(np.arange(-.5,2,1),minor=True);b.grid(which='minor',color='white',linewidth=1)
b.tick_params(which='minor',length=0)
for sp in b.spines.values():sp.set_visible(False)
fig.tight_layout(pad=.5)
for ext in ('pdf','png'):fig.savefig(p/f'figure-1.{ext}',dpi=190 if ext=='png' else None,bbox_inches='tight',pad_inches=.05)
