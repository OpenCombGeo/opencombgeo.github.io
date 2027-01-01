"""Orthographic view down (1,1,1) of a mixed triangle on unit carriers."""
import math
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Polygon
mpl.rcParams.update({'pdf.fonttype':42, 'font.family':'DejaVu Sans'})
fig, ax=plt.subplots(figsize=(7.1,3.55))
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
a,b=math.sqrt(.5),math.sqrt(1/6)
u,v,w=(-a,-b),(a,-b),(0,2*b)
blue,red,ink='#156482','#a04424','#243140'
ax.add_patch(Ellipse((0,0),2,2/math.sqrt(3),facecolor='#e5f4f8',edgecolor=blue,lw=2))
ax.add_patch(Polygon([u,v,w],facecolor='#ffffff',alpha=.64))
for x,y in [u,v,w]:
    ax.plot([0,x],[0,y],ls='--',color=ink,lw=1)
ax.plot([-a*.16,0,a*.16],[-b*.16,-b*.32,-b*.16],color=ink,lw=1)
ax.plot([u[0],0,v[0]],[u[1],w[1],v[1]],color=red,lw=2.3)
ax.plot([-a,a],[-b,-b],color=blue,lw=2.3)
ax.scatter([0],[0],s=22,color=ink,zorder=4)
for (x,y),label,col in zip([u,v,w],'uvw',[blue,blue,red]):
    ax.scatter([x],[y],s=90,color=col,edgecolor='white',zorder=4)
    ax.text(1.19*x,1.19*y,'$'+label+'$',fontsize=16,ha='center',va='center',color=col)
ax.text(-1.88,.59,'Sphere',fontsize=13,color=blue,weight='bold')
ax.text(-1.88,.37,r'$u,v\in S^2$',fontsize=14,color=blue)
ax.text(-1.88,.17,r'$u\perp v$',fontsize=14,color=blue)
ax.text(1.17,.59,'Circle',fontsize=13,color=red,weight='bold')
ax.text(1.17,.37,r'$w\in S^1$',fontsize=14,color=red)
ax.text(1.17,.17,r'$w\perp u,v$',fontsize=14,color=red)
ax.text(0,-.87,r'$|u-v|=|v-w|=|w-u|=\sqrt{2}$',fontsize=15,ha='center',color=ink)
ax.set(aspect='equal',xlim=(-2.16,2.16),ylim=(-1.08,1.08))
ax.axis('off')
for fmt in ('pdf','png'):fig.savefig('figure-1.'+fmt,dpi=180)
