"""Illustrate the exact finite boundary-tag reduction for the maximum norm."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(4.8,3.55))
ax.add_patch(Rectangle((0,0),1,1,facecolor='#f4f3ed',edgecolor='#214743',linewidth=1.6))
for x,col in [(0,'#2d8175'),(1,'#2d8175')]:
    ax.plot([x,x],[0,1],color=col,lw=5,solid_capstyle='butt',alpha=.8)
# Mark the endpoints P. The two retained centers are black diamonds.
for X,Y in [(0,1),(1,0)]:
    ax.scatter([X],[Y],s=42,color='#214743',zorder=6,edgecolor='white',linewidth=.65)
for X,Y in [(0,0),(1,1)]:
    ax.scatter([X],[Y],s=55,marker='D',color='#214743',zorder=6,edgecolor='white',linewidth=.65)
x=(0,.63); y=(1,.27)
ax.plot([x[0],y[0]],[x[1],y[1]],linestyle=(0,(4,3)),color='#8c512e',lw=1.8,zorder=4)
ax.scatter([x[0],y[0]],[x[1],y[1]],s=29,color='#8c512e',zorder=6,edgecolor='white',linewidth=.5)
ax.text(.49,.50,r'$\|x-y\|_\infty=1$',ha='center',va='bottom',fontsize=12,color='#774128',bbox={'facecolor':'#f4f3ed','edgecolor':'none','pad':2})
ax.text(-.045,.72,'$x$',fontsize=12,ha='right',va='center',color='#774128')
ax.text(1.045,.24,'$y$',fontsize=12,ha='left',va='center',color='#774128')
ax.text(-.10,.42,'$F$',fontsize=13,ha='right',va='center',color='#185c53')
ax.text(1.10,.52,"$F'$",fontsize=13,ha='left',va='center',color='#185c53')
ax.text(-.045,1.04,'$e$',fontsize=12,ha='right',va='bottom',color='#214743')
ax.text(1.045,-.04,r'$e^{\prime}$',fontsize=12,ha='left',va='top',color='#214743')
ax.text(-.045,-.04,'$p_1$',fontsize=12,ha='right',va='top',color='#214743')
ax.text(1.045,1.04,'$p_2$',fontsize=12,ha='left',va='bottom',color='#214743')
ax.set_aspect('equal'); ax.set_xlim(-.27,1.27); ax.set_ylim(-.19,1.18); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=220,bbox_inches='tight',pad_inches=.05)
