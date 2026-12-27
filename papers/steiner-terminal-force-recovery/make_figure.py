from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Arc
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
blue='#245778';rose='#ad6536';gray='#4a5357';green='#287c64'
fig,axs=plt.subplots(1,2,figsize=(6.55,2.38),layout='constrained')
def link(ax,a,b,c=gray,lw=1.6):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=lw,solid_capstyle='round')
def leaf(ax,xy,c):
    ax.scatter(*xy,s=38,facecolor=c,edgecolor='white',linewidth=.45,zorder=4)
a=axs[0]
l=np.array([.31,.45]);r=np.array([.69,.45])
link(a,l,r,green,2.2)
for xy,c in [((.14,.20),blue),((.10,.66),rose)]:
    link(a,l,xy);leaf(a,xy,c)
for xy,c in [((.90,.20),rose),((.86,.68),blue)]:
    link(a,r,xy);leaf(a,xy,c)
a.scatter(*l,s=26,color=gray,zorder=3);a.scatter(*r,s=26,color=gray,zorder=3)
a.add_patch(Arc((.32,.45),.23,.52,theta1=65,theta2=290,color=green,lw=1.4,linestyle='--'))
a.add_patch(FancyArrowPatch((.294,.211),(.310,.19),arrowstyle='-|>',mutation_scale=9,color=green,linewidth=1.2))
a.text(.50,.50,'fixed edge',ha='center',color=green)
a.text(.22,.78,'rotate',ha='center',color=green)
a.set_title('Mixed labels on both sides',fontweight='medium')
b=axs[1];v=np.array([.5,.45])
for xy,c in [((.10,.20),blue),((.10,.68),blue),((.90,.20),rose),((.90,.68),rose),((.52,.88),rose)]:
    link(b,v,xy,c);leaf(b,xy,c)
b.scatter(*v,s=31,color=gray,zorder=5)
b.add_patch(FancyArrowPatch(v,(.22,.44),arrowstyle='-|>',color=blue,lw=2,mutation_scale=11))
b.add_patch(FancyArrowPatch(v,(.78,.44),arrowstyle='-|>',color=rose,lw=2,mutation_scale=11))
b.text(.18,.49,'$A$',color=blue,ha='center')
b.text(.82,.49,'$-A$',color=rose,ha='center')
b.set_title('Monochromatic branches at a sink',fontweight='medium')
for ax in axs:
    ax.set_xlim(0,1);ax.set_ylim(.08,.98);ax.set_aspect('equal');ax.axis('off')
fig.text(.50,.015,'Colored leaves indicate membership in the selected or complementary set.',ha='center',fontsize=8,color='#586166')
fig.savefig('figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
