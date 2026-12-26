"""Schematic of the independent fiber color permutations in Theorem 1."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,2.4))
ax.set_xlim(0,14.2); ax.set_ylim(0,4.6); ax.axis('off')
colors=['#2d6c9d','#ca8a31','#5a8664']
for base,swap in [(0,False),(7.7,True)]:
 ax.text(base+3.25,4.24,['Original coloring','After permuting one fiber'][swap],ha='center',fontsize=11,fontweight='medium')
 for x,label in [(base+0.2,r'$\pi^{-1}(\pi(0))$'),(base+4.0,r'$\pi^{-1}(\pi(u))$')]:
  ax.add_patch(FancyBboxPatch((x,0.28),2.3,3.55,boxstyle='round,pad=0.07,rounding_size=0.11',edgecolor='#77918c',facecolor='#f4f8f6',linewidth=1.1))
  ax.text(x+1.15,3.47,label,ha='center',fontsize=10)
 for j,x in enumerate([base+0.2,base+4.0]):
  pts=[(x+0.55,2.2),(x+1.63,2.2),(x+1.1,0.94)]
  for i,k in [(0,1),(0,2),(1,2)]:
   ax.plot([pts[i][0],pts[k][0]],[pts[i][1],pts[k][1]],color='#95a39f',lw=1.05,zorder=1)
  pal=[2,0,1] if j==0 else ([0,1,2] if swap else [1,0,2])
  # Mark 0 at the right node in the first fiber and u at left in second.
  for i,(px,py) in enumerate(pts):
   ax.scatter(px,py,s=80,c=colors[pal[i]],edgecolors='white',linewidths=.8,zorder=4)
  ax.text(pts[1][0] if j==0 else pts[0][0],2.65,'$0$' if j==0 else '$u$',ha='center',fontsize=11)
 ax.plot([base+1.83,base+4.55],[2.2,2.2],linestyle=(0,(4,3)),color='#a33d3b',lw=1.5,zorder=2)
 ax.text(base+3.18,1.81,'unit pair',ha='center',fontsize=9,color='#9d3e37')
ax.annotate('',xy=(7.52,3.04),xytext=(6.61,3.04),arrowprops=dict(arrowstyle='->',lw=1.25,color='#50635f'))
# Distinct before (blue/orange), same after (blue/blue); each fiber retains its proper local coloring.
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
