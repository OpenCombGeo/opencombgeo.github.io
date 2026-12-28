"""Draw the schematic from first principles; no numerical claims depend on it."""
import os
os.environ.setdefault("SOURCE_DATE_EPOCH","1798416000")
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, FancyBboxPatch
from pathlib import Path
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,ax=plt.subplots(1,2,figsize=(8.6,2.4),gridspec_kw={'wspace':.23})
colors=['#236c87','#d49533','#65864c']
for a in ax:
 a.set_aspect('equal');a.set_xlim(0,4.4);a.set_ylim(0,2.9);a.axis('off')
a=ax[0]
a.text(2.2,2.8,'Grouped coefficients',ha='center',weight='bold',size=11)
a.text(.58,2.39,r'$\lambda$',ha='center');a.text(3.82,2.39,r'$\mu$',ha='center')
for j,y in enumerate([1.98,1.27,.56]):
 for x in [.58,3.82]:
  a.add_patch(Circle((x,y),.16,color=colors[j],alpha=.9))
 a.text(.28,y,str(j+1),ha='center',va='center',size=8);a.text(4.12,y,str(j+1),ha='center',va='center',size=8)
for i,j,lw in [(0,0,1.8),(0,1,.8),(1,1,1.0),(1,2,1.8),(2,0,1.0),(2,2,.8)]:
 y=[1.98,1.27,.56]
 a.add_patch(FancyArrowPatch((.8,y[i]),(3.59,y[j]),arrowstyle='-|>',mutation_scale=9,lw=lw,color='#5a6572',alpha=.7,connectionstyle='arc3,rad=.06'))
a.text(2.2,.12,r'$T_C(\lambda,\mu)=\min_\pi\sum_{i,j}\pi_{ij}c_{ij}$',ha='center',size=9)
a=ax[1];a.text(2.2,2.8,'Matching replica records',ha='center',weight='bold',size=11)
ys=[1.98,1.27,.56];xs=[1.05,3.35];cs=[colors[0],colors[1],colors[0]]
for x,t in zip(xs,['replica $r$','replica $s$']):
 a.text(x,2.4,t,ha='center')
 a.add_patch(FancyBboxPatch((x-.51,.3),1.02,1.96,boxstyle='round,pad=.02,rounding_size=.08',edgecolor='#a4a4a4',facecolor='#f6f7f8',lw=.8))
 for j,y in enumerate(ys):
  a.text(x-.24,y,'$p_%d$'%(j+1),ha='right',va='center',size=8)
  a.add_patch(Circle((x,y),.13,color=cs[j]))
a.add_patch(FancyArrowPatch((1.22,ys[0]),(3.18,ys[2]),arrowstyle='<->',mutation_scale=10,lw=1.6,color=colors[0]))
a.text(2.2,.12,'Same-color pair across replicas',ha='center',size=9)
p=Path(__file__).parent
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Transport and replica construction','Author':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
