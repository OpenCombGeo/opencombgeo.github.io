"""The midpoint star and binary chain, schematic only."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
fig,axs=plt.subplots(1,2,figsize=(8,2.9))
navy='#183348';teal='#007c76'
for ax in axs:
    ax.set_xlim(-2.32,2.32);ax.set_ylim(-1.85,2.18);ax.set_aspect('equal');ax.axis('off')
a=axs[0]
for x,y,s,h,v in [(0,1.6,r'$v_1$',0,.24),(-1.38,-.8,r'$v_2$',-.28,-.04),(1.38,-.8,r'$v_3$',.28,-.04)]:
    a.plot([0,x],[0,y],color=navy,lw=1.5,marker='o',ms=5)
    a.text(x+h,y+v,s,ha='center',va='center',color=navy,fontsize=12)
a.text(0,-.31,r'$c$',ha='center',color=navy,fontsize=12)
a.plot(0,.8,'o',color=teal);a.text(.15,.77,r'$m$',color=teal,fontsize=12)
a.add_patch(Circle((0,.8),.85,edgecolor=teal,fill=False,ls='--'))
a.text(0,-1.56,r'Midpoint star, $\lambda=3$',ha='center',color=navy)
a=axs[1]
a.plot([-1.9,0,.95,1.425,1.6625],[0]*5,marker='o',ms=4,color=navy)
for x,y,s in [(-1.9,-.34,'0'),(0,-.34,'1'),(1.66,.35,r'$2-2^{-3}$')]:
    a.text(x,y,s,ha='center',color=navy)
for x,y,z,t,s in [(-1.9,0,-.61,-1.,'1'),(0,.95,.6,.87,'1/2')]:
    a.annotate('',xy=(x,z),xytext=(y,z),arrowprops=dict(arrowstyle='<->',color=teal,shrinkA=0,shrinkB=0))
    a.text((x+y)/2,t,s,ha='center',color=teal)
a.text(0,-1.56,'Finite binary chain',ha='center',color=navy)
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01,wspace=.02)
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
