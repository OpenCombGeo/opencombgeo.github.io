"""Illustrate the global arithmetic sieve and the finite anchor verification."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix','pdf.fonttype':42})
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(8.9,3.8))
ax.set_xlim(0,13);ax.set_ylim(0,5.25);ax.axis('off')
dark='#29434a';teal='#237c70';pale='#e9f5f2';amber='#a36738';cream='#fbf1e7';slate='#59727d'
def box(x,y,w,h,top,bottom,edge=teal,fill=pale):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.1,rounding_size=0.14',linewidth=1.3,edgecolor=edge,facecolor=fill))
 ax.text(x+w/2,y+h*.68,top,ha='center',va='center',fontsize=12,color=dark,fontweight='semibold')
 ax.text(x+w/2,y+h*.30,bottom,ha='center',va='center',fontsize=11.8,color=edge)
def arrow(x1,y1,x2,y2,c=slate):
 ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=13,color=c,linewidth=1.4,shrinkA=1,shrinkB=1))
box(.18,3.55,3.7,1.05,'Counterexample',r'$b(X)>d+1$')
box(4.62,3.55,3.74,1.05,'Global restriction',r'$s\in\mathrm{Z},\quad 2\leq s,\quad s^2<d+2$')
box(9.12,3.55,3.7,1.05,'Affine ranks 5–8',r'$s=2$ or ($d=8$) $s=3$')
arrow(3.88,4.075,4.62,4.075);arrow(8.36,4.075,9.12,4.075)
box(9.12,1.65,3.7,.98,'Exclude $s=3$',r'$n\leq13$; spectral contradiction',amber,cream)
arrow(10.98,3.55,10.98,2.63,amber)
box(4.62,1.65,3.74,.98,'Squared distances 1, 2',r'$s=2$')
arrow(9.12,2.14,8.36,2.14)
box(.18,1.65,3.7,.98,'Exact anchor verification',r'$n_{\rm anchor}=d+1$')
arrow(4.62,2.14,3.88,2.14)
ax.add_patch(FancyBboxPatch((.18,.25),12.64,.77,boxstyle='round,pad=0.09,rounding_size=0.13',linewidth=1.2,edgecolor=teal,facecolor='#f6faf8'))
ax.text(6.5,.64,r'$b_2(d)=d+1$  for  $d=5,6,7,8$',ha='center',va='center',fontsize=16,color=dark,fontweight='semibold')
arrow(2.03,1.65,2.03,1.03,teal)
fig.subplots_adjust(left=.01,right=.99,top=.985,bottom=.015)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,'Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
