"""Generate the qualitative weighted-fiber and projector diagram.
No numerical evidence or optimization is used in the theorem.
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from itertools import combinations, product
import numpy as np
P=Path(__file__).resolve().parent
dark='#284d62'
gray='#84919a'
light='#cfdae0'
accent='#90524a'
fig,axs=plt.subplots(1,2,figsize=(8.6,2.52),gridspec_kw={'width_ratios':[1.08,1.0]})
ax=axs[0]; ax.set_xlim(-.15,5.1); ax.set_ylim(-.48,3.3); ax.axis('off')
ax.text(2.45,3.19,'(a) Joined fibers',ha='center',va='center',fontsize=11,color='#1f2c36')
A=np.array([[.50,.35],[.50,1.47],[.89,.91]])
B=np.array([[3.91,.56],[3.91,1.14]])
for pts in (A,B):
 for x,y in combinations(pts,2):
  ax.plot([x[0],y[0]],[x[1],y[1]],color=dark,lw=1.5,zorder=2)
for x,y in product(A,B):
 ax.plot([x[0],y[0]],[x[1],y[1]],color=gray,lw=.8,zorder=1)
ax.scatter(A[:,0],A[:,1],s=42,color=dark,zorder=4)
ax.scatter(B[:,0],B[:,1],s=42,color=accent,zorder=4)
ax.add_patch(FancyBboxPatch((.29,.1),.74,1.63,boxstyle='round,pad=0.07',edgecolor=dark,facecolor='none',lw=1,zorder=0))
ax.add_patch(FancyBboxPatch((3.54,.30),.74,1.08,boxstyle='round,pad=0.07',edgecolor=accent,facecolor='none',lw=1,zorder=0))
ax.text(.66,-.16,r'$K_v$',ha='center',va='center',fontsize=11,color=dark)
ax.text(3.91,.02,r'$K_w$',ha='center',va='center',fontsize=11,color=accent)
ax.plot([.66,3.91],[2.43,2.43],color=gray,lw=1.4)
ax.scatter([.66,3.91],[2.43,2.43],color=[dark,accent],s=55,zorder=4)
ax.text(.66,2.70,r'$v$',ha='center',va='center',fontsize=11)
ax.text(3.91,2.70,r'$w$',ha='center',va='center',fontsize=11)
ax.text(2.28,2.62,'edge in $G$',ha='center',va='center',fontsize=9,color=gray)
ax.text(2.29,-.35,r'$K_v+K_w\leq K$',ha='center',fontsize=12,color='#1f2c36')
ax=axs[1]; ax.set_xlim(0,5.28); ax.set_ylim(-.48,3.3); ax.axis('off')
ax.text(2.64,3.19,'(b) Exact diameter realization',ha='center',va='center',fontsize=11,color='#1f2c36')
for y,lab1,lab2 in [(2.42,r'$x_1\otimes\cdots\otimes x_s$',r'$y_1\otimes\cdots\otimes y_s$'),(1.34,r'$\langle x,y\rangle=\prod_i\langle x_i,y_i\rangle$',None),(.17,r'$\|xx^{\mathsf{T}}-yy^{\mathsf{T}}\|_F=\sqrt{2}$',None)]:
 if lab2:
  for x,l in ((1.24,lab1),(4.04,lab2)):
   ax.add_patch(FancyBboxPatch((x-1.11,y-.24),2.22,.48,boxstyle='round,pad=.06',facecolor='#f4f7f8',edgecolor=light,lw=1))
   ax.text(x,y,l,ha='center',va='center',fontsize=9,color='#233747')
 else:
  ax.add_patch(FancyBboxPatch((.53,y-.27),4.22,.54,boxstyle='round,pad=.07',facecolor='#f4f7f8',edgecolor=light,lw=1))
  ax.text(2.64,y,lab1,ha='center',va='center',fontsize=10,color='#233747')
for x in (1.24,4.04):
 ax.add_patch(FancyArrowPatch((x,2.10),(2.64,1.69),arrowstyle='-|>',mutation_scale=9,color=gray,lw=.9))
ax.add_patch(FancyArrowPatch((2.64,1.0),(2.64,.52),arrowstyle='-|>',mutation_scale=9,color=gray,lw=.9))
ax.text(2.78,.76,'if zero',ha='left',va='center',fontsize=9,color=accent)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02,wspace=.07)
fig.savefig(P/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
