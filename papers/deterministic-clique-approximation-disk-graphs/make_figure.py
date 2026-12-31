"""Schematic covering of the shortest odd cycle in two radius tests."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
mpl.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
fig, ax = plt.subplots(figsize=(7.1,3.0))
# Unroll an odd cyclic metric; interval lengths refer to fractions of l.
for y,center,color in [(1.35,0.0,'#24638c'),(.35,.5,'#b6472f')]:
    radius=.38
    for shift in (-1,0,1):
        a,b=max(0,center+shift-radius),min(1,center+shift+radius)
        if b>a:
            ax.add_patch(FancyBboxPatch((a,y-.11),b-a,.22,boxstyle='round,pad=0.005',facecolor=color,alpha=.17,edgecolor='none'))
        for r in (center+shift-radius,center+shift+radius):
            if 0<r<1:
                ax.plot([r,r],[y-.16,y+.16],color=color,lw=2,ls='--')
    ax.plot([0,1],[y,y],color='#333333',lw=1,alpha=.8)
    for x in ([0,1] if center==0 else [.5]):
        ax.scatter([x],[y],s=63,c=color,zorder=5)
    ax.text(-.035,y,'test 1' if center==0 else 'test 2',ha='right',va='center',color=color,fontsize=12)
ax.text(0,1.63,'$c_1$',ha='center',color='#24638c',fontsize=13)
ax.text(.5,.63,'$c_2$',ha='center',color='#b6472f',fontsize=13)
ax.text(1,1.63,'$c_1$',ha='center',color='#24638c',fontsize=13)
ax.text(.5,-.05,'arc coordinate on the cycle (endpoints identified)',ha='center',fontsize=11)
ax.text(0,-.28,'$0$',ha='center',fontsize=11); ax.text(.5,-.28,r'$\ell/2$',ha='center',fontsize=11); ax.text(1,-.28,r'$\ell$',ha='center',fontsize=11)
ax.set_xlim(-.16,1.06); ax.set_ylim(-.40,1.85); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.03)
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
