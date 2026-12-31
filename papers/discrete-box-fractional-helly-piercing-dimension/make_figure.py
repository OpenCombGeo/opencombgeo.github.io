"""Schematic of the designated middle box, with exact coordinates."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path
fig,ax=plt.subplots(figsize=(9,4.7),dpi=160)
ax.set(xlim=(-.55,13.35),ylim=(-.48,6.65));ax.set_aspect('equal');ax.axis('off')
navy='#183550'; sea='#08776b'; rust='#b14924'
ax.add_patch(Rectangle((2,2),3,2,fc='#cbede6',ec='none'))
for i,c,l,style in [(0,navy,'A','-'),(2,rust,'B','-'),(1,sea,'C','--')]:
    ax.add_patch(Rectangle((i,i),5,4,fill=False,ec=c,ls=style,lw=2))
    ax.text(i+.23,i+3.46,l,color=c,fontsize=12,weight='bold')
ax.scatter([3],[3],s=70,color=sea)
ax.text(3.28,2.85,'w',fontsize=12,color=sea,style='italic')
ax.text(7.7,5.25,'Three ordered boxes',color=navy,fontsize=14,weight='bold')
ax.text(7.7,4.24,'The middle box C contains',fontsize=11,color=navy)
ax.text(7.7,3.7,'the entire intersection of',fontsize=11,color=navy)
ax.text(7.7,3.16,'the two outer boxes.',fontsize=11,color=navy)
ax.add_patch(Rectangle((7.74,2.01),.45,.29,fc='#cbede6',ec=sea,lw=.6))
ax.text(8.44,2.01,'Intersection of A and B',color=navy,fontsize=10)
ax.scatter([7.97],[1.3],s=55,color=sea)
ax.text(8.44,1.19,'Witness chosen in S',color=navy,fontsize=10)
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99)
fig.savefig(Path(__file__).with_name('figure-1.png'))
